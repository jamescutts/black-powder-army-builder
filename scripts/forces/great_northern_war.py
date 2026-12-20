"""
Writes the Great Northern War's battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
and the armies that fought them on The Last Argument of Kings' points-free lists for Charles XII's Swedes and Peter the
Great's Russians (scripts/lists/last_argument_of_kings.py). The book has no orders of battle for these fights, so the
forces come from Wikipedia's; a side whose force isn't written yet is a card to come.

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


# ─── The lists, and how a force is put together ───────────────────────────────────────────────────────────────

class S:
    """The Swedish Army (swedish-1700)"""
    nation, brigade, cinc = "swedish-1700", "lks-brigade", "lks-cinc"
    guards, infantry, garrison = "lks-guards", "lks-infantry", "lks-garrison"
    horse, dragoons, artillery = "lks-horse", "lks-dragoons", "lks-artillery"


class R:
    """The Russian Army (russian-1700)"""
    nation, brigade, cinc = "russian-1700", "lkr-brigade", "lkr-cinc"
    guards, infantry, garrison = "lkr-guards", "lkr-infantry", "lkr-garrison"
    horse_guards, dragoons, cossacks, artillery = "lkr-horse-guards", "lkr-dragoons", "lkr-cossacks", "lkr-artillery"


class A:
    """The Austrian Army (austrian-1700), standing in for the Saxons, Poles and Danes, who have no list"""
    nation, brigade, cinc = "austrian-1700", "lka-brigade", "lka-cinc"
    grenadiers, infantry, light = "lka-grenadiers", "lka-infantry", "lka-light-infantry"
    cuirassiers, dragoons, hussars, artillery = "lka-cuirassiers", "lka-dragoons", "lka-hussars", "lka-artillery"


RATED = {9: "Excellent Commander (Staff Rating 9)", 8: "Average Commander (Staff Rating 8)",
         7: "Poor Commander (Staff Rating 7)", 6: "Idiot Commander (Staff Rating 6)"}
CHARLES = "King Charles XII (Staff Rating 9, 1700-1718 only)"
PETER = "Peter the Great (Staff Rating 9, 1700-1730 only)"

NOTES = [
    "The Last Argument of Kings has no scenario lists for this war. The force is built from Wikipedia's order of "
    "battle, one unit to each battalion, or each regiment of horse or dragoons: a Swedish regiment of eight squadrons "
    "and a Russian one of five were each some 600 men, as strong as a battalion.",
    "Staff Ratings are ours: 8, or 7 for a commander who was beaten or let his men down, and the book's own for its "
    "famous generals.",
]
SWEDISH_TROOPS = ("The Life Guards are Swedish Guards, the regiments of the line Swedish Infantry; the cavalry "
                  "regiments are Swedish Horse and the dragoons Swedish Dragoons.")
RUSSIAN_TROOPS = ("The Preobrazhensky and Semyonovsky regiments are Russian Guards, the other foot Russian Infantry, "
                  "who may take the list's Pike upgrade; the horse grenadiers and the General's Squadron are Horse "
                  "Guards, as the list allows.")
STAND_IN = ("The Last Argument of Kings has no list for this army. It is built on the Austrian list, the nearest "
            "to a German army of the 1700s: its regular foot, cuirassiers and dragoons, Hussars for Polish and "
            "Wallachian horse, and the Reichsarmee's Untested upgrade for raw troops.")
RUSSIAN_SIX = ("The list wants a Staff Rating 7 and a 6 among the Russian commanders, and no more than two 8s: the "
               "ratings here are for how each did, so a force may break that rule.")


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


def rating(r):
    return r if isinstance(r, str) else RATED[r]


def bde(L, name, commander, r, units):
    c = {"variant": rating(r)}
    if commander:
        c["name"] = commander
    return {"type": L.brigade, "name": name, "commander": c, "units": units}


def general(L, name, r):
    d = {"unit": L.cinc, "variant": rating(r)}
    if name:
        d["name"] = name
    return [d]


def force(fid, L, name, side, summary, command, brigades, troops, notes=(), missing=(), flag=None):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*NOTES, troops, *([RUSSIAN_SIX] if L is R else []), *notes]}
    if (who := command[0].get("name")) in PORTRAITS:
        d["portrait"] = PORTRAITS[who]
    if flag:
        d["flag"] = flag
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


WIKIPEDIAS = {"en": "Wikipedia", "sv": "Swedish Wikipedia", "ru": "Russian Wikipedia", "fi": "Finnish Wikipedia",
              "de": "German Wikipedia", "et": "Estonian Wikipedia",
              "pl": "Polish Wikipedia"}


def wiki_source(title, lang="en"):
    return {"label": f"{title} ({WIKIPEDIAS[lang]})", "url": f"https://{lang}.wikipedia.org/wiki/" + title.replace(" ", "_")}


def battle(bid, name, date, wiki, picture, sides, summary, armies):
    """A battle's page: its written forces, and a card to come for each side that has none yet"""
    forces, more = FORCES[bid]() if bid in FORCES else ([], [])
    written = {f["side"] for f in forces}
    to_come = [a for a in armies if a["side"] not in written]
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": picture,
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items()},
            "summary": summary,
            "sources": [wiki_source(wiki), *more],
            "forces": forces, **({"toCome": to_come} if to_come else {})}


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
               art("/art/battle-of-kliszow-1702-960.jpg", "The Battle of Kliszów", "unknown", "18th century",
                   C + "Battle_of_Kliszow_1702.JPG"),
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
        battle("saladen", "Saladen", "29 March 1703", "Battle of Saločiai (1703)",
               art("/art/battle-of-saladen-1703-960.jpg", "The Battle of Saladen", "unknown", "1704",
                   C + "Battle_of_Bir%C5%BEai_in_1703.PNG", focus="50% 45%"),
               {SW: "Adam Ludwig Lewenhaupt", "Polish and Russian": "Grzegorz Antoni Ogiński"},
               "Colonel Lewenhaupt, sent from Courland with a small column to drive Augustus's Lithuanians from the "
               "border, found Ogiński's Lithuanians and Korsak's Russians, five times his number, in a fortified "
               "wagon camp on a hill at Saladen. At dawn, with wet snow in the allies' faces, his foot crossed the "
               "field, stormed the guns with the bayonet and broke into the wagons. The allied horse on the wings "
               "barely stirred, and the army fell back on Birże, leaving its guns and over a thousand colours and "
               "pennons. Lewenhaupt was made a major general for it.",
               [army(SW, "Lewenhaupt's column", "1,100 to 1,500 men: some 1,300 Swedes and 200 of Sapieha's "
                     "Lithuanians, with 10 guns.", SWEDEN),
                army("Polish and Russian", "Ogiński's Lithuanians and Korsak's Russians", "6,000 to 7,500 men, "
                     "with 11 guns.", RUSSIA)]),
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
        battle("poniec", "Poniec", "7 November 1704", "Battle of Poniec",
               art("/art/rawicz-1705-swedish-cavalry-960.jpg", "Swedish cavalry at Rawicz, where the army wintered "
                   "after Poniec", "unknown", "early 18th century", C + "Rawicz_in_1705_(cropped).png"),
               {SW: "Charles XII", "Saxon": "Johann Matthias von der Schulenburg"},
               "In the autumn of 1704 Schulenburg tried to bring Augustus's Saxon foot home over the Oder, and Charles "
               "XII rode after him with his horse and dragoons. He caught him at Poniec (Punitz) with only four "
               "regiments up, and charged at once: the Saxon horse was swept from both wings, but Schulenburg's "
               "twelve battalions formed squares behind their wagons and guns and beat off every attack as the rest "
               "of the Swedish horse came up. In the dark Schulenburg slipped away, wounded, and crossed the Oder: a "
               "Swedish victory, and a famous retreat.",
               [army(SW, "Charles XII's horse", "2,700 to 5,600 Swedish horse and dragoons.", SWEDEN),
                army("Saxon", "Schulenburg's Saxons", "5,500 to 6,000 Saxons: twelve battalions, four squadrons "
                     "and nine guns.", SAXONY)]),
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
        battle("warsaw-1705", "Warsaw", "31 July 1705", "Battle of Warsaw (1705)",
               art("/art/battle-of-warsaw-1705-960.jpg", "Action der Schweden gegen die Sachsen und Pohlen bey "
                   "Warschau", "unknown", "18th century", C + "Battle_of_Warsaw_1705.jpg"),
               {SW: "Carl Nieroth", "Saxon": "Otto Arnold von Paykull"},
               "Stanisław Leszczyński was to be crowned in Warsaw, and Charles XII sent Nieroth with 2,000 horse to "
               "guard the city. Augustus's general Paykull came over the Vistula with 3,500 Saxon horse and 6,000 "
               "Poles and Lithuanians to break up the coronation, and Nieroth rode out to meet him at Rakowiec, five "
               "against one. The Swedes charged sword in hand; the Saxon left and the Lithuanians broke at once, "
               "Paykull rallied the rest at Odolany, and they broke again. Paykull was taken, and Stanisław was "
               "crowned.",
               [army(SW, "Nieroth's horse", "2,000 Swedes: three regiments of horse and a company of foot.", SWEDEN),
                army("Saxon", "Paykull's Saxons and Poles", "9,500 men: 3,500 Saxon and 6,000 Polish and "
                     "Lithuanian horse.", SAXONY)]),
        battle("fraustadt", "Fraustadt", "13 February 1706", "Battle of Fraustadt",
               art("/art/regementets-kalk-960.jpg", "Regementets kalk (The Regiment's Chalice)",
                   "Gustaf Cederström", "1900", C + "Regementets_Kalk.jpg"),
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
               art("/art/battle-of-kalisz-1706-960.jpg", "The Battle of Kalisz", "unknown", "18th century",
                   C + "Battle_of_Kalisz_1706.png", focus="50% 40%"),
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
        battle("veprik", "Veprik", "17 January 1709", "Siege of Vepryk",
               art("/art/assault-of-veprik-lissner-960.jpg", "The Heroic Defence of Veprik", "Ernst Lissner", None,
                   C + "Assault_of_Veprik.jpg"),
               {SW: "Charles XII", RU: "Wilhelm Fermor"},
               "In the terrible winter of 1708–09 Charles XII, in Ukraine with Mazepa, found the little town of "
               "Veprik held against him by Colonel Fermor with three battalions, some dragoons and Kharkov Cossacks, "
               "and the townspeople, who had heaped up the ramparts and poured water over them until they were walls "
               "of ice. Fermor refused to surrender, and on 17 January the Swedes stormed in three columns with "
               "ladders. After two hours they were thrown back with heavy loss; but the garrison had almost no "
               "powder left, and surrendered the next day.",
               [army(SW, "Charles XII's storming columns", "3,000 to 3,500 Swedes, with 20 guns.", SWEDEN),
                army(RU, "Fermor's garrison", "1,500 Russians and Cossacks, and the townspeople, with 3 guns.",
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
               art("/art/battleofgadebusch-960.jpg", "Swedes at the Battle of Gadebusch", "Magnus Rommel",
                   "c. 1712", C + "BattleofGadebusch.jpg"),
               {SW: "Magnus Stenbock", "Danish": "Frederick IV"},
               "Stenbock had crossed to Pomerania with a new army to relieve Stralsund. Hearing that the Danes were "
               "marching to join the Saxons, he struck the Danish army at Gadebusch in Mecklenburg before they could "
               "unite; his artillery and attacks broke it as the Saxon horse came up too late. It was Sweden's last "
               "great victory of the war: within months Stenbock's army was trapped at Tönning and surrendered.",
               [army(SW, "Stenbock's army", "12,500 Swedes, 6,500 foot and 6,000 horse, with 20 or 30 guns.",
                     SWEDEN),
                army("Danish", "The Danes and Saxons", "17,000 men: 8,300 Danish foot, 4,900 Danish horse and 3,800 "
                     "Saxon horse, with 14 guns.", DENMARK)]),
        battle("palkane", "Pälkäne", "17 October 1713", "Battle of Pälkäne",
               art("/art/battle-of-tavasthus-1713-schenk-960.jpg", "Inneming van Tavasthus in Finlant",
                   "Pieter Schenk the Elder", "c. 1720",
                   C + "Battle_of_Tavasthus,_6_(17)_October_1713_(P._Schenk).jpg", focus="30% 80%"),
               {SW: "Carl Gustaf Armfeldt", RU: "Fyodor Apraksin"},
               "With Finland falling, Armfeldt dug in behind the Kostianvirta, the strait between two lakes at "
               "Pälkäne, and for a month held off Apraksin's army, four times his size, across the water. Before "
               "dawn on 17 October Golitsyn ferried 6,000 men over the lake on rafts, hidden by fog, while Apraksin "
               "attacked the crossings. Armfeldt rode to meet the landing with his horse and what foot he could "
               "spare, but half the horse would not follow him; the line on the river gave way, and the Finnish "
               "army fell back to Ostrobothnia.",
               [army(SW, "Armfeldt's Finnish army", "3,700 men in the battle, 2,200 foot and 1,500 horse, with 28 "
                     "guns.", SWEDEN),
                army(RU, "Apraksin's army", "14,400 Russians, 9,000 foot and 5,400 horse, with 22 guns.", RUSSIA)]),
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



# ─── Veprik, 17 January 1709 ──────────────────────────────────────────────────────────────────────────────────

VEPRIK_RU = ("Russian Wikipedia's account (after Bespalov, Makarov and Gyllenkrok) names the Swedish regiments in "
             "the storm, and the garrison battalion by battalion.")


def veprik():
    swedes = force(
        "veprik-swedish", S, "The Storming Columns", SW,
        "The regiments Charles XII sent against Veprik, the foot of eight regiments worn down by the march and the "
        "frost and two regiments of dragoons on foot, some 3,000 to 3,500 men, with 20 guns in four batteries. "
        "They came at the town from three sides, Sperling's and Fritzke's foot on the flanks and Albedyl's "
        "dismounted dragoons in the middle, and climbed the iced ramparts on ladders under musketry, grenades and "
        "boiling water. After two hours they gave up; Fritzke was killed, and the king's own entourage lost "
        "heavily.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "Sperling's column", "Caspar Otto Sperling", 7, [
            u(S.infantry, "Skaraborg Regiment"),
            u(S.infantry, "Västmanland Regiment"),
            u(S.infantry, "Kronoberg Regiment"),
        ]),
         bde(S, "Albedyl's dismounted dragoons", "Henrik Otto von Albedyl", 7, [
             u(S.dragoons, "Albedyl's German Dragoons, on foot"),
             u(S.dragoons, "A second regiment of dragoons, on foot"),
             *many(2, S.artillery, "Two batteries of five guns"),
         ]),
         bde(S, "Fritzke's column", "Georg Friedrich von Fritzke", 7, [
             u(S.infantry, "Uppland Regiment"),
             u(S.infantry, "Jönköping Regiment"),
             u(S.infantry, "Östergötland Regiment"),
         ]),
         bde(S, "The reserve", None, 8, [
             u(S.infantry, "Närke-Värmland Regiment"),
             u(S.infantry, "Dalarna Regiment"),
         ])],
        SWEDISH_TROOPS,
        notes=[VEPRIK_RU + " The Skaraborg and Uppland regiments, under Sperling and Fritzke, blockaded the town "
               "from the first day; six more regiments of foot and two of dragoons, one of them ten companies of "
               "German enlisted dragoons, took part in the storm or stood in its reserve. One unit to each.",
               "Which regiments went in each column, and which were the reserve, isn't said: the split is ours, "
               "with the two that blockaded the town leading the flank columns. Meijerfeldt was with the "
               "dragoons; the commanders are rated 7 for the failed storm.",
               "The dragoons fought on foot: play them dismounted. 20 guns in four batteries: two units.",
               "The regiments were far under strength after the winter: a player may play them small.",
               "More Swedish Infantry than the list's half: a storm is work for the foot."])

    russians = force(
        "veprik-russian", R, "Fermor's Garrison", RU,
        "The garrison of Veprik: two battalions of the Pereyaslavl Regiment and one of the Ivangorod, some 100 "
        "dragoons, 1,100 in all, 400 Kharkov Cossacks, three regimental guns on platforms at the corners of the "
        "stockade, and the townspeople and peasants of the villages round about with home-made sabres and pikes. "
        "They threw back the storm, but had shot away almost all their powder, and surrendered on terms the next "
        "day.",
        general(R, "Wilhelm Fermor", 8),
        [bde(R, "The garrison", "S. Ya. Yurlov", 8, [
            *many(2, R.infantry, "Pereyaslavl Regiment"),
            u(R.infantry, "Ivangorod Regiment"),
            u(R.cossacks, "Kharkov Cossacks"),
            u(R.artillery, "Three regimental guns"),
            u(R.garrison, "The townspeople of Veprik and the villages"),
        ])],
        RUSSIAN_TROOPS + " The townspeople and peasants, with home-made sabres and pikes, are a Russian Garrison "
        "Regiment, the list's Untested infantry.",
        notes=[VEPRIK_RU + " One unit to each battalion, and one to the Cossacks.",
               "Fermor, a Scot, was the commandant; Lieutenant Colonel Yurlov of the Ivangorod battalion, his "
               "second, has the brigade here.",
               "The defenders stand behind an iced rampart and stockade: play the town as a fortified position."],
        missing=[("About 100 dragoons", "too few for a unit")])
    return [swedes, russians], [wiki_source("Оборона Веприка", "ru")]


# ─── Poltava, 8 July 1709 ─────────────────────────────────────────────────────────────────────────────────────

POLTAVA_SV = ("Swedish Wikipedia's order of battle (after Moltusov, Wennerholm and Englund) gives each battalion and "
              "regiment, its strength and its colonel; its names are put into English here.")


