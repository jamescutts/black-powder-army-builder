// The site search's data: every rule set, supplement, army list and historical campaign and battle, with
// where it lives. Built once at build time and fetched by the search box the first time it opens, so the
// header doesn't carry every list.

import { supplements, nations, getSupplement, getNationsForSupplement, nationHref, supplementHref, upcomingSupplements } from "@/data";
import { RULESETS, getRuleset } from "@/data/rulesets";
import type { SearchEntry } from "@/lib/search";
import { battlesIn, campaigns, campaignsWithBattles, isPlanned, scheduleIn } from "@/data/battles";
import { battleHref, campaignHref, HISTORICAL_FORCES_PATH } from "@/lib/forces";

export const dynamic = "force-static";

export function GET() {
  const entries: SearchEntry[] = [
    ...RULESETS.map((r): SearchEntry => ({ k: "rules", t: r.name, d: r.blurb, h: r.href })),
    ...supplements.map((s): SearchEntry => {
      const count = getNationsForSupplement(s.id).length;
      return {
        k: "supplement",
        t: s.name,
        d: `${getRuleset(s.ruleset).name} · ${count} ${count === 1 ? "army list" : "army lists"}`,
        h: supplementHref(s),
        x: s.blurb,
      };
    }),
    // Books still to come, so searching for one says so, on its rule set's page
    ...upcomingSupplements.map((s): SearchEntry => {
      const ruleset = getRuleset(s.ruleset);
      return { k: "supplement", t: s.name, d: `${ruleset.name} · coming soon`, h: ruleset.href, x: s.blurb };
    }),
    ...nations.map((n): SearchEntry => {
      const supplement = getSupplement(n.supplementId);
      return {
        k: "nation",
        t: n.name,
        d: supplement?.name ?? "",
        h: nationHref(n),
        // Its book, description and author, so "Waterloo", "Wellington" or a list's author find it too
        x: [supplement?.name, n.blurb, n.attribution?.author].filter(Boolean).join(" "),
      };
    }),
    // Each campaign of historical forces, and each of its battles, with the forces' names and commanders so
    // "Picton" or "Bülow" finds the battle they fought in
    ...campaignsWithBattles().flatMap((c): SearchEntry[] => {
      const battles = battlesIn(c.id);
      return [
        { k: "historical", t: c.name, d: `Historical forces · ${c.dates}`, h: campaignHref(c.id), x: [c.subtitle ?? "", ...battles.map((b) => b.name)].join(" ") },
        ...battles.map((b): SearchEntry => ({
          k: "historical",
          t: b.name,
          d: `${c.name} · ${b.date}`,
          h: battleHref(b),
          x: [...b.forces, ...(b.toCome ?? [])].map((f) => `${f.name} ${f.formation ?? ""}`).join(" "),
        })),
        // Battles still to come, so searching for one says so, on its campaign's page
        ...scheduleIn(c.id)
          .filter(isPlanned)
          .map((b): SearchEntry => ({ k: "historical", t: b.name, d: `${c.name} · ${b.date} · coming soon`, h: campaignHref(c.id) })),
      ];
    }),
    // Campaigns still to come, on the Historical forces page
    ...campaigns
      .filter((c) => scheduleIn(c.id).length === 0)
      .map((c): SearchEntry => ({ k: "historical", t: c.name, d: `Historical forces · ${c.dates} · coming soon`, h: HISTORICAL_FORCES_PATH })),
  ];
  return Response.json(entries);
}
