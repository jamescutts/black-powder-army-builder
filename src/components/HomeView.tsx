"use client";

import Link from "next/link";
import { type ReactNode, useEffect, useRef, useState } from "react";
import { ActionIcon, Anchor, Badge, Box, Button, Card, Container, Grid, Group, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import { IconArrowRight, IconChevronLeft, IconChevronRight, IconDownload } from "@tabler/icons-react";
import { ARTWORK } from "@/data/artwork";
import { artStyle } from "./artStyle";
import { useInstallApp } from "@/components/InstallApp";
import { AppCallout } from "@/components/AppCallout";
import { CampaignCard } from "@/components/CampaignCard";
import type { CampaignSummary } from "@/data/battles";
import { HISTORICAL_FORCES_PATH } from "@/lib/forces";

export interface HomeCounts {
  rulesets: number;
  supplements: number;
  armies: number;
  unitTypes: number;
}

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

function Hero({ counts }: { counts: HomeCounts }) {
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
            <span className="home-hero-asterisk" aria-hidden>
              *
            </span>
          </Title>
          <Text className="home-hero-lead" size="lg">
            Pick a rule set and an army, then build your list. Army Builder checks it against the book&apos;s limits,
            totals your points as you go, and prints or saves your roster as a PDF.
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
            {installMode && (
              <Button
                size="md"
                variant="outline"
                className="home-hero-secondary"
                leftSection={<IconDownload size={18} />}
                onClick={install}
              >
                Install the app
              </Button>
            )}
          </Group>
          {installMode && (
            <Text size="sm" className="home-hero-note">
              Installed, it works with no signal, so your armies are there at the club or a show.
            </Text>
          )}
          {installHelp}
        </Stack>

        <Group className="home-hero-stats" gap="xl" wrap="wrap">
          <Stat value={counts.rulesets} label={counts.rulesets === 1 ? "rule set" : "rule sets"} />
          <Stat value={counts.supplements} label={counts.supplements === 1 ? "supplement" : "supplements"} />
          <Stat value={counts.armies} label={counts.armies === 1 ? "army list" : "army lists"} />
          <Stat value={counts.unitTypes} label={counts.unitTypes === 1 ? "unit type" : "unit types"} />
        </Group>
      </Container>

      <Anchor href={HERO.page} target="_blank" rel="noopener" className="home-hero-credit" size="xs">
        Blücher Crossing the Rhine at Kaub, Wilhelm Camphausen · public domain
      </Anchor>
    </Box>
  );
}

function Stat({ value, label }: { value: number; label: string }) {
  return (
    <div>
      <Text className="home-hero-stat" ff="heading" fw={600} lh={1}>
        {value.toLocaleString("en-GB")}
      </Text>
      <Text size="sm" className="home-hero-stat-label">
        {label}
      </Text>
    </div>
  );
}

/** A section running the full window width, its content lined up with the header */
function Band({ id, tone, children }: { id?: string; tone?: "tint"; children: React.ReactNode }) {
  return (
    <Box component="section" id={id} className="home-band" data-tone={tone}>
      <Container size="xl">{children}</Container>
    </Box>
  );
}

interface Feature {
  count: string;
  title: string;
  body: string;
  points?: string[];
  /** Where its button goes; no button when left out, where its cards are the way on */
  href?: string;
  cta?: string;
}

