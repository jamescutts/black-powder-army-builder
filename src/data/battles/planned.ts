import type { HistoricalBattle } from "../types";

// Battles still to come: listed in their campaign, in order, as cards saying so, with no page of their own
// until their forces are written. Summaries are our own words.

const planned = (id: string, name: string, date: string, campaign: string, summary: string): HistoricalBattle => ({
  id,
  name,
  date,
  campaign,
  summary,
  sources: [],
  forces: [],
});

const R = "russia-1812";


// Paintings for the Russian campaign's battles still to come

const P = "peninsular-war";

export const somosierra = planned("somosierra", "Somosierra", "30 November 1808", P,
  "The Polish light horse of the Guard charged up the mountain pass through the Spanish batteries, opening the way to Madrid.");
// Battles still to come can have their painting already
somosierra.art = {
  src: "https://upload.wikimedia.org/wikipedia/commons/thumb/0/05/Louis-Fran%C3%A7ois_Lejeune_-_Battle_of_Somosierra%2C_November_30%2C_1808.jpg/960px-Louis-Fran%C3%A7ois_Lejeune_-_Battle_of_Somosierra%2C_November_30%2C_1808.jpg",
  title: "The Battle of Somosierra",
  artist: "Louis-François Lejeune",
  date: "1810",
  page: "https://commons.wikimedia.org/wiki/File:Louis-Fran%C3%A7ois_Lejeune_-_Battle_of_Somosierra,_November_30,_1808.jpg",
};
export const ocana = planned("ocana", "Ocaña", "19 November 1809", P,
  "Areizaga's Spanish army was broken on the plain south of Aranjuez by Soult and Mortier, its largest defeat of the war.");
export const nivelle = planned("nivelle", "Nivelle", "10 November 1813", P,
  "Wellington stormed Soult's fortified lines along the Nivelle, carrying the war into France.");
export const toulouse = planned("toulouse", "Toulouse", "10 April 1814", P,
  "The war's last battle, fought for the heights east of the city before news came that Napoleon had already abdicated.");

// Paintings for the Peninsular War's battles still to come
ocana.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Bataille_d%27Oca%C3%B1a%2C_19_novembre_1809.jpg/960px-Bataille_d%27Oca%C3%B1a%2C_19_novembre_1809.jpg",
  "title": "The Battle of Ocaña",
  "artist": "after Adolphe Roehn",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27Oca%C3%B1a%2C_19_novembre_1809.jpg"
};
nivelle.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Bataille_de_la_Nivelle.jpg/960px-Bataille_de_la_Nivelle.jpg",
  "title": "The Battle of the Nivelle",
  "artist": "William Heath and James Jenkins",
  "date": "1831",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_de_la_Nivelle.jpg"
};

toulouse.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Battle_of_Toulouse.jpg/960px-Battle_of_Toulouse.jpg",
  "title": "The Battle of Toulouse",
  "artist": "Henri Louis Dupray",
  "date": "c. 1890",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Toulouse.jpg"
};

// The Peninsular War's sieges: the storms of the breaches were fights of their own
export const saragossa = planned("saragossa", "First Siege of Saragossa", "15 June – 14 August 1808", P,
  "Palafox's citizens and soldiers held the walled city street by street against Verdier's assaults, until news of Bailén drew the French off.");
export const saragossa2 = planned("saragossa-2", "Second Siege of Saragossa", "20 December 1808 – 20 February 1809", P,
  "Lannes's corps came back and took the city house by house in two months of mining and street fighting, as fever and fire killed tens of thousands within its walls.");
export const gerona = planned("gerona", "Siege of Gerona", "6 May – 10 December 1809", P,
  "Álvarez de Castro's garrison beat off assault after assault on the Catalan fortress for seven months, until starvation and disease forced its surrender.");
export const almeida = planned("almeida", "Siege of Almeida", "25 July – 28 August 1810", P,
  "Masséna's siege of the Portuguese border fortress ended in a day, when a shell touched off the magazine and the explosion levelled the castle.");
export const tarragona = planned("tarragona", "Siege of Tarragona", "5 May – 29 June 1811", P,
  "Suchet's Army of Aragon besieged the great Catalan port and stormed its walls, sacking the city and winning his marshal's baton.");
export const ciudadRodrigo = planned("ciudad-rodrigo", "Ciudad Rodrigo", "7–19 January 1812", P,
  "Wellington took the border fortress in midwinter in twelve days, storming its two breaches by night; Craufurd was killed at the lesser breach.");
export const badajoz = planned("badajoz", "Badajoz", "16 March – 6 April 1812", P,
  "The bloodiest storm of the war: the Light and 4th Divisions failed again and again at the breaches while Picton's 3rd Division took the castle by escalade and Leith's 5th the San Vicente bastion.");
export const burgos = planned("burgos", "Siege of Burgos", "19 September – 21 October 1812", P,
  "Wellington's attempt on the castle of Burgos, with too few guns, failed after five assaults, and began the retreat from Burgos.");
export const sanSebastian = planned("san-sebastian", "San Sebastián", "7 July – 8 September 1813", P,
  "Graham's besiegers stormed the breach at the second attempt, under covering fire shot over their heads, and the town burned in the sack that followed.");
export const pamplona = planned("pamplona", "Siege of Pamplona", "26 June – 31 October 1813", P,
  "Blockaded by Spanish troops after Vitoria, the fortress was the aim of Soult's counter-offensive in the Pyrenees, and held out until starved into surrender.");

// Paintings for the sieges
saragossa.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Girardet-Siege_of_Saragossa.jpg/960px-Girardet-Siege_of_Saragossa.jpg",
  "title": "The Siege of Saragossa",
  "artist": "Jules Girardet",
  "date": "1906",
  "page": "https://commons.wikimedia.org/wiki/File:Girardet-Siege_of_Saragossa.jpg"
};
saragossa2.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/76/Siege_of_Saragossa.jpg/960px-Siege_of_Saragossa.jpg",
  "title": "The Siege of Saragossa",
  "artist": "Horace Vernet",
  "date": "1819",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_Saragossa.jpg",
  "focus": "50% 45%"
};
gerona.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/b/bb/Des1809-Girona-Pronostich1847.jpg",
  "title": "The Siege of Gerona, 1809",
  "artist": "unknown artist",
  "date": "c. 1846",
  "page": "https://commons.wikimedia.org/wiki/File:Des1809-Girona-Pronostich1847.jpg"
};
tarragona.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/2/20/Remond_-_Prise_de_Tarragone_en_Catalogne_par_le_g%C3%A9n%C3%A9ral_en_chef_Suchet%2C_le_28_juin_1811.jpg",
  "title": "The Taking of Tarragona by Suchet",
  "artist": "Jean-Charles-Joseph Rémond",
  "date": "1837",
  "page": "https://commons.wikimedia.org/wiki/File:Remond_-_Prise_de_Tarragone_en_Catalogne_par_le_g%C3%A9n%C3%A9ral_en_chef_Suchet%2C_le_28_juin_1811.jpg"
};
ciudadRodrigo.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/64/P427_STORMING_OF_THE_FORTRESS_CIUDAD_RODRIGO_BY_THE_ENGLISH_UNDER_LORD_WELLINGTON_1812.jpg/960px-P427_STORMING_OF_THE_FORTRESS_CIUDAD_RODRIGO_BY_THE_ENGLISH_UNDER_LORD_WELLINGTON_1812.jpg",
  "title": "The Storming of Ciudad Rodrigo",
  "artist": "from Cassell's history",
  "date": "1865",
  "page": "https://commons.wikimedia.org/wiki/File:P427_STORMING_OF_THE_FORTRESS_CIUDAD_RODRIGO_BY_THE_ENGLISH_UNDER_LORD_WELLINGTON_1812.jpg",
  "focus": "50% 40%"
};
badajoz.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/Siege_of_Badajoz%2C_by_Richard_Caton_Woodville_Jr.jpg/960px-Siege_of_Badajoz%2C_by_Richard_Caton_Woodville_Jr.jpg",
  "title": "The Storming of Badajoz",
  "artist": "Richard Caton Woodville Jr.",
  "date": "1908",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_Badajoz%2C_by_Richard_Caton_Woodville_Jr.jpg"
};
burgos.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/f/f1/Siege_of_burgos_1812_heim.jpg",
  "title": "The Siege of Burgos",
  "artist": "François Joseph Heim",
  "date": "1813",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_burgos_1812_heim.jpg"
};
sanSebastian.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2b/Asalto_a_San_Sebasti%C3%A1n_el_25_de_julio_de_1813.jpg/960px-Asalto_a_San_Sebasti%C3%A1n_el_25_de_julio_de_1813.jpg",
  "title": "The Assault on San Sebastián",
  "artist": "Denis Dighton",
  "date": "1813",
  "page": "https://commons.wikimedia.org/wiki/File:Asalto_a_San_Sebasti%C3%A1n_el_25_de_julio_de_1813.jpg"
};

