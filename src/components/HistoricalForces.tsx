"use client";

import Link from "next/link";
import { useState } from "react";
import { Anchor, Badge, Breadcrumbs, Button, Card, Container, Group, Paper, SimpleGrid, Stack, Text, Title, Tooltip, VisuallyHidden } from "@mantine/core";
import { IconAnchor, IconArrowRight, IconBook2, IconChevronLeft, IconExternalLink } from "@tabler/icons-react";
import { getNation, getSupplement, supplementHref, upcomingSupplements } from "@/data";
import { artStyle } from "./artStyle";
import { CampaignCard } from "./CampaignCard";
import { CommunityBadge } from "./CommunityBadge";
import { useUnlockedPreviews } from "@/lib/preview";
import { BattlePlans } from "./BattlePlans";
import { CampaignMap, hasCampaignMap, routesAt } from "./CampaignMap";
import { OrderOfBattle } from "./OrderOfBattle";
import { battlePlaces, campaignMaps } from "@/data/battles/geo";
import { battleResults } from "@/data/battles/results";
import { battleStrengths } from "@/data/battles/strengths";
import { battlesIn, campaignBooks, campaignSummary, campaignSupplements, eras, getCampaign, isPlanned, scheduleIn, type CampaignBook } from "@/data/battles";
import type { HistoricalArt, HistoricalBattle, HistoricalForce } from "@/data/types";
import { battleHref, campaignHref, forceHref, HISTORICAL_FORCES_PATH, rosterFromForce } from "@/lib/forces";
import { nationForPeriod } from "@/lib/periods";
import { rosterTotal, unitCount } from "@/lib/points";
import { validateRoster } from "@/lib/validate";

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

/**
 * Historical forces: prebuilt divisions at the game's scale, from real orders of battle. This page lists
 * the campaigns, each a card like My armies' that opens the campaign's own page.
 */
export function HistoricalCampaigns() {
  // Each era's public campaigns, and any in a private preview this browser has unlocked (Egypt)
  const unlocked = useUnlockedPreviews();
  const shownEras = eras
    .map((e) => ({ ...e, campaigns: e.campaigns.filter((c) => !c.preview || unlocked?.has(c.preview)) }))
    .filter((e) => e.campaigns.length > 0);
  // An era's years reach further back when one of its campaigns in preview is shown (Egypt from 1798)
  const yearsOf = (era: (typeof shownEras)[number]) =>
    era.campaigns.map((c) => era.yearsWith?.[c.id]).find(Boolean) ?? era.years;
  return (
    <Container size="xl" py="lg">
      <Stack gap="xl">
        <Stack gap={6}>
          <Title order={1} className="army-title">
            Historical forces
          </Title>
          <Text size="md" c="brown.9" maw={720} style={{ lineHeight: 1.55 }}>
            Divisions as they fought, from real orders of battle, ready to play. Choose a campaign, then open a force
            and it becomes a list of your own to change as you like. Where history broke the army list&apos;s rules,
            the builder shows it as a historical departure rather than a mistake.
          </Text>
        </Stack>

        {/* A section for each era, as Fleet Ledger groups its wars: its name, years and a line on it, then its
            campaigns' cards */}
        {shownEras.map((era) => (
          <Stack key={era.id} gap="sm" component="section" aria-labelledby={`era-${era.id}`}>
            <Stack gap={4}>
              <Group gap="sm" align="baseline">
                <Title order={2} className="builder-heading" id={`era-${era.id}`}>
                  {era.name}
                </Title>
                <Text size="sm" fw={600} c="brown.7">
                  {yearsOf(era)}
                </Text>
              </Group>
              <Text size="sm" c="brown.9" maw={720} style={{ lineHeight: 1.55 }}>
                {era.summary}
              </Text>
            </Stack>
            <SimpleGrid cols={{ base: 1, sm: 2, lg: 3 }} spacing="md">
              {era.campaigns.map((campaign) => (
                <CampaignCard key={campaign.id} c={campaignSummary(campaign)} />
              ))}
            </SimpleGrid>
          </Stack>
        ))}
      </Stack>
    </Container>
  );
}

