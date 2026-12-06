// What each rule set's pages (app/black-powder, app/pike-and-shotte) have in common: which supplements and army
// lists they build, their titles and descriptions, and their sharing images. Each page file passes its rule set.

import type { Metadata } from "next";
import { notFound } from "next/navigation";
import {
  allNationsFor,
  allSupplementsFor,
  getNation,
  getNationsForSupplement,
  getSupplement,
  nationHref,
  nationsFor,
  rulesetIdOf,
  supplementHref,
  supplementsFor,
  upcomingSupplementsFor,
} from "@/data";
import { getRuleset } from "@/data/rulesets";
import { pageMeta } from "@/lib/meta";
import { pageCard } from "@/lib/og";
import { SupplementNationPicker } from "@/components/SupplementNationPicker";
import { PreviewGate } from "@/components/PreviewGate";

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

/** The rule set's picker page's title and description; its supplements and armies set their own */
export function rulesetMetadata(rulesetId: string): Metadata {
  const ruleset = getRuleset(rulesetId);
  return pageMeta({
    title: ruleset.name,
    description: `Points calculator for ${ruleset.name} supplement army lists. Choose a supplement and an army, then build your list and check it against the book's limits.`,
    path: ruleset.href,
  });
}

/** The rule set's picker page's sharing image */
export function rulesetImage(rulesetId: string, flags: string[]) {
  const ruleset = getRuleset(rulesetId);
  const books = supplementsFor(rulesetId).length;
  const armies = nationsFor(rulesetId).length;
  return pageCard({
    kicker:
      books > 0
        ? `${plural(books, "supplement", "supplements")} · ${plural(armies, "army list", "army lists")}`
        : `${plural(upcomingSupplementsFor(rulesetId).length, "supplement", "supplements")} coming soon`,
    title: ruleset.name,
    flags,
  });
}

/**
 * The rule set's supplement pages, built ahead of time so the installed app can save every page for use offline
 * (app/sw.js); those in private preview too, shown only to those who've unlocked them
 */
export function supplementParams(rulesetId: string) {
  return allSupplementsFor(rulesetId).map((s) => ({ supplement: s.id }));
}

/** A supplement of the rule set, or undefined if there's none by that id in it */
function supplementIn(rulesetId: string, id: string) {
  const supplement = getSupplement(id);
  return supplement && rulesetIdOf(supplement) === rulesetId ? supplement : undefined;
}

export function supplementMetadata(rulesetId: string, id: string): Metadata {
  const supplement = supplementIn(rulesetId, id);
  if (!supplement) return {};
  const count = getNationsForSupplement(supplement.id).length;
  return pageMeta({
    title: `${supplement.name} · ${getRuleset(rulesetId).name}`,
    description: `${supplement.blurb} ${plural(count, "army list", "army lists")} to build from.`,
    path: supplementHref(supplement),
    noindex: !!supplement.preview,
  });
}

/** A supplement's page: the rule set's picker, with the supplement chosen */
export function SupplementPage({ rulesetId, id }: { rulesetId: string; id: string }) {
  const supplement = supplementIn(rulesetId, id);
  if (!supplement) notFound();
  return (
    <PreviewGate preview={supplement.preview} rulesetId={rulesetId}>
      <SupplementNationPicker rulesetId={rulesetId} initialSupplementId={id} />
    </PreviewGate>
  );
}

/** A supplement's sharing image: its name, with the flags of up to two of its armies */
export function supplementImage(rulesetId: string, id: string) {
  const ruleset = getRuleset(rulesetId);
  const supplement = supplementIn(rulesetId, id);
  // One in private preview isn't named in a link's preview
  if (supplement?.preview) return pageCard({ kicker: "Army Builder", title: "Private preview" });
  const armies = supplement ? getNationsForSupplement(supplement.id) : [];
  const flags = [...new Set(armies.map((n) => n.flagFile ?? n.flagFiles?.[0]).filter((f): f is string => !!f))];
  return pageCard({
    kicker: `${ruleset.name} · ${plural(armies.length, "army list", "army lists")}`,
    title: supplement?.name ?? ruleset.name,
    flags: flags.slice(0, 2),
  });
}

/** Every army list of the rule set, built ahead of time so the installed app can save them all for use offline */
export function nationParams(rulesetId: string) {
  return allNationsFor(rulesetId).map((n) => ({ supplement: n.supplementId, nation: n.id }));
}

/** An army list's title and description (its builder page runs in the browser, so they're set in its layout) */
export function nationMetadata(rulesetId: string, supplementId: string, nationId: string): Metadata {
  const nation = getNation(nationId);
  const supplement = supplementIn(rulesetId, supplementId);
  if (!nation || !supplement || nation.supplementId !== supplement.id) return {};
  return pageMeta({
    title: `${nation.name} · ${supplement.name}`,
    description: `${nation.name}: a ${getRuleset(rulesetId).name} army list from ${supplement.name}. ${nation.blurb}`,
    path: nationHref(nation),
    noindex: !!supplement.preview,
  });
}

/** An army list's sharing image, so a shared list previews as its name, book and flag */
export function nationImage(rulesetId: string, nationId: string) {
  const ruleset = getRuleset(rulesetId);
  const nation = getNation(nationId);
  const supplement = nation ? supplementIn(rulesetId, nation.supplementId) : undefined;
  // One in private preview isn't named in a link's preview
  if (supplement?.preview) return pageCard({ kicker: "Army Builder", title: "Private preview" });
  const flags = nation?.flagFiles ?? (nation?.flagFile ? [nation.flagFile] : []);
  return pageCard({
    kicker: supplement ? `${ruleset.name} · ${supplement.name}` : ruleset.name,
    title: nation?.name ?? "Army list",
    flags,
  });
}
