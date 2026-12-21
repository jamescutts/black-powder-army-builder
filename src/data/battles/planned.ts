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
  src: "/art/louis-francois-lejeune-battle-of-somosierra-november-30-1808-960.jpg",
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
  "src": "/art/bataille-d-ocana-19-novembre-1809-960.jpg",
  "title": "The Battle of Ocaña",
  "artist": "after Adolphe Roehn",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27Oca%C3%B1a%2C_19_novembre_1809.jpg"
};
nivelle.art = {
  "src": "/art/bataille-de-la-nivelle-960.jpg",
  "title": "The Battle of the Nivelle",
  "artist": "William Heath and James Jenkins",
  "date": "1831",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_de_la_Nivelle.jpg"
};

toulouse.art = {
  "src": "/art/battle-of-toulouse-960.jpg",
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
  "src": "/art/girardet-siege-of-saragossa-960.jpg",
  "title": "The Siege of Saragossa",
  "artist": "Jules Girardet",
  "date": "1906",
  "page": "https://commons.wikimedia.org/wiki/File:Girardet-Siege_of_Saragossa.jpg"
};
saragossa2.art = {
  "src": "/art/siege-of-saragossa-960.jpg",
  "title": "The Siege of Saragossa",
  "artist": "Horace Vernet",
  "date": "1819",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_Saragossa.jpg",
  "focus": "50% 45%"
};
gerona.art = {
  "src": "/art/des1809-girona-pronostich1847-960.jpg",
  "title": "The Siege of Gerona, 1809",
  "artist": "unknown artist",
  "date": "c. 1846",
  "page": "https://commons.wikimedia.org/wiki/File:Des1809-Girona-Pronostich1847.jpg"
};
tarragona.art = {
  "src": "/art/remond-prise-de-tarragone-en-catalogne-par-le-general-en-chef-suchet-le-28-juin-1811-960.jpg",
  "title": "The Taking of Tarragona by Suchet",
  "artist": "Jean-Charles-Joseph Rémond",
  "date": "1837",
  "page": "https://commons.wikimedia.org/wiki/File:Remond_-_Prise_de_Tarragone_en_Catalogne_par_le_g%C3%A9n%C3%A9ral_en_chef_Suchet%2C_le_28_juin_1811.jpg"
};
ciudadRodrigo.art = {
  "src": "/art/p427-storming-of-the-fortress-ciudad-rodrigo-by-the-english-under-lord-wellington-1812-960.jpg",
  "title": "The Storming of Ciudad Rodrigo",
  "artist": "from Cassell's history",
  "date": "1865",
  "page": "https://commons.wikimedia.org/wiki/File:P427_STORMING_OF_THE_FORTRESS_CIUDAD_RODRIGO_BY_THE_ENGLISH_UNDER_LORD_WELLINGTON_1812.jpg",
  "focus": "50% 40%"
};
badajoz.art = {
  "src": "/art/siege-of-badajoz-by-richard-caton-woodville-jr-960.jpg",
  "title": "The Storming of Badajoz",
  "artist": "Richard Caton Woodville Jr.",
  "date": "1908",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_Badajoz%2C_by_Richard_Caton_Woodville_Jr.jpg"
};
burgos.art = {
  "src": "/art/siege-of-burgos-1812-heim-960.jpg",
  "title": "The Siege of Burgos",
  "artist": "François Joseph Heim",
  "date": "1813",
  "page": "https://commons.wikimedia.org/wiki/File:Siege_of_burgos_1812_heim.jpg"
};
sanSebastian.art = {
  "src": "/art/asalto-a-san-sebastian-el-25-de-julio-de-1813-960.jpg",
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
  "src": "/art/die-russen-belagern-danzig-960.jpg",
  "title": "The Russian Lines before Danzig, Winter 1813",
  "artist": "Johann Michael Voltz",
  "date": "c. 1820",
  "page": "https://commons.wikimedia.org/wiki/File:Die_Russen_belagern_Danzig.jpg"
};
sehested.art = {
  "src": "/art/j-rgen-v-sonne-slaget-ved-sehested-kms42-statens-museum-for-kunst-960.jpg",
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
  "src": "/art/bataille-d-iena-14-octobre-1806-vernet-960.jpg",
  "title": "The Battle of Jena, 14 October 1806",
  "artist": "Horace Vernet",
  "date": "1836",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27I%C3%A9na,_14_octobre_1806_(Vernet).jpg",
  "focus": "50% 35%"
};
schleiz.art = {
  "src": "/art/bataille-de-schleiz-960.jpg",
  "title": "The Battle of Schleiz",
  "artist": "Benjamin Zix",
  "date": "1806",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_de_Schleiz.jpg"
};
saalfeld.art = {
  "src": "/art/heldentod-der-prinzen-louis-ferdinand-bei-saalfeld-960.jpg",
  "title": "The Death of Prince Louis Ferdinand at Saalfeld",
  "artist": "Richard Knötel",
  "page": "https://commons.wikimedia.org/wiki/File:Heldentod_der_Prinzen_Louis_Ferdinand_bei_Saalfeld.jpg"
};
halle.art = {
  "src": "/art/per-krafft-d-y-the-battle-of-halle-october-17th-1806-nm-4782-nationalmuseum-960.jpg",
  "title": "The Battle of Halle, 17 October 1806",
  "artist": "Per Krafft the Younger",
  "date": "1821",
  "page": "https://commons.wikimedia.org/wiki/File:Per_Krafft_d.y._-_The_Battle_of_Halle,_October_17th_1806_-_NM_4782_-_Nationalmuseum.jpg"
};
auerstedt.art = {
  "src": "/art/bataille-d-auerstaedt-14-octobre-1806-960.jpg",
  "title": "French Squares against the Prussian Cavalry at Auerstedt",
  "artist": "Michelet",
  "page": "https://commons.wikimedia.org/wiki/File:Bataille_d%27Auerstaedt,_14_octobre_1806.jpg"
};
prenzlau.art = {
  "src": "/art/combat-de-prenzlau-28-octobre-1806-960.jpg",
  "title": "Prussian Grenadiers at Prenzlau",
  "artist": "Richard Knötel",
  "page": "https://commons.wikimedia.org/wiki/File:Combat_de_Prenzlau,_28_octobre_1806.jpg"
};
lubeck.art = {
  "src": "/art/blucher-s-capitulation-at-ratekau-7-november-1806-960.jpg",
  "title": "Blücher's Capitulation at Ratekau, after Lübeck",
  "artist": "Carl Röchling",
  "date": "1901",
  "page": "https://commons.wikimedia.org/wiki/File:Bl%C3%BCcher%27s_capitulation_at_Ratekau,_7_November_1806.jpg"
};

// The American Civil War, in both theatres: still to come until the Glory Hallelujah! lists are written
const ACW = "american-civil-war";

export const gettysburg = planned("gettysburg", "Gettysburg", "1–3 July 1863", ACW,
  "Lee's invasion of the North met Meade's army at a Pennsylvania crossroads town; the Federals were driven through it onto Cemetery Hill, held Little Round Top and Culp's Hill on the second day, and broke Pickett's Charge on the third.");
export const chickamauga = planned("chickamauga", "Chickamauga", "18–20 September 1863", ACW,
  "Bragg, reinforced by Longstreet's corps from Virginia, attacked Rosecrans in the north Georgia woods; Longstreet's column went through a gap opened by a mistaken order, but Thomas held Snodgrass Hill until dark and the army got away to Chattanooga.");
export const chattanooga = planned("chattanooga", "Chattanooga", "23–25 November 1863", ACW,
  "Grant came to lift the siege of Chattanooga; Hooker took Lookout Mountain, and Thomas's men, sent only to take the rifle pits at the foot of Missionary Ridge, went on up the slope without orders and broke Bragg's army.");
export const wilderness = planned("wilderness", "The Wilderness", "5–7 May 1864", ACW,
  "Grant's spring campaign opened in the thickets west of Chancellorsville, where the armies fought blind among burning undergrowth; Longstreet's flank attack nearly broke Hancock, but Grant marched on south instead of retreating.");
export const spotsylvania = planned("spotsylvania", "Spotsylvania Court House", "8–21 May 1864", ACW,
  "Two weeks of assaults on Lee's entrenchments, worst at the Mule Shoe salient, where the two sides fought hand to hand over the Bloody Angle for nearly a day.");
export const resaca = planned("resaca", "Resaca", "13–15 May 1864", ACW,
  "The first big battle of Sherman's drive on Atlanta: Johnston held his lines at Resaca until Federal troops crossed the Oostanaula behind him, and he fell back.");
export const coldHarbor = planned("cold-harbor", "Cold Harbor", "31 May – 12 June 1864", ACW,
  "Grant's massed dawn assault of 3 June on Lee's entrenchments failed within the hour at terrible cost; after ten days in the trenches he slipped away to cross the James for Petersburg.");
