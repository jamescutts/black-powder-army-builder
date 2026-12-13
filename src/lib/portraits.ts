import type { HistoricalArt, Nation, UnitEntry } from "@/data/types";
import type { RosterState, RosterUnitLine } from "@/types/army";
import { commanderOf } from "@/lib/units";
import { everyBattle, everyCampaign, getForce } from "@/data/battles";
import named from "@/data/commander-portraits.json";
import generals from "@/data/general-portraits.json";

// The army lists' named commanders' portraits, by unit id (written by scripts/forces/commanders.py)
const NAMED = named as Record<string, HistoricalArt>;

/**
 * The portrait of an army's commander, for the roster's head: a named commander of the list's, when one leads
 * it, else the commander of the historical force the list was started from, when that force has one.
 */
export function armyPortrait(roster: RosterState, nation?: Nation): HistoricalArt | undefined {
  for (const line of roster.commandItems) {
    const p = NAMED[line.unitId] ?? variantPortrait(line, nation?.units.find((u) => u.id === line.unitId));
    if (p) return p;
  }
  const force = roster.sourceForceId ? getForce(roster.sourceForceId)?.portrait : undefined;
  // Else the general the army commander is named after, else the commander of the general's own division, or the
  // first famous division commander picked (the Wars of the Roses' general leads a division of his own)
  return (
    force ??
    roster.commandItems.map((l) => portraitByName(l.name, roster.nationId)).find(Boolean) ??
    // The general's own division first, where he leads one
    [...roster.brigadeInstances]
      .sort((a, b) => Number(b.key === roster.generalBrigadeKey) - Number(a.key === roster.generalBrigadeKey))
      .map((bi) => bi.commanderLine && variantPortrait(bi.commanderLine, nation?.units.find((u) => u.id === bi.commanderLine!.unitId)))
      .find((p): p is HistoricalArt => !!p)
  );
}

/**
 * A commander's portrait: a named general's own (Wellington), else that of the general he's named after, by the
 * player or a historical force (McClernand as a Commanding General), or picked as (Custer as a Staff Rating)
 */
export function commanderPortrait(
  line: RosterUnitLine,
  unit: UnitEntry | undefined,
  nationId: string
): HistoricalArt | undefined {
  if (unit && NAMED[unit.id]) return NAMED[unit.id];
  const own = variantPortrait(line, unit);
  if (own) return own;
  const who = unit ? commanderOf(unit, line.variantLabel) : undefined;
  return portraitByName(line.name?.trim() || (who?.named ? who.name : undefined), nationId);
}

/** The portrait of the famous general picked as a commander's choice (the Wars of the Roses' nobles) */
function variantPortrait(line: RosterUnitLine, unit: UnitEntry | undefined): HistoricalArt | undefined {
  return unit?.variants?.find((v) => v.label === line.variantLabel)?.portrait;
}

// ---------------------------------------------------------------------------------------------------------------
// Portraits by name: a commander the player (or a historical force) has named after a general we have a picture
// of gets that picture, though he's a generic commander in the list (McClernand as a Commanding General).

// Ranks, titles and joining words that come before or between a general's names, never his name itself
const NOT_NAMES = new Set(
  [
    "gen", "gén", "general", "général", "generale", "de", "division", "brigade", "maj", "major", "brig", "brigadier", "lt", "col",
    "colonel", "fml", "fzm", "gdk", "gm", "marshal", "maréchal", "mariscal", "campo", "field", "sir", "lord", "hon",
    "prince", "crown", "archduke", "duke", "count", "graf", "baron", "freiherr", "earl", "capt", "captain", "oberst",
    "generalmajor", "generalleutnant", "feldmarschall", "admiral", "the", "of", "and", "with", "under", "jr", "sr",
    "lieutenant", "commandant", "chief", "brevet",
  ]
);
// Particles that belong to a surname but differ between writers ("von Kleist", "Kleist")
const PARTICLES = new Set(["von", "van", "der", "den", "de", "du", "des", "d", "la", "le", "zu"]);

const fold = (s: string) =>
  s
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase();