/** A section introducing one part of the site, as on Fleet Ledger: what it is on the left, what you can do on the right, then cards */
function FeatureSection({ f, children }: { f: Feature; children: React.ReactNode }) {
  return (
    <Stack gap="xl">
      <Grid gap="xl" align="flex-end">
        <Grid.Col span={{ base: 12, md: 7 }}>
          <Stack gap={6}>
            <Text size="xs" c="dimmed" fw={600} tt="uppercase">
              {f.count}
            </Text>
            <Title order={2} c="brown.8">
              {f.title}
            </Title>
            <Text style={{ lineHeight: 1.6 }} maw="62ch">
              {f.body}
            </Text>
          </Stack>
        </Grid.Col>
        <Grid.Col span={{ base: 12, md: 5 }}>
          <Group justify={f.points && f.href ? "space-between" : f.points ? "flex-start" : "flex-end"} align="flex-end" gap="md">
            {f.points && (
              <Box component="ul" className="home-card-points">
                {f.points.map((p) => (
                  <li key={p}>
                    <Text size="sm" c="dimmed" span>
                      {p}
                    </Text>
                  </li>
                ))}
              </Box>
            )}
            {f.href && (
              <Button component={Link} href={f.href} color="brown.7" rightSection={<IconArrowRight size={18} />}>
                {f.cta}
              </Button>
            )}
          </Group>
        </Grid.Col>
      </Grid>
      {children}
    </Stack>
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

function RulesetCard({ r }: { r: HomeRuleset }) {
  return (
    <Card component={Link} href={r.href} withBorder radius="md" padding={0} className="picker-card home-card">
      <CardPhoto id={r.id} />
      <Stack gap={6} p="lg" style={{ flex: 1 }}>
        <Text size="xs" c="dimmed" fw={600}>
          {r.era}
        </Text>
        <Text ff="heading" fw={600} fz={26} lh={1.2} c="brown.8">
          {r.name}
        </Text>
        <Text style={{ lineHeight: 1.6 }}>{r.blurb}</Text>
        <Text size="sm" c="dimmed" fw={600} mt={4}>
          {r.supplements > 0
            ? `${plural(r.supplements, "supplement", "supplements")} · ${plural(r.armies, "army list", "army lists")}`
            : `${plural(r.upcoming, "supplement", "supplements")} coming soon`}
        </Text>
      </Stack>
    </Card>
  );
}

/**
 * A row of cards, three across (four with `across={4}`; two on a tablet, one and the edge of the next on a phone),
 * scrolled sideways for the rest, with buttons beside its heading to step through them when they don't all fit
 */
function Shelf({
  heading,
  link,
  label,
  across = 3,
  children,
}: {
  heading: ReactNode;
  link: ReactNode;
  /** What the cards are, for the buttons' labels, e.g. "Pike & Shotte supplements" */
  label: string;
  across?: 3 | 4;
  children: ReactNode;
}) {
  const shelf = useRef<HTMLDivElement>(null);
  const [edges, setEdges] = useState({ start: true, end: true });

  useEffect(() => {
    const el = shelf.current;
    if (!el) return;
    const update = () =>
      setEdges({ start: el.scrollLeft <= 1, end: el.scrollLeft + el.clientWidth >= el.scrollWidth - 1 });
    update();
    el.addEventListener("scroll", update, { passive: true });
    const resize = new ResizeObserver(update);
    resize.observe(el);
    return () => {
      el.removeEventListener("scroll", update);
      resize.disconnect();
    };
  }, []);

  // A page at a time; the snap points line the next card up at the start
  function step(direction: 1 | -1) {
    const el = shelf.current;
    if (el) el.scrollBy({ left: direction * el.clientWidth, behavior: "smooth" });
  }

  const overflows = !(edges.start && edges.end);
  return (
    <Stack gap="sm">
      <Group justify="space-between" align="flex-end" gap="sm">
        {heading}
        <Group gap="sm" align="center">
          {link}
          {overflows && (
            <Group gap={4} visibleFrom="sm">
              <ActionIcon variant="default" radius="xl" onClick={() => step(-1)} disabled={edges.start} aria-label={`Earlier ${label}`}>
                <IconChevronLeft size={16} />
              </ActionIcon>
              <ActionIcon variant="default" radius="xl" onClick={() => step(1)} disabled={edges.end} aria-label={`Later ${label}`}>
                <IconChevronRight size={16} />
              </ActionIcon>
            </Group>
          )}
        </Group>
      </Group>
      <div ref={shelf} className="home-shelf" data-across={across}>
        {children}
      </div>
    </Stack>
  );
}

function SupplementCard({ s }: { s: HomeSupplement }) {
  const body = (
    <>
      <CardPhoto id={s.id} />
      <Stack gap={6} p="md" style={{ flex: 1 }}>
        <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8">
          {s.name}
        </Text>
        <Text size="sm" c="dimmed" style={{ lineHeight: 1.5 }}>
          {s.blurb}
        </Text>
      </Stack>
      {/* Its army lists, or that it's still to come, at its foot on the right, where a campaign on Historical
          forces has its "Coming soon" */}
      <Group justify="flex-end" p="md" pt={0} style={{ marginTop: "auto" }}>
        {s.soon ? (
          <Badge color="gray" variant="light" size="lg">
            Coming soon
          </Badge>
        ) : (
          <Badge color="brown" variant="light" size="lg">
            {plural(s.armies, "army list", "army lists")}
          </Badge>
        )}
      </Group>
    </>
  );
  // A book still to come has no page to open, so its card isn't a link
  return s.soon ? (
    <Card withBorder radius="md" padding={0} className="picker-card home-card" data-soon>
      {body}
    </Card>
  ) : (
    <Card component={Link} href={s.href} withBorder radius="md" padding={0} className="picker-card home-card">
      {body}
    </Card>
  );
}

export function HomeView({
  counts,
  rulesets,
  supplements,
  armies,
  campaigns,
}: {
  counts: HomeCounts;
  rulesets: HomeRuleset[];
  supplements: HomeSupplement[];
  /** A few armies, for the app callout's phone preview */
  armies: HomeArmy[];
  /** The campaigns with forces to play, to link to directly */
  campaigns: CampaignSummary[];
}) {
  const rulesetsFeature: Feature = {
    count: plural(counts.rulesets, "rule set", "rule sets"),
    title: "Pick your rule set",
    body: "Each rule set has its own supplements and army lists. Choose one, then the army you want to field, and build your list unit by unit.",
    points: ["Limits checked as you build", "Points totals and roster issues", "Print or save as PDF"],
  };
  const supplementsFeature: Feature = {
    count: `${plural(counts.supplements, "supplement", "supplements")} · ${plural(counts.armies, "army list", "army lists")}`,
    title: "Supplements",
    body: "Every army list comes from a supplement for its rule set, with that book's limits, ratios and points caps.",
  };

  return (
    <Stack gap={0} className="home-bands">
      <Hero counts={counts} />

      {/* What the asterisk on the hero title points to */}
      <Box component="aside" className="home-wip">
        <Container size="xl">
          <Text size="sm">
            <span className="home-wip-mark" aria-hidden>
              *
            </span>{" "}
            Army Builder is a work in progress. Not every supplement or army list is in yet. Unit upgrades and
            downgrades are in for every official list, though the Peninsular lists&apos; Early, Middle and Late
            periods aren&apos;t enforced, and allied contingents can&apos;t be built yet.
          </Text>
        </Container>
      </Box>

      <Band id="rule-sets">
        <FeatureSection f={rulesetsFeature}>
          {/* Side by side, a picture over each, so they read as a choice of one: a third would make a third column */}
          <SimpleGrid cols={{ base: 1, sm: 2, lg: rulesets.length > 2 ? 3 : 2 }} spacing="md">
            {rulesets.map((r) => (
              <RulesetCard key={r.id} r={r} />
            ))}
          </SimpleGrid>
        </FeatureSection>
      </Band>

      <Band tone="tint">
        <FeatureSection f={supplementsFeature}>
          {/* Each rule set's books under its name */}
          <Stack gap="xl">
            {rulesets.map((r) => (
              <Shelf
                key={r.id}
                label={`${r.name} supplements`}
                heading={
                  <Title order={3} size="h4" c="brown.8">
                    {r.name}
                  </Title>
                }
                link={
                  <Anchor component={Link} href={r.href} size="sm" c="brown.7">
                    {r.supplements > 0 ? "Choose an army →" : "See its books →"}
                  </Anchor>
                }
              >
                {supplements
                  .filter((s) => s.ruleset === r.id)
                  .map((s) => (
                    <SupplementCard key={s.id} s={s} />
                  ))}
              </Shelf>
            ))}
          </Stack>
        </FeatureSection>
      </Band>

      {campaigns.length > 0 && (
        <Band>
          <Shelf
            across={4}
            label="campaigns"
            heading={
              <Title order={2} size="h3" c="brown.8">
                Or start with a historical campaign
              </Title>
            }
            link={
              <Anchor component={Link} href={HISTORICAL_FORCES_PATH} size="sm" c="brown.7">
                All campaigns →
              </Anchor>
            }
          >
            {campaigns.map((c) => (
              <CampaignCard key={c.id} c={c} />
            ))}
          </Shelf>
        </Band>
      )}

      {/* What the installed app gets you, and how to install it */}
      <Band tone="tint">
        <AppCallout armies={armies} />
      </Band>
    </Stack>
  );
}
