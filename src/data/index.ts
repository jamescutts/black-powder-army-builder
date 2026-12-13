import type { Nation, Supplement } from "./types";
import { DEFAULT_RULESET_ID, getRuleset, type Terms } from "./rulesets";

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

// The earlier Community Lists (Ottoman Empire, Prussia 1806) are archived in src/data/archive/community-lists, kept
// but not loaded.

// --- Blood in the Sands (Tim Richardson's fan-made supplement, Napoleon in Egypt 1798-1801) ---
// Written by scripts/lists/blood_in_the_sands.py: change the tables there and run it, rather than editing these
import bloodInTheSandsSupplement from "./supplements/blood-in-the-sands/supplement.json";
import bisArmyOfTheOrient from "./supplements/blood-in-the-sands/nations/army-of-the-orient.json";
import bisArmyOfTheBeys from "./supplements/blood-in-the-sands/nations/army-of-the-beys.json";
import bisArmyOfTheSublimePorte from "./supplements/blood-in-the-sands/nations/army-of-the-sublime-porte.json";
import bisAbercrombyExpedition from "./supplements/blood-in-the-sands/nations/abercromby-expedition.json";

// --- The Devil's Playground (Pike & Shotte, the Thirty Years War 1618-1648) ---
// Written by scripts/lists/devils_playground.py: change the tables there and run it, rather than editing these
import devilsPlaygroundSupplement from "./supplements/devils-playground/supplement.json";
import dpHolyRomanEmpire1618 from "./supplements/devils-playground/nations/holy-roman-empire-1618.json";
import dpCatholicLeague from "./supplements/devils-playground/nations/catholic-league.json";
import dpPalatinateBohemia from "./supplements/devils-playground/nations/palatinate-bohemia.json";
import dpProtestantGermanState from "./supplements/devils-playground/nations/protestant-german-state.json";
import dpSpanish1618 from "./supplements/devils-playground/nations/spanish-1618.json";
import dpUnitedProvinces from "./supplements/devils-playground/nations/united-provinces.json";
import dpDanish from "./supplements/devils-playground/nations/danish.json";
import dpHolyRomanEmpire1625 from "./supplements/devils-playground/nations/holy-roman-empire-1625.json";
import dpEnglish from "./supplements/devils-playground/nations/english.json";
import dpSwedish1618 from "./supplements/devils-playground/nations/swedish-1618.json";
import dpSaxon from "./supplements/devils-playground/nations/saxon.json";
import dpFrench1635 from "./supplements/devils-playground/nations/french-1635.json";
import dpHolyRomanEmpire1635 from "./supplements/devils-playground/nations/holy-roman-empire-1635.json";
import dpSwedish1635 from "./supplements/devils-playground/nations/swedish-1635.json";