const L = "liberation-1813";

export const kulm = planned("kulm", "Kulm", "29–30 August 1813", L,
  "Vandamme's corps, pressing down from the mountains to cut off the allies retreating from Dresden, was held at Kulm by Ostermann-Tolstoy and the Russian Guard, then taken in the rear by Kleist's Prussians coming over the hills behind; Vandamme and most of his corps were captured.");

const F = "france-1814";


// More of 1813: the smaller actions and the sieges
export const danzig = planned("danzig", "Siege of Danzig", "16 January – 29 November 1813", L,
  "Rapp held the Vistula fortress with the frozen remnants of the Grande Armée and a garrison of a dozen nations through the whole of 1813, beating off Russian and Prussian besiegers until hunger and disease forced him to terms in November.");
export const torgau = planned("torgau", "Siege of Torgau", "18 October 1813 – 10 January 1814", L,
  "The Elbe fortress, crowded with sick and wounded from Leipzig and swept by typhus, was besieged by Tauentzien's Prussians and surrendered in January.");
export const hamburg = planned("hamburg", "Siege of Hamburg", "3 December 1813 – 27 May 1814", L,
  "Davout held Hamburg against Bennigsen's Russians through the winter, turning out thousands of townspeople and firing the suburbs, and only gave the city up weeks after Napoleon's abdication.");
export const sehested = planned("sehested", "Sehested", "10 December 1813", L,
  "Napoleon's Danish allies, retreating into Holstein before Bernadotte's army, broke through Wallmoden's corps at Sehested to reach the fortress of Rendsburg; Denmark made peace a month later.");

// More of 1814
export const soissons = planned("soissons", "Soissons", "3 March 1814", F,
  "With Blücher's army trapped against the Aisne, Moreau's small garrison gave up Soissons and its bridge to Bülow and Winzingerode, letting the Army of Silesia across; Napoleon called it the worst blow of the campaign.");

// Paintings for 1813 and 1814
danzig.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/Die_Russen_belagern_Danzig.jpg/960px-Die_Russen_belagern_Danzig.jpg",
  "title": "The Russian Lines before Danzig, Winter 1813",
  "artist": "Johann Michael Voltz",
  "date": "c. 1820",
  "page": "https://commons.wikimedia.org/wiki/File:Die_Russen_belagern_Danzig.jpg"
};
sehested.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f1/J%C3%B8rgen_V_Sonne%2C_Slaget_ved_Sehested%2C_KMS42%2C_Statens_Museum_for_Kunst.jpg/960px-J%C3%B8rgen_V_Sonne%2C_Slaget_ved_Sehested%2C_KMS42%2C_Statens_Museum_for_Kunst.jpg",
  "title": "The Battle of Sehested",
  "artist": "Jørgen Sonne",
  "date": "1822",
  "page": "https://commons.wikimedia.org/wiki/File:J%C3%B8rgen_V_Sonne,_Slaget_ved_Sehested,_KMS42,_Statens_Museum_for_Kunst.jpg"
};

// The Ulm and Austerlitz Campaign, 1805
const U = "ulm-austerlitz-1805";

export const wertingen = planned("wertingen", "Wertingen", "8 October 1805", U,
  "As the Grande Armée swung across the Danube behind Mack, Murat's dragoons and Oudinot's grenadiers caught Auffenberg's Austrian column on the march at Wertingen and broke its squares.");
export const haslach = planned("haslach", "Haslach-Jungingen", "11 October 1805", U,
  "Dupont's lone division, left on the north bank before Ulm, ran into a great part of Mack's army trying to break out, and held it off all day before slipping away in the dark.");
export const elchingen = planned("elchingen", "Elchingen", "14 October 1805", U,
  "Ney's corps rebuilt the broken bridge under fire and stormed the abbey heights of Elchingen from Riesch's Austrians, closing the ring around Ulm; it later made him Duke of Elchingen.");
export const ulm = planned("ulm", "Ulm", "15–20 October 1805", U,
  "Shut into Ulm once Ney had taken the Michelsberg heights above it, Mack gave up the city and the 25,000 men with him: a whole Austrian army taken with hardly a battle.");
export const amstetten = planned("amstetten", "Amstetten", "5 November 1805", U,
  "Kutuzov's Russians, falling back down the Danube towards Vienna, left Bagration and Miloradovich to hold Murat's cavalry and Oudinot's grenadiers in the woods at Amstetten.");
export const durenstein = planned("durenstein", "Dürenstein", "11 November 1805", U,
  "Kutuzov crossed to the north bank and turned on Mortier's corps strung out along the river under the ruined castle of Dürenstein; Gazan's division was surrounded and fought its way out until Dupont came up.");
export const schongrabern = planned("schongrabern", "Schöngrabern", "16 November 1805", U,
  "Bagration's rearguard stood at Schöngrabern, by Hollabrunn, against Murat and Lannes, holding them a whole day so that Kutuzov could get away to join Buxhowden, and then broke out by night.");
export const austerlitz = planned("austerlitz", "Austerlitz", "2 December 1805", U,
  "Napoleon drew the Russian and Austrian armies onto his weakened right, where Davout held them in the villages of the Goldbach, then stormed the Pratzen heights in their centre with Soult's corps and cut their army in two: the Battle of the Three Emperors.");

// The Jena Campaign, 1806
const J = "jena-1806";

export const schleiz = planned("schleiz", "Schleiz", "9 October 1806", J,
  "Coming north out of the Thuringian Forest, Murat and Bernadotte's leading division drove Tauentzien's Prussians and Saxons out of Schleiz in the first fight of the war.");
export const saalfeld = planned("saalfeld", "Saalfeld", "10 October 1806", J,
  "Prince Louis Ferdinand stood with the advance guard before Saalfeld against Lannes's corps and was overwhelmed; the prince himself was cut down by a French quartermaster of hussars.");
export const jena = planned("jena", "Jena", "14 October 1806", J,
  "Lannes's corps climbed the Landgrafenberg by night, and at dawn Napoleon's army came down off the heights onto Hohenlohe's Prussians and Saxons, who stood in the open and were shot to pieces before Rüchel's corps came up too late to save them.");
export const auerstedt = planned("auerstedt", "Auerstedt", "14 October 1806", J,
  "On the same day, Davout's lone corps met the main Prussian army under Brunswick and the King at Auerstedt, formed square after square as Blücher's cavalry came on, and beat an army twice its size.");
export const halle = planned("halle", "Halle", "17 October 1806", J,
  "Bernadotte's corps stormed the bridges and gates of Halle against Eugen of Württemberg's reserve, the one Prussian corps not yet beaten, and drove it off towards the Elbe.");
export const prenzlau = planned("prenzlau", "Prenzlau", "28 October 1806", J,
  "Murat's cavalry, riding hard across Brandenburg, caught Hohenlohe's column at Prenzlau, short of the Oder, and talked him into surrendering what was left of his army.");
export const lubeck = planned("lubeck", "Lübeck", "6 November 1806", J,
  "Blücher's column, the last Prussian force in the field, was cornered in neutral Lübeck by Bernadotte, Soult and Murat, who stormed the city's gates and sacked it; Blücher surrendered next day at Ratekau.");

// The Polish Campaign, 1806–07
const Pl = "poland-1807";

export const czarnowo = planned("czarnowo", "Czarnowo", "23–24 December 1806", Pl,
  "Davout's corps forced the crossing of the Wkra at Czarnowo against Ostermann-Tolstoy's Russians in a night attack, opening Napoleon's winter offensive beyond the Vistula.");
export const pultusk = planned("pultusk", "Pułtusk", "26 December 1806", Pl,
  "Lannes's corps attacked Bennigsen's army at Pułtusk across mud and snow, with too few men to beat it; both sides claimed the day, and the Russians drew off in the night.");
export const golymin = planned("golymin", "Golymin", "26 December 1806", Pl,
  "On the same day, Golitsyn's Russians held Augereau, Davout's leading division and Murat's cavalry at Golymin, in the mud, until dark let them escape the trap.");
export const mohrungen = planned("mohrungen", "Mohrungen", "25 January 1807", Pl,
  "When Bennigsen struck west in the snow at the French winter quarters, Bernadotte turned on Markov's advance guard at Mohrungen and drove it back, though Cossacks took his baggage.");
export const eylau = planned("eylau", "Eylau", "7–8 February 1807", Pl,
  "Two days of slaughter in a snowstorm: Augereau's corps lost its way and was destroyed before the Russian guns, Murat's great charge of eighty squadrons saved the centre, and Lestocq's Prussians came in to stop Davout; both armies were left shattered on the field.");
export const ostroleka = planned("ostroleka", "Ostrołęka", "16 February 1807", Pl,
  "On the Narew, Savary, with Oudinot's grenadiers and Gazan's division, beat Essen's Russian corps as it tried to push through to Ostrołęka.");
