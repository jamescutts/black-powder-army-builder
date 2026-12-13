"""
Writes the Great Northern War's battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
whose armies are still to come. The Last Argument of Kings has lists for Charles XII's Swedes and Peter the Great's
Russians, but no orders of battle for these fights; each side's army is a card to come until we write them.

Dates are New Style (Gregorian), as Wikipedia gives them first; commanders, strengths and results are from each
battle's Wikipedia infobox (strengths.ts and results.ts). Summaries are our own words.

    python3 scripts/forces/great_northern_war.py
"""

import time

from jacobite import C, write  # also puts scripts/lists on the path
from jacobite import art as _art
from awi_portraits import PUBLIC, fetch, local_name, portrait  # noqa: E402

CAMPAIGN = "great-northern-war"
SWEDEN, RUSSIA, SAXONY, DENMARK, PRUSSIA = ("/flags/sweden.svg", "/flags/russia.svg", "/flags/saxony.svg",
                                            "/flags/denmark.svg", "/flags/prussia.png")

# Public-domain portraits from Wikimedia Commons, served from public/portraits at 250px. The Duke de Croÿ has none:
# Commons' only picture of him is of his embalmed body
PORTRAIT_FILES = {
    "Charles XII": ("Copy Charles XII - Nationalmuseum - 17886.png", "Charles XII, King of Sweden",
                    "workshop of Hyacinthe Rigaud", "1715", "50% 18%"),
    "Peter the Great": ("Inconnu d'après J.-M. Nattier, Portrait de Pierre Ier (musée de l’Ermitage).jpg",
                        "Peter I, Tsar of Russia", "after Jean-Marc Nattier", "1717", "50% 16%"),
    "Augustus II": ("Louis de Silvestre-August II.jpg", "Augustus II, Elector of Saxony and King of Poland",
                    "Louis de Silvestre", None, "50% 14%"),
    "Boris Sheremetev": ("Boris Sheremetyev by I.Argunov (1768, Kuskovo).jpg", "Field Marshal Boris Sheremetev",
                         "Ivan Argunov", "1768", "50% 18%"),
    "Adam Ludwig Lewenhaupt": ("Adam Ludvig Lewenhaupt 2.jpg", "Adam Ludwig Lewenhaupt", "David von Krafft", None,
                               "50% 16%"),
    "Carl Gustaf Rehnskiöld": ("Carl Gustaf Rehnskiöld.PNG", "Field Marshal Carl Gustaf Rehnskiöld", "unknown", None,
                               "50% 20%"),
    "Arvid Axel Mardefelt": ("Arvid Axel Mardefelt.jpg", "Arvid Axel Mardefelt", "unknown", "1847", "50% 20%"),
    "Alexander Menshikov": ("A. Menshikov (Kuskovo).jpg", "Prince Alexander Menshikov", "unknown", None, "50% 18%"),
    "Magnus Stenbock": ("Magnus Stenbock, 1665-1717.jpg", "Magnus Stenbock", "Georg Engelhard Schröder", None,
                        "50% 16%"),
    "Frederick IV": ("Ukendt kunstner - Portræt af Frederik IV.png", "Frederick IV, King of Denmark and Norway",
                     "unknown", "c. 1700", "50% 16%"),
    "Carl Gustaf Armfeldt": ("Carl Gustaf Armfeldt.jpg", "Carl Gustaf Armfeldt", "David von Krafft", None, "50% 18%"),
    "Leopold of Anhalt-Dessau": ("Leopold I, Prince of Anhalt-Dessau.jpeg", "Leopold I, Prince of Anhalt-Dessau",
                                 "Georg Lisiewski", None, "50% 20%"),
    "Michał Wiśniowiecki": ("Michał Servacy Višniaviecki. Міхал Сэрвацы Вішнявецкі (G. Busch, 1730).jpg",
                            "Michał Serwacy Wiśniowiecki, Grand Hetman of Lithuania", "Georg Paul Busch", "1730",
                            "50% 16%"),
}
PORTRAITS = {name: portrait(file, title, artist, date, focus)
             for name, (file, title, artist, date, focus) in PORTRAIT_FILES.items()}


