"use client";

import Link from "next/link";
import { type ReactNode, useEffect, useState } from "react";
import { Anchor, Box, Button, Card, Container, Group, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import {
  IconAlertTriangle,
  IconArrowRight,
  IconDeviceMobile,
  IconDownload,
  IconFileTypePdf,
  IconInfoCircle,
  IconPrinter,
  IconUserCircle,
} from "@tabler/icons-react";
import { ARTWORK } from "@/data/artwork";
import { artStyle } from "./artStyle";
import { useInstallApp } from "@/components/InstallApp";
import { AppCallout } from "@/components/AppCallout";
import { CampaignArt, CampaignSides } from "@/components/CampaignCard";
import type { CampaignSummary } from "@/data/battles";
import { campaignHref, HISTORICAL_FORCES_PATH } from "@/lib/forces";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";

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

function Hero({ savedCount }: { savedCount: number }) {
  const [src, setSrc] = useState(HERO.large);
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
      <div className="home-hero-shade" aria-hidden />

      <Container size="xl" className="home-hero-inner">
        <Stack className="home-hero-body" gap="md">
          <Text className="home-hero-kicker" fw={600} size="sm" tt="uppercase">
            Tabletop wargame army lists
          </Text>
          <Title order={1} className="home-hero-title">
            Build your army lists
          </Title>
          <Text className="home-hero-lead" size="lg">
            For Warlord Games&apos; Hail Caesar, Pike &amp; Shotte and Black Powder: pick an army from the books and build
            your list, checked against their limits as you go.
          </Text>
          <Group gap="sm" mt="xs">
            <Button
              component={Link}
              href="#rule-sets"
              size="md"
              className="home-hero-primary"
              rightSection={<IconArrowRight size={18} />}
            >
              Choose a rule set
            </Button>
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
          </Group>
          {installHelp}
        </Stack>
      </Container>

      <Anchor href={HERO.page} target="_blank" rel="noopener" className="home-hero-credit" size="xs">
        Blücher Crossing the Rhine at Kaub, Wilhelm Camphausen · public domain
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
        <Text size="xs" fw={600} tt="uppercase" className="home-kicker">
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

/* ---- How it works: four steps, each shown with a small drawing of that part of the site ---- */

function Step({ n, title, children, art }: { n: number; title: string; children: ReactNode; art: ReactNode }) {
  return (
    <div className="how-step">
      <div className="how-art" aria-hidden>
        {art}
      </div>
      {/* The number in a column of its own, so every step's title and text start on the same line */}
      <div className="how-caption">
        <span className="how-number">{n}</span>
        <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8" className="how-title">
          {title}
        </Text>
        <Text size="sm" c="brown.9" className="how-text">
          {children}
        </Text>
      </div>
    </div>
  );
}

// A few lines of a real French 1812 army from A Clash of Eagles, with its units' points from the list, and the
// issue the builder raises for it: a Heavy Cavalry Brigade with only one Infantry Brigade
const SAMPLE_ROSTER = [
  { brigade: "Infantry Brigade", units: [{ name: "French Line Infantry", n: 3, points: 114 }, { name: "French Light Infantry", n: 1, points: 41 }] },
  { brigade: "Heavy Cavalry Brigade", units: [{ name: "Cuirassier", n: 2, points: 116 }] },
];
const SAMPLE_ISSUE = "Heavy Cavalry Brigade: Requires at least 2 × Infantry Brigade (have 1)";
const SAMPLE_TOTAL = SAMPLE_ROSTER.flatMap((b) => b.units).reduce((sum, u) => sum + u.points, 0);

function HowItWorks({ rulesets, armies }: { rulesets: HomeRuleset[]; armies: HomeArmy[] }) {
  const picked = rulesets.find((r) => r.id === "black-powder") ?? rulesets[0];
  return (
    <>
      <BandHeading kicker="How it works" title="Four steps to an army ready to play">
        No spreadsheets or sums. Choose your units and Army Builder keeps track of the points and the rules for you.
      </BandHeading>
      <div className="how-steps">
        <Step
          n={1}
          title="Pick your rules"
          art={
            <div className="how-stack">
              {rulesets.map((r) => (
                <div key={r.id} className="how-row" data-active={r.id === picked?.id || undefined}>
                  <b>{r.name}</b>
                  <small>{r.era}</small>
                </div>
              ))}
            </div>
          }
        >
          Hail Caesar, Pike &amp; Shotte or Black Powder, then the war you want to fight.
        </Step>
        <Step
          n={2}
          title="Choose your army"
          art={
            <div className="how-stack">
              {armies.slice(0, 3).map((a, i) => (
                <div key={a.href} className="how-row how-army" data-active={i === 0 || undefined}>
                  {a.flags[0] && <img src={a.flags[0]} alt="" />}
                  <span>
                    <b>{a.name}</b>
                    <small>{a.supplement}</small>
                  </span>
                </div>
              ))}
            </div>
          }
        >
          Every army comes with its own brigades, units and points, ready to pick from.
        </Step>
        <Step
          n={3}
          title="Build it, checked as you go"
          art={
            <div className="how-roster">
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
              <div className="how-roster-issue">
                <IconAlertTriangle size={12} />
                <span>{SAMPLE_ISSUE}</span>
              </div>
              <div className="how-roster-total">
                <span>Total</span>
                <span>{SAMPLE_TOTAL} pts</span>
              </div>
            </div>
          }
        >
          Points add up as you go, and anything that breaks the army&apos;s limits is flagged, with why.
        </Step>
        <Step
          n={4}
          title="Print it or take it with you"
          art={
            <div className="how-out">
              <div className="how-sheet">
                <b>Davout&apos;s I Corps</b>
                <i />
                <i />
                <i />
                <i className="short" />
              </div>
              <div className="how-out-actions">
                <span>
                  <IconPrinter size={13} /> Print
                </span>
                <span>
                  <IconFileTypePdf size={13} /> PDF
                </span>
                <span>
                  <IconDeviceMobile size={13} /> App
                </span>
                <span>
                  <IconUserCircle size={13} /> Account
                </span>
              </div>
            </div>
          }
        >
          Print your roster or save it as a PDF, or{" "}
          <Anchor href="#the-app" c="brown.7" inherit>
            install the app
          </Anchor>{" "}
          and have your armies with you at the table.{" "}
          <Anchor component={Link} href="/sign-in" c="brown.7" inherit>
            Sign in
          </Anchor>{" "}
          and they&apos;re kept in your account, on every device you use.
        </Step>
      </div>
    </>
  );
}

/** A painting across the top of a card, or a plain tinted band where there isn't one yet */
function CardPhoto({ id }: { id: string }) {
  const art = ARTWORK[id];
  return (
    <div className="home-card-photo" data-empty={!art || undefined}>
      {art && <img src={art.src} alt={`${art.title}, ${art.artist}`} loading="lazy" style={artStyle(art)} />}
    </div>
  );
}

/** A rule set's card: its painting and name, opening its page, then its books with army lists, each opening its own */
function RulesetCard({ r, books }: { r: HomeRuleset; books: HomeSupplement[] }) {
  const ready = books.filter((b) => !b.soon);
  const soon = books.length - ready.length;
  return (
    <Card withBorder radius="md" padding={0} className="picker-card home-card saved-list-card">
      <CardPhoto id={r.id} />
      <Stack gap={6} p="lg" style={{ flex: 1 }}>
        <Text size="xs" c="dimmed" fw={600}>
          {r.era}
        </Text>
        {/* The card's link: it covers the whole card (see .saved-list-link); the books' own links sit above it */}
        <Link href={r.href} className="saved-list-link">
          <Text ff="heading" fw={600} fz={26} lh={1.2} c="brown.8">
            {r.name}
          </Text>
        </Link>
        <Text size="sm" c="dimmed" fw={600}>
          {plural(r.armies, "army list", "army lists")}
        </Text>
        <Box component="ul" className="home-card-books">
          {ready.map((b) => (
            <li key={b.id}>
              <Anchor component={Link} href={b.href} size="sm" c="brown.8">
                {b.name}
              </Anchor>
            </li>
          ))}
        </Box>
        {soon > 0 && (
          <Text size="xs" c="dimmed" mt="auto" pt={4}>
            {plural(soon, "more book", "more books")} coming soon
          </Text>
        )}
      </Stack>
    </Card>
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
  /** A few armies, for the drawings of the builder and the app */
  armies: HomeArmy[];
  /** The campaigns with forces to play, to link to directly */
  campaigns: CampaignSummary[];
}) {
  const savedCount = useSavedCount();
  return (
    <Stack gap={0} className="home-bands">
      <Hero savedCount={savedCount} />

      <Band>
        <HowItWorks rulesets={rulesets} armies={armies} />
      </Band>

      <Band id="rule-sets" tone="tint">
        <BandHeading kicker={plural(rulesets.length, "rule set", "rule sets")} title="Choose a rule set">
          Start with the rules you play, or go straight to one of their books.
        </BandHeading>
        <SimpleGrid cols={{ base: 1, sm: rulesets.length }} spacing="md">
          {rulesets.map((r) => (
            <RulesetCard key={r.id} r={r} books={supplements.filter((s) => s.ruleset === r.id)} />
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
