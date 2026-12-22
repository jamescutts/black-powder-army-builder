"""
Writes Caesar's Gallic Wars' battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
and the armies that fought them on the lists in Hail Caesar's Caesar's Gallic Wars: Caesar's legions against the
Helvetii, Ariovistus's Germans, the Belgae, the Britons and the Gauls.

Caesar names his legions and their legates, and often where they stood; of his enemies he gives numbers no one
believes and little else. So the units are ours: a legion is a division of four units of legionaries, as the book
suggests for his understrength legions, and the tribes are built in the shares their lists ask for, mostly light
troops. Dates, commanders, strengths and results are from each battle's Wikipedia article (strengths.ts and
results.ts); summaries are our own words.

    python3 scripts/forces/gallic_wars.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "gallic-wars"
C = "https://commons.wikimedia.org/wiki/File:"

ROME, GAULS, HELVETII, BELGAE, GERMANI, BRITONS = (
    "caesars-legions", "gauls", "helvetii", "belgae", "germani", "britons")
PREFIX = {ROME: "cgw-ro", GAULS: "cgw-ga", HELVETII: "cgw-he", BELGAE: "cgw-be", GERMANI: "cgw-ge", BRITONS: "cgw-br"}
LIST_NAMES = {ROME: "Caesar's Legions", GAULS: "Gauls", HELVETII: "Helvetii", BELGAE: "Belgae", GERMANI: "Germani",
              BRITONS: "Britons"}
COMMANDER = "Commander (Leadership 8)"
GENERAL = "General (Leadership 9)"
DRUID = "Druid (Leadership 8)"


def u(nation, unit, name=None):
    d = {"unit": f"{PREFIX[nation]}-{unit}"}
    if name:
        d["name"] = name
    return d


def many(n, nation, unit, name):
    return [u(nation, unit, f"{name} ({i + 1})" if n > 1 else name) for i in range(n)]


def legion(number, legate=None, raw=False, units=4, variant=COMMANDER):
    """A legion as a division of its own: four units of legionaries (three at Alesia, where the army is vast)"""
    kind = "raw-legionaries" if raw else "legionaries"
    name = f"Legio {number}"
    return division(ROME, name, legate or f"The legate of the {ordinal(number)}",
                    many(units, ROME, kind, name), variant)


ORDINALS = {"VII": "Seventh", "VIII": "Eighth", "IX": "Ninth", "X": "Tenth", "XI": "Eleventh", "XII": "Twelfth",
            "XIII": "Thirteenth", "XIV": "Fourteenth", "XV": "Fifteenth", "I": "First", "V": "Fifth", "VI": "Sixth"}


def ordinal(number):
    return ORDINALS.get(number, number)


def division(nation, name, commander, units, variant=COMMANDER):
    return {"type": f"{PREFIX[nation]}-division", "name": name, "commander": {"variant": variant, "name": commander},
            "units": units}


def force(fid, nation, name, side, summary, scale, divisions, general=0, notes=(), missing=()):
    d = {"id": fid, "nationId": nation, "name": name, "side": side, "summary": summary,
         "notes": [f"Built on Caesar's Gallic Wars' {LIST_NAMES[nation]} list. The units are ours, in the shares the "
                   f"list asks for: one stands for about {scale} men.", *notes]}
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["brigades"] = divisions
    if general:
        d["generalBrigade"] = general
    return d


def art(src, title, artist, date, page, **kw):
    return {k: v for k, v in {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}.items()
            if v is not None}


def wiki(title):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")}


def battle(bid, name, date, wiki_title, picture, sides, summary, forces, alliances=None):
    d = {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": picture} if picture else {}),
         "sides": {k: {"commander": v} for k, v in sides.items()},
         "summary": summary, "sources": [wiki(wiki_title)], "forces": forces}
    if alliances:
        d["alliances"] = alliances
    return d


R, H, GE, BE, BR, GA = "Roman", "Helvetian", "Germanic", "Belgic", "British", "Gallic"
CAESAR = "Julius Caesar"
# ─── The Arar, June 58 BC ─────────────────────────────────────────────────────────────────────────────────────

def arar():
    roman = force(
        "arar-roman", ROME, "Caesar's Three Legions", R,
        "The three legions Caesar led out of his camp in the third watch of the night, on word from his scouts that "
        "three quarters of the Helvetii were over the Arar and a quarter still on the near bank. They fell on the "
        "Tigurini while they were still busy at the crossing, encumbered with their baggage.",
        "1,000",
        [legion("X", CAESAR, variant=GENERAL),
         legion("IX"),
         legion("VIII"),
         division(ROME, "The horse and light troops", "Dumnorix", [
             u(ROME, "gallic-medium-cavalry", "Aeduan horse"),
             u(ROME, "gallic-light-cavalry", "Gallic horse"),
             u(ROME, "light-infantry-javelins", "Light infantry"),
             u(ROME, "light-infantry-slings", "Slingers"),
         ])],
        notes=["Caesar names neither the three legions nor the officer of his horse; they are ours. Dumnorix, who "
               "led the Aeduan horse that summer and was already plotting with the Helvetii, has them here."])
    tigurini = force(
        "arar-helvetian", HELVETII, "The Tigurini", H,
        "The canton of the Tigurini, a quarter of the Helvetii, still on the east bank of the Saône with their "
        "wagons and families while the rest had crossed on rafts and boats. Caught unawares, most were cut down "
        "and the rest fled into the woods.",
        "1,500",
        [division(HELVETII, "The crossing", "A Tigurine chief", [
            *many(4, HELVETII, "light-infantry-javelins", "Tigurine warriors"),
            u(HELVETII, "medium-warband", "The chief's warband"),
            u(HELVETII, "wagons", "The wagons at the crossing"),
        ]),
         division(HELVETII, "The camp", "Another Tigurine chief", [
             *many(3, HELVETII, "light-infantry-javelins", "Tigurine warriors"),
             u(HELVETII, "light-infantry-slings", "Slingers"),
             u(HELVETII, "light-cavalry", "Tigurine horse"),
         ])],
        notes=["Divico, who had beaten a Roman army in 107 BC at the head of the Tigurini, came to parley after the "
               "battle; who led them at the river is not known.",
               "Caught by surprise: the Tigurini start with their units out of formation, among the wagons."])
    return battle(
        "arar", "The Arar", "June 58 BC", "Battle of the Arar",
        art("/art/divico-und-caesar-960.jpg", "Divico and Caesar", "Karl Jauslin", None, C + "Divico_und_Caesar.jpg"),
        {R: CAESAR, H: "unknown"},
        "The Helvetii, marching west with their families and wagons to new lands, took twenty days to cross the "
        "Saône. Caesar, whose scouts told him three cantons were over and one, the Tigurini, still on the east bank, "
        "marched three legions out at midnight and fell on them as they crossed, cutting most of them down. The "
        "Tigurini had killed a consul and sent his army under the yoke fifty years before, and Caesar's "
        "father-in-law's grandfather with it. He bridged the river in a day and went after the rest.",
        [roman, tigurini])


# ─── Bibracte, 58 BC ──────────────────────────────────────────────────────────────────────────────────────────

def bibracte():
    roman = force(
        "bibracte-roman", ROME, "Caesar's Army", R,
        "Six legions, four veterans drawn up in three lines halfway up the hill and the two newly raised in Cisalpine "
        "Gaul on the summit with the auxiliaries and the baggage, its 4,000 Gallic horse thrown forward to delay the "
        "Helvetii. Caesar sent away his own horse and the others', to put the danger equal and leave no hope of "
        "flight.",
        "1,500",
        [legion("VII"),
         legion("VIII"),
         legion("IX"),
         legion("X", CAESAR, variant=GENERAL),
         division(ROME, "On the summit", "Publius Crassus", [
             *many(2, ROME, "raw-legionaries", "Legio XI"),
             *many(2, ROME, "raw-legionaries", "Legio XII"),
             u(ROME, "light-infantry-javelins", "The auxiliaries"),
             u(ROME, "wagons", "The baggage"),
         ]),
         division(ROME, "The horse", "Dumnorix", [
             *many(2, ROME, "gallic-medium-cavalry", "Aeduan horse"),
             *many(2, ROME, "gallic-light-cavalry", "Gallic horse"),
         ])],
        general=3,
        notes=["The two new legions, XI and XII, stand on the summit as half-strength divisions of raw legionaries: "
               "Caesar kept them out of the fight. Who led them is ours: young Publius Crassus led Caesar's horse "
               "later in the year.",
               "The Gallic horse fell back before the Helvetii and took no more part: they may leave the table "
               "once the battle lines meet."])
    helvetii = force(
        "bibracte-helvetian", HELVETII, "The Helvetii", H,
        "The Helvetii and their allies, who turned back to attack Caesar when he made for Bibracte. They came up the "
        "hill in a dense phalanx, shields locked, and were thrown back by the Roman pila; then 15,000 Boii and "
        "Tulingi, marching in the rear, took the Romans in the flank, and the fight went on into the night around "
        "the wagon laager.",
        "2,500",
        [division(HELVETII, "The phalanx", "Divico", [
            *many(5, HELVETII, "light-infantry-javelins", "Helvetii"),
            *many(2, HELVETII, "medium-warband", "The Helvetian phalanx"),
            u(HELVETII, "heavy-warband", "The nobles' warband"),
            u(HELVETII, "light-cavalry", "Helvetian horse"),
        ], GENERAL),
         division(HELVETII, "The Boii and Tulingi", "A Boian chief", [
             *many(4, HELVETII, "light-infantry-javelins", "Boii and Tulingi"),
             u(HELVETII, "medium-warband", "The Boian warband"),
             u(HELVETII, "light-infantry-slings", "Slingers"),
         ]),
         division(HELVETII, "The laager", "A Rauracan chief", [
             *many(3, HELVETII, "light-infantry-javelins", "Rauraci and Latobrigi"),
             u(HELVETII, "light-infantry-bows", "Archers on the wagons"),
             u(HELVETII, "medium-warband", "Defenders of the laager"),
             u(HELVETII, "wagons", "The wagon laager"),
         ])],
        notes=["Divico, the Tigurini's old leader who had parleyed with Caesar, leads the main body here; the "
               "book's list lets the Helvetii have only a tenth of their army cavalry.",
               "The Boii and Tulingi come on in the Roman flank once the phalanx has been thrown back, as they did."])
    return battle(
        "bibracte", "Bibracte", "58 BC", "Battle of Bibracte",
        art("/art/jauslin-battle-of-bibracte-960.jpg", "The Battle of Bibracte", "Karl Jauslin", "c. 1900",
            C + "Karl_Jauslin_-_The_Battle_of_Bibrakte,_58_BC.jpg"),
        {R: CAESAR, H: "Divico"},
        "Short of grain, Caesar broke off his pursuit of the Helvetii and turned towards Bibracte, the Aedui's great "
        "hill town. The Helvetii, thinking him afraid, turned to follow and attack him. Caesar drew up his four "
        "veteran legions in three lines on a hillside, the two new ones above them with the baggage. The Helvetii "
        "came up in close order, were broken by the volleys of pila, and fell back to a hill a mile off; then the "
        "Boii and Tulingi, coming up behind, fell on the Roman right, and the third line had to turn to meet them. "
        "The battle lasted from midday into the night, ending in the wagon laager. The survivors surrendered and "
        "were sent home to rebuild their towns.",
        [roman, helvetii])


# ─── Vosges, September 58 BC ──────────────────────────────────────────────────────────────────────────────────

def vosges():
    roman = force(
        "vosges-roman", ROME, "Caesar's Army", R,
        "Six legions in three lines, a legate or quaestor over each so that every man might have a witness to his "
        "courage, its auxiliaries drawn up before the smaller camp to look like more legions. Caesar opened the "
        "battle on the right, where the German line looked weakest; when the Roman left was pressed, young Publius "
        "Crassus, with the horse, sent the third line to its help.",
        "1,500",
        [legion("X", CAESAR, variant=GENERAL),
         legion("VII"),
         legion("VIII"),
         legion("IX"),
         legion("XI", raw=True),
         legion("XII", raw=True),
         division(ROME, "The horse and auxiliaries", "Publius Crassus", [
             *many(2, ROME, "gallic-medium-cavalry", "Gallic horse"),
             u(ROME, "gallic-light-cavalry", "Gallic light horse"),
             *many(2, ROME, "light-infantry-javelins", "The auxiliaries"),
             u(ROME, "light-infantry-slings", "Slingers"),
         ])],
        notes=["Caesar opened on his right, by the Tenth, his favourite: he leads it here. Crassus, commanding the "
               "horse, may move the third line where it is needed, as he did."])
    german = force(
        "vosges-germanic", GERMANI, "Ariovistus's Army", GE,
        "The Germans Ariovistus had brought over the Rhine to fight for the Sequani, and stayed to rule: drawn up "
        "by tribes at equal distances, Harudes, Marcomanni, Triboci, Vangiones, Nemetes, Sedusii and Suebi, with "
        "their wagons and carts drawn round behind them and their women on them, weeping and begging them not to "
        "let them be made slaves. They charged so fast that the Romans had no time to throw their pila.",
        "3,000",
        [division(GERMANI, "The Harudes and Marcomanni", "A chief of the Harudes", [
            *many(3, GERMANI, "light-infantry-javelins", "Harudes"),
            *many(3, GERMANI, "light-infantry-javelins", "Marcomanni"),
            u(GERMANI, "medium-warband", "The Marcomannic warband"),
            u(GERMANI, "light-cavalry", "Horsemen with foot among them"),
        ]),
         division(GERMANI, "The Triboci, Vangiones and Nemetes", "A chief of the Triboci", [
             *many(2, GERMANI, "light-infantry-javelins", "Triboci"),
             *many(2, GERMANI, "light-infantry-javelins", "Vangiones"),
             *many(2, GERMANI, "light-infantry-javelins", "Nemetes"),
             u(GERMANI, "medium-warband", "The Tribocan warband"),
         ]),
         division(GERMANI, "The Sedusii and Suebi", "Ariovistus", [
             *many(2, GERMANI, "light-infantry-javelins", "Sedusii"),
             *many(3, GERMANI, "light-infantry-javelins", "Suebi"),
             u(GERMANI, "medium-warband", "The Suebian warband"),
             u(GERMANI, "heavy-warband", "Ariovistus's retinue"),
             *many(2, GERMANI, "light-cavalry", "Suebian horse"),
             u(GERMANI, "wagons", "The wagons and the women"),
         ], GENERAL)],
        general=2,
        notes=["Caesar gives the tribes' order but not which stood where: the Suebi, Ariovistus's own, are on the "
               "left facing the Tenth, which broke them first.",
               "Ariovistus's 6,000 horsemen fought with as many picked foot running beside them, holding their "
               "manes: here Light cavalry, as many as the list allows."])
    return battle(
        "vosges", "Vosges", "September 58 BC", "Battle of Vosges (58 BC)",
        art("/art/geiger-caesar-and-ariovistus-960.jpg", "Caesar and Ariovistus", "Johann Nepomuk Geiger", "1873",
            C + "Caesar_and_Ariovistus_(meeting_before_the_battle)_by_Johann_Nepomuk_Geiger.jpg"),
        {R: CAESAR, GE: "Ariovistus"},
        "Ariovistus, king of the Suebi, had crossed the Rhine to fight for the Sequani against the Aedui, and stayed "
        "to rule them, bringing more Germans over every year. The Gauls begged Caesar for help. He seized Vesontio "
        "before Ariovistus could and marched into the plain of Alsace; his men, frightened by tales of the Germans, "
        "nearly mutinied until he said he would go on with the Tenth alone. For days Ariovistus would not fight, and "
        "Caesar learned from prisoners that the wise women had forbidden it before the new moon; so he marched up to "
        "the German camp and forced a battle. The Germans broke and fled to the Rhine, fifty miles off, where few "
        "escaped. Ariovistus got away in a small boat.",
        [roman, german])


# ─── The Axona, 57 BC ─────────────────────────────────────────────────────────────────────────────────────────

def axona():
    roman = force(
        "axona-roman", ROME, "Caesar's Army", R,
        "Eight legions, six drawn up before a camp on the hill above the Aisne with a trench and forts full of "
        "artillery at either flank, two left in the camp. When the Belgae tried to cross the river below, Caesar "
        "sent his horse and his Numidians, Cretan archers and Balearic slingers over the bridge to fall on them in "
        "the fords.",
        "2,000",
        [legion("X", CAESAR, variant=GENERAL),
         legion("VII"),
         legion("VIII"),
         legion("IX"),
         legion("XIII", raw=True, units=2),
         legion("XIV", raw=True, units=2),
         division(ROME, "The bridge", "Quintus Titurius Sabinus", [
             u(ROME, "numidian-light-cavalry", "Numidians"),
             u(ROME, "light-infantry-bows", "Cretan archers"),
             u(ROME, "light-infantry-slings", "Balearic slingers"),
             u(ROME, "gallic-medium-cavalry", "The horse"),
             u(ROME, "gallic-light-cavalry", "Remi horse"),
         ]),
         division(ROME, "The forts on the flanks", "A tribune of the artillery", [
             *many(2, ROME, "scorpion", "Scorpions"),
             *many(2, ROME, "raw-legionaries", "Legio XI and XII"),
         ])],
        notes=["The two newest legions, XIII and XIV, stayed in the camp; XI and XII guard the forts at the ends of "
               "the trenches. Sabinus held the bridge and the fort beyond it with six cohorts; he leads the light "
               "troops that crossed it here.",
               "Lay the river across the table below the Roman line, with fords for the Belgae to try."])
    belgae = force(
        "axona-belgic", BELGAE, "The Belgic Host", BE,
        "The Belgic league under Galba, king of the Suessiones, which marched south against the Remi, Rome's allies, "
        "and camped on the far side of the marsh from Caesar. Unwilling to cross it, it tried to ford the Aisne "
        "below the Roman camp and was cut down in the water; with its food running out and the Aedui in the "
        "Bellovaci's lands, it broke up and went home.",
        "5,000",
        [division(BELGAE, "The Suessiones", "Galba", [
            *many(3, BELGAE, "light-infantry-javelins", "Suessiones"),
            u(BELGAE, "medium-warband", "The Suessionian warband"),
            u(BELGAE, "heavy-warband", "Galba's retinue"),
            u(BELGAE, "light-cavalry", "Suessionian horse"),
        ], GENERAL),
         division(BELGAE, "The Bellovaci", "A Bellovacan chief", [
             *many(3, BELGAE, "light-infantry-javelins", "Bellovaci"),
             u(BELGAE, "medium-warband", "The Bellovacan warband"),
             u(BELGAE, "light-infantry-slings", "Slingers"),
         ]),
         division(BELGAE, "The Nervii and the north", "A Nervian chief", [
             *many(3, BELGAE, "light-infantry-javelins", "Nervii, Atrebates and Ambiani"),
             u(BELGAE, "medium-warband", "The Nervian warband"),
             u(BELGAE, "medium-cavalry", "Belgic horse"),
         ]),
         division(BELGAE, "At the fords", "A Morinian chief", [
             *many(3, BELGAE, "light-infantry-javelins", "Morini, Menapii and Caleti"),
             u(BELGAE, "light-infantry-bows", "Archers"),
             u(BELGAE, "light-cavalry", "Belgic light horse"),
         ])],
        notes=["Caesar counts 288,000 warriors, which no one believes; the units here stand for many more men than "
               "the Romans'. Only part of the host tried the fords."])
    return battle(
        "axona", "The Axona", "57 BC", "Battle of the Axona",
        art("/art/holmes-operations-on-the-aisne-960.jpg", "Operations on the Aisne", "T. Rice Holmes", "1899",
            C + "108_of_'Cæsar's_Conquest_of_Gaul'_(11253491253).jpg"),
        {R: CAESAR, BE: "Galba"},
        "The Belgae, alarmed by Roman legions wintering in Gaul, gathered under Galba of the Suessiones. Caesar, "
        "with eight legions, marched to the Remi, who had come over to him, and camped above the Aisne, holding the "
        "bridge. The Belgae besieged the Remi's town of Bibrax, then came on and camped two miles from him, a marsh "
        "between. Caesar drew up before his camp with trenches and artillery forts protecting his flanks, but "
        "neither side would cross the marsh; the Belgae instead tried to ford the river behind him, and his light "
        "troops and horse caught them in the water and killed great numbers. Short of food, the host broke up, and "
        "Caesar took the tribes one by one.",
        [roman, belgae])


# ─── The Sabis, 57 BC ─────────────────────────────────────────────────────────────────────────────────────────

def sabis():
    roman = force(
        "sabis-roman", ROME, "Caesar's Army", R,
        "Six veteran legions making camp on the hill above the Sambre, the two new ones still back with the "
        "baggage. Its horse and light troops crossed the river and were driven back; then the Nervii came over "
        "after them so fast that the legions fought where they stood, each by its own standards, the Ninth and "
        "Tenth on the left, the Eleventh and Eighth in the centre, the Twelfth and Seventh on the right.",
        "1,500",
        [division(ROME, "The left", "Titus Labienus", [
            *many(2, ROME, "legionaries", "Legio IX"),
            *many(2, ROME, "legionaries", "Legio X"),
        ]),
         division(ROME, "The centre", "A legate of the centre", [
             *many(2, ROME, "legionaries", "Legio XI"),
             *many(2, ROME, "legionaries", "Legio VIII"),
         ]),
         division(ROME, "The right", CAESAR, [
             *many(2, ROME, "legionaries", "Legio XII"),
             *many(2, ROME, "legionaries", "Legio VII"),
         ], GENERAL),
         division(ROME, "The horse and light troops", "The prefect of horse", [
             u(ROME, "gallic-medium-cavalry", "The horse"),
             u(ROME, "gallic-light-cavalry", "Treveran horse"),
             u(ROME, "numidian-light-cavalry", "Numidians"),
             u(ROME, "light-infantry-slings", "Slingers"),
             u(ROME, "light-infantry-bows", "Archers"),
         ]),
         division(ROME, "The baggage", "The legate of the Thirteenth", [
             *many(2, ROME, "raw-legionaries", "Legio XIII"),
             *many(2, ROME, "raw-legionaries", "Legio XIV"),
             u(ROME, "wagons", "The baggage train"),
         ])],
        general=2,
        notes=["Caught making camp: the Roman legions start out of formation, and the baggage division comes on "
               "late, behind the Roman line, as the two new legions did.",
               "Each wing is two legions, at two units each: Caesar's legions were well under strength after the "
               "year's fighting."])
    belgae = force(
        "sabis-belgic", BELGAE, "The Nervii and their Allies", BE,
        "The Nervii, the fiercest of the Belgae, who let no traders in and drank no wine, with the Atrebates and "
        "Viromandui, waiting in the woods across the river with their women and old men sent away to the marshes. "
        "When the first Roman baggage came in sight they charged down, across the river and up the hill so fast "
        "they seemed to be in the woods, in the water and on the Romans at once.",
        "3,000",
        [division(BELGAE, "The Atrebates", "A chief of the Atrebates", [
            *many(3, BELGAE, "light-infantry-javelins", "Atrebates"),
            u(BELGAE, "medium-warband", "The Atrebatian warband"),
            u(BELGAE, "light-cavalry", "Atrebatian horse"),
        ]),
         division(BELGAE, "The Viromandui", "A chief of the Viromandui", [
             *many(3, BELGAE, "light-infantry-javelins", "Viromandui"),
             u(BELGAE, "medium-warband", "The Viromanduan warband"),
             u(BELGAE, "light-infantry-slings", "Slingers"),
         ]),
         division(BELGAE, "The Nervii", "Boduognatus", [
             *many(4, BELGAE, "light-infantry-javelins", "Nervii"),
             u(BELGAE, "medium-warband", "The Nervian warband"),
             u(BELGAE, "heavy-warband", "Boduognatus's retinue"),
             u(BELGAE, "fanatic-warband", "The Nervii who fought on over their dead"),
             u(BELGAE, "light-cavalry", "Nervian horse"),
         ], GENERAL)],
        general=2,
        notes=["The Atrebates faced the Roman left, the Viromandui the centre and the Nervii the right, as Caesar "
               "has it. The Aduatuci were on their way, and turned back on hearing of the battle."],
        missing=[("The Aduatuci", "still on the march, and turned back when they heard of the defeat")])
    return battle(
        "sabis", "The Sabis", "57 BC", "Battle of the Sabis",
        art("/art/holmes-battle-of-the-sambre-960.jpg", "The Battle of Neuf-Mesnil", "T. Rice Holmes", "1899",
            C + "114_of_'Cæsar's_Conquest_of_Gaul'_(11253557015).jpg"),
        {R: CAESAR, BE: "Boduognatus"},
        "The Nervii, the fiercest of the Belgae, waited in the woods across the Sambre with the Atrebates and "
        "Viromandui, having learned from deserters that each Roman legion marched with its baggage behind it. When "
        "the legions began to make camp on the hill above the river, they charged across it before the Romans could "
        "form, catching them with their helmets off and their shields still covered. On the left the Ninth and "
        "Tenth drove the Atrebates back over the river and took their camp; but on the right the Twelfth and "
        "Seventh were surrounded, their centurions down. Caesar seized a shield and went into the front rank; the "
        "two new legions came up, and Labienus sent the Tenth back. The Nervii fought on over their own dead until "
        "few were left.",
        [roman, belgae])


# ─── The landing in Britain, August 55 BC ─────────────────────────────────────────────────────────────────────

def britain55():
    roman = force(
        "britain-55-roman", ROME, "Caesar's Two Legions", R,
        "The Seventh and Tenth legions, crammed into eighty transports, their horse storm-bound in Gaul. The ships "
        "rode too deep to come in close, and the men, weighed down by their arms, hung back from the water until "
        "the eagle-bearer of the Tenth leapt in. Caesar ran the warships in on the Britons' flank to sweep the beach "
        "with slings, arrows and artillery.",
        "1,000",
        [legion("X", CAESAR, variant=GENERAL),
         legion("VII"),
         division(ROME, "The warships", "A quaestor", [
             *many(2, ROME, "scorpion", "Artillery on the warships"),
             u(ROME, "light-infantry-slings", "Slingers on the warships"),
             u(ROME, "light-infantry-bows", "Archers on the warships"),
             *many(2, ROME, "legionaries", "Marines and the boats' crews"),
         ])],
        notes=["The legions come ashore from the sea: they start in the water, and fight as if in difficult "
               "ground until they reach the beach.",
               "No horse: the eighteen transports carrying it were driven back by the wind."],
        missing=[("Caesar's horse", "in eighteen transports that the wind drove back to Gaul")])
    britons = force(
        "britain-55-british", BRITONS, "The Britons of Kent", BR,
        "The Britons who had followed the Roman fleet along the cliffs and were drawn up on the beach, sending their "
        "horse and chariots ahead into the shallows, and who knew every foot of the ground.",
        "1,000",
        [division(BRITONS, "On the beach", "A king of Kent", [
            *many(4, BRITONS, "light-infantry-javelins", "Cantiaci"),
            u(BRITONS, "medium-warband", "A king's warband"),
            u(BRITONS, "chariots", "Chariots in the shallows"),
        ], GENERAL),
         division(BRITONS, "Along the shore", "Another king of Kent", [
             *many(4, BRITONS, "light-infantry-javelins", "Cantiaci"),
             u(BRITONS, "light-infantry-slings", "Slingers"),
             u(BRITONS, "light-cavalry", "British horse"),
         ])],
        notes=["Caesar names four kings in Kent in the next year: Cingetorix, Carvilius, Taximagulus and Segovax. "
               "Which led on the beach is not known.",
               "The book lets the Britons have only a tenth of their units cavalry, half of it chariots."])
    return battle(
        "britain-55", "The landing in Britain", "August 55 BC", "Julius Caesar's invasions of Britain",
        art("/art/doyle-standard-bearer-of-the-tenth-legion-960.jpg", "The Standard Bearer of the Tenth Legion",
            "James William Edmund Doyle", "1864",
            C + "A_Chronicle_of_England_-_Page_005_-_The_Standard_Bearer_of_the_Tenth_Legion.jpg"),
        {R: CAESAR, BR: "unknown"},
        "Late in the season Caesar crossed to Britain with two legions, to see the island and punish its peoples for "
        "helping the Gauls. He found the Britons waiting on the cliffs of Dover and sailed on up the coast to an open "
        "beach, but they followed along the shore and stood in the water to meet him. The transports rode too deep "
        "to come in close, and his men hung back until the eagle-bearer of the Tenth jumped into the sea, calling "
        "on them to follow unless they wanted to betray the eagle. They fought their way ashore, but with his "
        "cavalry still in Gaul Caesar could not follow up, and a storm wrecked his ships. He took hostages and "
        "went back.",
        [roman, britons])


# ─── Cassivellaunus's stronghold, 54 BC ───────────────────────────────────────────────────────────────────────

def britain54():
    roman = force(
        "britain-54-roman", ROME, "Caesar's Army in Britain", R,
        "Five legions and 2,000 horse, the largest fleet the Channel had seen: harried by Cassivellaunus's chariots "
        "from the Stour to the Thames, it forced the river at the only ford, guided by the Trinovantes to his "
        "stronghold among the woods and marshes, and stormed it from two sides.",
        "1,000",
        [legion("X", CAESAR, variant=GENERAL),
         legion("VII"),
         legion("IX"),
         legion("XI"),
         legion("XIV", raw=True),
         division(ROME, "The horse", "Commius", [
             *many(2, ROME, "gallic-medium-cavalry", "Gallic horse"),
             *many(2, ROME, "gallic-light-cavalry", "Gallic light horse"),
             u(ROME, "light-infantry-javelins", "Light infantry"),
         ])],
        notes=["Caesar does not say which five legions went; these are ours. Commius of the Atrebates, whom he had "
               "made king and sent ahead to the Britons, went with him.",
               "A storming: lay out the stronghold's rampart and ditch in the woods, and let the Romans come at it "
               "from two sides."])
    britons = force(
        "britain-54-british", BRITONS, "Cassivellaunus's Britons", BR,
        "The Britons who chose Cassivellaunus, king of the lands north of the Thames, to lead them. Knowing he could "
        "not beat the legions in battle, he sent most of his army home and kept 4,000 chariots to harass the Roman "
        "columns and foragers; when his allies went over to Caesar, he fell back on his stronghold.",
        "1,000",
        [division(BRITONS, "The stronghold", "Cassivellaunus", [
            *many(4, BRITONS, "light-infantry-javelins", "Catuvellauni"),
            u(BRITONS, "heavy-warband", "Cassivellaunus's retinue"),
            u(BRITONS, "medium-warband", "The defenders of the rampart"),
            u(BRITONS, "light-infantry-slings", "Slingers on the rampart"),
            u(BRITONS, "wagons", "The cattle and stores"),
        ], GENERAL),
         division(BRITONS, "In the woods", "A Catuvellaunian chief", [
             *many(4, BRITONS, "light-infantry-javelins", "Warriors in the woods"),
             u(BRITONS, "light-infantry-bows", "Archers"),
             u(BRITONS, "chariots", "Chariots"),
             u(BRITONS, "light-cavalry", "British horse"),
         ])],
        notes=["Caesar gives 4,000 chariots, but the book lets the Britons have only a tenth of their units "
               "cavalry, half of it chariots: one unit here stands for many."])
    return battle(
        "britain-54", "Cassivellaunus's stronghold", "54 BC", "Julius Caesar's invasions of Britain", None,
        {R: CAESAR, BR: "Cassivellaunus"},
        "Caesar came back the next summer with five legions and 2,000 horse in 800 ships, and landed unopposed. The "
        "Britons put aside their quarrels and chose Cassivellaunus to lead them. Beaten at the Stour, he sent most "
        "of his army home and fought on with chariots, harrying the Roman columns and their foragers. Caesar forced "
        "the Thames at the one ford, through stakes in the water; the Trinovantes, whose king Cassivellaunus had "
        "killed, came over to him with other tribes and showed him the way to Cassivellaunus's stronghold among the "
        "woods and marshes. He stormed it from two sides, taking many cattle; an attack by the kings of Kent on his "
        "ships failed, and Cassivellaunus gave hostages and tribute.",
        [roman, britons])


# ─── Atuatuca, winter 54 BC ───────────────────────────────────────────────────────────────────────────────────

def atuatuca():
    roman = force(
        "atuatuca-roman", ROME, "Sabinus and Cotta's Column", R,
        "A newly raised legion and five cohorts, wintering among the Eburones under the legates Sabinus and Cotta. "
        "Persuaded by Ambiorix that the Germans were coming over the Rhine, they marched out at dawn in a long "
        "column with their baggage, into a wooded valley where the Eburones were waiting on both sides. They formed "
        "a circle and fought from sunrise until the eighth hour.",
        "1,000",
        [division(ROME, "The van", "Quintus Titurius Sabinus", [
            *many(3, ROME, "raw-legionaries", "Legio XIV"),
            u(ROME, "light-infantry-slings", "Slingers"),
        ]),
         division(ROME, "The rear", "Lucius Aurunculeius Cotta", [
             *many(3, ROME, "raw-legionaries", "Legio XIV"),
             *many(2, ROME, "legionaries", "The five cohorts"),
             u(ROME, "wagons", "The baggage"),
         ]),
         division(ROME, "The horse", "A prefect of horse", [
             u(ROME, "gallic-light-cavalry", "Spanish horse"),
             *many(3, ROME, "raw-legionaries", "Legio XIV"),
         ])],
        notes=["The legion is Caesar's newest, raised across the Po: Raw legionaries. The five cohorts came from "
               "another legion, here veterans.",
               "Strung out on the march in the valley: the Romans start in column of march with the Eburones "
               "on both sides of them. Cotta, the abler of the two, is the general here; Sabinus went to parley "
               "and was killed."],
        general=1)
    belgae = force(
        "atuatuca-belgic", BELGAE, "The Eburones", BE,
        "The Eburones of Ambiorix and Catuvolcus, two miles from the camp in the woods on either side of a deep "
        "valley. They closed both ends of the column, and when the Romans formed their circle, Ambiorix had his men "
        "throw from a distance and give way wherever the cohorts charged, then come back on them as they returned "
        "to their places.",
        "1,000",
        [division(BELGAE, "Ambiorix's men", "Ambiorix", [
            *many(4, BELGAE, "light-infantry-javelins", "Eburones"),
            u(BELGAE, "medium-warband", "Ambiorix's warband"),
            u(BELGAE, "light-cavalry", "Eburonian horse"),
        ], GENERAL),
         division(BELGAE, "Catuvolcus's men", "Catuvolcus", [
             *many(4, BELGAE, "light-infantry-javelins", "Eburones"),
             u(BELGAE, "light-infantry-slings", "Slingers"),
             u(BELGAE, "medium-warband", "Catuvolcus's warband"),
         ])],
        notes=["The Eburones start hidden in the woods on both sides of the valley, and the Romans may not shoot "
               "at them until they show themselves."])
    return battle(
        "atuatuca", "Atuatuca", "Winter 54 BC", "Ambiorix",
        art("/art/dodge-sabinus-battle-960.jpg", "Sabinus's Battle", "Theodore Ayrault Dodge", "1892",
            C + "Sabinus's_battle_(Caesarː_A_History_Of_The_Art_Of_War_Among_The_Romans_Down_To_The_End,_vol._I,_1892).jpg"),
        {R: "Lucius Aurunculeius Cotta", BE: "Ambiorix"},
        "After a poor harvest Caesar spread his legions in winter quarters across northern Gaul. Ambiorix, king of "
        "the Eburones, attacked the camp of Sabinus and Cotta at Atuatuca, then, beaten off, told them as a friend "
        "that all Gaul had risen and the Germans were crossing the Rhine, and swore them a safe passage to the "
        "nearest legion. Against Cotta's advice, Sabinus led the column out at dawn. Two miles on, in a wooded "
        "valley, the Eburones fell on it from both sides. The Romans fought in a circle for most of the day; "
        "Sabinus went to parley with Ambiorix and was cut down, and Cotta died fighting with most of the men. The "
        "few who got back to the camp killed themselves that night. Fifteen cohorts were lost, and Ambiorix set "
        "the Belgae alight.",
        [roman, belgae])


# ─── Avaricum, 52 BC ──────────────────────────────────────────────────────────────────────────────────────────

def avaricum():
    roman = force(
        "avaricum-roman", ROME, "Caesar's Army", R,
        "Caesar's legions before the one side of Avaricum not cut off by river and marsh, building in the cold and "
        "rain a terrace 330 feet wide and 80 high, with two towers, while the Gauls undermined it and set it on "
        "fire. On a day of pouring rain, with the guard on the walls slack, the legionaries went up the terrace and "
        "over.",
        "1,500",
        [legion("X", CAESAR, variant=GENERAL),
         legion("VII"),
         legion("VIII"),
         legion("IX"),
         division(ROME, "The siege works", "Gaius Trebonius", [
             u(ROME, "onager", "Stone-throwers"),
             *many(2, ROME, "scorpion", "Scorpions in the towers"),
             u(ROME, "ballista", "Ballistae"),
             *many(2, ROME, "legionaries", "Legio XI"),
             *many(2, ROME, "legionaries", "Legio XII"),
         ]),
         division(ROME, "The allies", "An Aeduan chief", [
             *many(2, ROME, "medium-warband", "Aedui and Boii"),
             u(ROME, "gallic-medium-cavalry", "Aeduan horse"),
             u(ROME, "light-infantry-javelins", "Gallic light infantry"),
         ])],
        notes=["A storming: the Romans come over the wall from the siege terrace, in a downpour that keeps the "
               "Gauls off the ramparts. Trebonius, who had charge of the works at Massilia later, has them here."])
    gauls = force(
        "avaricum-gallic", GAULS, "The Defenders of Avaricum", GA,
        "The Bituriges' finest town, which they begged Vercingetorix not to burn with the rest, held by picked men "
        "he sent in. They countered the siege terrace with mines, hooks and fire, held by men on the walls who "
        "stepped up one after another as each was killed by a scorpion; at the last they formed in the market "
        "place, then fled, and almost all, women and children too, were cut down.",
        "1,500",
        [division(GAULS, "The walls", "A chief of the Bituriges", [
            *many(3, GAULS, "light-infantry-javelins", "Bituriges"),
            u(GAULS, "medium-warband", "The garrison's picked men"),
            u(GAULS, "light-infantry-bows", "Archers on the walls"),
            u(GAULS, "light-infantry-slings", "Slingers on the walls"),
        ], GENERAL),
         division(GAULS, "The market place", "Another chief of the Bituriges", [
             *many(3, GAULS, "light-infantry-javelins", "The townsmen"),
             u(GAULS, "medium-warband", "Vercingetorix's picked men"),
             u(GAULS, "heavy-warband", "The nobles of Avaricum"),
         ])],
        notes=["Vercingetorix stayed in his camp sixteen miles off and is not here.",
               "Of some 40,000 in the town Caesar says 800 got away."])
    return battle(
        "avaricum", "Siege of Avaricum", "52 BC", "Avaricum",
        art("/art/allen-greenough-avaricum-960.jpg", "Avaricum", "Allen and Greenough's Caesar", "1898",
            C + "Caesar's_Gallic_war;_(Allen_and_Greenough's_ed.)_(1898)_(14594767238).jpg"),
        {R: CAESAR, GA: "unknown"},
        "In the winter of 52 BC the Gauls rose under Vercingetorix of the Arverni. Caesar crossed the Cévennes in "
        "the snow to his legions, and Vercingetorix answered by burning the towns and farms in his path to starve "
        "him; but the Bituriges begged him to spare Avaricum, their finest town, guarded by river and marsh. Caesar "
        "besieged it, building a great terrace against its one approachable side through weeks of cold and rain, "
        "short of grain, while the Gauls undermined it and set it alight. On a day of pouring rain he sent his men "
        "up the terrace and over the walls. Of some 40,000 inside, he says, 800 reached Vercingetorix.",
        [roman, gauls])


# ─── Gergovia, 52 BC ──────────────────────────────────────────────────────────────────────────────────────────

def gergovia():
    roman = force(
        "gergovia-roman", ROME, "Caesar's Army", R,
        "Six legions before Gergovia, which had taken the hill below the town and held the small camp there. Caesar "
        "sent them up to seize the Gallic camps on the slope while a feint drew Vercingetorix's men to the other "
        "side. They took the camps; but the recall was not heard, and the Eighth and the men round it went on up "
        "to the wall, where the Gauls came back on them. The Thirteenth, from the small camp, and the Tenth, with "
        "Caesar, covered the retreat.",
        "1,500",
        [legion("VIII", "Lucius Fabius, centurion"),
         legion("VII"),
         legion("IX"),
         legion("X", CAESAR, variant=GENERAL),
         legion("XIII", "Titus Sextius"),
         division(ROME, "The Aedui and the horse", "Eporedorix", [
             *many(2, ROME, "medium-warband", "Aedui"),
             u(ROME, "gallic-medium-cavalry", "Aeduan horse"),
             u(ROME, "german-light-cavalry", "German horse"),
             u(ROME, "light-infantry-javelins", "Light infantry"),
         ])],
        general=3,
        notes=["The centurion Lucius Fabius, who swore to be first on the wall and was killed on it, leads the "
               "Eighth here.",
               "The Aedui came up on the Roman right with their right shoulders bare, the sign of allies, but were "
               "taken for the enemy: when they come on, the Roman units near them test their morale as if attacked "
               "in the flank."])
    gauls = force(
        "gergovia-gallic", GAULS, "Vercingetorix's Army", GA,
        "Vercingetorix's army, encamped on the slope below Gergovia's walls behind a six-foot wall of stones. "
        "Drawn off to fortify the far ridge, it came back at a run when the Romans broke into its camps, catching "
        "Teutomatus, king of the Nitiobriges, half dressed in his tent; it threw the legionaries off the wall and "
        "drove them down the hill.",
        "1,500",
        [division(GAULS, "The camps on the slope", "Teutomatus", [
            *many(3, GAULS, "light-infantry-javelins", "Nitiobriges"),
            u(GAULS, "medium-warband", "Teutomatus's warband"),
            u(GAULS, "light-infantry-slings", "Slingers"),
        ]),
         division(GAULS, "The walls", "A chief of the Arverni", [
             *many(3, GAULS, "light-infantry-javelins", "Arverni"),
             u(GAULS, "light-infantry-bows", "Archers on the walls"),
             u(GAULS, "medium-warband", "The town's defenders"),
         ]),
         division(GAULS, "Back from the ridge", "Vercingetorix", [
             *many(3, GAULS, "light-infantry-javelins", "Arverni"),
             u(GAULS, "heavy-warband", "Vercingetorix's retinue"),
             u(GAULS, "medium-warband", "The Arvernian warband"),
             *many(2, GAULS, "light-cavalry", "Gallic horse"),
             u(GAULS, "medium-cavalry", "Arvernian horse"),
         ], GENERAL)],
        general=2,
        notes=["Vercingetorix's division starts off the table on the far ridge, and comes back once the Romans are "
               "in the camps."])
    return battle(
        "gergovia", "Gergovia", "52 BC", "Battle of Gergovia",
        art("/art/thorigny-battle-of-gergovia-960.jpg", "The Battle of Gergovia", "Félix Thorigny", "c. 1867",
            C + "Battle_of_Gergovia_(F._Thorigny).png"),
        {R: CAESAR, GA: "Vercingetorix"},
        "From Avaricum Caesar marched into the Arverni's own country and laid siege to Vercingetorix in Gergovia, "
        "high on its plateau. Too strong to storm or starve, the town looked unassailable until Caesar saw the "
        "Gauls had drawn off to fortify a ridge on its far side. He sent his legions up to take the camps on the "
        "slope below the walls, and they did; but they did not hear, or would not heed, the recall, and pressed on "
        "up to the walls, where the Gauls came racing back. The Aedui coming up on their flank were taken for the "
        "enemy. The legions were driven down with the loss of 46 centurions and 700 men, and Caesar gave up the "
        "siege, his only defeat by Vercingetorix. The Aedui went over to the revolt.",
        [roman, gauls])


# ─── Lutetia, 52 BC ───────────────────────────────────────────────────────────────────────────────────────────

def lutetia():
    roman = force(
        "lutetia-roman", ROME, "Labienus's Army", R,
        "Four legions and 2,000 horse that Caesar sent with Labienus against the Parisii and Senones. Cut off from "
        "Agedincum, Labienus left five cohorts at his camp to make a noise like a whole army breaking camp, sent "
        "boats splashing up the river, and crossed the Seine below with the rest in the night; on the plain the "
        "Seventh broke the Gallic left and took the rest in the rear.",
        "1,000",
        [legion("VII"),
         legion("XII"),
         legion("IX", "Titus Labienus", variant=GENERAL),
         division(ROME, "The horse", "A prefect of horse", [
             *many(2, ROME, "gallic-medium-cavalry", "Gallic horse"),
             *many(2, ROME, "legionaries", "Legio XIV, in reserve"),
         ])],
        general=2,
        notes=["Livius gives the legions as VII, IX, XII and XIV; the Fourteenth's five cohorts were left at the "
               "camp. The Seventh fought on the right, the Twelfth on the left.",
               "The Seventh's tribunes led it round into the Gallic rear: once the Gallic left is beaten, the "
               "Seventh may move into their rear without an order."])
    gauls = force(
        "lutetia-gallic", GAULS, "Camulogenus's Army", GA,
        "The Parisii, Senones and Aulerci under the old Aulercan Camulogenus, given the command for his skill in "
        "war. They burned Lutetia and its bridges and held the far bank of the Seine against Labienus; tricked by "
        "his feints, they split their army three ways, and the main body, caught on the plain, fought where it "
        "stood around its old leader until it was cut down.",
        "1,000",
        [division(GAULS, "The left", "A chief of the Senones", [
            *many(3, GAULS, "light-infantry-javelins", "Senones"),
            u(GAULS, "medium-warband", "Senonian warband"),
            u(GAULS, "light-cavalry", "Gallic horse"),
        ]),
         division(GAULS, "The right", "Camulogenus", [
             *many(3, GAULS, "light-infantry-javelins", "Aulerci"),
             u(GAULS, "medium-warband", "Aulercan warband"),
             u(GAULS, "heavy-warband", "Camulogenus's retinue"),
         ], GENERAL),
         division(GAULS, "On the hill", "A chief of the Parisii", [
             *many(3, GAULS, "light-infantry-javelins", "Parisii"),
             u(GAULS, "light-infantry-slings", "Slingers"),
             u(GAULS, "medium-warband", "The reserve"),
         ])],
        general=1,
        notes=["The Gauls' reserve took a hill near the field, but could not turn the battle: it comes on there."])
    return battle(
        "lutetia", "Lutetia", "52 BC", "Battle of Lutetia",
        art("/art/robida-lutetia-burned-960.jpg", "Lutetia Burned at the Romans' Coming", "Albert Robida", "1895",
            C + "Albert_Robida_-_Burning_of_Lutetia_before_incoming_Romans,_52_BC.jpg"),
        {R: "Titus Labienus", GA: "Camulogenus"},
        "While Caesar marched on Gergovia, he sent Labienus with four legions against the Parisii and Senones. The "
        "Gauls under the aged Camulogenus held the marshes before Lutetia, an island town in the Seine, and when "
        "Labienus went round them they burned the town and its bridges. Hearing that Caesar had failed at Gergovia "
        "and the Aedui had risen, and with the Bellovaci arming behind him, Labienus had to get back to Agedincum. "
        "He sent five cohorts to make a show of breaking camp and boats noisily up the river, and crossed the Seine "
        "downstream in the night. The Gauls split up to meet each threat; the main body was caught on the plain and "
        "destroyed, Camulogenus with it.",
        [roman, gauls])


# ─── Alesia, September 52 BC ──────────────────────────────────────────────────────────────────────────────────

def alesia():
    roman = force(
        "alesia-roman", ROME, "Caesar's Army", R,
        "Ten or eleven legions inside two rings of works, eleven miles facing in and fourteen facing out: ditches, "
        "ramparts, towers, and fields of sharpened stakes and hidden pits. Attacked from both sides at once, the "
        "legates held their sectors; at the crisis Labienus led six cohorts against Vercassivellaunus at the north "
        "camp, Caesar came up in his scarlet cloak, and the German horse took the Gauls in the rear.",
        "2,500",
        [legion("X", CAESAR, units=3, variant=GENERAL),
         legion("VII", "Titus Labienus", units=3),
         legion("VIII", "Mark Antony", units=3),
         legion("IX", "Gaius Trebonius", units=3),
         legion("XI", "Decimus Brutus", units=3),
         legion("XIV", "Gaius Fabius", units=3),
         division(ROME, "The north camp", "Gaius Antistius Reginus", [
             *many(2, ROME, "legionaries", "Legio XII"),
             *many(2, ROME, "legionaries", "Legio XIII"),
         ]),
         division(ROME, "The works", "A legate of the works", [
             *many(2, ROME, "legionaries", "Legio I"),
             *many(2, ROME, "raw-legionaries", "Legio XV"),
             *many(2, ROME, "scorpion", "Scorpions in the towers"),
             u(ROME, "ballista", "Ballistae"),
         ]),
         division(ROME, "The horse", "The prefect of horse", [
             *many(2, ROME, "german-medium-cavalry", "The German horse"),
             *many(2, ROME, "gallic-medium-cavalry", "Gallic horse"),
             u(ROME, "light-infantry-javelins", "German foot with the horse"),
             *many(2, ROME, "light-infantry-bows", "Archers"),
         ])],
        notes=["A legion is three units here, the army being so large. Reginus and Caninius held the camp on the "
               "hill to the north, with two legions, where Vercassivellaunus made his great attack.",
               "Lay out the two lines of works, facing in and out, with their towers and the stakes and pits before "
               "them: the Gauls cross those as difficult ground."])
    garrison = force(
        "alesia-garrison", GAULS, "Vercingetorix's Army in Alesia", GA,
        "The 80,000 men Vercingetorix took into Alesia after his horse was beaten on the march, with thirty days' "
        "grain. He sent his own horse away by night to raise all Gaul, turned out the Mandubii, whose town it was, "
        "to starve between the lines, and came down from the hill with hurdles, ladders and hooks each time the "
        "relief attacked.",
        "4,000",
        [division(GAULS, "The sally", "Vercingetorix", [
            *many(4, GAULS, "light-infantry-javelins", "Arverni"),
            u(GAULS, "heavy-warband", "Vercingetorix's retinue"),
            u(GAULS, "medium-warband", "The Arvernian warband"),
            u(GAULS, "light-infantry-bows", "Archers"),
        ], GENERAL),
         division(GAULS, "The hurdles and ladders", "An Arvernian chief", [
             *many(4, GAULS, "light-infantry-javelins", "Gauls with hurdles and hooks"),
             u(GAULS, "medium-warband", "The Mandubii"),
             u(GAULS, "light-infantry-slings", "Slingers"),
         ])],
        notes=["Vercingetorix sent his horse out before the Romans closed the ring: the garrison has none.",
               "Starving by the end: the garrison's units fight with one less Stamina, if the players agree."])
    relief = force(
        "alesia-relief", GAULS, "The Relief Army", GA,
        "The army all Gaul sent to save Vercingetorix: 250,000 foot and 8,000 horse, Caesar says, under Commius of "
        "the Atrebates, the Aedui Viridomarus and Eporedorix, and Vercassivellaunus, Vercingetorix's cousin. After "
        "two failed assaults, Vercassivellaunus took 60,000 picked men by night round to the north camp, where the "
        "lines ran up an awkward slope, while the rest attacked along the plain.",
        "4,000",
        [division(GAULS, "The picked men", "Vercassivellaunus", [
            *many(4, GAULS, "light-infantry-javelins", "Picked men of the Arverni"),
            u(GAULS, "heavy-warband", "Vercassivellaunus's retinue"),
            u(GAULS, "medium-warband", "Picked warriors"),
            u(GAULS, "fanatic-warband", "Sworn warriors"),
        ]),
         division(GAULS, "The plain", "Commius", [
             *many(4, GAULS, "light-infantry-javelins", "Atrebates and Belgae"),
             u(GAULS, "light-infantry-bows", "Archers"),
             u(GAULS, "light-infantry-slings", "Slingers"),
             u(GAULS, "medium-warband", "Commius's warband"),
         ], GENERAL),
         division(GAULS, "The horse", "Viridomarus and Eporedorix", [
             *many(3, GAULS, "light-cavalry", "Gallic horse"),
             *many(2, GAULS, "medium-cavalry", "Aeduan horse"),
             u(GAULS, "heavy-cavalry", "The nobles' horse"),
             *many(3, GAULS, "light-infantry-javelins", "Light foot among the horse"),
             u(GAULS, "light-infantry-bows", "Archers among the horse"),
         ])],
        general=1,
        notes=["Commius, Viridomarus, Eporedorix and Vercassivellaunus shared the command; Commius is the general "
               "here. Vercassivellaunus's picked men come on at the north camp, behind the hill, at noon."])
    return battle(
        "alesia", "Alesia", "September 52 BC", "Battle of Alesia",
        art("/art/lionel-royer-vercingetorix-throwing-down-his-weapons-at-the-feet-of-julius-caesar-960.jpg",
            "Vercingetorix Throws Down His Arms at the Feet of Julius Caesar", "Lionel Royer", "1899",
            C + "Lionel_Royer_-_Vercingetorix_Throwing_down_His_Weapons_at_the_feet_of_Julius_Caesar.jpg"),
        {R: CAESAR, GA: "Vercingetorix"},
        "After Gergovia all Gaul joined the revolt, but Vercingetorix's horse was routed attacking Caesar on the "
        "march, and he fell back into Alesia, a hill town of the Mandubii. Caesar walled him in with eleven miles of "
        "ditches, ramparts and towers, then built a second ring fourteen miles round facing outwards, sown with "
        "stakes and pits. A relief army from every tribe in Gaul, a quarter of a million strong by his count, came "
        "up and attacked the outer line while Vercingetorix attacked the inner. Twice they were beaten off. On the "
        "third day Vercassivellaunus fell on the camp on the northern hill with 60,000 picked men; Labienus held "
        "on, Caesar came up himself, and his German horse rode round into the Gauls' rear. The relief army broke, "
        "and the next day Vercingetorix gave himself up.",
        [roman, garrison, relief],
    )


# ─── Uxellodunum, 51 BC ───────────────────────────────────────────────────────────────────────────────────────

def uxellodunum():
    roman = force(
        "uxellodunum-roman", ROME, "Caesar's Army", R,
        "Caninius's two legions, joined by Fabius's and at last by Caesar with all his horse. They could not storm "
        "the town on its cliffs, so cut it off from the river with archers, slingers and bolt-throwers, built a "
        "tower sixty feet high to shoot down on the spring under the wall, and drove a tunnel to it; the Gauls "
        "rolled burning barrels down on the tower until the legions made a show of storming the walls.",
        "1,000",
        [legion("I", "Gaius Caninius Rebilus"),
         legion("X", CAESAR, variant=GENERAL),
         legion("XI", "Gaius Fabius"),
         division(ROME, "The tower and the river", "A tribune", [
             *many(2, ROME, "scorpion", "Scorpions in the tower"),
             u(ROME, "light-infantry-bows", "Archers"),
             u(ROME, "light-infantry-slings", "Slingers"),
             u(ROME, "legionaries", "The diggers of the tunnel"),
             u(ROME, "gallic-medium-cavalry", "The horse"),
         ])],
        general=1,
        notes=["Which legions served at Uxellodunum is ours: Hirtius, who finished Caesar's account, gives Caninius "
               "two and Fabius twenty-five cohorts.",
               "A siege: the Gauls fight from their walls above the spring; if the Romans hold the spring at the end, "
               "the town surrenders."])
    gauls = force(
        "uxellodunum-gallic", GAULS, "The Defenders of Uxellodunum", GA,
        "The last of the rebels under Lucterius of the Cadurci and Drappes of the Senones, holed up with a great "
        "store of grain in a town on cliffs above the river. They went down for water under fire from the Roman "
        "archers and slingers, then fought for the spring beneath the wall, rolling barrels of tallow and pitch "
        "alight down on the siege tower, until the tunnel reached it and it dried.",
        "1,000",
        [division(GAULS, "The walls", "Lucterius", [
            *many(3, GAULS, "light-infantry-javelins", "Cadurci"),
            u(GAULS, "light-infantry-slings", "Slingers on the walls"),
            u(GAULS, "light-infantry-bows", "Archers on the walls"),
            u(GAULS, "medium-warband", "The garrison's picked men"),
        ], GENERAL),
         division(GAULS, "The spring", "A chief of the Cadurci", [
             *many(3, GAULS, "light-infantry-javelins", "The water-carriers' guard"),
             u(GAULS, "medium-warband", "Men with the burning barrels"),
             u(GAULS, "fanatic-warband", "The last holdouts"),
         ])],
        notes=["Drappes was taken outside the town with the convoy of grain before Caesar came; Lucterius, who had "
               "got away, came back in and led its defence."],
        missing=[("Drappes", "taken prisoner outside the town with the convoy of grain")])
    return battle(
        "uxellodunum", "Siege of Uxellodunum", "51 BC", "Siege of Uxellodunum",
        art("/art/holmes-uxellodunum-960.jpg", "Uxellodunum", "T. Rice Holmes", "1899", C + "Siege_of_Uxellodunum_map.jpg"),
        {R: CAESAR, GA: "Lucterius"},
        "A year after Alesia, the last of the rebels under Drappes and Lucterius shut themselves up in Uxellodunum, "
        "a town of the Cadurci on cliffs above a river, with enough grain for years. Caninius walled them in, and "
        "caught Drappes outside with a convoy; Fabius joined him, and then Caesar came with his horse, set on making "
        "an example. His archers and slingers cut the townsmen off from the river, leaving them one spring beneath "
        "the walls; he built a tower to shoot down on it and drove a tunnel underneath. When the spring dried, the "
        "Gauls believed the gods had abandoned them and surrendered. Caesar spared their lives, but cut off the hands "
        "of every man who had borne arms.",
        [roman, gauls])


BATTLES = [arar, bibracte, vosges, axona, sabis, britain55, britain54, atuatuca, avaricum, gergovia, lutetia, alesia,
           uxellodunum]

if __name__ == "__main__":
    for make in BATTLES:
        b = make()
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
        print("wrote", b["id"])
