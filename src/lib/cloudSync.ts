"use client";

import { useSyncExternalStore } from "react";
import {
  applySyncedLists,
  deletedLists,
  forgetDeleted,
  listSaved,
  LISTS_CHANGED_EVENT,
  type SavedList,
} from "@/lib/storage";
import { isPreviewId, PREVIEWS_CHANGED_EVENT, setUnlockedPreviews, unlockedPreviewIds } from "@/lib/preview";
import type { SyncedList, SyncRequest, SyncResponse } from "@/lib/syncTypes";

/**
 * Cloud sync: while someone is signed in, their saved armies and unlocked private previews are kept in their account
 * as well as in this browser, so they appear in every browser they sign in on. This browser's own copy stays the
 * one the site works from (it still works offline, or signed out); sync sends what's changed here and brings in
 * what's changed elsewhere. Where a list was changed in two places, the later change wins.
 *
 * What this browser last had in step with the account is kept by list id and its `updatedAt`, so a list whose
 * time differs has changed here since, and goes up at the next sync.
 */

const STATE_KEY = "army-builder:sync";
const PUSH_DELAY_MS = 1500; // after a change, so typing a name doesn't send every keystroke
const PULL_EVERY_MS = 5 * 60 * 1000;
const CHUNK = 50; // lists per request (the server's limit)

interface SyncState {
  userId: string;
  /** List id → the `updatedAt` the account has for it */
  lists: Record<string, number>;
  /** The previews the account has unlocked */
  previews: string[];
  /**
   * Lists and previews of other accounts signed in here before. Someone else signing in on this browser (a shared
   * computer) mustn't copy them into their account, so they stay in this browser only.
   */
  others: string[];
  otherPreviews: string[];
}

export type SyncStatus = "off" | "idle" | "syncing" | "offline" | "error";
export type ListSync = "local" | "synced" | "pending" | "syncing" | "offline" | "error";

let userId: string | null = null;
let status: SyncStatus = "off";
let running = false;
let again = false;
let version = 0;
const listeners = new Set<() => void>();

function readState(): SyncState | null {
  try {
    const s = JSON.parse(localStorage.getItem(STATE_KEY) ?? "null") as SyncState | null;
    return s && typeof s.userId === "string"
      ? { userId: s.userId, lists: s.lists ?? {}, previews: s.previews ?? [], others: s.others ?? [], otherPreviews: s.otherPreviews ?? [] }
      : null;
  } catch {
    return null;
  }
}

function writeState(s: SyncState) {
  try {
    localStorage.setItem(STATE_KEY, JSON.stringify(s));
  } catch {
    // Storage full: lists look unsynced and go up again next time, which is harmless
  }
}

function setStatus(next: SyncStatus) {
  status = next;
  version++;
  listeners.forEach((l) => l());
}

const toSynced = (l: SavedList): SyncedList => ({
  id: l.id,
  createdAt: l.createdAt,
  updatedAt: l.updatedAt,
  deleted: false,
  roster: l.roster,
});

async function post(body: SyncRequest): Promise<SyncResponse | "signed-out"> {
  const res = await fetch("/api/sync", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
    credentials: "same-origin",
  });
  if (res.status === 401) return "signed-out";
  if (!res.ok) throw new Error(`Sync failed: ${res.status}`);
  return (await res.json()) as SyncResponse;
}

/**
 * One sync: sends what's changed here, then brings this browser into step with the account. With `pull` false it
 * only goes to the server when there's something to send.
 */