def poltava():
    swedes = force(
        "poltava-swedish", S, "Charles XII's Army", SW,
        "The 18 battalions and 109 squadrons that marched before dawn to break through the Russian redoubts, four "
        "columns of foot and six of horse, with four 3-pounders: all Charles XII could spare from the siege and the "
        "baggage. The king, wounded in the foot, was carried among them in a litter slung between two horses.",
        general(S, "Carl Gustaf Rehnskiöld", 8),
        [bde(S, "Sparre's column", "Axel Sparre", 8, [
            *many(2, S.infantry, "Västmanland Regiment"),
            *many(2, S.infantry, "Närke-Värmland Regiment"),
            u(S.infantry, "Jönköping Regiment"),
        ]),
         bde(S, "Stackelberg's column", "Berndt Otto Stackelberg", 8, [
             *many(2, S.infantry, "Västerbotten Regiment"),
             u(S.infantry, "Östergötland Regiment"),
             *many(2, S.infantry, "Uppland Regiment"),
         ]),
         bde(S, "Roos's column", "Carl Gustaf Roos", 7, [
             *many(2, S.infantry, "Dalarna Regiment"),
             u(S.guards, "Life Guards (1)"),
             u(S.guards, "Life Guards (2)"),
             u(S.artillery, "Clerckberg's four 3-pounders"),
         ]),
         bde(S, "Lagercrona's column", "Anders Lagercrona", 8, [
             u(S.infantry, "Kalmar Regiment"),
             u(S.infantry, "Skaraborg Regiment"),
             u(S.guards, "Life Guards (3)"),
             u(S.guards, "Life Guards (4)"),
         ]),
         bde(S, "The horse of the left", "Hugo Johan Hamilton", 7, [
             u(S.dragoons, "Scanian Dragoons"),
             u(S.horse, "Östergötland Cavalry"),
             u(S.horse, "Nyland Cavalry"),
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.dragoons, "Uppland Dragoons"),
             u(S.dragoons, "Gyllenstierna's Dragoons"),
             u(S.dragoons, "Dücker's Dragoons"),
         ]),
         bde(S, "The horse of the right", "Carl Gustaf Creutz", 8, [
             u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
             u(S.dragoons, "Life Dragoons"),
             *many(2, S.horse, "Life Regiment of Horse"),
             u(S.horse, "Småland Cavalry"),
             u(S.horse, "North Scanian Cavalry"),
             u(S.horse, "South Scanian Cavalry"),
             u(S.dragoons, "Hielm's Dragoons"),
             u(S.dragoons, "Taube's Dragoons"),
         ])],
        SWEDISH_TROOPS,
        notes=[POLTAVA_SV + " The columns are the brigades, from left to right; the Life Guards' four battalions "
               "marched two with Roos and two with Lagercrona.",
               "Charles XII, unable to walk, gave Rehnskiöld the command, and the list's King Charles XII is left "
               "out; Lewenhaupt led the foot under him. Roos is rated 7: his column stayed fighting at the third "
               "redoubt, lost touch with the army, and was hunted down and surrendered. Hamilton is rated 7: his horse "
               "never came back to cover the left of the foot in the final attack.",
               "Swedish Horse outnumber the dragoons here, and more of the army is horse than the list allows: as "
               "Charles XII's army had it in 1709, after the foot had been worn down.",
               "The Livregementet's twelve squadrons are two units, the Drabants' one squadron of picked men a unit "
               "with Determined Charge and Tough Fighters, to show who they were.",
               "Ten battalions were left for the final attack on the Russian line: the four of the Life Guards, both "
               "of Uppland, Kalmar, Skaraborg, Östergötland and one of Närke-Värmland. Roos's six (both of Dalarna "
               "and of Västerbotten, Jönköping and a Närke-Värmland battalion) were lost, and Västmanland had gone to "
               "find them."],
        missing=[("Södermanland and Kronoberg Regiments", "in the siege lines before Poltava, with four squadrons of "
                                                        "the Life Dragoons"),
                 ("Meijerfeldt's Dragoons", "at Novye Sanzhary, with the artillery's rear"),
                 ("The field artillery's 28 guns", "left at the baggage at Pushkarivka"),
                 ("Mazepa's Cossacks", "ordered to stay in camp at Pushkarivka")])

    russians = force(
        "poltava-russian", R, "Peter the Great's Army", RU,
        "The 42 battalions Peter marched out of his fortified camp at nine in the morning and drew up in two lines "
        "facing the Swedes, with 25 light 3-pounders between the battalions of the first and the heavier guns firing "
        "over their heads from the camp. Fourteen battalions stayed in the camp in reserve.",
        general(R, "Peter the Great", PETER),
        [bde(R, "Golitsyn's Guards division", "Mikhail Golitsyn", 8, [
            *many(4, R.guards, "Preobrazhensky Guards"),
            *many(3, R.guards, "Semyonovsky Guards"),
            *many(4, R.infantry, "Ingermanland Regiment"),
            *many(2, R.infantry, "Astrakhan Regiment"),
            u(R.artillery, "Golitsyn's regimental guns"),
        ]),
         bde(R, "Repnin's division", "Anikita Repnin", 8, [
             *many(2, R.infantry, "Taylor's Grenadier Regiment"),
             *many(3, R.infantry, "Kiev Regiment"),
             *many(3, R.infantry, "Narva Regiment"),
             *many(2, R.infantry, "Schlüsselburg Regiment"),
             *many(2, R.infantry, "Novgorod Regiment"),
             *many(2, R.infantry, "Butyrsky Regiment"),
             u(R.artillery, "Repnin's regimental guns"),
         ]),
         bde(R, "Hallart's division", "Ludwig Nikolaus von Hallart", 7, [
             *many(3, R.infantry, "Moscow Regiment"),
             *many(2, R.infantry, "Pskov Regiment"),
             *many(2, R.infantry, "Vologda Regiment"),
             *many(2, R.infantry, "Kazan Regiment"),
             *many(2, R.infantry, "Nizhny Novgorod Regiment"),
             *many(2, R.infantry, "Siberia Regiment"),
             *many(2, R.infantry, "Busch's Grenadier Regiment"),
             *many(2, R.artillery, "Hallart's regimental guns"),
         ]),
         bde(R, "The guns of the camp", "Colonel Günther", 8, [
             *many(2, R.artillery, "Guns and howitzers on the camp's ramparts"),
         ])],
        RUSSIAN_TROOPS,
        notes=[POLTAVA_SV + " Its three divisions are the brigades, the Guards on the right; the first line had 24 "
               "battalions, the second 18.",
               "Peter commanded in person, Sheremetev under him with the foot. Hallart is rated 7: his raw regiments "
               "on the left gave way before the Life Guards until Peter brought up the second line.",
               "A force of foot alone has more Guards and Infantry than the list's shares allow: Menshikov's "
               "dragoons, who covered its flanks, are a force of their own.",
               "Peter had some 70 guns for the final battle: 25 regimental 3-pounders with the first line, 13 of them "
               "with Hallart's division, which fired twice as often as the rest, and 32 guns, howitzers and mortars "
               "in the camp. Six units here: one for every ten guns or so, and two for Hallart's.",
               "The Pike upgrade is the player's: Swedish accounts have the Guards' battalions lowering their pikes "
               "against the Swedish attack."],
        missing=[("Fourteen battalions in reserve", "kept in the camp; Rentzel's and Golovin's were sent from them "
                                                   "against Roos and to the monastery hill"),
                 ("The Poltava garrison", "some 3,000 men under Kelin, who drove Roos into the old Swedish redoubt "
                                          "by the Vorskla and sallied against the siege lines")])

    redoubts = force(
        "poltava-redoubts", R, "The Redoubts", RU,
        "Six regiments, 4,730 men, holding the T of earthwork redoubts across the open ground between the woods of "
        "Yakovtsi and Malye Budyshchi, which the Swedes had to march through in the dark to reach the Russian camp. "
        "Two of the forward redoubts weren't finished and were stormed at once; the rest held out and shot the Swedish "
        "columns apart.",
        general(R, "Savva Aigustov", 8),
        [bde(R, "The forward redoubts", None, 7, [
            *many(2, R.infantry, "Belgorod Regiment"),
            *many(2, R.infantry, "Nechayev's Regiment"),
            *many(2, R.infantry, "Nelidov's Regiment"),
            u(R.artillery, "The redoubts' guns (1)"),
            u(R.artillery, "The redoubts' guns (2)"),
        ]),
         bde(R, "The cross line", None, 8, [
             *many(2, R.infantry, "Neklyudov's Regiment"),
             *many(2, R.infantry, "Yamburg Regiment"),
             *many(2, R.infantry, "Deldin's Regiment"),
             u(R.artillery, "The redoubts' guns (3)"),
             u(R.artillery, "The mortars behind the redoubts"),
         ])],
        RUSSIAN_TROOPS,
        notes=["Swedish Wikipedia, after Moltusov's study, gives the six regiments in the redoubts under Brigadier "
               "Aigustov, two battalions each. It doesn't say which held which redoubt, so the two brigades here are "
               "ours: three regiments for the line of redoubts along the Swedish approach, and three for the cross "
               "line. The garrisons were 200 to 300 men a redoubt, the two by Yakovtsi 1,700 between them.",
               "15 to 20 medium guns in the redoubts and 13 light mortars behind them: four units.",
               "The forward redoubts' brigade is rated 7: two of its redoubts were unfinished and fell at once. The "
               "cross line held out all morning. Menshikov's dragoons stood behind the redoubts in this part of the "
               "battle: see the next force."])

    dragoons = force(
        "poltava-dragoons", R, "Menshikov's Dragoons", RU,
        "The Russian dragoons who fought the Swedish horse among the redoubts at dawn, and fell back on the camp when "
        "Peter called them off; in the final battle 73 squadrons covered the flanks of the foot, Bauer's 43 on the "
        "right in two lines and Menshikov's 30 on the left in one.",
        general(R, "Alexander Menshikov", 8),
        [bde(R, "Bauer's first line", "Rudolf Felix Bauer", 8, [
            u(R.horse_guards, "The General's Squadron, with Sheremetev's life squadron"),
            u(R.horse_guards, "3rd Horse Grenadier Regiment"),
            u(R.dragoons, "Moscow Dragoons"),
            u(R.dragoons, "Novotroitsk Dragoons"),
            u(R.dragoons, "Arkhangelsk Dragoons"),
        ]),
         bde(R, "Bauer's second line", None, 7, [
             u(R.dragoons, "Vladimir Dragoons"),
             u(R.dragoons, "Vologda Dragoons"),
             u(R.dragoons, "Nevsky Dragoons"),
             u(R.dragoons, "Nizhny Novgorod Dragoons"),
         ]),
         bde(R, "Menshikov's wing", None, 7, [
             u(R.dragoons, "Life Regiment"),
             u(R.dragoons, "Yaroslavl Dragoons"),
             u(R.dragoons, "Kiev Dragoons"),
             u(R.dragoons, "Ingermanland Dragoons"),
             u(R.dragoons, "Vyatka Dragoons"),
             u(R.dragoons, "Novgorod Dragoons"),
         ])],
        RUSSIAN_TROOPS,
        notes=[POLTAVA_SV + " It gives the dragoons by squadron as they stood for the final battle, five squadrons a "
               "regiment; at dawn some 16 regiments in three lines had stood behind the redoubts under Rönne, "
               "Heinske and Bauer, and Rönne was wounded in the fight.",
               "A dragoon force alone breaks the list's rules on infantry; it stands beside Peter's foot.",
               "Menshikov commanded his wing himself, and its brigade commander is unnamed: rated 7, for the "
               "dragoons who were driven back through the redoubts at dawn."],
        missing=[("Volkonsky's six dragoon regiments", "with Skoropadsky's Cossacks to the north; Swedish Wikipedia "
                                                       "doesn't name them"),
                 ("Heinske's five regiments", "sent with Rentzel against Roos: see the next force")])

    rentzel = force(
        "poltava-rentzel", R, "Rentzel's and Heinske's Detachment", RU,
        "The 6,299 men Menshikov led out of the camp against what he took for the Swedish reserve: Rentzel's five "
        "battalions through the wood and Heinske's dragoons by the redoubts. They found Roos's six battalions, cut off "
        "at the third redoubt, broke them and hunted the survivors to the old Swedish siege works by the Vorskla, "
        "where Roos surrendered with 400 men.",
        general(R, "Alexander Menshikov", 8),
        [bde(R, "Rentzel's foot", "Samuel Rentzel", 8, [
            *many(2, R.infantry, "Tobolsk Regiment"),
            u(R.infantry, "Koporye Regiment"),
            u(R.infantry, "Ingles's Regiment"),
            u(R.infantry, "Fichtenheim's Regiment"),
        ]),
         bde(R, "Heinske's dragoons", "Johann Christian Heinske", 7, [
             u(R.dragoons, "Troitsk Dragoons"),
             u(R.dragoons, "Smolensk Dragoons"),
             u(R.dragoons, "Yamburg Dragoons"),
             u(R.dragoons, "St Petersburg Dragoons"),
             u(R.dragoons, "Kargopol Dragoons"),
         ])],
        RUSSIAN_TROOPS,
        notes=[POLTAVA_SV + " Rentzel's battalions were 309 to 1,006 strong, Heinske's regiments six to ten "
               "squadrons, 617 to 992 men.",
               "Menshikov handed over to Rentzel once Roos was broken. Heinske is rated 7: his dragoons rode at "
               "Roos's square again and again without breaking it.",
               "To refight the destruction of Roos, take from Charles XII's Army the Dalarna and Västerbotten "
               "Regiments, Jönköping and a Närke-Värmland battalion, under Roos."])
    return [swedes, russians, redoubts, dragoons, rentzel], [wiki_source("Slaget vid Poltava", "sv")]



# ─── Narva, 30 November 1700 ──────────────────────────────────────────────────────────────────────────────────

TACITUS = "https://tacitus.nu/gnw/battles/"
NARVA_TACITUS = ("Örjan Martinsson's tacitus.nu gives the order of battle from the Swedish General Staff's Karl XII "
                 "på slagfältet, with Laidre's and Megorsky's strengths: ")


def narva():
    swedes = force(
        "narva-swedish", S, "Charles XII's Relief Army", SW,
        "The 10,537 men Charles XII brought from Pernau through the November mud: 21 battalions, 43 squadrons and 37 "
        "guns. In the afternoon, a snowstorm at their backs, they went at the Russian siege lines in two columns, "
        "grenadiers with fascines leading, to break through the centre and roll the Russians up against the river.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "Posse's foot, of Vellingk's column", "Knut Posse", 8, [
            u(S.infantry, "Västmanland Regiment (Kurck's battalion)"),
            u(S.infantry, "Västmanland Regiment (Wrangel's battalion)"),
            u(S.guards, "Life Guards (Sparre's battalion)"),
            u(S.guards, "Life Guards (Ehrensteen's battalion)"),
            u(S.guards, "Life Guards' grenadier battalion"),
            u(S.garrison, "Tiesenhausen's Regiment (Åbo, Björneborg and Nyland third-men)"),
            u(S.guards, "Life Guards' 1st battalion"),
            *many(2, S.infantry, "Hälsinge Regiment"),
            u(S.guards, "Life Guards (Posse's battalion)"),
            u(S.guards, "Life Guards (von Numers' battalion)"),
        ]),
         bde(S, "Wachtmeister's horse, of Vellingk's column", "Bleckert Wachtmeister", 8, [
             u(S.horse, "Nyland Cavalry"),
             u(S.dragoons, "Life Dragoons (four squadrons)"),
             u(S.horse, "Karelian Cavalry"),
             u(S.dragoons, "Karelian Dragoons"),
             u(S.horse, "Nyland Third-Man Cavalry"),
         ]),
         bde(S, "Maidel's foot, of Rehnskiöld's column", "Georg Johan Maidel", 8, [
             u(S.infantry, "Finnish battalion (Berg's)"),
             u(S.infantry, "Finnish battalion (Lode's)"),
             u(S.infantry, "Finnish battalion (Mellin's)"),
             u(S.infantry, "Dalarna Regiment (2nd battalion)"),
             u(S.infantry, "Finnish battalion (Sass's)"),
             u(S.infantry, "Västmanland Regiment (Feilitzen's battalion)"),
             u(S.infantry, "Närke-Värmland Regiment (Fock's battalion)"),
             u(S.infantry, "Närke-Värmland Regiment (Roos's battalion)"),
         ]),
         bde(S, "Stenbock's foot, of Rehnskiöld's column", "Magnus Stenbock", 8, [
             u(S.infantry, "Dalarna Regiment (1st battalion)"),
             u(S.garrison, "Lode's Regiment (Tavastehus, Viborg and Savolax third-men)"),
         ]),
         bde(S, "Rehnskiöld's horse", "Carl Gustaf Rehnskiöld", 8, [
             u(S.dragoons, "Life Dragoons (four squadrons)"),
             u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
         ]),
         bde(S, "Ribbing's reserve of horse", "Johan Ribbing", 8, [
             u(S.horse, "Estonian Adelsfana"),
             u(S.horse, "Estonian Cavalry"),
             u(S.horse, "Åbo and Björneborg Cavalry"),
         ]),
         bde(S, "The guns on the Hermansberg", "Johan Siöblad", 8, [
             *many(3, S.artillery, "Siöblad's battery, for the left column"),
             *many(2, S.artillery, "Appelman's battery, for the right column"),
         ])],
        SWEDISH_TROOPS + " The third-man regiments, raised from every third farm of Finland the year before, are "
        "Swedish Garrison Regiments: the list's Untested infantry.",
        notes=[NARVA_TACITUS + "the battalions in each group from left to right, and the squadrons of horse. Units are "
               "named for their regiment and the officer who led each battalion.",
               "Vellingk led the right column and Rehnskiöld the left under the king: their foot and horse are the "
               "brigades. The four battalions of the combined Finnish regiment were drawn from all six Finnish "
               "regiments.",
               "tacitus.nu lists the Karelian Dragoons and the Nyland third-man cavalry, two squadrons each, with both "
               "Wachtmeister's horse and Rehnskiöld's: they are with Wachtmeister here, whose 24 squadrons they "
               "complete, and Rehnskiöld's horse is the Life Dragoons' other four squadrons and the Drabants.",
               "37 guns in two batteries, 21 for the left column and 16 for the right: five units. The Drabants' two "
               "squadrons of picked men have Determined Charge and Tough Fighters.",
               "The Life Guards' six battalions and the Swedish Horse are more than the list's shares, and the Horse "
               "outnumber the dragoons: the army Charles XII had in 1700."],
        missing=[("The Narva garrison", "some 1,800 men under Horn, the Ingermanland garrison regiment and Estonian "
                                        "horse, who fired on the siege works and later sallied")])

    russians = force(
        "narva-russian", R, "The Duke de Croÿ's Besieging Army", RU,
        "Peter's army before Narva, some 33,000 men strung out in a single line along seven versts of double "
        "earthworks round the town, both ends on the river, with no reserve. Peter had left the day before and given "
        "the command to the Duke de Croÿ, a stranger to his officers and men; only the two Guards regiments and the old "
        "regiments of Lefort and Gordon had seen war before.",
        general(R, "Duke de Croÿ", 6),
        [bde(R, "Golovin's division, the right", "Avtonom Golovin", 7, [
            *many(3, R.guards, "Preobrazhensky Guards"),
            *many(2, R.guards, "Semyonovsky Guards"),
            u(R.garrison, "Fliwerk's Regiment"),
            u(R.dragoons, "Schnewentz's Dragoons"),
            u(R.garrison, "Ivanitsky's Regiment"),
            u(R.garrison, "Mewes's Regiment"),
            u(R.garrison, "Bieltz's Regiment"),
            *many(2, R.garrison, "Bohlmann's Regiment"),
            *many(2, R.garrison, "M. Treiden's Regiment"),
            *many(3, R.artillery, "Golovin's guns"),
        ]),
         bde(R, "Trubetskoy's division, the centre", "Ivan Trubetskoy", 7, [
             u(R.garrison, "Colomb's Regiment"),
             *many(2, R.garrison, "Dewitzon's Regiment"),
             u(R.garrison, "Bruce's Regiment"),
             u(R.garrison, "Z. Westhof's Streltsy, from Novgorod"),
             u(R.garrison, "Amirov's Streltsy"),
             u(R.garrison, "M. Bajov's Streltsy"),
             *many(2, R.artillery, "Trubetskoy's guns"),
         ]),
         bde(R, "Weide's division, the left", "Adam Weide", 8, [
             u(R.garrison, "Strekalov's Streltsy"),
             u(R.garrison, "Jeltjaninov's Streltsy"),
             u(R.garrison, "Sukharev's Streltsy"),
             *many(2, R.infantry, "Lefort's Regiment"),
             *many(2, R.infantry, "Gordon's Regiment"),
             u(R.dragoons, "Gulitz's Dragoons"),
             *many(2, R.garrison, "I. Treiden's Regiment"),
             *many(3, R.artillery, "Weide's guns"),
         ]),
         bde(R, "Weide's division, the river end", None, 8, [
             u(R.garrison, "von Werden's Regiment"),
             *many(2, R.garrison, "N. Balk's Regiment"),
             *many(2, R.garrison, "von Schweden's Regiment"),
             *many(2, R.garrison, "Junger's Regiment"),
             u(R.garrison, "F. Balk's Regiment"),
             *many(2, R.garrison, "W. von Delden's Regiment"),
             *many(2, R.garrison, "I. von Delden's Regiment"),
         ]),
         bde(R, "Sheremetev's horse", "Boris Sheremetev", 7, [
             *many(6, R.cossacks, "Noble cavalry and Cossacks"),
         ])],
        RUSSIAN_TROOPS + " The streltsy and the soldier regiments raised in 1699 and 1700 are Russian Garrison "
        "Regiments, the list's Untested infantry; Lefort's and Gordon's old regiments, veterans of Azov, are Russian "
        "Infantry. Sheremetev's noble levy and Cossacks are Cossacks/Hussars.",
        notes=[NARVA_TACITUS + "each regiment by its colonel's name, which it went by in 1700, and its strength. "
               "Units here: one to each regiment, two to one of 900 men or more and three to the Preobrazhensky's "
               "1,766. Weide's fourteen regiments are two brigades, split by us.",
               "De Croÿ is rated 6: he spread the army in one thin line without a reserve, refused Sheremetev's advice "
               "to march out and fight, and surrendered once the line broke. Golovin's and Trubetskoy's divisions broke "
               "and fled for the Kamperholm bridge, which collapsed under them, though the Guards held out behind their "
               "wagons; Weide's fought on until dark. Sheremetev's horse fled along the river without fighting.",
               "Some 70 field guns along the line, 25 with Golovin, 17 with Trubetskoy and 28 with Weide: eight units. "
               "The siege artillery's guns aren't counted.",
               "The General Staff counts 9,000 irregular horse with the army, 5,000 of them on the right; only "
               "Sheremetev's 4,000 or so are here, about one unit to 700 men.",
               "So few Russian Infantry are short of the list's 40%: the army of 1700 was mostly the new and raw."],
        missing=[("The siege works' garrison", "4,000 men facing the Narva garrison: the regiments of F. Bajov, J. "
                                               "Westhof, von Belt and Kosadavlev"),
                 ("The siege artillery", "125 guns in the batteries against the town"),
                 ("The irregular horse of the right", "5,000 men by the General Staff's count, not named")])
    return [swedes, russians], [
        {"label": "Swedish Uniforms in the Battle of Narva (tacitus.nu)", "url": TACITUS + "narva-swedes.htm"},
        {"label": "Russian Uniforms in the Battle of Narva (tacitus.nu)", "url": TACITUS + "narva-russians.htm"},
        wiki_source("Slaget vid Narva", "sv")]