/** A name as its surname and given-name initials: "Maj-Gen John A. McClernand" → mcclernand, "ja" */
function nameKey(name: string): { surname: string; initials: string } | undefined {
  // The man's name, not what follows a comma ("Arthur Wellesley, Duke of Wellington")
  const words = fold(name.split(",")[0])
    .split(/[\s]+/)
    // "Maj-Gen" and "Gen-Lt" are ranks; "Lefebvre-Desnouettes" is a name
    .flatMap((w) => (w.split("-").every((p) => NOT_NAMES.has(p.replace(/\./g, ""))) ? [] : [w]))
    .map((w) => w.replace(/[.'’]/g, ""))
    .filter((w) => w && !NOT_NAMES.has(w));
  const named = words.filter((w) => !PARTICLES.has(w));
  // "Pirch I" and "Pirch II" were brothers: the numeral is part of the name
  const numeral = named.length > 1 && /^(i{1,3}|iv|v)$/.test(named[named.length - 1]) ? named.pop() : undefined;
  const last = named.pop();
  if (!last) return undefined;
  const surname = numeral ? `${last} ${numeral}` : last;
  return { surname, initials: named.map((w) => w[0]).join("") };
}

interface NamedPortrait {
  surname: string;
  initials: string;
  portrait: HistoricalArt;
  /** The armies the general led, where known, to tell apart two of one surname */
  nations: Set<string>;
  /** Found only for those armies, not for another general of his name in any other (the brigade generals) */
  onlyHere?: boolean;
}

let INDEX: Map<string, NamedPortrait[]> | undefined;

function portraitIndex(): Map<string, NamedPortrait[]> {
  if (INDEX) return INDEX;
  const index = new Map<string, NamedPortrait[]>();
  const add = (name: string | undefined, portrait: HistoricalArt | undefined, nations: string[] = [], onlyHere = false) => {
    const key = name && portrait ? nameKey(name) : undefined;
    if (!key || !portrait) return;
    const list = index.get(key.surname) ?? [];
    const same = list.find((p) => p.portrait.src === portrait.src && p.initials === key.initials);
    if (same) nations.forEach((n) => same.nations.add(n));
    else list.push({ ...key, portrait, nations: new Set(nations), ...(onlyHere ? { onlyHere } : {}) });
    index.set(key.surname, list);
  };
  for (const battle of everyBattle) {
    for (const force of battle.forces) {
      // The force's portrait is of its commander, the first of its command
      add(force.command?.[0]?.name, force.portrait, [force.nationId]);
      if (force.portrait) add(force.portrait.title, force.portrait, [force.nationId]);
    }
    for (const [side, info] of Object.entries(battle.sides ?? {})) {
      const nations = battle.forces.filter((f) => f.side === side).map((f) => f.nationId);
      add(info.commander, info.portrait, nations);
      if (info.portrait) add(info.portrait.title, info.portrait, nations);
    }
  }
  for (const campaign of everyCampaign) {
    for (const c of campaign.commanders ?? []) {
      add(c.name, c.portrait);
      if (c.portrait) add(c.portrait.title, c.portrait);
    }
  }
  for (const p of Object.values(NAMED)) add(p.title, p);
  // Brigade generals with no force of their own to show them on (Leclerc), found by their portraits' titles
  for (const g of generals as { nations: string[]; portrait: HistoricalArt }[]) add(g.portrait.title, g.portrait, g.nations, true);
  INDEX = index;
  return index;
}

/**
 * The portrait of the general a commander is named after, if we have one and can tell which he is: his surname
 * must match, and his initials where both names give them; of two left, the one who led this army.
 */
export function portraitByName(name: string | undefined, nationId?: string): HistoricalArt | undefined {
  const key = name ? nameKey(name) : undefined;
  if (!key) return undefined;
  let found = (portraitIndex().get(key.surname) ?? []).filter(
    (p) => !key.initials || !p.initials || p.initials[0] === key.initials[0]
  );
  // A brigade general known only from his own lists isn't taken for another of his name elsewhere: Sir John Stuart
  // isn't J.E.B. Stuart, and Charles Leclerc (dead in 1802) isn't the Leclerc of 1812
  found = found.filter((p) => !p.onlyHere || (nationId !== undefined && p.nations.has(nationId)));
  // Those whose initials agree in full first, then one who led this army
  const exact = found.filter((p) => key.initials && p.initials === key.initials);
  if (exact.length > 0) found = exact;
  const distinct = (list: NamedPortrait[]) => new Set(list.map((p) => p.portrait.src)).size;
  if (distinct(found) > 1 && nationId) found = found.filter((p) => p.nations.has(nationId));
  return distinct(found) === 1 ? found[0].portrait : undefined;
}