export const kennesawMountain = planned("kennesaw-mountain", "Kennesaw Mountain", "27 June 1864", ACW,
  "Sherman broke off his flanking marches to attack Johnston head-on at Kennesaw Mountain and was thrown back, then went back to manoeuvring him out of his lines.");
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

// Paintings for the American Civil War's battles still to come
gettysburg.art = {
  "src": "/art/thure-de-thulstrup-l-prang-and-co-battle-of-gettysburg-restoration-by-adam-cuerden-cropped-960.jpg",
  "title": "Hancock at Gettysburg",
  "artist": "Thure de Thulstrup",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Thure_de_Thulstrup_-_L._Prang_and_Co._-_Battle_of_Gettysburg_-_Restoration_by_Adam_Cuerden_(cropped).jpg"
};
chickamauga.art = {
  "src": "/art/battle-of-chickamauga-sept-19-20-1863-federal-gen-rosecrans-com-confederate-gen-bragg-com-lccn91482113-960.jpg",
  "title": "The Battle of Chickamauga",
  "artist": "Kurz & Allison",
  "date": "1890",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Chickamauga-Sept._19%27_%26_20%27_1863-Federal_..._(Gen._Rosecrans_com.)_Confederate_..._(Gen._Bragg_com.)_LCCN91482113.jpg",
  "crop": [7.5, 12.5, 8, 14]
};
chattanooga.art = {
  "src": "/art/battle-of-chattanooga-thulstrup-fac-simile-print-by-l-prang-co-lccn93510295-960.jpg",
  "title": "The Battle of Chattanooga",
  "artist": "Thure de Thulstrup",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Chattanooga_-_Thulstrup_;_Fac-simile_print_by_L._Prang_%26_Co._LCCN93510295.jpg",
  "crop": [2, 2.5, 2, 2.5]
};
wilderness.art = {
  "src": "/art/battle-of-the-wilderness-desperate-fight-on-the-orange-c-h-plank-road-near-todd-s-tavern-may-6th-1864-lccn91721585-960.jpg",
  "title": "The Battle of the Wilderness",
  "artist": "Kurz & Allison",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Wilderness-Desperate_fight_on_the_Orange_C.H._Plank_Road,_near_Todd%27s_Tavern,_May_6th,_1864_LCCN91721585.jpg",
  "crop": [7, 10.5, 7.5, 12]
};
spotsylvania.art = {
  "src": "/art/battle-of-spottsylvania-by-thure-de-thulstrup-960.jpg",
  "title": "The Battle of Spotsylvania",
  "artist": "Thure de Thulstrup",
  "date": "1887",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Spottsylvania_by_Thure_de_Thulstrup.jpg",
  "crop": [3, 3.5, 3, 4.5]
};
coldHarbor.art = {
  "src": "/art/battle-of-cold-harbor-by-kurz-allison-960.jpg",
  "title": "The Battle of Cold Harbor",
  "artist": "Kurz & Allison",
  "date": "1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Cold_Harbor_by_Kurz_%26_Allison.jpg",
  "crop": [6, 9.5, 5.5, 11]
};
kennesawMountain.art = {
  "src": "/art/battle-of-kenesaw-mountian-01850u-cropped-960.jpg",
  "title": "The Battle of Kennesaw Mountain",
  "artist": "Kurz & Allison",
  "date": "1891",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Kenesaw_Mountian.01850u_(cropped).jpg"
};
peachtreeCreek.art = {
  "src": "/art/battle-of-peach-tree-creek-georgia-july-20-1864-lccn2017646908-960.jpg",
  "title": "The Battle of Peach Tree Creek",
  "artist": "Adolph Metzner",
  "date": "1864",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Peach_Tree_Creek,_Georgia,_July_20,_1864_LCCN2017646908.jpg",
  "crop": [3.5, 3.5, 3, 4]
};
atlanta.art = {
  "src": "/art/battle-of-atlanta-death-of-gen-james-b-mcpherson-july-22d-1864-army-of-the-tennessee-engaged-lccn91482104-960.jpg",
  "title": "The Battle of Atlanta",
  "artist": "Kurz & Allison",
  "date": "1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Atlanta-Death_of_Gen._James_B._McPherson-July_22d_1864-Army_of_the_Tennessee_engaged_LCCN91482104.jpg",
  "crop": [7, 12.5, 7, 11.5]
};
resaca.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/Battle_of_Resaca-May_13_to_16%2C_1864_..._LCCN91481351.jpg/960px-Battle_of_Resaca-May_13_to_16%2C_1864_..._LCCN91481351.jpg",
  "title": "Battle of Resaca",
  "artist": "Kurz & Allison",
  "date": "1889",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Resaca-May_13_to_16,_1864_..._LCCN91481351.jpg",
  "crop": [6, 8, 5, 17]
};
bentonville.art = {
  "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9f/OP_26_Battle_at_Bentonville_%289093488984%29.jpg/960px-OP_26_Battle_at_Bentonville_%289093488984%29.jpg",
  "title": "The Battle of Bentonville",
  "artist": "Frank Leslie's Illustrated Newspaper",
  "date": "1865",
  "page": "https://commons.wikimedia.org/wiki/File:OP_26_Battle_at_Bentonville_(9093488984).jpg",
  "crop": [1, 1, 1, 12]
};
// Only a small copy is on Commons, so it's used as it is
crater.art = {
  "src": "/art/battle-of-the-crater-by-john-adams-elder-960.jpg",
  "title": "The Battle of the Crater",
  "artist": "John Adams Elder",
  "date": "1869",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Crater_by_John_Adams_Elder.jpg"
};
cedarCreek.art = {
  "src": "/art/battle-of-cedar-creek-by-kurz-allison-cropped-960.jpg",
  "title": "The Battle of Cedar Creek",
  "artist": "Kurz & Allison",
  "date": "c. 1890",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Cedar_Creek_by_Kurz_%26_Allison_(cropped).jpg"
};
franklin.art = {
  "src": "/art/kurz-and-allison-battle-of-franklin-november-30-1864-960.jpg",
  "title": "The Battle of Franklin",
  "artist": "Kurz & Allison",
  "date": "1891",
  "page": "https://commons.wikimedia.org/wiki/File:Kurz_and_Allison_-_Battle_of_Franklin,_November_30,_1864.jpg",
  "crop": [5.5, 7.5, 6, 9.5]
};
nashville.art = {
  "src": "/art/battle-of-nashville-kurz-allison-960.jpg",
  "title": "The Battle of Nashville",
  "artist": "Kurz & Allison",
  "date": "c. 1888",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_Nashville_Kurz_%26_Allison.jpg"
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
  "src": "/art/the-battle-of-the-alma-in-1854-1856-by-horace-vernet-960.png",
  "title": "The Battle of the Alma",
  "artist": "Horace Vernet",
  "date": "1856",
  "page": "https://commons.wikimedia.org/wiki/File:The_battle_of_the_Alma_in_1854_(1856),_by_Horace_Vernet.png"
};
balaclava.art = {
  "src": "/art/charge-of-the-light-brigade-960.jpg",
  "title": "The Charge of the Light Brigade",
  "artist": "Richard Caton Woodville",
  "page": "https://commons.wikimedia.org/wiki/File:Charge_of_the_Light_Brigade.jpg"
};
inkerman.art = {
  "src": "/art/thomas-rose-miles-1844-1916-portrait-of-the-battle-of-inkerman-ukraine-5-november-1854-pcf18-defence-academy-of-the-united-kingdom-960.jpg",
  "title": "The Battle of Inkerman",
  "artist": "Thomas Rose Miles",
  "page": "https://commons.wikimedia.org/wiki/File:Thomas_Rose_Miles_(1844-1916)_-_Portrait_of_the_Battle_of_Inkerman,_Ukraine,_5_November_1854_-_PCF18_-_Defence_Academy_of_the_United_Kingdom.jpg"
};
chernaya.art = {
  "src": "/art/battle-of-the-tchernaya-august-16th-1855-960.png",
  "title": "The Battle of the Tchernaya",
  "artist": "William Simpson",
  "date": "1856",
  "page": "https://commons.wikimedia.org/wiki/File:Battle_of_the_Tchernaya,_August_16th_1855.PNG"
};
malakoff.art = {
  "src": "/art/attackonredanbyroberthillingford1899-960.jpg",
  "title": "The Attack on the Redan",
  "artist": "Robert Alexander Hillingford",
  "date": "c. 1899",
  "page": "https://commons.wikimedia.org/wiki/File:AttackOnRedanByRobertHillingford1899.jpg",
  // A tall painting: keep the stormers on the parapet in view
  "focus": "50% 35%"
};