export const danzig1807 = planned("danzig-1807", "Siege of Danzig", "19 March – 24 May 1807", Pl,
  "Lefebvre's corps of French, Poles, Saxons and Badeners besieged the great Prussian fortress on the Vistula, held by Kalckreuth; a Russian relief force came by sea and was beaten off, and the city gave up on terms.");
export const guttstadt = planned("guttstadt", "Guttstadt", "5–6 June 1807", Pl,
  "Bennigsen opened the summer campaign by falling on Ney's corps, isolated round Guttstadt, which fought its way back over the Passarge in good order.");
export const heilsberg = planned("heilsberg", "Heilsberg", "10 June 1807", Pl,
  "Murat, Soult and Lannes attacked Bennigsen's entrenched camp on the Alle at Heilsberg head-on, and were thrown back with heavy loss, though the Russians fell back next day.");
export const friedland = planned("friedland", "Friedland", "14 June 1807", Pl,
  "Bennigsen crossed the Alle to catch Lannes's corps alone at Friedland, and Lannes held him until Napoleon came up; Ney's corps then drove into the Russian left, and Sénarmont's guns, pushed close in, broke the army against the river. The Treaty of Tilsit followed.");

// The Danube Campaign, 1809
const Dn = "danube-1809";

export const teugenHausen = planned("teugen-hausen", "Teugen-Hausen", "19 April 1809", Dn,
  "Davout's corps, marching up the Danube from Regensburg to join Napoleon, met Hohenzollern's Austrian corps in the wooded hills between Teugen and Hausen and fought its way through.");
export const abensberg = planned("abensberg", "Abensberg", "20 April 1809", Dn,
  "Napoleon, with Lannes, the Bavarians and the Württembergers, broke through the thinly held Austrian centre about Abensberg and split Hiller's wing off from Archduke Charles.");
export const landshut = planned("landshut", "Landshut", "21 April 1809", Dn,
  "Pursuing Hiller's wing south, Lannes and Masséna's troops stormed the burning bridge over the Isar into Landshut and took the Austrian trains.");
export const eckmuhl = planned("eckmuhl", "Eckmühl", "22 April 1809", Dn,
  "Archduke Charles turned on Davout and Lefebvre at Eckmühl, until Napoleon came up from Landshut on his left flank; the French and allied cavalry fought it out in the dusk, and the Austrians fell back over the Danube.");
export const regensburg = planned("regensburg", "Regensburg", "23 April 1809", Dn,
  "Lannes stormed the walls of Regensburg, seizing a ladder himself when his grenadiers hung back, to cover the Archduke's crossing; Napoleon was struck in the foot outside the city.");
export const neumarkt = planned("neumarkt", "Neumarkt", "24 April 1809", Dn,
  "Hiller, rallied south of the Danube, turned on Bessières's pursuing corps of Bavarians and French at Neumarkt-Sankt Veit and drove it back before resuming his retreat.");
export const ebelsberg = planned("ebelsberg", "Ebelsberg", "3 May 1809", Dn,
  "Masséna's corps stormed the long bridge over the Traun and the burning town and castle of Ebelsberg against Hiller's rearguard, at great cost, opening the road to Vienna.");
export const aspernEssling = planned("aspern-essling", "Aspern-Essling", "21–22 May 1809", Dn,
  "Napoleon crossed the Danube below Vienna by the island of Lobau, and Archduke Charles attacked his bridgehead before it could fill; the villages of Aspern and Essling changed hands again and again, and with the bridge broken Napoleon fell back to the island, his first defeat in a decade. Lannes was mortally wounded.");
export const raab = planned("raab", "Raab", "14 June 1809", Dn,
  "Eugène's Army of Italy, come up through the Alps, caught Archduke John and the Hungarian noble levy before Raab and beat them, so that they could not join the Archduke Charles on the Marchfeld.");
export const wagram = planned("wagram", "Wagram", "5–6 July 1809", Dn,
  "Napoleon crossed from the Lobau in force and fought Archduke Charles over two days on the Marchfeld; Masséna's corps held the left against the Austrian counter-attack, Macdonald's great column broke the centre, and Davout turned the Austrian left, and Charles drew off in good order.");
export const znaim = planned("znaim", "Znaim", "10–11 July 1809", Dn,
  "Marmont and then Masséna caught up with the retreating Austrians at Znaim, in Moravia, and fought them through the town and its vineyards until the Archduke sought the armistice that ended the war.");

// Paintings for the Jena campaign
jena.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e6/Bataille_d%27I%C3%A9na%2C_14_octobre_1806_%28Vernet%29.jpg/960px-Bataille_d%27I%C3%A9na%2C_14_octobre_1806_%28Vernet%29.jpg",
  "title": "The Battle of Jena, 14 October 1806",
  "artist": "Horace Vernet",
  "date": "1836",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27I%C3%A9na,_14_octobre_1806_(Vernet).jpg",
  "focus": "50% 35%"
};
schleiz.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/28/Bataille_de_Schleiz.jpg/960px-Bataille_de_Schleiz.jpg",
  "title": "The Battle of Schleiz",
  "artist": "Benjamin Zix",
  "date": "1806",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_de_Schleiz.jpg"
};
saalfeld.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/f/f8/Heldentod_der_Prinzen_Louis_Ferdinand_bei_Saalfeld.jpg",
  "title": "The Death of Prince Louis Ferdinand at Saalfeld",
  "artist": "Richard Knötel",
  "page": "https://commons.wikimedia.org/wiki/File:Heldentod_der_Prinzen_Louis_Ferdinand_bei_Saalfeld.jpg"
};
halle.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/Per_Krafft_d.y._-_The_Battle_of_Halle%2C_October_17th_1806_-_NM_4782_-_Nationalmuseum.jpg/960px-Per_Krafft_d.y._-_The_Battle_of_Halle%2C_October_17th_1806_-_NM_4782_-_Nationalmuseum.jpg",
  "title": "The Battle of Halle, 17 October 1806",
  "artist": "Per Krafft the Younger",
  "date": "1821",
  "page": "https://commons.wikimedia.org/wiki/File:Per_Krafft_d.y._-_The_Battle_of_Halle,_October_17th_1806_-_NM_4782_-_Nationalmuseum.jpg"
};
auerstedt.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/7/7e/Bataille_d%27Auerstaedt%2C_14_octobre_1806.jpg",
  "title": "French Squares against the Prussian Cavalry at Auerstedt",
  "artist": "Michelet",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27Auerstaedt,_14_octobre_1806.jpg"
};
prenzlau.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/12/Combat_de_Prenzlau%2C_28_octobre_1806.jpg/960px-Combat_de_Prenzlau%2C_28_octobre_1806.jpg",
  "title": "Prussian Grenadiers at Prenzlau",
  "artist": "Richard Knötel",
  "page": "https://commons.wikimedia.org/wiki/File:Combat_de_Prenzlau,_28_octobre_1806.jpg"
};
lubeck.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/87/Bl%C3%BCcher%27s_capitulation_at_Ratekau%2C_7_November_1806.jpg/960px-Bl%C3%BCcher%27s_capitulation_at_Ratekau%2C_7_November_1806.jpg",
  "title": "Blücher's Capitulation at Ratekau, after Lübeck",
  "artist": "Carl Röchling",
  "date": "1901",
  "page": "https://commons.wikimedia.org/wiki/File:Bl%C3%BCcher%27s_capitulation_at_Ratekau,_7_November_1806.jpg"
};

// The American Civil War, in both theatres: still to come until the Glory Hallelujah! lists are written
const ACW = "american-civil-war";

export const chancellorsville = planned("chancellorsville", "Chancellorsville", "30 April – 6 May 1863", ACW,
  "Hooker's march round Lee's flank caught him from behind, but Lee split his army again and sent Jackson round the Federal right to rout Howard's corps; the victory cost him Jackson, shot by his own men in the dark.");
export const championHill = planned("champion-hill", "Champion Hill", "16 May 1863", ACW,
  "Having crossed the Mississippi below Vicksburg and marched inland, Grant beat Pemberton in the hardest fight of the campaign and drove him back into the city's defences.");
export const vicksburg = planned("vicksburg", "Siege of Vicksburg", "18 May – 4 July 1863", ACW,
  "Two assaults on the city's earthworks failed and Grant settled to a siege; after six weeks of shelling and hunger Pemberton surrendered his army on Independence Day, and the Union had the Mississippi.");
export const brandyStation = planned("brandy-station", "Brandy Station", "9 June 1863", ACW,
  "Pleasonton's horsemen crossed the Rappahannock and surprised Stuart in the largest cavalry battle of the war; Stuart kept Fleetwood Hill, but the Federal cavalry had shown it could stand against him.");
export const gettysburg = planned("gettysburg", "Gettysburg", "1–3 July 1863", ACW,
  "Lee's invasion of the North met Meade's army at a Pennsylvania crossroads town; the Federals were driven through it onto Cemetery Hill, held Little Round Top and Culp's Hill on the second day, and broke Pickett's Charge on the third.");