# ─── Lesnaya, 9 October 1708 ──────────────────────────────────────────────────────────────────────────────────

LESNAYA_SOURCES = ("tacitus.nu gives the groups the Swedes fought in and the Russian divisions, after Lyth's and "
                   "Konovalchuk's Vägen till Poltava; Wikipedia's order of battle each regiment's strength, from "
                   "Petre's diary and the Russian returns of October 1708.")


def lesnaya():
    swedes = force(
        "lesnaya-swedish", S, "Lewenhaupt's Convoy", SW,
        "The army Lewenhaupt brought from Riga with Charles XII's supplies, 17 battalions and some 5,000 horse, many "
        "of them third-man reserve regiments. Half of it had crossed the Lesnyanka when Peter attacked from the woods; "
        "the rearguard and Stackelberg's battalions took the first blows, and the rest were called back over the "
        "bridge through the afternoon to hold the field until dark.",
        general(S, "Adam Ludwig Lewenhaupt", 8),
        [bde(S, "Freijbourg's rearguard", "Claes Jürgen Freijbourg", 8, [
            *many(2, S.infantry, "De la Gardie's Livonian Regiment"),
            u(S.garrison, "Närke-Värmland Third-Man Regiment"),
            *many(2, S.artillery, "The artillery regiment's guns"),
        ]),
         bde(S, "Stackelberg's force", "Berndt Otto Stackelberg", 7, [
             *many(2, S.infantry, "Hälsinge Regiment"),
             *many(2, S.garrison, "Uppland Third-Man Regiment"),
             u(S.infantry, "Åbo Regiment"),
         ]),
         bde(S, "The rest of the foot", None, 8, [
             *many(2, S.garrison, "Småland Third-Man Regiment"),
             *many(2, S.garrison, "Åbo, Björneborg and Nyland Third-Man Regiment"),
             u(S.infantry, "Ösel Battalion"),
             u(S.infantry, "Österbotten Regiment"),
         ]),
         bde(S, "The horse", None, 8, [
             u(S.horse, "Karelian Cavalry"),
             u(S.horse, "Livonian Adelsfana"),
             u(S.dragoons, "Schlippenbach's Dragoons"),
             u(S.dragoons, "Uppland Dragoons"),
             u(S.dragoons, "Ösel Land Dragoons"),
         ]),
         bde(S, "The reinforcements from over the Lesnyanka", None, 8, [
             u(S.horse, "Åbo and Björneborg Cavalry, at 1 pm"),
             u(S.dragoons, "Skogh's Dragoons, at 1 pm"),
             u(S.infantry, "Nyland Regiment, at 1 pm"),
             u(S.infantry, "Björneborg Regiment (1), at 5 pm"),
             u(S.infantry, "Björneborg Regiment (2), at 5 pm"),
             u(S.dragoons, "Karelian Dragoons, at 6 pm"),
             u(S.dragoons, "Schreiterfelt's Dragoons, at 6 pm"),
         ])],
        SWEDISH_TROOPS + " The third-man reserve regiments are Swedish Garrison Regiments, the list's Untested "
        "infantry; the Livonian and Ösel battalions, enlisted men, are Swedish Infantry.",
        notes=[LESNAYA_SOURCES + " One unit to each battalion, regiment of horse or squadron, which were 200 to 1,160 "
               "men by Petre's count.",
               "The brigades are tacitus.nu's groups as the battle began, and the reinforcements in the order they "
               "came over the bridge; their commanders are unnamed where it gives none, and Lewenhaupt led the horse "
               "himself. Stackelberg is rated 7: he fell back from the crossroads against Lewenhaupt's wishes.",
               "Sixteen guns, two units: tacitus.nu has sixteen 3-pounders, Wikipedia six 8-pounders and ten or "
               "eleven 4-pounders.",
               "Some 2,900 men guarded the 4,500 wagons, and a vanguard had gone ahead towards Propoysk; only about "
               "9,000 fought, so a player may leave units out."])

    russians = force(
        "lesnaya-russian", R, "Peter the Great's Flying Corps", RU,
        "The corps volant Peter led after the convoy: the Guards and Ingermanland foot riding with ten regiments of "
        "dragoons and eight light horse guns, 13,000 regulars in two columns through the woods, with Cossacks and "
        "Kalmyks. Bauer's 5,000 dragoons came up at four in the afternoon and charged without waiting for orders.",
        general(R, "Peter the Great", PETER),
        [bde(R, "Golitsyn's column", "Mikhail Golitsyn", 8, [
            *many(3, R.guards, "Preobrazhensky Guards"),
            *many(3, R.guards, "Semyonovsky Guards"),
            u(R.infantry, "Astrakhan Regiment"),
            u(R.dragoons, "Troitsk Dragoons"),
            u(R.dragoons, "Tver Dragoons"),
            u(R.dragoons, "Nizhny Novgorod Dragoons"),
            u(R.artillery, "The horse artillery's 2-pounders"),
        ]),
         bde(R, "Menshikov's column", "Alexander Menshikov", 8, [
             *many(3, R.infantry, "Ingermanland Regiment"),
             u(R.horse_guards, "Menshikov's Life Squadron"),
             u(R.dragoons, "Vladimir Dragoons"),
             u(R.dragoons, "Siberia Dragoons"),
             u(R.dragoons, "Smolensk Dragoons"),
             u(R.dragoons, "Nevsky Dragoons"),
             u(R.dragoons, "Rostov Dragoons"),
             u(R.dragoons, "Vyatka Dragoons"),
             u(R.artillery, "Menshikov's guns"),
         ]),
         bde(R, "Bauer's dragoons (at 4 pm)", "Rudolf Felix Bauer", 8, [
             u(R.dragoons, "Kiev Dragoons"),
             u(R.dragoons, "Novgorod Dragoons"),
             u(R.dragoons, "Perm Dragoons"),
             u(R.dragoons, "Narva Dragoons"),
             u(R.dragoons, "Yamburg Dragoons"),
             u(R.dragoons, "Kargopol Dragoons"),
             u(R.dragoons, "Ustyuzhna Dragoons"),
             u(R.dragoons, "Koporye Dragoons"),
         ]),
         bde(R, "Cossacks and Kalmyks", None, 7, [
             *many(4, R.cossacks, "Cossacks and Kalmyks"),
         ])],
        RUSSIAN_TROOPS + " The Cossacks and Kalmyks are Cossacks/Hussars.",
        notes=[LESNAYA_SOURCES + " One unit to each battalion and regiment of dragoons; Menshikov's Life Squadron, "
               "604 men, is Horse Guards.",
               "tacitus.nu gives the Astrakhan Regiment two battalions, but the returns only 319 men: one unit here. "
               "The columns are tacitus.nu's divisions: Peter rode with Golitsyn's.",
               "Some 30 guns by Wikipedia's count, eight of them light horse guns: two units, one with each column. "
               "The 2,500 to 5,000 Cossacks and Kalmyks are four units.",
               "A corps of dragoons and picked foot has more cavalry and Guards than the list's shares allow."],
        missing=[("Werden's division", "8,000 foot marching from Patskovo, who didn't arrive in time"),
                 ("Some 900 of Bauer's dragoons", "sent ahead to block the crossing at Propoysk")])
    return [swedes, russians], [
        wiki_source("Battle of Lesnaya order of battle"),
        {"label": "Swedish Uniforms in the Battle of Lesnaya (tacitus.nu)", "url": TACITUS + "lesnaya-swedes.htm"},
        {"label": "Russian Uniforms in the Battle of Lesnaya (tacitus.nu)", "url": TACITUS + "lesnaya-russians.htm"}]


# ─── Holowczyn, 14 July 1708 ──────────────────────────────────────────────────────────────────────────────────

HOLOWCZYN_RU = ("Russian Wikipedia's order of battle gives both armies by brigade, with each Russian regiment's "
                "battalions; Swedish Wikipedia names the same Swedish regiments.")


def holowczyn():
    swedes = force(
        "holowczyn-swedish", S, "Charles XII's Army", SW,
        "The battalions Charles XII led himself across the Vabich and its marsh before dawn, in rain and fog, wading "
        "chest-deep under fire with fascines and leather pontoons, and Rehnskiöld's squadrons who followed them over "
        "and rode into the Russian dragoons a few at a time as they got across. Bünow's guns on the bank covered them.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "The king's column", None, 8, [
            u(S.guards, "Life Guards' grenadier battalion"),
            u(S.guards, "Life Guards' Life battalion"),
            u(S.guards, "Life Guards' 2nd battalion"),
            u(S.guards, "Life Guards' 3rd battalion"),
            u(S.infantry, "Dalarna Regiment (2nd battalion)"),
        ]),
         bde(S, "Sparre's column", "Axel Sparre", 8, [
             u(S.infantry, "Dalarna Regiment (1st battalion)"),
             *many(2, S.infantry, "Västmanland Regiment"),
             *many(2, S.infantry, "Uppland Regiment"),
             *many(2, S.infantry, "Östergötland Regiment"),
         ]),
         bde(S, "Creutz's first line of horse", "Carl Gustaf Creutz", 8, [
             u(S.dragoons, "Life Dragoons (two squadrons)"),
             u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
             u(S.horse, "Life Regiment of Horse"),
             u(S.dragoons, "Life Dragoons (two more squadrons)"),
         ]),
         bde(S, "The second line of horse", None, 8, [
             u(S.horse, "Småland Cavalry"),
             u(S.horse, "Östergötland Cavalry"),
             u(S.horse, "Nyland Cavalry"),
         ]),
         bde(S, "Bünow's guns", "Rudolf von Bünow", 8, [
             *many(3, S.artillery, "The battery on the Vabich"),
             u(S.artillery, "The six guns against Sheremetev"),
         ])],
        SWEDISH_TROOPS,
        notes=[HOLOWCZYN_RU + " One unit to each battalion; the Life Dragoons' four squadrons are two units, the "
               "Livregementet's six one, and the other regiments of horse had four squadrons each.",
               "Charles XII led the foot in person, and Rehnskiöld the horse: the list's King Charles XII commands, "
               "and the cavalry's two lines are the brigades under him. The first Swedish charges were made by two "
               "squadrons of Life Dragoons and the Drabants against a whole brigade of Russian dragoons.",
               "Bünow had 28 guns, 22 in the battery on the bank and six placed to cut Repnin off from Sheremetev: four "
               "units.",
               "The Life Guards' four battalions and the Swedish Horse are more than the list's tenth, and the Horse "
               "outnumber the dragoons: the king kept his Guards and best horse with him in 1708."],
        missing=[("The Vlach Regiment", "posted at Rublevo"),
                 ("Two squadrons of the Life Dragoons, with two guns", "left at Holowczyn facing Sheremetev"),
                 ("The rest of the army", "still on the march; some 12,500 Swedes fought")])

    repnin = force(
        "holowczyn-repnin", R, "Repnin's Division", RU,
        "The seventeen battalions dug in behind the Vabich below Holowczyn, cut off from Sheremetev's division by "
        "three kilometres of marsh and wood. They fired off all their ammunition at the Swedes coming out of the "
        "swamp, then left their battery and fell back through the woods; Repnin was court-martialled for it.",
        general(R, "Anikita Repnin", 7),
        [bde(R, "Repnin's brigade", None, 7, [
            *many(2, R.infantry, "Grenadier Regiment"),
            *many(2, R.infantry, "Tobolsk Regiment"),
            *many(2, R.infantry, "Vyatka Regiment"),
            *many(2, R.infantry, "Koporye Regiment"),
            u(R.artillery, "Repnin's battery of six guns"),
        ]),
         bde(R, "Chambers's brigade", "Ivan Chambers", 8, [
             *many(2, R.infantry, "Rostov Regiment"),
             *many(3, R.infantry, "Narva Regiment"),
             u(R.artillery, "The regimental guns"),
         ]),
         bde(R, "Schweden's brigade", "Wilhelm von Schweden", 8, [
             *many(2, R.infantry, "Lefort's Regiment"),
             *many(2, R.infantry, "Ryazan Regiment"),
         ])],
        RUSSIAN_TROOPS,
        notes=[HOLOWCZYN_RU + " One unit to each battalion; the division was some 7,500 men.",
               "Repnin is rated 7, and leads his own brigade: unnamed here. Schweden was killed in the fighting.",
               "The army had 45 guns in six batteries along the river; Repnin abandoned his battery of six as the "
               "Swedes came over. Two units.",
               "A division of foot alone has more Russian Infantry than the list's share."],
        missing=[("Rönne's relief", "a dragoon and two infantry regiments Sheremetev sent, held up by the Swedish guns "
                                    "and the Östergötland Regiment")])

    goltz = force(
        "holowczyn-goltz", R, "Goltz's Dragoons", RU,
        "The ten dragoon regiments and 4,000 Cossacks and Kalmyks camped south of Repnin. Ifland's brigade came up "
        "first and was broken by a handful of Swedish squadrons; Rehnskiöld, his strength growing as more crossed, "
        "beat Heinske's next and caught the Prince of Hesse-Darmstadt's before it could form.",
        general(R, "Heinrich von der Goltz", 7),
        [bde(R, "Ifland's brigade", "Nikolai Ifland", 7, [
            u(R.dragoons, "Pskov Dragoons"),
            u(R.dragoons, "Tver Dragoons"),
            u(R.dragoons, "Belgorod Dragoons"),
        ]),
         bde(R, "Heinske's brigade", "Johann Christian Heinske", 7, [
             u(R.dragoons, "St Petersburg Dragoons"),
             u(R.dragoons, "Azov Dragoons"),
             u(R.dragoons, "Ryazan Dragoons"),
         ]),
         bde(R, "Hesse-Darmstadt's brigade", "Prince Friedrich of Hesse-Darmstadt", 6, [
             u(R.dragoons, "Troitsk Dragoons"),
             u(R.dragoons, "Astrakhan Dragoons"),
             u(R.dragoons, "Novgorod Dragoons"),
             u(R.dragoons, "Nizhny Novgorod Dragoons"),
         ]),
         bde(R, "Cossacks and Kalmyks", None, 7, [
             *many(4, R.cossacks, "Cossacks and Kalmyks"),
         ])],
        RUSSIAN_TROOPS + " The Cossacks and Kalmyks are Cossacks/Hussars.",
        notes=[HOLOWCZYN_RU + " One unit to each regiment of dragoons; the 4,000 Cossacks and Kalmyks are four. The "
               "division was some 10,000 men.",
               "Goltz is rated 7: he fell into such disfavour that he left the Russian service. The Prince of "
               "Hesse-Darmstadt is rated 6: his brigade was surprised and broke before it formed. Accounts differ: "
               "Russian Wikipedia has Goltz withdrawing in good order.",
               "A force of dragoons alone breaks the list's rules on infantry, and has more dragoons than its share."])
    return [swedes, repnin, goltz], [wiki_source("Slaget vid Holowczyn", "sv"),
                                     wiki_source("Битва при Головчине", "ru")]



# ─── Kliszów, 19 July 1702 ────────────────────────────────────────────────────────────────────────────────────

KLISZOW_EN = ("English Wikipedia's account of the battle gives both armies regiment by regiment, by wing and line, "
              "with their commanders and squadrons; tacitus.nu's order of battle (after Karl XII på slagfältet) "
              "agrees.")
SAXON_TROOPS = (STAND_IN + " The Saxon and Polish Guards are Austrian Regular Infantry, the Saxon horse Austrian "
                "Cuirassiers and Dragoons.")
POLISH_TROOPS = (STAND_IN + " The Crown Army's regiments of horse are Hussars; its winged hussars, 1,350 to 1,450 of "
                 "them, served in those regiments, and a player may make two of the units Austrian Cuirassiers for "
                 "them.")