/**
 * One campaign's page: its battles in the order they were fought, each a card with its painting, date,
 * summary and forces by side, opening the battle's own page.
 */
export function CampaignBattles({ campaignId }: { campaignId: string }) {
  const campaign = getCampaign(campaignId)!;
  // Every battle in order, those still to come among them
  const battles = scheduleIn(campaign.id);
  const fought = battles.filter((b) => !isPlanned(b));
  const forces = fought.reduce((n, b) => n + b.forces.length, 0);
  // The armies still to be written, as the battle pages show them: "Coming soon"
  const toCome = fought.reduce((n, b) => n + (b.toCome?.length ?? 0), 0);
  // Who wrote the community supplements the campaign was written from (Tim Richardson's Blood in the Sands)
  const authors = [...new Set((campaign.supplements ?? []).flatMap((id) => getSupplement(id)?.author ?? []))];
  // Where to get the book it was written from (still to come here or not), when it has a page to buy it from
  const link = (campaign.supplements ?? [])
    .map((id) => (getSupplement(id) ?? upcomingSupplements.find((u) => u.id === id))?.link)
    .find(Boolean);
  return (
    <>
      <HistoryHero
        art={campaign.art}
        trail={[{ href: HISTORICAL_FORCES_PATH, label: "Historical forces" }]}
        title={campaign.name}
        dates={campaign.subtitle ? `${campaign.subtitle} · ${campaign.dates}` : campaign.dates}
        books={campaignBooks(campaign)}
        summary={campaign.summary}
        stats={[
          { value: fought.length, label: fought.length === 1 ? "battle" : "battles" },
          // Its forces, and those still to come; "0 forces" only where none are written or coming
          ...(forces > 0 || toCome === 0 ? [{ value: forces, label: forces === 1 ? "force" : "forces" }] : []),
          ...(toCome > 0
            ? [{ value: toCome, label: forces > 0 ? "coming soon" : `${toCome === 1 ? "force" : "forces"} coming soon` }]
            : []),
          ...authors.map((a) => ({ value: a, label: "author" })),
        ]}
        link={link}
      />
    <Container size="xl" py="xl">
      <Stack gap="lg">
        {/* No supplement is written for this campaign, so say where its forces' lists come from */}
        {!campaign.supplements?.length && <BorrowedListsNote books={campaignSupplements(campaign)} />}
        {hasCampaignMap(campaign.id) && (
          <Stack gap="xs" component="section" id="map">
            <Title order={2} className="builder-heading">
              How the armies moved
            </Title>
            <Text size="sm" c="brown.9">
              Click a route to see who marched, or a battle for its summary. Routes are approximate.
            </Text>
            <CampaignMap campaignId={campaign.id} />
          </Stack>
        )}
        <Title order={2} className="builder-heading">
          Battles
        </Title>
        <SimpleGrid cols={{ base: 1, sm: 2, lg: 3 }} spacing="md">
          {battles.map((battle) => {
            // A sea battle: no forces here, so its card, in Fleet Ledger's blue, opens it there in a new tab
            if (battle.fleet) return <FleetBattleCard key={battle.id} battle={battle} url={battle.fleet.url} />;
            // A battle still to come: its card, without a link, saying so
            if (isPlanned(battle)) {
              return (
                <Card key={battle.id} withBorder radius="md" padding={0} className="home-card campaign-soon">
                  {/* No empty picture band here, so a run of battles to come stays compact */}
                  {battle.art && (
                    <div className="home-card-photo">
                      <img
                        src={battle.art.src}
                        alt={`${battle.art.title}, ${battle.art.artist}`}
                        loading="lazy"
                        style={artStyle(battle.art)}
                      />
                    </div>
                  )}
                  <Stack gap={6} p="md" pb={0}>
                    <Text ff="heading" fw={600} fz={22} lh={1.2} c="brown.8">
                      {battle.name}
                    </Text>
                    <Text size="sm" fw={600} c="brown.8">
                      {battle.date}
                    </Text>
                    <Text size="sm" c="brown.9" lineClamp={4} style={{ lineHeight: 1.5 }}>
                      {battle.summary}
                    </Text>
                  </Stack>
                  <Group justify="flex-end" p="md" style={{ marginTop: "auto" }}>
                    <Badge color="gray" variant="light" size="lg">
                      Coming soon
                    </Badge>
                  </Group>
                </Card>
              );
            }
            // Each side with its number of forces and the flag of its first force's army; a side whose forces are all
            // still to come, by its name and its first one's flag
            const toCome = battle.toCome ?? [];
            const sides = [...new Set([...battle.forces.map((f) => f.side), ...toCome.map((f) => f.side)])].map((side) => {
              const forces = battle.forces.filter((f) => f.side === side);
              if (forces.length === 0) return { side, label: side, flag: toCome.find((f) => f.side === side)?.flag };
              const nation = getNation(forces[0].nationId);
              return { side, label: plural(forces.length, side, side), flag: forces[0].flag ?? nation?.flagFile ?? nation?.flagFiles?.[0] };
            });
            return (
              <Card key={battle.id} withBorder radius="md" padding={0} className="picker-card home-card saved-list-card">
                <div className="home-card-photo" data-empty={!battle.art || undefined}>
                  {battle.art && (
                    <img
                      src={battle.art.src}
                      alt={`${battle.art.title}, ${battle.art.artist}`}
                      loading="lazy"
                      style={artStyle(battle.art)}
                    />
                  )}
                </div>
                <Stack gap={6} p="md" pb={0}>
                  {/* The card's link: it covers the whole card (see .saved-list-link) */}
                  <Link href={battleHref(battle)} className="saved-list-link">
                    <Text ff="heading" fw={600} fz={22} lh={1.2} c="brown.8">
                      {battle.name}
                    </Text>
                  </Link>
                  <Text size="sm" fw={600} c="brown.8">
                    {battle.date}
                  </Text>
                  <Text size="sm" c="brown.9" lineClamp={4} style={{ lineHeight: 1.5 }}>
                    {battle.summary}
                  </Text>
                </Stack>
                <Group justify="space-between" align="center" gap="xs" p="md" style={{ marginTop: "auto" }}>
                  <Group gap={10} wrap="wrap" style={{ minWidth: 0 }}>
                    {sides.map((s) => (
                      <Group key={s.side} gap={5} wrap="nowrap">
                        {s.flag && (
                          <span className="army-flag side-flag" aria-hidden>
                            <img src={s.flag} alt="" />
                          </span>
                        )}
                        <Text size="xs" c="brown.8">
                          {s.label}
                        </Text>
                      </Group>
                    ))}
                  </Group>
                  {battle.forces.length > 0 ? (
                    <Badge color="brown" variant="filled" size="lg">
                      {plural(battle.forces.length, "force", "forces")}
                    </Badge>
                  ) : (
                    <Badge color="gray" variant="light" size="lg">
                      Forces to come
                    </Badge>
                  )}
                </Group>
              </Card>
            );
          })}
        </SimpleGrid>
        <BuildYourOwn books={campaignSupplements(campaign).filter((b) => !b.soon)} />
      </Stack>
    </Container>
    </>
  );
}

