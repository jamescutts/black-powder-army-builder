import type { RosterState } from "@/types/army";

/** A saved list as it goes to and from the account: a deleted one has no roster */
export interface SyncedList {
  id: string;
  createdAt: number;
  updatedAt: number;
  deleted: boolean;
  roster: RosterState | null;
}

/** What a browser sends: the lists changed or deleted there since it last synced, and previews unlocked or locked */
export interface SyncRequest {
  lists: SyncedList[];
  previewsAdd: string[];
  previewsRemove: string[];
}

/** Everything the account holds */
export interface SyncResponse {
  userId: string;
  lists: SyncedList[];
  previews: string[];
}