async function sync(pull: boolean) {
  if (!userId) return;
  if (running) {
    again = true;
    return;
  }
  const me = userId;
  // The first sign-in here: everything in this browser goes up to the account. Someone else's account: everything
  // but what the accounts signed in here before had, which stays in this browser only
  const before = readState();
  const state: SyncState =
    before?.userId === me
      ? before
      : {
          userId: me,
          lists: {},
          previews: [],
          others: [...new Set([...(before?.others ?? []), ...Object.keys(before?.lists ?? {})])],
          otherPreviews: [...new Set([...(before?.otherPreviews ?? []), ...(before?.previews ?? [])])],
        };
  const others = new Set(state.others);

  const local = listSaved();
  const changed = local
    .filter((l) => state.lists[l.id] !== l.updatedAt && (l.id in state.lists || !others.has(l.id)))
    .map(toSynced);
  const deleted = deletedLists();
  const deletions: SyncedList[] = Object.entries(deleted)
    .filter(([id]) => id in state.lists)
    .map(([id, at]) => ({ id, createdAt: at, updatedAt: at, deleted: true, roster: null }));
  // Deletions of lists the account never had need go nowhere
  forgetDeleted(Object.keys(deleted).filter((id) => !(id in state.lists)));
  const unlocked = unlockedPreviewIds().filter(isPreviewId);
  // Previews only ever unlock: one missing here (its storage cleared) is brought back from the account, not removed
  // from it. One another account unlocked here isn't passed on.
  const previewsAdd = unlocked.filter((p) => !state.previews.includes(p) && !state.otherPreviews.includes(p));

  const outgoing = [...changed, ...deletions];
  if (!pull && outgoing.length === 0 && previewsAdd.length === 0) return;

  if (typeof navigator !== "undefined" && navigator.onLine === false) {
    setStatus("offline");
    return;
  }

  running = true;
  setStatus("syncing");
  try {
    let res: SyncResponse | "signed-out" | null = null;
    for (let i = 0; i === 0 || i < outgoing.length; i += CHUNK) {
      const last = i + CHUNK >= outgoing.length;
      res = await post({
        lists: outgoing.slice(i, i + CHUNK),
        previewsAdd: last ? previewsAdd : [],
      });
      if (res === "signed-out") break;
    }
    if (!res || res === "signed-out") {
      stop();
      return;
    }
    if (userId !== me) return; // signed out (or in as someone else) meanwhile

    // Bring in what's newer in the account, as this browser has it now (it may have changed during the request)
    const now = new Map(listSaved().map((l) => [l.id, l]));
    const stillDeleted = deletedLists();
    const put: SavedList[] = [];
    const remove: string[] = [];
    const lists: Record<string, number> = {};
    for (const s of res.lists) {
      const mine = now.get(s.id);
      if (s.deleted || !s.roster?.nationId) {
        if (mine && mine.updatedAt <= s.updatedAt) remove.push(s.id);
        if (!mine || mine.updatedAt <= s.updatedAt) continue;
      } else if (!(s.id in stillDeleted) && (!mine || mine.updatedAt < s.updatedAt)) {
        put.push({ id: s.id, createdAt: s.createdAt, updatedAt: s.updatedAt, roster: s.roster });
      }
      lists[s.id] = s.updatedAt;
    }
    // The deletions sent are in the account now
    forgetDeleted(deletions.map((d) => d.id).filter((id) => stillDeleted[id] === deleted[id]));
    // A list or preview this account has is its own, whoever else had it here before
    writeState({
      userId: me,
      lists,
      previews: res.previews,
      others: state.others.filter((id) => !(id in lists)),
      otherPreviews: state.otherPreviews.filter((p) => !res.previews.includes(p)),
    });
    applySyncedLists(put, remove);
    setUnlockedPreviews(res.previews);
    setStatus("idle");
  } catch {
    setStatus(typeof navigator !== "undefined" && navigator.onLine === false ? "offline" : "error");
  } finally {
    running = false;
    if (again) {
      again = false;
      void sync(false);
    }
  }
}

let teardown: (() => void) | null = null;

/** Starts keeping this browser in step with the signed-in user's account (components/CloudSync.tsx) */
export function start(id: string) {
  if (userId === id) return;
  stop();
  userId = id;
  setStatus("idle");

  let timer: ReturnType<typeof setTimeout> | undefined;
  const soon = () => {
    clearTimeout(timer);
    timer = setTimeout(() => void sync(false), PUSH_DELAY_MS);
  };
  const pull = () => void sync(true);
  const onVisible = () => document.visibilityState === "visible" && pull();
  const interval = setInterval(pull, PULL_EVERY_MS);
  window.addEventListener(LISTS_CHANGED_EVENT, soon);
  window.addEventListener(PREVIEWS_CHANGED_EVENT, soon);
  window.addEventListener("online", pull);
  document.addEventListener("visibilitychange", onVisible);
  teardown = () => {
    clearTimeout(timer);
    clearInterval(interval);
    window.removeEventListener(LISTS_CHANGED_EVENT, soon);
    window.removeEventListener(PREVIEWS_CHANGED_EVENT, soon);
    window.removeEventListener("online", pull);
    document.removeEventListener("visibilitychange", onVisible);
  };
  pull();
}

/** Stops syncing (signed out). This browser keeps its armies and previews. */
export function stop() {
  teardown?.();
  teardown = null;
  userId = null;
  setStatus("off");
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  // The lists' own changes alter which are in step
  window.addEventListener(LISTS_CHANGED_EVENT, listener);
  return () => {
    listeners.delete(listener);
    window.removeEventListener(LISTS_CHANGED_EVENT, listener);
  };
}

/** Whether sync is on (someone's signed in), and how it's going */
export function useSyncStatus(): SyncStatus {
  return useSyncExternalStore(subscribe, () => status, () => "off");
}

/** Where one saved list stands with the account, or null when no one's signed in */
export function useListSync(list: Pick<SavedList, "id" | "updatedAt">): ListSync | null {
  const s = useSyncStatus();
  useSyncExternalStore(subscribe, () => version, () => 0);
  if (s === "off") return null;
  const state = readState();
  if (state?.userId === userId && state.lists[list.id] === list.updatedAt) return "synced";
  // Another account's, from before: it stays in this browser only
  if (state?.userId === userId && !(list.id in state.lists) && state.others.includes(list.id)) return "local";
  return s === "idle" ? "pending" : s;
}