def kliszow():
    swedes = force(
        "kliszow-swedish", S, "Charles XII's Army", SW,
        "The Swedish army that came on Augustus's camp at Kliszów out of the woods to the north: 17 battalions in "
        "two lines in the centre and 40 squadrons on the wings, with only four regimental guns. Mörner's and "
        "Stenbock's men had joined the evening before, worn out from a five-week march from Vilnius. The king led "
        "the right wing himself.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "Mörner's first line, right wing", "Carl Mörner", 8, [
            u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
            u(S.horse, "Life Regiment of Horse (seven squadrons)"),
            u(S.dragoons, "Life Dragoons (three squadrons)"),
            u(S.horse, "Östergötland Cavalry (four squadrons)"),
        ]),
         bde(S, "Spens's second line, right wing", "Jakob Spens", 8, [
             u(S.horse, "Life Regiment of Horse (three squadrons)"),
             u(S.horse, "Östergötland Cavalry (four more squadrons)"),
         ]),
         bde(S, "Stenbock's first line of foot", "Magnus Stenbock", 8, [
             *many(4, S.guards, "Life Guards"),
             *many(2, S.infantry, "Uppland Regiment"),
             *many(2, S.infantry, "Närke-Värmland Regiment"),
             *many(2, S.infantry, "Västmanland Regiment"),
             *many(2, S.infantry, "Dalarna Regiment"),
         ]),
         bde(S, "Posse's second line of foot", "Knut Posse", 8, [
             *many(2, S.infantry, "Västerbotten Regiment"),
             u(S.garrison, "Östergötland Third-Man Regiment"),
             *many(2, S.infantry, "Kalmar Regiment"),
             u(S.artillery, "The four regimental guns"),
         ]),
         bde(S, "Holstein-Gottorp's left wing", "Frederick IV, Duke of Holstein-Gottorp", 8, [
             u(S.horse, "Life Regiment of Horse (two squadrons)"),
             u(S.dragoons, "Life Dragoons (a squadron)"),
             u(S.horse, "South Scanian Cavalry (six squadrons)"),
             u(S.horse, "Småland Cavalry (three squadrons)"),
             u(S.horse, "South Scanian Cavalry (two more squadrons)"),
             u(S.horse, "Småland Cavalry (four more squadrons)"),
         ])],
        SWEDISH_TROOPS + " The Östergötland third-man battalion, raised in 1700, is a Swedish Garrison Regiment.",
        notes=[KLISZOW_EN + " One unit to each battalion, and to each regiment's squadrons in a line, two to seven "
               "squadrons; the left wing's two lines, under Stromberg and Nieroth, are one brigade here.",
               "Liewen commanded the centre over Stenbock and Posse, and Vellingk served under the Duke of "
               "Holstein-Gottorp, who was killed by a cannonball as the left wing advanced: he leads it here.",
               "The army had more horse than dragoons, and more Guards than the list's tenth: as it was in 1702."],
        missing=[("The Uppland third-man battalion and 100 of Albedyll's dragoons", "guarding the baggage")])

    saxons = force(
        "kliszow-saxon", A, "Augustus's Saxons", "Saxon",
        "The Saxon army Augustus the Strong brought from Kraków, 16 battalions in two lines in the centre and 68 "
        "squadrons of cuirassiers and dragoons on the wings, with 46 guns, in a strong position behind the marshes of "
        "the Nida. Its horse charged again and again and was driven off; the foot under Schulenburg fell back in "
        "good order, but lost its camp and nearly all the guns.",
        general(A, "Augustus II", 7),
        [bde(A, "Flemming's right wing", "Jacob Heinrich von Flemming", 7, [
            u(A.cuirassiers, "Garde du Corps"),
            u(A.dragoons, "Life Dragoons"),
            u(A.dragoons, "Goltz's Dragoons"),
            u(A.cuirassiers, "Elector's Cuirassiers"),
            u(A.cuirassiers, "Eichstädt's Cuirassiers"),
        ]),
         bde(A, "Schulenburg's first line", "Johann Matthias von der Schulenburg", 8, [
             *many(4, A.infantry, "Saxon and Polish Guards"),
             *many(2, A.infantry, "Elector's Regiment"),
             *many(2, A.infantry, "Beichlingen's Regiment"),
             *many(2, A.infantry, "Queen's Regiment"),
         ]),
         bde(A, "The second line of foot", None, 8, [
             *many(2, A.infantry, "Steinau's Regiment"),
             *many(2, A.infantry, "Görtz's Regiment"),
             *many(2, A.infantry, "Pistoris's Regiment"),
             *many(3, A.artillery, "The 12-pounders"),
             *many(2, A.artillery, "The regimental guns"),
         ]),
         bde(A, "Steinau's left wing", "Adam Heinrich von Steinau", 7, [
             u(A.cuirassiers, "Steinau's Cuirassiers"),
             u(A.cuirassiers, "Jordan's Cuirassiers"),
             u(A.cuirassiers, "Queen's Cuirassiers"),
             u(A.cuirassiers, "Horse Life Guard"),
             u(A.dragoons, "Milkau's Dragoons"),
             u(A.dragoons, "Crown Prince's Dragoons"),
         ])],
        SAXON_TROOPS,
        notes=[KLISZOW_EN + " One unit to each battalion and regiment of horse, of four to ten squadrons.",
               "Augustus commanded, and is rated 7, with Flemming and Steinau whose wings were beaten; Schulenburg is "
               "rated 8 for bringing the foot off the field. Trampe and Plessis led the left wing's lines under "
               "Steinau, Marschewitz and Beust the right's under Flemming.",
               "46 guns, half of them 12-pounders and half 4-pounder regimental guns: five units.",
               "The Saxon cuirassiers are more than the list's tenth: most of the Saxon horse were cuirassiers."],
        flag=SAXONY)

    poles = force(
        "kliszow-polish", A, "The Polish Crown Army", "Saxon",
        "Hetman Lubomirski's Crown Army, 6,500 to 6,800 men, nearly all horse, which arrived on the Saxon right as "
        "the battle began. Its winged hussars charged the Swedish left wing and were thrown back by its volleys; "
        "after that the Poles took little part, and left the field.",
        general(A, "Hieronim Lubomirski", 7),
        [bde(A, "Lubomirski's first line", "Hieronim Lubomirski", 7, [
            u(A.hussars, "King Augustus's Regiment"),
            u(A.hussars, "Prince August's Regiment"),
            u(A.hussars, "Hetman Lubomirski's Regiment"),
            u(A.hussars, "Jerzy Dominik Lubomirski's Regiment"),
            u(A.hussars, "Radziwiłł's Regiment"),
            u(A.hussars, "The Wallachian Regiment"),
        ]),
         bde(A, "Sieniawski's second line", "Adam Mikołaj Sieniawski", 7, [
             u(A.hussars, "Sieniawski's Regiment"),
             u(A.hussars, "Kątski's Regiment"),
             u(A.hussars, "Leszczyński's Regiment"),
             u(A.hussars, "Miączyński's Regiment"),
             u(A.hussars, "Potocki's Regiment"),
             u(A.hussars, "Sobieski's Regiment"),
         ]),
         bde(A, "The foot and guns", "Marcin Kątski", 8, [
             u(A.infantry, "Lubomirski's Hungarian Infantry and Kątski's mercenaries"),
             u(A.artillery, "The Crown Army's guns"),
         ])],
        POLISH_TROOPS,
        notes=["English Wikipedia names the Crown Army's twelve regiments of horse, from eight to thirteen squadrons, "
               "and its 560 to 600 foot and four or five guns. It gives the first line under Lubomirski and the second "
               "under Sieniawski but not which regiments stood in each: that split is ours.",
               "A force of Polish horse has far more Hussars than the list's share, and too little foot for its "
               "guns."],
        flag="/flags/poland.svg")
    return [swedes, saxons, poles], [{"label": "Swedish Uniforms in the Battle of Kliszow (tacitus.nu)",
                                      "url": TACITUS + "kliszow-swedes.htm"},
                                     {"label": "Saxon Uniforms in the Battle of Kliszow (tacitus.nu)",
                                      "url": TACITUS + "kliszow-saxons.htm"}]



# ─── Fraustadt, 13 February 1706 ──────────────────────────────────────────────────────────────────────────────

FRAUSTADT_SV = ("Swedish Wikipedia's account (after Sjöström's Fraustadt 1706) gives both armies battalion by battalion "
                "and squadron by squadron, with their commanders; tacitus.nu's order of battle agrees.")


def fraustadt():
    swedes = force(
        "fraustadt-swedish", S, "Rehnskiöld's Corps", SW,
        "The 9,400 men Rehnskiöld had to watch Poland's western border while the king shut the Russians up in "
        "Grodno: twelve battalions with squadrons of horse between them in the centre, and the dragoons on the "
        "wings. Outnumbered two to one, he lured Schulenburg onto open ground, broke through his centre and swung "
        "the dragoons round both flanks.",
        general(S, "Carl Gustaf Rehnskiöld", 8),
        [bde(S, "Mardefelt's right of the centre", "Arvid Axel Mardefelt", 8, [
            u(S.infantry, "Närke-Värmland Regiment (1)"),
            u(S.horse, "North Scanian Cavalry (1)"),
            u(S.infantry, "Närke-Värmland Regiment (2)"),
            u(S.horse, "North Scanian Cavalry (2)"),
            *many(3, S.infantry, "Södermanland Regiment"),
            *many(2, S.infantry, "Kronoberg Regiment"),
        ]),
         bde(S, "Sparre's left of the centre", "Axel Sparre", 8, [
             *many(3, S.infantry, "Västmanland Regiment"),
             u(S.horse, "Nyland Cavalry"),
             u(S.infantry, "Västerbotten Regiment (1)"),
             u(S.horse, "The Adelsfana"),
             u(S.infantry, "Västerbotten Regiment (2)"),
         ]),
         bde(S, "Krassow's dragoons, the right", "Ernst Detlof von Krassow", 8, [
             u(S.dragoons, "Life Dragoons"),
             u(S.dragoons, "Bremen Dragoons"),
             u(S.dragoons, "Pomeranian Dragoons"),
             u(S.dragoons, "The Vlach Regiment"),
         ]),
         bde(S, "Hummerhielm's dragoons, the left", "Alexander Hummerhielm", 8, [
             u(S.dragoons, "Scanian Dragoons"),
             u(S.dragoons, "Verden Dragoons"),
         ])],
        SWEDISH_TROOPS + " The Vlach light horse are Swedish Dragoons: the list has no light cavalry.",
        notes=[FRAUSTADT_SV + " One unit to each battalion and regiment of horse; the North Scanian Cavalry's eight "
               "squadrons stood in two bodies, each beside a Närke-Värmland battalion.",
               "Mardefelt and Sparre led the two halves of the centre; Kronoberg's two battalions in the middle are "
               "with Mardefelt here. The Pomeranian Dragoons' squadrons were spread behind the line, most of them "
               "behind the centre.",
               "There were no Swedish guns at Fraustadt.",
               "The Swedish Infantry and Horse are a little more than the list's shares, the Horse more than it allows "
               "beside the dragoons: as Rehnskiöld's corps was."])

    saxons = force(
        "fraustadt-saxon", A, "Schulenburg's Saxons", "Saxon",
        "The 13,700 Saxons Schulenburg led out of Saxony to crush Rehnskiöld before he could rejoin the king: "
        "nineteen battalions, Saxon, French and Swiss, drawn up behind chevaux de frise between two villages, with "
        "32 guns, and two corps of horse on the flanks. The horse fled almost without fighting, the line was "
        "surrounded, and thousands were taken.",
        general(A, "Johann Matthias von der Schulenburg", 7),
        [bde(A, "Droste's first infantry corps", "Johann Eberhard von Droste", 7, [
            *many(3, A.infantry, "Leibgarde zu Fuss"),
            u(A.grenadiers, "Leibgarde zu Fuss, grenadier battalion"),
            u(A.grenadiers, "Joyeuse's French grenadiers"),
            *many(2, A.infantry, "Malleraque's Swiss"),
            u(A.infantry, "Kurprinz Regiment (1st battalion)"),
            u(A.infantry, "Droste's battalion"),
            u(A.infantry, "Reibnitz's battalion"),
            *many(2, A.artillery, "Saxon guns"),
        ]),
         bde(A, "Zeidler's second infantry corps", "Hans Karl Dietrich von Zeidler", 7, [
             *many(2, A.infantry, "Queen's Regiment"),
             u(A.infantry, "Kurprinz Regiment (2nd battalion)"),
             *many(2, A.infantry, "Fürstenberg's Regiment"),
             u(A.infantry, "Venediger's battalion"),
             u(A.infantry, "Biron's battalion"),
             u(A.infantry, "Reuss's battalion"),
             u(A.infantry, "Wostromirsky's battalion"),
             *many(2, A.artillery, "More Saxon guns"),
         ]),
         bde(A, "The first corps of horse", "Christian Siegmund von Plötz", 7, [
             u(A.cuirassiers, "Chevaliergarde and Garde du Corps"),
             u(A.dragoons, "Bayreuth's Dragoons"),
             u(A.cuirassiers, "Cuirassier recruits"),
             u(A.dragoons, "Fürstenberg's Dragoons"),
             u(A.dragoons, "Wrangel's Dragoons"),
         ]),
         bde(A, "Dünewald's second corps of horse", "Ludwig von Dünewald", 7, [
             u(A.cuirassiers, "Beust's Cuirassiers"),
             u(A.dragoons, "Dünewald's Dragoons"),
             u(A.dragoons, "Goltz's Dragoons"),
             u(A.dragoons, "Jordan's Dragoons"),
             u(A.dragoons, "Flemming's Dragoons"),
             u(A.dragoons, "Winckel's dragoon recruits"),
         ])],
        SAXON_TROOPS + " The French and Guard grenadier battalions are Austrian Grenadiers, the Swiss Austrian "
        "Regular Infantry.",
        notes=[FRAUSTADT_SV + " One unit to each battalion and regiment of four squadrons; the Chevaliergarde and "
               "the Garde du Corps had a squadron each, one unit here.",
               "Schulenburg, wounded, got only part of his foot away: every commander is rated 7. Lützelburg led the "
               "first corps of horse with Plötz. Swedish Wikipedia and tacitus.nu differ over whether Goltz's "
               "Dragoons stood in the first corps of horse or the second: they are in the second here.",
               "32 guns: four units, two with each infantry corps.",
               "The Saxon horse had more cuirassiers and dragoons than the list's shares."],
        flag=SAXONY)

    russians = force(
        "fraustadt-russian", R, "The Russian Auxiliary Corps", "Saxon",
        "The ten battalions of Russians Peter had lent Augustus, 6,300 men, on Schulenburg's left by Röhrsdorf, told "
        "to turn their green coats inside out to look like Saxons. Rehnskiöld led the attack on them himself; the "
        "North Scanian horse broke in through the chevaux de frise behind Närke-Värmland, and few Russians were given "
        "quarter.",
        general(R, "Georg Günther von der Goltz", 7),
        [bde(R, "The Russian line", None, 6, [
            *many(3, R.infantry, "Patkul's Regiment"),
            u(R.garrison, "Cadeus's Streltsy"),
            u(R.infantry, "Holstein's battalion"),
            u(R.infantry, "Bilits's battalion"),
            u(R.infantry, "Belling's battalion"),
            u(R.infantry, "Schöpping's battalion"),
            u(R.infantry, "Gulits's battalion"),
            u(R.infantry, "Arnstedt's battalion"),
        ])],
        RUSSIAN_TROOPS + " The small streltsy battalion is a Russian Garrison Regiment.",
        notes=[FRAUSTADT_SV + " tacitus.nu's page on the auxiliary corps, after Sjöström, gives the same ten "
               "battalions; Patkul's three included a grenadier battalion.",
               "Five battalions stood in the front line, three in reserve and two facing Röhrsdorf; the sources don't "
               "say which, so they are one brigade, rated 6 for how quickly it was overrun.",
               "A corps of foot alone has more Russian Infantry than the list's share."],
        flag=RUSSIA)
    return [swedes, saxons, russians], [
        wiki_source("Slaget vid Fraustadt", "sv"),
        {"label": "Swedish Uniforms in the Battle of Fraustadt (tacitus.nu)", "url": TACITUS + "fraustadt-swedes.htm"},
        {"label": "Saxon Uniforms in the Battle of Fraustadt (tacitus.nu)", "url": TACITUS + "fraustadt-saxons.htm"},
        {"label": "Russian Auxiliary Corps in Saxon Service 1704-1706 (tacitus.nu)",
         "url": TACITUS + "russian-auxiliaries.htm"}]



# ─── Helsingborg, 10 March 1710 ───────────────────────────────────────────────────────────────────────────────

HELSINGBORG_SV = ("Swedish Wikipedia's account gives both armies regiment by regiment, by wing and line, with their "
                  "commanders; tacitus.nu's order of battle gives each regiment's squadrons and battalions.")
DANISH_TROOPS = (STAND_IN + " The Danish horse, who still wore the cuirass, are Austrian Cuirassiers; the Foot Guards "
                 "and the Grenadier Corps Austrian Grenadiers; and the national (militia) regiments Austrian Regular "
                 "Infantry with the Reichsarmee's Untested upgrade.")


def helsingborg():
    untested = "reichsarmee-untested-infantry"
    swedes = force(
        "helsingborg-swedish", S, "Stenbock's Army", SW,
        "The army Stenbock raised in Scania in the winter after Poltava, half of it new regiments and most of the "
        "foot armed with muskets alone: 22 battalions in two lines in the centre and 60 squadrons on the wings. It "
        "came on the Danes from the north out of the fog; Burensköld's horse won the long cavalry fight on the "
        "left, and the centre drove the Danish foot back into Helsingborg.",
        general(S, "Magnus Stenbock", 8),
        [bde(S, "Meijerfelt's right wing", "Johan August Meijerfelt", 8, [
            u(S.horse, "Queen Dowager's Life Regiment of Horse"),
            u(S.horse, "Uppland Third- and Fifth-Man Cavalry"),
            u(S.horse, "The Adelsfana"),
            u(S.horse, "Life Regiment of Horse"),
            u(S.horse, "Småland Cavalry"),
        ]),
         bde(S, "Sparrfelt's first line, the right", "Anders Sparrfelt", 8, [
             *many(2, S.infantry, "Älvsborg Regiment"),
             *many(2, S.infantry, "Kronoberg Regiment"),
             *many(2, S.infantry, "Jönköping Regiment"),
         ]),
         bde(S, "Palmqvist's first line, the left", "Magnus Palmqvist", 8, [
             *many(2, S.infantry, "Saxon Regiment"),
             *many(2, S.garrison, "Uppland Fifth-Man Regiment"),
             *many(2, S.garrison, "Småland Fifth-Man Regiment"),
         ]),
         bde(S, "van der Noth's second line", "Lamoral van der Noth", 8, [
             *many(2, S.infantry, "Uppland Regiment"),
             *many(2, S.infantry, "Kalmar Regiment"),
             *many(2, S.infantry, "Västmanland Regiment"),
             *many(2, S.infantry, "Östergötland Regiment"),
             *many(2, S.infantry, "Södermanland Regiment"),
             *many(4, S.artillery, "The guns"),
         ]),
         bde(S, "Burensköld's left wing", "Jacob Burensköld", 8, [
             u(S.horse, "Västergötland Third-Man Cavalry"),
             u(S.horse, "Östergötland Cavalry"),
             u(S.horse, "Västergötland Cavalry"),
             u(S.dragoons, "Småland Hussars"),
             u(S.horse, "Östergötland Cavalry (two more squadrons)"),
             u(S.horse, "Scanian Third- and Fifth-Man Cavalry"),
         ])],
        SWEDISH_TROOPS + " The Uppland and Småland fifth-man regiments of foot, raised that winter, are Swedish "
        "Garrison Regiments; most of the other foot was newly raised too. The Småland Hussars are Swedish Dragoons: "
        "the list has no light horse.",
        notes=[HELSINGBORG_SV + " One unit to each battalion and regiment of horse, of two to eight squadrons.",
               "Stenbock led the centre himself. Its first line had four commanders of three battalions each, "
               "Sparrfelt, Taube, Palmqvist and Hugo Hamilton: here they are two brigades, under Sparrfelt and "
               "Palmqvist.",
               "32 guns and 2 howitzers, most of them regimental guns: four units.",
               "Helsingborg was won by more horse than the list allows, and few dragoons: the Swedish Horse are far "
               "beyond its share."])

    danes = force(
        "helsingborg-danish", A, "Rantzau's Danes", "Danish",
        "The Danish army that had landed in Scania the autumn before, 14,000 men, many of them veterans of the War of "
        "the Spanish Succession, under Rantzau since Reventlow fell ill. Drawn up north-east of Helsingborg facing the "
        "wrong way, it turned to meet Stenbock, left its strong position by mistake, and was driven back into the "
        "town after a hard fight.",
        general(A, "Jørgen Rantzau", 7),
        [bde(A, "Rodsteen's right wing", "Christian Rodsteen", 7, [
            u(A.dragoons, "Life Regiment of Dragoons"),
            *many(2, A.infantry, "Prince Christian's Regiment"),
            u(A.cuirassiers, "Horse Guards"),
            u(A.cuirassiers, "1st Zealand Cavalry"),
            u(A.dragoons, "Zealand-Funen National Dragoons (three squadrons)"),
        ]),
         bde(A, "Eickstedt's first line of foot", "Valentin von Eickstedt", 7, [
             *many(2, A.grenadiers, "Foot Guards"),
             *many(2, A.infantry, "Queen's Life Regiment"),
             *many(2, A.infantry, "Funen Regiment"),
             *many(2, A.infantry, "Jutland Regiment"),
             *many(2, A.grenadiers, "Grenadier Corps"),
         ]),
         bde(A, "The second line of foot", None, 7, [
             *many(2, A.infantry, "Prince of Hesse's Regiment"),
             *many(2, A.infantry, "East Zealand National Regiment", untested),
             u(A.infantry, "West Zealand National Regiment", untested),
             u(A.infantry, "Lolland National Regiment", untested),
             *many(2, A.artillery, "The guns"),
         ]),
         bde(A, "Dewitz's left wing", "Frantz Joachim von Dewitz", 8, [
             u(A.cuirassiers, "3rd Zealand Cavalry"),
             u(A.cuirassiers, "2nd Funen Cavalry"),
             u(A.cuirassiers, "1st Funen Cavalry"),
             u(A.cuirassiers, "1st Jutland Cavalry"),
             *many(2, A.infantry, "Marine Regiment"),
             u(A.dragoons, "Bülow's Dragoons"),
             *many(2, A.infantry, "Lepel's Regiment"),
             u(A.dragoons, "Zealand-Funen National Dragoons (three more squadrons)"),
             *many(2, A.artillery, "The battery on Ringstorp hill"),
         ])],
        DANISH_TROOPS,
        notes=[HELSINGBORG_SV + " One unit to each battalion and regiment of horse, of two to six squadrons. Swedish "
               "Wikipedia puts Lepel's Regiment in the centre's second line, tacitus.nu on the left wing: it is with "
               "the left wing here.",
               "With fewer horse than the Swedes, the Danes put foot on both wings. Rantzau led the centre with "
               "Eickstedt; Reventlow thought Rodsteen too anxious to lead men, and his wing was beaten: he is rated "
               "7, the list's lowest. Dewitz, whom Reventlow called the only real leader he had been given, is rated 8.",
               "32 guns, the heavier ones on Ringstorp hill with the left wing: four units.",
               "The Danish horse are more than the list's tenth of cuirassiers."],
        flag=DENMARK)
    return [swedes, danes], [
        wiki_source("Slaget vid Helsingborg", "sv"),
        {"label": "Swedish Uniforms in the Battle of Helsingborg (tacitus.nu)", "url": TACITUS + "helsingborg-swedes.htm"},
        {"label": "Danish Uniforms in the Battle of Helsingborg (tacitus.nu)", "url": TACITUS + "helsingborg-danes.htm"}]