/** A supplement's page, under its rule set's */
function bookHref(id: string): string {
  const s = getSupplement(id);
  return s ? supplementHref(s) : `/rules/black-powder/${id}`;
}

/**
 * The foot of a campaign's page: the supplements its forces' lists come from, each a button to its army lists, to build
 * an army of one's own after looking through the history
 */
function BuildYourOwn({ books }: { books: { id: string; name: string }[] }) {
  if (books.length === 0) return null;
  const named = books.map((b, i) => (
    <span key={b.id}>
      {i > 0 && (i === books.length - 1 ? " and " : ", ")}
      <em>{b.name}</em>
    </span>
  ));
  return (
    <Paper withBorder radius="md" p="lg" mt="md" component="section" aria-labelledby="build-your-own" className="build-your-own">
      <Group justify="space-between" align="center" gap="md">
        <Stack gap={4} style={{ flex: "1 1 320px", minWidth: 0 }}>
          <Title order={2} id="build-your-own" className="builder-heading">
            Build your own
          </Title>
          <Text size="sm" c="brown.9" style={{ lineHeight: 1.55 }}>
            Open a force above to start a list from it, or build an army of your own from the lists in {named}.
          </Text>
        </Stack>
        <Group gap="sm">
          {books.map((b) => (
            <Button key={b.id} component={Link} href={bookHref(b.id)} color="brown.7" rightSection={<IconArrowRight size={16} aria-hidden />}>
              {b.name}
            </Button>
          ))}
        </Group>
      </Group>
    </Paper>
  );
}

