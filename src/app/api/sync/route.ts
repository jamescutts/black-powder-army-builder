import { and, eq, sql } from "drizzle-orm";
import { getAuth, getDb } from "@/lib/auth";
import { savedList, unlockedPreview } from "@/db/schema";
import type { SyncRequest, SyncResponse, SyncedList } from "@/lib/syncTypes";

// One round trip of a browser's sync with the signed-in user's account (lib/cloudSync.ts): it sends what's changed
// there since it last synced, and gets back everything the account holds, to bring its own copy up to date.

const MAX_LISTS = 200; // per request; the browser sends more in several
const MAX_ROSTER = 256 * 1024; // characters of one list's JSON
const ID = /^[A-Za-z0-9_-]{1,64}$/;

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });

const isTime = (n: unknown): n is number => typeof n === "number" && Number.isFinite(n) && n > 0;

export async function POST(request: Request) {
  const session = await (await getAuth(request)).api.getSession({ headers: request.headers });
  if (!session) return json({ error: "Not signed in" }, 401);
  const userId = session.user.id;

  let body: SyncRequest;
  try {
    body = (await request.json()) as SyncRequest;
  } catch {
    return json({ error: "Bad request" }, 400);
  }
  const lists = Array.isArray(body.lists) ? body.lists : [];
  const previewsAdd = Array.isArray(body.previewsAdd) ? body.previewsAdd.filter((p) => typeof p === "string" && ID.test(p)) : [];
  const previewsRemove = Array.isArray(body.previewsRemove) ? body.previewsRemove.filter((p) => typeof p === "string" && ID.test(p)) : [];
  if (lists.length > MAX_LISTS) return json({ error: "Too many lists" }, 413);

  const db = await getDb();
  const writes = [];
  for (const l of lists) {
    if (!l || typeof l.id !== "string" || !ID.test(l.id) || !isTime(l.updatedAt) || !isTime(l.createdAt)) continue;
    const roster = l.deleted ? null : JSON.stringify(l.roster ?? null);
    if (roster && roster.length > MAX_ROSTER) continue;
    const row = { userId, id: l.id, createdAt: l.createdAt, updatedAt: l.updatedAt, roster, deleted: !!l.deleted };
    writes.push(
      db
        .insert(savedList)
        .values(row)
        .onConflictDoUpdate({
          target: [savedList.userId, savedList.id],
          set: { updatedAt: row.updatedAt, roster: row.roster, deleted: row.deleted },
          // The later change wins, whichever browser it came from
          setWhere: sql`excluded.updated_at > ${savedList.updatedAt}`,
        })
    );
  }
  const now = Date.now();
  for (const previewId of previewsAdd) {
    writes.push(db.insert(unlockedPreview).values({ userId, previewId, unlockedAt: now }).onConflictDoNothing());
  }
  for (const previewId of previewsRemove) {
    writes.push(
      db.delete(unlockedPreview).where(and(eq(unlockedPreview.userId, userId), eq(unlockedPreview.previewId, previewId)))
    );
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
    previews: previews.map((p) => p.id),
  };
  return json(out);
}
