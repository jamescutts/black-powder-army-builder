// Period maps of each battle, shown on its page in a viewer that pans and zooms over the scan. Keyed by battle
// id, and kept apart from the battles' files so the generators that write those can't overwrite them.
//
// Each plan is a public-domain or openly licensed scan, most from Wikimedia Commons. The viewer shows a lighter
// copy (`preview`, one of Commons' standard thumbnail widths) until it's zoomed in past it, then the full scan.
// The site serves its own copies, from public/plans: give a new plan its Commons addresses and run
// `npm run localise:images` to copy it there.

export interface BattlePlan {
  /** e.g. "Johnston, 1848", the plan's name on its tab */
  label: string;
  /** The plan's own title, e.g. "Battle of Bautzen, 20 & 21 May 1813" */
  title: string;
  /** Who drew, engraved or published it */
  maker: string;
  /** e.g. "1848", "c. 1824" */
  date: string;
  /** The collection the scan comes from */
  collection: string;
  /** The scan's Commons page, for its full description and licence */
  page: string;
  licence: string;
  /** The full scan, and its size in pixels */
  src: string;
  width: number;
  height: number;
  /** A lighter copy, shown until the viewer is zoomed in past its detail */
  preview: { src: string; width: number };
  /** The part of the scan the viewer opens on and keeps within, in the full scan's pixels: [left, top, right,
   *  bottom]. Leaves out the binding, margins and blank paper round the map itself. */
  crop?: [number, number, number, number];
  /** Degrees to turn the scan counter-clockwise, for one photographed a little askew on its page; the crop is of
   *  the scan as turned */
  rotate?: number;
  /** Anything the reader should know: what it covers, which way is north */
  note?: string;
}

// The French campaign sheet no. 1 of 1813, cut to its inset plan of Lützen by the Boston Public Library's IIIF
// image server (iiif.digitalcommonwealth.org, scan commonwealth:6w924q51q, region 270,325,1890,1405)
const LUTZEN_INSET: [number, number, number, number] = [270, 325, 1890, 1405];

// Johnston's one sheet with Großbeeren on its left and Dennewitz on its right, each battle cropped to its half
const JOHNSTON_GB_DN = {
  maker: "Alexander Keith Johnston, for the Atlas to Alison's History of Europe (William Blackwood and Sons)",
  date: "1848",
  collection: "David Rumsey Map Collection",
  page: "https://commons.wikimedia.org/wiki/File:Battle_of_Gross_Beeren,_23_August_1813._Battle_of_Dennewitz,_6_September_1813._A.K._Johnston_F.R.G.S._William_Blackwood_and_(IA_dr_battle-of-gross-beeren-23-august-1813-battle-of-dennewitz-6-september-18-13200099).jpg",
  licence: "Public domain",
  src: "/plans/battle-of-gross-beeren-23-august-1813-battle-of-dennewitz-6-september-1813-a-k-johnston-f-r-g-s-william-blackwood-and-ia-dr-battle-of-gross-beeren-23-august-1813-battle-of-dennewitz-6-september-18-13200099.jpg",
  width: 6109,
  height: 4826,
  preview: {
    src: "/plans/battle-of-gross-beeren-23-august-1813-battle-of-dennewitz-6-september-1813-a-k-johnston-f-r-g-s-william-blackwood-and-ia-dr-battle-of-gross-beeren-23-august-1813-battle-of-dennewitz-6-september-18-13200099-1920.jpg",
    width: 1920,
  },
  // Photographed a little askew, less than Bautzen's and Lützen's: the border and the rule between the two plans
  // lean 0.3°
  rotate: 0.3,
};