// --- To Kill a King (Pike & Shotte, the British Civil Wars 1639-1651) ---
// Written by scripts/lists/to_kill_a_king.py: change the tables there and run it, rather than editing these
import toKillAKingSupplement from "./supplements/to-kill-a-king/supplement.json";
import tkScotsCovenanter1639 from "./supplements/to-kill-a-king/nations/scots-covenanter-1639.json";
import tkScotsRoyalist1639 from "./supplements/to-kill-a-king/nations/scots-royalist-1639.json";
import tkEnglish1639 from "./supplements/to-kill-a-king/nations/english-1639.json";
import tkEarlyRoyalist from "./supplements/to-kill-a-king/nations/early-royalist.json";
import tkEarlyOxford from "./supplements/to-kill-a-king/nations/early-oxford.json";
import tkLateOxford from "./supplements/to-kill-a-king/nations/late-oxford.json";
import tkCornish1643 from "./supplements/to-kill-a-king/nations/cornish-1643.json";
import tkWestern1644 from "./supplements/to-kill-a-king/nations/western-1644.json";
import tkNorthernRoyalist from "./supplements/to-kill-a-king/nations/northern-royalist.json";
import tkWelshMarches from "./supplements/to-kill-a-king/nations/welsh-marches.json";
import tkEssex from "./supplements/to-kill-a-king/nations/essex.json";
import tkWaller from "./supplements/to-kill-a-king/nations/waller.json";
import tkFairfaxNorthern from "./supplements/to-kill-a-king/nations/fairfax-northern.json";
import tkEasternAssociation from "./supplements/to-kill-a-king/nations/eastern-association.json";
import tkClubmen from "./supplements/to-kill-a-king/nations/clubmen.json";
import tkNewModelArmy from "./supplements/to-kill-a-king/nations/new-model-army.json";
import tkScotsCovenanter from "./supplements/to-kill-a-king/nations/scots-covenanter.json";
import tkMontrose1644 from "./supplements/to-kill-a-king/nations/montrose-1644.json";
import tkMontrose1645 from "./supplements/to-kill-a-king/nations/montrose-1645.json";
import tkMontroseTraditional from "./supplements/to-kill-a-king/nations/montrose-traditional.json";
import tkIrishConfederate from "./supplements/to-kill-a-king/nations/irish-confederate.json";
import tkAngloScots from "./supplements/to-kill-a-king/nations/anglo-scots.json";
import tkOrmond from "./supplements/to-kill-a-king/nations/ormond.json";
import warsOfTheSamuraiSupplement from "./supplements/wars-of-the-samurai/supplement.json";
import wsSamuraiClan from "./supplements/wars-of-the-samurai/nations/samurai-clan.json";
import wsOda from "./supplements/wars-of-the-samurai/nations/oda.json";
import wsToyotomi from "./supplements/wars-of-the-samurai/nations/toyotomi.json";
import wsMatsudaira from "./supplements/wars-of-the-samurai/nations/matsudaira.json";
import wsTokugawa from "./supplements/wars-of-the-samurai/nations/tokugawa.json";
import wsTakeda from "./supplements/wars-of-the-samurai/nations/takeda.json";
import wsUesugi from "./supplements/wars-of-the-samurai/nations/uesugi.json";
import wsHojo from "./supplements/wars-of-the-samurai/nations/hojo.json";
import wsShimazu from "./supplements/wars-of-the-samurai/nations/shimazu.json";
import wsMori from "./supplements/wars-of-the-samurai/nations/mori.json";
import wsImagawa from "./supplements/wars-of-the-samurai/nations/imagawa.json";
import wsDate from "./supplements/wars-of-the-samurai/nations/date.json";
import wsIkkoIkki from "./supplements/wars-of-the-samurai/nations/ikko-ikki.json";
import wsShinobiOfIga from "./supplements/wars-of-the-samurai/nations/shinobi-of-iga.json";
import warsOfTheRosesSupplement from "./supplements/the-wars-of-the-roses/supplement.json";
import wrWarsOfTheRoses from "./supplements/the-wars-of-the-roses/nations/wars-of-the-roses.json";
import onceAndFutureKingSupplement from "./supplements/once-and-future-king/supplement.json";
import okArthurianBritish from "./supplements/once-and-future-king/nations/arthurian-british.json";
import okAgeOfTyrants from "./supplements/once-and-future-king/nations/age-of-tyrants.json";
import okSaxons from "./supplements/once-and-future-king/nations/saxons.json";
import okPicts from "./supplements/once-and-future-king/nations/picts.json";
import okScotsIrish from "./supplements/once-and-future-king/nations/scots-irish.json";
import okWelsh from "./supplements/once-and-future-king/nations/welsh.json";
import okRomans from "./supplements/once-and-future-king/nations/romans.json";
import okPerfidiousAlliance from "./supplements/once-and-future-king/nations/perfidious-alliance.json";
import deathAndTheLandsknechtSupplement from "./supplements/death-and-the-landsknecht/supplement.json";
import dlItalianStates from "./supplements/death-and-the-landsknecht/nations/italian-states.json";
import dlVenetian from "./supplements/death-and-the-landsknecht/nations/venetian.json";
import dlVenetianOverseas from "./supplements/death-and-the-landsknecht/nations/venetian-overseas.json";
import dlFrenchItalianWars from "./supplements/death-and-the-landsknecht/nations/french-italian-wars.json";
import dlSpanishItalianWars from "./supplements/death-and-the-landsknecht/nations/spanish-italian-wars.json";
import dlSwissConfederacy from "./supplements/death-and-the-landsknecht/nations/swiss-confederacy.json";
import dlGermanImperial from "./supplements/death-and-the-landsknecht/nations/german-imperial.json";
import dlGermanPeasants from "./supplements/death-and-the-landsknecht/nations/german-peasants.json";
import dlEnglish1513 from "./supplements/death-and-the-landsknecht/nations/english-1513.json";
import dlScottish1513 from "./supplements/death-and-the-landsknecht/nations/scottish-1513.json";
import dlOttomanTurkish from "./supplements/death-and-the-landsknecht/nations/ottoman-turkish.json";
import pyrrhicWarsSupplement from "./supplements/the-pyrrhic-wars/supplement.json";
import pwMacedonianSuccessors from "./supplements/the-pyrrhic-wars/nations/macedonian-successors.json";
import pwEarlyEpirote from "./supplements/the-pyrrhic-wars/nations/early-epirote.json";
import pwSouthernIllyrian from "./supplements/the-pyrrhic-wars/nations/southern-illyrian-kingdoms.json";
import pwPyrrhusInItaly from "./supplements/the-pyrrhic-wars/nations/pyrrhus-in-italy.json";
import pwRepublicanRoman from "./supplements/the-pyrrhic-wars/nations/republican-roman.json";
import pwMagnaGraecia from "./supplements/the-pyrrhic-wars/nations/magna-graecia.json";
import pwSouthernCentralItalian from "./supplements/the-pyrrhic-wars/nations/southern-central-italian.json";
import pwSicilianPyrrhic from "./supplements/the-pyrrhic-wars/nations/sicilian-pyrrhic.json";
import pwCarthaginian from "./supplements/the-pyrrhic-wars/nations/carthaginian.json";
import pwSyracusan from "./supplements/the-pyrrhic-wars/nations/syracusan.json";
import pwLatePyrrhic from "./supplements/the-pyrrhic-wars/nations/late-pyrrhic.json";
import pwAntigonid from "./supplements/the-pyrrhic-wars/nations/antigonid.json";
import caesarsGallicWarsSupplement from "./supplements/caesars-gallic-wars/supplement.json";
import cgwRoman from "./supplements/caesars-gallic-wars/nations/caesars-legions.json";
import cgwHelvetii from "./supplements/caesars-gallic-wars/nations/helvetii.json";
import cgwGauls from "./supplements/caesars-gallic-wars/nations/gauls.json";
import cgwBelgae from "./supplements/caesars-gallic-wars/nations/belgae.json";
import cgwBritons from "./supplements/caesars-gallic-wars/nations/britons.json";
import cgwGermani from "./supplements/caesars-gallic-wars/nations/germani.json";
import lastArgumentOfKingsSupplement from "./supplements/last-argument-of-kings/supplement.json";
import laokBritish1700 from "./supplements/last-argument-of-kings/nations/british-1700.json";
import laokFrench1700 from "./supplements/last-argument-of-kings/nations/french-1700.json";
import laokAustrian1700 from "./supplements/last-argument-of-kings/nations/austrian-1700.json";
import laokPrussian1740 from "./supplements/last-argument-of-kings/nations/prussian-1740.json";
import laokRussian1700 from "./supplements/last-argument-of-kings/nations/russian-1700.json";
import laokSwedish1700 from "./supplements/last-argument-of-kings/nations/swedish-1700.json";
import laokOttoman1700 from "./supplements/last-argument-of-kings/nations/ottoman-1700.json";
import laokJacobite1745 from "./supplements/last-argument-of-kings/nations/jacobite-1745.json";
import laokBritishAmerica1700 from "./supplements/last-argument-of-kings/nations/british-america-1700.json";
import laokFrenchAmerica1700 from "./supplements/last-argument-of-kings/nations/french-america-1700.json";
import laokNativeAmerican1700 from "./supplements/last-argument-of-kings/nations/native-american-1700.json";
import laokColonialIndia1700 from "./supplements/last-argument-of-kings/nations/colonial-india-1700.json";
import laokNativeIndia1700 from "./supplements/last-argument-of-kings/nations/native-india-1700.json";
import rebellionSupplement from "./supplements/rebellion/supplement.json";
import rebellionCrown from "./supplements/rebellion/nations/rebellion-crown.json";
import rebellionRebels from "./supplements/rebellion/nations/rebellion-rebels.json";
import rebellionFrench from "./supplements/rebellion/nations/rebellion-french.json";
import zuluSupplement from "./supplements/zulu/supplement.json";
import zuluBritish from "./supplements/zulu/nations/zulu-british.json";
import zuluKingdom from "./supplements/zulu/nations/zulu-kingdom.json";
import nileSupplement from "./supplements/blood-on-the-nile/supplement.json";
import nileBritish from "./supplements/blood-on-the-nile/nations/nile-british.json";
import nileEgyptian from "./supplements/blood-on-the-nile/nations/nile-egyptian.json";
import nileMahdist from "./supplements/blood-on-the-nile/nations/nile-mahdist.json";
import epicRevolutionSupplement from "./supplements/epic-battles-revolution/supplement.json";
import epicRevolutionBritish from "./supplements/epic-battles-revolution/nations/ebr-british.json";
import epicRevolutionContinental from "./supplements/epic-battles-revolution/nations/ebr-continental.json";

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

