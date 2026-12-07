import { nations, supplements } from "@/data";
import { RULESETS } from "@/data/rulesets";
import { SAMPLE_ARMY, SAMPLE_COMMANDER, SAMPLE_ISSUE, SAMPLE_ROSTER } from "@/data/sampleArmy";
import { SITE_IMAGE } from "@/lib/meta";
import { OG_SIZE, OG_TYPE, siteCard } from "@/lib/og";

// The site's sharing image, used by every page without its own: the name, what it's for, and the home page's
// sample army as the builder shows it
export const alt = SITE_IMAGE.alt;
export const size = OG_SIZE;
export const contentType = OG_TYPE;

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

export default function Image() {
  return siteCard({
    tagline: "Points calculators for tabletop wargame army lists",
    rulesets: RULESETS.map((r) => r.name),
    stats: `${plural(nations.length, "army list", "army lists")} from ${plural(supplements.length, "supplement", "supplements")}`,
    roster: {
      ...SAMPLE_ARMY,
      commander: SAMPLE_COMMANDER,
      brigades: SAMPLE_ROSTER,
      issue: SAMPLE_ISSUE,
    },
  });
}
