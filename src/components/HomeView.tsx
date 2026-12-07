"use client";

import Link from "next/link";
import { type ReactNode, useEffect, useState } from "react";
import { Anchor, Box, Button, Card, Container, Group, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import { IconAlertTriangle, IconArrowRight, IconDownload, IconInfoCircle } from "@tabler/icons-react";
import { ARTWORK } from "@/data/artwork";
import { artStyle } from "./artStyle";
import { useInstallApp } from "@/components/InstallApp";
import { AppCallout } from "@/components/AppCallout";
import { CampaignArt, CampaignSides } from "@/components/CampaignCard";
import type { CampaignSummary } from "@/data/battles";
import { campaignHref, HISTORICAL_FORCES_PATH } from "@/lib/forces";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";
import { RULES_PATH } from "@/data/rulesets";

export interface HomeRuleset {
  id: string;
  name: string;
  blurb: string;
  href: string;
  /** The kind of warfare it covers, e.g. "Horse and musket" */
  era: string;
  supplements: number;
  /** Its official books still to come */
  upcoming: number;
  armies: number;
}

export interface HomeSupplement {
  id: string;
  name: string;
  blurb: string;
  /** The rule set it's written for, by id */
  ruleset: string;
  /** Its page, or for a book still to come, its rule set's */
  href: string;
  armies: number;
  /** An official book still to come: no army lists or page yet */
  soon?: boolean;
}

/** An army to link to directly from the home page */
export interface HomeArmy {
  name: string;
  blurb: string;
  supplement: string;
  flags: string[];
  href: string;
}

// Wilhelm Camphausen's Blücher Crossing the Rhine at Kaub (1859), public domain; the 960px one is the fallback.
// The app's home page (AppHome) shows it too.
export const HERO = {
  large:
    "/art/wilhelm-camphausen-bluchers-rheinubergang-bei-kaub-1920.jpg",
  small:
    "/art/wilhelm-camphausen-bluchers-rheinubergang-bei-kaub-960.jpg",
  page: "https://commons.wikimedia.org/wiki/File:Wilhelm_Camphausen,_Bl%C3%BCchers_Rhein%C3%BCbergang_bei_Kaub.jpg",
};

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

// Each rule set's span of history, for the hero's timeline and the rule set cards, by id. Its share of the
// timeline is rough, so the three read as a line through history without Hail Caesar's millennia swamping it.
const PERIODS: Record<string, { dates: string; span: number }> = {
  "hail-caesar": { dates: "3000 BC – AD 1487", span: 2 },
  "pike-and-shotte": { dates: "1500 – 1700", span: 1 },
  "black-powder": { dates: "1700 – 1900", span: 1 },
};

function Hero({ savedCount, rulesets }: { savedCount: number; rulesets: HomeRuleset[] }) {
  const [src, setSrc] = useState(HERO.large);
  // The timeline's period under the pointer (or keyboard focus): its painting fades in behind the hero. The
  // paintings are only fetched once the timeline is first reached for, not with the page.
  const [shown, setShown] = useState<string | null>(null);
  const [armed, setArmed] = useState(false);
  const shownArt = shown ? ARTWORK[shown] : undefined;
  // Offered beside the main button only where the browser can install the site
  const { mode: installMode, install, help: installHelp } = useInstallApp();

  return (
    <Box component="section" className="home-hero">
      {/* Plain img: the file is served by Wikimedia, not optimised through Next */}
      <img
        src={src}
        alt=""
        className="home-hero-image"
        fetchPriority="high"
        onError={() => src !== HERO.small && setSrc(HERO.small)}
      />
      {armed &&
        rulesets.map((r) => {
          const art = ARTWORK[r.id];
          return (
            art && (
              <img
                key={r.id}
                src={art.src}
                alt=""
                className="home-hero-image home-hero-era-image"
                data-shown={shown === r.id || undefined}
                style={artStyle(art)}
              />
            )
          );
        })}
      <div className="home-hero-shade" aria-hidden />

      <Container size="xl" className="home-hero-inner">
        {/* The words on the left, the way in on the right, level with the foot of them */}
        <div className="home-hero-row">
          <Stack className="home-hero-body" gap="md">
            <Text className="home-hero-kicker" fw={600} size="sm" tt="uppercase">
              Tabletop wargame army lists
            </Text>
            <Title order={1} className="home-hero-title">
              Build your army lists
            </Title>
            <Text className="home-hero-lead" size="lg">
              For Warlord Games&apos; Hail Caesar, Pike &amp; Shotte and Black Powder: pick an army from the books and
              build your list, checked against their limits as you go.
            </Text>
            {installHelp}
          </Stack>
          <Group gap="sm" className="home-hero-actions">
            {/* Someone back with armies saved goes straight to them */}
            {savedCount > 0 ? (
              <Button component={Link} href="/armies" size="md" variant="outline" className="home-hero-secondary">
                Your armies ({savedCount})
              </Button>
            ) : (
              installMode && (
                <Button
                  size="md"
                  variant="outline"
                  className="home-hero-secondary"
                  leftSection={<IconDownload size={18} />}
                  onClick={install}
                >
                  Install the app
                </Button>
              )
            )}
            <Button
              component={Link}
              href={RULES_PATH}
              size="md"
              className="home-hero-primary"
              rightSection={<IconArrowRight size={18} />}
            >
              Start building
            </Button>
          </Group>
        </div>

        {/* The rule sets as a line through history, each a way in */}
        <nav
          className="home-timeline"
          aria-label="Rule sets by period"
          onPointerEnter={() => setArmed(true)}
          onFocus={() => setArmed(true)}
        >
          {rulesets.map((r) => (
            <Link
              key={r.id}
              href={r.href}
              className="home-timeline-era"
              style={{ flexGrow: PERIODS[r.id]?.span ?? 1 }}
              onPointerEnter={() => setShown(r.id)}
              onPointerLeave={() => setShown(null)}
              onFocus={() => setShown(r.id)}
              onBlur={() => setShown(null)}
            >
              <span className="home-timeline-dates">{PERIODS[r.id]?.dates ?? r.era}</span>
              <span className="home-timeline-name">{r.name}</span>
              <span className="home-timeline-count">{plural(r.armies, "army list", "army lists")}</span>
            </Link>
          ))}
        </nav>
      </Container>

      {/* Whichever painting is showing */}
      <Anchor href={shownArt?.page ?? HERO.page} target="_blank" rel="noopener" className="home-hero-credit" size="xs">
        {shownArt ? `${shownArt.title}, ${shownArt.artist}` : "Blücher Crossing the Rhine at Kaub, Wilhelm Camphausen"} · public
        domain
      </Anchor>
    </Box>
  );
}

/** A section running the full window width, its content lined up with the header */
function Band({
  id,
  tone,
  children,
}: {
  id?: string;
  tone?: "tint" | "ink";
  children: React.ReactNode;
}) {
  return (
    <Box component="section" id={id} className="home-band" data-tone={tone}>
      <Container size="xl">{children}</Container>
    </Box>
  );
}

/** A band's heading: a small label over the title, and a line or two under it */
function BandHeading({ kicker, title, children, link }: { kicker: string; title: string; children?: ReactNode; link?: ReactNode }) {
  return (
    <Group justify="space-between" align="flex-end" gap="md" mb="xl">
      <Stack gap={6}>
        <Text fz={13} fw={700} tt="uppercase" className="home-kicker">
          {kicker}
        </Text>
        <Title order={2} c="brown.8">
          {title}
        </Title>
        {children && (
          <Text style={{ lineHeight: 1.6 }} maw="60ch">
            {children}
          </Text>
        )}
      </Stack>
      {link}
    </Group>
  );
}

/* ---- How it works: the steps beside an army as the builder shows it ---- */

// A few lines of a real French 1812 army from A Clash of Eagles, with its units' points from the list (the three
// line battalions make a regiment, which may take a Regimental Battery), and the issue the builder raises for it:
// a Heavy Cavalry Brigade with only one Infantry Brigade
const SAMPLE_ARMY = { name: "Davout's I Corps", list: "The French 1812", flag: "/flags/france.svg" };
const SAMPLE_ROSTER = [
  { brigade: "Infantry Brigade", units: [{ name: "French Line Infantry", n: 3, points: 114 }, { name: "French Light Infantry", n: 1, points: 41 }, { name: "Regimental Battery", n: 1, points: 19 }] },
  { brigade: "Heavy Cavalry Brigade", units: [{ name: "Cuirassier", n: 2, points: 116 }] },
];
const SAMPLE_ISSUE = "Heavy Cavalry Brigade: Requires at least 2 × Infantry Brigade (have 1)";
// Its army commander, as the list has him, with his portrait from the site's own (data/commander-portraits.json)
const SAMPLE_COMMANDER = {
  name: "Marshal Davout",
  rating: "Staff Rating 9",
  points: 150,
  portrait: "/portraits/louis-nicolas-davout-250.jpg",
};
const SAMPLE_TOTAL =
  SAMPLE_COMMANDER.points + SAMPLE_ROSTER.flatMap((b) => b.units).reduce((sum, u) => sum + u.points, 0);

const STEPS: { title: string; body: ReactNode }[] = [
  { title: "Pick your rules", body: "Hail Caesar, Pike & Shotte or Black Powder, then the war you want to fight." },
  { title: "Choose your army", body: "Every army comes with its own brigades, units and points, ready to pick from." },
  {
    title: "Build it, checked as you go",
    body: "Points add up as you go, and anything that breaks the army's limits is flagged, with why.",
  },
  {
    title: "Print it or take it with you",
    body: (
      <>
        Print your roster or save it as a PDF, or{" "}
        <Anchor href="#the-app" c="brown.7" inherit>
          install the app
        </Anchor>
        .{" "}
        <Anchor component={Link} href="/sign-in" c="brown.7" inherit>
          Sign in
        </Anchor>{" "}
        and your armies are kept in your account, on every device you use.
      </>
    ),
  },
];

/** The roster as the builder shows it, a little tilted, as if picked up off the table. Decorative. */
function SampleRoster() {
  return (
    <div className="how-roster" aria-hidden>
      <div className="how-roster-head">
        <img src={SAMPLE_ARMY.flag} alt="" />
        <b>{SAMPLE_ARMY.name}</b>
        <small>{SAMPLE_ARMY.list}</small>
      </div>
      <div className="how-roster-body">
        <div className="how-roster-commander">
          <img src={SAMPLE_COMMANDER.portrait} alt="" />
          <span>
            <b>{SAMPLE_COMMANDER.name}</b>
            <small>Army commander · {SAMPLE_COMMANDER.rating}</small>
          </span>
          <span className="how-roster-points">{SAMPLE_COMMANDER.points}</span>
        </div>
        {SAMPLE_ROSTER.map((b) => (
          <div key={b.brigade}>
            <div className="how-roster-brigade">{b.brigade}</div>
            {b.units.map((u) => (
              <div key={u.name} className="how-roster-unit">
                <span>
                  {u.name}
                  {u.n > 1 && <small> ×{u.n}</small>}
                </span>
                <span>{u.points}</span>
              </div>
            ))}
          </div>
        ))}
        <div className="how-roster-total">
          <span>2 brigades</span>
          <span>{SAMPLE_TOTAL} pts total</span>
        </div>
        <div className="how-roster-issue">
          <b>
            <IconAlertTriangle size={14} /> 1 thing to fix
          </b>
          <span>{SAMPLE_ISSUE}</span>
        </div>
      </div>
    </div>
  );
}

function HowItWorks() {
  return (
    <div className="how">
      <div>
        <BandHeading kicker="How it works" title="Four steps to an army ready to play">
          No spreadsheets or sums. Choose your units and Army Builder keeps track of the points and the rules for you.
        </BandHeading>
        <ol className="how-steps">
          {STEPS.map((s, i) => (
            <li key={s.title} className="how-step">
              <span className="how-number">{i + 1}</span>
              <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8" className="how-title">
                {s.title}
              </Text>
              <Text c="brown.9" className="how-text">
                {s.body}
              </Text>
            </li>
          ))}
        </ol>
      </div>
      <div className="how-stage">
        <div className="how-sheet" aria-hidden="true">
          <b>{SAMPLE_ARMY.name}</b>
          <small>
            {SAMPLE_ARMY.list} · {SAMPLE_TOTAL} pts
          </small>
          {Array.from({ length: 8 }, (_, i) => (
            <i key={i} />
          ))}
        </div>
        <SampleRoster />
      </div>
    </div>
  );
}

/**
 * A rule set as a door: its painting, tall, with its period, name and army lists over the foot of it, then
 * its books with army lists, each opening its own page
 */
function RulesetDoor({ r, books }: { r: HomeRuleset; books: HomeSupplement[] }) {
  const art = ARTWORK[r.id];
  const ready = books.filter((b) => !b.soon);
  const soon = books.length - ready.length;
  return (
    <div className="home-door saved-list-card">
      {art && <img src={art.src} alt={`${art.title}, ${art.artist}`} loading="lazy" style={artStyle(art)} />}
      <div className="home-door-body">
        <span className="home-door-era">{PERIODS[r.id]?.dates ?? r.era}</span>
        {/* The door's link: it covers the whole door (see .saved-list-link); the books' own links sit above it */}
        <Link href={r.href} className="saved-list-link home-door-name">
          {r.name}
        </Link>
        <span className="home-door-count">{plural(r.armies, "army list", "army lists")}</span>
        <ul className="home-door-books">
          {ready.map((b) => (
            <li key={b.id}>
              <Link href={b.href}>{b.name}</Link>
            </li>
          ))}
          {/* The books still to come, as the last of the list, so the button below stands alone */}
          {soon > 0 && <li className="home-door-soon">{plural(soon, "more book", "more books")} coming soon</li>}
        </ul>
        <span className="home-door-go">
          Build an army <IconArrowRight size={16} aria-hidden />
        </span>
      </div>
    </div>
  );
}

/** A campaign in brief: a strip of its painting, then its name, dates and sides' flags, opening its page */
function CampaignTile({ c }: { c: CampaignSummary }) {
  return (
    <Card withBorder radius="md" padding={0} className="picker-card home-card saved-list-card">
      <CampaignArt art={c.art} short />
      <Stack gap={2} p="md" style={{ flex: 1 }}>
        <Link href={campaignHref(c.id)} className="saved-list-link">
          <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8">
            {c.name}
          </Text>
        </Link>
        <Text size="sm" fw={600} c="dimmed">
          {c.dates}
        </Text>
        {c.sides && (
          <Box mt="auto" pt="sm">
            <CampaignSides sides={c.sides} />
          </Box>
        )}
      </Stack>
    </Card>
  );
}

/** How many armies are saved in this browser, once read after mount */
function useSavedCount(): number {
  const [count, setCount] = useState(0);
  useEffect(() => {
    const refresh = () => setCount(listSaved().length);
    refresh();
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    window.addEventListener("storage", refresh);
    return () => {
      window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
      window.removeEventListener("storage", refresh);
    };
  }, []);
  return count;
}

/**
 * The browser's home page: what the site does, then the rule sets to start from, the app, and the historical
 * campaigns. Each book's and campaign's full description is on its own page, so here they're just a way in.
 */
export function HomeView({
  rulesets,
  supplements,
  armies,
  campaigns,
}: {
  rulesets: HomeRuleset[];
  supplements: HomeSupplement[];
  /** A few armies, for the app callout's phone preview */
  armies: HomeArmy[];
  /** The campaigns with forces to play, to link to directly */
  campaigns: CampaignSummary[];
}) {
  const savedCount = useSavedCount();
  return (
    <Stack gap={0} className="home-bands">
      <Hero savedCount={savedCount} rulesets={rulesets} />

      <Band>
        <HowItWorks />
      </Band>

      <Band id="rule-sets" tone="tint">
        <BandHeading kicker={plural(rulesets.length, "rule set", "rule sets")} title="Which war are you fighting?">
          Start with the rules you play, or go straight to one of their books.
        </BandHeading>
        <SimpleGrid cols={{ base: 1, sm: rulesets.length }} spacing="md">
          {rulesets.map((r) => (
            <RulesetDoor key={r.id} r={r} books={supplements.filter((s) => s.ruleset === r.id)} />
          ))}
        </SimpleGrid>
        {/* A word where Warlord Games' rule sets are named, in the red of the app's disclaimer card; the full
            disclaimer is in the footer */}
        <div className="app-fan-card home-unofficial">
          <IconInfoCircle size={18} aria-hidden />
          <p className="app-fan-card-text">
            <b>Unofficial fan tool.</b> Army Builder isn&apos;t affiliated with Warlord Games, and you&apos;ll still need
            the books to play.
          </p>
        </div>
      </Band>

      {/* What the installed app gets you, and how to install it */}
      <Band id="the-app" tone="ink">
        <AppCallout armies={armies} tone="ink" />
      </Band>

      {campaigns.length > 0 && (
        <Band>
          <BandHeading
            kicker="Historical forces"
            title="Or start from a historical campaign"
            link={
              <Anchor component={Link} href={HISTORICAL_FORCES_PATH} size="sm" c="brown.7" fw={600}>
                All campaigns →
              </Anchor>
            }
          >
            Divisions as they fought, from real orders of battle. Open one as a list of your own and change it as you
            like.
          </BandHeading>
          <SimpleGrid cols={{ base: 1, sm: 2, md: 3 }} spacing="md">
            {campaigns.map((c) => (
              <CampaignTile key={c.id} c={c} />
            ))}
          </SimpleGrid>
        </Band>
      )}
    </Stack>
  );
}
