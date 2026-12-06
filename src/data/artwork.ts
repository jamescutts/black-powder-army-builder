// Paintings for the home page cards, keyed by rule set or supplement id. All public domain, served by
// Wikimedia Commons (960px copies, plenty for a card); `page` is each painting's Commons page.

export interface Artwork {
  src: string;
  title: string;
  artist: string;
  page: string;
  /** Where to keep in view when it's cropped to the card's band (CSS object-position) */
  focus?: string;
  /** How much to trim off each edge, as percentages, [left, top, right, bottom] (see HistoricalArt) */
  crop?: number[];
}

export const ARTWORK: Record<string, Artwork> = {
  "black-powder": {
    src: "/art/preu-ische-grenadier-bataillone-schlagen-die-sachsische-garde-960.jpg",
    title: "Prussian grenadiers at Hohenfriedberg, 1745",
    artist: "Carl Röchling",
    page: "https://commons.wikimedia.org/wiki/File:Preu%C3%9Fische_Grenadier-Bataillone_schlagen_die_Sachsische_Garde.jpg",
  },
  "clash-of-eagles": {
    src: "/art/peter-von-hess-002-960.jpg",
    title: "The Battle of Borodino",
    artist: "Peter von Hess",
    page: "https://commons.wikimedia.org/wiki/File:Peter_von_Hess_002.jpg",
  },
  "albion-triumphant-1": {
    src: "/art/james-beadle-battle-of-vitoria-21-june-1813-1913-960.jpg",
    title: "The Battle of Vitoria, 1813",
    artist: "James Prinsep Beadle",
    page: "https://commons.wikimedia.org/wiki/File:James_Beadle_-_Battle_of_Vitoria,_21_June_1813_-_1913.jpg",
  },
  "albion-triumphant-2": {
    src: "/art/scotland-forever-960.jpg",
    title: "Scotland Forever!",
    artist: "Elizabeth Thompson",
    page: "https://commons.wikimedia.org/wiki/File:Scotland_Forever!.jpg",
  },
  "glory-hallelujah": {
    src: "/art/thure-de-thulstrup-l-prang-and-co-battle-of-gettysburg-restoration-by-adam-cuerden-960.jpg",
    title: "Battle of Gettysburg",
    artist: "Thure de Thulstrup",
    page: "https://commons.wikimedia.org/wiki/File:Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden.jpg",
    // Trim the print's margin and its caption
    crop: [3.6, 5, 3.6, 10],
  },
  "blood-in-the-sands": {
    src: "/art/battle-of-the-pyramids-by-louis-francois-lejeune-960.jpg",
    title: "The Battle of the Pyramids",
    artist: "Louis-François Lejeune",
    page: "https://commons.wikimedia.org/wiki/File:Battle_of_the_Pyramids_(by_Louis-Fran%C3%A7ois_Lejeune).jpg",
  },
  // Official supplements still to come
  "last-argument-of-kings": {
    src: "/art/the-battle-of-fontenoy-11th-may-1745-960.png",
    title: "The Battle of Fontenoy",
    artist: "Horace Vernet",
    page: "https://commons.wikimedia.org/wiki/File:The_Battle_of_Fontenoy,_11th_May_1745.png",
  },
  "dark-and-bloody-ground": {
    src: "/art/braddock-s-field-july-9-1755-by-paul-weber-1854-960.jpg",
    title: "Braddock's Field, July 9, 1755",
    artist: "Paul Weber",
    page: "https://commons.wikimedia.org/wiki/File:Braddock%27s_Field,_July_9,_1755,_by_Paul_Weber,_1854.jpg",
    // Trim the gilt frame and its name plate
    crop: [8.5, 11.5, 8.5, 11],
  },
  rebellion: {
    src: "/art/the-death-of-general-warren-at-the-battle-of-bunker-s-hill-960.jpg",
    title: "The Death of General Warren at the Battle of Bunker's Hill",
    artist: "John Trumbull",
    page: "https://commons.wikimedia.org/wiki/File:The_Death_of_General_Warren_at_the_Battle_of_Bunker%27s_Hill.jpg",
    // Trim the gilt frame's edge
    crop: [1.5, 1.5, 1.5, 1.5],
  },
  zulu: {
    src: "/art/charles-edwin-fripp-1854-1906-the-battle-of-isandlwana-22-january-1879-nam-1960-11-182-national-army-museum-960.jpg",
    title: "The Battle of Isandlwana",
    artist: "Charles Edwin Fripp",
    page: "https://commons.wikimedia.org/wiki/File:Charles_Edwin_Fripp_(1854-1906)_-_The_Battle_of_Isandlwana,_22_January_1879_-_NAM._1960-11-182_-_National_Army_Museum.jpg",
  },
  "into-the-valley-of-death": {
    src: "/art/charge-of-the-light-brigade-960.jpg",
    title: "The Charge of the Light Brigade",
    artist: "Richard Caton Woodville",
    page: "https://commons.wikimedia.org/wiki/File:Charge_of_the_Light_Brigade.jpg",
  },
  "blood-on-the-nile": {
    src: "/art/battle-of-abu-klea-william-barnes-wollen-960.jpg",
    title: "The Battle of Abu Klea",
    artist: "William Barnes Wollen",
    page: "https://commons.wikimedia.org/wiki/File:Battle_of_Abu_Klea,_William_Barnes_Wollen.jpg",
  },
  // Pike & Shotte, and its books
  "pike-and-shotte": {
    src: "/art/pieter-snayers-battle-of-kircholm-1605-960.jpg",
    title: "The Battle of Kircholm, 1605",
    artist: "Pieter Snayers",
    page: "https://commons.wikimedia.org/wiki/File:Pieter_Snayers_-_Battle_of_Kircholm,_1605.jpg",
  },
  "death-and-the-landsknecht": {
    src: "/art/the-battle-of-pavia-1525-by-rupert-heller-nationalmuseum-stockholm-960.jpg",
    title: "The Battle of Pavia, 1525",
    artist: "Ruprecht Heller",
    page: "https://commons.wikimedia.org/wiki/File:The_Battle_of_Pavia,_1525_(by_Rupert_Heller)_-_Nationalmuseum,_Stockholm.jpg",
  },
  "the-highest-throne": {
    src: "/art/king-john-iii-sobieski-sending-message-of-victory-to-the-pope-after-the-battle-of-vienna-111-960.png",
    title: "Sobieski at Vienna, 1683",
    artist: "Jan Matejko",
    page: "https://commons.wikimedia.org/wiki/File:King_John_III_Sobieski_sending_Message_of_Victory_to_the_Pope,_after_the_Battle_of_Vienna_111.png",
  },
  "devils-playground": {
    src: "/art/gustave-adolphe-at-breitenfeld-johann-walter-f3706497-960.jpg",
    title: "Gustavus Adolphus at Breitenfeld, 1631",
    artist: "Johann Walter",
    page: "https://commons.wikimedia.org/wiki/File:Gustave_Adolphe_at_Breitenfeld-Johann_Walter-f3706497.jpg",
  },
  "to-kill-a-king": {
    src: "/art/charles-landseer-cromwell-battle-of-naseby-960.jpg",
    title: "Cromwell at the Battle of Naseby, 1645",
    artist: "Charles Landseer",
    page: "https://commons.wikimedia.org/wiki/File:Charles_Landseer_Cromwell_Battle_of_Naseby.JPG",
  },
  "wars-of-the-samurai": {
    src: "/art/sekigahara-kassen-byobu-zu-gifu-history-museum-960.jpg",
    title: "The Battle of Sekigahara, 1600 (folding screen)",
    artist: "Unknown artist",
    page: "https://commons.wikimedia.org/wiki/File:Sekigahara_Kassen_By%C5%8Dbu-zu_(Gifu_History_Museum).jpg",
  },
};
