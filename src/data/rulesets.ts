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
  /**
   * The private preview (lib/preview.ts) it's part of, if it's not listed yet: left out of the home page, search,
   * the sitemap and My armies' menus, though its pages are built
   */
  preview?: string;
}

/** A unit stat (its field on a unit), with its short and full names */
export interface StatColumn {
  key: StatKey;
  short: string;
  long: string;
}

export type StatKey = "handToHand" | "shooting" | "clash" | "sustained" | "shortRange" | "longRange" | "morale" | "stamina";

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
export const ALL_RULESETS: Ruleset[] = [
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
  {
    id: "gates-of-antares",
    name: "Beyond the Gates of Antares",
    blurb: "Rick Priestley's science-fiction skirmish game of the far future, now kept by its players at Antares Nexus.",
    href: "/rules/gates-of-antares",
    era: "Science fiction",
    intro: "Rick Priestley's science-fiction skirmish game, with free army lists from Antares Nexus. Choose a faction, then a selector, and build your force squad by squad.",
    link: { label: "Beyond the Gates of Antares at Antares Nexus", url: "https://antaresnexus.com/" },
    // Squads rather than brigades: these are only used where the builder's shared parts name things
    terms: { brigade: "unit", brigades: "units", rating: "Command", armyCommander: "commander" },
    // Each model has its own profile (M, Ag, Acc and so on), shown in the Antares builder rather than the roster sheet
    stats: [],
    preview: "antares",
  },
];

/** The page listing the rule sets, each with its own page of supplements under it */
export const RULES_PATH = "/rules";

/** The rule sets listed for everyone: not those in a private preview */
export const RULESETS: Ruleset[] = ALL_RULESETS.filter((r) => !r.preview);

/** The rule set every supplement belongs to unless it says otherwise */
export const DEFAULT_RULESET_ID = "black-powder";

/** "brigade" → "Brigade", to start a sentence or a title */
export const capital = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

export function getRuleset(id: string | undefined): Ruleset {
  return ALL_RULESETS.find((r) => r.id === (id ?? DEFAULT_RULESET_ID)) ?? ALL_RULESETS.find((r) => r.id === DEFAULT_RULESET_ID)!;
}