/**
 * A sea battle among a campaign's battles (the Nile), with no forces of its own here: a card in Fleet Ledger's ink blue
 * that opens the battle on Fleet Ledger, the fleets' own site, in a new tab
 */
function FleetBattleCard({ battle, url }: { battle: HistoricalBattle; url: string }) {
  return (
    <Tooltip
      label={`Opens ${battle.name} on Fleet Ledger, the fleets' own site, in a new tab`}
      withArrow
      multiline
      maw={260}
      openDelay={300}
      events={{ hover: true, focus: true, touch: false }}
    >
      <Card withBorder radius="md" padding={0} className="picker-card home-card saved-list-card fleet-battle-card">
        <div className="home-card-photo" data-empty={!battle.art || undefined}>
          {battle.art && (
            <img src={battle.art.src} alt={`${battle.art.title}, ${battle.art.artist}`} loading="lazy" style={artStyle(battle.art)} />
          )}
        </div>
        <Stack gap={6} p="md" pb={0}>
          <Group gap={6} className="fleet-battle-kind">
            <IconAnchor size={14} aria-hidden />
            <Text size="xs" fw={700} tt="uppercase" lts={0.6}>
              A battle at sea
            </Text>
          </Group>
          {/* The card's link: it covers the whole card (see .saved-list-link) */}
          <a href={url} target="_blank" rel="noopener noreferrer" className="saved-list-link">
            <Text ff="heading" fw={600} fz={22} lh={1.2} className="fleet-battle-name">
              {battle.name}
            </Text>
            <VisuallyHidden> (opens Fleet Ledger in a new tab)</VisuallyHidden>
          </a>
          <Text size="sm" fw={600} className="fleet-battle-name">
            {battle.date}
          </Text>
          <Text size="sm" lineClamp={4} className="fleet-battle-text" style={{ lineHeight: 1.5 }}>
            {battle.summary}
          </Text>
        </Stack>
        <Group justify="space-between" align="center" gap="xs" p="md" style={{ marginTop: "auto" }}>
          <Text size="xs" className="fleet-battle-text">
            The fleets are on Fleet Ledger
          </Text>
          <Badge size="lg" variant="filled" className="fleet-battle-badge" rightSection={<IconExternalLink size={14} aria-hidden />}>
            Fleet Ledger
          </Badge>
        </Group>
      </Card>
    </Tooltip>
  );
}

/**
 * One battle's page: its painting, what happened, and its forces grouped by side as cards like My
 * armies'. Opening a force starts a new list from it.
 */
