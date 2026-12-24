// Each battle's strengths, as historians give them: men and guns on each side, with cavalry where the source
// splits it out, shown across the foot of the battle page's header in place of the forces' unit counts. Keyed by
// battle id, and kept apart from the battles' files so the generators that write those can't overwrite them.
//
// Figures are those of each battle's Wikipedia infobox (its Strength row), read in November 2026, kept as ranges
// where it gives them. Where it gives both an army's total and the part engaged, the part engaged is shown.

export interface SideStrength {
  /** The side, or sides together, as the battle names them (or as the source does, for one with no forces here) */
  label: string;
  men: string;
  guns?: string;
  cavalry?: string;
  /** Only part of the army fought: the men shown are those engaged */
  engaged?: boolean;
  /** Anything else the source counts separately, e.g. "and 20,000 Cossacks" */
  extra?: string;
}

export const battleStrengths: Record<string, SideStrength[]> = {
  // The British Civil Wars
  edgehill: [
    { label: "Royalist", men: "15,000", guns: "20" },
    { label: "Parliamentarian", men: "14,700", guns: "30" },
  ],
  "st-fagans": [
    { label: "Royalist", men: "8,000" },
    { label: "Parliamentarian", men: "2,700" },
  ],
  "colchester-1648": [
    { label: "Royalist", men: "4,000" },
    { label: "Parliamentarian", men: "5,000", extra: "plus reinforcements" },
  ],
  "preston-1648": [
    { label: "Royalist", men: "24,000", extra: "not all engaged" },
    { label: "Parliamentarian", men: "11,100", extra: "9,000 engaged" },
  ],
  carbisdale: [
    { label: "Royalist", men: "1,240" },
    { label: "Covenanter", men: "656" },
  ],
  "dunbar-1650": [
    { label: "Scottish", men: "10,000–12,500", guns: "32" },
    { label: "English", men: "11,000", guns: "22" },
  ],
  inverkeithing: [
    { label: "Scottish", men: "4,000+" },
    { label: "English", men: "4,000" },
  ],
  "worcester-1651": [
    { label: "Royalist", men: "16,000" },
    { label: "Parliamentarian", men: "28,000" },
  ],
  benburb: [
    { label: "Confederate", men: "5,000" },
    { label: "Covenanter", men: "6,000", guns: "6" },
  ],
  "dungans-hill": [
    { label: "Parliamentarian", men: "6,500" },
    { label: "Confederate", men: "8,000" },
  ],
  rathmines: [
    { label: "Parliamentarian", men: "5,200" },
    { label: "Royalist", men: "11,000" },
  ],
  drogheda: [
    { label: "Parliamentarian", men: "12,000", guns: "11 siege guns" },
    { label: "Royalist", men: "2,547" },
  ],
  newburn: [
    { label: "Covenanter", men: "20,000" },
    { label: "English", men: "5,000", guns: "8" },
  ],
  "bristol-1643": [
    { label: "Royalist", men: "10,500", guns: "20" },
    { label: "Parliamentarian", men: "1,800", guns: "100", extra: "and some town militia" },
  ],
  "gloucester-1643": [
    { label: "Royalist", men: "15,650+" },
    { label: "Parliamentarian", men: "1,500", extra: "and Essex's relief army of 15,000" },
  ],
  lostwithiel: [
    { label: "Royalist", men: "19,000" },
    { label: "Parliamentarian", men: "9,500" },
  ],
  langport: [
    { label: "Royalist", men: "7,000" },
    { label: "Parliamentarian", men: "10,000" },
  ],
  "rowton-heath": [
    { label: "Royalist", men: "3,500 horse", extra: "and some foot" },
    { label: "Parliamentarian", men: "3,850", extra: "3,350 horse and 500 musketeers" },
  ],
  "stow-on-the-wold": [
    { label: "Royalist", men: "3,500" },
    { label: "Parliamentarian", men: "3,100" },
  ],
  "powick-bridge": [
    { label: "Royalist", men: "1,000 horse and dragoons" },
    { label: "Parliamentarian", men: "1,000 horse and dragoons" },
  ],
  "braddock-down": [
    { label: "Royalist", men: "5,000", guns: "2" },
    { label: "Parliamentarian", men: "4,000" },
  ],
  "hopton-heath": [
    { label: "Royalist", men: "1,200" },
    { label: "Parliamentarian", men: "1,400" },
  ],
  "chalgrove-field": [
    { label: "Royalist", men: "2,000", extra: "1,150 horse, 350 dragoons, 500 foot" },
    { label: "Parliamentarian", men: "1,000", extra: "only about 300 engaged" },
  ],
  winceby: [
    { label: "Royalist", men: "2,500–3,000 horse" },
    { label: "Parliamentarian", men: "5,000", extra: "3,000 horse; the foot not engaged" },
  ],
  nantwich: [
    { label: "Royalist", men: "3,800" },
    { label: "Parliamentarian", men: "4,800", extra: "and some hundreds of cudgellers" },
  ],
  "newbury-1644": [
    { label: "Royalist", men: "8,500" },
    { label: "Parliamentarian", men: "19,000" },
  ],
  stratton: [
    { label: "Royalist", men: "2,900", guns: "8" },
    { label: "Parliamentarian", men: "5,600", guns: "13" },
  ],
  "adwalton-moor": [
    { label: "Royalist", men: "7,000" },
    { label: "Parliamentarian", men: "7,500", extra: "with local countrymen" },
  ],
  lansdown: [
    { label: "Royalist", men: "6,300", guns: "16" },
    { label: "Parliamentarian", men: "4,000" },
  ],
  "roundway-down": [
    { label: "Royalist", men: "1,800 horse", extra: "and some 3,000 Cornish foot from Devizes" },
    { label: "Parliamentarian", men: "5,000", guns: "8" },
  ],
  "newbury-1643": [
    { label: "Royalist", men: "14,000", guns: "20" },
    { label: "Parliamentarian", men: "14,000" },
  ],
  cheriton: [
    { label: "Royalist", men: "6,000" },
    { label: "Parliamentarian", men: "10,000" },
  ],
  "cropredy-bridge": [
    { label: "Royalist", men: "9,000", extra: "only part engaged" },
    { label: "Parliamentarian", men: "9,000", extra: "only part engaged" },
  ],
  tippermuir: [
    { label: "Royalist", men: "2,000–3,000 foot", extra: "and 150 horse" },
    { label: "Covenanter", men: "2,000–7,000 foot", extra: "and 400–800 horse; disputed" },
  ],
  "aberdeen-1644": [
    { label: "Royalist", men: "1,580" },
    { label: "Covenanter", men: "2,300" },
  ],
  inverlochy: [
    { label: "Royalist", men: "1,500" },
    { label: "Covenanter", men: "2,000–3,500" },
  ],
  auldearn: [
    { label: "Royalist", men: "1,550" },
    { label: "Covenanter", men: "3,900" },
  ],
  alford: [
    { label: "Royalist", men: "2,250–2,300" },
    { label: "Covenanter", men: "2,500–2,600" },
  ],
  kilsyth: [
    { label: "Royalist", men: "3,500" },
    { label: "Covenanter", men: "4,300" },
  ],
  philiphaugh: [
    { label: "Royalist", men: "800" },
    { label: "Covenanter", men: "7,000" },
  ],
  "marston-moor": [
    { label: "Royalist", men: "17,500" },
    { label: "Allied", men: "24,500" },
  ],
  naseby: [
    { label: "Royalist", men: "7,400" },
    { label: "Parliamentarian", men: "13,676" },
  ],
  // The Pyrrhic Wars
  heraclea: [
    { label: "Epirote", men: "c. 35,000", cavalry: "4,000", extra: "and 20 elephants" },
    { label: "Roman", men: "at least 42,400", cavalry: "2,400" },
  ],
  asculum: [
    { label: "Roman", men: "c. 40,000", extra: "78,000 by Dionysius; and 4,400 Apulian allies" },
    { label: "Epirote", men: "c. 40,000", extra: "78,000 by Dionysius; and 19 elephants" },
  ],
  lilybaeum: [
    { label: "Epirote", men: "unknown" },
    { label: "Carthaginian", men: "unknown" },
  ],
  beneventum: [
    { label: "Roman", men: "20,000–25,000", extra: "modern estimates" },
    { label: "Epirote", men: "20,000–40,000", extra: "and at least 10 elephants" },
  ],
  aous: [
    { label: "Epirote", men: "8,500", cavalry: "500", extra: "and Gallic mercenaries" },
    { label: "Antigonid", men: "unknown" },
  ],
  sparta: [
    { label: "Epirote", men: "27,000", extra: "and 24 elephants" },
    { label: "Spartan", men: "2,000", extra: "and Areus's 2,000 and Antigonus's mercenaries later" },
  ],
  argos: [
    { label: "Epirote", men: "27,000", cavalry: "2,000", extra: "and 24 elephants" },
    { label: "Antigonid and Argive", men: "unknown", extra: "with 1,000 Spartans and Cretans" },
  ],
  // Caesar's Gallic Wars
  arar: [
    { label: "Roman", men: "c. 30,000", extra: "six legions, three of them engaged" },
    { label: "Helvetian", men: "92,000", extra: "the Tigurini, a quarter of them, engaged" },
  ],
  bibracte: [
    { label: "Roman", men: "30,000", cavalry: "4,000", engaged: true, extra: "of 40,000" },
    { label: "Helvetian", men: "90,000", extra: "Caesar's count, with 278,000 non-combatants; 12,000–50,000 by modern estimates" },
  ],
  vosges: [
    { label: "Roman", men: "25,000–30,000", extra: "six legions, with cavalry and auxiliaries" },
    { label: "Germanic", men: "120,000", extra: "Caesar's claim" },
  ],
  axona: [
    { label: "Roman", men: "40,000–45,000", extra: "eight legions, with cavalry and auxiliaries" },
    { label: "Belgic", men: "at least 50,000", extra: "perhaps the whole Belgic league of 288,000" },
  ],
  sabis: [
    { label: "Roman", men: "30,000–45,000", extra: "eight legions, with auxiliaries and allies" },
    { label: "Belgic", men: "75,000" },
  ],
  "britain-55": [
    { label: "Roman", men: "7,000–10,000", extra: "legionaries; the cavalry never landed" },
    { label: "British", men: "unknown" },
  ],
  "britain-54": [
    { label: "Roman", men: "17,500–25,000", cavalry: "2,000" },
    { label: "British", men: "unknown", extra: "with 4,000 chariots" },
  ],
  atuatuca: [
    { label: "Roman", men: "15 cohorts", extra: "a legion and five cohorts" },
    { label: "Belgic", men: "unknown" },
  ],
  avaricum: [
    { label: "Roman", men: "30,000–40,000", extra: "25,000–30,000 legionaries" },
    { label: "Gallic", men: "unknown", extra: "40,000 people in the town, Caesar says" },
  ],
  gergovia: [
    { label: "Roman", men: "20,000–45,000", extra: "Romans, auxiliaries and allies" },
    { label: "Gallic", men: "30,000", extra: "mostly Arverni" },
  ],
  lutetia: [
    { label: "Roman", men: "four legions", cavalry: "2,000" },
    { label: "Gallic", men: "unknown" },
  ],
  alesia: [
    { label: "Roman", men: "30,000–50,000", extra: "legionaries, and 10,000 auxiliaries" },
    { label: "Gallic", men: "70,000–180,000", extra: "by modern estimates, 20,000–80,000 of them besieged; 328,000–470,000 by the ancient sources" },
  ],
  uxellodunum: [
    { label: "Roman", men: "4½ legions", extra: "and cavalry" },
    { label: "Gallic", men: "over 15,000" },
  ],
  // Arthurian Britain
  alleluia: [
    { label: "British", men: "unknown" },
    { label: "Pictish and Saxon", men: "unknown" },
  ],
  aylesford: [
    { label: "Saxon", men: "unknown" },
    { label: "British", men: "unknown" },
  ],
  crayford: [
    { label: "Saxon", men: "unknown" },
    { label: "British", men: "unknown", extra: "4,000 killed, the chronicle says" },
  ],
  pevensey: [
    { label: "Saxon", men: "unknown" },
    { label: "British", men: "unknown", extra: "none left alive, the chronicle says" },
  ],
  badon: [
    { label: "British", men: "unknown", extra: "960 killed by Arthur in one charge, says the Historia Brittonum" },
    { label: "Saxon", men: "unknown" },
  ],
  charford: [
    { label: "Saxon", men: "unknown" },
    { label: "British", men: "unknown" },
  ],
  camlann: [
    { label: "Arthurian", men: "unknown" },
    { label: "Rebel", men: "unknown", extra: "twice Arthur's, in the French romances" },
  ],
  // The War of the Spanish Succession
  schellenberg: [
    { label: "Allied", men: "22,000" },
    { label: "Franco-Bavarian", men: "12,000", guns: "8" },
  ],
  blenheim: [
    { label: "Allied", men: "52,000", guns: "66" },
    { label: "Franco-Bavarian", men: "56,000", guns: "90" },
  ],
  ramillies: [
    { label: "Allied", men: "62,000" },
    { label: "French", men: "60,000" },
  ],
  turin: [
    { label: "Allied", men: "36,000", extra: "in all, with the garrison" },
    { label: "French", men: "60,000", extra: "in all, with the siege lines" },
  ],
  almansa: [
    { label: "Allied", men: "16,000–16,500" },
    { label: "Bourbon", men: "21,000–25,000" },
  ],
  oudenarde: [
    { label: "Allied", men: "90,000" },
    { label: "French", men: "90,000" },
  ],
  malplaquet: [
    { label: "Allied", men: "86,000–110,000", guns: "100" },
    { label: "French", men: "75,000–90,000", guns: "80" },
  ],
  villaviciosa: [
    { label: "Allied", men: "12,000", extra: "without Charles's cavalry" },
    { label: "Bourbon", men: "20,000" },
  ],
  denain: [
    { label: "French", men: "24,000–26,000", engaged: true, extra: "of 70,000" },
    { label: "Allied", men: "8,500–10,500", engaged: true, extra: "of 100,000" },
  ],
  chiari: [
    { label: "Imperial", men: "22,000" },
    { label: "Bourbon", men: "38,000" },
  ],
  luzzara: [
    { label: "Imperial", men: "26,000" },
    { label: "Bourbon", men: "30,000–35,000" },
  ],
  friedlingen: [
    { label: "French", men: "17,000", guns: "35" },
    { label: "Imperial", men: "14,000" },
  ],
  "hochstadt-1703": [
    { label: "Imperial", men: "18,000" },
    { label: "Franco-Bavarian", men: "23,000" },
  ],
  "cassano-1705": [
    { label: "French", men: "22,000–24,000" },
    { label: "Imperial", men: "20,000–24,000" },
  ],
  calcinato: [
    { label: "French", men: "23,000" },
    { label: "Imperial", men: "10,000–12,000" },
  ],
  wynendael: [
    { label: "Allied", men: "7,500" },
    { label: "French", men: "22,000" },
  ],
  "saragossa-1710": [
    { label: "Allied", men: "22,000–30,000" },
    { label: "Bourbon", men: "18,000–23,000", guns: "up to 36" },
  ],
  brihuega: [
    { label: "Bourbon", men: "10,000" },
    { label: "Allied", men: "4,000" },
  ],
  // The Seven Years' War in Europe
  lobositz: [
    { label: "Prussian", men: "28,300", guns: "98" },
    { label: "Austrian", men: "33,354", guns: "94" },
  ],
  prague: [
    { label: "Prussian", men: "64,000" },
    { label: "Austrian", men: "60,000–61,000" },
  ],
  kolin: [
    { label: "Prussian", men: "33,000–34,000", guns: "90" },
    { label: "Austrian", men: "53,790–54,000", guns: "154" },
  ],
  hastenbeck: [
    { label: "Allied", men: "35,000", guns: "28" },
    { label: "French", men: "60,000", guns: "68" },
  ],
  "gross-jagersdorf": [
    { label: "Prussian", men: "24,700–27,700" },
    { label: "Russian", men: "54,800" },
  ],
  rossbach: [
    { label: "Prussian", men: "22,000", guns: "79" },
    { label: "Franco-Imperial", men: "41,110", guns: "114" },
  ],
  breslau: [
    { label: "Prussian", men: "28,000" },
    { label: "Austrian", men: "60,000" },
  ],
  leuthen: [
    { label: "Prussian", men: "36,000", guns: "167" },
    { label: "Austrian", men: "65,000", guns: "210" },
  ],
  // The Wars of the Roses
  "st-albans-1455": [
    { label: "Yorkist", men: "3,000–7,000" },
    { label: "Lancastrian", men: "2,000" },
  ],
  "blore-heath": [
    { label: "Yorkist", men: "5,000" },
    { label: "Lancastrian", men: "10,000" },
  ],
  northampton: [
    { label: "Yorkist", men: "unknown" },
    { label: "Lancastrian", men: "5,000" },
  ],
  "mortimers-cross": [
    { label: "Yorkist", men: "5,000" },
    { label: "Lancastrian", men: "unknown" },
  ],
  "st-albans-1461": [
    { label: "Lancastrian", men: "15,000" },
    { label: "Yorkist", men: "10,000" },
  ],
  "hedgeley-moor": [
    { label: "Yorkist", men: "6,000" },
    { label: "Lancastrian", men: "5,000" },
  ],
  hexham: [
    { label: "Yorkist", men: "3,000–4,000" },
    { label: "Lancastrian", men: "unknown" },
  ],
  edgcote: [
    { label: "Royal", men: "3,800–6,500", extra: "Pembroke's 3,000–5,000 and Devon's 800–1,500" },
    { label: "Rebel", men: "3,000–5,000" },
  ],
  towton: [
    { label: "Yorkist", men: "50,000" },
    { label: "Lancastrian", men: "50,000" },
  ],
  barnet: [
    { label: "Yorkist", men: "7,000–15,000" },
    { label: "Lancastrian", men: "10,000–30,000" },
  ],
  tewkesbury: [
    { label: "Yorkist", men: "5,000–6,000" },
    { label: "Lancastrian", men: "6,000" },
  ],
  bosworth: [
    { label: "Yorkist", men: "7,500–12,000" },
    { label: "Tudor", men: "5,000–8,000", extra: "including 2,000 French and 1,000 Scots" },
    { label: "Stanley", men: "4,000–6,000" },
  ],
  "stoke-field": [
    { label: "Tudor", men: "12,000" },
    { label: "Yorkist", men: "8,000" },
  ],
  // The Great Northern War
  narva: [
    { label: "Swedish", men: "10,500", guns: "37", extra: "and the Narva garrison of 1,800" },
    { label: "Russian", men: "33,384–37,000", guns: "195" },
  ],
  duna: [
    { label: "Swedish", men: "7,000", engaged: true },
    { label: "Saxon", men: "13,000", engaged: true },
  ],
  erastfer: [
    { label: "Swedish", men: "3,470", guns: "6" },
    { label: "Russian", men: "18,087", guns: "20–30" },
  ],
  kliszow: [
    { label: "Swedish", men: "12,000", guns: "4" },
    { label: "Saxon", men: "23,300", guns: "50", extra: "16,500 Saxons and 6,800 Poles" },
  ],
  hummelshof: [
    { label: "Swedish", men: "6,000–8,000", guns: "17" },
    { label: "Russian", men: "20,000–23,969", guns: "24" },
  ],
  saladen: [
    { label: "Swedish", men: "1,100" },
    { label: "Polish and Russian", men: "6,000" },
  ],
  "pultusk-1703": [
    { label: "Swedish", men: "3,000", cavalry: "3,000" },
    { label: "Saxon", men: "3,500", cavalry: "3,500" },
  ],
  jakobstadt: [
    { label: "Swedish", men: "5,000", extra: "3,000 Swedes and 2,000 Lithuanians" },
    { label: "Polish and Russian", men: "15,000", extra: "10,000 Poles and Lithuanians and 5,000 Russians" },
  ],
  poniec: [
    { label: "Swedish", men: "2,700–5,600", cavalry: "2,700–5,600" },
    { label: "Saxon", men: "5,500–6,000", guns: "9" },
  ],
  gemauerthof: [
    { label: "Swedish", men: "7,000–8,900", guns: "17" },
    { label: "Russian", men: "10,343–20,000", guns: "16" },
  ],
  "warsaw-1705": [
    { label: "Swedish", men: "2,000", cavalry: "1,940" },
    { label: "Saxon", men: "9,500", extra: "3,500 Saxon and 6,000 Polish horse" },
  ],
  fraustadt: [
    { label: "Swedish", men: "9,400" },
    { label: "Saxon", men: "18,000–20,000", guns: "32" },
  ],
  kalisz: [
    { label: "Swedish", men: "12,000–16,360", guns: "10", extra: "4,000–4,360 Swedes and 9,000–12,000 Poles" },
    { label: "Russian and Saxon", men: "32,000–36,000", guns: "17" },
  ],
  holowczyn: [
    { label: "Swedish", men: "12,500" },
    { label: "Russian", men: "28,000–39,000" },
  ],
  malatitze: [
    { label: "Swedish", men: "6,000" },
    { label: "Russian", men: "13,000" },
  ],
  lesnaya: [
    { label: "Swedish", men: "c. 9,000", engaged: true },
    { label: "Russian", men: "17,000", engaged: true, extra: "and c. 3,000 Kalmyks" },
  ],
  veprik: [
    { label: "Swedish", men: "3,000", guns: "20" },
    { label: "Russian", men: "1,500", guns: "3" },
  ],
  poltava: [
    { label: "Swedish", men: "16,500", guns: "4", engaged: true },
    { label: "Russian", men: "42,660", guns: "86", engaged: true },
  ],
  helsingborg: [
    { label: "Swedish", men: "14,000" },
    { label: "Danish", men: "14,000" },
  ],
  gadebusch: [
    { label: "Swedish", men: "12,500", guns: "20–30", cavalry: "6,000" },
    { label: "Danish", men: "17,000", guns: "14", cavalry: "8,700", extra: "13,200 Danes and 3,800 Saxon horse" },
  ],
  palkane: [
    { label: "Swedish", men: "3,700", guns: "28", cavalry: "1,500" },
    { label: "Russian", men: "14,400", guns: "22", cavalry: "5,400" },
  ],
  napue: [
    { label: "Swedish", men: "4,500–5,680", engaged: true },
    { label: "Russian", men: "c. 9,000–10,000", guns: "12" },
  ],
  stresow: [
    { label: "Swedish", men: "2,000", guns: "8" },
    { label: "Prussian", men: "11,500", guns: "26" },
  ],
  // The War of the Austrian Succession
  mollwitz: [
    { label: "Prussian", men: "21,600", guns: "58" },
    { label: "Austrian", men: "15,800–19,000", guns: "19" },
  ],
  dettingen: [
    { label: "Allied", men: "35,000" },
    { label: "French", men: "23,000" },
  ],
  fontenoy: [
    { label: "French", men: "c. 50,000", guns: "100–110" },
    { label: "Allied", men: "c. 50,000", guns: "80–101" },
  ],
  soor: [
    { label: "Prussian", men: "22,500" },
    { label: "Austrian", men: "40,200" },
  ],
  rocoux: [
    { label: "French", men: "100,000–120,000" },
    { label: "Allied", men: "70,000–100,000" },
  ],
  lauffeld: [
    { label: "French", men: "90,000–100,000", guns: "200" },
    { label: "Allied", men: "80,000", guns: "up to 170" },
  ],
  // The Jacobite Rising
  prestonpans: [
    { label: "Jacobite", men: "c. 2,400–2,500" },
    { label: "Government", men: "c. 2,190" },
  ],
  "clifton-moor": [
    { label: "Jacobite", men: "1,000" },
    { label: "Government", men: "500" },
  ],
  inverurie: [
    { label: "Jacobite", men: "900", guns: "5" },
    { label: "Government", men: "500" },
  ],
  "falkirk-muir": [
    { label: "Jacobite", men: "8,000" },
    { label: "Government", men: "7,000" },
  ],
  culloden: [
    { label: "Jacobite", men: "5,000–6,000", guns: "12" },
    { label: "Government", men: "6,900–7,200", guns: "10", extra: "and 6 Coehorn mortars" },
  ],
  // The American War of Independence
  "bunker-hill": [
    { label: "American", men: "c. 2,400" },
    { label: "British", men: "3,000+" },
  ],
  "chattertons-hill": [
    { label: "American", men: "3,100" },
    { label: "British", men: "4,000–7,500" },
  ],
  brandywine: [
    { label: "American", men: "14,600" },
    { label: "British", men: "15,500" },
  ],
  germantown: [
    { label: "American", men: "11,000" },
    { label: "British", men: "9,000" },
  ],
  monmouth: [
    { label: "British", men: "10,000", engaged: true },
    { label: "American", men: "14,300" },
  ],
  "briar-creek": [
    { label: "British", men: "900" },
    { label: "American", men: "1,100" },
  ],
  "hanging-rock": [
    { label: "British", men: "1,400" },
    { label: "American", men: "800" },
  ],
  cowpens: [
    { label: "British", men: "1,150", guns: "2" },
    { label: "American", men: "1,887–1,912" },
  ],
  "guilford-courthouse": [
    { label: "British", men: "2,100" },
    { label: "American", men: "4,500" },
  ],
  "spencers-ordinary": [
    { label: "American", men: "570" },
    { label: "British", men: "400" },
  ],
  "long-island": [
    { label: "British", men: "20,000" },
    { label: "American", men: "10,000" },
  ],
  trenton: [
    { label: "American", men: "2,400" },
    { label: "British", men: "1,500" },
  ],
  princeton: [
    { label: "British", men: "1,200", guns: "6–9" },
    { label: "American", men: "4,500", guns: "35" },
  ],
  hubbardton: [
    { label: "British", men: "1,030" },
    { label: "American", men: "2,000" },
  ],
  bennington: [
    { label: "British", men: "1,350–1,450" },
    { label: "American", men: "2,350–2,850" },
  ],
  "freemans-farm": [
    { label: "British", men: "7,200" },
    { label: "American", men: "9,000" },
  ],
  "bemis-heights": [
    { label: "British", men: "6,600" },
    { label: "American", men: "12,000+" },
  ],
  newport: [
    { label: "British", men: "6,700" },
    { label: "American", men: "10,100" },
  ],
  camden: [
    { label: "British", men: "2,100", guns: "4" },
    { label: "American", men: "4,000", guns: "8" },
  ],
  "kings-mountain": [
    { label: "American", men: "910" },
    { label: "British", men: "1,125" },
  ],
  "weitzels-mill": [
    { label: "British", men: "1,200" },
    { label: "American", men: "600–700" },
  ],
  "eutaw-springs": [
    { label: "British", men: "2,000" },
    { label: "American", men: "2,200" },
  ],
  "yorktown-redoubts": [
    { label: "British", men: "190" },
    { label: "French", men: "400" },
    { label: "American", men: "400" },
  ],
  // The Campaign in Egypt and Syria
  pyramids: [
    { label: "French", men: "25,000" },
    { label: "Mameluke", men: "21,000–50,000", cavalry: "6,000+" },
  ],
  "mount-tabor": [
    { label: "French", men: "4,000" },
    { label: "Ottoman", men: "35,000" },
  ],
  "abukir-1799": [
    { label: "French", men: "10,000", guns: "17", cavalry: "1,000" },
    { label: "Ottoman", men: "7,000–20,000", guns: "30" },
  ],
  canopus: [
    { label: "French", men: "10,000–16,000", guns: "46" },
    { label: "British", men: "12,000–14,200", guns: "35" },
  ],
  // The Peninsular War
  rolica: [
    { label: "Anglo-Portuguese", men: "14,800–15,700", guns: "20" },
    { label: "French", men: "4,000–4,930", guns: "5" },
  ],
  "medina-de-rioseco": [
    { label: "French", men: "13,500–14,000", guns: "32", cavalry: "950–1,200" },
    { label: "Spanish", men: "21,900–22,600", guns: "20", cavalry: "600" },
  ],
  bailen: [
    { label: "French", men: "20,000–24,430" },
    { label: "Spanish", men: "29,770–30,000" },
  ],
  vimeiro: [
    { label: "Anglo-Portuguese", men: "17,000–20,500", guns: "18–19" },
    { label: "French", men: "13,000–14,000", guns: "23–24" },
  ],
  corunna: [
    { label: "British", men: "16,000", guns: "9–12", cavalry: "1,000" },
    { label: "French", men: "15,200", guns: "20", cavalry: "3,200" },
  ],
  talavera: [
    { label: "British", men: "20,641", guns: "30" },
    { label: "Spanish", men: "34,993", guns: "30" },
    { label: "French", men: "46,138", guns: "80" },
  ],
  bussaco: [
    { label: "French", men: "45,774–58,000" },
    { label: "Anglo-Portuguese", men: "32,000–35,765" },
  ],
  "fuentes-de-onoro": [
    { label: "Anglo-Portuguese", men: "34,850–38,000", guns: "48", cavalry: "1,850–2,000" },
    { label: "French", men: "44,500–47,000", guns: "38", cavalry: "4,500–5,000" },
  ],
  albuera: [
    { label: "Anglo-Portuguese and Spanish", men: "35,284" },
    { label: "French", men: "24,260" },
  ],
  salamanca: [
    { label: "Anglo-Portuguese", men: "46,000–51,949" },
    { label: "French", men: "42,000–49,647" },
  ],
  vitoria: [
    { label: "Anglo-Allied and Spanish", men: "81,000–90,000", guns: "96" },
    { label: "French", men: "57,000–60,000", guns: "153" },
  ],
  sorauren: [
    { label: "French", men: "30,000" },
    { label: "Anglo-Portuguese", men: "24,000" },
  ],
  orthez: [
    { label: "French", men: "34,993", guns: "48" },
    { label: "Anglo-Portuguese", men: "44,000", guns: "54" },
  ],

  // The Russian Campaign
  mir: [
    { label: "Polish", men: "3,600", guns: "3" },
    { label: "Russian", men: "8,500", guns: "12" },
  ],
  eckau: [
    { label: "Prussian", men: "7,000", guns: "32" },
    { label: "Russian", men: "3,000–4,000", guns: "10" },
  ],
  saltanovka: [
    { label: "French", men: "21,500–28,000", guns: "55", cavalry: "6,000" },
    { label: "Russian", men: "17,000–20,000", guns: "90" },
  ],
  ostrovno: [
    { label: "French", men: "23,000" },
    { label: "Russian", men: "14,000", guns: "66" },
  ],
  kobrin: [
    { label: "Saxon", men: "2,600", guns: "8", engaged: true },
    { label: "Russian", men: "12,000", guns: "36", engaged: true },
  ],
  klyastitsy: [
    { label: "French", men: "20,000", guns: "114", engaged: true },
    { label: "Russian", men: "17,000", guns: "108" },
  ],
  gorodechno: [
    { label: "Austrian and Saxon", men: "40,000" },
    { label: "Russian", men: "18,000" },
  ],
  smolensk: [
    { label: "French", men: "45,000", engaged: true },
    { label: "Russian", men: "30,000", engaged: true },
  ],
  polotsk: [
    { label: "French and Bavarian", men: "18,000–19,000", guns: "150", engaged: true },
    { label: "Russian", men: "17,000–22,000", guns: "98" },
  ],
  valutino: [
    { label: "French", men: "35,000" },
    { label: "Russian", men: "25,000" },
  ],
  dahlenkirchen: [
    { label: "Prussian", men: "1,500", guns: "8" },
    { label: "Russian", men: "6,000" },
  ],
  borodino: [
    { label: "French", men: "103,000–135,000" },
    { label: "Russian", men: "125,000–160,000" },
  ],
  mesoten: [
    { label: "Prussian", men: "16,000" },
    { label: "Russian", men: "22,000" },
  ],
  tarutino: [
    { label: "French", men: "20,000–26,000" },
    { label: "Russian", men: "36,000", engaged: true },
  ],
  "polotsk-2": [
    { label: "French and Bavarian", men: "23,000–27,000" },
    { label: "Russian", men: "40,000", extra: "and 9,000 militia" },
  ],
  maloyaroslavets: [
    { label: "French", men: "24,000" },
    { label: "Russian", men: "24,000" },
  ],
  vyazma: [
    { label: "French", men: "25,000", engaged: true },
    { label: "Russian", men: "27,000", guns: "80" },
  ],
  krasnoi: [
    { label: "French", men: "41,500", extra: "and 35,000 stragglers" },
    { label: "Russian", men: "50,000–60,000", guns: "500–600", extra: "and 20,000 Cossacks" },
  ],
  berezina: [
    { label: "French", men: "36,000", guns: "250–300", extra: "and 40,000 stragglers" },
    { label: "Russian", men: "61,500–64,000" },
  ],

  // The War of Liberation
  mockern: [
    { label: "French", men: "37,000–50,000", cavalry: "up to 4,000" },
    { label: "Russian and Prussian", men: "20,000–24,000", cavalry: "up to 5,000" },
  ],
  lutzen: [
    { label: "French", men: "78,000–145,000", guns: "372" },
    { label: "Russian and Prussian", men: "70,000–96,000", guns: "552" },
  ],
  bautzen: [
    { label: "French", men: "100,000–200,000" },
    { label: "Russian and Prussian", men: "96,000–97,000" },
  ],
  grossbeeren: [
    { label: "Saxon and French", men: "18,000", guns: "68" },
    { label: "Prussian", men: "32,000", guns: "82" },
  ],
  hanau: [
    { label: "French", men: "17,000–30,000" },
    { label: "Bavarian, Austrian and Russian", men: "43,000" },
  ],
  dennewitz: [
    { label: "French and Saxon", men: "45,000–60,000", guns: "200", engaged: true },
    { label: "Prussian and Russian", men: "50,000", guns: "150", engaged: true },
  ],
  katzbach: [
    { label: "French", men: "60,000–75,000" },
    { label: "Prussian and Russian", men: "80,000–95,000" },
  ],
  luckau: [
    { label: "French", men: "18,000" },
    { label: "Prussian and Russian", men: "21,400" },
  ],
  // No article gives Möckern's own strengths: the French figure is the men of Marmont's VI Corps on Nafziger's
  // order of battle (813JJG); the Prussian, Yorck's on his return the day after (813JJH) and the 7,969 he lost
  dresden: [
    { label: "French", men: "100,000–135,000" },
    { label: "Austrian, Russian and Prussian", men: "200,000–215,000" },
  ],
  // Kulm's allied strength grew through the battle: Ostermann's 15,000–16,000 on the 29th; the infobox's 54,000 is the
  // Russians and Prussians engaged on the 30th, of the 103,000 Bodart counts in all
  kulm: [
    { label: "French", men: "32,000–37,000", guns: "84" },
    { label: "Russian, Austrian and Prussian", men: "54,000–103,000", extra: "15,000–16,000 on the first day" },
  ],
  // Leipzig's infobox gives both days: the armies of the 16th–17th, and the larger ones of the 18th–19th
  leipzig: [
    { label: "French", men: "177,000–195,000", guns: "700–900" },
    { label: "Austrian, Russian, Prussian and Swedish", men: "257,000–359,000", guns: "1,145–1,500" },
  ],
  gohrde: [
    { label: "French", men: "3,000–3,080", guns: "6" },
    { label: "Russian, Prussian and British", men: "12,200–12,300", guns: "38" },
  ],
  liebertwolkwitz: [
    { label: "French", men: "49,000", guns: "156" },
    { label: "Russian, Prussian and Austrian", men: "60,000" },
  ],
  luneburg: [
    { label: "French and Saxon", men: "2,800", guns: "9" },
    { label: "Russian and Prussian", men: "3,100", guns: "6" },
  ],
  "mockern-leipzig": [
    { label: "French", men: "c. 19,000", extra: "with Dombrowski's 2,350 Poles besides" },
    { label: "Prussian", men: "c. 22,600" },
  ],
  haynau: [
    { label: "French", men: "5,000" },
    { label: "Prussian", men: "15,400" },
  ],
  // No source gives Rippach's strengths: the French figure is Souham's division and the Guard cavalry on Nafziger's
  // returns (813EAA, 813EXF); no figure for Winzingerode's cavalry has been found
  rippach: [
    { label: "French", men: "c. 16,000", engaged: true },
    { label: "Russian", men: "not known" },
  ],
  // Wikipedia gives the French army's total and no Russian figure; the Russian rearguard's is Clash of Steel's
  reichenbach: [
    { label: "French", men: "50,000" },
    { label: "Russian", men: "16,000", engaged: true },
  ],
  // Plagwitz has no Wikipedia article; these are Clash of Steel's figures
  plagwitz: [
    { label: "French", men: "7,500" },
    { label: "Russian", men: "25,000" },
  ],
  hagelberg: [
    { label: "French", men: "8,900", guns: "23" },
    { label: "Prussian", men: "11,310", guns: "11" },
  ],
  wartenburg: [
    { label: "French", men: "13,000–15,000", guns: "24" },
    { label: "Prussian", men: "16,000", guns: "64" },
  ],

  // The Campaign in France
  brienne: [
    { label: "French", men: "36,000" },
    { label: "Russian", men: "28,000–30,000" },
  ],
  "la-rothiere": [
    { label: "French", men: "36,140–50,460", guns: "128" },
    { label: "Allied", men: "78,000–123,000", guns: "200" },
  ],

  // The Six Days, and on: infobox figures. Where Wikipedia leaves a row unlabelled (Montmirail, Château-Thierry,
  // Vauchamps), the first figure is taken as the French, as the page lays the sides out
  champaubert: [
    { label: "French", men: "5,000–15,000" },
    { label: "Russian", men: "3,700–5,000", guns: "24" },
  ],
  montmirail: [
    { label: "French", men: "13,000–20,000" },
    { label: "Russian", men: "18,000", guns: "90" },
    { label: "Prussian", men: "9,000", guns: "16" },
  ],
  "chateau-thierry": [
    { label: "French", men: "20,000" },
    { label: "Prussian", men: "17,000" },
    { label: "Russian", men: "17,000" },
  ],
  vauchamps: [
    { label: "French", men: "10,000" },
    { label: "Prussian and Russian", men: "21,500" },
  ],
  mormant: [
    { label: "French", men: "18,000–20,000" },
    { label: "Allied", men: "4,300–9,000" },
  ],
  montereau: [
    { label: "French", men: "30,000", guns: "70–80" },
    { label: "Württemberg and Austrian", men: "15,000–18,000", guns: "40" },
  ],
  "bar-sur-aube": [
    { label: "French", men: "18,000–22,000", guns: "60" },
    { label: "Allied", men: "27,000–30,000", guns: "70" },
  ],
  laubressel: [
    { label: "French", men: "20,000" },
    { label: "Allied", men: "32,000" },
  ],
  craonne: [
    { label: "French", men: "30,000", guns: "102" },
    { label: "Russian", men: "22,300", guns: "96" },
  ],
  laon: [
    { label: "French", men: "47,000–54,000", guns: "260" },
    { label: "Allied", men: "85,000–100,000", guns: "480" },
  ],
  // The fight of the 13th, when Napoleon retook the city
  reims: [
    { label: "French", men: "8,000–10,000" },
    { label: "Russian", men: "7,800–9,000" },
    { label: "Prussian", men: "4,000–5,600" },
  ],
  // Nafziger's figures, the higher of the two the page gives
  limonest: [
    { label: "French", men: "20,000–24,269", guns: "33–36" },
    { label: "Austrian and Hessian", men: "30,000–56,000", guns: "124" },
  ],
  "arcis-sur-aube": [
    { label: "French", men: "28,000–30,000", extra: "18,000 on the first day" },
    { label: "Allied", men: "74,000–107,900" },
  ],
  "fere-champenoise": [
    { label: "French", men: "16,600–21,000", guns: "84" },
    { label: "Allied", men: "26,400–28,000", guns: "128" },
  ],
  "saint-dizier": [
    { label: "French", men: "10,000–34,000" },
    { label: "Russian", men: "8,000–10,000", extra: "mostly cavalry" },
  ],
  paris: [
    { label: "French", men: "37,526–42,000" },
    { label: "Allied", men: "100,000–145,500" },
  ],

  // The Hundred Days
  ligny: [
    { label: "French", men: "62,882", guns: "210" },
    { label: "Prussian", men: "83,417", guns: "224" },
  ],
  "quatre-bras": [
    { label: "French", men: "20,000–21,000" },
    { label: "Anglo-allied", men: "32,000–36,000" },
  ],
  waterloo: [
    { label: "Anglo-allied", men: "68,000", guns: "156" },
    { label: "French", men: "72,000–73,000", guns: "246–252", cavalry: "14,390–15,765" },
    { label: "Prussian", men: "50,000", guns: "126" },
  ],
  wavre: [
    { label: "French", men: "32,000–33,000", guns: "80" },
    { label: "Prussian", men: "17,000–24,000", guns: "48" },
  ],
  // The Anglo-Zulu War
  "sihayos-kraal": [
    { label: "British", men: "3 companies of the 24th, a battalion of the NNC and mounted infantry" },
    { label: "Zulu", men: "200–300" },
  ],
  "zungwini-mountain": [
    { label: "British", men: "2 regiments of foot and irregular horse", guns: "4" },
    { label: "Zulu", men: "c. 4,000" },
  ],
  nyezane: [
    { label: "British", men: "2,758", guns: "4", extra: "a rocket battery and a Gatling" },
    { label: "Zulu", men: "6,000" },
  ],
  isandlwana: [
    { label: "British", men: "1,837" },
    { label: "Zulu", men: "10,000–15,000", engaged: true, extra: "of 20,000–25,000, with 3,000–5,000 more in reserve" },
  ],
  "rorkes-drift": [
    { label: "British", men: "154–156", extra: "and 100 Natal Native Horse, who fled" },
    { label: "Zulu", men: "3,000–4,000" },
  ],
  hlobane: [
    { label: "British", men: "675" },
    { label: "Zulu", men: "2,000", engaged: true, extra: "of 25,000" },
  ],
  khambula: [
    { label: "British", men: "2,086", guns: "6", extra: "and 180 African auxiliaries" },
    { label: "Zulu", men: "20,000" },
  ],
  eshowe: [
    { label: "British", men: "1,694", extra: "and a relief column of 5,670" },
    { label: "Zulu", men: "12,000" },
  ],
  intombe: [
    { label: "British", men: "104" },
    { label: "Zulu", men: "500–800" },
  ],
  gingindlovu: [
    { label: "British", men: "5,670", guns: "2", extra: "4 rocket tubes and 2 Gatlings" },
    { label: "Zulu", men: "11,000" },
  ],
  "zungeni-mountain": [
    { label: "British", men: "800", cavalry: "800" },
    { label: "Zulu", men: "300" },
  ],
  ulundi: [
    { label: "British", men: "4,200", guns: "10", extra: "and 1,000 Africans and 2 Gatlings" },
    { label: "Zulu", men: "12,000–15,000" },
  ],
  // Egypt and the Sudan
  "tel-el-kebir": [
    { label: "British", men: "13,000", guns: "60" },
    { label: "Egyptian", men: "c. 18,000", guns: "60–75" },
  ],
  shaikan: [
    { label: "Egyptian", men: "c. 8,000", cavalry: "c. 1,000", guns: "14", extra: "c. 100 irregulars and 6 machine guns" },
    { label: "Mahdist", men: "c. 40,000" },
  ],
  khartoum: [
    { label: "Egyptian", men: "7,000", extra: "and 9 gunboats" },
    { label: "Mahdist", men: "30,000–50,000" },
  ],
  "first-el-teb": [
    { label: "Egyptian", men: "3,500" },
    { label: "Mahdist", men: "1,000" },
  ],
  "second-el-teb": [
    { label: "British", men: "4,500", guns: "22", extra: "and 6 machine guns" },
    { label: "Mahdist", men: "10,000" },
  ],
  "abu-klea": [
    { label: "British", men: "1,400" },
    { label: "Mahdist", men: "3,000", engaged: true, extra: "of 14,000" },
  ],
  omdurman: [
    { label: "British", men: "25,800", extra: "8,200 British and 17,600 Egyptians and Sudanese" },
    { label: "Mahdist", men: "35,000–50,000" },
  ],
};