/**
 * Every supplement, those in private preview included (Blood in the Sands): their pages are built and their lists can
 * be opened, but they're only listed for a visitor who has unlocked them with the preview's code (lib/preview.ts).
 */
export const allSupplements: Supplement[] = [
  clashOfEaglesSupplement as Supplement,
  albionTriumphant1Supplement as Supplement,
  albionTriumphant2Supplement as Supplement,
  gloryHallelujahSupplement as Supplement,
  bloodInTheSandsSupplement as Supplement,
  devilsPlaygroundSupplement as Supplement,
  toKillAKingSupplement as Supplement,
  warsOfTheSamuraiSupplement as Supplement,
  warsOfTheRosesSupplement as Supplement,
  onceAndFutureKingSupplement as Supplement,
  pyrrhicWarsSupplement as Supplement,
  deathAndTheLandsknechtSupplement as Supplement,
  caesarsGallicWarsSupplement as Supplement,
  lastArgumentOfKingsSupplement as Supplement,
  rebellionSupplement as Supplement,
  zuluSupplement as Supplement,
  nileSupplement as Supplement,
  epicRevolutionSupplement as Supplement,
];

/** The supplements listed for everyone: in the picker, on the home page, in search and the sitemap */
export const supplements: Supplement[] = allSupplements.filter((s) => !s.preview);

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

