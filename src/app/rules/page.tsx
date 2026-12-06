import type { Metadata } from "next";
import { RulesPicker } from "@/components/RulesPicker";
import { nationsFor, supplementsFor, upcomingSupplementsFor } from "@/data";
import { RULES_PATH, RULESETS } from "@/data/rulesets";
import { pageMeta } from "@/lib/meta";

export const metadata: Metadata = pageMeta({
  title: "Rules",
  description: `Points calculators for ${RULESETS.map((r) => r.name).join(", ")} army lists. Choose a rule set, then a supplement and an army.`,
  path: RULES_PATH,
});

// Counted here, on the server, so the page doesn't send every army list to the browser
export default function RulesPage() {
  return (
    <RulesPicker
      rulesets={RULESETS.map((r) => ({
        id: r.id,
        name: r.name,
        era: r.era,
        blurb: r.blurb,
        href: r.href,
        supplements: supplementsFor(r.id).length,
        upcoming: upcomingSupplementsFor(r.id).length,
        armies: nationsFor(r.id).length,
      }))}
    />
  );
}