export function BattleForces({ campaignId, battleId }: { campaignId: string; battleId: string }) {
  const campaign = getCampaign(campaignId)!;
  const battle = battlesIn(campaign.id).find((b) => b.id === battleId)!;
  // The armies' strengths as historians give them, for the header; the forces' own unit counts where there are none
  const strengths = battleStrengths[battle.id];
  // Who won, or that nobody did
  const result = battleResults[battle.id];
  // Sides in the order the battle lists their first force, then any whose forces are all still to come
  const toCome = battle.toCome ?? [];
  const sides = [...new Set([...battle.forces.map((f) => f.side), ...toCome.map((f) => f.side)])];
  // Each side's forces together: their points, units and brigades
  const totals = Object.fromEntries(
    sides.map((side) => {
      const t = { points: 0, units: 0, brigades: 0, noPoints: false };
      for (const force of battle.forces.filter((f) => f.side === side)) {
        const nation = nationForPeriod(getNation(force.nationId)!, force.period);
        const { roster } = rosterFromForce(nation, force);
        t.points += rosterTotal(nation, roster);
        // A book without points (Rebellion!) gives its side no total to show
        t.noPoints ||= !!nation.noPoints;
        t.units += unitCount(roster);
        t.brigades += roster.brigadeInstances.length;
      }
      return [side, t];
    })
  );
  return (
    <>
      <HistoryHero
        art={battle.art}
        trail={[
          { href: HISTORICAL_FORCES_PATH, label: "Historical forces" },
          { href: campaignHref(campaign.id), label: campaign.name },
        ]}
        title={battle.name}
        dates={battle.date}
        summary={battle.summary}
        stats={[
          ...(strengths
            ? strengths.map((st) => ({
                value: st.men,
                label: `${st.label}${st.engaged ? " engaged" : ""}`,
                detail: [st.guns && `${st.guns} guns`, st.cavalry && `${st.cavalry} cavalry`, st.extra].filter(Boolean).join(" · ") || undefined,
              }))
            : sides
                .filter((side) => totals[side].units > 0)
                .map((side) => {
                  const units = totals[side].units;
                  return { value: units, label: `${side} ${units === 1 ? "unit" : "units"}` };
                })),
          // Who won, after what each side brought
          ...(result
            ? [
                "victor" in result
                  ? { value: result.victor, label: "victory", detail: result.detail, inline: true }
                  : { value: result.outcome, label: "result", detail: result.detail, inline: true },
              ]
            : []),
        ]}
      />
    <Container size="xl" py="xl">
      <Stack gap="lg">
        <Title order={2} className="builder-heading">
          Forces
        </Title>
        {sides.map((side) => (
          <Stack gap="sm" key={side}>
            <SideHead side={side} info={battle.sides?.[side]} totals={totals[side]} />
            <SimpleGrid cols={{ base: 1, sm: 2, lg: 3 }} spacing="md">
              {battle.forces
                .filter((f) => f.side === side)
                .map((force) => (
                  <ForceCard key={force.id} force={force} battle={battle} />
                ))}
              {toCome
                .filter((f) => f.side === side)
                .map((f) => (
                  <ForceToCome key={f.name} force={f} />
                ))}
            </SimpleGrid>
          </Stack>
        ))}
        <BattleMap campaignId={campaign.id} battleId={battle.id} name={battle.name} />
        <OrderOfBattle battle={battle} />
        <BattlePlans battleId={battle.id} name={battle.name} />
      </Stack>
    </Container>
    </>
  );
}

/** A battle's place in its campaign, as on Fleet Ledger's battle pages: the campaign's map centred on it,
 * with the marches that led to it and away from it, listed beneath */
function BattleMap({ campaignId, battleId, name }: { campaignId: string; battleId: string; name: string }) {
  if (!hasCampaignMap(campaignId) || !battlePlaces[battleId]) return null;
  const routes = routesAt(campaignId, battleId);
  const sides = new Map(campaignMaps[campaignId].sides.map((s) => [s.id, s]));
  return (
    <Stack gap="xs" component="section" id="map" mt="md">
      <Title order={2} className="builder-heading">
        Where it was fought
      </Title>
      <Text size="sm" c="brown.9">
        {routes.length
          ? `${name} on the campaign's map, with the marches that led to it and away from it. Routes are approximate.`
          : `${name} on the campaign's map. Routes are approximate.`}
      </Text>
      <CampaignMap campaignId={campaignId} focus={battleId} />
      {routes.length > 0 && (
        <ul className="battle-routes">
          {routes.map((r) => {
            const side = sides.get(r.side)!;
            return (
              <li key={r.name}>
                <svg width="26" height="8" aria-hidden="true">
                  <line x1="2" y1="4" x2="24" y2="4" stroke={side.colour} strokeWidth="3" strokeDasharray={side.dash} strokeLinecap="round" />
                </svg>
                <Text size="sm" c="brown.9">
                  <Text span fw={600}>
                    {r.name}
                  </Text>
                  {" · "}
                  <Text span style={{ whiteSpace: "nowrap" }}>
                    {r.dates}
                  </Text>
                </Text>
              </li>
            );
          })}
        </ul>
      )}
    </Stack>
  );
}