const bloodInTheSandsNations = withSupplement("blood-in-the-sands", [
  bisArmyOfTheOrient,
  bisArmyOfTheBeys,
  bisArmyOfTheSublimePorte,
  bisAbercrombyExpedition,
] as unknown as NationSource[]);

const devilsPlaygroundNations = withSupplement("devils-playground", [
  dpHolyRomanEmpire1618,
  dpCatholicLeague,
  dpPalatinateBohemia,
  dpProtestantGermanState,
  dpSpanish1618,
  dpUnitedProvinces,
  dpDanish,
  dpHolyRomanEmpire1625,
  dpEnglish,
  dpSwedish1618,
  dpSaxon,
  dpFrench1635,
  dpHolyRomanEmpire1635,
  dpSwedish1635,
] as unknown as NationSource[]);

const toKillAKingNations = withSupplement("to-kill-a-king", [
  tkScotsCovenanter1639,
  tkScotsRoyalist1639,
  tkEnglish1639,
  tkEarlyRoyalist,
  tkEarlyOxford,
  tkLateOxford,
  tkCornish1643,
  tkWestern1644,
  tkNorthernRoyalist,
  tkWelshMarches,
  tkEssex,
  tkWaller,
  tkFairfaxNorthern,
  tkEasternAssociation,
  tkNewModelArmy,
  tkScotsCovenanter,
  tkMontrose1644,
  tkMontrose1645,
  tkMontroseTraditional,
  tkIrishConfederate,
  tkAngloScots,
  tkOrmond,
  tkClubmen,
] as unknown as NationSource[]);

const warsOfTheSamuraiNations = withSupplement("wars-of-the-samurai", [
  wsSamuraiClan,
  wsOda,
  wsToyotomi,
  wsMatsudaira,
  wsTokugawa,
  wsTakeda,
  wsUesugi,
  wsHojo,
  wsShimazu,
  wsMori,
  wsImagawa,
  wsDate,
  wsIkkoIkki,
  wsShinobiOfIga,
] as unknown as NationSource[]);

const warsOfTheRosesNations = withSupplement("the-wars-of-the-roses", [wrWarsOfTheRoses] as unknown as NationSource[]);

const onceAndFutureKingNations = withSupplement("once-and-future-king", [
  okArthurianBritish,
  okAgeOfTyrants,
  okSaxons,
  okPicts,
  okScotsIrish,
  okWelsh,
  okRomans,
  okPerfidiousAlliance,
] as unknown as NationSource[]);