def art(src, title, artist, date, page, **kw):
    return {k: v for k, v in _art(src, title, artist, date, page, **kw).items() if v is not None}


def army(side, name, summary, flag):
    """A side's army: a card to come, until its force is written"""
    return {"side": side, "name": name, "summary": summary, "flag": flag}


def battle(bid, name, date, wiki, picture, sides, summary, armies):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": picture,
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items()},
            "summary": summary,
            "sources": [{"label": f"{wiki} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")}],
            "forces": [], "toCome": armies}


SW, RU = "Swedish", "Russian"


def battles():
    return [
        battle("narva", "Narva", "30 November 1700", "Battle of Narva (1700)",
               art("/art/narva-1700-stawert-960.jpg", "Narva 1700", "Daniel Stawert", "before 1713",
                   C + "Narva_1700.png"),
               {SW: "Charles XII", RU: "Duke de Croÿ"},
               "Peter the Great opened the war by laying siege to Narva, the Swedish fortress on the Ingrian border. The "
               "eighteen-year-old Charles XII, having knocked Denmark out of the war that summer, landed at Pernau and "
               "marched to its relief with some 10,500 men. The Russians, three times as many, waited behind a long "
               "line of entrenchments; Peter had left the day before, giving command to the Duke de Croÿ. Charles "
               "attacked at once in the afternoon, a blizzard blowing into the Russians' faces. Two Swedish columns "
               "broke through, the Russian line split, and a bridge over the Narva collapsed under the fugitives; "
               "Croÿ and most of the generals surrendered with all the guns. Charles turned south against Augustus of "
               "Saxony, and Peter set about building a new army.",
               [army(SW, "Charles XII's relief army", "Some 10,500 Swedes, with 37 guns, who marched from Pernau "
                     "through the autumn mud, and the 1,800 men of the Narva garrison.", SWEDEN),
                army(RU, "Peter the Great's besieging army", "33,000 to 37,000 Russians, with 195 guns, the old "
                     "army of streltsy and new regiments alike, strung out along their siege lines.", RUSSIA)]),
        battle("duna", "The Düna", "19 July 1701", "Crossing of the Düna",
               art("/art/battle-of-duna-1701-stawert-960.jpg", "The Battle of the Düna, 1701", "Daniel Stawert", "1707",
                   C + "Battle_of_D%C3%BCna,_1701.png"),
               {SW: "Charles XII", "Saxon": "Adam Heinrich von Steinau"},
               "In the summer of 1701 Charles XII marched from Dorpat to drive Augustus's Saxons from Livonia. They "
               "held the far bank of the Düna above Riga. Charles crossed in boats under a screen of smoke from burning "
               "straw, his men landing and forming on the beach while the Saxons came at them; the Swedish foot beat "
               "off the counter-attacks, and Steinau's Saxons, Courlanders and Russians broke and fell back. Livonia "
               "was free, and Charles marched on into Courland and Poland.",
               [army(SW, "Charles XII's army", "14,000 Swedes, of whom some 7,000 got across the river and fought.",
                     SWEDEN),
                army("Saxon", "Steinau's Saxons and allies", "20,000 to 29,000 Saxons, Courlanders and Russians under "
                     "Field Marshal Steinau, about 13,000 of them engaged.", SAXONY)]),
        battle("erastfer", "Erastfer", "9 January 1702", "Battle of Erastfer",
               art("/art/mitrofan-grekov-erastfer-960.jpg", "The Battle of Erastfer", "Mitrofan Grekov", "1914",
                   C + "Mitrophan_Grekov_06.jpg"),
               {SW: "Wolmar Anton von Schlippenbach", RU: "Boris Sheremetev"},
               "With Charles XII gone south into Poland, Schlippenbach was left to hold Livonia with a few thousand "
               "men. Sheremetev came over the frozen border with 13,000 regulars and 6,000 irregulars and caught "
               "him at Erastfer after New Year. The Swedes fought for several hours, but were outnumbered more than "
               "four to one and lost a thousand men and all their guns: Russia's first victory of the war.",
               [army(SW, "Schlippenbach's Livonian corps", "About 3,470 Swedes, with 6 guns, though perhaps only "
                     "2,200 to 2,470 were in the ranks that day.", SWEDEN),
                army(RU, "Sheremetev's army", "Some 18,000 Russians, regulars and Cossacks, with 20 or 30 guns.",
                     RUSSIA)]),
        battle("kliszow", "Kliszów", "19 July 1702", "Battle of Kliszów",
               art("/art/battle-of-kliszow-litheim-960.jpg", "The Battle of Kliszów", "Johan Litheim", "1703",
                   C + "Battle_of_Klisz%C3%B3w.png"),
               {SW: "Charles XII", "Saxon": "Augustus II"},
               "Having taken Warsaw, Charles XII followed Augustus the Strong towards Kraków and found his Saxon army, "
               "twice the size of his own, in a strong position behind marshes at Kliszów, with the Polish Crown Army "
               "arriving to join it. The Swedes beat off the Polish and Saxon cavalry on both wings; the Poles left "
               "the field, and the Swedish foot and horse broke the Saxon line. The Duke of Holstein-Gottorp, "
               "Charles's brother-in-law, was killed leading the Swedish left. Augustus lost his camp and his guns, "
               "and Charles was free to put a king of his own on the Polish throne.",
               [army(SW, "Charles XII's army", "12,000 Swedes, with only 4 guns.", SWEDEN),
                army("Saxon", "Augustus's Saxons and Poles", "23,300 men, 16,500 Saxons and 6,800 of the Polish Crown "
                     "Army under Lubomirski, with 50 guns.", SAXONY)]),
        battle("hummelshof", "Hummelshof", "29 July 1702", "Battle of Hummelshof",
               art("/art/battle-of-hummelshof-1702-960.jpg", "The Battle of Hummelshof, 1702", "unknown", None,
                   C + "Battle_of_Hummelshof_1702.png"),
               {SW: "Wolmar Anton von Schlippenbach", RU: "Boris Sheremetev"},
               "Sheremetev came back into Livonia in the summer with a larger army and caught Schlippenbach again at "
               "Hummelshof. The Swedish cavalry broke and rode over its own infantry, which was cut to pieces. Both "
               "sides lost heavily, but Schlippenbach's field army was finished, and the Russians laid Livonia waste "
               "almost unopposed.",
               [army(SW, "Schlippenbach's Livonian corps", "6,000 to 8,000 Swedes and Livonians, with 17 guns.",
                     SWEDEN),
                army(RU, "Sheremetev's army", "20,000 to 24,000 Russians, with 24 guns.", RUSSIA)]),
        battle("pultusk-1703", "Pułtusk", "1 May 1703", "Battle of Pułtusk (1703)",
               art("/art/battle-of-pultusk-1703-960.jpg", "The Battle of Pułtusk, 1703", "unknown",
                   "early 18th century", C + "Battle_of_Pultusk_1703_(cropped_-_battle).png"),
               {SW: "Charles XII", "Saxon": "Adam Heinrich von Steinau"},
               "In the spring of 1703 Charles XII struck at Steinau's Saxons gathering at Pułtusk on the Narew. He rode "
               "ahead with his cavalry alone, fell on them before they could form, and drove them through the town "
               "and over the bridge. A cavalry action, horse against horse; Charles went on to besiege Thorn.",
               [army(SW, "Charles XII's horse", "Some 3,000 Swedish cavalry.", SWEDEN),
                army("Saxon", "Steinau's Saxons", "About 3,500 Saxon cavalry.", SAXONY)]),
        battle("jakobstadt", "Jakobstadt", "5 August 1704", "Battle of Jakobstadt",
               art("/art/battle-of-jakobstadt-brotze-960.jpg", "The Battle of Jakobstadt", "Johann Christoph Brotze",
                   None, C + "Battle_of_Jakobstadt.jpg"),
               {SW: "Adam Ludwig Lewenhaupt", "Polish and Russian": "Michał Wiśniowiecki"},
               "While Charles XII campaigned in Poland, Lewenhaupt held Courland. The Lithuanian Grand Hetman "
               "Wiśniowiecki, of Augustus's party, came against him with Lithuanians and a Russian corps at "
               "Jakobstadt on the Düna. Lewenhaupt, with Swedes and Sapieha's Lithuanians, attacked an army three "
               "times his size and routed it.",
               [army(SW, "Lewenhaupt's Swedes and Lithuanians", "5,000 men: 3,000 Swedes and 2,000 of Sapieha's "
                     "Lithuanians.", SWEDEN),
                army("Polish and Russian", "Wiśniowiecki's army", "15,000 men: 10,000 Poles and Lithuanians and "
                     "5,000 Russians.", RUSSIA)]),
        battle("gemauerthof", "Gemauerthof", "26 July 1705", "Battle of Gemauerthof",
               art("/art/murmuizas-kauja-brotze-960.jpg", "The Battle of Gemauerthof, 1705",
                   "Johann Christoph Brotze", None, C + "M%C5%ABrmui%C5%BEas_kauja_(Johans_Kristofs_Broce;_1705).jpg"),
               {SW: "Adam Ludwig Lewenhaupt", RU: "Boris Sheremetev"},
               "Sheremetev marched into Courland to cut Lewenhaupt off from Riga, and met him at Gemauerthof south of "
               "Mitau. The Russian attack fell into disorder when its cavalry stopped to plunder the Swedish baggage; "
               "Lewenhaupt's counter-attack drove Sheremetev, wounded, from the field with his guns lost. But the "
               "victory changed little: the Russians took Courland that autumn.",
               [army(SW, "Lewenhaupt's Courland army", "7,000 to 8,900 Swedes, with 17 regimental guns.", SWEDEN),
                army(RU, "Sheremetev's army", "10,000 to 20,000 Russians, with 16 guns.", RUSSIA)]),
        battle("fraustadt", "Fraustadt", "13 February 1706", "Battle of Fraustadt",
               art("/art/plan-de-la-bataille-de-fraustadt-960.jpg",
                   "Plan de la bataille de Fraustadt entre les troupes de Charles XII de Suède et les Saxons", "unknown",
                   "1706", C + "Plan_de_la_bataille_de_Fraustadt_entre_les_troupes_de_Charles_XII_de_Su%C3%A8de_et_"
                               "les_Saxons_le_13_f%C3%A9vrier_1706_-_btv1b84418571.jpg"),
               {SW: "Carl Gustaf Rehnskiöld", "Saxon": "Johann Matthias von der Schulenburg"},
               "While Charles XII watched the Russians shut up in Grodno, Rehnskiöld with 9,400 men faced Schulenburg's "
               "army of Saxons, Russians and German mercenaries, twice his number, entrenched behind chevaux de frise "
               "at Fraustadt. Rehnskiöld attacked: his cavalry swept away the Saxon horse on both flanks and wheeled in "
               "on the rear of the infantry, a perfect double envelopment. The Russian contingent was almost wiped "
               "out, many killed after they surrendered, and thousands of Saxons were taken; within months Augustus "
               "gave up the Polish crown.",
               [army(SW, "Rehnskiöld's corps", "9,400 Swedes, more than half of them cavalry.", SWEDEN),
                army("Saxon", "Schulenburg's Saxons and Russians", "18,000 to 20,000 Saxons, Germans and Russians, "
                     "with 32 guns.", SAXONY)]),
        battle("kalisz", "Kalisz", "29 October 1706", "Battle of Kalisz",
               art("/art/die-schlacht-bey-kalisch-960.jpg", "Die Schlacht bey Kalisch", "Johann Christian Martini",
                   "1726", C + "Die_Schlacht_bey_Kalisch.jpg"),
               {SW: "Arvid Axel Mardefelt", "Russian and Saxon": "Alexander Menshikov"},
               "Augustus had already signed away the Polish crown in secret at Altranstädt when Menshikov's Russians "
               "brought him to battle against Mardefelt's Swedes and Stanisław's Poles at Kalisz. He could not refuse "
               "without giving himself away. Mardefelt's Polish allies fled, and his Swedes, surrounded by the Russian "
               "dragoons, Cossacks and Kalmyks, surrendered: Sweden's only great defeat in Poland. Augustus soon "
               "went home to Saxony to keep the peace he had made.",
               [army(SW, "Mardefelt's Swedes and Poles", "12,000 to 16,000 men: some 4,000 Swedes and 9,000 to 12,000 "
                     "Poles and Lithuanians of Stanisław's party, with 10 guns.", SWEDEN),
                army("Russian and Saxon", "Menshikov's Russians and Augustus's Saxons", "32,000 to 36,000 men: "
                     "18,000 to 20,000 Russian dragoons, Cossacks and Kalmyks, 5,000 to 6,000 Saxons and 9,000 to "
                     "10,000 Poles, with 17 guns.", RUSSIA)]),
        battle("holowczyn", "Holowczyn", "14 July 1708", "Battle of Holowczyn",
               art("/art/halouchyn-1740-960.jpg", "Charles XII at the Battle of Holowczyn", "unknown", "1740",
                   C + "Ha%C5%82o%C5%AD%C4%8Dyn._%D0%93%D0%B0%D0%BB%D0%BE%D1%9E%D1%87%D1%8B%D0%BD_(1740)_(2).jpg"),
               {SW: "Charles XII", RU: "Boris Sheremetev"},
               "On his march towards Moscow, Charles XII found the Russians strung out along the far bank of the Vabich "
               "at Holowczyn, their divisions separated by marshes and without an overall commander. Before dawn, in "
               "rain and fog, he waded the river and the swamp with his infantry under fire and fell on Repnin's "
               "division before the others could help it; the Russians fell back with heavy loss. It was said to be "
               "Charles's favourite victory, but the Russians had fought far better than at Narva.",
               [army(SW, "Charles XII's army", "12,500 Swedes engaged.", SWEDEN),
                army(RU, "Sheremetev's, Menshikov's and Repnin's divisions", "28,000 to 39,000 Russians along the "
                     "river, most of whom never came into action.", RUSSIA)]),
        battle("malatitze", "Malatitze", "10 September 1708", "Battle of Malatitze",
               art("/art/dobroye-1708-sytin-map-960.jpg", "Map of the Battle of Dobroye, 1708",
                   "Sytin Military Encyclopedia", "1912",
                   C + "%D0%9A%D0%B0%D1%80%D1%82%D0%B0_%E2%84%96_2_%D0%BA_%D1%81%D1%82%D0%B0%D1%82%D1%8C%D0%B5_"
                       "%C2%AB%D0%94%D0%BE%D0%B1%D1%80%D0%BE%D0%B5%C2%BB._%D0%92%D0%BE%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_"
                       "%D1%8D%D0%BD%D1%86%D0%B8%D0%BA%D0%BB%D0%BE%D0%BF%D0%B5%D0%B4%D0%B8%D1%8F_%D0%A1%D1%8B%D1%82%D0%B8"
                       "%D0%BD%D0%B0_(%D0%A1%D0%B0%D0%BD%D0%BA%D1%82-%D0%9F%D0%B5%D1%82%D0%B5%D1%80%D0%B1%D1%83%D1%80%D0%B3,"
                       "_1911-1915).jpg"),
               {SW: "Charles XII", RU: "Peter the Great"},
               "As the Swedes pushed east towards Smolensk, Peter sent Prince Mikhail Golitsyn across the marshes at "
               "dawn against Roos's isolated vanguard at Malatitze, near Dobroye. The Swedes were caught in camp and "
               "fought hard; the Russian cavalry that was to cut Roos off never arrived, and when Charles came up "
               "with reinforcements Golitsyn withdrew. Both sides claimed it; Peter was delighted with how his men had "
               "fought.",
               [army(SW, "Roos's vanguard", "About 6,000 Swedes, reinforced as the fight went on.", SWEDEN),
                army(RU, "Golitsyn's attack", "About 13,000 Russians, foot and dragoons.", RUSSIA)]),
        battle("lesnaya", "Lesnaya", "9 October 1708", "Battle of Lesnaya",
               art("/art/battle-of-lesnaya-larmessin-960.jpg", "The Battle of Lesnaya", "Nicolas Larmessin", "1720s",
                   C + "Battle_of_Lesnaya.png"),
               {SW: "Adam Ludwig Lewenhaupt", RU: "Peter the Great"},
               "Lewenhaupt was bringing reinforcements and a great supply train from Riga to Charles XII, who had "
               "already turned south into Ukraine without him. Peter the Great caught the convoy with a flying corps "
               "at the village of Lesnaya, as it crossed the stream there. The Swedes held the village and its bridge "
               "through a day of fighting while Russian reinforcements came up, then slipped away in the night, "
               "burning and abandoning the wagons. Only half of Lewenhaupt's men reached the king, without the "
               "supplies; Peter called it the mother of Poltava.",
               [army(SW, "Lewenhaupt's convoy", "11,000 to 13,000 Swedes with the train, some 9,000 of them at "
                     "Lesnaya.", SWEDEN),
                army(RU, "Peter's flying corps", "17,000 Russians at Lesnaya, with some 3,000 Cossacks and Kalmyks.",
                     RUSSIA)]),
        battle("poltava", "Poltava", "8 July 1709", "Battle of Poltava",
               art("/art/marten-s-poltava-960.jpg", "The Battle of Poltava", "Pierre-Denis Martin", "1726",
                   C + "Marten%27s_Poltava.jpg"),
               {SW: "Charles XII", RU: "Peter the Great"},
               "After the great frost of 1708–09 the Swedish army was worn down to some 25,000 men, and Charles XII, "
               "wounded in the foot, laid siege to Poltava. Peter brought up an army twice the size of his own and "
               "entrenched it north of the town, behind a line of redoubts across the Swedish approach. The Swedes "
               "attacked before dawn under Rehnskiöld, the king carried in a litter. Some columns lost their way among "
               "the redoubts and were cut off and destroyed; when the depleted Swedish infantry advanced on the Russian "
               "camp it was enveloped and shot to pieces. Rehnskiöld was taken, and the rest of the army surrendered "
               "at Perevolochna three days later. Charles fled to the Ottomans, and Russia was the great power of the "
               "north.",
               [army(SW, "Charles XII's army", "Of some 31,000 men, 16,500 Swedes fought, with only 4 guns; the "
                     "Cossacks of Mazepa stayed back.", SWEDEN),
                army(RU, "Peter the Great's army", "Of 75,000 to 80,000, some 42,660 Russians fought, with 86 "
                     "guns.", RUSSIA)]),
        battle("helsingborg", "Helsingborg", "10 March 1710", "Battle of Helsingborg",
               art("/art/battle-of-helsingborg-print-960.jpg", "The Battle of Helsingborg", "unknown", "1710",
                   C + "Battle_of_Helsingborg_print.jpg"),
               {SW: "Magnus Stenbock", "Danish": "Jørgen Rantzau"},
               "After Poltava Denmark rejoined the war and landed an army in Scania to win back the provinces lost in "
               "1658. Magnus Stenbock gathered 14,000 men, many of them newly raised peasants, and attacked Rantzau's "
               "Danes, as many again, on the heights outside Helsingborg. Despite a rout on his own left the Swedish "
               "cavalry broke the Danish horse, and the Danes were driven back into the town and shipped home: the "
               "last battle of the war on Swedish soil.",
               [army(SW, "Stenbock's army", "14,000 Swedes, many of them newly raised.", SWEDEN),
                army("Danish", "Rantzau's Danes", "14,000 Danes, landed in Scania the autumn before.", DENMARK)]),
        battle("gadebusch", "Gadebusch", "20 December 1712", "Battle of Gadebusch",
               art("/art/magnus-stenbock-vid-gadebusch-960.jpg", "Magnus Stenbock at Gadebusch", "unknown", None,
                   C + "Magnus_Stenbock_vid_Gadebusch.png"),
               {SW: "Magnus Stenbock", "Danish": "Frederick IV"},
               "Stenbock had crossed to Pomerania with a new army to relieve Stralsund. Hearing that the Danes were "
               "marching to join the Saxons, he struck the Danish army at Gadebusch in Mecklenburg before they could "
               "unite; his artillery and attacks broke it as the Saxon horse came up too late. It was Sweden's last "
               "great victory of the war: within months Stenbock's army was trapped at Tönning and surrendered.",
               [army(SW, "Stenbock's army", "12,500 Swedes, 6,500 foot and 6,000 horse, with 20 or 30 guns.",
                     SWEDEN),
                army("Danish", "The Danes and Saxons", "17,000 men: 8,300 Danish foot, 4,900 Danish horse and 3,800 "
                     "Saxon horse, with 14 guns.", DENMARK)]),
        battle("napue", "Napue", "2 March 1714", "Battle of Napue",
               art("/art/slaget-vid-storkyro-skiss-960.jpg", "Sketch of the Battle of Storkyro",
                   "Carl Gustaf Armfeldt", "1714", C + "Slaget_vid_Storkyro_skiss.jpg"),
               {SW: "Carl Gustaf Armfeldt", RU: "Mikhail Golitsyn"},
               "By 1714 the Russians had overrun southern Finland, and Armfeldt made a stand with his Finnish troops "
               "on the frozen river at Napue, in Ostrobothnia. Golitsyn sent part of his army round the Swedish flank "
               "over the snow; the Finnish infantry's attack broke through in front, but the cavalry gave way and "
               "the Russians closed from both sides. Armfeldt's army was destroyed, and Finland lay under Russian "
               "occupation for the rest of the war, the Great Wrath.",
               [army(SW, "Armfeldt's Finnish army", "4,500 to 5,700 men in the battle, almost all Finns.", SWEDEN),
                army(RU, "Golitsyn's army", "9,000 to 10,000 Russians, with 12 guns.", RUSSIA)]),
        battle("stresow", "Stresow", "16 November 1715", "Battle of Stresow",
               art("/art/hellqvist-karl-xii-pa-rugen-960.jpg", "Karl XII på Rügen", "Carl Gustaf Hellqvist", None,
                   C + "Carl_Gustaf_Hellqvist,_Karl_XII_i_R%C3%BCgen.jpg"),
               {SW: "Charles XII", "Prussian": "Leopold of Anhalt-Dessau"},
               "Back from his exile in Turkey, Charles XII was defending Stralsund against Prussians, Danes and Saxons. "
               "When they landed on Rügen at Groß Stresow, he led some 2,000 men against their entrenched camp in the "
               "night, five against one. The Swedes got past the chevaux de frise, but were driven back with heavy "
               "loss, and Charles was wounded in the chest. Rügen was lost, and Stralsund fell a month later.",
               [army(SW, "Charles XII's Rügen garrison", "About 2,000 Swedes, with 8 guns.", SWEDEN),
                army("Prussian", "Leopold of Anhalt-Dessau's landing force", "11,500 Prussians, Danes and Saxons, "
                     "with 26 guns.", PRUSSIA)]),
    ]


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in PORTRAIT_FILES.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in battles():
        write(b)
