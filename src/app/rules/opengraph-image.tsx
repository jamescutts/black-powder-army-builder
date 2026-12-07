import { nations } from "@/data";
import { ARTWORK } from "@/data/artwork";
import { PERIODS, RULESETS } from "@/data/rulesets";
import { OG_SIZE, OG_TYPE, panelsCard } from "@/lib/og";

// The Rules page's sharing image: each rule set's painting from the home page, side by side, with its span of history
export const alt = "Army Builder's rule sets, Hail Caesar, Pike & Shotte and Black Powder, each with a painting of its period";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export default function Image() {
  return panelsCard({
    kicker: `${nations.length} army lists`,
    title: "Choose your rules",
    panels: RULESETS.map((r) => ({ art: ARTWORK[r.id], name: r.name, line: PERIODS[r.id]?.dates ?? r.era })),
  });
}
