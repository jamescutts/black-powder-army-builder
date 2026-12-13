import {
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
import { battles, battlesIn, campaignSummary, campaigns, eras } from "@/data/battles";
import { RULESETS } from "@/data/rulesets";
import type { Nation } from "@/data/types";
import {
  HomeView,
  type HomeAnniversary,
  type HomeArchiveForce,
  type HomeForthcoming,
  type HomeGeneral,
  type HomeForcesEra,
  type HomeRuleset,
  type HomeSupplement,
  type HomeTally,
} from "@/components/HomeView";
import { AppHome } from "@/components/AppHome";
import { AppSwitch } from "@/components/AppSwitch";
import { battleHref, forceHref } from "@/lib/forces";
import { portraitByName } from "@/lib/portraits";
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
  // Each rule set's books with army lists first, in date order, then the official books still to come, in date
  // order too, marked as coming
  const supplementSummaries: HomeSupplement[] = RULESETS.flatMap((r) =>
    [
      ...supplementsFor(r.id).map((s) => ({
        id: s.id,
        name: s.name,
        blurb: s.blurb,
        ruleset: r.id,
        href: supplementHref(s),
        armies: getNationsForSupplement(s.id).length,
      })),
      ...upcomingSupplementsFor(r.id).map((s) => ({
        id: s.id,
        name: s.name,
        blurb: s.blurb,
        ruleset: r.id,
        href: r.href,
        armies: 0,
        soon: true,
      })),
    ],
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
  // Every listed campaign by era, for the browser's slider of them, those still to come included
  const listed = new Set(campaigns.map((c) => c.id));
  const forceEras: HomeForcesEra[] = eras
    .map((e) => ({
      id: e.id,
      name: e.name,
      years: e.years,
      campaigns: e.campaigns
        .filter((c) => listed.has(c.id))
        .map((c) => {
          const summary = campaignSummary(c);
          const fought = battlesIn(c.id).filter((b) => b.forces.length > 0);
          // Its biggest few battles, in the order fought, for its card to list when opened
          const biggest = new Set([...fought].sort((a, b) => b.forces.length - a.forces.length).slice(0, 5));
          return {
            id: c.id,
            name: c.name,
            dates: c.dates,
            art: c.art,
            battles: fought.length,
            highlights: fought
              .filter((b) => biggest.has(b))
              .map((b) => ({ name: b.name, date: b.date, forces: b.forces.length, href: battleHref(b) })),
            forces: summary.forces,
            soon: summary.soon,
          };
        }),
    }))
    .filter((e) => e.campaigns.length > 0);
  // Every battle with forces by its first day and month, for the Gazette's anniversaries
  const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  const fought = battles.filter((b) => b.forces.length > 0);
  const anniversaries: HomeAnniversary[] = fought.flatMap((b) => {
    const day = /^(\d{1,2})(?:\s*[–-]\s*\d{1,2})?\s+([A-Z][a-z]+)/.exec(b.date);
    const year = /\d{4}/.exec(b.date);
    const month = day ? months.indexOf(day[2]) : -1;
    if (!day || !year || month < 0) return [];
    return [{ name: b.name, year: Number(year[0]), month, day: Number(day[1]), href: battleHref(b),
      forces: b.forces.length, ...(b.art ? { art: b.art } : {}) }];
  });
  const tally: HomeTally = {
    armies: rulesets.reduce((n, r) => n + r.armies, 0),
    rulesets: rulesets.length,
    battles: fought.length,
  };
  // Every famous general with a portrait, once each, for the Gazette's commander of the day
  const generalsSeen = new Set<string>();
  const generals: HomeGeneral[] = nations.flatMap((n) =>
    n.units.flatMap((u) =>
      (u.variants ?? []).flatMap((v) => {
        const who = v.who ?? v.name;
        const portrait = v.famous && v.name ? (v.portrait ?? portraitByName(v.name, n.id)) : undefined;
        if (!who || !portrait || generalsSeen.has(who)) return [];
        generalsSeen.add(who);
        return [{ name: v.name!, rating: v.staffRating ?? 8, ...(v.special?.[0] ? { rule: v.special[0] } : {}),
          list: n.name, href: nationHref(n), portrait }];
      }),
    ),
  );
  // The books still to come, each to its rule set's page
  const forthcoming: HomeForthcoming[] = RULESETS.flatMap((r) =>
    upcomingSupplementsFor(r.id).map((s) => ({ name: s.name, year: s.year ?? 0, ruleset: r.name, href: r.href })),
  );
  // A month of historical forces, one a day, spread evenly across every battle's
  const everyForce = fought.flatMap((b) => b.forces.map((f) => ({ b, f })));
  const step = Math.max(1, Math.floor(everyForce.length / 31));
  const archive: HomeArchiveForce[] = everyForce
    .filter((_, i) => i % step === 0)
    .slice(0, 31)
    .map(({ b, f }) => {
      const nation = getNation(f.nationId);
      const flag = f.flag ?? nation?.flagFiles?.[0] ?? nation?.flagFile;
      return {
        name: f.name,
        battle: b.name,
        year: Number(/\d{4}/.exec(b.date)?.[0] ?? 0),
        brigades: f.brigades.length,
        units: f.brigades.reduce((n, br) => n + (br.units?.length ?? 0), 0),
        summary: f.summary,
        href: forceHref(b, f),
        ...(flag && flag !== "-" ? { flag } : {}),
      };
    });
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
          rulesets={rulesets}
          supplements={supplementSummaries}
          armies={armies}
          eras={forceEras}
          anniversaries={anniversaries}
          builtOn={new Date().toISOString()}
          tally={tally}
          generals={generals}
          forthcoming={forthcoming}
          archive={archive}
        />
      }
    />
  );
}