# ─── Gadebusch, 20 December 1712 ──────────────────────────────────────────────────────────────────────────────

GADEBUSCH_TACITUS = ("tacitus.nu's order of battle, after the Danish General Staff's history and Scheel's plan of the "
                     "battle, gives every regiment's squadrons and battalions line by line; Swedish Wikipedia's list of "
                     "the Swedish regiments agrees.")


def gadebusch():
    untested = "reichsarmee-untested-infantry"
    swedes = force(
        "gadebusch-swedish", S, "Stenbock's Army", SW,
        "The army Stenbock shipped to Pomerania to save Stralsund, 14,000 men who had lost their supplies to the "
        "Danish fleet. Marching west into Mecklenburg, it caught the Danes at Wakenstädt before the Russians could "
        "join them. Cronstedt's 30 guns went forward ahead of the foot and pinned the Danish line; the Swedish horse "
        "turned the Danish left.",
        general(S, "Magnus Stenbock", 8),
        [bde(S, "Dücker's left wing", "Carl Gustaf Dücker", 8, [
            u(S.dragoons, "Pomeranian Dragoons"),
            u(S.horse, "Queen Dowager's Life Regiment of Horse"),
            u(S.horse, "Pomeranian Cavalry"),
            *many(2, S.dragoons, "Verden Dragoons"),
        ]),
         bde(S, "Cronstedt's guns", "Carl Cronstedt", 8, [
             *many(4, S.artillery, "The Artillery Regiment"),
             u(S.infantry, "Elbing Regiment (1st battalion), guarding the guns"),
         ]),
         bde(S, "The first line of foot", None, 8, [
             u(S.infantry, "Elbing Regiment (2nd battalion)"),
             u(S.infantry, "Stralsund Regiment"),
             *many(2, S.infantry, "Närke-Värmland Regiment"),
             *many(2, S.infantry, "Västmanland Regiment"),
         ]),
         bde(S, "The second line of foot", None, 8, [
             u(S.infantry, "Dalarna Regiment (1st battalion)"),
             *many(2, S.infantry, "Västgöta-Dal Regiment"),
             u(S.infantry, "Östergötland Regiment (1st battalion)"),
             *many(2, S.infantry, "Älvsborg Regiment"),
         ]),
         bde(S, "The third line of foot", None, 8, [
             u(S.infantry, "Dalarna Regiment (2nd battalion)"),
             *many(2, S.infantry, "Hälsinge Regiment"),
             u(S.infantry, "Östergötland Regiment (2nd battalion)"),
             *many(2, S.infantry, "Södermanland Regiment"),
         ]),
         bde(S, "The right wing", None, 8, [
             u(S.horse, "Bremen Cavalry"),
             u(S.horse, "Västgöta Cavalry"),
             u(S.dragoons, "Bassewitz's Dragoons"),
             u(S.dragoons, "Bremen Dragoons"),
         ]),
         bde(S, "Marschalk's group", "Carl Gustaf von Marschalk", 8, [
             u(S.dragoons, "Bassewitz's Dragoons (two more squadrons)"),
             u(S.dragoons, "Bremen Dragoons (five more squadrons)"),
         ])],
        SWEDISH_TROOPS,
        notes=[GADEBUSCH_TACITUS + " One unit to each battalion, and to each regiment's squadrons in a wing or "
               "group, two to eight; the Verden Dragoons' ten squadrons stood in two halves, two units.",
               "Dücker led the left wing, and was shot in the face; the sources don't name the commanders of the "
               "right wing or the three lines of foot, which were three because the ground was narrow. The third "
               "line was to split and lengthen the first.",
               "30 guns: four units, with the Elbing battalion that went forward with them.",
               "The Swedish Infantry and Horse are a little more than the list allows: as Stenbock's army was."],
        missing=[("Part of the Pomeranian Dragoons, and perhaps Smiegelski's Polish dragoons",
                  "guarding the baggage")])

    danes = force(
        "gadebusch-danish", A, "The Danish Army", "Danish",
        "The Danish army of 16,000 that had come east from Hamburg, drawn up at Wakenstädt to meet Stenbock from the "
        "south, with its horse in two long lines in front and the foot behind after a regrouping just before the "
        "battle. The Guards and the Marine Regiment went forward to fight beside the guns; the horse on the left gave "
        "way first, and the rest followed as the light failed.",
        general(A, "Frederick IV", 7),
        [bde(A, "Bülow's horse, the left", "Reimar Hans von Bülow", 7, [
            *many(2, A.dragoons, "Bülow's Dragoons"),
            u(A.cuirassiers, "1st Jutland Cavalry"),
            u(A.cuirassiers, "1st Funen Cavalry"),
            u(A.cuirassiers, "3rd Zealand Cavalry"),
            u(A.cuirassiers, "Jutland National Cuirassiers"),
        ]),
         bde(A, "The horse on the right", None, 7, [
             u(A.cuirassiers, "2nd Funen Cavalry"),
             u(A.cuirassiers, "Dewitz's Cuirassiers"),
             u(A.cuirassiers, "Horse Guards"),
             u(A.dragoons, "Life Regiment of Dragoons"),
             u(A.cuirassiers, "Brockdorff's Cuirassiers"),
             u(A.cuirassiers, "1st Zealand Cavalry"),
         ]),
         bde(A, "Scholten's first line of foot", "Jobst von Scholten", 7, [
             *many(2, A.grenadiers, "Grenadier Corps"),
             *many(2, A.infantry, "Arnold's Regiment"),
             *many(2, A.infantry, "Friis's Regiment"),
             *many(2, A.infantry, "Marine Regiment"),
             *many(2, A.grenadiers, "Foot Guards"),
             *many(2, A.artillery, "The guns"),
         ]),
         bde(A, "The second line of foot", None, 7, [
             u(A.infantry, "Prince Christian's Regiment"),
             *many(2, A.infantry, "Zepelin's Regiment"),
             u(A.infantry, "Kragh's Regiment"),
             u(A.infantry, "Viborg National Militia", untested),
             u(A.infantry, "Århus National Militia", untested),
             u(A.infantry, "Staffeldt's Regiment"),
             u(A.infantry, "Queen's Life Regiment"),
         ])],
        DANISH_TROOPS,
        notes=[GADEBUSCH_TACITUS + " One unit to each battalion and regiment of horse, of three to six squadrons; "
               "Bülow's Dragoons had three squadrons in each line.",
               "Frederick IV was with the army, but Jobst von Scholten led it: he has the first line of foot here. "
               "tacitus.nu doesn't say where the left wing of horse ended and the right began; the split is ours. "
               "Bülow was killed; Daa, killed too, and Mörner, captured, were among the generals.",
               "13 guns: two units.",
               "The Queen's Life Regiment was in such poor state that it brought only one battalion, in red, grey and "
               "captured Swedish blue coats.",
               "The Danish horse are well beyond the list's tenth of cuirassiers."],
        flag=DENMARK)

    saxons = force(
        "gadebusch-saxon", A, "Flemming's Saxon Horse", "Danish",
        "The 3,500 Saxon cuirassiers and dragoons Flemming brought on ahead of the Russians, who reached Wakenstädt "
        "in the middle of the morning and formed a third line behind the Danish horse. Most of them went to the "
        "Danish right, where their charges were thrown back.",
        general(A, "Jacob Heinrich von Flemming", 7),
        [bde(A, "Flemming's horse", "Jacob Heinrich von Flemming", 7, [
            u(A.dragoons, "Weissenfels's Dragoons"),
            u(A.dragoons, "Brause's Dragoons"),
            u(A.cuirassiers, "Queen's Cuirassiers"),
            u(A.cuirassiers, "Johnston's Cuirassiers"),
            u(A.cuirassiers, "Kurprinz Cuirassiers"),
            u(A.cuirassiers, "Prince Alexander's Cuirassiers"),
            u(A.dragoons, "Baudissin's Dragoons"),
            u(A.dragoons, "Bayreuth's Dragoons"),
        ])],
        SAXON_TROOPS,
        notes=[GADEBUSCH_TACITUS + " One unit to each regiment of four squadrons.",
               "A force of horse alone has far more cuirassiers and dragoons than the list's shares, and no foot."],
        flag=SAXONY)
    return [swedes, danes, saxons], [
        wiki_source("Slaget vid Gadebusch", "sv"),
        {"label": "Battle of Gadebusch (tacitus.nu)", "url": TACITUS + "gadebusch.htm"},
        {"label": "Swedish Uniforms in the Battle of Gadebusch (tacitus.nu)", "url": TACITUS + "gadebusch-swedes.htm"},
        {"label": "Danish and Saxon Uniforms in the Battle of Gadebusch (tacitus.nu)",
         "url": TACITUS + "gadebusch-danes.htm"}]



# ─── The Düna, 19 July 1701 ───────────────────────────────────────────────────────────────────────────────────

DUNA_SV = "Swedish Wikipedia's account gives both armies regiment by regiment, with the commanders of each."


def duna():
    swedes = force(
        "duna-swedish", S, "Charles XII's First Wave", SW,
        "The 7,000 Swedes who crossed the Düna from Riga in boats under cover of smoke, with floating batteries "
        "beside them: fifteen battalions, five small squadrons and six regimental guns, led by the king himself. "
        "They held their bridgehead against three Saxon counter-attacks and took the enemy's guns before the rest "
        "of the army could come over.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "The Guards and Dalarna", None, 8, [
            *many(4, S.guards, "Life Guards"),
            *many(2, S.infantry, "Dalarna Regiment"),
            u(S.artillery, "The six regimental guns"),
        ]),
         bde(S, "Uppland, Västerbotten and Hälsinge", None, 8, [
             *many(2, S.infantry, "Uppland Regiment"),
             *many(2, S.infantry, "Västerbotten Regiment"),
             u(S.infantry, "Hälsinge Regiment"),
         ]),
         bde(S, "Närke-Värmland and Västmanland", None, 8, [
             *many(2, S.infantry, "Närke-Värmland Regiment"),
             *many(2, S.infantry, "Västmanland Regiment"),
         ]),
         bde(S, "Rehnskiöld's horse", "Carl Gustaf Rehnskiöld", 8, [
             u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
             u(S.horse, "Life Regiment of Horse (200 men)"),
             u(S.dragoons, "Life Dragoons (200 men)"),
         ])],
        SWEDISH_TROOPS,
        notes=[DUNA_SV + " One unit to each battalion; the horse, 535 men in five squadrons, are three small units.",
               "Liewen commanded the foot, with Maidel, Stenbock and Posse under him; the sources don't say which of "
               "them led which regiments, so the brigades here have no commanders of their own.",
               "Siöblad's batteries and the floating batteries fired from the river and the Riga bank, and the rest "
               "of the army crossed after the battle: they aren't here.",
               "More Guards and Swedish Infantry than the list allows, and more horse than dragoons: as the first wave "
               "was."],
        missing=[("Östergötland Cavalry and Riga's Governor's Regiment", "crossed late, to take the last Saxon "
                  "redoubts")])

    saxons = force(
        "duna-saxon", A, "Steinau's Saxons", "Saxon",
        "The 9,000 Saxons who held the south bank of the Düna opposite Riga, in two lines on the Spilwe meadows "
        "behind a chain of redoubts. Paijkull sent his men at the Swedish bridgehead at once, before Steinau came up "
        "with the rest; three attacks failed, and Paijkull, Steinau and Kettler were all wounded.",
        general(A, "Adam Heinrich von Steinau", 7),
        [bde(A, "Paijkull's horse", "Otto Arnold Paijkull", 8, [
            u(A.cuirassiers, "Life Regiment"),
            u(A.dragoons, "Life Dragoons"),
            u(A.cuirassiers, "Queen's Regiment"),
            u(A.cuirassiers, "Elector's Regiment"),
            u(A.cuirassiers, "Kurprinz Regiment"),
            u(A.cuirassiers, "Steinau's Regiment"),
        ]),
         bde(A, "The foot", "Ferdinand Kettler", 7, [
             u(A.infantry, "Polish Guards"),
             u(A.infantry, "Saxon Guards"),
             u(A.infantry, "German Guards"),
             u(A.infantry, "Queen's Guards"),
             u(A.infantry, "Elector's Regiment"),
             u(A.infantry, "Kurprinz Regiment"),
             u(A.infantry, "Tiesenhausen's Regiment"),
             u(A.infantry, "Tijlauw's battalion"),
             u(A.artillery, "The battery at Krämershof"),
             u(A.artillery, "The Garras redoubt"),
         ])],
        SAXON_TROOPS,
        notes=[DUNA_SV + " It gives twelve squadrons and ten battalions, and names six regiments of horse and eight "
               "of foot: one unit each.",
               "Paijkull led the 2,000 foot and 1,500 horse at Krämershof who made the first attacks; Kettler, the "
               "other lieutenant general, has the foot here. That split is ours.",
               "Nine guns stood at the crossing, in the battery and the Garras redoubt: two units. The Swedes "
               "took 36 in all.",
               "The Saxon cuirassiers are more than the list's tenth."],
        missing=[("Repnin's 24 Russian battalions, 10,000 men", "in reserve; they fell back without fighting")],
        flag=SAXONY)
    return [swedes, saxons], [wiki_source("Slaget vid Düna", "sv")]


# ─── Erastfer, 9 January 1702 ─────────────────────────────────────────────────────────────────────────────────

def erastfer():
    swedes = force(
        "erastfer-swedish", S, "Schlippenbach's Livonian Corps", SW,
        "The small field army left to hold Livonia when Charles XII went south: three battalions, a battalion of "
        "land militia, three regiments of horse and dragoons, the Estonian Adelsfana and six guns, gathered at "
        "Erastfer when Sheremetev crossed the frozen Lake Peipus. Twice it drove back the Russian vanguard, and the "
        "foot held at the guns and a crossroads until the Russian artillery came up. Then the horse panicked and "
        "fled, and the foot and guns, left behind, were destroyed.",
        general(S, "Wolmar Anton von Schlippenbach", 7),
        [bde(S, "The foot and guns", None, 7, [
            u(S.infantry, "Skytte's battalion"),
            u(S.infantry, "Stackelberg's battalion"),
            u(S.infantry, "Liewen's battalion"),
            u(S.garrison, "Plater's Sangaste land battalion"),
            u(S.artillery, "Sonnenberg's six guns"),
        ]),
         bde(S, "The horse", "Fritz Wachtmeister", 7, [
             u(S.dragoons, "Livonian Dragoons"),
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.horse, "Karelian Cavalry"),
             u(S.horse, "Estonian Adelsfana"),
         ])],
        SWEDISH_TROOPS + " The land battalion, militia, is a Swedish Garrison Regiment.",
        notes=["Estonian Wikipedia lists the Swedish units, after Kelch's Livonian chronicle and the regimental "
               "histories, with their commanders: 2,200 men, or 1,600 to 2,000 in the fight by Kelch's count. One "
               "unit to each battalion and regiment.",
               "Kelch calls the dragoons Erik Gustaf Stenbock's: they fought bravely under Major Horn when the rest "
               "of the horse broke. Wachtmeister led the Adelsfana; he and Schlippenbach tried and failed to rally "
               "the horse, and both are rated 7 for it.",
               "Three units of Swedish Horse to one of dragoons, beyond the list's share: as Schlippenbach's "
               "corps was."],
        missing=[("Campenhausen's regiment", "waiting at Sangaste, it never reached the battle"),
                 ("Reinhold von Liewen's 300 horse", "cut off and taken before the battle")])

    russians = force(
        "erastfer-russian", R, "Sheremetev's Army", RU,
        "The 18,800 men Sheremetev led into Livonia at the turn of the year, in three columns: the dragoons and "
        "irregular horse, the Pskov column with Obidovsky's Cossacks, and Chambers's foot. The horse forced the "
        "fight on Schlippenbach at the Aa crossing and was beaten off, until the foot and guns came up and the "
        "Swedes broke: Russia's first victory of the war.",
        general(R, "Boris Sheremetev", 8),
        [bde(R, "Sheremetev's column", None, 8, [
            u(R.dragoons, "Kropotov's Dragoons"),
            u(R.dragoons, "Gulits's Dragoons"),
            u(R.dragoons, "Shenshin's Dragoons"),
            u(R.dragoons, "Lvov's Dragoons"),
            u(R.dragoons, "Korsak's Smolensk gentry and reiters"),
            *many(2, R.cossacks, "Shidlovsky's Cossacks, Tatars and Kalmyks"),
        ]),
         bde(R, "Bukhvostov's column", "Vasily Bukhvostov", 7, [
             u(R.dragoons, "Novikov's Dragoons"),
             *many(6, R.cossacks, "Obidovsky's Cossacks"),
         ]),
         bde(R, "Chambers's column", "Ivan Chambers", 8, [
             u(R.dragoons, "Meshchersky's Dragoons (half the regiment)"),
             u(R.infantry, "Lim's Regiment"),
             u(R.infantry, "Aigustov's Regiment"),
             u(R.infantry, "von Schwenden's Regiment"),
             u(R.infantry, "Angler's Regiment"),
             u(R.infantry, "Tolbukhin's Regiment"),
             u(R.infantry, "Tyrtov's Regiment"),
             u(R.infantry, "Scharf's Regiment"),
             u(R.garrison, "Kozadavlev's Streltsy"),
             u(R.garrison, "Vestov's Streltsy"),
             *many(3, R.artillery, "Goshka's guns"),
         ])],
        RUSSIAN_TROOPS + " The streltsy regiments are Russian Garrison Regiments; Korsak's Smolensk gentry and "
        "reiters, regular horse of the old kind, are Russian Dragoons.",
        notes=["Russian Wikipedia's account, after Bespalov and Paali, gives Sheremetev's three columns regiment by "
               "regiment, 4,225, 4,540 and 8,213 men. One unit to each regiment of dragoons or foot, and to each 600 "
               "or so Cossacks.",
               "Colonel Goshka's artillery had a mortar, three howitzers and sixteen guns: three units.",
               "Far more Cossacks and horse, and less foot, than the list allows: over 6,000 of the army were irregular "
               "horse."],
        missing=[("Nazimov's vanguard, 661 men, and the Novgorod gentry", "too few for units of their own")])
    return [swedes, russians], [wiki_source("Битва при Эрестфере", "ru"),
                                wiki_source("Erastvere lahing", "et")]


# ─── Hummelshof, 29 July 1702 ─────────────────────────────────────────────────────────────────────────────────

