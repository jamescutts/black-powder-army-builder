import { RULES_PATH } from "@/data/rulesets";
import { campaignHref } from "@/lib/forces";

/**
 * What's new on the site, newest first. The browser's home page shows the newest as a pill over its title, once
 * for each visitor, and not at all once it's a few weeks old; and the latest few as its Gazette, the newest with
 * a painting as the lead story (components/HomeView.tsx). Add an entry with anything a returning visitor would
 * want to know about: a rule set, a book, battles or a feature.
 */
export interface NewsItem {
  /** Remembered in the browser once shown as the pill, so a new entry needs an id of its own */
  id: string;
  /** When it went live, as YYYY-MM-DD */
  date: string;
  /** What sort of news, e.g. "New book" or "Feature" */
  kind: string;
  /** What's new, in a few words */
  title: string;
  /** A few more, after the title in the pill and under it in the Gazette */
  short: string;
  /** A sentence on it, for the Gazette's lead story */
  summary: string;
  /** Where to see it */
  href: string;
  /** A painting for it (a path under /art), so it can lead the Gazette */
  art?: string;
}

export const NEWS: NewsItem[] = [
  {
    id: "arthurian-britain",
    date: "2026-12-23",
    kind: "Battles",
    title: "Arthurian Britain",
    short: "7 battles, from the Alleluia Victory to Camlann",
    summary:
      "The Britons against the Saxons, as the chronicles and the legends tell it: 7 battles, from Germanus's Alleluia Victory and Hengist's wars in Kent to Mount Badon, Cerdicesford and Arthur's last battle with Mordred at Camlann, with 15 forces on Once and Future King's lists, led by its heroes where the stories name them.",
    href: campaignHref("arthurian-britain"),
    art: "/art/knackfuss-landing-of-hengist-and-horsa-960.jpg",
  },
  {
    id: "gallic-wars",
    date: "2026-12-22",
    kind: "Battles",
    title: "Caesar's Gallic Wars",
    short: "13 battles, from the Arar to Uxellodunum",
    summary:
      "Caesar's conquest of Gaul: 13 battles, from the Helvetii at the Arar and Bibracte, Ariovistus's Germans and the Nervii at the Sabis, to the landings in Britain, Gergovia and Alesia, with 27 forces on Caesar's Gallic Wars' lists and the legions' marches on the campaign map.",
    href: campaignHref("gallic-wars"),
    art: "/art/jauslin-battle-of-bibracte-960.jpg",
  },
  {
    id: "pyrrhic-wars",
    date: "2026-12-22",
    kind: "Battles",
    title: "The Pyrrhic Wars",
    short: "7 battles, from Heraclea to Argos",
    summary:
      "Pyrrhus of Epirus against Rome, Carthage, Macedon and Sparta: 7 battles, from his costly victories at Heraclea and Asculum and the siege of Lilybaeum to Beneventum, the Aous, Sparta and his death in the streets of Argos, with 15 forces on The Pyrrhic Wars' lists and his campaigns on the map.",
    href: campaignHref("pyrrhic-wars"),
    art: "/art/leutemann-battle-of-asculum-960.jpg",
  },
  {
    id: "british-civil-wars",
    date: "2026-12-22",
    kind: "Battles",
    title: "The British Civil Wars",
    short: "42 battles, from Newburn to Worcester",
    summary:
      "The English Civil War and the wars in Scotland and Ireland: 42 battles, from the Scots crossing the Tyne at Newburn to Edgehill, Marston Moor and Naseby, Montrose's year of victories, Benburb, Drogheda, Dunbar and Worcester, with 93 forces on To Kill a King's lists. Forty-seven regiments carry their own colours, drawn from the BCW Project's descriptions, beside them in the roster.",
    href: campaignHref("british-civil-wars"),
    art: "/art/ward-battle-of-marston-moor-960.jpg",
  },
  {
    id: "wars-of-the-roses",
    date: "2026-12-21",
    kind: "Battles",
    title: "The Wars of the Roses",
    short: "13 battles, from St Albans to Stoke Field",
    summary:
      "York against Lancaster, and then against Tudor: 13 battles, from First St Albans and Towton to Barnet, Tewkesbury, Bosworth and Stoke Field, with both sides' forces as Hail Caesar armies, built from each army's divisions.",
    href: campaignHref("wars-of-the-roses"),
    art: "/art/battle-of-bosworth-cooper-960.jpg",
  },
  {
    id: "great-northern-war",
    date: "2026-12-20",
    kind: "Battles",
    title: "The Great Northern War",
    short: "23 battles, from Narva to Stresow",
    summary:
      "Charles XII's war against Russia, Saxony, Poland and Denmark: 23 battles, from Narva and Kliszów to Poltava, Gadebusch and Stresow, with the forces of almost every side, from the orders of battle, on The Last Argument of Kings' lists, the Saxons, Danes, Poles and Prussians on the Austrian list under their own flags. New among them are Saladen, Poniec, Warsaw, Veprik and Pälkäne.",
    href: campaignHref("great-northern-war"),
    art: "/art/marten-s-poltava-960.jpg",
  },
  {
    id: "jacobite-rising",
    date: "2026-12-13",
    kind: "Battles",
    title: "The Jacobite Rising",
    short: "Prestonpans to Culloden",
    summary:
      "The '45's five battles, from Prestonpans to Culloden, with the forces of both sides on The Last Argument of Kings' lists, the marches of the Prince's army and Cumberland's on the campaign map, and the Jacobites' own standard.",
    href: campaignHref("jacobite-rising"),
    art: "/art/attributed-to-david-morier-1705-70-an-incident-in-the-rebellion-of-1745-rcin-401243-royal-collection-960.jpg",
  },
  {
    id: "blood-on-the-nile",
    date: "2026-12-13",
    kind: "New book",
    title: "Blood on the Nile",
    short: "3 lists for Egypt and the Sudan",
    summary:
      "Wolseley's redcoats, Graham's squares, the Camel Corps and Kitchener's Maxims, the Khedive's Egyptian Army of Urabi, Hicks, Baker and Gordon, and the Mahdi's ansar: lists built from the book's seven scenarios' stats, as it has no army lists or points, and the forces of those seven battles, from Tel-el-Kebir to Omdurman.",
    href: "/rules/black-powder/blood-on-the-nile",
    art: "/art/battle-of-abu-klea-william-barnes-wollen-960.jpg",
  },
  {
    id: "zulu",
    date: "2026-12-13",
    kind: "New book",
    title: "Zulu!",
    short: "2 lists for the Anglo-Zulu War",
    summary:
      "Redcoats, the Naval Brigade, colonial horse and the Natal Native Contingent against Cetshwayo's regiments: lists built from the book's six scenarios' stats, as it has no army lists or points, and the forces of all twelve of the war's battles, from Sihayo's Kraal to Ulundi.",
    href: "/rules/black-powder/zulu",
    art: "/art/charles-edwin-fripp-1854-1906-the-battle-of-isandlwana-22-january-1879-nam-1960-11-182-national-army-museum-960.jpg",
  },
  {
    id: "epic-battles-revolution",
    date: "2026-12-07",
    kind: "New book",
    title: "Epic Battles: Revolution!",
    short: "British and Continental points lists at Epic scale",
    summary:
      "The British Army, with its Hessians, Loyalists and Indian allies, against Washington's Continentals and militia: the book's points lists and commanders of note, with each unit's stands on the roster.",
    href: "/rules/black-powder/epic-battles-revolution",
    art: "/art/the-death-of-general-mercer-at-the-battle-of-princeton-january-3-1777-960.jpg",
  },
  {
    id: "rebellion",
    date: "2026-12-07",
    kind: "New book",
    title: "Rebellion!",
    short: "3 lists for the American War of Independence",
    summary:
      "Redcoats, Hessians and Loyalists against Washington's Continentals and the militia, with Rochambeau's French: lists built from the book's scenario stats, as it has no army lists or points.",
    href: "/rules/black-powder/rebellion",
    art: "/art/the-death-of-general-warren-at-the-battle-of-bunker-s-hill-960.jpg",
  },
  {
    id: "last-argument-of-kings",
    date: "2026-12-07",
    kind: "New book",
    title: "The Last Argument of Kings",
    short: "13 lists for the wars of 1700-1775",
    summary:
      "Black Powder's 18th-century armies, from Marlborough and Frederick the Great to the '45, America and India, built to the book's shares of units, as it has no points.",
    href: "/rules/black-powder/last-argument-of-kings",
    art: "/art/the-battle-of-fontenoy-11th-may-1745-960.png",
  },
  {
    id: "hail-caesar-and-pike-and-shotte",
    date: "2026-12-06",
    kind: "New rule sets",
    title: "Hail Caesar and Pike & Shotte",
    short: "8 books, 89 army lists",
    summary:
      "Two more of Warlord Games' rule sets, from Pyrrhus and Caesar's Gaul to Arthur, Bosworth, the Thirty Years War and the samurai.",
    href: RULES_PATH,
    art: "/art/lionel-royer-germanicus-devant-les-restes-des-legions-de-varus-960.jpg",
  },
  {
    id: "accounts",
    date: "2026-12-06",
    kind: "Feature",
    title: "Accounts",
    short: "Your armies on every device",
    summary: "Sign in with an emailed link and your armies are kept in your account, on every device you use.",
    href: "/sign-in",
  },
  {
    id: "allied-contingents",
    date: "2026-12-06",
    kind: "Feature",
    title: "Allied contingents",
    short: "Allies from another list, where the book allows",
    summary: "An army whose book allows allies can add a contingent built from another list, checked against its own.",
    href: "/rules/hail-caesar/once-and-future-king",
  },
  {
    id: "civil-war-at-sea",
    date: "2026-11-29",
    kind: "Battles",
    title: "The Civil War at sea",
    short: "Hampton Roads, Forts Jackson and Mobile Bay",
    summary: "Three of the war's sea battles, with their ships on the campaign map.",
    href: campaignHref("american-civil-war"),
    art: "/art/battle-of-hampton-roads-3g01752u-cropped-960.jpg",
  },
  {
    id: "commander-portraits",
    date: "2026-11-29",
    kind: "Feature",
    title: "Commanders' portraits",
    short: "Each general's face beside him in the builder",
    summary: "The builder now shows each commander's portrait beside him, from Napoleon's marshals to Lee's generals.",
    href: "/rules/black-powder/clash-of-eagles/france",
  },
  {
    id: "glory-hallelujah",
    date: "2026-11-28",
    kind: "New book",
    title: "Glory Hallelujah!",
    short: "The American Civil War lists",
    summary: "Black Powder's American Civil War lists, with their famous formations and generals.",
    href: "/rules/black-powder/glory-hallelujah",
    art: "/art/thure-de-thulstrup-l-prang-and-co-battle-of-gettysburg-restoration-by-adam-cuerden-960.jpg",
  },
];

/** How long the newest entry is shown for as the pill, after which it goes until there's another */
export const NEWS_FRESH_DAYS = 45;
