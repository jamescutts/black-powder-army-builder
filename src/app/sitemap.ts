import type { MetadataRoute } from "next";
import { nationHref, nations, supplementHref, supplements } from "@/data";
import { RULES_PATH, RULESETS } from "@/data/rulesets";
import { battles, campaignsWithBattles } from "@/data/battles";
import { battleHref, campaignHref, HISTORICAL_FORCES_PATH } from "@/lib/forces";
import { SITE_URL } from "@/lib/meta";

// Every page worth finding: home, the rule sets, each rule set's picker, each supplement and each army.
// The docs and the old /builder redirects are left out.
export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${SITE_URL}/`, priority: 1 },
    { url: `${SITE_URL}${RULES_PATH}`, priority: 0.9 },
    ...RULESETS.map((r) => ({ url: `${SITE_URL}${r.href}`, priority: 0.9 })),
    { url: `${SITE_URL}${HISTORICAL_FORCES_PATH}`, priority: 0.7 },
    ...campaignsWithBattles().map((c) => ({ url: `${SITE_URL}${campaignHref(c.id)}`, priority: 0.6 })),
    ...battles.map((b) => ({ url: `${SITE_URL}${battleHref(b)}`, priority: 0.5 })),
    ...supplements.map((s) => ({ url: `${SITE_URL}${supplementHref(s)}`, priority: 0.7 })),
    ...nations.map((n) => ({ url: `${SITE_URL}${nationHref(n)}`, priority: 0.6 })),
  ];
}