def hummelshof():
    swedes = force(
        "hummelshof-swedish", S, "Schlippenbach's Livonian Corps", SW,
        "Schlippenbach's corps for the defence of Livonia, most of it horse, with a little foot, the land militia and "
        "17 guns. It fell on Sheremetev's vanguard at Hummelshof and drove it back, taking some of its guns, but "
        "the Swedish horse got away from the foot in the pursuit, and when the Russian dragoons and foot came up the "
        "foot was surrounded and cut to pieces.",
        general(S, "Wolmar Anton von Schlippenbach", 7),
        [bde(S, "The horse", None, 7, [
            *many(5, S.horse, "Livonian and Estonian horse"),
        ]),
         bde(S, "The dragoons", None, 7, [
             *many(3, S.dragoons, "Livonian dragoons"),
         ]),
         bde(S, "The foot and guns", None, 7, [
             *many(3, S.infantry, "Swedish foot"),
             u(S.garrison, "The land militia"),
             *many(2, S.artillery, "The guns"),
         ])],
        SWEDISH_TROOPS + " The land militia is a Swedish Garrison Regiment.",
        notes=["Swedish Wikipedia gives the corps as 2,700 horse, 1,700 dragoons and 1,300 foot with 17 guns; Russian "
               "Wikipedia, after Bespalov and Paali, adds 500 to 600 land militia and some volunteers. Neither names "
               "the regiments, so the units here are named for what they were: one to each 600 or so men.",
               "Rated 7 for the commanders who let their horse leave the foot behind.",
               "Far more Swedish Horse, and less foot, than the list allows, and more guns for the foot it had: "
               "Schlippenbach's corps was mostly horse."],
        missing=[("300 to 500 volunteers", "who all ran")])

    russians = force(
        "hummelshof-russian", R, "Sheremetev's Army", RU,
        "The part of Sheremetev's army that fought at Hummelshof: the vanguard of dragoons and irregular horse that "
        "Schlippenbach first drove back, the dragoons of Bauer and Werden who came up to stop him, and the foot whose "
        "fresh battalions went round the Swedish flanks.",
        general(R, "Boris Sheremetev", 8),
        [bde(R, "The vanguard", None, 7, [
            u(R.dragoons, "Kropotov's Dragoons"),
            u(R.dragoons, "Poluektov's Dragoons"),
            u(R.dragoons, "Vadbolsky's Dragoons"),
            *many(2, R.cossacks, "Kalmyks, Tatars and Cossacks"),
            u(R.artillery, "The vanguard's guns"),
        ]),
         bde(R, "Bauer's dragoons", "Rudolph Felix Bauer", 8, [
             u(R.dragoons, "Bauer's Dragoons"),
             u(R.dragoons, "Werden's Dragoons"),
         ]),
         bde(R, "The foot", None, 8, [
             *many(2, R.infantry, "Lim's (Lefortovo) Regiment"),
             *many(2, R.infantry, "Aigustov's Regiment"),
             *many(2, R.infantry, "von Delden's Regiment"),
         ])],
        RUSSIAN_TROOPS,
        notes=["Russian Wikipedia's account names the regiments that fought, but not their strengths, nor the rest of "
               "the army of 16,000 to 30,000 that Sheremetev had on the march. One unit to each regiment of dragoons, "
               "two to each of foot.",
               "The Swedes took five or six of the vanguard's guns: one unit. Colonels Poluektov and Lim were killed."],
        missing=[("The rest of Sheremetev's army", "on the march behind; Russian Wikipedia doesn't name it")])
    return [swedes, russians], [wiki_source("Сражение при Гуммельсгофе", "ru"),
                                wiki_source("Slaget vid Hummelshof", "sv")]


# ─── Pułtusk, 1 May 1703 ──────────────────────────────────────────────────────────────────────────────────────

def pultusk():
    swedes = force(
        "pultusk-swedish", S, "Charles XII's Horse", SW,
        "The 3,000 horse Charles XII rode out of Warsaw with, leaving the foot and guns behind, to catch Steinau's "
        "Saxon cavalry at Pułtusk. The Saxons fell back into the town on its island in the Narew; Buchwaldt's men "
        "rode over the bridge on the heels of the last Saxon squadron, and the rest of the horse streamed in after "
        "them.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "The king's horse", "Jakob Spens", 8, [
            u(S.horse, "The Drabants", "determined-charge-horse", "tough-fighters-horse"),
            *many(2, S.horse, "Life Regiment of Horse"),
        ]),
         bde(S, "Buchwaldt's horse", "Christian Albrecht von Buchwaldt", 8, [
             u(S.horse, "North Scanian Cavalry"),
         ]),
         bde(S, "Ridderhielm's reserve", "Hans Isak Ridderhielm", 8, [
             *many(2, S.dragoons, "Scanian Dragoons"),
         ])],
        SWEDISH_TROOPS,
        notes=["Swedish Wikipedia lists the regiments: the Drabants (two squadrons, under Arvid Horn), the Life "
               "Regiment of Horse (ten, under Spens), the North Scanian Cavalry (six, under Buchwaldt) and the "
               "Scanian Dragoons (eight, in reserve under Ridderhielm). Some 26 squadrons and 3,000 men: one unit to "
               "each 600 or so.",
               "Its account calls Buchwaldt's men dragoons; its list makes them the North Scanian Cavalry, and so "
               "they are here.",
               "A force of horse alone, with far more Swedish Horse than the list allows."])
    return [swedes], [wiki_source("Slaget vid Pułtusk", "sv")]



# ─── Gemauerthof, 26 July 1705 ────────────────────────────────────────────────────────────────────────────────

def gemauerthof():
    swedes = force(
        "gemauerthof-swedish", S, "Lewenhaupt's Courland Army", SW,
        "The army Lewenhaupt kept to hold Courland and cover Riga, about 8,000 men, most of them horse and dragoons, "
        "with third-man regiments, detachments of the Riga garrison and 17 guns. Drawn up between a marsh and the "
        "Schwedt, it advanced when Sheremetev came on late in the day; the left wing's horse was routed, but the "
        "rest crossed the stream and drove the Russians off.",
        general(S, "Adam Ludwig Lewenhaupt", 8),
        [bde(S, "The foot", None, 8, [
            *many(2, S.infantry, "Hälsinge Regiment"),
            u(S.garrison, "Uppland Third-Man Regiment"),
            u(S.garrison, "Småland Third-Man Regiment"),
            u(S.garrison, "Närke-Värmland Third-Man Regiment"),
            *many(2, S.garrison, "Detachments of the Riga garrison"),
            *many(2, S.artillery, "The Artillery Regiment"),
        ]),
         bde(S, "The horse", None, 8, [
             u(S.horse, "Livonian and Estonian Adelsfanor"),
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.horse, "Nyland and Tavastehus Cavalry"),
             u(S.horse, "Viborg Cavalry"),
         ]),
         bde(S, "The dragoons", None, 8, [
             u(S.dragoons, "Uppland Reserve Dragoons"),
             u(S.dragoons, "Schreiterfeldt's Dragoons"),
             u(S.dragoons, "Skog's Dragoons"),
             u(S.dragoons, "Karelian Dragoons"),
             u(S.dragoons, "The Vlach Regiment"),
         ])],
        SWEDISH_TROOPS + " The third-man regiments and the Riga garrison's men are Swedish Garrison Regiments; the "
        "Vlach light horse are Swedish Dragoons, as the list has no light horse.",
        notes=["Swedish and Russian Wikipedia list the regiments with their strengths, from 150 to 900 men. One unit "
               "to each, two to the Hälsinge Regiment's 900 and the garrison's 1,000.",
               "The army stood in two lines, foot in the centre and horse on the wings, with guns along the line; "
               "the sources don't say which regiments stood on which wing, so the horse and dragoons are a brigade "
               "each.",
               "17 guns: two units.",
               "More Swedish Horse than the list allows beside so few dragoon regiments, and more Garrison "
               "Regiments than foot of the line: as Lewenhaupt's army was."],
        missing=[("The North Scanian Cavalry and Swedish Adelsfana, 150 men, and Kaulbars's Ösel dragoon squadron, "
                  "200", "too few for units of their own")])

    russians = force(
        "gemauerthof-russian", R, "Sheremetev's Light Corps", RU,
        "The 'light corps' Sheremetev took down the Düna to cut Lewenhaupt off from Riga: 9,500 dragoons in three "
        "brigades under Rosen and 2,500 foot riding on horses, with 16 guns. Its horse routed the Swedish left and "
        "plundered the baggage, but when the Swedes came over the stream together the Russians gave way, and "
        "Sheremetev himself was wounded.",
        general(R, "Boris Sheremetev", 7),
        [bde(R, "Chambers's mounted foot", "Ivan Chambers", 8, [
            u(R.infantry, "Schönbeck's Regiment"),
            u(R.infantry, "Lang's Regiment"),
            u(R.infantry, "Povishev's Regiment"),
            *many(2, R.artillery, "The guns"),
        ]),
         bde(R, "Bauer's brigade", "Rudolph Felix Bauer", 8, [
             u(R.dragoons, "Bauer's Dragoons"),
             u(R.dragoons, "Meshchersky's Dragoons"),
             u(R.dragoons, "Grigory Volkonsky's Dragoons"),
             u(R.dragoons, "The Field Marshal's Select Squadron"),
         ]),
         bde(R, "Ignatiev's brigade", "Ivan Ignatiev", 7, [
             u(R.dragoons, "Ignatiev's Dragoons"),
             u(R.dragoons, "Sukhotin's Dragoons"),
             u(R.dragoons, "Gagarin's Dragoons"),
         ]),
         bde(R, "Kropotov's brigade", "Semyon Kropotov", 7, [
             u(R.dragoons, "Kropotov's Dragoons"),
             u(R.dragoons, "Iflyant's Dragoons"),
             u(R.dragoons, "Grigorov's Dragoons"),
             u(R.cossacks, "Voikov's Bashkirs and the Tatars"),
         ])],
        RUSSIAN_TROOPS,
        notes=["Russian Wikipedia gives Sheremetev's corps regiment by regiment, after Zvegintsov. One unit to each "
               "regiment; their strengths aren't given, but the corps had 9,500 horse and 2,500 foot.",
               "Rosen commanded the three brigades of dragoons. Sheremetev is rated 7 for the battle he lost.",
               "16 guns: two units.",
               "Far more dragoons and less foot than the list allows: it was a corps of horse."])
    return [swedes, russians], [wiki_source("Slaget vid Gemauerthof", "sv"),
                                wiki_source("Битва при Гемауэртгофе", "ru")]


# ─── Kalisz, 29 October 1706 ──────────────────────────────────────────────────────────────────────────────────

def kalisz():
    swedes = force(
        "kalisz-swedish", S, "Mardefelt's Corps", SW,
        "The corps Charles XII left in Poland when he marched into Saxony, 4,000 to 4,360 Swedes, only one regiment "
        "of them raised in Sweden: the rest were Germans, and Frenchmen, Swiss and Bavarians taken at Fraustadt and "
        "now in Swedish pay. Marching to support Potocki's Poles, Mardefelt was persuaded to stand at Kalisz. The "
        "Poles were overturned at once; the Swedish horse broke out, but the foot were surrounded by Menshikov's "
        "dragoons, some fighting on foot, and most of them were taken, Mardefelt with them.",
        general(S, "Arvid Axel Mardefelt", 7),
        [bde(S, "The foot", None, 8, [
            *many(2, S.infantry, "Pomeranian Regiment"),
            *many(2, S.infantry, "Görtz's Bavarian Regiment"),
            u(S.infantry, "The French grenadier battalion"),
            u(S.infantry, "The Swiss battalion"),
        ]),
         bde(S, "Krassow's horse", "Ernst Detlof von Krassow", 8, [
             u(S.horse, "North Scanian Cavalry"),
             u(S.dragoons, "Krassow's Dragoons"),
             u(S.dragoons, "Müller's Dragoons"),
             u(S.dragoons, "Marschalck's Dragoons"),
         ])],
        SWEDISH_TROOPS + " The German, French, Swiss and Bavarian battalions in Swedish pay are Swedish Infantry.",
        notes=["English Wikipedia, after Englund, gives the corps regiment by regiment, roughly: the North Scanian "
               "Cavalry, 880 men in eight squadrons; Krassow's Dragoons 500 in four, Müller's and Marschalck's 600 "
               "in five each; the Pomeranian and Görtz's regiments, 600 men in two battalions each; and the French "
               "grenadier and Swiss battalions, 290 each. One unit to each battalion and regiment of horse.",
               "Englund's breakdown names no guns, though 10 are counted on the Swedish side, so there are none "
               "here. Krassow, a major general, got the horse away after the battle; who "
               "commanded the foot isn't said.",
               "One unit of Swedish Infantry more than the list's half: the battalions were small, but each is a "
               "unit here."],
        missing=[("A regiment left in Poznań", "not at the battle"),
                 ("Potocki's Poles and Lithuanians, 9,000 to 12,000", "the sources we have don't name their regiments")])

    russians = force(
        "kalisz-russian", R, "Menshikov's Dragoons", "Russian and Saxon",
        "The 80 squadrons of Russian dragoons Menshikov led on the right of the allied line, in three lines with a "
        "reserve, with 5,000 Cossacks and Kalmyks behind the Swedes to cut off their retreat. Their first charge "
        "sent the Poles of Stanisław's party flying; when the Swedish horse went after them, two regiments got down "
        "to fight on foot against the Swedish foot, and Menshikov, wounded, led the last attack himself.",
        general(R, "Alexander Menshikov", 8),
        [bde(R, "Renne's first line, the right", "Carl Ewald von Rönne", 8, [
            u(R.dragoons, "Menshikov's Select Squadron and Rönne's Dragoons"),
            u(R.dragoons, "Flug's Dragoons"),
            u(R.dragoons, "Gagarin's Dragoons"),
            u(R.dragoons, "Meshchersky's Dragoons"),
        ]),
         bde(R, "Bauer's first line, the left", "Rudolph Felix Bauer", 8, [
             u(R.dragoons, "Grigory Volkonsky's Dragoons"),
             u(R.dragoons, "von Schultz's Dragoons"),
             u(R.dragoons, "von Rosen's Dragoons"),
             u(R.dragoons, "Bauer's Dragoons"),
         ]),
         bde(R, "Heinskin's second line and reserve", "Ivan Heinskin", 8, [
             u(R.dragoons, "Nettelhorst's Dragoons"),
             u(R.dragoons, "von Schauenburg's Dragoons"),
             u(R.dragoons, "Hein's Dragoons"),
             u(R.dragoons, "Heinskin's Dragoons"),
             u(R.dragoons, "2nd Ingermanland Dragoons"),
             u(R.dragoons, "von Millen-Fersen's Dragoons"),
             u(R.dragoons, "Iflyant's Dragoons"),
             u(R.dragoons, "Alexei Volkonsky's Dragoons, the reserve"),
         ]),
         bde(R, "The Cossacks and Kalmyks", None, 7, [
             *many(8, R.cossacks, "Cossacks and Kalmyks"),
         ])],
        RUSSIAN_TROOPS,
        notes=["Russian Wikipedia gives Menshikov's corps regiment by regiment and line by line, with each regiment's "
               "strength, 450 to 660 men: one unit to each, and to each 600 or so of the 5,000 Cossacks and Kalmyks.",
               "Rönne, Bauer, Flug and Heinskin were the generals under Menshikov; the first line is split between "
               "Rönne and Bauer here, and Flug, whose regiment stood in it, has no brigade of his own.",
               "There was no Russian foot: two dragoon regiments fought dismounted. Nor does Russian Wikipedia give "
               "the guns.",
               "A corps of dragoons and Cossacks alone, far beyond the list's shares of both."],
        missing=[("Augustus's 42 Saxon squadrons, Brandt's Saxon foot and the Polish horse of Sieniawski and "
                  "Rzewuski", "the sources we have don't name their regiments")])
    return [swedes, russians], [wiki_source("Битва при Калише", "ru")]


# ─── Malatitze, 10 September 1708 ─────────────────────────────────────────────────────────────────────────────

def malatitze():
    swedes = force(
        "malatitze-swedish", S, "Roos's Column", SW,
        "Roos's column of four regiments of foot and the Östergötland Cavalry, camped apart from the main army among "
        "the marshes by Malatitze. At dawn Golitsyn's battalions came out of the fog into the Jönköping Regiment's "
        "camp; Skaraborg held them alone until Västerbotten, Närke-Värmland and the horse came up, and the king's "
        "reinforcements made the Russians fall back the way they had come.",
        general(S, "Carl Gustaf Roos", 8),
        [bde(S, "Roos's column", "Carl Gustaf Roos", 8, [
            *many(2, S.infantry, "Jönköping Regiment"),
            *many(2, S.infantry, "Skaraborg Regiment"),
            *many(2, S.infantry, "Västerbotten Regiment"),
            *many(2, S.infantry, "Närke-Värmland Regiment"),
            u(S.horse, "Östergötland Cavalry"),
        ]),
         bde(S, "The king's reinforcements", None, 8, [
             *many(2, S.infantry, "Dalarna Regiment"),
             u(S.horse, "Nyland and Tavastehus Cavalry"),
             u(S.dragoons, "Hjelm's Dragoons"),
         ])],
        SWEDISH_TROOPS,
        notes=["Swedish and Russian Wikipedia give the regiments in Roos's column and those the king sent to help. "
               "One unit to each battalion and regiment of horse.",
               "Swedish Wikipedia also lists the Hälsinge Regiment as there, without saying what it did: it isn't "
               "here.",
               "The column had no guns. The Swedish Infantry is more than half the force, the Horse more than the "
               "list allows beside one regiment of dragoons."])

    russians = force(
        "malatitze-russian", R, "Golitsyn's Attack", RU,
        "The eight battalions Peter sent under Prince Golitsyn to fall on Roos's column, the Guards among them. They "
        "crossed two rivers and the marshes in the dark, up to their chests in water, and at dawn five of them came "
        "into the Swedish camp. Flug's 30 squadrons, meant to come round the Swedish flank, came too late.",
        general(R, "Mikhail Golitsyn", 8),
        [bde(R, "Golitsyn's battalions", "Mikhail Golitsyn", 8, [
            u(R.guards, "Preobrazhensky Guards"),
            u(R.guards, "Semyonovsky Guards"),
            u(R.infantry, "Ingermanland Regiment"),
            u(R.infantry, "Astrakhan Regiment"),
            u(R.infantry, "Kiev Regiment"),
            u(R.infantry, "Narva Regiment"),
            u(R.infantry, "Schlüsselburg Regiment"),
            u(R.infantry, "The Grenadier Regiment"),
        ])],
        RUSSIAN_TROOPS,
        notes=["Russian Wikipedia names Golitsyn's eight battalions. Three were left to hold the bridge over the "
               "Black Natopa for the way back; it doesn't say which.",
               "A force of foot alone: more Guards and Russian Infantry than the list's shares."],
        missing=[("Flug's 30 squadrons", "too late for the fight")])
    return [swedes, russians], [wiki_source("Slaget vid Malatitze", "sv"), wiki_source("Сражение при Добром", "ru")]



# ─── Napue, 2 March 1714 ──────────────────────────────────────────────────────────────────────────────────────

