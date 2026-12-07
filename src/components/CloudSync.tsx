"use client";

import { useEffect, useSyncExternalStore } from "react";
import { Tooltip } from "@mantine/core";
import { IconCloudCheck, IconCloudOff, IconCloudUp, IconDeviceLaptop, IconLoader2 } from "@tabler/icons-react";
import { useSession } from "@/lib/authClient";
import { start, stop, useListSync } from "@/lib/cloudSync";
import { listUpdatedAt, LISTS_CHANGED_EVENT, type SavedList } from "@/lib/storage";

/** Keeps this browser's armies and previews in step with the account while someone's signed in (lib/cloudSync.ts) */
export function CloudSync() {
  const { data: session, isPending } = useSession();
  const id = session?.user.id;
  useEffect(() => {
    if (isPending) return;
    if (id) start(id);
    else stop();
  }, [id, isPending]);
  return null;
}

const LABELS = {
  local: "Saved in this browser only: sign in to save it to your account",
  synced: "Saved to your account",
  pending: "Waiting to save to your account",
  syncing: "Saving to your account…",
  offline: "Not saved to your account yet: you’re offline",
  error: "Couldn’t save to your account; it’ll try again",
} as const;

/**
 * A cloud beside a saved list, when someone's signed in, for whether it's saved to their account yet: a tick once it
 * is, and a spinner while it's going up. With `badge`, in a pill's outline. Signed out, nothing, or with
 * `showLocal` a laptop for "saved in this browser only".
 */
export function ListSyncIcon({
  list,
  size = 14,
  badge = false,
  showLocal = false,
}: {
  list: Pick<SavedList, "id" | "updatedAt">;
  size?: number;
  /** The icon alone in the pill's outline, its words in the tooltip */
  badge?: boolean;
  /** Signed out, a laptop for "saved in this browser only" rather than nothing */
  showLocal?: boolean;
}) {
  const synced = useListSync(list);
  const state = synced ?? (showLocal ? "local" : null);
  if (!state) return null;
  // Signed in, a list kept here from another account that signed in on this browser before
  const text = synced === "local" ? "Saved in this browser only, not to your account" : LABELS[state];
  const Icon =
    state === "local"
      ? IconDeviceLaptop
      : state === "synced"
        ? IconCloudCheck
        : state === "syncing"
          ? IconLoader2
          : state === "offline" || state === "error"
            ? IconCloudOff
            : IconCloudUp;
  return (
    <Tooltip label={text} withArrow openDelay={200}>
      <span className={badge ? "list-sync-icon list-sync-pill" : "list-sync-icon"} data-state={state} role="img" aria-label={text}>
        <Icon size={size} aria-hidden className={state === "syncing" ? "list-sync-spin" : undefined} />
      </span>
    </Tooltip>
  );
}

function subscribeLists(listener: () => void) {
  window.addEventListener(LISTS_CHANGED_EVENT, listener);
  return () => window.removeEventListener(LISTS_CHANGED_EVENT, listener);
}

/**
 * The builder's note under the roster: where the list it has open is saved, after the cloud (or, signed out, the
 * laptop) that says how saving to the account is going, in its colour and tooltip
 */
export function ListSavedNote({ listId }: { listId: string }) {
  const updatedAt = useSyncExternalStore(subscribeLists, () => listUpdatedAt(listId), () => 0);
  const state = useListSync({ id: listId, updatedAt });
  return (
    <>
      <ListSyncIcon list={{ id: listId, updatedAt }} size={14} showLocal />
      {!state || state === "local" ? "Saved as you go, in this browser only" : "Saved as you go to your account"}
    </>
  );
}