/**
 * A campaign's or battle's page head, as Fleet Ledger's: its painting across the full width, shaded from
 * the left, with the way back, title, dates, summary (folded to a few lines, with "Read more") and a row
 * of figures over it, and the painting's credit in the corner. Without a painting, a plain dark band.
 */
function HistoryHero({
  art,
  trail,
  title,
  dates,
  books = [],
  summary,
  stats,
  link,
}: {
  art?: HistoricalArt;
  trail: { href: string; label: string }[];
  title: string;
  dates: string;
  /** The supplements that cover it, by name, named under its dates */
  books?: CampaignBook[];
  summary: string;
  /** Figures across the foot: a side's strength in men, with its guns and cavalry beneath, or counts of what's here;
   * an inline one's detail follows its label on the same line where there's room ("victory · Pyrrhic") */
  stats: { value: number | string; label: string; detail?: string; inline?: boolean }[];
  /** A page outside the site to send readers to, a button at the right of the figures (where to get the book) */
  link?: { label: string; url: string };
}) {
  const [open, setOpen] = useState(false);
  const up = trail[trail.length - 1];
  return (
    <section className="home-hero history-hero" data-empty={!art || undefined}>
      {art && <img src={art.src} alt="" className="home-hero-image" style={artStyle(art, "50% 40%")} />}
      <div className="home-hero-shade" aria-hidden />
      <Container size="xl" className="home-hero-inner">
        <Stack className="home-hero-body" gap="sm">
          <Anchor component={Link} href={up.href} size="sm" className="history-hero-crumb army-back app-only">
            <IconChevronLeft size={18} aria-hidden />
            {up.label}
          </Anchor>
          <Breadcrumbs separator="›" className="history-hero-crumbs app-hidden">
            <Anchor component={Link} href="/" size="sm" className="history-hero-crumb">
              Home
            </Anchor>
            {trail.map((t) => (
              <Anchor key={t.href} component={Link} href={t.href} size="sm" className="history-hero-crumb">
                {t.label}
              </Anchor>
            ))}
          </Breadcrumbs>
          <Title order={1} className="home-hero-title history-hero-title">
            {title}
          </Title>
          <Text fw={600} size="sm" className="history-hero-dates">
            {dates}
          </Text>
          {books.length > 0 && (
            <Group gap={8} className="history-hero-books">
              {books.map((b) => {
                const supplement = b.soon ? undefined : getSupplement(b.id);
                const blurb = (supplement ?? upcomingSupplements.find((u) => u.id === b.id))?.blurb;
                const look = {
                  size: "lg",
                  radius: "xl",
                  tt: "none",
                  className: "history-hero-book",
                  leftSection: <IconBook2 size={15} aria-hidden />,
                } as const;
                return (
                  <Group key={b.id} gap={6} wrap="nowrap">
                    {/* The book's blurb on hover, focus or a tap; one still to come says so first */}
                    <Tooltip
                      label={b.soon ? `Coming soon. ${blurb ?? ""}` : blurb}
                      disabled={!blurb && !b.soon}
                      withArrow
                      multiline
                      maw={300}
                      events={{ hover: true, focus: true, touch: true }}
                    >
                      {supplement ? (
                        <Badge component={Link} href={supplementHref(supplement)} {...look}>
                          {b.name}
                        </Badge>
                      ) : (
                        <Badge component="span" {...look} data-soon>
                          {b.name}
                        </Badge>
                      )}
                    </Tooltip>
                    {b.community && <CommunityBadge size="xs" className="book-community-badge" />}
                  </Group>
                );
              })}
            </Group>
          )}
          <div>
            <Text className="home-hero-lead history-hero-lead" data-open={open || undefined}>
              {summary}
            </Text>
            {summary.length > 240 && (
              <button type="button" className="history-hero-more" onClick={() => setOpen((o) => !o)} aria-expanded={open}>
                {open ? "Show less" : "Read more"}
              </button>
            )}
          </div>
        </Stack>
        {/* Top-aligned, so each side's figure sits level even when one has more detail beneath it than another */}
        <Group className="home-hero-stats history-hero-stats" gap="xl" wrap="wrap" align="flex-start">
          {stats.map((s) => (
            <div key={s.label}>
              <Text className="home-hero-stat" ff="heading" fw={600} lh={1}>
                {s.value}
              </Text>
              <Text size="sm" className="home-hero-stat-label">
                {s.label}
                {s.inline && s.detail && ` · ${s.detail}`}
              </Text>
              {s.detail && !s.inline && (
                <Text size="xs" className="home-hero-stat-label">
                  {s.detail}
                </Text>
              )}
            </div>
          ))}
          {link && (
            <Button
              component="a"
              variant="outline"
              href={link.url}
              target="_blank"
              rel="noopener noreferrer"
              color="white"
              ml="auto"
              style={{ alignSelf: "center" }}
              rightSection={<IconExternalLink size={16} aria-hidden />}
            >
              {link.label}
            </Button>
          )}
        </Group>

      </Container>
      {art && (
        <Anchor href={art.page} target="_blank" rel="noreferrer" className="home-hero-credit" size="xs">
          {art.title} · {art.artist}
          {art.date && `, ${art.date}`} · public domain
        </Anchor>
      )}
    </section>
  );
}