export const fortWagner = planned("fort-wagner", "Second Fort Wagner", "18 July 1863", ACW,
  "The 54th Massachusetts, a Black regiment, led the evening assault across the sands of Morris Island on the fort guarding Charleston harbour; Shaw was killed on the parapet and the attack failed with heavy loss.");
export const chickamauga = planned("chickamauga", "Chickamauga", "18–20 September 1863", ACW,
  "Bragg, reinforced by Longstreet's corps from Virginia, attacked Rosecrans in the north Georgia woods; Longstreet's column went through a gap opened by a mistaken order, but Thomas held Snodgrass Hill until dark and the army got away to Chattanooga.");
export const chattanooga = planned("chattanooga", "Chattanooga", "23–25 November 1863", ACW,
  "Grant came to lift the siege of Chattanooga; Hooker took Lookout Mountain, and Thomas's men, sent only to take the rifle pits at the foot of Missionary Ridge, went on up the slope without orders and broke Bragg's army.");
export const wilderness = planned("wilderness", "The Wilderness", "5–7 May 1864", ACW,
  "Grant's spring campaign opened in the thickets west of Chancellorsville, where the armies fought blind among burning undergrowth; Longstreet's flank attack nearly broke Hancock, but Grant marched on south instead of retreating.");
export const spotsylvania = planned("spotsylvania", "Spotsylvania Court House", "8–21 May 1864", ACW,
  "Two weeks of assaults on Lee's entrenchments, worst at the Mule Shoe salient, where the two sides fought hand to hand over the Bloody Angle for nearly a day.");
export const newMarket = planned("new-market", "New Market", "15 May 1864", ACW,
  "Breckinridge beat Sigel's advance up the Shenandoah, with the cadets of the Virginia Military Institute put into his line.");
export const resaca = planned("resaca", "Resaca", "13–15 May 1864", ACW,
  "The first big battle of Sherman's drive on Atlanta: Johnston held his lines at Resaca until Federal troops crossed the Oostanaula behind him, and he fell back.");
export const coldHarbor = planned("cold-harbor", "Cold Harbor", "31 May – 12 June 1864", ACW,
  "Grant's massed dawn assault of 3 June on Lee's entrenchments failed within the hour at terrible cost; after ten days in the trenches he slipped away to cross the James for Petersburg.");
export const kennesawMountain = planned("kennesaw-mountain", "Kennesaw Mountain", "27 June 1864", ACW,
  "Sherman broke off his flanking marches to attack Johnston head-on at Kennesaw Mountain and was thrown back, then went back to manoeuvring him out of his lines.");
export const monocacy = planned("monocacy", "Monocacy", "9 July 1864", ACW,
  "Lew Wallace's scratch force stood for a day on the Monocacy against Early's march on Washington; it was beaten, but the day it bought let veterans reach the capital's forts first.");
export const peachtreeCreek = planned("peachtree-creek", "Peachtree Creek", "20 July 1864", ACW,
  "Hood, newly given Johnston's army, attacked Thomas as he crossed Peachtree Creek north of Atlanta, and was beaten off.");
export const atlanta = planned("atlanta", "Atlanta", "22 July 1864", ACW,
  "Hood sent Hardee on a night march to strike McPherson's army east of the city from behind; McPherson was killed, but the Army of the Tennessee fought from both sides of its works and held.");
export const crater = planned("crater", "The Crater", "30 July 1864", ACW,
  "Pennsylvania miners blew a great hole in the Confederate line at Petersburg, but the attacking divisions crowded into the crater instead of past it, and Mahone's counter-attack slaughtered them there.");
export const cedarCreek = planned("cedar-creek", "Cedar Creek", "19 October 1864", ACW,
  "Early's dawn surprise routed two Federal corps along Cedar Creek, but Sheridan rode back from Winchester, rallied his army and in the afternoon destroyed Early's, ending the war in the Valley.");
export const franklin = planned("franklin", "Franklin", "30 November 1864", ACW,
  "Hood sent the Army of Tennessee across two miles of open ground against Schofield's entrenchments at Franklin, and in five hours lost six generals killed, Cleburne among them.");
export const nashville = planned("nashville", "Nashville", "15–16 December 1864", ACW,
  "Thomas, in his own time, came out of the city's defences and in two days all but destroyed Hood's army.");
export const bentonville = planned("bentonville", "Bentonville", "19–21 March 1865", ACW,
  "Johnston struck Slocum's wing of Sherman's army in North Carolina in the last great Confederate attack of the war, but Sherman's other wing came up and Johnston withdrew.");
export const fiveForks = planned("five-forks", "Five Forks", "1 April 1865", ACW,
  "Sheridan's cavalry and Warren's corps overwhelmed Pickett at the crossroads guarding Lee's last railroad, and Lee abandoned Petersburg and Richmond the next day.");
export const sailorsCreek = planned("sailors-creek", "Sailor's Creek", "6 April 1865", ACW,
  "Federal cavalry and infantry cut off the rear of Lee's retreating army and took Ewell and thousands of his men, close to a quarter of what Lee had left.");
export const appomattox = planned("appomattox", "Appomattox Court House", "9 April 1865", ACW,
  "Lee's last attempt to break out westward found the road blocked by Federal infantry, and that afternoon he surrendered the Army of Northern Virginia to Grant.");

