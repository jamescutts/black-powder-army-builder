"use client";

import Link from "next/link";
import { type ReactNode, useCallback, useEffect, useRef, useState } from "react";
import { Anchor, Box, Button, Container, Group, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import {
  IconAlertTriangle,
  IconArrowRight,
  IconChevronLeft,
  IconChevronRight,
  IconDownload,
  IconInfoCircle,
  IconScissors,
} from "@tabler/icons-react";
import { ARTWORK } from "@/data/artwork";
import { artStyle } from "./artStyle";
import { useInstallApp } from "@/components/InstallApp";
import { AppCallout } from "@/components/AppCallout";
import type { HistoricalArt } from "@/data/types";
import { campaignHref, HISTORICAL_FORCES_PATH } from "@/lib/forces";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";
import { PERIODS, RULES_PATH } from "@/data/rulesets";
import { NEWS, NEWS_FRESH_DAYS, type NewsItem } from "@/data/news";
import { SAMPLE_ARMY, SAMPLE_COMMANDER, SAMPLE_ISSUE, SAMPLE_ROSTER, SAMPLE_TOTAL } from "@/data/sampleArmy";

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

// The newest entry in data/news.ts is shown once for each visitor: remembered here once it has been
const NEWS_SEEN_KEY = "ab-news-seen";

/**
 * The newest news, while it's fresh and until this browser has been shown it. It's marked as seen as soon as it
 * shows, so it's there for this visit and gone on the next; read after mount, so it never flashes up for someone
 * who's seen it.
 */
function useNews(): NewsItem | null {
  const [item, setItem] = useState<NewsItem | null>(null);
  useEffect(() => {
    const latest = NEWS[0];
    if (!latest || Date.now() - Date.parse(latest.date) > NEWS_FRESH_DAYS * 86_400_000) return;
    const show = () => {
      try {
        if (localStorage.getItem(NEWS_SEEN_KEY) === latest.id) return;
        localStorage.setItem(NEWS_SEEN_KEY, latest.id);
      } catch {
        return;
      }
      setItem(latest);
    };
    show();
  }, []);
  return item;
}

function Hero({ savedCount, rulesets }: { savedCount: number; rulesets: HomeRuleset[] }) {
  const [src, setSrc] = useState(HERO.large);
  const news = useNews();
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
            {news && (
              <Link href={news.href} className="home-hero-new">
                <span className="home-hero-new-badge">New</span>
                {news.title}: {news.short}
                <IconArrowRight size={15} aria-hidden />
              </Link>
            )}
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

/* ---- How it works: the steps beside an army as the builder shows it (data/sampleArmy.ts) ---- */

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

/* ---- Historical forces: what there is, then each era's campaigns in a row to slide along ---- */

/** A campaign, as the home page's slider shows it */
export interface HomeForcesCampaign {
  id: string;
  name: string;
  dates: string;
  art?: HistoricalArt;
  /** Battles with forces written so far */
  battles: number;
  /** Its biggest few of them, in the order fought, listed when its card opens */
  highlights: { name: string; date: string; forces: number; href: string }[];
  forces: number;
  /** No battles listed yet, so it has no page: its card says it's coming and opens nothing */
  soon: boolean;
}

/** An era of Historical forces with its listed campaigns, in order */
/** A battle with a page, by the day and month it was fought (its first day, for a battle of several), for the
 *  Gazette's anniversaries */
export interface HomeAnniversary {
  name: string;
  /** The year it was fought (its first day's) */
  year: number;
  /** 0-11 */
  month: number;
  day: number;
  href: string;
  /** Its forces to field */
  forces: number;
  art?: HistoricalArt;
}

/** The site's holdings, as the Gazette's notices quote them */
export interface HomeTally {
  armies: number;
  rulesets: number;
  /** Battles with forces */
  battles: number;
}

/** A famous general with a portrait, for the Gazette's commander of the day */
export interface HomeGeneral {
  name: string;
  rating: number;
  /** His first rule, if he has one */
  rule?: string;
  /** The army list he's in, and its page */
  list: string;
  href: string;
  portrait: HistoricalArt;
}

/** A book still to come, for the Gazette's list of those forthcoming */
export interface HomeForthcoming {
  name: string;
  /** The year its period starts (negative for BC) */
  year: number;
  ruleset: string;
  href: string;
}

/** A historical force, for the Gazette's force from the archives */
export interface HomeArchiveForce {
  name: string;
  battle: string;
  year: number;
  brigades: number;
  units: number;
  summary: string;
  href: string;
  flag?: string;
}

export interface HomeForcesEra {
  id: string;
  name: string;
  years: string;
  campaigns: HomeForcesCampaign[];
}

const forcesIn = (era: HomeForcesEra) => era.campaigns.reduce((n, c) => n + c.forces, 0);

/**
 * A campaign's card in the slider: its painting, dates, name and what there is of it, opening its page. Hovered
 * (or tabbed into), it widens to list its biggest battles, each opening its own page, above the card's link.
 */
function ForcesCampaignCard({ c }: { c: HomeForcesCampaign }) {
  const ready = c.forces > 0;
  const more = c.battles - c.highlights.length;
  return (
    <div className="home-forces-card saved-list-card" data-soon={!ready || undefined} data-opens={ready || undefined}>
      {c.art && <img src={c.art.src} alt="" loading="lazy" style={artStyle(c.art)} />}
      <div className="home-forces-card-body">
        <span className="home-forces-card-dates">{c.dates}</span>
        {/* One still to come with no page of its own yet shows, faded, but opens nothing */}
        {c.soon ? (
          <span className="home-forces-card-name">{c.name}</span>
        ) : (
          <Link href={campaignHref(c.id)} className="home-forces-card-name saved-list-link">
            {c.name}
          </Link>
        )}
        <span className="home-forces-card-count">
          {ready ? `${plural(c.battles, "battle", "battles")} · ${plural(c.forces, "force", "forces")}` : "Coming soon"}
        </span>
        {c.highlights.length > 0 && (
          <ul className="home-forces-card-battles">
            {c.highlights.map((b) => (
              <li key={b.href}>
                <Link href={b.href} tabIndex={-1}>
                  <span>{b.name}</span>
                  <small>{plural(b.forces, "force", "forces")}</small>
                </Link>
              </li>
            ))}
            {more > 0 && (
              <li className="home-forces-card-more">
                <Link href={campaignHref(c.id)} tabIndex={-1}>
                  and {plural(more, "more battle", "more battles")}
                </Link>
              </li>
            )}
          </ul>
        )}
      </div>
    </div>
  );
}

/**
 * Historical forces, as a way in: a line on what they are beside how many there are, then the eras as tabs over
 * a row of the chosen era's campaigns that slides sideways, ending in a card for the whole era. It starts on the
 * era with the most forces, and grows by a card a campaign.
 */
function HistoricalForcesBand({ eras }: { eras: HomeForcesEra[] }) {
  const campaigns = eras.flatMap((e) => e.campaigns);
  const stats = [
    { value: campaigns.reduce((n, c) => n + c.forces, 0), label: "forces" },
    { value: campaigns.reduce((n, c) => n + c.battles, 0), label: "battles" },
    { value: campaigns.length, label: "campaigns" },
    { value: eras.length, label: "eras" },
  ];
  const [shown, setShown] = useState(() => eras.reduce((a, b) => (forcesIn(b) > forcesIn(a) ? b : a)).id);
  const era = eras.find((e) => e.id === shown) ?? eras[0];

  // The arrows, each greyed out once the row can't slide its way any further
  const rail = useRef<HTMLDivElement>(null);
  const tabs = useRef<HTMLDivElement>(null);
  const [ends, setEnds] = useState({ start: true, end: false });
  const measure = useCallback(() => {
    const r = rail.current;
    if (!r) return;
    setEnds({ start: r.scrollLeft <= 2, end: r.scrollLeft + r.clientWidth >= r.scrollWidth - 2 });
  }, []);
  useEffect(() => {
    rail.current?.scrollTo({ left: 0 });
    // On a phone the tabs scroll too: bring the chosen one into sight (moving the tabs only, not the page)
    const list = tabs.current;
    const tab = list?.querySelector<HTMLElement>('[aria-selected="true"]');
    if (list && tab) {
      const left = tab.getBoundingClientRect().left - list.getBoundingClientRect().left + list.scrollLeft;
      if (left < list.scrollLeft || left + tab.offsetWidth > list.scrollLeft + list.clientWidth) {
        list.scrollTo({ left: Math.max(0, left - 16) });
      }
    }
    measure();
    window.addEventListener("resize", measure);
    return () => window.removeEventListener("resize", measure);
  }, [shown, measure]);
  const slide = (dir: number) => {
    const r = rail.current;
    r?.scrollBy({ left: dir * r.clientWidth * 0.8, behavior: "smooth" });
  };

  return (
    <>
      <div className="home-forces-top">
        <Stack gap={6} align="flex-start">
          <Text fz={13} fw={700} tt="uppercase" className="home-kicker">
            Historical forces
          </Text>
          <Title order={2} c="brown.8">
            Take command of their armies
          </Title>
          <Text style={{ lineHeight: 1.6 }} maw="60ch">
            Napoleon&apos;s marshals, Wellington&apos;s generals, Lee&apos;s and Grant&apos;s divisions, as they
            fought, from real orders of battle. Open any of them as your own army, then change it as you like.
          </Text>
          <Button
            component={Link}
            href={HISTORICAL_FORCES_PATH}
            color="brown.8"
            mt="sm"
            rightSection={<IconArrowRight size={16} aria-hidden />}
          >
            Explore historical forces
          </Button>
        </Stack>
        <dl className="home-forces-stats">
          {stats.map((s) => (
            <div key={s.label}>
              <dt>{s.label}</dt>
              <dd>{s.value.toLocaleString("en-GB")}</dd>
            </div>
          ))}
        </dl>
      </div>

      <div ref={tabs} className="home-forces-tabs" role="tablist" aria-label="Eras">
        {eras.map((e) => (
          <button
            key={e.id}
            type="button"
            role="tab"
            id={`home-era-${e.id}`}
            aria-selected={e.id === era.id}
            aria-controls="home-era-campaigns"
            className="home-forces-tab"
            onClick={() => setShown(e.id)}
          >
            <span className="home-forces-tab-name">{e.name}</span>
            <span className="home-forces-tab-years">{e.years}</span>
          </button>
        ))}
      </div>

      <div className="home-forces-slider">
        <button
          type="button"
          className="home-forces-arrow"
          data-side="start"
          aria-label="Earlier campaigns"
          disabled={ends.start}
          onClick={() => slide(-1)}
        >
          <IconChevronLeft size={22} aria-hidden />
        </button>
        <div
          ref={rail}
          className="home-forces-rail"
          role="tabpanel"
          id="home-era-campaigns"
          aria-labelledby={`home-era-${era.id}`}
          onScroll={measure}
          onTransitionEnd={measure}
        >
          {era.campaigns.map((c) => (
            <ForcesCampaignCard key={c.id} c={c} />
          ))}
          <div className="home-forces-card saved-list-card" data-all>
            <div className="home-forces-card-body">
              <Link href={`${HISTORICAL_FORCES_PATH}#era-${era.id}`} className="home-forces-card-name saved-list-link">
                {era.name}
              </Link>
              <span className="home-forces-card-go">
                All its campaigns <IconArrowRight size={16} aria-hidden />
              </span>
            </div>
          </div>
        </div>
        <button
          type="button"
          className="home-forces-arrow"
          data-side="end"
          aria-label="Later campaigns"
          disabled={ends.end}
          onClick={() => slide(1)}
        >
          <IconChevronRight size={22} aria-hidden />
        </button>
      </div>
    </>
  );
}

/* ---- The Gazette: what's new, as a period newspaper's front page ---- */

const newsDate = (date: string, long?: boolean) =>
  new Date(date).toLocaleDateString(
    "en-GB",
    long
      ? { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }
      : { day: "numeric", month: "short", timeZone: "UTC" }
  );

const count = (n: number) => n.toLocaleString("en-GB");
const ordinal = (n: number) => {
  const tens = n % 100;
  const suffix = tens >= 11 && tens <= 13 ? "th" : ({ 1: "st", 2: "nd", 3: "rd" } as Record<number, string>)[n % 10] ?? "th";
  return `${n}${suffix}`;
};

/** The reader's date once the page is in the browser; until then (and with no script) the day it was built */
function useToday(builtOn: string): Date {
  const [today, setToday] = useState(() => new Date(builtOn));
  useEffect(() => setToday(new Date()), []);
  return today;
}

/** Today's pick from a list, the same all day and a new one each day */
const ofTheDay = <T,>(items: T[], today: Date): T | undefined =>
  items[Math.floor(Date.UTC(today.getFullYear(), today.getMonth(), today.getDate()) / 86_400_000) % items.length];

/** A day's place in the year, counted in a leap year so 29 February has one */
const dayOfYear = (month: number, day: number) => (Date.UTC(2000, month, day) - Date.UTC(2000, 0, 1)) / 86_400_000;

/** The next battles' anniversaries from `today` on, today's own first, the oldest first on the same day */
function nextAnniversaries(all: HomeAnniversary[], today: Date, n: number): HomeAnniversary[] {
  const now = dayOfYear(today.getMonth(), today.getDate());
  const ahead = (a: HomeAnniversary) => (dayOfYear(a.month, a.day) - now + 366) % 366;
  return [...all].sort((a, b) => ahead(a) - ahead(b) || a.year - b.year).slice(0, n);
}

const dayMonth = (a: HomeAnniversary, month: "short" | "long") =>
  new Date(Date.UTC(2000, a.month, a.day)).toLocaleDateString("en-GB", { day: "numeric", month, timeZone: "UTC" });

/**
 * The battles whose anniversaries come next, the first with its painting: worked out for the reader's own date
 * once the page is in the browser, and until then (and with no script) for the day the page was built.
 */
function Almanac({ anniversaries, builtOn }: { anniversaries: HomeAnniversary[]; builtOn: string }) {
  const today = useToday(builtOn);
  const [first, ...rest] = nextAnniversaries(anniversaries, today, 7);
  if (!first) return null;
  const isToday = (a: HomeAnniversary) => a.month === today.getMonth() && a.day === today.getDate();
  // Its anniversary this year, or next year's once this year's has passed
  const years = (a: HomeAnniversary) =>
    today.getFullYear() - a.year + (dayOfYear(a.month, a.day) < dayOfYear(today.getMonth(), today.getDate()) ? 1 : 0);
  return (
    <section className="gazette-column gazette-almanac" aria-labelledby="gazette-almanac-title">
      <h3 id="gazette-almanac-title" className="gazette-column-title">
        {isToday(first) ? "On this day" : "Anniversaries ahead"}
      </h3>
      <div className="gazette-almanac-body">
      <Link href={first.href} className="gazette-almanac-lead">
        {first.art && (
          <span className="gazette-almanac-frame">
            <img src={first.art.src} alt="" loading="lazy" style={artStyle(first.art)} />
          </span>
        )}
        <span className="gazette-kind">{isToday(first) ? "Today" : dayMonth(first, "long")}</span>
        <span className="gazette-almanac-name">
          {first.name}, {first.year}
        </span>
        <span className="gazette-brief-text">
          {isToday(first)
            ? `Fought ${years(first)} years ago today`
            : `Its ${ordinal(years(first))} anniversary`}
          , with {plural(first.forces, "force", "forces")} to field.
        </span>
      </Link>
      <ul className="gazette-almanac-list">
        {rest.map((a) => (
          <li key={a.href}>
            <span className="gazette-almanac-date">{isToday(a) ? "Today" : dayMonth(a, "short")}</span>
            <Link href={a.href}>
              <span className="gazette-almanac-row-name">
                {a.name}, {a.year}
              </span>
              <span className="gazette-almanac-row-note">
                {isToday(a) ? `${years(a)} years ago` : `${ordinal(years(a))} anniversary`} ·{" "}
                {plural(a.forces, "force", "forces")}
              </span>
            </Link>
          </li>
        ))}
      </ul>
      </div>
    </section>
  );
}

/** The paper's small notices, each a way into the site */
function Notices({ tally }: { tally: HomeTally }) {
  return (
    <section className="gazette-column" aria-labelledby="gazette-notices-title">
      <h3 id="gazette-notices-title" className="gazette-column-title">
        Notices
      </h3>
      <ul className="gazette-notices">
        <li>
          <Link href={RULES_PATH}>
            <b>Wanted.</b> Generals, to field {count(tally.armies)} army lists across {count(tally.rulesets)} rule sets.
            Apply at the Rules office.
          </Link>
        </li>
        <li>
          <Link href={HISTORICAL_FORCES_PATH}>
            <b>Forces for hire.</b> The orders of battle of {count(tally.battles)} battles, ready to take the field.
            Enquire at Historical forces.
          </Link>
        </li>
        <li>
          <a href="#the-app">
            <b>To be had.</b> Army Builder for the pocket: it installs from your browser and works with no signal.
          </a>
        </li>
      </ul>
      {/* A coupon to cut out, asking readers what to add next */}
      <a href="https://shakosandsprues.com/contact" target="_blank" rel="noopener" className="gazette-wanted">
        <IconScissors size={16} aria-hidden className="gazette-wanted-scissors" />
        <span className="gazette-wanted-title">Wanted: Your Ideas</span>
        <span className="gazette-wanted-text">Which rule set or book next? Suggestions gladly received.</span>
        <span className="gazette-wanted-cta">
          Write to the editor <IconArrowRight size={14} aria-hidden />
        </span>
      </a>
    </section>
  );
}

/** A famous general a day, with his portrait, his Staff Rating and his list */
function PortraitOfTheDay({ generals, builtOn }: { generals: HomeGeneral[]; builtOn: string }) {
  const g = ofTheDay(generals, useToday(builtOn));
  if (!g) return null;
  return (
    <section className="gazette-column" aria-labelledby="gazette-portrait-title">
      <h3 id="gazette-portrait-title" className="gazette-column-title">
        Commander of the day
      </h3>
      <Link href={g.href} className="gazette-portrait">
        <span className="gazette-portrait-frame" data-arms={g.portrait.arms || undefined}>
          <img src={g.portrait.src} alt="" loading="lazy" style={artStyle(g.portrait, "50% 20%")} />
        </span>
        <span className="gazette-portrait-text">
          <span className="gazette-almanac-name">{g.name}</span>
          <span className="gazette-kind">Staff Rating {g.rating}</span>
          {g.rule && <span className="gazette-portrait-rule">{g.rule}</span>}
          <span className="gazette-portrait-list">In {g.list}</span>
        </span>
      </Link>
    </section>
  );
}

const era = (year: number) => (year < 0 ? `${-year} BC` : String(year));

/** The books still to come, the latest periods first, as a publisher's list */
function Forthcoming({ books }: { books: HomeForthcoming[] }) {
  const shown = [...books].sort((a, b) => b.year - a.year).slice(0, 4);
  if (shown.length === 0) return null;
  return (
    <section className="gazette-column" aria-labelledby="gazette-forthcoming-title">
      <h3 id="gazette-forthcoming-title" className="gazette-column-title">
        Forthcoming from the press
      </h3>
      <ul className="gazette-forthcoming">
        {shown.map((b) => (
          <li key={b.name}>
            <Link href={b.href}>
              <span className="gazette-almanac-row-name">{b.name}</span>
              <span className="gazette-almanac-row-note">
                {b.ruleset} · {era(b.year)}
              </span>
            </Link>
          </li>
        ))}
      </ul>
      {books.length > shown.length && (
        <Link href={RULES_PATH} className="gazette-forthcoming-more">
          And {books.length - shown.length} more in preparation
        </Link>
      )}
    </section>
  );
}

/** A historical force a day, to open and field */
function FromTheArchives({ forces, builtOn }: { forces: HomeArchiveForce[]; builtOn: string }) {
  const f = ofTheDay(forces, useToday(builtOn));
  if (!f) return null;
  return (
    <section className="gazette-column" aria-labelledby="gazette-archives-title">
      <h3 id="gazette-archives-title" className="gazette-column-title">
        From the archives
      </h3>
      <Link href={f.href} className="gazette-archives">
        <span className="gazette-kind">A force to field</span>
        <span className="gazette-archives-name">
          {f.flag && <img src={f.flag} alt="" className="gazette-archives-flag" />}
          <span className="gazette-almanac-name">{f.name}</span>
        </span>
        <span className="gazette-almanac-row-note">
          {f.battle}, {f.year} · {plural(f.brigades, "brigade", "brigades")}, {plural(f.units, "unit", "units")}
        </span>
        <span className="gazette-archives-summary">{f.summary}</span>
        <span className="gazette-wanted-cta gazette-archives-cta">
          Open this force <IconArrowRight size={14} aria-hidden />
        </span>
      </Link>
    </section>
  );
}

/** Accounts, as a period advertisement in reverse, light on dark, across the page */
function AccountAdvert({ savedCount }: { savedCount: number }) {
  return (
    <aside className="gazette-advert" aria-labelledby="gazette-advert-title">
      <span className="gazette-advert-kicker">Advertisement</span>
      <h3 id="gazette-advert-title" className="gazette-advert-title">
        The Army Builder Account
      </h3>
      <p className="gazette-advert-strap">Your armies, kept safe and carried to every device you use</p>
      <ul className="gazette-advert-claims">
        <li>
          <b>No password.</b> Sign in with a link sent to your email.
        </li>
        <li>
          <b>On every device.</b> Phone, tablet and computer, all with the same armies.
        </li>
        <li>
          <b>Nothing left behind.</b>{" "}
          {savedCount > 0
            ? `The ${plural(savedCount, "army", "armies")} in this browser come with you.`
            : "The armies already in this browser come with you."}
        </li>
      </ul>
      <div className="gazette-advert-actions">
        <Button component={Link} href="/sign-in" radius={0} className="gazette-advert-sign-in">
          Sign in
        </Button>
        <Button component={Link} href="/armies" variant="outline" radius={0} className="gazette-advert-armies">
          View my armies
        </Button>
      </div>
      <span className="gazette-advert-small">Accept no substitutes.</span>
    </aside>
  );
}

/**
 * What's new (data/news.ts) as a newspaper's front page, set apart from the paintings above it: a masthead dated
 * to the latest news, the newest entry with a painting as the lead story, and the next six as short despatches,
 * enough to fill the column beside it; under them the coming battle anniversaries, two columns wide, and the
 * site's notices; an advertisement for accounts; then a commander of the day, the books to come and a force from
 * the archives, and the printer's line at the foot.
 */
function Gazette({
  anniversaries,
  builtOn,
  tally,
  savedCount,
  generals,
  forthcoming,
  archive,
}: {
  anniversaries: HomeAnniversary[];
  builtOn: string;
  tally: HomeTally;
  savedCount: number;
  generals: HomeGeneral[];
  forthcoming: HomeForthcoming[];
  archive: HomeArchiveForce[];
}) {
  const lead = NEWS.find((n) => n.art);
  const briefs = NEWS.filter((n) => n !== lead).slice(0, 6);
  if (!lead) return null;
  return (
    <article className="gazette" aria-labelledby="gazette-title">
      <header className="gazette-mast">
        <span>{newsDate(NEWS[0].date, true)}</span>
        <h2 id="gazette-title" className="gazette-title">
          The Army Builder Gazette
        </h2>
        <span>What&apos;s new, from the front</span>
      </header>
      <div className="gazette-body">
        <Link href={lead.href} className="gazette-lead">
          <img src={lead.art} alt="" loading="lazy" />
          <span className="gazette-kind">
            {lead.kind} · {newsDate(lead.date)}
          </span>
          <span className="gazette-headline">{lead.title}</span>
          <span className="gazette-summary">{lead.summary}</span>
        </Link>
        <ul className="gazette-briefs">
          {briefs.map((n) => (
            <li key={n.id}>
              <Link href={n.href}>
                <span className="gazette-kind">
                  {n.kind} · {newsDate(n.date)}
                </span>
                <span className="gazette-brief-title">{n.title}</span>
                <span className="gazette-brief-text">{n.short}</span>
              </Link>
            </li>
          ))}
        </ul>
      </div>
      <div className="gazette-strip">
        <Almanac anniversaries={anniversaries} builtOn={builtOn} />
        <Notices tally={tally} />
      </div>
      <AccountAdvert savedCount={savedCount} />
      <div className="gazette-strip">
        <PortraitOfTheDay generals={generals} builtOn={builtOn} />
        <Forthcoming books={forthcoming} />
        <FromTheArchives forces={archive} builtOn={builtOn} />
      </div>
      <p className="gazette-colophon">
        Printed and published by{" "}
        <a href="https://shakosandsprues.com" target="_blank" rel="noopener">
          Shakos and Sprues
        </a>
        . Army Builder is an unofficial fan tool, not affiliated with Warlord Games.
      </p>
    </article>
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
  eras,
  anniversaries,
  builtOn,
  tally,
  generals,
  forthcoming,
  archive,
}: {
  rulesets: HomeRuleset[];
  supplements: HomeSupplement[];
  /** A few armies, for the app callout's phone preview */
  armies: HomeArmy[];
  /** Historical forces' eras, each with its campaigns */
  eras: HomeForcesEra[];
  /** The battles with pages, for the Gazette's anniversaries */
  anniversaries: HomeAnniversary[];
  /** When the page was built (ISO), for the anniversaries until the reader's own date is known */
  builtOn: string;
  /** The site's holdings, for the Gazette */
  tally: HomeTally;
  /** Famous generals with portraits, for the Gazette's commander of the day */
  generals: HomeGeneral[];
  /** The books still to come */
  forthcoming: HomeForthcoming[];
  /** A month's historical forces, one a day for the Gazette */
  archive: HomeArchiveForce[];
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

      {eras.length > 0 && (
        <Band id="historical-forces">
          <HistoricalForcesBand eras={eras} />
        </Band>
      )}

      {/* What's new, after everything else the site does */}
      <Band id="whats-new" tone="tint">
        <Gazette
          anniversaries={anniversaries}
          builtOn={builtOn}
          tally={tally}
          savedCount={savedCount}
          generals={generals}
          forthcoming={forthcoming}
          archive={archive}
        />
      </Band>
    </Stack>
  );
}