/** A side's head on a battle page: its commander's portrait and name, and across from them its forces' totals */
function SideHead({
  side,
  info,
  totals,
}: {
  side: string;
  info?: { commander: string; portrait?: HistoricalArt };
  totals: { points: number; units: number; brigades: number; noPoints: boolean };
}) {
  const p = info?.portrait;
  return (
    <Group justify="space-between" align="center" gap="sm" className="side-head">
      <Group gap="sm" wrap="nowrap">
        {p && (
          <a href={p.page} target="_blank" rel="noreferrer" className="side-head-portrait" title={`${p.title}, ${p.artist}${p.date ? `, ${p.date}` : ""}`}>
            <img src={p.src} alt={`${p.title}, ${p.artist}`} loading="lazy" style={{ objectPosition: p.focus ?? "50% 20%" }} />
          </a>
        )}
        <div>
          <Text size="xs" tt="uppercase" fw={700} c="brown.8" lts={0.6}>
            {side}
          </Text>
          {info && (
            <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.9">
              {info.commander}
            </Text>
          )}
        </div>
      </Group>
      {totals.units > 0 ? (
        <Stack gap={4} className="side-head-totals">
          <Text ff="heading" fw={600} fz="xl" lh={1.1} c="brown.9">
            {totals.noPoints ? plural(totals.units, "unit", "units") : `${totals.points.toLocaleString("en-GB")} pts`}
          </Text>
          <Text size="xs" c="brown.8">
            {!totals.noPoints && <>{plural(totals.units, "unit", "units")} · </>}
            {plural(totals.brigades, "brigade", "brigades")}
          </Text>
        </Stack>
      ) : (
        <Badge color="gray" variant="light" size="lg">
          Forces to come
        </Badge>
      )}
    </Group>
  );
}

/** A force still to be written: its card, without a link, saying so */
function ForceToCome({ force }: { force: NonNullable<HistoricalBattle["toCome"]>[number] }) {
  return (
    <Card withBorder radius="md" padding="md" className="force-to-come">
      <Group gap="sm" wrap="nowrap" align="flex-start">
        {force.flag && (
          <span className="army-flag saved-list-flag">
            <img src={force.flag} alt="" />
          </span>
        )}
        <Stack gap={2} style={{ minWidth: 0 }}>
          <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8">
            {force.name}
          </Text>
          {force.formation && (
            <Text size="sm" lh={1.35}>
              {force.formation}
            </Text>
          )}
        </Stack>
      </Group>
      <Text size="sm" mt="sm" lineClamp={4} style={{ lineHeight: 1.5 }}>
        {force.summary}
      </Text>
      <Group justify="flex-end" style={{ marginTop: "auto", paddingTop: 12 }}>
        <Badge color="gray" variant="light" size="lg">
          Coming soon
        </Badge>
      </Group>
    </Card>
  );
}