// Paintings for the American Civil War's battles still to come
chancellorsville.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/56/Battle_of_Chancellorsville_LCCN91482103.jpg/960px-Battle_of_Chancellorsville_LCCN91482103.jpg",
  "title": "The Battle of Chancellorsville",
  "artist": "Kurz & Allison",
  "date": "1889",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Chancellorsville_LCCN91482103.jpg",
  "crop": [7, 11, 8, 12.5]
};
championHill.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4f/Battle_of_Champion-Hills._-_DPLA_-_d72cefd7f9b00e74c6c511eb46fec65d.jpg/960px-Battle_of_Champion-Hills._-_DPLA_-_d72cefd7f9b00e74c6c511eb46fec65d.jpg",
  "title": "The Battle of Champion Hill",
  "artist": "Kurz & Allison",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Champion-Hills._-_DPLA_-_d72cefd7f9b00e74c6c511eb46fec65d.jpg",
  "crop": [8, 11, 8, 24]
};
vicksburg.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/30/Siege_of_Vicksburg-13%2C_15%2C_%26_17_Corps%2C_Commanded_by_Gen._U.S._Grant%2C_assisted_by_the_Navy_under_Admiral_Porter-Surrender%2C_July_4%2C_1863_LCCN91481552.jpg/960px-Siege_of_Vicksburg-13%2C_15%2C_%26_17_Corps%2C_Commanded_by_Gen._U.S._Grant%2C_assisted_by_the_Navy_under_Admiral_Porter-Surrender%2C_July_4%2C_1863_LCCN91481552.jpg",
  "title": "The Siege of Vicksburg",
  "artist": "Kurz & Allison",
  "date": "1888",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_Vicksburg-13,_15,_%26_17_Corps,_Commanded_by_Gen._U.S._Grant,_assisted_by_the_Navy_under_Admiral_Porter-Surrender,_July_4,_1863_LCCN91481552.jpg",
  "crop": [6.5, 12, 7, 11]
};
brandyStation.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5e/Cavalry_Charge_Near_Brandy_Station.jpg/960px-Cavalry_Charge_Near_Brandy_Station.jpg",
  "title": "Cavalry Charge near Brandy Station",
  "artist": "Edwin Forbes",
  "date": "1864",
  "page": "https://commons.wikimedia.org/wiki/File:Cavalry_Charge_Near_Brandy_Station.jpg",
  "crop": [2, 2, 2, 3]
};
gettysburg.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0f/Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden_%28cropped%29.jpg/960px-Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden_%28cropped%29.jpg",
  "title": "Hancock at Gettysburg",
  "artist": "Thure de Thulstrup",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden_(cropped).jpg"
};
fortWagner.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c1/The_Storming_of_Ft_Wagner-lithograph_by_Kurz_and_Allison_1890_%28cropped%29.jpg/960px-The_Storming_of_Ft_Wagner-lithograph_by_Kurz_and_Allison_1890_%28cropped%29.jpg",
  "title": "Storming Fort Wagner",
  "artist": "Kurz & Allison",
  "date": "1890",
  "page": "https://commons.wikimedia.org/wiki/File:The_Storming_of_Ft_Wagner-lithograph_by_Kurz_and_Allison_1890_(cropped).jpg"
};
chickamauga.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/Battle_of_Chickamauga-Sept._19%27_%26_20%27_1863-Federal_..._%28Gen._Rosecrans_com.%29_Confederate_..._%28Gen._Bragg_com.%29_LCCN91482113.jpg/960px-Battle_of_Chickamauga-Sept._19%27_%26_20%27_1863-Federal_..._%28Gen._Rosecrans_com.%29_Confederate_..._%28Gen._Bragg_com.%29_LCCN91482113.jpg",
  "title": "The Battle of Chickamauga",
  "artist": "Kurz & Allison",
  "date": "1890",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Chickamauga-Sept._19%27_%26_20%27_1863-Federal_..._(Gen._Rosecrans_com.)_Confederate_..._(Gen._Bragg_com.)_LCCN91482113.jpg",
  "crop": [7.5, 12.5, 8, 14]
};
chattanooga.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0f/Battle_of_Chattanooga_-_Thulstrup_%3B_Fac-simile_print_by_L._Prang_%26_Co._LCCN93510295.jpg/960px-Battle_of_Chattanooga_-_Thulstrup_%3B_Fac-simile_print_by_L._Prang_%26_Co._LCCN93510295.jpg",
  "title": "The Battle of Chattanooga",
  "artist": "Thure de Thulstrup",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Chattanooga_-_Thulstrup_;_Fac-simile_print_by_L._Prang_%26_Co._LCCN93510295.jpg",
  "crop": [2, 2.5, 2, 2.5]
};
wilderness.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6d/Battle_of_the_Wilderness-Desperate_fight_on_the_Orange_C.H._Plank_Road%2C_near_Todd%27s_Tavern%2C_May_6th%2C_1864_LCCN91721585.jpg/960px-Battle_of_the_Wilderness-Desperate_fight_on_the_Orange_C.H._Plank_Road%2C_near_Todd%27s_Tavern%2C_May_6th%2C_1864_LCCN91721585.jpg",
  "title": "The Battle of the Wilderness",
  "artist": "Kurz & Allison",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Wilderness-Desperate_fight_on_the_Orange_C.H._Plank_Road,_near_Todd%27s_Tavern,_May_6th,_1864_LCCN91721585.jpg",
  "crop": [7, 10.5, 7.5, 12]
};
spotsylvania.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f6/Battle_of_Spottsylvania_by_Thure_de_Thulstrup.jpg/960px-Battle_of_Spottsylvania_by_Thure_de_Thulstrup.jpg",
  "title": "The Battle of Spotsylvania",
  "artist": "Thure de Thulstrup",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Spottsylvania_by_Thure_de_Thulstrup.jpg",
  "crop": [3, 3.5, 3, 4.5]
};
coldHarbor.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1c/Battle_of_Cold_Harbor_by_Kurz_%26_Allison.jpg/960px-Battle_of_Cold_Harbor_by_Kurz_%26_Allison.jpg",
  "title": "The Battle of Cold Harbor",
  "artist": "Kurz & Allison",
  "date": "1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Cold_Harbor_by_Kurz_%26_Allison.jpg",
  "crop": [6, 9.5, 5.5, 11]
};
kennesawMountain.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/Battle_of_Kenesaw_Mountian.01850u_%28cropped%29.jpg/960px-Battle_of_Kenesaw_Mountian.01850u_%28cropped%29.jpg",
  "title": "The Battle of Kennesaw Mountain",
  "artist": "Kurz & Allison",
  "date": "1891",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Kenesaw_Mountian.01850u_(cropped).jpg"
};
peachtreeCreek.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/92/Battle_of_Peach_Tree_Creek%2C_Georgia%2C_July_20%2C_1864_LCCN2017646908.jpg/960px-Battle_of_Peach_Tree_Creek%2C_Georgia%2C_July_20%2C_1864_LCCN2017646908.jpg",
  "title": "The Battle of Peach Tree Creek",
  "artist": "Adolph Metzner",
  "date": "1864",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Peach_Tree_Creek,_Georgia,_July_20,_1864_LCCN2017646908.jpg",
  "crop": [3.5, 3.5, 3, 4]
};
atlanta.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a9/Battle_of_Atlanta-Death_of_Gen._James_B._McPherson-July_22d_1864-Army_of_the_Tennessee_engaged_LCCN91482104.jpg/960px-Battle_of_Atlanta-Death_of_Gen._James_B._McPherson-July_22d_1864-Army_of_the_Tennessee_engaged_LCCN91482104.jpg",
  "title": "The Battle of Atlanta",
  "artist": "Kurz & Allison",
  "date": "1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Atlanta-Death_of_Gen._James_B._McPherson-July_22d_1864-Army_of_the_Tennessee_engaged_LCCN91482104.jpg",
  "crop": [7, 12.5, 7, 11.5]
};
cedarCreek.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c9/Battle_of_Cedar_Creek_by_Kurz_%26_Allison_%28cropped%29.jpg/960px-Battle_of_Cedar_Creek_by_Kurz_%26_Allison_%28cropped%29.jpg",
  "title": "The Battle of Cedar Creek",
  "artist": "Kurz & Allison",
  "date": "c. 1890",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Cedar_Creek_by_Kurz_%26_Allison_(cropped).jpg"
};
franklin.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c7/Kurz_and_Allison_-_Battle_of_Franklin%2C_November_30%2C_1864.jpg/960px-Kurz_and_Allison_-_Battle_of_Franklin%2C_November_30%2C_1864.jpg",
  "title": "The Battle of Franklin",
  "artist": "Kurz & Allison",
  "date": "1891",
  "page": "https://commons.wikimedia.org/wiki/File:Kurz_and_Allison_-_Battle_of_Franklin,_November_30,_1864.jpg",
  "crop": [5.5, 7.5, 6, 9.5]
};
nashville.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2f/Battle_of_Nashville_Kurz_%26_Allison.jpg/960px-Battle_of_Nashville_Kurz_%26_Allison.jpg",
  "title": "The Battle of Nashville",
  "artist": "Kurz & Allison",
  "date": "c. 1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Nashville_Kurz_%26_Allison.jpg"
};
fiveForks.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/Battle_of_Five_Forks%2C_VA._-_DPLA_-_0abf06af147ceddd89561f07baa1b29f.jpg/960px-Battle_of_Five_Forks%2C_VA._-_DPLA_-_0abf06af147ceddd89561f07baa1b29f.jpg",
  "title": "The Battle of Five Forks",
  "artist": "Kurz & Allison",
  "date": "1886",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Five_Forks,_VA._-_DPLA_-_0abf06af147ceddd89561f07baa1b29f.jpg",
  "crop": [9.5, 11, 8, 23.5]
};
sailorsCreek.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/The_capture_of_Ewell%27s_Corps.jpg/960px-The_capture_of_Ewell%27s_Corps.jpg",
  "title": "The Capture of Ewell's Corps",
  "artist": "after Alfred Waud",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:The_capture_of_Ewell%27s_Corps.jpg",
  "crop": [0, 0, 0, 9]
};
appomattox.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/21/Lee_Surrendering_to_Grant_at_Appomattox_SAAM-1981.139_1.jpg/960px-Lee_Surrendering_to_Grant_at_Appomattox_SAAM-1981.139_1.jpg",
  "title": "Lee Surrendering to Grant at Appomattox",
  "artist": "Alonzo Chappel",
  "date": "c. 1870",
  "page": "https://commons.wikimedia.org/wiki/File:Lee_Surrendering_to_Grant_at_Appomattox_SAAM-1981.139_1.jpg"
};

// The Anglo-Zulu War: still to come, as Black Powder's Zulu supplement has scenarios but no points lists
const AZ = "anglo-zulu-war";

export const nyezane = planned("nyezane", "Nyezane", "22 January 1879", AZ,
  "Pearson's coastal column, marching on Eshowe, was attacked as it crossed the Nyezane river; its guns, rockets and a Gatling drove the Zulus off the hills on the same morning as Isandlwana.");
export const isandlwana = planned("isandlwana", "Isandlwana", "22 January 1879", AZ,
  "While Chelmsford was away with half his column, some 20,000 Zulus fell on the camp below Isandlwana hill; the 24th Foot and its supports, strung out in a long firing line, were overrun and almost all killed.");
export const rorkesDrift = planned("rorkes-drift", "Rorke's Drift", "22–23 January 1879", AZ,
  "Barely 150 men, most of them B Company, 2/24th, walled the mission station with mealie bags and biscuit boxes and held it through the night against some 4,000 Zulus of the reserve; eleven Victoria Crosses followed.");
export const eshowe = planned("eshowe", "Siege of Eshowe", "23 January – 3 April 1879", AZ,
  "Pearson's column dug in at the Eshowe mission after Isandlwana and was cut off for ten weeks, short of food and wasting with fever, until Chelmsford's relief column fought its way through at Gingindlovu.");
export const intombe = planned("intombe", "Intombe", "12 March 1879", AZ,
  "A company of the 80th guarding a wagon convoy on the flooded Ntombe river was surprised at dawn by Mbilini's Zulus; most of the men on the far bank were killed before the rest fought their way clear.");
export const hlobane = planned("hlobane", "Hlobane", "28 March 1879", AZ,
  "Wood's mounted men stormed the flat-topped mountain to drive off the abaQulusi's cattle, only to see the main Zulu army arrive, and were driven off the plateau down a steep pass in a costly rout.");
