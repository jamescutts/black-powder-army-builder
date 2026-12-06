import {
  byDate,
  supplements,
  nations,
  getNation,
  getNationsForSupplement,
  getSupplement,
  nationHref,
  nationsFor,
  supplementHref,
  supplementsFor,
  upcomingSupplementsFor,
} from "@/data";
import { campaignSummary, campaigns } from "@/data/battles";
import { RULESETS } from "@/data/rulesets";
import type { Nation } from "@/data/types";
import {
  HomeView,
  type HomeRuleset,
  type HomeSupplement,
} from "@/components/HomeView";
import { AppHome } from "@/components/AppHome";
import { AppSwitch } from "@/components/AppSwitch";
import { SITE_DESCRIPTION, pageMeta } from "@/lib/meta";

export const metadata = pageMeta({ description: SITE_DESCRIPTION, path: "/" });

// Each from a different nation, so no flag shows twice in the app callout's phone preview
const FEATURED_ARMIES = [
  "france",
  "russia",
  "austria",
  "bavaria",
  "grand-duchy-of-warsaw",
  "peninsular-british",
  "spanish",
  "prussians-1815",
];

// Counts and supplement summaries are worked out here, on the server, so the home page
// doesn't send every army list to the browser.
export default function HomePage() {
  const counts = {
    rulesets: RULESETS.length,
    supplements: supplements.length,
    armies: nations.length,
    unitTypes: nations.reduce((sum, n) => sum + n.units.length, 0),
  };
  // Each rule set's books in date order, the official books still to come among them, marked as coming
  const supplementSummaries: HomeSupplement[] = RULESETS.flatMap((r) =>
    byDate([
      ...supplementsFor(r.id).map((s) => ({
        year: s.year,
        id: s.id,
        name: s.name,
        blurb: s.blurb,
        ruleset: r.id,
        href: supplementHref(s),
        armies: getNationsForSupplement(s.id).length,
      })),
      ...upcomingSupplementsFor(r.id).map((s) => ({
        year: s.year,
        id: s.id,
        name: s.name,
        blurb: s.blurb,
        ruleset: r.id,
        href: r.href,
        armies: 0,
        soon: true,
      })),
    ]).map(({ year: _year, ...s }) => s),
  );

  const rulesets: HomeRuleset[] = RULESETS.map((r) => ({
    id: r.id,
    name: r.name,
    blurb: r.blurb,
    href: r.href,
    era: r.era,
    supplements: supplementsFor(r.id).length,
    upcoming: upcomingSupplementsFor(r.id).length,
    armies: nationsFor(r.id).length,
  }));
  const toHomeArmy = (n: Nation) => ({
    name: n.name,
    blurb: n.blurb,
    supplement: getSupplement(n.supplementId)?.name ?? "",
    flags: n.flagFiles ?? (n.flagFile ? [n.flagFile] : []),
    href: nationHref(n),
  });
  // A few well-known armies, for the app callout's phone preview
  const armies = FEATURED_ARMIES.map(getNation)
    .filter((n) => n !== undefined)
    .map(toHomeArmy);
  // The campaigns with forces to play, to link to directly, in the app and the browser alike
  const playable = campaigns.map(campaignSummary).filter((c) => c.forces > 0);
  // The app lists every army, book by book, to scroll through
  const allArmies = nations.map(toHomeArmy);

  // The installed app opens on its own home page, for getting back to an army; the browser's introduces the site
  return (
    <AppSwitch
      app={
        <AppHome
          rulesets={rulesets}
          supplements={supplementSummaries}
          armies={allArmies}
          campaigns={playable}
        />
      }
      browser={
        <HomeView
          counts={counts}
          rulesets={rulesets}
          supplements={supplementSummaries}
          armies={armies}
          campaigns={playable}
        />
      }
    />
  );
}