// The Jacobite Rising's sieges, from Wikipedia's accounts of each. The forts and castles the rising was fought over,
// listed among its battles; small garrisons and siege guns that Black Powder's lists don't really cover.
const JR = "jacobite-rising";

export const ruthven1745 = planned("ruthven-1745", "Siege of Ruthven Barracks", "29 August 1745", JR,
  "On their way south the Jacobites summoned the barracks at Ruthven in Badenoch, held by Sergeant Terrance Molloy and 14 men. Molloy refused, beat off a night attack by 150 Highlanders who tried to burn the gate, and was made a lieutenant for it.");
export const carlisle1745 = planned("carlisle-1745", "Siege of Carlisle", "13–15 November 1745", JR,
  "Lord George Murray blockaded the old border fortress while the Duke of Perth's men dug in within musket shot of its walls. The townspeople lost heart and gave up the city, and the castle, held by a few elderly pensioners, followed: the rising's only capture in England.");
export const carlisle1745b = planned("carlisle-1745-2", "Second Siege of Carlisle", "21–30 December 1745", JR,
  "Falling back into Scotland, the Jacobites left a garrison of 400 men in Carlisle under John Hamilton and Francis Towneley. Cumberland waited six days for his heavy guns, opened fire on 28 December, and the garrison surrendered two days later; some of its men were executed and others transported.");
export const stirling1746 = planned("stirling-1746", "Siege of Stirling Castle", "8 January – 1 February 1746", JR,
  "Back from England, the Jacobites laid siege to Stirling Castle, held by William Blakeney with 600 to 700 men. They beat Hawley's relief at Falkirk Muir, but their siege guns made little impression on the castle, and with Cumberland coming north they gave up the siege and fell back to Inverness.");
export const inverness1746 = planned("inverness-1746", "Siege of Inverness", "19–21 February 1746", JR,
  "Loudoun gave up Inverness without a fight, leaving Major Grant and some 266 men in the old Fort George on its castle hill. O'Sullivan's men began a mine under the bastion facing the bridge, and Grant surrendered rather than be blown up; the Jacobites razed the fort.");
export const fortAugustus1746 = planned("fort-augustus-1746", "Siege of Fort Augustus", "22 February – 1 March 1746", JR,
  "Stapleton's Irish regulars in French service and 1,500 Camerons and MacDonalds besieged the fort at the head of Loch Ness, held by three companies of Guise's. A mortar shell blew up its magazine on the first day, and its commander surrendered a week later, to be court-martialled for it.");
export const blairCastle = planned("blair-castle", "Siege of Blair Castle", "17 March – 2 April 1746", JR,
  "Lord George Murray besieged his own family's castle in Atholl, held for the government by Sir Andrew Agnew and 300 men. Agnew refused every summons; Murray was called away to Inverness on 1 April, and the Earl of Crawford relieved the starving garrison the next day.");
export const fortWilliam = planned("fort-william", "Siege of Fort William", "20 March – 3 April 1746", JR,
  "The last government fort in the Great Glen, with 400 men under Captain Caroline Scott, strong guns, and two warships on Loch Linnhe. Stapleton's French regulars and the Cameron and MacDonald clans besieged it with the guns from Fort Augustus, but made little progress, and were recalled to Inverness when Cumberland marched.");

// The War of the Austrian Succession: battles whose orders of battle no source to hand gives (scripts/forces/austrian_succession.py has the rest)
const AS = "austrian-succession";

export const chotusitz = planned("chotusitz", "Chotusitz", "17 May 1742", AS,
  "Charles of Lorraine, marching on French-held Prague with some 28,000 men, caught Leopold of Anhalt-Dessau's half of the Prussian army at Chotusitz before Frederick could join it. Frederick arrived in the morning and threw in his cavalry to buy time; the Austrians took and burned the village, but the Prussian infantry struck their open flank and they fell back in good order. Both sides lost heavily, and the Treaty of Breslau ended the First Silesian War a month later.");
chotusitz.art = {
  src: "/art/battle-of-chotusitz-and-czaslau-g-p-busch-detail-960.jpg",
  title: "The Battle of Chotusitz and Czaslau",
  artist: "Georg Paul Busch",
  date: "1743",
  page: "https://commons.wikimedia.org/wiki/File:Battle_of_Chotusitz_and_Czaslau_(G._P._Busch)_-_detail.jpg",
};
export const hohenfriedberg = planned("hohenfriedberg", "Hohenfriedberg", "4 June 1745", AS,
  "Prince Charles brought 59,000 Austrians and Saxons down out of the mountains into Silesia, expecting Frederick to retreat. Frederick marched through the night and fell on the Saxons at dawn, routing them before the Austrians were ready; then he turned on the Austrians, and the Bayreuth Dragoons' charge broke twenty battalions and took 66 colours. It was one of Frederick's most admired victories.");
hohenfriedberg.art = {
  src: "/art/hohenfriedeberg-attack-of-prussian-infantry-1745-960.jpg",
  title: "Hohenfriedeberg: Attack of the Prussian Infantry, 1745",
  artist: "Carl Röchling",
  date: "by 1913",
  page: "https://commons.wikimedia.org/wiki/File:Hohenfriedeberg_-_Attack_of_Prussian_Infantry_-_1745.jpg",
  focus: "50% 40%",
};
export const kesselsdorf = planned("kesselsdorf", "Kesselsdorf", "15 December 1745", AS,
  "The Old Dessauer, Leopold of Anhalt-Dessau, found Rutowsky's Saxons and Grünne's Austrians on a snowy ridge west of Dresden, with 24 heavy guns in the village of Kesselsdorf. Two Prussian assaults on the village were thrown back; but the Saxon grenadiers came out after them, were ridden down by the Prussian dragoons, and the Prussians followed them into Kesselsdorf. The Austrians never fired a shot. Dresden fell, and the peace signed there ended the Second Silesian War.");
kesselsdorf.art = {
  src: "/art/schlacht-bei-kesselsdorf-1901-960.jpg",
  title: "Schlacht bei Kesselsdorf",
  artist: "Brück & Sohn Kunstverlag",
  date: "1901",
  page: "https://commons.wikimedia.org/wiki/File:01679-Kesselsdorf-1901-Schlacht_bei_Kesselsdorf-Br%C3%BCck_%26_Sohn_Kunstverlag.jpg",
};

// The War of the Spanish Succession: its major battles, to come
const WSS = "spanish-succession";
const C = "https://commons.wikimedia.org/wiki/File:";
const HUCHTENBURGH = "after Jan van Huchtenburgh";

export const schellenberg = planned("schellenberg", "Schellenberg", "2 July 1704", WSS,
  "After his long march from the Rhine to the Danube, Marlborough needed a crossing and a magazine, and chose Donauwörth. Count d'Arco held the Schellenberg heights above the town with 12,000 Franco-Bavarians in half-finished works. Rather than lay siege, Marlborough stormed the hill that evening; his first attacks were thrown back with terrible loss, until the Margrave of Baden's men broke in where the defences were weakest and the defenders fled for the Danube.");
schellenberg.art = { src: "/art/battle-of-schellenberg-huchtenburgh-960.jpg", title: "The Battle of the Schellenberg", artist: "Jan van Huchtenburgh", date: "c. 1704", page: C + "Prince_Eugene's_battle_of_Schellenberg_(cropped).webp" };
export const blenheim = planned("blenheim", "Blenheim", "13 August 1704", WSS,
  "With the Franco-Bavarians threatening Vienna, Marlborough marched 250 miles from the Low Countries to the Danube and joined Prince Eugene. They found Tallard, Marsin and the Elector of Bavaria behind the marshy Nebel by the village of Blindheim. Attacks on Blenheim and Oberglau pinned the French infantry in the villages while Marlborough crossed the stream in the centre and broke Tallard's thin line with his horse. Tallard was taken and the twenty-seven battalions shut in Blenheim surrendered; Bavaria was knocked out of the war.");