def napue():
    swedes = force(
        "napue-swedish", S, "Armfeldt's Finnish Army", SW,
        "The last field army in Finland, 4,500 regulars, every regiment of them Finnish and most far below strength, "
        "with a thousand Ostrobothnian peasants of the land militia armed with pikes and muskets. Armfeldt drew up on "
        "the frozen meadow at Napue, turned to meet Golitsyn coming round his flank through the snow, and attacked; "
        "his foot turned the Russian flanks, but the horse stood idle, the Russian dragoons came in behind, and the "
        "army was destroyed.",
        general(S, "Carl Gustaf Armfeldt", 7),
        [bde(S, "The foot", None, 8, [
            u(S.infantry, "Åbo Regiment"),
            u(S.infantry, "Björneborg Regiment"),
            u(S.infantry, "Tavastehus Regiment"),
            u(S.infantry, "Viborg Regiment"),
            u(S.infantry, "Savolax Regiment"),
            u(S.infantry, "Nyland Regiment"),
            u(S.infantry, "Österbotten Regiment"),
            u(S.infantry, "Wattrang's battalion"),
            u(S.artillery, "A howitzer and seven regimental guns"),
        ]),
         bde(S, "The horse", None, 7, [
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.horse, "Nyland and Tavastehus Cavalry"),
             u(S.horse, "Nyslott and Viborg Cavalry"),
             u(S.dragoons, "Brakel's Dragoons"),
         ]),
         bde(S, "The land militia", None, 7, [
             *many(2, S.garrison, "Ostrobothnian land militia"),
         ])],
        SWEDISH_TROOPS + " The land militia, peasants with pikes and muskets, is Swedish Garrison Regiments.",
        notes=["Swedish Wikipedia lists the regiments with their strengths after J. O. Hannula: eight of foot, 125 to "
               "669 men, 3,033 in all; four of horse, 1,547; and 996 land militia. One unit to each regiment, and two "
               "to the militia.",
               "Armfeldt formed his foot in three groups and put half the horse on each wing; the sources don't say "
               "which regiments went where. The horse is rated 7 for standing idle when the foot had the Russians "
               "beaten on the flanks.",
               "More Swedish Horse than the list allows beside one regiment of dragoons: as Armfeldt's army was."],
        missing=[("Nine men of the Adelsfana", "too few for a unit")])

    russians = force(
        "napue-russian", R, "Golitsyn's Army", RU,
        "The army Golitsyn led north into Ostrobothnia in the winter of 1714 to finish Armfeldt: 5,588 foot, two "
        "brigades of dragoons with Menshikov's General's Squadron, 2,907 men, and Frolov's Don Cossacks. It went "
        "round the Swedish flank through the frozen forest, and was attacked before it had formed; the left gave "
        "ground, but the second line of foot held, the dragoons in the third line came in on the Swedish flank, and "
        "dismounted dragoons from Kuivila fell on the Swedish rear.",
        general(R, "Mikhail Golitsyn", 8),
        [bde(R, "Buturlin's foot", "Ivan Buturlin", 8, [
            u(R.infantry, "Bils's Grenadier Regiment"),
            *many(4, R.infantry, "Composite battalion"),
            u(R.artillery, "Eight regimental guns"),
        ]),
         bde(R, "Chernyshev's foot", "Grigory Chernyshev", 8, [
             u(R.infantry, "Ostafyev's Velikiye Luki Regiment"),
             *many(4, R.infantry, "Composite battalion"),
         ]),
         bde(R, "Chekin's dragoons", "Chekin", 8, [
             *many(4, R.dragoons, "Dragoon regiment"),
         ]),
         bde(R, "Chernetsov's dragoons", "Chernetsov", 8, [
             *many(3, R.dragoons, "Dragoon regiment"),
             u(R.horse_guards, "Menshikov's General's Squadron"),
         ]),
         bde(R, "Frolov's Don Cossacks", "Vasily Frolov", 8, [
             *many(2, R.cossacks, "Don Cossacks"),
         ])],
        RUSSIAN_TROOPS,
        notes=["Russian Wikipedia, after Lapshov's study of the battle, gives the foot under Buturlin and Chernyshev "
               "as the Grenadier Regiment, the Velikiye Luki Regiment and eight composite battalions from other "
               "regiments, 5,588 men; Chekin's brigade of four regiments of dragoons and Chernetsov's of three with "
               "the General's Squadron, 2,907; six regiments of Don Cossacks, 1,000 to 1,600; and 12 light guns. It "
               "doesn't name the dragoon regiments.",
               "One unit to each regiment of foot, each composite battalion and each regiment of dragoons, and to "
               "each 600 or so Cossacks. Swedish Wikipedia has eight battalions in two lines, five and three, with "
               "the dragoons behind: the split of the foot between Buturlin and Chernyshev is ours.",
               "Eight guns went with the foot, two with each dragoon brigade: one unit, with the foot."],
        missing=[("Four light guns with the dragoons", "too few for a unit")])
    return [swedes, russians], [wiki_source("Slaget vid Storkyro", "sv"), wiki_source("Napuen taistelu", "fi"),
                                wiki_source("Битва при Лапполе", "ru")]



# ─── Saladen, 29 March 1703 ───────────────────────────────────────────────────────────────────────────────────

SALADEN_VM = ("Velikanov and Mekhnev's study of the war in Courland gives Lewenhaupt's column detachment by "
              "detachment, and the allied army by wing, after the Swedish and Russian records.")
SALADEN_SCALE = ("A small fight, so the Swedish detachments of a hundred or two are a unit each, as at Jakobstadt; the "
                 "allied units are of the usual size, some 600 men.")


def saladen():
    swedes = force(
        "saladen-swedish", S, "Lewenhaupt's Column", SW,
        "The column Lewenhaupt, still a colonel, gathered on the Courland border to strike at Birże: 1,322 men, a "
        "battalion of the Hälsinge Regiment, a composite battalion of the Riga garrison, companies of two "
        "third-levy regiments, a few hundred horse and dragoons, and eight 3-pounders and two mortars, with 200 "
        "of Sapieha's Lithuanian horse. It formed in nine little bodies of foot with horse between them, and "
        "went straight at the guns.",
        general(S, "Adam Ludwig Lewenhaupt", 8),
        [bde(S, "The foot and guns", None, 8, [
            u(S.infantry, "Hälsinge Regiment (Brückner's battalion)"),
            u(S.garrison, "Klodt's composite battalion of the Riga garrison"),
            u(S.infantry, "Companies of the Uppland and Södermanland third-levy regiments"),
            u(S.artillery, "Eight 3-pounders and two mortars"),
        ]),
         bde(S, "The horse", None, 8, [
             u(S.horse, "Reiters"),
             u(S.dragoons, "Uppland and d'Albedyll's dragoons"),
         ])],
        SWEDISH_TROOPS + " The Riga garrison's battalion is a Swedish Garrison Regiment.",
        notes=[SALADEN_VM + " The Hälsinge battalion had 385 men, the Riga battalion 420, the Uppland and "
               "Södermanland companies 118 and 71; 128 reiters, 108 Uppland dragoons and 60 of d'Albedyll's; and "
               "32 gunners.",
               SALADEN_SCALE,
               "The column was formed of nine bodies of foot with eight of horse between them, the guns in front "
               "covered by Bethune's Lithuanians.",
               "A unit of Swedish Horse with only one of dragoons, against the list's rule: as the column was."],
        missing=[("Major Bethune's 200 Lithuanian horse, of Sapieha's party", "too few for a unit, and on another "
                  "list")])

    russians = force(
        "saladen-russian", R, "Korsak's Russians", "Polish and Russian",
        "Korsak's corps from Druja, which joined the Lithuanians just before the battle: two regiments of "
        "streltsy, a thousand men each, with their 11 guns, who held the wagon camp on the hill, and Stankevich's "
        "Smolensk reiters and half the Smolensk szlachta on the left wing. The streltsy lost their guns and "
        "colours but fell back in fair order; the Smolensk horse made one attack and was easily beaten off.",
        general(R, "Bogdan Korsak", 7),
        [bde(R, "The wagon camp", None, 7, [
            u(R.garrison, "Nechaev's Streltsy"),
            u(R.garrison, "Protopopov's Streltsy"),
            *many(2, R.artillery, "The streltsy's guns"),
        ]),
         bde(R, "Korsak's horse", "Bogdan Korsak", 7, [
             u(R.dragoons, "Stankevich's Smolensk Reiters"),
             u(R.cossacks, "Smolensk Szlachta"),
         ])],
        RUSSIAN_TROOPS + " The streltsy are Russian Garrison Regiments, the list's Untested infantry; the Smolensk "
        "szlachta, a noble levy, are Cossacks/Hussars, and the reiters Russian Dragoons.",
        notes=[SALADEN_VM + " Nechaev's and Protopopov's streltsy had about a thousand men each, Stankevich's "
               "reiters 1,000 to 1,200, and the szlachta, half the regiment, about 350. One unit to each.",
               "All 11 guns taken were the streltsy's: two 3-pounders, eight 2-pounders and a 1½-pounder. Two "
               "units.",
               "No Russian Infantry, and two units of guns with the streltsy: as Korsak's corps was."],
        flag=RUSSIA)

    lithuanians = force(
        "saladen-lithuanian", A, "Ogiński's Lithuanians", "Polish and Russian",
        "The Lithuanians of Augustus's party, gathered at Birże under Grzegorz Ogiński while Wiśniowiecki was at "
        "the Sejm: 50 banners of horse, pyatigorcy, Wallachians, Tatars and dragoons, and seven of foot, 3,200 to "
        "3,500 men. The foot held the wagon camp with the streltsy; the horse stood on the wings, 30 banners "
        "under Karp on the right and 20 under Goddon on the left, and did almost nothing.",
        general(A, "Grzegorz Antoni Ogiński", 7),
        [bde(A, "Karp's right wing", "Karp", 7, [
            *many(3, A.hussars, "Pyatigorcy, Wallachian and Tatar banners"),
        ]),
         bde(A, "The foot", None, 7, [
             u(A.infantry, "Lithuanian foot (seven banners)"),
         ]),
         bde(A, "Goddon's left wing", "Goddon", 7, [
             *many(2, A.hussars, "Pyatigorcy banners"),
         ])],
        LITHUANIAN_TROOPS,
        notes=[SALADEN_VM + " On the right, 17 banners of pyatigorcy, 8 Wallachian and 5 Tatar; on the left 18 of "
               "pyatigorcy and 2 of dragoons; in the camp seven banners of foot. One unit to each 600 or so men.",
               "The two banners of dragoons are with Goddon's pyatigorcy here.",
               "A force of horse has far more Hussars than the list's share."],
        flag="/flags/poland.svg")
    return [swedes, russians, lithuanians], [
        wiki_source("Slaget vid Saladen", "sv"),
        {"label": "Velikanov and Mekhnev, The Courland Operation of 1701-1704 (rushrono.ru)",
         "url": "https://rushrono.ru/kurlyandskaya_operaziya002.html"}]


# ─── Jakobstadt, 5 August 1704 ────────────────────────────────────────────────────────────────────────────────

JAKOBSTADT_VM = ("Velikanov and Mekhnev's study of the war in Courland (the source of Russian Wikipedia's account) "
                 "gives Lewenhaupt's corps detachment by detachment, Korsak's regiments with their strengths, and "
                 "what is known of the Lithuanians, after Lewenhaupt's reports and Robert Petre's diary.")
LITHUANIAN_TROOPS = (STAND_IN + " The pancerni and cossack banners are Hussars; the winged hussars and the reiters "
                     "Austrian Cuirassiers; the dragoons Austrian Dragoons.")


def jakobstadt():
    swedes = force(
        "jakobstadt-swedish", S, "Lewenhaupt's Corps", SW,
        "The Swedish corps that held Courland, 3,080 men fit for duty: companies of five regiments of foot sent out "
        "from Sweden and Finland, a regiment made up from the Riga garrison, the Åbo and Björneborg Cavalry and "
        "squadrons of five more, and 16 guns. Marching to relieve Selburg, Lewenhaupt caught the allies drawn up "
        "with the Düna at their backs. Stackelberg's first attack on the right was thrown back; the second, by "
        "Brückner's and Mentzer's foot, broke the Lithuanians and took the Russian foot in the flank.",
        general(S, "Adam Ludwig Lewenhaupt", 8),
        [bde(S, "Stackelberg's right", "Stackelberg", 8, [
            u(S.garrison, "Stackelberg's regiment from the Riga garrison"),
        ]),
         bde(S, "Wennerstedt's centre", "Wennerstedt", 8, [
             u(S.infantry, "Hälsinge Regiment (companies)"),
             u(S.infantry, "Companies of the Uppland, Småland, Åbo and Närke-Värmland third-levy regiments"),
             *many(2, S.artillery, "Sixteen guns"),
         ]),
         bde(S, "The horse", None, 8, [
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.horse, "Squadrons of the Adelsfana, Nyland and South Scania Cavalry"),
             u(S.dragoons, "Uppland Estates Dragoons"),
             u(S.dragoons, "Schreiterfelt's Dragoons"),
         ])],
        SWEDISH_TROOPS + " The regiment made up from the Riga garrison is a Swedish Garrison Regiment.",
        notes=[JAKOBSTADT_VM + " 1,597 foot: Hälsinge companies 300 to 400 men, Uppland 200, Småland 100, Åbo 100, "
               "Närke-Värmland 150, and Stackelberg's 700; 1,406 horse: Åbo and Björneborg 600 to 700, Adelsfana 50, "
               "Nyland 125, South Scania 50, Uppland Estates Dragoons 240, Schreiterfelt's 300.",
               "One unit to each regiment's detachment of 500 or more; the smaller detachments of foot and of horse "
               "are a unit each together. 16 guns: two units.",
               "The Swedish newsletter from Mitau puts Lewenhaupt on the left, Colonel Wennerstedt in the centre and "
               "Colonel Stackelberg on the right; it doesn't say where the horse stood.",
               "Little Swedish Infantry, two units of Swedish Horse, and more guns than the list allows for the "
               "foot: as Lewenhaupt's corps was."],
        missing=[("About 400 sick", "sent back to Mitau before the march")])

    sapieha = force(
        "jakobstadt-lithuanian", A, "Sapieha's Lithuanians", SW,
        "The Lithuanians of Sapieha's party, Augustus's enemies, who rode with Lewenhaupt: by Robert Petre's count "
        "5,000 horse, 400 dragoons under Lieutenant Colonel Buda, and 600 janissaries and Hungarian foot. They led "
        "the march and made the first attack, and were driven off by the allied guns; Zawisza's horse went in with "
        "Stackelberg on the right, and in the centre the Russian foot drove back Sapieha's and took two guns. "
        "When the allies broke, the Lithuanian horse pursued them till dark.",
        general(A, "Kazimierz Jan Sapieha", 8),
        [bde(A, "Zawisza's horse", "Krzysztof Zawisza", 7, [
            *many(4, A.hussars, "Lithuanian horse"),
        ]),
         bde(A, "Sapieha's horse", None, 8, [
             *many(4, A.hussars, "Lithuanian horse"),
             u(A.dragoons, "Buda's Dragoons"),
         ]),
         bde(A, "The foot", None, 7, [
             u(A.infantry, "Janissaries and Hungarian foot"),
         ])],
        LITHUANIAN_TROOPS,
        notes=[JAKOBSTADT_VM + " One unit to each 600 or so men, as for the Polish horse at Kliszów; Krasikov "
               "has only 2,700 Lithuanians on the Swedish side, and the battle's page 2,000.",
               "The sources don't say how the horse was divided: the split between Zawisza and Sapieha is ours. "
               "Zawisza's attack is rated 7 for being thrown back, and so is the foot.",
               "A force of horse has far more Hussars than the list's share."],
        missing=[("Two guns", "too few for a unit")],
        flag="/flags/poland.svg")

    russians = force(
        "jakobstadt-russian", R, "Korsak's Russians", "Polish and Russian",
        "The Russian corps Peter sent to help Wiśniowiecki: two regiments of streltsy who had come with 20 guns to "
        "batter Selburg, and Korsak's four regiments of Smolensk horse, which joined on the morning of the battle "
        "after Peter threatened Korsak with death for his delays. The streltsy stood in the centre, advanced and "
        "drove back Sapieha's foot, and fired three volleys before the Swedes came round their flank; they lost "
        "half their men.",
        general(R, "Bogdan Korsak", 7),
        [bde(R, "The streltsy and guns", None, 7, [
            u(R.garrison, "Nechaev's Streltsy"),
            u(R.garrison, "Protopopov's Streltsy"),
            *many(3, R.artillery, "The guns from Smolensk"),
        ]),
         bde(R, "Korsak's horse", "Bogdan Korsak", 7, [
             u(R.cossacks, "Smolensk Szlachta"),
             u(R.dragoons, "Rydvansky's Smolensk Reiters"),
             u(R.dragoons, "Stankevich's Smolensk Dragoons"),
             u(R.dragoons, "Sukhotin's Dragoons"),
         ])],
        RUSSIAN_TROOPS + " The streltsy are Russian Garrison Regiments, the list's Untested infantry; the Smolensk "
        "szlachta, a noble levy, are Cossacks/Hussars, and the reiters, the list having no other horse, Russian "
        "Dragoons.",
        notes=[JAKOBSTADT_VM + " Nechaev's regiment left Birze with 814 men and Protopopov's with 846; the Smolensk "
               "szlachta had 742, Rydvansky's reiters 660, Stankevich's dragoons 572 and Sukhotin's 711. One unit "
               "to each.",
               "21 guns, eight of them 12-pounders, stood in the centre, and very likely all were Russian: three "
               "units.",
               "Korsak's horse stood on the left with Ogiński's Lithuanians; the commander of the streltsy isn't "
               "named. Korsak is rated 7: he had wanted to avoid a battle and was beaten.",
               "No Russian Infantry, and three units of guns with only the streltsy: as Korsak's corps was."],
        flag=RUSSIA)

    lithuanians = force(
        "jakobstadt-lithuanian-allied", A, "Wiśniowiecki's Lithuanians", "Polish and Russian",
        "The Lithuanian army of Augustus's party, under the Grand Hetman Wiśniowiecki and the Field Hetman "
        "Ogiński: the Swedes reckoned 7,000 horse and 650 foot. Wiśniowiecki held the right by the river with his "
        "winged hussars, pancerni and cossacks, reiters and dragoons; Ogiński the left by the forest. When the "
        "Lithuanians on the right broke, Wiśniowiecki took five banners from the left to stop the Swedes and was "
        "beaten off.",
        general(A, "Michał Wiśniowiecki", 7),
        [bde(A, "Wiśniowiecki's right", "Michał Wiśniowiecki", 7, [
            u(A.cuirassiers, "Winged hussars (two banners)"),
            *many(5, A.hussars, "Pancerni and cossack banners"),
            u(A.cuirassiers, "Lithuanian reiters"),
            *many(2, A.dragoons, "Lithuanian dragoons"),
        ]),
         bde(A, "The foot", "Sinicki", 7, [
             u(A.infantry, "Wiśniowiecki's Regiment of Foot"),
         ]),
         bde(A, "Ogiński's left", "Grzegorz Antoni Ogiński", 7, [
             *many(3, A.hussars, "Pancerni and cossack banners"),
         ])],
        LITHUANIAN_TROOPS,
        notes=[JAKOBSTADT_VM + " On the right, 2 hussar banners, some 30 of pancerni and cossacks, 800 reiters and "
               "1,200 dragoons; on the left, 20 banners of pancerni and cossacks; in the centre the Lithuanian "
               "foot. One unit to each 600 or so men, the banners at about a hundred each.",
               "Petre names General Sinicki over the foot; 12 of the 13 Lithuanian colours taken were of "
               "Wiśniowiecki's regiment.",
               "A force of horse has far more Hussars than the list's share."],
        flag="/flags/poland.svg")
    return [swedes, sapieha, russians, lithuanians], [
        wiki_source("Сражение у Якобштадта", "ru"),
        {"label": "Velikanov and Mekhnev, The Courland Operation of 1701-1704 (rushrono.ru)",
         "url": "https://rushrono.ru/kurlyandskaya_operaziya002.html"},
        {"label": "En kort berättelse om slaget vid Jakobstadt, 1704 (Swedish Wikisource)",
         "url": "https://sv.wikisource.org/wiki/Kort_ber%C3%A4ttelse_om_slaget_vid_Jakobstadt"}]


# ─── Poniec, 7 November 1704 ──────────────────────────────────────────────────────────────────────────────────

PONIEC_SV = ("Swedish Wikipedia's account (after Sjöström's study for Northern Wars) names the Swedish regiments, "
             "with their strengths, and gives Schulenburg twelve battalions, four squadrons and six to nine guns; "
             "English Wikipedia's (after Kling and Plowy) agrees.")