const pyrrhicWarsNations = withSupplement("the-pyrrhic-wars", [
  pwMacedonianSuccessors,
  pwEarlyEpirote,
  pwSouthernIllyrian,
  pwPyrrhusInItaly,
  pwRepublicanRoman,
  pwMagnaGraecia,
  pwSouthernCentralItalian,
  pwSicilianPyrrhic,
  pwCarthaginian,
  pwSyracusan,
  pwLatePyrrhic,
  pwAntigonid,
] as unknown as NationSource[]);

const deathAndTheLandsknechtNations = withSupplement("death-and-the-landsknecht", [
  dlItalianStates,
  dlVenetian,
  dlVenetianOverseas,
  dlFrenchItalianWars,
  dlSpanishItalianWars,
  dlSwissConfederacy,
  dlGermanImperial,
  dlGermanPeasants,
  dlEnglish1513,
  dlScottish1513,
  dlOttomanTurkish,
] as unknown as NationSource[]);

const caesarsGallicWarsNations = withSupplement("caesars-gallic-wars", [
  cgwRoman,
  cgwHelvetii,
  cgwGauls,
  cgwBelgae,
  cgwBritons,
  cgwGermani,
] as unknown as NationSource[]);

const lastArgumentOfKingsNations = withSupplement("last-argument-of-kings", [
  laokBritish1700,
  laokFrench1700,
  laokAustrian1700,
  laokPrussian1740,
  laokRussian1700,
  laokSwedish1700,
  laokOttoman1700,
  laokJacobite1745,
  laokBritishAmerica1700,
  laokFrenchAmerica1700,
  laokNativeAmerican1700,
  laokColonialIndia1700,
  laokNativeIndia1700,
] as unknown as NationSource[]);

const rebellionNations = withSupplement("rebellion", [
  rebellionCrown,
  rebellionRebels,
  rebellionFrench,
] as unknown as NationSource[]);

const zuluNations = withSupplement("zulu", [
  zuluBritish,
  zuluKingdom,
] as unknown as NationSource[]);

const nileNations = withSupplement("blood-on-the-nile", [
  nileBritish,
  nileEgyptian,
  nileMahdist,
] as unknown as NationSource[]);

const epicRevolutionNations = withSupplement("epic-battles-revolution", [
  epicRevolutionBritish,
  epicRevolutionContinental,
] as unknown as NationSource[]);

/** Every army list, those of supplements in preview included */
export const allNations: Nation[] = [
  ...clashOfEaglesNations,
  ...albionTriumphant1Nations,
  ...albionTriumphant2Nations,
  ...gloryHallelujahNations,
  ...bloodInTheSandsNations,
  ...devilsPlaygroundNations,
  ...toKillAKingNations,
  ...warsOfTheSamuraiNations,
  ...warsOfTheRosesNations,
  ...onceAndFutureKingNations,
  ...pyrrhicWarsNations,
  ...deathAndTheLandsknechtNations,
  ...caesarsGallicWarsNations,
  ...lastArgumentOfKingsNations,
  ...rebellionNations,
  ...zuluNations,
  ...nileNations,
  ...epicRevolutionNations,
];

/** The army lists listed for everyone: not those of a supplement in preview */
export const nations: Nation[] = allNations.filter((n) => supplements.some((s) => s.id === n.supplementId));

/**
 * Official supplements still to come: shown in the supplement lists with a "Coming soon" badge, with no army lists
 * or pages yet. Move one into `supplements` once its lists are written.
 */