export const khambula = planned("khambula", "Khambula", "29 March 1879", AZ,
  "The next day the Zulu army attacked Wood's laager and redoubt; mounted sorties drew the impi on piecemeal, and after four hours of fire it broke and was pursued from the field, the turning point of the war.");
export const gingindlovu = planned("gingindlovu", "Gingindlovu", "2 April 1879", AZ,
  "Chelmsford's relief column formed a square laager near the Nyezane and beat off the Zulu attack with volleys and Gatlings, and relieved Eshowe the next day.");
export const ulundi = planned("ulundi", "Ulundi", "4 July 1879", AZ,
  "Chelmsford's second invasion marched on Cetshwayo's royal kraal and formed one great square on the plain; the Zulu army broke against its fire, the 17th Lancers rode down the fugitives, and Ulundi was burned.");

// Paintings for the Anglo-Zulu War's battles still to come
isandlwana.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/05/Charles_Edwin_Fripp_%281854-1906%29_-_The_Battle_of_Isandlwana%2C_22_January_1879_-_NAM._1960-11-182_-_National_Army_Museum.jpg/960px-Charles_Edwin_Fripp_%281854-1906%29_-_The_Battle_of_Isandlwana%2C_22_January_1879_-_NAM._1960-11-182_-_National_Army_Museum.jpg",
  "title": "The Battle of Isandlwana",
  "artist": "Charles Edwin Fripp",
  "date": "1885",
  "page": "https://commons.wikimedia.org/wiki/File:Charles_Edwin_Fripp_(1854-1906)_-_The_Battle_of_Isandlwana,_22_January_1879_-_NAM._1960-11-182_-_National_Army_Museum.jpg"
};
rorkesDrift.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fa/Elizabeth_Southerden_Butler%2C_Lady_Butler_%281846-1933%29_-_The_Defence_of_Rorke%27s_Drift_-_RCIN_405897_-_Royal_Collection.jpg/960px-Elizabeth_Southerden_Butler%2C_Lady_Butler_%281846-1933%29_-_The_Defence_of_Rorke%27s_Drift_-_RCIN_405897_-_Royal_Collection.jpg",
  "title": "The Defence of Rorke's Drift",
  "artist": "Elizabeth Thompson",
  "date": "1880",
  "page": "https://commons.wikimedia.org/wiki/File:Elizabeth_Southerden_Butler,_Lady_Butler_(1846-1933)_-_The_Defence_of_Rorke%27s_Drift_-_RCIN_405897_-_Royal_Collection.jpg"
};
eshowe.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/6/6f/Zuku_War%2C_the_Etshowe_relief_force_crossing_a_stream.jpg",
  "title": "The Eshowe Relief Force Crossing a Stream",
  "artist": "William Heysham Overend",
  "date": "1879",
  "page": "https://commons.wikimedia.org/wiki/File:Zuku_War,_the_Etshowe_relief_force_crossing_a_stream.jpg"
};
intombe.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/76/Ntombe.jpg/960px-Ntombe.jpg",
  "title": "The Disaster on the Intombe River",
  "artist": "The Illustrated London News",
  "date": "1879",
  "page": "https://commons.wikimedia.org/wiki/File:Ntombe.jpg"
};
gingindlovu.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/The_final_repulse_of_the_Zulus_at_Ginghilovo_-_ILN_1879.jpg/960px-The_final_repulse_of_the_Zulus_at_Ginghilovo_-_ILN_1879.jpg",
  "title": "The Final Repulse of the Zulus at Gingindlovu",
  "artist": "The Illustrated London News",
  "date": "1879",
  "page": "https://commons.wikimedia.org/wiki/File:The_final_repulse_of_the_Zulus_at_Ginghilovo_-_ILN_1879.jpg"
};
ulundi.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Adolphe_Yvon_%281817-1893%29_-_The_Battle_of_Ulundi%2C_Zulu_War%2C_4_July_1879_-_NAM._1965-09-46_-_National_Army_Museum.jpg",
  "title": "The Battle of Ulundi",
  "artist": "Adolphe Yvon",
  "date": "1880",
  "page": "https://commons.wikimedia.org/wiki/File:Adolphe_Yvon_(1817-1893)_-_The_Battle_of_Ulundi,_Zulu_War,_4_July_1879_-_NAM._1965-09-46_-_National_Army_Museum.jpg",
  // The scan stacks the panorama's three panels, and a wide frame centred on it shows the middle one, the
  // square under fire; trimming the sides zooms in just past the white gutters above and below it
  "crop": [6, 0, 6, 0]
};
nyezane.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/3/39/The_Zulu_War%2C_the_Naval_Brigade_landed_from_HMS_%27Active%27%2C_a_Sketch_at_the_Lower_Tugela_Drift_-_The_Graphic_1879.jpg",
  "title": "The Naval Brigade from HMS Active at the Lower Tugela Drift, before it marched with Pearson's column",
  "artist": "The Graphic",
  "date": "1879",
  "page": "https://commons.wikimedia.org/wiki/File:The_Zulu_War,_the_Naval_Brigade_landed_from_HMS_%27Active%27,_a_Sketch_at_the_Lower_Tugela_Drift_-_The_Graphic_1879.jpg",
  "crop": [2, 3, 2, 10]
};
hlobane.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/b/bc/Battle_of_Hlobane01.jpg",
  "title": "Captain Campbell's Rush on the Cave at Hlobane",
  "artist": "unknown artist",
  "date": "c. 1879",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Hlobane01.jpg",
  "crop": [1, 1, 1, 4.5],
  "focus": "50% 12%"
};
khambula.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0f/Kambula_1.jpg/960px-Kambula_1.jpg",
  "title": "The Battle of Khambula",
  "artist": "Charles Robinson, after Melton Prior",
  "date": "1879",
  "page": "https://commons.wikimedia.org/wiki/File:Kambula_1.jpg"
};

// Egypt and the Sudan: still to come, as Black Powder's Blood on the Nile has scenarios but no points lists
const ES = "egypt-sudan";

export const telElKebir = planned("tel-el-kebir", "Tel-el-Kebir", "13 September 1882", ES,
  "Wolseley marched his army through the desert by night and stormed Urabi Pasha's entrenchments at dawn; the Highlanders went over the parapet with the bayonet and Egypt was taken in an hour.");
export const shaikan = planned("shaikan", "Shaikan", "5 November 1883", ES,
  "Hicks Pasha's Egyptian army, led astray in the forest of Shaikan south of El Obeid and short of water, was surrounded by the Mahdi's ansar and destroyed almost to a man.");
export const firstElTeb = planned("first-el-teb", "First El Teb", "4 February 1884", ES,
  "Valentine Baker's gendarmerie, marching to relieve Tokar, broke at the first rush of Osman Digna's Hadendowa and were cut down as they ran.");
export const secondElTeb = planned("second-el-teb", "Second El Teb", "29 February 1884", ES,
  "Graham's brigade came back to the same field in square, took the Mahdist earthworks and guns, and the hussars charged the fugitives through the scrub.");
export const abuKlea = planned("abu-klea", "Abu Klea", "17 January 1885", ES,
  "Stewart's Desert Column, hurrying to Khartoum, formed square at the wells of Abu Klea; the Mahdists broke its rear corner where a Gardner gun jammed, but the square closed and held.");
export const khartoum = planned("khartoum", "Khartoum", "26 January 1885", ES,
  "After ten months' siege the Mahdi's ansar crossed the falling Nile and stormed the city before dawn; Gordon was killed at the palace two days before the relief steamers came in sight.");
export const omdurman = planned("omdurman", "Omdurman", "2 September 1898", ES,
  "Kitchener's Anglo-Egyptian army, its back to the Nile, destroyed the Khalifa's charging army with rifles, Maxims and gunboats; the 21st Lancers charged into a hidden khor, and Mahdist rule was ended.");