def poniec():
    swedes = force(
        "poniec-swedish", S, "Charles XII's Horse", SW,
        "The four regiments that kept up with Charles XII in the chase, the Life Dragoons, Krassow's and Dücker's "
        "dragoons and the South Scanian Cavalry, 2,700 men, and the five that came up through the evening. The "
        "first charge, at a full gallop, swept away the Saxon horse on both wings and broke two battalions; the "
        "rest of the Saxon foot stood in squares, and when the last regiments arrived after dark their attacks "
        "were thrown back by volleys.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "The king's regiments", None, 8, [
            u(S.dragoons, "Life Dragoons"),
            u(S.dragoons, "Krassow's Dragoons"),
            u(S.dragoons, "Dücker's Dragoons"),
            u(S.horse, "South Scanian Cavalry"),
        ]),
         bde(S, "The regiments that came up later", None, 8, [
             u(S.horse, "The Adelsfana"),
             u(S.horse, "Nyland and Tavastehus Cavalry"),
             u(S.dragoons, "Uppland Estates Dragoons"),
             u(S.horse, "Pomeranian Cavalry"),
             u(S.horse, "Bremen Cavalry"),
         ])],
        SWEDISH_TROOPS,
        notes=[PONIEC_SV + " The first four regiments had 420 to 750 men each; the five later ones 420 to 750. One "
               "unit to each regiment.",
               "The later regiments came up one by one, and some not in time: a player may bring them on as "
               "reinforcements.",
               "A force of horse and dragoons alone, with far more Swedish Horse than the list allows and no foot: "
               "as the king's pursuit was."])

    saxons = force(
        "poniec-saxon", A, "Schulenburg's Saxons", "Saxon",
        "The Saxon foot that Schulenburg was taking home over the Oder: twelve small battalions, some 4,000 men, "
        "with four squadrons of horse and nine guns. Caught west of Poniec, he drew up between the village and a "
        "marsh with a ditch and his wagons in front and the guns between them. His horse was swept away and two "
        "battalions gave way, but the rest formed squares, beat off the Swedes, and slipped off in the dark.",
        general(A, "Johann Matthias von der Schulenburg", 8),
        [bde(A, "The first line", None, 8, [
            *many(6, A.infantry, "Saxon battalion"),
            u(A.artillery, "Nine guns"),
        ]),
         bde(A, "The second line", None, 8, [
             *many(6, A.infantry, "Saxon battalion"),
         ]),
         bde(A, "The horse", None, 7, [
             u(A.cuirassiers, "Saxon horse (two squadrons, left)"),
             u(A.cuirassiers, "Saxon horse (two squadrons, right)"),
         ])],
        SAXON_TROOPS,
        notes=[PONIEC_SV + " The sources we have don't name the Saxon regiments, so the units here are named for "
               "what they were: one to each battalion, and one to each wing of two squadrons.",
               "Polish Wikipedia puts most of the foot in the centre in two lines, with the few horse on the wings; "
               "the split into lines is ours. The horse may have been dragoons: the sources don't say.",
               "Schulenburg is rated 8: beaten and wounded, he got his foot away, a retreat Charles XII himself "
               "admired. His horse, swept away at once, is rated 7.",
               "Far more Regular Infantry than the list allows: Schulenburg's was a column of foot."],
        flag=SAXONY)
    return [swedes, saxons], [wiki_source("Slaget vid Punitz", "sv"), wiki_source("Bitwa pod Poniecem", "pl")]


# ─── Warsaw, 31 July 1705 ─────────────────────────────────────────────────────────────────────────────────────

WARSAW_EN = ("English Wikipedia's account (after Stenhammar, Kling and Sjöström, and Visocki-Hochmuth) gives both "
             "armies regiment by regiment, line by line, with their strengths and squadrons.")
WARSAW_SCALE = ("A fight of horse alone, so the units are smaller than our usual: one to each four Swedish squadrons, "
                "half a regiment, as the Uppland regiment fought in two halves, and one to each Saxon regiment of "
                "three or four squadrons.")


def warsaw():
    swedes = force(
        "warsaw-1705-swedish", S, "Nieroth's Horse", SW,
        "Three regiments of Swedish horse, 24 squadrons and under 2,000 men, sent to guard Warsaw for Stanisław's "
        "coronation, with a company of the Skaraborg Regiment that had come in the day before. Nieroth rode out "
        "and charged sword in hand along the whole front. The Saxons hit the Uppland regiment in the flank and split "
        "the line, but the Småland regiment and half the Uppland broke the Lithuanians and the Saxon left, and "
        "Burensköld's Östgöta men broke both Saxon lines; when Paykull rallied at Odolany they broke him again.",
        general(S, "Carl Nieroth", 8),
        [bde(S, "Burensköld's left", "Jacob Burensköld", 8, [
            *many(2, S.horse, "Östergötland Cavalry"),
        ]),
         bde(S, "Nieroth's centre", "Carl Philip Sack", 8, [
             *many(2, S.horse, "Uppland Third-levy Cavalry"),
         ]),
         bde(S, "Kruse's right", "Carl Gustaf Kruse", 8, [
             *many(2, S.horse, "Småland Cavalry"),
         ])],
        SWEDISH_TROOPS,
        notes=[WARSAW_EN + " 800 men of the Östergötland Cavalry, 400 of the Uppland third-levy regiment (Kruse's) "
               "and 740 of the Småland Cavalry, eight squadrons each, from left to right.",
               WARSAW_SCALE,
               "Nieroth led the Uppland regiment himself; Sack has its brigade here, as he led its four squadrons "
               "that were hit in the flank, rallied them and went to help the Östergötland men.",
               "A force of Swedish Horse alone, with no dragoons or foot: far from the list's shares, as Nieroth's "
               "force was."],
        missing=[("Kafle's company of the Skaraborg Regiment, 60 men", "too few for a unit")])

    saxons = force(
        "warsaw-1705-saxon", A, "Paykull's Saxon Horse", "Saxon",
        "Twelve Saxon regiments of horse, 43 squadrons and some 3,500 men, small regiments of three squadrons, with "
        "the Garde du Corps of four. They stood in the centre of Paykull's line in two lines and a reserve, the "
        "Lithuanians on their left and the Poles on their right. The first line gave way after a short fight and "
        "dragged the second with it; Paykull rallied them at Odolany, with two squadrons of the Garde du Corps "
        "hidden to fall on the Swedish rear, but his left ran before the Swedes reached it, and he was taken.",
        general(A, "Otto Arnold von Paykull", 7),
        [bde(A, "The first line", "Daniel Bodo von der Schulenburg", 7, [
            u(A.dragoons, "Life Guard Dragoons"),
            u(A.dragoons, "Milkau's Dragoons"),
            u(A.cuirassiers, "Gersdorff's Cuirassiers"),
            u(A.cuirassiers, "Steinau's Cuirassiers"),
            u(A.cuirassiers, "Life Guard Cuirassiers"),
            u(A.cuirassiers, "Garde du Corps"),
        ]),
         bde(A, "The second line", None, 7, [
             u(A.dragoons, "Schulenburg's Dragoons"),
             u(A.dragoons, "Goltz's Dragoons"),
             u(A.cuirassiers, "Flemming's Cuirassiers"),
             u(A.cuirassiers, "Kurprinz Cuirassiers"),
             u(A.cuirassiers, "Queen's Cuirassiers"),
             u(A.dragoons, "Brause's Dragoons"),
         ]),
         bde(A, "The reserve", None, 7, [
             u(A.cuirassiers, "Picked cuirassiers"),
             u(A.cuirassiers, "Eichstadt's Cuirassiers"),
         ])],
        SAXON_TROOPS,
        notes=[WARSAW_EN + " The first line's regiments had 250 men in three squadrons each and the Garde du Corps "
               "500 in four; the second line's 240 in three; the picked cuirassiers 200 and Eichstadt's 225.",
               WARSAW_SCALE,
               "Paykull led the first line himself, with Generals Schulenburg and Saint Paul: Schulenburg has it "
               "here. The sources don't name who led the second line and the reserve. Kling and Sjöström make "
               "Flemming's regiment dragoons.",
               "A force of horse alone has far more cuirassiers and dragoons than the list's shares, and no foot."],
        missing=[("6,000 Polish and Lithuanian horse, on the wings", "the sources we have don't name their banners")],
        flag=SAXONY)
    return [swedes, saxons], []


# ─── Pälkäne, 17 October 1713 ─────────────────────────────────────────────────────────────────────────────────

def palkane():
    swedes = force(
        "palkane-swedish", S, "Armfeldt's Finnish Army", SW,
        "The Finnish army, eight regiments of foot and four of horse, all of them Finnish but for the Ingrian "
        "dragoons, and most of them far under strength, spread across Tavastland: only some 3,700 were at the "
        "Kostianvirta. De la Barre held the entrenchments on the strait and beat off the attacks across it; "
        "Armfeldt took the horse and 2,000 men to Mälkilä to meet Golitsyn's landing. The foot fought hard, but "
        "only half the horse followed Armfeldt's charge, and the army retreated, the Savolax and Tavastehus "
        "regiments all but lost.",
        general(S, "Carl Gustaf Armfeldt", 7),
        [bde(S, "De la Barre's line on the Kostianvirta", "Johan de la Barre", 8, [
            u(S.infantry, "Åbo Regiment"),
            u(S.infantry, "Björneborg Regiment"),
            u(S.infantry, "Tavastehus Regiment"),
            u(S.infantry, "Viborg Regiment"),
            u(S.infantry, "Savolax Regiment"),
            u(S.infantry, "Nyland Regiment"),
            u(S.infantry, "Österbotten Regiment"),
            u(S.infantry, "Finnish enlisted battalions"),
            *many(2, S.artillery, "Stiernschantz's guns"),
        ]),
         bde(S, "Armfeldt's horse", "Carl Gustaf Armfeldt", 7, [
             u(S.horse, "Åbo and Björneborg Cavalry"),
             u(S.horse, "Nyland and Tavastehus Cavalry"),
             u(S.horse, "Viborg and Nyslott Cavalry"),
             u(S.dragoons, "Ingrian Dragoons"),
         ])],
        SWEDISH_TROOPS,
        notes=["Swedish Wikipedia lists the regiments with their strengths for the campaign: foot of 240 to 792 "
               "men, 4,479 in all, and horse of 484 to 803, 2,664. Only some 2,200 foot and 1,500 horse fought, "
               "so a player may leave out units, or play them small. One unit to each regiment.",
               "Finnish Wikipedia has Armfeldt take the horse and 2,000 men to meet the landing at Mälkilä and de la "
               "Barre hold the strait; it doesn't say which regiments of foot went with Armfeldt, so all are with "
               "de la Barre here. Armfeldt and his horse are rated 7: half of it would not charge, and some fled.",
               "28 guns by the infobox, though Finnish Wikipedia says the army lost all nine it had: two units, "
               "with Colonel Stiernschantz, who built the entrenchments.",
               "Three units of Swedish Horse to one of dragoons, and one unit of Swedish Infantry more than the "
               "list's half: as Armfeldt's army was."],
        missing=[("The land dragoon squadron, 58 men", "too few for a unit")])
    return [swedes], [wiki_source("Slaget vid Pälkäne", "sv"), wiki_source("Kostianvirran taistelu", "fi")]


# ─── Stresow, 16 November 1715 ────────────────────────────────────────────────────────────────────────────────

STRESOW_TACITUS = ("tacitus.nu's account (after the Swedish and Danish General Staffs' histories and Voges) gives "
                   "the allied camp battalion by battalion, coloured by nation, and what is known of the Swedes.")
PRUSSIAN_TROOPS = (STAND_IN + " The grenadier battalions are Austrian Grenadiers, the Gens d'Armes Austrian "
                   "Cuirassiers and the horse grenadiers Austrian Dragoons.")


def stresow():
    swedes = force(
        "stresow-swedish", S, "Charles XII's Rügen Force", SW,
        "Charles XII's last battle, and the only one he lost leading his army himself. Riding to Stresow with the "
        "cavalry of the Rügen garrison, he found the allies already dug in, and waited for his two battalions and "
        "eight guns. At three in the morning they went in at a single point, as at Narva, with twenty squadrons "
        "behind them. The foot got over the breastwork twice and were thrown back twice; the horse beat off the "
        "allied squadrons, but the king was shot in the chest, and Strömfelt led them away.",
        general(S, "Charles XII", CHARLES),
        [bde(S, "The foot and guns", None, 8, [
            u(S.infantry, "Jönköping Regiment"),
            u(S.infantry, "Bremen Regiment"),
            u(S.artillery, "Eight guns"),
        ]),
         bde(S, "Grothusen's horse", "Christian Albrecht von Grothusen", 8, [
             u(S.horse, "Holstein Cavalry"),
             u(S.dragoons, "Holstein Dragoon Guard"),
             u(S.dragoons, "Bassewitz's Dragoons"),
             u(S.dragoons, "Vietinghoff's and the Bender Dragoons"),
         ])],
        SWEDISH_TROOPS,
        notes=[STRESOW_TACITUS + " No Swedish order of battle survives: two battalions, about 750 men, and 20 "
               "squadrons, 1,200 to 2,200.",
               "The Swedish General Staff put the Pomeranian and Bremen battalions in the attack; the Danish General "
               "Staff says the Pomeranians weren't on Rügen, and the Jönköping Regiment certainly fought, so it "
               "stands here for them. Both battalions may have been made up from several regiments.",
               "The horse are the five regiments the Swedish General Staff names, 1,926 men in June, one unit to "
               "each, with the small Vietinghoff's and Bender regiments together. The Drabant Corps rode with the "
               "king, who was saved by them.",
               "Grothusen, the cavalry general, was killed; so were Major General Bassewitz and Colonel Düring. "
               "The sources don't name who led the foot.",
               "More horse than foot, and a unit of guns with only two battalions, against the list's rules: as "
               "the Rügen force was."],
        missing=[("The rest of the Rügen garrison, some 2,000 men", "guarding the beaches across the island")])

    prussians = force(
        "stresow-prussian", A, "The Prussians", "Prussian",
        "Ten of the 24 battalions in the camp, among them five battalions of grenadiers made up for the campaign "
        "from the grenadier companies of several regiments, and Leopold of Anhalt-Dessau over the whole allied "
        "army. When the Danes beat off the Swedish foot he kept his own reserve back: the Jutlanders had done the "
        "work alone, and should have the glory alone. A Prussian squadron of the Gens d'Armes and two of horse "
        "grenadiers rode out to take the Swedes in the flank, and lost heavily.",
        general(A, "Leopold of Anhalt-Dessau", 8),
        [bde(A, "Grumbkow's grenadiers", "Friedrich Wilhelm von Grumbkow", 8, [
            u(A.grenadiers, "Prince of Holstein's grenadier battalion"),
            u(A.grenadiers, "Sydow's grenadier battalion"),
            u(A.grenadiers, "Billerbeck's grenadier battalion"),
            u(A.grenadiers, "Barleben's grenadier battalion"),
            u(A.grenadiers, "Reinch's grenadier battalion"),
        ]),
         bde(A, "Borcke's foot", "Adrian Bernhard von Borcke", 8, [
             u(A.infantry, "Alt-Dönhoff Regiment"),
             u(A.infantry, "Jung-Dohna Regiment"),
             u(A.infantry, "Kamecke's Regiment"),
             u(A.infantry, "Anhalt-Dessau's Regiment"),
             u(A.infantry, "Prince Albrecht's Regiment"),
         ]),
         bde(A, "Hacqueborn's horse", "Hacqueborn", 8, [
             u(A.cuirassiers, "Gens d'Armes (one squadron)"),
             u(A.dragoons, "Derfflinger's Horse Grenadiers (two squadrons)"),
         ])],
        PRUSSIAN_TROOPS,
        notes=[STRESOW_TACITUS + " One unit to each battalion, and to each regiment's squadrons.",
               "The brigades are those of the planned order of battle, in which Grumbkow had the five grenadier "
               "battalions and Borcke five of foot; in the camp the battalions stood mixed with the Danes and Saxons.",
               "Only the five squadrons that fought are here: the rest of the horse was still landing.",
               "The grenadiers are far beyond the list's share, and there is one Staff Rating 8 more than it "
               "allows: the allies won."],
        missing=[("The rest of the Prussian horse, 25 squadrons", "still coming ashore"),
                 ("200 Saxons and Prussians detached in front of the camp", "too few for a unit")],
        flag=PRUSSIA)

    danes = force(
        "stresow-danish", A, "The Danes and Norwegians", "Prussian",
        "Ten battalions of Danes and Norwegians, and the 26 regimental guns of the Danish army, placed between the "
        "battalions of the camp. The Swedish foot came at the Jutland Regiment, which wavered for a moment, then "
        "recovered and with the Norwegian Enlisted Regiment and Prince Carl's beside it drove them back twice: "
        "almost all the allied foot's losses were the Jutlanders', their colonel and major among them.",
        general(A, "Franz Joachim von Dewitz", 8),
        [bde(A, "Sponeck's brigade", "Sponeck", 8, [
            u(A.grenadiers, "Grenadier Corps"),
            u(A.grenadiers, "Foot Guards"),
            u(A.infantry, "Prince George's Regiment"),
            u(A.infantry, "Trondhjem Regiment"),
            u(A.infantry, "Oldenburg Regiment"),
            u(A.infantry, "Queen's Life Regiment"),
        ]),
         bde(A, "Brockdorff's brigade", "Brockdorff", 8, [
             u(A.infantry, "Norwegian Enlisted Regiment"),
             u(A.infantry, "Jutland Regiment"),
             u(A.infantry, "Prince Carl's Regiment"),
             u(A.infantry, "Funen Regiment"),
         ]),
         bde(A, "The guns", "Archot", 8, [
             *many(3, A.artillery, "Danish regimental guns"),
         ])],
        DANISH_TROOPS,
        notes=[STRESOW_TACITUS + " One unit to each battalion; 26 guns, three units.",
               "Dewitz, the senior Danish general, led all the allied horse; he has the Danes here. In the planned "
               "order of battle Sponeck had six Danish and Norwegian battalions in the first line and Brockdorff four "
               "in the second; tacitus.nu doesn't say which, and the split is ours.",
               "No Danish horse fought: it was still landing, so the force is all foot and guns, with more Regular "
               "Infantry than the list allows, and one Staff Rating 8 too many."],
        missing=[("The Danish horse, 18 squadrons", "still coming ashore")],
        flag=DENMARK)

    saxons = force(
        "stresow-saxon", A, "The Saxons", "Prussian",
        "Four Saxon battalions under the Prince of Württemberg, with General von Wilcken over the allied foot, and "
        "two squadrons of the Ansbach-Flemming Dragoons that rode out with the Prussians against the Swedish "
        "flank and lost 36 men.",
        general(A, "Wilcken", 8),
        [bde(A, "Württemberg's brigade", "Prince of Württemberg", 8, [
            u(A.infantry, "Kavanagh's Regiment"),
            u(A.infantry, "Queen's Regiment"),
            u(A.infantry, "Kurprinz Regiment"),
            u(A.infantry, "Weissenfels's Regiment"),
            u(A.dragoons, "Ansbach-Flemming Dragoons (two squadrons)"),
        ])],
        SAXON_TROOPS,
        notes=[STRESOW_TACITUS + " One unit to each battalion, and one to the two squadrons.",
               "Wilcken commanded all the allied foot on Rügen; he has the Saxons here.",
               "Four battalions and two squadrons: more Regular Infantry than the list's half."],
        flag=SAXONY)
    return [swedes, prussians, danes, saxons], [
        {"label": "Battle of Stresow 1715 (tacitus.nu)", "url": TACITUS + "stresow.htm"},
        wiki_source("Schlacht bei Stresow", "de")]


FORCES = {"narva": narva, "duna": duna, "erastfer": erastfer, "kliszow": kliszow, "hummelshof": hummelshof,
          "saladen": saladen, "pultusk-1703": pultusk, "jakobstadt": jakobstadt, "poniec": poniec,
          "gemauerthof": gemauerthof, "warsaw-1705": warsaw, "fraustadt": fraustadt, "kalisz": kalisz,
          "holowczyn": holowczyn, "malatitze": malatitze, "lesnaya": lesnaya, "veprik": veprik, "poltava": poltava,
          "helsingborg": helsingborg, "gadebusch": gadebusch, "palkane": palkane, "napue": napue, "stresow": stresow}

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
