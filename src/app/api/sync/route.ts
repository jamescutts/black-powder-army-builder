import { eq, sql } from "drizzle-orm";
import { getAuth, getDb } from "@/lib/auth";
import { savedList, unlockedPreview } from "@/db/schema";
import { isPreviewId } from "@/lib/previewCodes";
import type { SyncRequest, SyncResponse, SyncedList } from "@/lib/syncTypes";

// One round trip of a browser's sync with the signed-in user's account (lib/cloudSync.ts): it sends what's changed
// there since it last synced, and gets back everything the account holds, to bring its own copy up to date.
//
// Who the account is comes only from the session cookie, never from the request's body, and every read and write
// below is limited to that user's rows: a list is keyed by (user, list id), so the same list id from someone else
// is a different row, and can't be read, changed or deleted from here.

export const dynamic = "force-dynamic";

const MAX_BODY = 8 * 1024 * 1024; // bytes in one request
const MAX_LISTS = 50; // per request; the browser sends more in several
const MAX_STORED = 2000; // lists one account keeps, deleted ones included
const MAX_ROSTER = 256 * 1024; // characters of one list's JSON
const AHEAD_MS = 24 * 60 * 60 * 1000; // how far ahead of the server a browser's clock may be
const ID = /^[A-Za-z0-9_-]{1,64}$/;

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });

const isTime = (n: unknown): n is number => typeof n === "number" && Number.isFinite(n) && n > 0;

/** From this site's own pages only: a browser always says where a POST came from, and another site's won't match */
function sameOrigin(request: Request): boolean {
  const origin = request.headers.get("origin");
  return !origin || origin === new URL(request.url).origin;
}

export async function POST(request: Request) {
  if (!sameOrigin(request)) return json({ error: "Forbidden" }, 403);
  const session = await (await getAuth(request)).api.getSession({ headers: request.headers });
  if (!session) return json({ error: "Not signed in" }, 401);
  const userId = session.user.id;

  if (Number(request.headers.get("content-length") ?? 0) > MAX_BODY) return json({ error: "Too large" }, 413);
  let body: SyncRequest;
  try {
    const text = await request.text();
    if (text.length > MAX_BODY) return json({ error: "Too large" }, 413);
    body = JSON.parse(text) as SyncRequest;
  } catch {
    return json({ error: "Bad request" }, 400);
  }
  if (!body || typeof body !== "object") return json({ error: "Bad request" }, 400);
  const lists = Array.isArray(body.lists) ? body.lists : [];
  if (lists.length > MAX_LISTS) return json({ error: "Too many lists" }, 413);
  // Only the site's own previews: an account can't be made to hold anything else
  const previewsAdd = (Array.isArray(body.previewsAdd) ? body.previewsAdd : []).filter(
    (p): p is string => typeof p === "string" && ID.test(p) && isPreviewId(p)
  );

  const db = await getDb();
  // The account's lists, by id, so a new one can be told from a change, and refused once the account is full
  const known = new Set(
    (await db.select({ id: savedList.id }).from(savedList).where(eq(savedList.userId, userId))).map((r) => r.id)
  );
  let room = MAX_STORED - known.size;
  const latest = Date.now() + AHEAD_MS;

  const writes = [];
  for (const l of lists) {
    if (!l || typeof l.id !== "string" || !ID.test(l.id) || !isTime(l.updatedAt) || !isTime(l.createdAt)) continue;
    if (!known.has(l.id)) {
      if (room <= 0) continue;
      room--;
      known.add(l.id);
    }
    // A time far in the future would win every later change; it's held to a day ahead
    const updatedAt = Math.min(l.updatedAt, latest);
    const createdAt = Math.min(l.createdAt, updatedAt);
    const roster = l.deleted ? null : JSON.stringify(l.roster ?? null);
    if (roster && roster.length > MAX_ROSTER) continue;
    writes.push(
      db
        .insert(savedList)
        .values({ userId, id: l.id, createdAt, updatedAt, roster, deleted: !!l.deleted })
        .onConflictDoUpdate({
          target: [savedList.userId, savedList.id],
          set: { updatedAt, roster, deleted: !!l.deleted },
          // The later change wins, whichever of the user's browsers it came from
          setWhere: sql`excluded.updated_at > ${savedList.updatedAt}`,
        })
    );
  }
  const now = Date.now();
  for (const previewId of previewsAdd) {
    writes.push(db.insert(unlockedPreview).values({ userId, previewId, unlockedAt: now }).onConflictDoNothing());
  }
  if (writes.length) await db.batch(writes as [(typeof writes)[number], ...typeof writes]);

  const [rows, previews] = await db.batch([
    db.select().from(savedList).where(eq(savedList.userId, userId)),
    db.select({ id: unlockedPreview.previewId }).from(unlockedPreview).where(eq(unlockedPreview.userId, userId)),
  ]);
  const out: SyncResponse = {
    userId,
    lists: rows.map((r): SyncedList => {
      let roster: SyncedList["roster"] = null;
      try {
        roster = r.roster ? JSON.parse(r.roster) : null;
      } catch {
        roster = null;
      }
      return { id: r.id, createdAt: r.createdAt, updatedAt: r.updatedAt, deleted: r.deleted || !roster, roster };
    }),
    previews: previews.map((p) => p.id).filter(isPreviewId),
  };
  return json(out);
}