export const upcomingSupplements: Supplement[] = [
  // Hail Caesar's books, in date order; the army list book and Age of Bronze both start with the first armies
  {
    id: "hail-caesar-army-lists",
    ruleset: "hail-caesar",
    name: "Army Lists: Biblical to Early Medieval",
    blurb: "Hail Caesar's army list book: 123 armies, from Old Kingdom Egypt and Sumer around 3000 BC to the early 13th century.",
    year: -3000,
    link: { label: "Hail Caesar Army Lists at Warlord Games", url: "https://store.warlordgames.com/products/digital-hail-caesar-army-lists-biblical-to-early-medieval-pdf" },
  },
  {
    id: "age-of-bronze",
    ruleset: "hail-caesar",
    name: "Age of Bronze",
    blurb: "Hail Caesar supplement covering the Bronze Age, 3000-1000 BC: chariot-borne nobles and their followers with bronze spears, axes and swords, in the heroic age of legend.",
    year: -3000,
    link: { label: "Age of Bronze at Warlord Games", url: "https://store.warlordgames.com/products/hail-caesar-age-of-bronze-supplement" },
  },
  {
    id: "the-peloponnesian-war",
    ruleset: "hail-caesar",
    name: "The Peloponnesian War",
    blurb: "Hail Caesar supplement covering the Peloponnesian War, 431-404 BC: Athens and the Delian League against Sparta and the Peloponnesian League.",
    year: -431,
    link: { label: "The Peloponnesian War at Warlord Games", url: "https://store.warlordgames.com/products/the-peloponnesian-war-hail-caesar-supplement-with-pericles-book-miniature" },
  },
  {
    id: "romes-conquest-of-the-east",
    ruleset: "hail-caesar",
    name: "Rome's Conquest of the East",
    blurb: "Hail Caesar supplement covering the Mithridatic Wars, 88-63 BC: Rome against Mithridates VI of Pontus across Greece and Anatolia.",
    year: -88,
    link: { label: "Rome's Conquest of the East at Warlord Games", url: "https://store.warlordgames.com/products/romes-conquest-of-the-east-hail-caesar-supplement" },
  },
  {
    id: "age-of-caesar",
    ruleset: "hail-caesar",
    name: "Age of Caesar",
    blurb: "Hail Caesar supplement covering Julius Caesar's career: Ariovistus and Vercingetorix in Gaul, then the Civil War against Pompey and the last battles in Africa against King Juba of Numidia.",
    year: -58,
    link: { label: "Age of Caesar at Warlord Games", url: "https://store.warlordgames.com/products/age-of-caesar-hail-caesar-supplement" },
  },
  {
    id: "germania",
    ruleset: "hail-caesar",
    name: "Germania",
    blurb: "Hail Caesar supplement covering Rome's wars in Germany: Arminius's destruction of three legions in the Teutoburg Forest in AD 9, and what followed.",
    year: 9,
    link: { label: "Germania at Warlord Games", url: "https://store.warlordgames.com/products/germania-hail-caesar-supplement" },
  },
  {
    id: "britannia",
    ruleset: "hail-caesar",
    name: "Britannia!",
    blurb: "Hail Caesar supplement covering the Roman invasion of Britain from AD 43: the legions against Caractacus and the British tribes.",
    year: 43,
    link: { label: "Britannia! at Warlord Games", url: "https://store.warlordgames.com/products/digital-britannia-hail-caesar-supplement-pdf" },
  },
  {
    id: "romes-dacian-wars",
    ruleset: "hail-caesar",
    name: "Rome's Dacian Wars",
    blurb: "Hail Caesar supplement covering Trajan's invasions of Dacia, AD 101-106, against King Decebalus and his tribesmen.",
    year: 101,
    link: { label: "Rome's Dacian Wars at Warlord Games", url: "https://store.warlordgames.com/products/hail-caesar-rome-s-dacian-wars" },
  },
  {
    id: "shield-wall",
    ruleset: "hail-caesar",
    name: "Shield Wall",
    blurb: "Hail Caesar supplement covering the Dark Ages in the British Isles, around AD 400-1000, from Badon Hill to Brunanburh.",
    year: 400,
    link: { label: "Shield Wall at Warlord Games", url: "https://store.warlordgames.com/products/shieldwall-pdf" },
  },
  {
    id: "dark-and-bloody-ground",
    name: "A Dark and Bloody Ground",
    blurb: "Black Powder supplement covering the French and Indian War, 1754-1763: British regulars, provincials and rangers against the French, the Canadian militia and their Indian allies.",
    year: 1754,
    link: { label: "A Dark and Bloody Ground at Warlord Games", url: "https://store.warlordgames.com/products/dark-and-bloody-ground-black-powder-supplement" },
  },
  {
    id: "into-the-valley-of-death",
    name: "Into the Valley of Death",
    blurb: "Black Powder supplement covering the Crimean War, 1854-1856: the British, French, Ottoman and Sardinian armies against Russia, from the Alma to Sevastopol.",
    year: 1854,
    link: { label: "Into the Valley of Death at Warlord Games", url: "https://store.warlordgames.com/products/into-the-valley-of-death-the-crimean-war-black-powder-supplement-with-the-trooper-special-miniature" },
  },
  {
    id: "the-highest-throne",
    ruleset: "pike-and-shotte",
    name: "The Highest Throne",
    blurb: "Pike & Shotte supplement covering the Ottoman Wars: the Ottoman Empire against the Habsburgs and their Christian neighbours.",
    year: 1593,
    link: { label: "The Highest Throne at Warlord Games", url: "https://store.warlordgames.com/products/digital-the-highest-throne-the-ottoman-wars-pike-shotte-pdf" },
  },
];