// Paintings for Egypt and the Sudan's battles still to come
telElKebir.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/06/Richard_Caton_Woodville_%281856-1927%29_-_The_Guards_at_Tel-el-Kebir%2C_13_September_1882_-_RCIN_407434_-_Royal_Collection.jpg/960px-Richard_Caton_Woodville_%281856-1927%29_-_The_Guards_at_Tel-el-Kebir%2C_13_September_1882_-_RCIN_407434_-_Royal_Collection.jpg",
  "title": "The Guards at Tel-el-Kebir",
  "artist": "Richard Caton Woodville",
  "date": "1884",
  "page": "https://commons.wikimedia.org/wiki/File:Richard_Caton_Woodville_(1856-1927)_-_The_Guards_at_Tel-el-Kebir,_13_September_1882_-_RCIN_407434_-_Royal_Collection.jpg"
};
shaikan.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0d/Death_of_Hicks_Pasha.jpg/960px-Death_of_Hicks_Pasha.jpg",
  "title": "The Death of Hicks Pasha",
  "artist": "Robert Talbot Kelly",
  "date": "1896",
  "page": "https://commons.wikimedia.org/wiki/File:Death_of_Hicks_Pasha.jpg"
};
firstElTeb.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3b/Defaite_de_Tokar-f%C3%A9vrier_1884.jpg/960px-Defaite_de_Tokar-f%C3%A9vrier_1884.jpg",
  "title": "The defeat at Tokar",
  "artist": "after M. C. Mary",
  "date": "1884",
  "page": "https://commons.wikimedia.org/wiki/File:Defaite_de_Tokar-f%C3%A9vrier_1884.jpg",
  // Trim the engraving's caption off the foot
  "crop": [3, 3, 3, 7]
};
secondElTeb.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/Bataille_d%27El_Teb.jpg/960px-Bataille_d%27El_Teb.jpg",
  "title": "The Battle of El Teb",
  "artist": "Godfrey Douglas Giles",
  "date": "1884",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27El_Teb.jpg"
};
abuKlea.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ec/Battle_of_Abu_Klea%2C_William_Barnes_Wollen.jpg/960px-Battle_of_Abu_Klea%2C_William_Barnes_Wollen.jpg",
  "title": "The Battle of Abu Klea",
  "artist": "William Barnes Wollen",
  "date": "1896",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Abu_Klea,_William_Barnes_Wollen.jpg"
};
khartoum.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/8/80/George_William_Joy_%281844-1925%29_-_General_Gordon%27s_Last_Stand_-_LEEAG.PA.1920.0274_-_Leeds_Art_Gallery.jpg",
  "title": "General Gordon's Last Stand",
  "artist": "George William Joy",
  "date": "1893",
  "page": "https://commons.wikimedia.org/wiki/File:George_William_Joy_(1844-1925)_-_General_Gordon%27s_Last_Stand_-_LEEAG.PA.1920.0274_-_Leeds_Art_Gallery.jpg",
  // A tall painting: keep Gordon at the head of the stairs in view
  "focus": "40% 30%"
};
omdurman.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b8/Richard_Caton_Woodville_%281856-1927%29_-_The_Charge_of_the_21st_Lancers_at_the_Battle_of_Omdurman%2C_2_September_1898_-_WAG_152_-_Walker_Art_Gallery.jpg/960px-Richard_Caton_Woodville_%281856-1927%29_-_The_Charge_of_the_21st_Lancers_at_the_Battle_of_Omdurman%2C_2_September_1898_-_WAG_152_-_Walker_Art_Gallery.jpg",
  "title": "The Charge of the 21st Lancers at Omdurman",
  "artist": "Richard Caton Woodville",
  "date": "1898",
  "page": "https://commons.wikimedia.org/wiki/File:Richard_Caton_Woodville_(1856-1927)_-_The_Charge_of_the_21st_Lancers_at_the_Battle_of_Omdurman,_2_September_1898_-_WAG_152_-_Walker_Art_Gallery.jpg"
};

// The American War of Independence: still to come, as Black Powder's Rebellion! has scenarios but no points lists
const AR = "american-revolution";

export const bunkerHill = planned("bunker-hill", "Bunker Hill", "17 June 1775", AR,
  "Howe's redcoats landed on the Charlestown peninsula and marched up against the rebels' redoubt on Breed's Hill; two assaults were shot to pieces before the third carried it at the bayonet, at a dreadful cost.");
export const chattertonsHill = planned("chattertons-hill", "Chatterton's Hill", "28 October 1776", AR,
  "Howe's British and Hessians forded the Bronx River and stormed the wooded hill on Washington's flank at White Plains, and the Continental army fell back north.");
export const princeton = planned("princeton", "Princeton", "3 January 1777", AR,
  "Slipping away from Cornwallis at Trenton by night, Washington fell on Mawhood's brigade outside Princeton; Mercer was killed, but Washington rallied the militia and the British were broken.");
export const hubbardton = planned("hubbardton", "Hubbardton", "7 July 1777", AR,
  "Fraser's advanced corps, chasing the garrison from Ticonderoga, caught its rearguard in the Vermont hills; the Green Mountain Boys and New Englanders fought hard until Riedesel's Germans came up.");
export const bennington = planned("bennington", "Bennington", "16 August 1777", AR,
  "Baum's foraging column of Brunswickers, Loyalists and Indians was surrounded in its hilltop redoubts by Stark's New Hampshire militia, and Breymann's relief came up too late to save it.");
export const brandywine = planned("brandywine", "Brandywine", "11 September 1777", AR,
  "While Knyphausen held Washington's front at Chadds Ford, Howe and Cornwallis marched round his right and fell on it at Birmingham Meeting House; Philadelphia fell a fortnight later.");
export const germantown = planned("germantown", "Germantown", "4 October 1777", AR,
  "Washington's columns surprised Howe's camp at Germantown in the fog, but stalled round the stone walls of the Chew house and fell back in confusion.");
export const bemisHeights = planned("bemis-heights", "Bemis Heights", "7 October 1777", AR,
  "Burgoyne's reconnaissance in force was driven back from the wheatfield by Morgan's riflemen and Gates's Continentals; Fraser fell, Arnold stormed Breymann's redoubt, and ten days later Burgoyne surrendered at Saratoga.");
export const monmouth = planned("monmouth", "Monmouth Courthouse", "28 June 1778", AR,
  "Washington's army, newly drilled at Valley Forge, caught Clinton's columns marching from Philadelphia to New York; Lee's advance fell back, but Washington rallied it and the armies fought through a scorching afternoon.");
export const newport = planned("newport", "Newport", "29 August 1778", AR,
  "When the French fleet sailed away, Sullivan's Americans gave up the siege of Newport and fell back up Rhode Island; Pigot's British and Hessians followed and were held off by Greene's wing.");
export const briarCreek = planned("briar-creek", "Briar Creek", "3 March 1779", AR,
  "Prevost's brother Mark marched round Ashe's North Carolina militia camped by Briar Creek and fell on them from the rear; most of the militia ran without firing.");
export const hangingRock = planned("hanging-rock", "Hanging Rock", "6 August 1780", AR,
  "Sumter's Carolina partisans attacked the Loyalist post at Hanging Rock and routed much of it, before the plunder of the camp and the British regulars' stand broke up the attack.");
export const camden = planned("camden", "Camden", "16 August 1780", AR,
  "Cornwallis's regulars attacked Gates's army at dawn; the Virginia and North Carolina militia ran at the first volley, and the Maryland and Delaware Continentals fought on alone until de Kalb fell.");
export const cowpens = planned("cowpens", "Cowpens", "17 January 1781", AR,
  "Morgan drew up militia, Continentals and Washington's dragoons in three lines in an open pasture; Tarleton's legion charged into them and was caught front and flank and destroyed.");
export const weitzelsMill = planned("weitzels-mill", "Weitzel's Mill", "6 March 1781", AR,
  "Webster's brigade and Tarleton's legion fell on Otho Williams's light troops at a ford on Reedy Fork, and forced the crossing before Williams got clean away.");
export const guilfordCourthouse = planned("guilford-courthouse", "Guilford Courthouse", "15 March 1781", AR,
  "Greene drew up his army in three lines, as Morgan had at Cowpens, and Cornwallis's redcoats and Guards fought through all three; Cornwallis held the field, at a cost that ended his campaign in the Carolinas.");
export const spencersOrdinary = planned("spencers-ordinary", "Spencer's Ordinary", "26 June 1781", AR,
  "Simcoe's Queen's Rangers, foraging near Williamsburg, were caught at a tavern crossroads by Butler's riflemen and Lafayette's light troops, and fought their way clear.");
export const eutawSprings = planned("eutaw-springs", "Eutaw Springs", "8 September 1781", AR,
  "Greene's attack drove Stewart's British through their camp, but his men fell to plundering it while the redcoats held a brick house and counter-attacked; the last great battle in the South.");
export const gloucesterPoint = planned("gloucester-point", "Gloucester Point", "3 October 1781", AR,
  "Tarleton's dragoons, foraging from Gloucester across the York River from Yorktown, met Lauzun's French legion in a cavalry fight; the Virginia militia's volleys sent the British back into their lines.");

