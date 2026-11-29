import type { Nation, Supplement } from "./types";

// --- A Clash of Eagles (Black Powder, Russia 1812) ---
// Nation JSON files carry no id back to their supplement — that link comes purely from folder
// placement (src/data/supplements/<supplement-id>/nations/*.json) and the grouping below.
import clashOfEaglesSupplement from "./supplements/clash-of-eagles/supplement.json";
import coeRussia from "./supplements/clash-of-eagles/nations/russia.json";
import coeFrance from "./supplements/clash-of-eagles/nations/france.json";
import coeFrenchImperialGuard from "./supplements/clash-of-eagles/nations/french-imperial-guard.json";
import coeVistulaLegion from "./supplements/clash-of-eagles/nations/vistula-legion.json";
import coeGrandDuchyOfWarsaw from "./supplements/clash-of-eagles/nations/grand-duchy-of-warsaw.json";
import coeConfederationOfTheRhine from "./supplements/clash-of-eagles/nations/confederation-of-the-rhine.json";
import coeWurttemberg from "./supplements/clash-of-eagles/nations/wurttemberg.json";
import coeBavaria from "./supplements/clash-of-eagles/nations/bavaria.json";
import coeSaxony from "./supplements/clash-of-eagles/nations/saxony.json";
import coeWestphalia from "./supplements/clash-of-eagles/nations/westphalia.json";
import coeAustria from "./supplements/clash-of-eagles/nations/austria.json";
import coeItaly from "./supplements/clash-of-eagles/nations/italy.json";
import coeNaples from "./supplements/clash-of-eagles/nations/naples.json";
import coePrussia from "./supplements/clash-of-eagles/nations/prussia.json";

// --- Albion Triumphant: The Peninsular Campaign ---
import albionTriumphant1Supplement from "./supplements/albion-triumphant-1/supplement.json";
import at1PeninsularBritish from "./supplements/albion-triumphant-1/nations/peninsular-british.json";
import at1PeninsularFrench from "./supplements/albion-triumphant-1/nations/peninsular-french.json";
import at1Spanish from "./supplements/albion-triumphant-1/nations/spanish.json";

// --- Albion Triumphant: The Hundred Days ---
import albionTriumphant2Supplement from "./supplements/albion-triumphant-2/supplement.json";
import at2AngloNetherlandsBritish from "./supplements/albion-triumphant-2/nations/anglo-netherlands-british.json";
import at2Brunswick from "./supplements/albion-triumphant-2/nations/brunswick.json";
import at2DutchBelgianNassau from "./supplements/albion-triumphant-2/nations/dutch-belgian-nassau.json";
import at2FrenchArmyCorps from "./supplements/albion-triumphant-2/nations/french-army-corps.json";
import at2FrenchImperialGuard from "./supplements/albion-triumphant-2/nations/french-imperial-guard-1815.json";
import at2Prussians from "./supplements/albion-triumphant-2/nations/prussians-1815.json";

// --- Glory Hallelujah! (Black Powder, the American Civil War) ---
// Written by scripts/lists/glory_hallelujah.py: change the tables there and run it, rather than editing these
import gloryHallelujahSupplement from "./supplements/glory-hallelujah/supplement.json";
import ghUnionEast from "./supplements/glory-hallelujah/nations/union-east.json";
import ghConfederateEast from "./supplements/glory-hallelujah/nations/confederate-east.json";
import ghUnionWest from "./supplements/glory-hallelujah/nations/union-west.json";
import ghConfederateWest from "./supplements/glory-hallelujah/nations/confederate-west.json";

// --- Community Lists ---
import communityListsSupplement from "./supplements/community-lists/supplement.json";
import clOttomanEmpire from "./supplements/community-lists/nations/ottoman-empire.json";
import clPrussia1806 from "./supplements/community-lists/nations/prussia-1806.json";

// --- Blood in the Sands (Tim Richardson's fan-made supplement, Napoleon in Egypt 1798-1801) ---
// Written by scripts/lists/blood_in_the_sands.py: change the tables there and run it, rather than editing these
import bloodInTheSandsSupplement from "./supplements/blood-in-the-sands/supplement.json";
import bisArmyOfTheOrient from "./supplements/blood-in-the-sands/nations/army-of-the-orient.json";
import bisArmyOfTheBeys from "./supplements/blood-in-the-sands/nations/army-of-the-beys.json";
import bisArmyOfTheSublimePorte from "./supplements/blood-in-the-sands/nations/army-of-the-sublime-porte.json";
import bisAbercrombyExpedition from "./supplements/blood-in-the-sands/nations/abercromby-expedition.json";

type NationSource = Omit<Nation, "supplementId">;

function withSupplement(supplementId: string, list: NationSource[]): Nation[] {
  return list.map((n) => ({ ...n, supplementId }));
}