export const battlePlans: Record<string, BattlePlan[]> = {
  grossbeeren: [
    {
      label: "Rahden and Mare, 1821",
      title: "Schlacht bei Gross Beeren den 23ten August 1813",
      maker: "Wilhelm von Rahden and Carl Mare",
      date: "1821",
      collection: "Leibniz-Institut für Länderkunde, Leipzig",
      page: "https://commons.wikimedia.org/wiki/File:Schlacht_bei_Gross-Beeren_Den_23ten_August_1813.jpg",
      licence: "CC0",
      src: "/plans/schlacht-bei-gross-beeren-den-23ten-august-1813.jpg",
      width: 8093,
      height: 6305,
      preview: {
        src: "/plans/schlacht-bei-gross-beeren-den-23ten-august-1813-1920.jpg",
        width: 1920,
      },
      crop: [385, 280, 7740, 5980],
      note: "The whole field from Ruhlsdorf and Heinersdorf down to Blankenfelde and the Genshagen heath, with the troops' positions in colour, drawn by a Prussian officer eight years after. North is at the top.",
    },
    {
      ...JOHNSTON_GB_DN,
      label: "Johnston, 1848",
      title: "Battle of Gross Beeren, 23rd August 1813",
      crop: [800, 965, 2918, 4058],
      note: "The left-hand plan of Johnston's sheet of Großbeeren and Dennewitz: Bülow's attack on Reynier's Saxons in Großbeeren, and Bertrand and Oudinot held off at Blankenfelde and Ahrensdorf; French blue, allies red. North is at the top.",
    },
  ],
  dennewitz: [
    {
      ...JOHNSTON_GB_DN,
      label: "Johnston, 1848",
      title: "Battle of Dennewitz, 6th September 1813",
      crop: [2898, 965, 5018, 4058],
      note: "The right-hand plan of Johnston's sheet of Großbeeren and Dennewitz: Bertrand's, Reynier's and Oudinot's corps between Dennewitz, Göhlsdorf and Rohrbeck against Bülow and Tauentzien, with Jüterbog to the east; French blue, allies red. North is at the top. No other plan of the battle at a size to zoom into is to be found online.",
    },
  ],
  mockern: [
    {
      label: "Modern map, after Friederich",
      title: "Gefechte bei Möckern, 5. April 1813",
      maker: "Drawn by Memnon335bc after the sketch in Rudolf Friederich's Die Befreiungskriege 1813–1815 (1911)",
      date: "2010",
      collection: "Drawn for Wikipedia",
      page: "https://commons.wikimedia.org/wiki/File:Karte_-_Gefechte_bei_M%C3%B6ckern_(5._April_1813).png",
      licence: "CC BY-SA 3.0",
      src: "/plans/karte-gefechte-bei-mockern-5-april-1813.png",
      width: 1582,
      height: 925,
      preview: { src: "/plans/karte-gefechte-bei-mockern-5-april-1813.png", width: 1582 },
      note: "A modern map: no plan of the April fight from the time is to be found online. The three fights at Dannigkow, Vehlitz and Zeddenick east of Magdeburg; French red, allies blue. North is at the top.",
    },
  ],
  lutzen: [
    {
      label: "Johnston, 1848",
      title: "Battle of Lutzen, 2nd May 1813",
      maker: "Alexander Keith Johnston, for the Atlas to Alison's History of Europe (William Blackwood and Sons)",
      date: "1848",
      collection: "David Rumsey Map Collection",
      page: "https://commons.wikimedia.org/wiki/File:Battle_of_Lutzen,_2_May_1813._A.K._Johnston_F.R.G.S._William_Blackwood_and_Sons,_Edinburgh_and_London._(to_accompany)_Atlas_to_(IA_dr_battle-of-lutzen-2-may-1813-ak-johnston-frgs-william-blackwood-and-13200091).jpg",
      licence: "Public domain",
      src: "/plans/battle-of-lutzen-2-may-1813-a-k-johnston-f-r-g-s-william-blackwood-and-sons-edinburgh-and-london-to-accompany-atlas-to-ia-dr-battle-of-lutzen-2-may-1813-ak-johnston-frgs-william-blackwood-and-13200091.jpg",
      width: 6125,
      height: 4822,
      preview: {
        src: "/plans/battle-of-lutzen-2-may-1813-a-k-johnston-f-r-g-s-william-blackwood-and-sons-edinburgh-and-london-to-accompany-atlas-to-ia-dr-battle-of-lutzen-2-may-1813-ak-johnston-frgs-william-blackwood-and-13200091-1920.jpg",
        width: 1920,
      },
      // Photographed askew like Bautzen's, from the same atlas: the border drops 37px across 3,300
      rotate: 0.65,
      crop: [800, 915, 4982, 3972],
      note: "Ney's villages south of Lützen, Gross- and Klein-Görschen, Rahna and Kaja, and the allied attack on them; French blue, allies red. North is at the top.",
    },
    {
      label: "Bataille de Lutzen, 1813",
      title: "Situation des armées françaises depuis le 10 mars jusqu'à la bataille de Wurtchen (Campagne de 1813), no. 1",
      maker: "Published in Paris by Lenormant",
      date: "1813",
      collection: "Norman B. Leventhal Map & Education Center, Boston Public Library",
      page: "https://collections.leventhalmap.org/search/commonwealth:6w924q50f",
      licence: "No known copyright restrictions",
      src: "/plans/bpl-6w924q51q-lutzen-inset.jpg",
      width: LUTZEN_INSET[2],
      height: LUTZEN_INSET[3],
      preview: { src: "/plans/bpl-6w924q51q-lutzen-inset-1280.jpg", width: 1280 },
      crop: [8, 8, 1882, 1397],
      note: "The French view, published the year of the battle, from the inset in the corner of the first sheet of the 1813 campaign: the whole country from Naumburg and Weissenfels to Leipzig, with the armies' marches before and after the battle; French blue, allies green. North is at the top.",
    },
  ],
  bautzen: [
    {
      label: "Johnston, 1848",
      title: "Battle of Bautzen, 20 & 21 May 1813",
      maker: "Alexander Keith Johnston, for the Atlas to Alison's History of Europe (William Blackwood and Sons)",
      date: "1848",
      collection: "David Rumsey Map Collection",
      page: "https://commons.wikimedia.org/wiki/File:Battle_of_Bautzen,_20_%26_21_May_1813._A.K._Johnston_F.R.G.S._William_Blackwood_and_Sons,_Edinburgh_and_London._(to_accompany)_Atlas_(IA_dr_battle-of-bautzen-20-21-may-1813-ak-johnston-frgs-william-blackwo-13200092).jpg",
      licence: "Public domain",
      src: "/plans/battle-of-bautzen-20-21-may-1813-a-k-johnston-f-r-g-s-william-blackwood-and-sons-edinburgh-and-london-to-accompany-atlas-ia-dr-battle-of-bautzen-20-21-may-1813-ak-johnston-frgs-william-blackwo-13200092.jpg",
      width: 6087,
      height: 4782,
      preview: {
        src: "/plans/battle-of-bautzen-20-21-may-1813-a-k-johnston-f-r-g-s-william-blackwood-and-sons-edinburgh-and-london-to-accompany-atlas-ia-dr-battle-of-bautzen-20-21-may-1813-ak-johnston-frgs-william-blackwo-13200092-1920.jpg",
        width: 1920,
      },
      // The page was photographed a little clockwise of square: the map's border drops 36px across 3,300
      rotate: 0.65,
      crop: [782, 818, 4882, 3952],
      note: "Both days of the battle: the positions of the 20th coloured light, of the 21st dark; French blue, allies red. North is at the top.",
    },
    {
      label: "Bataille de Wurtchen, 1813",
      title: "Bataille de Wurtchen et tableau des opérations militaires jusqu'au mois d'octobre (Campagne de 1813), no. 2",
      maker: "Published in Paris by Magimel, Goujon and Bance",
      date: "1813",
      collection: "Bibliothèque nationale de France",
      page: "https://commons.wikimedia.org/wiki/File:Bataille_de_Wurtchen_et_tableau_des_op%C3%A9rations_militaires_jusqu%27au_mois_d%27octobre_(campagne_de_1813),_n%C2%B0_2_-_btv1b53047128n_(4_of_7).jpg",
      licence: "Public domain",
      src: "/plans/bataille-de-wurtchen-et-tableau-des-operations-militaires-jusqu-au-mois-d-octobre-campagne-de-1813-n-2-btv1b53047128n-4-of-7.jpg",
      width: 6909,
      height: 5861,
      preview: {
        src: "/plans/bataille-de-wurtchen-et-tableau-des-operations-militaires-jusqu-au-mois-d-octobre-campagne-de-1813-n-2-btv1b53047128n-4-of-7-1920.jpg",
        width: 1920,
      },
      crop: [590, 1030, 3160, 3140],
      note: "The French view, published the year of the battle: the inset plan of the whole field from the corner of a sheet of the 1813 campaign, Bautzen and the Spree on the left, Würschen, which gave the battle its French name, on the right, with both armies' positions in colour.",
    },
    {
      label: "Brügner and Jäck, c. 1824 (right sheet)",
      title: "Die Schlacht von Bautzen den 21ten May 1813",
      maker: "Drawn by Carl Brügner, engraved by Carl Jäck, printed by J. D. Hampe",
      date: "c. 1824",
      collection: "Leibniz-Institut für Länderkunde, Leipzig",
      page: "https://commons.wikimedia.org/wiki/File:Die_Schlacht_von_Bautzen_den_21ten_May_1813.jpg",
      licence: "CC0",
      src: "/plans/die-schlacht-von-bautzen-den-21ten-may-1813.jpg",
      width: 3256,
      height: 7122,
      preview: {
        src: "/plans/die-schlacht-von-bautzen-den-21ten-may-1813-1280.jpg",
        width: 1280,
      },
      crop: [370, 790, 2910, 6930],
      note: "The second day, with the troops' positions in colour. Only the right-hand sheet of the two is in this copy, and the left, with Bautzen itself, isn't to be found online: the northern flank, from Brösa and Gotta south to Gröditz, where Ney and Lauriston came round the allied right, with an inset of the country round Königswartha. North-west is at the top.",
    },
  ],
};
