"use client";

import { useMemo, useSyncExternalStore } from "react";

/**
 * Private previews: a supplement (with its army lists and historical forces) that isn't listed yet, shown only to
 * those given a link to My armies with its code, /armies?preview=<code>. Opening it unlocks the preview in that
 * browser (local storage), and from then on it's listed and its pages open there. A code on any other page does
 * nothing.
 *
 * Each preview is kept here as the SHA-256 of its code, not the code itself, so reading the site's source doesn't give
 * it away. A supplement joins a preview with `"preview": "<id>"` in its supplement.json; its campaigns follow it.
 * The content itself still ships with the site, so a preview is private, not secret.
 */
const PREVIEWS: Record<string, string> = {
  // Tim Richardson's Blood in the Sands, and the campaign in Egypt and Syria built from it
  "blood-in-the-sands": "3c102e92bfed16bf3d3ea82eba91315e6f20ee970eb1c5e02f301be4e482e443",
};

const KEY = "army-builder:previews";
/** Fired on window when a preview is unlocked or locked here, so cloud sync (lib/cloudSync.ts) passes it on */
export const PREVIEWS_CHANGED_EVENT = "army-builder-previews-changed";
const SERVER = "\u0000server";
const CHECKING = "\u0000checking";

const listeners = new Set<() => void>();
let checking: "no" | "running" | "done" = "no";
// The previews a code in this page's address has just unlocked, for the modal that says so (this page load only)
let justUnlocked: string[] = [];

function stored(): string {
  try {
    return localStorage.getItem(KEY) ?? "";
  } catch {
    return "";
  }
}

function parse(raw: string): string[] {
  try {
    const ids: unknown = JSON.parse(raw || "[]");
    return Array.isArray(ids) ? ids.filter((id): id is string => typeof id === "string") : [];
  } catch {
    return [];
  }
}

async function sha256(text: string): Promise<string> {
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

const notify = () => listeners.forEach((l) => l());
const changedHere = () => window.dispatchEvent(new Event(PREVIEWS_CHANGED_EVENT));

/** Whether this is one of the site's previews */
export const isPreviewId = (id: string) => Object.hasOwn(PREVIEWS, id);

/** The previews unlocked in this browser */
export function unlockedPreviewIds(): string[] {
  return parse(stored());
}

/**
 * Adds the previews the signed-in user's account has unlocked (lib/cloudSync.ts). Previews only ever unlock, so one
 * unlocked here meanwhile is kept.
 */
export function setUnlockedPreviews(ids: string[]) {
  const next = [...new Set([...ids, ...unlockedPreviewIds()])].filter(isPreviewId).sort();
  if (JSON.stringify(next) === JSON.stringify([...unlockedPreviewIds()].sort())) return;
  try {
    localStorage.setItem(KEY, JSON.stringify(next));
  } catch {
    return;
  }
  notify();
}

/**
 * Unlocks the preview a code is for, as typed on My account's Unlocked content page. The preview's id, or null when
 * the code isn't one; `already` when it was unlocked here before.
 */
export async function unlockWithCode(code: string): Promise<{ id: string; already: boolean } | null> {
  const trimmed = code.trim();
  if (!trimmed || !crypto?.subtle) return null;
  const hash = await sha256(trimmed);
  const id = Object.keys(PREVIEWS).find((p) => PREVIEWS[p] === hash);
  if (!id) return null;
  const ids = parse(stored());
  if (ids.includes(id)) return { id, already: true };
  try {
    localStorage.setItem(KEY, JSON.stringify([...ids, id]));
  } catch {
    return null;
  }
  notify();
  changedHere();
  return { id, already: false };
}

/** Once, on first use in the browser: on My armies, a ?preview= code in the address unlocks the preview it's for */
function checkAddress() {
  if (checking !== "no") return;
  const onMyArmies = window.location.pathname.replace(/\/$/, "") === "/armies";
  const code = onMyArmies ? new URLSearchParams(window.location.search).get("preview")?.trim() : undefined;
  if (!code || !crypto?.subtle) {
    checking = "done";
    return;
  }
  checking = "running";
  sha256(code)
    .then((hash) => {
      const id = Object.keys(PREVIEWS).find((p) => PREVIEWS[p] === hash);
      const ids = parse(stored());
      if (id && !ids.includes(id)) {
        localStorage.setItem(KEY, JSON.stringify([...ids, id]));
        justUnlocked = [...justUnlocked, id];
        changedHere();
      }
    })
    .catch(() => {})
    .finally(() => {
      checking = "done";
      notify();
    });
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  // Unlocked in another tab
  const onStorage = (e: StorageEvent) => e.key === KEY && listener();
  window.addEventListener("storage", onStorage);
  return () => {
    listeners.delete(listener);
    window.removeEventListener("storage", onStorage);
  };
}

function snapshot(): string {
  checkAddress();
  return checking === "running" ? CHECKING : stored();
}

/** The previews the address's code has just unlocked, until they're acknowledged (see `acknowledgeUnlocked`) */
export function useJustUnlocked(): string[] {
  const raw = useSyncExternalStore(subscribe, () => justUnlocked.join("\n"), () => "");
  return useMemo(() => (raw ? raw.split("\n") : []), [raw]);
}

/** Done with the news of a newly unlocked preview: its modal closes */
export function acknowledgeUnlocked() {
  justUnlocked = [];
  notify();
}

/**
 * The previews this browser has unlocked, or undefined while that can't be known yet: on the server, while the page
 * hydrates, and while a code in the address is being checked. So a page shows nothing of a preview until it knows.
 */
export function useUnlockedPreviews(): ReadonlySet<string> | undefined {
  const raw = useSyncExternalStore(subscribe, snapshot, () => SERVER);
  return useMemo(() => (raw === SERVER || raw === CHECKING ? undefined : new Set(parse(raw))), [raw]);
}

/** Whether a preview is unlocked here: true for no preview (a public page), undefined while it can't be known yet */
export function usePreviewOpen(preview: string | undefined): boolean | undefined {
  const unlocked = useUnlockedPreviews();
  if (!preview) return true;
  return unlocked ? unlocked.has(preview) : undefined;
}