blenheim.art = { src: "/art/the-battle-of-blenheim-huchtenburgh-960.jpg", title: "The Battle of Blenheim (or Höchstädt), 1704", artist: HUCHTENBURGH, date: "c. 1720–1730", page: C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Blenheim_(or_H%C3%B6chst%C3%A4dt),_1704._-_RCIN_404899_-_Royal_Collection.jpg" };
export const ramillies = planned("ramillies", "Ramillies", "23 May 1706", WSS,
  "Villeroi came out of Louvain to seek battle, and drew up along a four-mile arc of villages from Taviers to Autre-Église. Marlborough feinted at the French left with the British, drawing Villeroi's reserves there, then shifted his weight to the open plain in the centre and south, where the Dutch and Danish horse broke the French cavalry and the Maison du Roi. Villeroi's army dissolved in the rout that followed, and most of the Spanish Netherlands fell to the Allies within weeks.");
ramillies.art = { src: "/art/de-slag-bij-ramillies-960.jpg", title: "De slag bij Ramillies tussen de Fransen en de Geallieerden, 23 mei 1706", artist: "unknown", date: "1706–1710", page: C + "De_slag_bij_Ramillies_tussen_de_Fransen_en_de_Geallieerden,_23_mei_1706,_SK-A-4061.jpg" };
export const turin = planned("turin", "Turin", "7 September 1706", WSS,
  "The French had besieged Turin, the Duke of Savoy's capital, since June. Prince Eugene out-marched the French field army along the Po, joined Victor Amadeus and his cavalry, and fell on the siege lines from the west, between the Dora and the Stura. After hard fighting the Prussians on his left broke in and the French gave way; the Duke of Orléans was wounded, Marshal Marsin mortally, and the French were driven out of northern Italy.");
turin.art = { src: "/art/karl-von-blaas-die-schlacht-bei-turin-1706-960.jpg", title: "Die Schlacht bei Turin 1706", artist: "Karl von Blaas", date: "1864", page: C + "Karl_von_Blaas_-_Die_Schlacht_bei_Turin_1706_-_2734_-_Kunsthistorisches_Museum.jpg" };
export const almansa = planned("almansa", "Almansa", "25 April 1707", WSS,
  "In the plain before Almansa the Bourbon army of the Duke of Berwick, illegitimate son of James II, met the British, Portuguese, Dutch and Huguenot army of the Earl of Galway, a French Protestant exile: the English commanded by a Frenchman and the French by an Englishman. Galway attacked the larger army; his centre pushed the Franco-Spanish foot back, but his Portuguese horse fled, his flanks were turned, and much of his infantry surrendered the next day. Valencia and Aragon were restored to Philip V.");
almansa.art = { src: "/art/balaca-battle-of-almansa-960.jpg", title: "The Battle of Almansa", artist: "Ricardo Balaca", page: C + "Balaca-Battle_of_Almansa.jpg" };
export const oudenarde = planned("oudenarde", "Oudenarde", "11 July 1708", WSS,
  "The French under Burgundy and Vendôme, quarrelling over what to do, had taken Ghent and Bruges and turned on Oudenarde. Marlborough and Eugene made a forced march, threw bridges over the Scheldt and attacked the French as they came up, piecemeal, in the hedged ground beyond. The battle grew through the afternoon as more of each army arrived, until Overkirk's Dutch came round the French right over the Boser heights and only nightfall let half the French army get away.");
oudenarde.art = { src: "/art/the-battle-of-oudenarde-huchtenburgh-960.jpg", title: "The Battle of Oudenarde, 1708", artist: HUCHTENBURGH, date: "c. 1720–1730", page: C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Oudenarde,_1708._-_RCIN_404900_-_Royal_Collection.jpg" };
export const malplaquet = planned("malplaquet", "Malplaquet", "11 September 1709", WSS,
  "To save Mons, Villars dug in his army in the gap between two woods at Malplaquet. Marlborough and Eugene attacked both flanks to draw in his reserves: the Dutch on the left were cut to pieces before the French works, and the fighting in the woods on the right was murderous. When Villars, wounded, had stripped his centre, the allied infantry took its redoubts and the horse went through, but Boufflers' cavalry held them while the French withdrew in good order. The allies lost a quarter of their army, the bloodiest battle of the century until Borodino.");
malplaquet.art = { src: "/art/the-battle-of-malplaquet-huchtenburgh-960.jpg", title: "The Battle of Malplaquet, 1709", artist: HUCHTENBURGH, date: "c. 1720–1730", page: C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Malplaquet,_1709_-_RCIN_404898_-_Royal_Collection.jpg" };
export const villaviciosa = planned("villaviciosa", "Villaviciosa", "11 December 1710", WSS,
  "Falling back from Madrid, the allied army in Spain marched in two parts. Vendôme caught Stanhope's British at Brihuega and forced them to surrender, then turned the next day on Starhemberg's Austrians and Dutch at Villaviciosa. Starhemberg's infantry held its ground until dark, but the Spanish dragoons swept away his left, and he retreated in the night, abandoning his guns. Barely 7,000 of his men reached Barcelona, and Spain was Philip V's.");
villaviciosa.art = { src: "/art/alaux-bataille-de-villaviciosa-960.jpg", title: "Bataille de Villaviciosa, 10 décembre 1710", artist: "Jean Alaux", date: "1836", page: C + "Vendome-and-PhilipV.jpg" };
export const denain = planned("denain", "Denain", "24 July 1712", WSS,
  "With the British gone home to make peace, Prince Eugene besieged Landrecies, his supplies running along a line of entrenchments from Marchiennes through Denain. Villars feinted towards Landrecies, then marched through the night, crossed the Scheldt and stormed the camp at Denain, held by the Earl of Albemarle with some 10,000 Dutch and Imperial troops. They were driven into the river, where many drowned as a bridge collapsed. Villars went on to retake the Allied conquests along the border, and the war in Flanders was over.");
denain.art = { src: "/art/alaux-bataille-de-denain-960.jpg", title: "Bataille de Denain, 24 juillet 1712", artist: "Jean Alaux", date: "1839", page: C + "Villars_a_Denain1.jpg" };

// The Great Northern War: its sieges, surrenders and Charles XII's last fights, to come; its field battles are
// written (scripts/forces/great_northern_war.py). Dates in the Gregorian (New Style) calendar
const GNW = "great-northern-war";

export const noteborg = planned("noteborg", "Siege of Nöteborg", "7–22 October 1702", GNW,
  "Peter the Great took the Swedish fortress on its island where the Neva leaves Lake Ladoga, after a bombardment and a costly storm; he renamed it Schlüsselburg, the key to the Baltic, and the next spring founded St Petersburg at the river's mouth.");
noteborg.art = { src: "/art/siege-of-noteborg-kotzebue-960.jpg", title: "The Siege of Nöteborg", artist: "Alexander von Kotzebue", date: "1846", page: C + "Siege_of_N%C3%B6teborg_(1702).jpg" };
export const thorn1703 = planned("thorn-1703", "Siege of Thorn", "26 May – 14 October 1703", GNW,
  "Charles XII besieged the Saxon garrison of Thorn on the Vistula through the summer, until it surrendered whole; the city paid 100,000 thalers.");
export const narva1704 = planned("narva-1704", "Siege of Narva", "8 July – 20 August 1704", GNW,
  "Four years after his defeat there, Peter came back to Narva with a new army and took it by storm, the Russians sacking the town before Peter stopped them, it is said with his own sword.");
narva1704.art = { src: "/art/narva-1704-kotzebue-960.jpg", title: "The Taking of Narva, 1704", artist: "Alexander von Kotzebue", date: "1880", page: C + "Narva_1704.jpg" };
export const perevolochna = planned("perevolochna", "Surrender at Perevolochna", "11 July 1709", GNW,
  "Three days after Poltava, the remains of the Swedish army reached the Dnieper with no boats to cross it. Charles XII got over with a few hundred men and rode for the Ottoman border; Lewenhaupt, left behind with some 15,000 men, surrendered to Menshikov.");
perevolochna.art = { src: "/art/perevolochna-1709-960.jpg", title: "The Swedish army at Perevolochna, 1709", artist: "unknown", page: C + "Perewolotnja-1709.PNG" };
export const riga1710 = planned("riga-1710", "Siege of Riga", "6 November 1709 – 15 July 1710", GNW,
  "After Poltava Sheremetev laid siege to Riga, the greatest city of Sweden's Baltic empire. Plague killed most of the garrison and townspeople before it surrendered, and the rest of Livonia and Estonia followed within months.");
riga1710.art = { src: "/art/riga-plan-dewitt-960.jpg", title: "Plan of Riga", artist: "Hendrick de Witt", date: "1713", page: C + "Riga_plan_by_DEWITT_-_GMII.jpg" };
export const viborg1710 = planned("viborg-1710", "Siege of Viborg", "April – 23 June 1710", GNW,
  "Peter's second attempt on the fortress port that guarded the way to St Petersburg: a Russian army came over the ice and the fleet through the spring, and the garrison surrendered, opening the road into Finland.");
viborg1710.art = { src: "/art/siege-of-vyborg-1710-960.jpg", title: "The Siege of Vyborg, 1710", artist: "Alexei Rostovtsev", date: "1715", page: C + "Siege_of_Vyborg_1710.png" };
export const bender = planned("bender", "Skirmish at Bender", "12 February 1713", GNW,
  "Charles XII had outstayed his welcome in exile in Ottoman Moldavia. When Turks and Tatars came to remove him, he held his house at Bender with some forty men against thousands, until it was set on fire and he was taken as he tried to break out: the kalabalik.");
bender.art = { src: "/art/kalabaliken-i-bender-960.jpg", title: "Charles XII at Bender", artist: "Édouard Armand-Dumaresq", date: "1877", page: C + "Battle_of_Bender_1713.png" };
export const tonning1713 = planned("tonning-1713", "Surrender at Tönning", "16 May 1713", GNW,
  "After Gadebusch, Stenbock's army was hunted by Danes, Saxons and Russians across Holstein and took shelter under the guns of Tönning. Cut off and starving, it surrendered: Sweden's last field army outside the kingdom.");
tonning1713.art = { src: "/art/stenbock-surrender-tonning-960.jpg", title: "King Frederick IV receives General Stenbock's sword at Tönning, 16 May 1713", artist: "Christian August Lorentzen", date: "c. 1800", page: C + "Kong_Frederik_IV_modtager_General_Stenbocks_Kaarde_ved_T%C3%B8nningen_den_16._Maj_1713.gif" };
export const stralsund1715 = planned("stralsund-1715", "Siege of Stralsund", "September 1711 – 24 December 1715", GNW,
  "Sweden's great fortress in Pomerania held out against Danes, Saxons and Russians for four years. Charles XII rode there from Turkey in 1714 to defend it himself, but when the Prussians joined in and Rügen fell it could hold no longer; Charles slipped away by sea before it surrendered.");
stralsund1715.art = { src: "/art/belagerung-von-stralsund-1715-960.jpg", title: "The Siege of Stralsund, 1715", artist: "P. D. Desmarest", date: "1715", page: C + "Belagerung_von_Stralsund_1715.JPG" };
export const fredriksten = planned("fredriksten", "Siege of Fredriksten", "11 December 1718", GNW,
  "Charles XII invaded Norway to force Denmark to peace and laid siege to the fortress of Fredriksten above Fredrikshald. Inspecting his trenches at night, he was killed by a shot to the head; the siege was given up and his army carried his body home over the mountains.");
fredriksten.art = { src: "/art/cederstrom-karl-xiis-likfard-960.jpg", title: "Bringing Home the Body of King Karl XII of Sweden", artist: "Gustaf Cederström", date: "1884", page: C + "Bringing_Home_the_Body_of_King_Karl_XII_of_Sweden_(Gustaf_Cederstr%C3%B6m)_-_Nationalmuseum_-_18366.tif" };

// Hail Caesar's campaigns: their battles, to come, with forces on the supplements' lists. Ancient dates are BC, and
// some of the Pyrrhic and Gallic years and most of the Arthurian ones are the chroniclers', not certain

// The Pyrrhic Wars (The Pyrrhic Wars)
const PYR = "pyrrhic-wars";

export const heraclea = planned("heraclea", "Heraclea", "280 BC", PYR,
  "Pyrrhus met the consul Laevinus on the river Siris, near Tarentum's colony of Heraclea. The legions crossed, and the fight swayed back and forth seven times until Pyrrhus loosed his elephants, beasts the Romans had never seen, and their horse broke. Rome lost some 7,000 men, but Pyrrhus lost several thousand of his veterans too.");
export const asculum = planned("asculum", "Asculum", "279 BC", PYR,
  "Two days' fighting in rough, wooded country in Apulia: on the first the Romans held the broken ground against the phalanx, on the second Pyrrhus drew them onto the level and broke them with his elephants. It was so dear a victory, Plutarch says, that he told a friend another like it would ruin him.");
export const lilybaeum = planned("lilybaeum", "Siege of Lilybaeum", "277–276 BC", PYR,
  "Called to Sicily by the Greek cities, Pyrrhus swept the Carthaginians from the island but for Lilybaeum, their fortress on the western cape, supplied by sea. After two months of failed assaults he gave the siege up, and with it the Sicilian Greeks' goodwill.");
export const beneventum = planned("beneventum", "Beneventum", "275 BC", PYR,
  "Back in Italy, Pyrrhus tried to fall on the camp of Manius Curius Dentatus by a night march over the hills, but his column lost its way and came down tired in the morning. The Romans drove off his elephants with javelins, turning them back through his own ranks, and Pyrrhus sailed home to Epirus.");
export const aous = planned("aous", "Aous", "274 BC", PYR,
  "Home from Italy with little but his veterans, Pyrrhus invaded Macedon and caught Antigonus Gonatas in the narrows of the Aous. Antigonus's Gallic mercenaries fought to the last, his elephants were cut off and taken, and his Macedonian phalanx went over to Pyrrhus, who made himself king of Macedon.");
export const sparta = planned("sparta", "Sparta", "272 BC", PYR,
  "Pyrrhus marched on Sparta with 25,000 foot and his elephants while its king was away, but the Spartans, women and old men among them, dug a trench across his path in a night and held it for two days of assaults until help came.");
export const argos = planned("argos", "Argos", "272 BC", PYR,
  "Invited into Argos by one faction, Pyrrhus got into the city at night, but his elephants jammed in the gateway and Antigonus's troops came to the defence. In the press of the streets an old woman threw a roof tile down onto him from a rooftop, and an enemy soldier cut off his head as he lay stunned.");

// Caesar's Gallic Wars (Caesar's Gallic Wars)
const GAL = "gallic-wars";

export const arar = planned("arar", "The Arar", "June 58 BC", GAL,
  "The Helvetii, marching west to new lands with their families and wagons, took twenty days to cross the Saône. Caesar fell on the Tigurini, the quarter still on the east bank, and cut them to pieces, then bridged the river in a day. Their old leader Divico came to parley, but would give no hostages.");
arar.art = { src: "/art/divico-und-caesar-960.jpg", title: "Divico and Caesar", artist: "Karl Jauslin", page: C + "Divico_und_Caesar.jpg" };
export const bibracte = planned("bibracte", "Bibracte", "58 BC", GAL,
  "Short of grain, Caesar turned off towards the Aedui's town of Bibracte, and the Helvetii turned to follow him. He drew up his legions on a hillside; the Helvetii came up against them in a phalanx, were thrown back, and then the Boii and Tulingi took the Romans in flank. The fight went on into the night around their wagon laager; the survivors surrendered and were sent home.");
export const vosges = planned("vosges", "Vosges", "September 58 BC", GAL,
  "Ariovistus, the Suebi's king, had crossed the Rhine to fight for the Sequani and stayed to rule them. Caesar marched on him in Alsace; when he learned the Germans' wise women had forbidden battle before the new moon, he forced one on them. Their wagons were drawn up behind them, the women urging them on, but they broke and were cut down as they fled to the Rhine.");
export const axona = planned("axona", "The Axona", "57 BC", GAL,
  "The Belgae gathered against Caesar under Galba of the Suessiones. He held a camp above the Aisne with trenches at either flank, and the Belgae, unable to bring him to battle, tried to cross the river below him and were shot down in the fords by his light troops and cavalry. Short of food, their army broke up and went home, and he took their tribes one by one.");
export const sabis = planned("sabis", "The Sabis", "57 BC", GAL,
  "The Nervii, the fiercest of the Belgae, waited in the woods across the Sambre as the legions made camp, and charged across the river before they could form, catching them with their shields still covered. On the right two legions were surrounded; Caesar seized a shield and went into the front rank himself, and his reserve and the Tenth, sent back by Labienus, saved the day. Few of the Nervii lived.");
export const britain55 = planned("britain-55", "The landing in Britain", "August 55 BC", GAL,
  "Caesar crossed to Britain with two legions, to find the Britons waiting on the cliffs and the beach. His ships rode too deep to come close in, and his men hung back until the eagle-bearer of the Tenth leapt into the sea. They fought their way ashore, but with his cavalry storm-bound in Gaul, he could not follow up the victory.");
export const britain54 = planned("britain-54", "Cassivellaunus's stronghold", "54 BC", GAL,
  "Caesar came back with five legions and 2,000 horse. The Britons chose Cassivellaunus to lead them, who fought in chariots and harried his columns, but Caesar forced the Thames and stormed his stronghold in the woods; his allies came over, and he gave hostages and tribute.");
export const atuatuca = planned("atuatuca", "Atuatuca", "Winter 54 BC", GAL,
  "Ambiorix of the Eburones talked Sabinus and Cotta into leaving their winter camp with a legion and a half, then ambushed the column in a wooded valley two miles out. The Romans fought from a circle all day; at last Sabinus went to parley and was killed, and almost all the rest died with Cotta or by their own hands in the camp that night.");
export const avaricum = planned("avaricum", "Siege of Avaricum", "52 BC", GAL,
  "In the rising of Vercingetorix the Bituriges could not bear to burn their finest town, and Caesar besieged it, building a great siege terrace in the cold and rain while the Gauls undermined it and set it alight. He took it in a storm of rain, and of some 40,000 inside, 800 reached Vercingetorix.");
export const gergovia = planned("gergovia", "Gergovia", "52 BC", GAL,
  "Caesar besieged Vercingetorix in Gergovia, the Arverni's hill town. A surprise attack on the camps below the walls succeeded, but the legionaries pressed on against orders up to the walls themselves, where the Gauls came back on them; Caesar lost 46 centurions and 700 men, and gave up the siege, his only defeat by Vercingetorix.");
export const lutetia = planned("lutetia", "Lutetia", "52 BC", GAL,
  "Caesar's lieutenant Labienus, sent against the Parisii with four legions, found the aged Camulogenus waiting behind the marshes at Lutetia. He crossed the Seine by night, with his boats making feints up and down the river, and beat the Gauls on the plain; Camulogenus died with his men.");
export const alesia = planned("alesia", "Alesia", "September 52 BC", GAL,
  "Caesar penned Vercingetorix and some 80,000 men in Alesia behind eleven miles of ditches, ramparts and towers, then built a second ring facing out. A relieving army said to be a quarter of a million strong came, and for days the Gauls attacked both lines at once, until Caesar's cavalry came round behind them. Vercingetorix surrendered, and Gaul's resistance was broken.");
alesia.art = { src: "/art/lionel-royer-vercingetorix-throwing-down-his-weapons-at-the-feet-of-julius-caesar-960.jpg", title: "Vercingetorix Throws Down His Arms at the Feet of Julius Caesar", artist: "Lionel Royer", date: "1899", page: C + "Lionel_Royer_-_Vercingetorix_Throwing_down_His_Weapons_at_the_feet_of_Julius_Caesar.jpg" };
export const uxellodunum = planned("uxellodunum", "Siege of Uxellodunum", "51 BC", GAL,
  "The last holdouts of the revolt shut themselves up in the cliff-top town of Uxellodunum, with a great store of grain. Caesar cut them off from the river with archers and slingers, then tunnelled to their spring and drained it; they surrendered thinking the gods had dried it, and he cut off the hands of every man who had borne arms.");

// Arthurian Britain (Once and Future King): the years are the chronicles' (the Anglo-Saxon Chronicle, the Annales
// Cambriae, Gildas and Bede), and the Arthurian battles may be legend
const ART = "arthurian-britain";

export const alleluia = planned("alleluia", "The Alleluia Victory", "c. 429", ART,
  "Bishop Germanus of Auxerre, come to Britain to fight heresy, led a British army against a raid of Picts and Saxons. He hid it in a valley and had his men shout Alleluia three times as the raiders came on; the echo from the hills made them think a great host was upon them, and they fled without a blow, many drowning in a river.");
export const aylesford = planned("aylesford", "Aylesford", "455", ART,
  "Hengist and Horsa, brought over by Vortigern to fight the Picts, turned on him and fought the Britons at Aegelesthrep on the Medway, by the chronicle's account. Horsa was killed, and Hengist took the kingdom of Kent with his son Aesc.");
export const crayford = planned("crayford", "Crayford", "456", ART,
  "At Crecganford, the chronicle says, Hengist and Aesc killed 4,000 Britons, who abandoned Kent and fled to London in great fear.");
export const pevensey = planned("pevensey", "Andredes ceaster", "491", ART,
  "Aelle of the South Saxons and his son Cissa besieged the Britons in the old Saxon Shore fort of Anderitum at Pevensey and killed every one of them, the chronicle says, so that not a single Briton was left.");
export const badon = planned("badon", "Mount Badon", "c. 500", ART,
  "The Britons' great victory, fought in the year he was born, Gildas says, and the Saxons held off ever since. He names no general; later writers make it the last of Arthur's twelve battles, in which he carried the cross of Christ on his shoulders, says the Annales Cambriae, and killed 960 men in a single charge, says the Historia Brittonum. No one knows where it was.");
export const charford = planned("charford", "Cerdicesford", "519", ART,
  "Cerdic and Cynric, the founders of the West Saxons, beat the Britons at Cerdicesford, said to be Charford on the Avon, and from that day, the chronicle says, ruled the kingdom of the West Saxons.");
export const camlann = planned("camlann", "Camlann", "537", ART,
  "The strife of Camlann, in which Arthur and Medraut fell, says the Annales Cambriae, in a single line. The later romances make Mordred his traitor nephew, who seized the kingdom and the queen while Arthur was overseas, and their last battle the end of the Round Table.");
camlann.art = { src: "/art/battle-between-king-arthur-and-sir-mordred-by-william-hatherell-960.jpg", title: "The Battle Between King Arthur and Sir Mordred", artist: "William Hatherell", page: C + "Battle_Between_King_Arthur_and_Sir_Mordred_by_William_Hatherell.jpg" };

// The Wars of the Roses (The Wars of the Roses)
const WOR = "wars-of-the-roses";

export const wakefield = planned("wakefield", "Wakefield", "29 December 1460", WOR,
  "York, recognised as Henry's heir, went north against the Lancastrians gathering in Yorkshire and kept Christmas at Wakefield. Later accounts have him come out of Sandal Castle to fight a much larger army for reasons no one can explain; the earliest say he and his men were ambushed, probably as they left Wakefield for York. York was killed, his son Rutland cut down by Lord Clifford, and Salisbury beheaded at Pontefract. York's head was set on Micklegate Bar in a paper crown.");
export const losecoatField = planned("losecoat-field", "Losecoat Field", "12 March 1470", WOR,
  "Sir Robert Welles's Lincolnshire rising, stirred up by Warwick and Clarence, was broken in moments by Edward's guns at Empingham. The rebels threw away their coats in the rout to hide whose livery they wore, it is said, and evidence of Warwick's part in it was found on the field, sending him and Clarence into exile in France.");

// The British Civil Wars, from To Kill a King
const BCW = "british-civil-wars";

export const newburn = planned("newburn", "Newburn", "28 August 1640", BCW,
  "In the second Bishops' War Alexander Leslie's Covenanters marched into England and came to the Tyne at Newburn, where Lord Conway held the fords with a few thousand of the king's ill-paid levies. Scots guns on the high ground north of the river drove the English from their breastworks, the Scots crossed the ford at low tide, and Conway's army fell back past Newcastle, which the Scots occupied. Charles had to call the parliament that would make war on him.");

export const powickBridge = planned("powick-bridge", "Powick Bridge", "23 September 1642", BCW,
  "The first real fight of the war, a month before Edgehill: Parliamentarian horse under Colonel John Brown, crossing the Teme to cut off a convoy of silver bound for the king, ran into Prince Rupert's troopers resting in a field by Powick Bridge. Rupert charged before either side was ready and drove them back across the bridge in a rout, which made his name.");

export const edgehill = planned("edgehill", "Edgehill", "23 October 1642", BCW,
  "The first pitched battle of the war, fought below the Edgehill escarpment as Essex caught the king's army marching on London. Rupert's cavalry swept away the Parliamentarian horse on both wings and rode on to plunder the baggage, while in the centre Balfour's and Stapleton's horse broke into the Royalist foot, the Earl of Lindsey was mortally wounded and the royal standard was taken and retaken. Night ended a drawn fight, and the king's road to London stayed open.");
edgehill.art = {
  "src": "/art/landseer-eve-of-edgehill-960.jpg",
  "title": "The Eve of the Battle of Edge Hill, 1642",
  "artist": "Charles Landseer",
  "date": "1845",
  "page": "https://commons.wikimedia.org/wiki/File:Charles_Landseer_-_The_Eve_of_the_Battle_of_Edge_Hill,_1642_-_Google_Art_Project.jpg"
};

export const braddockDown = planned("braddock-down", "Braddock Down", "19 January 1643", BCW,
  "Sir Ralph Hopton's Cornish army met the Scots professional Ruthven near Liskeard. After two hours of long-range musketry Hopton unmasked his two hidden light guns and sent Sir Bevil Grenville's Cornish foot charging across the down; Ruthven's newly raised men fired one volley and fled.");

export const hoptonHeath = planned("hopton-heath", "Hopton Heath", "19 March 1643", BCW,
  "Sir John Gell and Sir William Brereton, joining forces to take Stafford, were attacked on the heath outside it by the Earl of Northampton's horse. The Royalist charges took Gell's heavy gun, 'Roaring Meg', and broke his horse, but Northampton was unhorsed and killed when he refused to surrender, and his men drew off in the dark, leaving a drawn fight.");

export const stratton = planned("stratton", "Stratton", "16 May 1643", BCW,
  "The Earl of Stamford's army, twice the size of Hopton's, camped on the hill above Stratton. Hopton's Cornish foot came at it in four columns up the steep slopes and fought for hours, running short of powder; a charge of pikes under Major-General Chudleigh knocked Grenville over, but Sir John Berkeley's musketeers drove it back up the hill, Chudleigh was taken, and Stamford's army fled, leaving 1,700 prisoners.");

export const chalgroveField = planned("chalgrove-field", "Chalgrove Field", "18 June 1643", BCW,
  "Rupert raided out of Oxford through the Parliamentarian quarters to take a pay convoy, missed it, and turned at bay on Chalgrove Field against the horse that had followed him. His troopers charged through the hedge and scattered them. John Hampden, one of the five members Charles had tried to arrest, was shot in the shoulder and died six days later.");

export const adwaltonMoor = planned("adwalton-moor", "Adwalton Moor", "30 June 1643", BCW,
  "Lord Fairfax and his son Sir Thomas, outnumbered and short of everything, marched out of Bradford to attack the Earl of Newcastle's army on the moor. Their musketeers held the enclosures and threw back the Royalist horse, until a counter-charge of Royalist pikemen drove back their left, the Royalist horse came round its flank, and the whole line gave way. Yorkshire, Hull apart, was the king's.");

export const lansdown = planned("lansdown", "Lansdown", "5 July 1643", BCW,
  "Sir William Waller held the top of Lansdown Hill above Bath behind breastworks, against his old friend Hopton. The Cornish foot went up the steep slope under fire, Sir Bevil Grenville leading his pikemen, and took the crest, where Grenville was killed; Waller drew back behind a wall and slipped away in the night. The next day an ammunition cart blew up beside Hopton and blinded him for a time.");

export const roundwayDown = planned("roundway-down", "Roundway Down", "13 July 1643", BCW,
  "Waller had shut Hopton's foot up in Devizes, when Lord Wilmot came from Oxford with the horse alone. Waller turned to meet him on the down; Wilmot's and Byron's brigades charged and routed Haselrig's armoured cuirassiers, the 'Lobsters', and Waller's horse, driving many over a steep drop at the edge of the down, and Hopton's men came out of the town to finish off the foot. The Parliamentarians called it 'Runaway Down'.");

export const bristol1643 = planned("bristol-1643", "Storming of Bristol", "23\u201326 July 1643", BCW,
  "Prince Rupert and his brother Maurice stormed England's second city. The Cornish lost many men and their best officers attacking the walls in the south, but on the west side Colonel Wentworth's brigade and Washington's dragoons broke through the wall between the forts, and Nathaniel Fiennes surrendered the city with its guns and the ships in its harbour.");

export const gloucester1643 = planned("gloucester-1643", "Siege of Gloucester", "10 August \u2013 5 September 1643", BCW,
  "After Bristol, Charles laid siege to Gloucester himself, the last Parliamentarian town on the Severn. Edward Massey's garrison of 1,500 held out for a month against bombardment and mining, until the Earl of Essex marched across England with the London trained bands and the king drew off before him.");

export const newbury1643 = planned("newbury-1643", "First Newbury", "20 September 1643", BCW,
  "Coming back from Gloucester, Essex found the king's army across his road at Newbury. All day the Royalist horse charged the London trained bands on the open common in the south, and Byron's men fought for Round Hill in the north, where Lord Falkland rode to his death through a gap in a hedge; Essex's foot held their ground. Short of powder, the king withdrew in the night and Essex marched on to London.");
newbury1643.art = {
  "src": "/art/death-of-falkland-at-newbury-960.jpg",
  "title": "The Death of Falkland at Newbury, 1643",
  "artist": "unknown engraver",
  "date": "c. 1873",
  "page": "https://commons.wikimedia.org/wiki/File:Death_of_Falkland_at_Newbury,_1643.jpg"
};

export const winceby = planned("winceby", "Winceby", "11 October 1643", BCW,
  "A fight of horsemen in Lincolnshire: the Eastern Association's cavalry under Cromwell and Sir Thomas Fairfax met the Royalist horse trying to relieve Bolingbroke Castle. Cromwell's horse was shot under him in the first charge, but Fairfax took the Royalists in the flank and they broke and fled; at Horncastle, at a place still called Slash Hollow, many were cut down.");

export const nantwich = planned("nantwich", "Nantwich", "25 January 1644", BCW,
  "Lord Byron was besieging Nantwich with regiments brought back from Ireland, when Sir Thomas Fairfax came over the Pennines to relieve it. A thaw had flooded the Weaver and split Byron's army in two; Fairfax attacked while the halves were apart, the garrison came out to join him, and most of Byron's foot surrendered, among them a young officer called George Monck.");

export const cheriton = planned("cheriton", "Cheriton", "29 March 1644", BCW,
  "Waller and Haselrig against Hopton and the Earl of Forth in the Hampshire downs. The Royalists had won the opening fight in Cheriton Wood, until a young colonel, Sir Henry Bard, charged without orders and his regiment was cut off and destroyed; the Royalist horse were then sent in piecemeal down a lane and beaten, and Hopton and Forth drew off to Basing. It ended the king's hopes in the south-east.");

export const cropredyBridge = planned("cropredy-bridge", "Cropredy Bridge", "29 June 1644", BCW,
  "The king's and Waller's armies marched up either side of the Cherwell, and when a gap opened in the Royalist column Waller pushed across Cropredy Bridge and the ford below to cut off its rear. The Earl of Cleveland's and the Earl of Northampton's horse turned and charged, and drove him back over the river, taking eleven of his guns. Waller's army fell apart from desertion soon after.");

export const marstonMoor = planned("marston-moor", "Marston Moor", "2 July 1644", BCW,
  "The largest battle ever fought in Britain: Prince Rupert came to relieve York, and the armies of the Scots, Parliament's Eastern Association and the Fairfaxes turned on his and the Marquess of Newcastle's west of the city. They attacked in a thunderstorm on a summer evening when Rupert thought the fighting done for the day. Goring broke the allied right and the generals fled the field, but on the left Cromwell's horse and David Leslie's Scots beat Rupert's and swung round behind the Royalist army. Newcastle's Whitecoats died where they stood, and the north was lost to the king.");
marstonMoor.art = {
  "src": "/art/cooper-marston-moor-960.jpg",
  "title": "Marston Moor",
  "artist": "Abraham Cooper",
  "date": "1819",
  "page": "https://commons.wikimedia.org/wiki/File:Abraham_Cooper_(1787-1868)_-_Marston_Moor_-_PRSMG_,_P909_-_Harris_Museum.jpg"
};

export const lostwithiel = planned("lostwithiel", "Lostwithiel", "21 August \u2013 2 September 1644", BCW,
  "The Earl of Essex marched into Cornwall to cut it off from the king, who followed with his army and penned him in the valley of the Fowey round Lostwithiel. Essex's horse broke out through the Royalist lines at night; Essex himself escaped by boat from Fowey; and Skippon, left with the foot, surrendered with its guns and arms on 2 September, his men allowed to march away.");

export const tippermuir = planned("tippermuir", "Tippermuir", "1 September 1644", BCW,
  "The first of Montrose's victories in Scotland: with Alasdair Mac Colla's Irish and a few hundred Highlanders, and barely one horse to his name, he met Lord Elcho's Covenanter levies on the plain outside Perth. The Irish fired one volley and charged, the levies broke at once, and Perth opened its gates.");

export const aberdeen1644 = planned("aberdeen-1644", "Aberdeen", "13 September 1644", BCW,
  "Montrose came north to Aberdeen and summoned it to surrender; the town refused, and his drummer was shot dead by a Covenanter trooper on the way back. Lord Burleigh's army, drawn up outside the town, was beaten after a hard fight, and Montrose's men were let loose on the town for days of killing and plunder that turned the north-east against him.");

export const newbury1644 = planned("newbury-1644", "Second Newbury", "27 October 1644", BCW,
  "The armies of Essex, Manchester and Waller, together, caught the king's smaller army round Newbury, and tried to crush it from both sides at once: Waller and Cromwell's horse marched round by night to attack Speen from the west, while Manchester attacked Shaw House in the east. The two attacks never came in together, and the king slipped away in the night, his guns left in Donnington Castle, to come back for them unhindered.");

export const inverlochy = planned("inverlochy", "Inverlochy", "2 February 1645", BCW,
  "After a winter of raiding Campbell lands, Montrose turned back over the snowbound mountains and came down on the Marquess of Argyll's army at Inverlochy Castle, which had thought him far away. Argyll watched from his galley on the loch as the Irish and Highlanders broke his Campbells and their Lowland regiments; Campbell of Auchinbreck was killed with hundreds of his clansmen.");

export const auldearn = planned("auldearn", "Auldearn", "9 May 1645", BCW,
  "Sir John Hurry, with twice Montrose's men, tried to surprise him in the village of Auldearn. Alasdair Mac Colla held the enclosures in front of the village with the royal standard, to draw the whole attack, while Montrose's main force waited in a hollow on his left, then fell on Hurry's flank with the Gordon horse; the Covenanters broke, their regular regiments cut down where they stood.");

export const naseby = planned("naseby", "Naseby", "14 June 1645", BCW,
  "The New Model Army's first great battle. Rupert's horse broke Ireton's wing and chased it off the field, and the king's veteran foot pushed Skippon's back; but Cromwell's horse on the right routed Langdale's Northern Horse, and his reserves turned on the Royalist foot, which surrendered almost to a man. The king lost his infantry, his guns and his correspondence, which Parliament published to show him dealing with the Irish and foreign powers.");

export const alford = planned("alford", "Alford", "2 July 1645", BCW,
  "General Baillie, following Montrose through the north-east, crossed the Don by the ford at Alford to attack him, and was caught with the river behind him. The Gordon horse charged his cavalry and the Irish and Highlanders broke his foot; Montrose won, but Lord Gordon, his ablest ally, was killed in the charge.");

export const langport = planned("langport", "Langport", "10 July 1645", BCW,
  "After Naseby Fairfax marched west to find Goring's army, the king's last in the field, holding a ford over a brook below Langport. The New Model's guns silenced the Royalist ones, Rainsborough's musketeers cleared the Welsh foot from the hedges, and Fairfax's horse charged up the narrow lane through the ford and broke Goring's at the top; Goring's army broke and fled through the burning town.");

export const kilsyth = planned("kilsyth", "Kilsyth", "15 August 1645", BCW,
  "Montrose's greatest victory. Baillie, overruled by the Covenanter committee with his army, marched it across Montrose's front to cut off his retreat; the Highlanders went for it without orders, and the Covenanter army was broken in detail and cut down in the pursuit. For a few weeks Montrose held all Scotland for the king.");

export const philiphaugh = planned("philiphaugh", "Philiphaugh", "13 September 1645", BCW,
  "With the Highlanders gone home and Alasdair Mac Colla away in the west, Montrose came to the Borders with a few hundred Irish and some unreliable local horse. David Leslie, back from England with the Covenanters' veteran horse, came on him in the mist by Selkirk; the Borderers fled, and the Irish, surrendering on terms, were massacred with their women and camp followers.");

export const rowtonHeath = planned("rowton-heath", "Rowton Heath", "24 September 1645", BCW,
  "The king brought what horse he had left to relieve Chester. Sydenham Poyntz's Parliamentarian horse, following them, attacked Sir Marmaduke Langdale's on Rowton Heath; after a first check, musketeers sent out from the siege lines helped Poyntz, and Langdale's men broke. Charles watched the rout from the city walls.");

export const stowOnTheWold = planned("stow-on-the-wold", "Stow-on-the-Wold", "21 March 1646", BCW,
  "The last battle of the first war: Lord Astley, bringing 3,000 men from Wales and the Marches to the king at Oxford, was caught on the Cotswolds by Brereton and Morgan. His horse were beaten and his foot surrounded in the town; sitting on a drum, he told his captors they had done their work and might go play, unless they would fall out among themselves.");

export const benburb = planned("benburb", "Benburb", "5 June 1646", BCW,
  "Owen Roe O'Neill's Ulster army of the Irish Confederation met Major-General Robert Monro's Scots near Benburb on the Blackwater. Monro's horse could not break O'Neill's pike and shot, and then the Irish foot advanced and drove the tired Scots back into a loop of the river at push of pike; between 2,000 and 3,000 of them were killed or wounded, for some 300 of the Irish.");

export const dungansHill = planned("dungans-hill", "Dungan's Hill", "8 August 1647", BCW,
  "Thomas Preston's Leinster army of the Irish Confederation, marching on Dublin, was caught by Michael Jones's Parliamentarians near Trim. Preston's horse, trapped in a narrow lane, broke, and his foot, penned in a walled field and in wheat taller than a man, were surrounded and cut down; only the Redshanks, the Highlanders Alasdair Mac Colla had brought to Ireland, charged through and escaped into a bog.");

export const stFagans = planned("st-fagans", "St Fagans", "8 May 1648", BCW,
  "The biggest battle fought in Wales, in the Second Civil War: Parliamentarian officers in South Wales, unpaid and about to be disbanded, declared for the king under Rowland Laugharne. Colonel Horton's smaller force of New Model veterans met them by St Fagans; the Welsh foot fought hard along the hedges, but Horton's horse and dragoons broke them, and some 3,000 were taken.");

export const colchester1648 = planned("colchester-1648", "Siege of Colchester", "12 June \u2013 28 August 1648", BCW,
  "Royalists risen in Kent and Essex, under the Earl of Norwich, Lord Capel and Sir Charles Lucas, were chased into Colchester by Fairfax and besieged there for eleven weeks. Starving, and hearing of Preston, they surrendered at mercy; Lucas and Sir George Lisle were shot in the castle yard.");

export const preston1648 = planned("preston-1648", "Preston", "17\u201319 August 1648", BCW,
  "The Duke of Hamilton led the Engagers' Scots army into England for the king, joining Sir Marmaduke Langdale's English Royalists, and strung it out along the road south through Lancashire. Cromwell came over the Pennines and fell on Langdale's men, unsupported, on Ribbleton Moor outside Preston, then pushed over the Ribble bridge and harried the Scots south, until their foot surrendered at Warrington and Hamilton, with the horse, at Uttoxeter.");
preston1648.art = {
  "src": "/art/cattermole-battle-of-preston-960.jpg",
  "title": "The Battle of Preston and Walton, August 17th 1648",
  "artist": "Charles Cattermole",
  "date": "1877",
  "page": "https://commons.wikimedia.org/wiki/File:Charles_Cattermole_-_The_Battle_of_Preston_and_Walton_August_17th_1648_1877.jpg"
};

export const rathmines = planned("rathmines", "Rathmines", "2 August 1649", BCW,
  "The Marquess of Ormond's Royalist and Confederate coalition was besieging Michael Jones's Parliamentarian garrison in Dublin. As Ormond's men pushed forward to Baggotrath Castle in the night, Jones came out against them at dawn and routed his army; Ormond lost his guns, his baggage and thousands of men, and Cromwell landed at Dublin unopposed two weeks later.");

export const drogheda = planned("drogheda", "Siege of Drogheda", "3\u201311 September 1649", BCW,
  "Cromwell's first blow in Ireland: Sir Arthur Aston's garrison refused his summons, and after his guns had breached the walls the New Model stormed the town at the third attempt. Cromwell ordered that no quarter be given; the garrison, Aston and the town's Catholic clergy were killed, and many of its people with them.");

export const carbisdale = planned("carbisdale", "Carbisdale", "27 April 1650", BCW,
  "Montrose came back from exile to raise Scotland for Charles II, landing in Orkney with foreign mercenaries and Orcadian levies. At Carbisdale, waiting for the clans that never came, he was ambushed by Colonel Strachan's horse; his levies fled, many drowned in the Kyle of Sutherland, and he was betrayed days later and hanged in Edinburgh.");

export const dunbar1650 = planned("dunbar-1650", "Dunbar", "3 September 1650", BCW,
  "Cromwell's army, sick, outmanoeuvred and penned against the sea at Dunbar by David Leslie's Scots on Doon Hill, seemed lost. But when the Scots came down to the narrow ground by the Brock Burn, Cromwell attacked their right before dawn, rolled up their line against the burn and broke the whole army in an hour; thousands of prisoners were marched south, many to die.");
dunbar1650.art = {
  "src": "/art/gow-cromwell-at-dunbar-960.jpg",
  "title": "Cromwell at Dunbar",
  "artist": "Andrew Carrick Gow",
  "date": "1886",
  "page": "https://commons.wikimedia.org/wiki/File:Cromwell_at_Dunbar_Andrew_Carrick_Gow.jpg"
};

export const inverkeithing = planned("inverkeithing", "Inverkeithing", "20 July 1651", BCW,
  "Cromwell's army sent Lambert across the Forth to land in Fife, behind the Scots army at Stirling. At Inverkeithing he met a Scots force under Holborne and Brown, broke its horse and destroyed its foot, the Highlanders of Maclean of Duart dying around their chief. Cromwell marched north on Perth, and Charles II and the Scots went south into England.");

export const worcester1651 = planned("worcester-1651", "Worcester", "3 September 1651", BCW,
  "Charles II marched the Scots army into England hoping for a Royalist rising that never came, and was caught at Worcester by Cromwell with twice his men. Fleetwood forced the crossing of the Teme while Cromwell bridged the Severn; Charles led a sally from the city against the Parliamentarian east, which was beaten back, and the battle ended in the streets. The king escaped, hiding in an oak tree on his way into exile, and the wars were over.");
worcester1651.art = {
  "src": "/art/cromwell-at-worcester-english-school-960.jpg",
  "title": "Oliver Cromwell at the Battle of Worcester",
  "artist": "English School",
  "date": "17th century",
  "page": "https://commons.wikimedia.org/wiki/File:Oliver_Cromwell_Battle_of_Worcester.jpg"
};