function ForceCard({ force, battle }: { force: HistoricalForce; battle: HistoricalBattle }) {
  const base = getNation(force.nationId)!;
  const supplement = getSupplement(base.supplementId);
  const nation = nationForPeriod(base, force.period);
  const { roster } = rosterFromForce(nation, force);
  const departures = validateRoster(nation, roster).filter((i) => i.level === "historical").length;
  const flag = force.flag ?? base.flagFile ?? base.flagFiles?.[0];

  return (
    <Card withBorder radius="md" padding="md" className="picker-card saved-list-card">
      <Group gap="sm" wrap="nowrap" align="flex-start">
        {/* The force's commander where there's a portrait of him, with the army's flag on its corner; the flag
            alone otherwise */}
        {force.portrait ? (
          <span className="force-portrait" title={`${force.portrait.title}, ${force.portrait.artist}`}>
            <img
              src={force.portrait.src}
              alt={`${force.portrait.title}, ${force.portrait.artist}`}
              loading="lazy"
              style={{ objectPosition: force.portrait.focus ?? "50% 20%" }}
            />
            {flag && (
              <span className="force-portrait-flag">
                <img src={flag} alt="" />
              </span>
            )}
          </span>
        ) : (
          flag && (
            <span className="army-flag saved-list-flag">
              <img src={flag} alt="" />
            </span>
          )
        )}
        <Stack gap={2} style={{ minWidth: 0 }}>
          {/* The card's link: it covers the whole card (see .saved-list-link) */}
          <Link href={forceHref(battle, force)} className="saved-list-link">
            <Text ff="heading" fw={600} fz="lg" lh={1.25} c="brown.8">
              {force.name}
            </Text>
          </Link>
          {force.formation && (
            <Text size="sm" lh={1.35}>
              {force.formation}
            </Text>
          )}
          <Text size="xs" c="brown.8">
            {base.name}
            {supplement && <> · {supplement.name}</>}
          </Text>
        </Stack>
      </Group>

      <Text size="sm" mt="sm" lineClamp={4} style={{ lineHeight: 1.5 }}>
        {force.summary}
      </Text>

      <Group justify="space-between" align="center" gap="xs" style={{ marginTop: "auto", paddingTop: 12 }}>
        <Text size="xs" c="brown.8">
          {plural(unitCount(roster), "unit", "units")} · {plural(roster.brigadeInstances.length, "brigade", "brigades")}
          {departures > 0 && (
            <>
              {" "}
              · <IconBook2 size={12} aria-hidden style={{ verticalAlign: "-1px" }} />{" "}
              {plural(departures, "departure", "departures")}
            </>
          )}
        </Text>
        {!nation.noPoints && (
          <Badge color="brown" variant="filled" size="lg">
            {rosterTotal(nation, roster)} pts
          </Badge>
        )}
      </Group>
    </Card>
  );
}

/** A campaign without a supplement of its own: its forces are built from the nearest lists in other books */
function BorrowedListsNote({ books }: { books: { id: string; name: string; soon: boolean }[] }) {
  // Each book opens its army lists, where it has them yet
  const named = books.map((b, i) => (
    <span key={b.id}>
      {i > 0 && (i === books.length - 1 ? " and " : ", ")}
      {b.soon ? (
        <em>{b.name}</em>
      ) : (
        <Anchor component={Link} href={bookHref(b.id)} c="brown.7" fs="italic" underline="always" inherit>
          {b.name}
        </Anchor>
      )}
    </span>
  ));
  // Styled as the note above a list started from a historical force (ForceOrigin)
  return (
    <Paper withBorder radius="md" p="md" className="force-origin">
      <Group gap="sm" align="flex-start" wrap="nowrap">
        <IconBook2 size={20} aria-hidden className="force-origin-icon" />
        <Stack gap={2} style={{ minWidth: 0 }}>
          <Text size="xs" tt="uppercase" fw={600} c="dimmed" lts={0.5}>
            Built from more than one supplement
          </Text>
          <Text size="sm" style={{ lineHeight: 1.55 }}>
            No Black Powder supplement covers this campaign on its own, so its forces are built from the army lists
            {books.length > 0 ? <> of {named}</> : " of other supplements"}, each from the list nearest its army and
            year. Where a force has to break its list&apos;s rules to match the historical order of battle, its
            notes say so.
          </Text>
        </Stack>
      </Group>
    </Paper>
  );
}