/** The id of the rule set a supplement is written for */
export function rulesetIdOf(supplement: Supplement): string {
  return supplement.ruleset ?? DEFAULT_RULESET_ID;
}

/** What an army list's rule set calls brigades, ratings and its army commander */
export function termsFor(nation: Pick<Nation, "supplementId">): Terms {
  const supplement = getSupplement(nation.supplementId);
  return { ...getRuleset(supplement?.ruleset).terms, ...supplement?.terms };
}

/**
 * A supplement's army lists under their headings (`group`), each heading where its first list comes; one
 * group with no heading when none has one
 */
export function nationGroups(nations: Nation[]): { group?: string; nations: Nation[] }[] {
  const groups: { group?: string; nations: Nation[] }[] = [];
  for (const nation of nations) {
    const found = groups.find((g) => g.group === nation.group);
    if (found) found.nations.push(nation);
    else groups.push({ group: nation.group, nations: [nation] });
  }
  return groups;
}

/** A supplement's page, under its rule set's, e.g. /rules/black-powder/clash-of-eagles */
export function supplementHref(supplement: Supplement): string {
  return `${getRuleset(supplement.ruleset).href}/${supplement.id}`;
}

/** An army list's builder page, under its supplement's, e.g. /rules/black-powder/clash-of-eagles/russia */
export function nationHref(nation: Pick<Nation, "id" | "supplementId">): string {
  const supplement = getSupplement(nation.supplementId);
  return supplement ? `${supplementHref(supplement)}/${nation.id}` : `${getRuleset(DEFAULT_RULESET_ID).href}/${nation.supplementId}/${nation.id}`;
}

/** A rule set's supplements, those in preview included */
/** Books in date order, by the year their wars begin */
export function byDate<T extends Pick<Supplement, "year">>(books: T[]): T[] {
  return [...books].sort((a, b) => (a.year ?? 0) - (b.year ?? 0));
}

export function allSupplementsFor(rulesetId: string): Supplement[] {
  return byDate(allSupplements.filter((s) => rulesetIdOf(s) === rulesetId));
}

/** A rule set's supplements listed for everyone */
export function supplementsFor(rulesetId: string): Supplement[] {
  return byDate(supplements.filter((s) => rulesetIdOf(s) === rulesetId));
}

/** A rule set's books still to come */
export function upcomingSupplementsFor(rulesetId: string): Supplement[] {
  return byDate(upcomingSupplements.filter((s) => rulesetIdOf(s) === rulesetId));
}

/** A rule set's army lists listed for everyone */
export function nationsFor(rulesetId: string): Nation[] {
  const ids = new Set(supplementsFor(rulesetId).map((s) => s.id));
  return nations.filter((n) => ids.has(n.supplementId));
}

/** A rule set's army lists, those of supplements in preview included */
export function allNationsFor(rulesetId: string): Nation[] {
  const ids = new Set(allSupplementsFor(rulesetId).map((s) => s.id));
  return allNations.filter((n) => ids.has(n.supplementId));
}

/** A supplement by id, one in preview included (its pages check the visitor has unlocked it) */
export function getSupplement(id: string): Supplement | undefined {
  return allSupplements.find((s) => s.id === id);
}

/** An army list by id, one in preview included */
export function getNation(id: string): Nation | undefined {
  return allNations.find((n) => n.id === id);
}

export function getNationsForSupplement(supplementId: string): Nation[] {
  return allNations.filter((n) => n.supplementId === supplementId);
}

/** The preview a supplement (or an army list, by its supplement) is in, by the preview's id, or undefined if it's public */
export function previewOf(supplementId: string | undefined): string | undefined {
  return supplementId ? getSupplement(supplementId)?.preview : undefined;
}