// Paintings for the American War of Independence's battles still to come
bunkerHill.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cf/The_Death_of_General_Warren_at_the_Battle_of_Bunker%27s_Hill.jpg/960px-The_Death_of_General_Warren_at_the_Battle_of_Bunker%27s_Hill.jpg",
  "title": "The Death of General Warren at the Battle of Bunker's Hill",
  "artist": "John Trumbull",
  "date": "1786",
  "page": "https://commons.wikimedia.org/wiki/File:The_Death_of_General_Warren_at_the_Battle_of_Bunker%27s_Hill.jpg",
  // Trim the gilt frame's edge
  "crop": [1.5, 1.5, 1.5, 1.5]
};
princeton.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/The_Death_of_General_Mercer_at_the_Battle_of_Princeton_January_3_1777.jpeg/960px-The_Death_of_General_Mercer_at_the_Battle_of_Princeton_January_3_1777.jpeg",
  "title": "The Death of General Mercer at the Battle of Princeton",
  "artist": "John Trumbull",
  "date": "c. 1787–1831",
  "page": "https://commons.wikimedia.org/wiki/File:The_Death_of_General_Mercer_at_the_Battle_of_Princeton_January_3_1777.jpeg"
};
bennington.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/5/50/Battle_of_Bennington_1777.jpeg",
  "title": "The Battle of Bennington",
  "artist": "after Alonzo Chappel",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Bennington_1777.jpeg"
};
brandywine.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/Battle_of_the_Brandywine_-_F.C._Yohn_%3B_drawn_by_F.C._Yohn._LCCN90713897.jpg/960px-Battle_of_the_Brandywine_-_F.C._Yohn_%3B_drawn_by_F.C._Yohn._LCCN90713897.jpg",
  "title": "The Battle of the Brandywine",
  "artist": "Frederick Coffay Yohn",
  "date": "1898",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Brandywine_-_F.C._Yohn_;_drawn_by_F.C._Yohn._LCCN90713897.jpg"
};
germantown.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/Edward_Lamson_Henry_-_The_Attack_on_Chew%27s_House_during_the_Battle_of_Germantown%2C_1777_-_1982.770_-_Art_Institute_of_Chicago.jpg/960px-Edward_Lamson_Henry_-_The_Attack_on_Chew%27s_House_during_the_Battle_of_Germantown%2C_1777_-_1982.770_-_Art_Institute_of_Chicago.jpg",
  "title": "The Attack on Chew's House during the Battle of Germantown",
  "artist": "Edward Lamson Henry",
  "date": "1878",
  "page": "https://commons.wikimedia.org/wiki/File:Edward_Lamson_Henry_-_The_Attack_on_Chew%27s_House_during_the_Battle_of_Germantown,_1777_-_1982.770_-_Art_Institute_of_Chicago.jpg"
};
bemisHeights.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3a/Battle_of_Saratoga_-_Gen._Arnold_wounded_in_the_attack_on_th_-_%283990851016%29.jpg/960px-Battle_of_Saratoga_-_Gen._Arnold_wounded_in_the_attack_on_th_-_%283990851016%29.jpg",
  "title": "General Arnold wounded in the attack on the Hessian redoubt",
  "artist": "after Alonzo Chappel",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Saratoga_-_Gen._Arnold_wounded_in_the_attack_on_th_-_(3990851016).jpg",
  // Trim the engraving's caption off the foot
  "crop": [0, 0, 0, 10]
};
monmouth.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5d/Washington_Rallying_the_Troops_at_Monmouth%2C_1857%2C_Leutze.jpg/960px-Washington_Rallying_the_Troops_at_Monmouth%2C_1857%2C_Leutze.jpg",
  "title": "Washington Rallying the Troops at Monmouth",
  "artist": "Emanuel Leutze",
  "date": "1857",
  "page": "https://commons.wikimedia.org/wiki/File:Washington_Rallying_the_Troops_at_Monmouth,_1857,_Leutze.jpg"
};
newport.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1e/Battle_of_Rhode_Island.jpg/960px-Battle_of_Rhode_Island.jpg",
  "title": "The Siege of Rhode Island, from Mr. Brindley's House",
  "artist": "unknown engraver",
  "date": "1779",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Rhode_Island.jpg",
  // Trim the paper and the engraving's caption
  "crop": [2, 3, 2, 18]
};
camden.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/11/Battle_of_Camden_-_death_of_De_Kalb_%28NYPL_Hades-257486-EM15410%29.jpg/960px-Battle_of_Camden_-_death_of_De_Kalb_%28NYPL_Hades-257486-EM15410%29.jpg",
  "title": "Battle of Camden: the death of de Kalb",
  "artist": "after Alonzo Chappel",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Camden_-_death_of_De_Kalb_(NYPL_Hades-257486-EM15410).jpg",
  // The scan shows the book's page round the engraving and its caption
  "crop": [11, 4, 10, 30]
};
cowpens.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/89/Cowpens.jpg/960px-Cowpens.jpg",
  "title": "The Battle of Cowpens",
  "artist": "William Ranney",
  "date": "1845",
  "page": "https://commons.wikimedia.org/wiki/File:Cowpens.jpg"
};
guilfordCourthouse.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f1/Battle_of_Guilford_Courthouse_15_March_1781.jpg/960px-Battle_of_Guilford_Courthouse_15_March_1781.jpg",
  "title": "The Battle of Guilford Courthouse",
  "artist": "H. Charles McBarron",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Guilford_Courthouse_15_March_1781.jpg"
};
eutawSprings.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e9/Battle_of_Eutaw_Springs_%28NYPL_Hades-254180-478749%29.jpg/960px-Battle_of_Eutaw_Springs_%28NYPL_Hades-254180-478749%29.jpg",
  "title": "The Battle of Eutaw Springs",
  "artist": "after Alonzo Chappel",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Eutaw_Springs_(NYPL_Hades-254180-478749).jpg"
};

// The Crimean War: still to come, from Black Powder's Into the Valley of Death
const CR = "crimean-war";

export const alma = planned("alma", "The Alma", "20 September 1854", CR,
  "Marching on Sevastopol from their landing at Kalamita Bay, the British and French stormed Menshikov's army on the heights above the Alma; the Guards and Highlanders went up through the Great Redoubt.");
export const balaclava = planned("balaclava", "Balaclava", "25 October 1854", CR,
  "Liprandi's Russians took the Turkish redoubts above Balaclava; the 93rd Highlanders' thin red line and the Heavy Brigade's charge saved the harbour, and the Light Brigade charged down the wrong valley into the Russian guns.");
export const inkerman = planned("inkerman", "Inkerman", "5 November 1854", CR,
  "Russian columns came up out of the fog onto the Inkerman ridge and fell on the British Second Division; a soldiers' battle of small parties round the Sandbag Battery, until Bosquet's French came up.");
export const eupatoria = planned("eupatoria", "Eupatoria", "17 February 1855", CR,
  "Khrulev's Russians attacked Omar Pasha's Ottoman army in its entrenchments at Eupatoria, and were driven off by its guns and the warships in the bay.");
export const chernaya = planned("chernaya", "The Chernaya", "16 August 1855", CR,
  "Gorchakov's last attempt to break the siege crossed the Chernaya at the Traktir bridge against the French and Sardinians on the Fedyukhin heights, and was thrown back across the river.");
export const malakoff = planned("malakoff", "The Malakoff and the Redan", "8 September 1855", CR,
  "After a year's siege the allies stormed Sevastopol's defences; MacMahon's French took and held the Malakoff while the British were driven out of the Redan, and that night the Russians abandoned the city.");

// Paintings for the Crimean War's battles still to come
alma.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/12/The_battle_of_the_Alma_in_1854_%281856%29%2C_by_Horace_Vernet.png/960px-The_battle_of_the_Alma_in_1854_%281856%29%2C_by_Horace_Vernet.png",
  "title": "The Battle of the Alma",
  "artist": "Horace Vernet",
  "date": "1856",
  "page": "https://commons.wikimedia.org/wiki/File:The_battle_of_the_Alma_in_1854_(1856),_by_Horace_Vernet.png"
};
balaclava.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/1/18/Charge_of_the_Light_Brigade.jpg",
  "title": "The Charge of the Light Brigade",
  "artist": "Richard Caton Woodville",
  "page": "https://commons.wikimedia.org/wiki/File:Charge_of_the_Light_Brigade.jpg"
};
inkerman.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/d/d5/Thomas_Rose_Miles_%281844-1916%29_-_Portrait_of_the_Battle_of_Inkerman%2C_Ukraine%2C_5_November_1854_-_PCF18_-_Defence_Academy_of_the_United_Kingdom.jpg",
  "title": "The Battle of Inkerman",
  "artist": "Thomas Rose Miles",
  "page": "https://commons.wikimedia.org/wiki/File:Thomas_Rose_Miles_(1844-1916)_-_Portrait_of_the_Battle_of_Inkerman,_Ukraine,_5_November_1854_-_PCF18_-_Defence_Academy_of_the_United_Kingdom.jpg"
};
chernaya.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/0/04/Battle_of_the_Tchernaya%2C_August_16th_1855.PNG",
  "title": "The Battle of the Tchernaya",
  "artist": "William Simpson",
  "date": "1856",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Tchernaya,_August_16th_1855.PNG"
};
malakoff.art = {
  "src": "https://upload.wikimedia.org/wikipedia/commons/a/ac/AttackOnRedanByRobertHillingford1899.jpg",
  "title": "The Attack on the Redan",
  "artist": "Robert Alexander Hillingford",
  "date": "c. 1899",
  "page": "https://commons.wikimedia.org/wiki/File:AttackOnRedanByRobertHillingford1899.jpg",
  // A tall painting: keep the stormers on the parapet in view
  "focus": "50% 35%"
};
