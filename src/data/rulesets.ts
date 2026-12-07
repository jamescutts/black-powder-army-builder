/** A game system the site builds army lists for, shown on the home page and in site search */
export interface Ruleset {
  id: string;
  name: string;
  blurb: string;
  href: string;
  /** The kind of warfare it covers, over its card on the home page, e.g. "Horse and musket" */
  era: string;
  /** What its picker page says under its name: what the rules are for, then what to do */
  intro: string;
  /** Where to get the rulebook: its Warlord Games store page */
  link: { label: string; url: string };
  /** What its books call things, used wherever the builder, roster and checks name them */
  terms: Terms;
  /** The unit stats its books give, in their order, as the roster sheet's columns */
  stats: StatColumn[];
}

/** A unit stat (its field on a unit), with its short and full names */
export interface StatColumn {
  key: StatKey;
  short: string;
  long: string;
}

export type StatKey =
  | "handToHand"
  | "shooting"
  | "clash"
  | "sustained"
  | "shortRange"
  | "longRange"
  | "morale"
  | "stamina"
  | "stands";

/** An Epic Battles book's units' stands, after the rule set's stats */
export const STANDS_STAT: StatColumn = { key: "stands", short: "Stands", long: "Stands (bases)" };

const BLACK_POWDER_STATS: StatColumn[] = [
  { key: "handToHand", short: "H2H", long: "Hand-to-hand" },
  { key: "shooting", short: "Sh", long: "Shooting" },
  { key: "morale", short: "Mo", long: "Morale" },
  { key: "stamina", short: "St", long: "Stamina" },
];

const HAIL_CAESAR_STATS: StatColumn[] = [
  { key: "clash", short: "Cl", long: "Clash" },
  { key: "sustained", short: "Su", long: "Sustained" },
  { key: "shortRange", short: "SR", long: "Short range" },
  { key: "longRange", short: "LR", long: "Long range" },
  { key: "morale", short: "Mo", long: "Morale save" },
  { key: "stamina", short: "St", long: "Stamina" },
];

/** A rule set's words for the builder's parts, lower case: the UI capitalises them where they start a sentence */
export interface Terms {
  /** A commander's formation of units: Black Powder's brigade, Pike & Shotte's battalia */
  brigade: string;
  brigades: string;
  /** A commander's rating: Black Powder's Staff Rating, Pike & Shotte's Command Rating */
  rating: string;
  /** The general over the whole army: Black Powder's army commander, Pike & Shotte's overall commander */
  armyCommander: string;
}

const BLACK_POWDER_TERMS: Terms = {
  brigade: "brigade",
  brigades: "brigades",
  rating: "Staff Rating",
  armyCommander: "army commander",
};

// In date order, by the period each covers: the home page, My armies and their menus list them so
export const RULESETS: Ruleset[] = [
  {
    id: "hail-caesar",
    name: "Hail Caesar",
    blurb: "Warlord Games' mass-battle rules for ancient and medieval warfare, from the Bronze Age to the Wars of the Roses.",
    href: "/rules/hail-caesar",
    era: "Ancient and medieval",
    intro: "Warlord Games' mass-battle rules for ancient and medieval warfare, from the chariots of the Bronze Age to Rome's legions and the Wars of the Roses. Choose a supplement, then the army you want to build.",
    link: { label: "Hail Caesar at Warlord Games", url: "https://store.warlordgames.com/collections/hail-caesar" },
    // A commander leads a division, and the army's general the whole army, each with a Leadership rating
    terms: { brigade: "division", brigades: "divisions", rating: "Leadership", armyCommander: "general" },
    stats: HAIL_CAESAR_STATS,
  },
  {
    id: "pike-and-shotte",
    name: "Pike & Shotte",
    blurb: "Warlord Games' mass-battle rules for the age of pike and shot, 1500-1700.",
    href: "/rules/pike-and-shotte",
    era: "Pike and shot",
    intro: "Warlord Games' mass-battle rules for the age of pike and shot, from the Italian Wars to the Thirty Years War and the English Civil War. Choose a supplement, then the army you want to build.",
    link: { label: "Pike & Shotte at Warlord Games", url: "https://store.warlordgames.com/collections/pike-shotte" },
    // A commander leads a battalia of horse, foot and ordnance (the plural is the same), with a Command Rating
    terms: { brigade: "battalia", brigades: "battalia", rating: "Command Rating", armyCommander: "overall commander" },
    stats: BLACK_POWDER_STATS,
  },
  {
    id: "black-powder",
    name: "Black Powder",
    blurb: "Warlord Games' mass-battle rules for horse-and-musket warfare, 1700-1900.",
    href: "/rules/black-powder",
    era: "Horse and musket",
    intro: "Warlord Games' mass-battle rules for horse-and-musket warfare. Choose a supplement, then the army you want to build.",
    link: { label: "Black Powder at Warlord Games", url: "https://store.warlordgames.com/collections/rules-books/black-powder" },
    terms: BLACK_POWDER_TERMS,
    stats: BLACK_POWDER_STATS,
  },
];

/** The page listing the rule sets, each with its own page of supplements under it */
export const RULES_PATH = "/rules";

/** The rule set every supplement belongs to unless it says otherwise */
export const DEFAULT_RULESET_ID = "black-powder";

/** "brigade" → "Brigade", to start a sentence or a title */
export const capital = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

export function getRuleset(id: string | undefined): Ruleset {
  return RULESETS.find((r) => r.id === (id ?? DEFAULT_RULESET_ID)) ?? RULESETS.find((r) => r.id === DEFAULT_RULESET_ID)!;
}

// Each rule set's span of history, for the hero's timeline and the rule set cards, by id. Its share of the
// timeline is rough, so the three read as a line through history without Hail Caesar's millennia swamping it.
export const PERIODS: Record<string, { dates: string; span: number }> = {
  "hail-caesar": { dates: "3000 BC – AD 1487", span: 2 },
  "pike-and-shotte": { dates: "1500 – 1700", span: 1 },
  "black-powder": { dates: "1700 – 1900", span: 1 },
};