/**
 * To add a new supplement:
 * 1. Create src/data/supplements/<supplement-id>/supplement.json ({ id, name, blurb })
 * 2. Create src/data/supplements/<supplement-id>/nations/<nation-id>.json for each army list
 *    (no supplement reference needed inside the file — the folder is the source of truth)
 * 3. Import the supplement.json and each nation file here, then add a `withSupplement(...)`
 *    block below and append its result to `nations`.
 */

// Community supplements (Community Lists, Blood in the Sands) are unofficial/fan-made and off by default;
// set NEXT_PUBLIC_SHOW_COMMUNITY_LISTS=true (e.g. in a preview/staging environment) to show them.
export const showCommunityLists = process.env.NEXT_PUBLIC_SHOW_COMMUNITY_LISTS === "true";

export const supplements: Supplement[] = [
  clashOfEaglesSupplement as Supplement,
  albionTriumphant1Supplement as Supplement,
  albionTriumphant2Supplement as Supplement,
  gloryHallelujahSupplement as Supplement,
  ...(showCommunityLists ? [bloodInTheSandsSupplement as Supplement, communityListsSupplement as Supplement] : []),
];

const clashOfEaglesNations = withSupplement("clash-of-eagles", [
  coeRussia,
  coeFrance,
  coeFrenchImperialGuard,
  coeVistulaLegion,
  coeGrandDuchyOfWarsaw,
  coeWurttemberg,
  coeBavaria,
  coeSaxony,
  coeWestphalia,
  coeConfederationOfTheRhine,
  coeAustria,
  coeItaly,
  coeNaples,
  coePrussia,
] as NationSource[]);

const albionTriumphant1Nations = withSupplement("albion-triumphant-1", [
  at1PeninsularBritish,
  at1PeninsularFrench,
  at1Spanish,
] as NationSource[]);

const albionTriumphant2Nations = withSupplement("albion-triumphant-2", [
  at2AngloNetherlandsBritish,
  at2Brunswick,
  at2DutchBelgianNassau,
  at2FrenchArmyCorps,
  at2FrenchImperialGuard,
  at2Prussians,
] as NationSource[]);

const gloryHallelujahNations = withSupplement("glory-hallelujah", [
  ghUnionEast,
  ghConfederateEast,
  ghUnionWest,
  ghConfederateWest,
] as unknown as NationSource[]);

const communityListsNations = withSupplement("community-lists", [
  clOttomanEmpire,
  clPrussia1806,
] as NationSource[]);

const bloodInTheSandsNations = withSupplement("blood-in-the-sands", [
  bisArmyOfTheOrient,
  bisArmyOfTheBeys,
  bisArmyOfTheSublimePorte,
  bisAbercrombyExpedition,
] as unknown as NationSource[]);

export const nations: Nation[] = [
  ...clashOfEaglesNations,
  ...albionTriumphant1Nations,
  ...albionTriumphant2Nations,
  ...gloryHallelujahNations,
  ...(showCommunityLists ? [...bloodInTheSandsNations, ...communityListsNations] : []),
];

/**
 * Official supplements still to come: shown in the supplement lists with a "Coming soon" badge, with no army lists
 * or pages yet. Move one into `supplements` once its lists are written.
 */
export const upcomingSupplements: Supplement[] = [
  {
    id: "last-argument-of-kings",
    name: "The Last Argument of Kings",
    blurb: "Black Powder supplement covering the wars of the 18th century, 1700-1775: Marlborough and Charles XII, Frederick the Great, the Forty-Five, and the struggle for America and India.",
  },
  {
    id: "dark-and-bloody-ground",
    name: "A Dark and Bloody Ground",
    blurb: "Black Powder supplement covering the French and Indian War, 1754-1763: British regulars, provincials and rangers against the French, the Canadian militia and their Indian allies.",
  },
  {
    id: "rebellion",
    name: "Rebellion!",
    blurb: "Black Powder supplement covering the American War of Independence, 1775-1783: the British, Loyalists and Hessians against the Continentals, militia and their French allies.",
  },
  {
    id: "into-the-valley-of-death",
    name: "Into the Valley of Death",
    blurb: "Black Powder supplement covering the Crimean War, 1854-1856: the British, French, Ottoman and Sardinian armies against Russia, from the Alma to Sevastopol.",
  },
  {
    id: "zulu",
    name: "Zulu!",
    blurb: "Black Powder supplement covering the Anglo-Zulu War of 1879, from Isandlwana and Rorke's Drift to Ulundi.",
  },
  {
    id: "blood-on-the-nile",
    name: "Blood on the Nile",
    blurb: "Black Powder supplement covering Britain's wars in Egypt and the Sudan, 1882-1898, from Tel-el-Kebir to Omdurman.",
  },
];

export function getSupplement(id: string): Supplement | undefined {
  return supplements.find((s) => s.id === id);
}

export function getNation(id: string): Nation | undefined {
  return nations.find((n) => n.id === id);
}

export function getNationsForSupplement(supplementId: string): Nation[] {
  return nations.filter((n) => n.supplementId === supplementId);
}
