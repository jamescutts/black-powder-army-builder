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
}

export const RULESETS: Ruleset[] = [
  {
    id: "black-powder",
    name: "Black Powder",
    blurb: "Warlord Games' mass-battle rules for horse-and-musket warfare, 1700-1900.",
    href: "/black-powder",
    era: "Horse and musket",
    intro: "Warlord Games' mass-battle rules for horse-and-musket warfare. Choose a supplement, then the army you want to build.",
    link: { label: "Black Powder at Warlord Games", url: "https://store.warlordgames.com/collections/rules-books/black-powder" },
  },
  {
    id: "pike-and-shotte",
    name: "Pike & Shotte",
    blurb: "Warlord Games' mass-battle rules for the age of pike and shot, 1500-1700.",
    href: "/pike-and-shotte",
    era: "Pike and shot",
    intro: "Warlord Games' mass-battle rules for the age of pike and shot, from the Italian Wars to the Thirty Years War and the English Civil War. Choose a supplement, then the army you want to build.",
    link: { label: "Pike & Shotte at Warlord Games", url: "https://store.warlordgames.com/collections/pike-shotte" },
  },
];

/** The rule set every supplement belongs to unless it says otherwise */
export const DEFAULT_RULESET_ID = "black-powder";

export function getRuleset(id: string | undefined): Ruleset {
  return RULESETS.find((r) => r.id === (id ?? DEFAULT_RULESET_ID)) ?? RULESETS[0];
}
