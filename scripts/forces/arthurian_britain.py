"""
Writes Arthurian Britain's battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
and the armies that fought them on the lists in Hail Caesar's Once and Future King: the Britons of the Age of Tyrants
and of Arthur, the Saxons, the Picts, and Mordred's Perfidious Alliance.

The chronicles give a battle a line or two, and never an army's size or order; the Arthurian ones may be legend. So
the units are ours, in the shares their lists ask for, and the commanders are the chroniclers' and, for Badon and
Camlann, Geoffrey of Monmouth's and the romances'. Dates, commanders and results are from each battle's Wikipedia
article (strengths.ts and results.ts); summaries are our own words.

    python3 scripts/forces/arthurian_britain.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "arthurian-britain"
C = "https://commons.wikimedia.org/wiki/File:"

TYRANTS, ARTHURIAN, SAXONS, PICTS, ALLIANCE = (
    "age-of-tyrants", "arthurian-british", "saxons", "picts", "perfidious-alliance")
LIST_NAMES = {TYRANTS: "Britons of the Age of Tyrants", ARTHURIAN: "Arthurian British", SAXONS: "Saxons",
              PICTS: "Picts", ALLIANCE: "Perfidious Alliance"}

TYRANT = "Rolled tyrant: Leadership 7 on 1-2, 8 on 3-5, 8 and Feared on 6"
HERO = "Hero still to roll (The Gathering of Heroes)"
SAXON = "Saxon heroic commander (Leadership 8)"
PICT = "Pict heroic commander (Leadership 8)"
SCOT = "Scots or Irish heroic commander (Leadership 8)"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name) for i in range(n)]


def division(kind, name, commander, variant, units):
    return {"type": f"{kind}-division", "name": name, "commander": {"variant": variant, "name": commander},
            "units": units}


def force(fid, nation, name, side, summary, divisions, general=0, period=None, notes=(), missing=()):
    d = {"id": fid, "nationId": nation, "name": name, "side": side}
    if period:
        d["period"] = period
    d["summary"] = summary
    d["notes"] = [f"Built on Once and Future King's {LIST_NAMES[nation]} list. No one knows how many fought: the "
                  "units are ours, in the shares the list asks for.", *notes]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["brigades"] = divisions
    if general:
        d["generalBrigade"] = general
    return d


def art(src, title, artist, date, page):
    return {k: v for k, v in {"src": src, "title": title, "artist": artist, "date": date, "page": page}.items()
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


B, SX, PI, AR, RB = "British", "Saxon", "Pictish", "Arthurian", "Rebel"


def saxon_host(general, general_variant, others, period, gesith_heavy=False, skirmish=True):
    """A Saxon army: the general's division with his Gesith, then others of warbands"""
    first = [
        u("sx-gesith", f"{general}'s Gesith", *(["heavy"] if gesith_heavy else [])),
        *many(4, "sx-warband", f"{general}'s warbands"),
        *([u("sx-bowmen", "Bowmen")] if skirmish else []),
    ]
    divs = [division("sx", f"{general}'s division", general, general_variant, first)]
    for name, variant, extra in others:
        divs.append(division("sx", f"{name}'s division", name, variant, [
            *many(4, "sx-warband", f"{name}'s warbands"), *extra]))
    return divs


# ─── The Alleluia Victory, c. 429 ─────────────────────────────────────────────────────────────────────────────

def alleluia():
    britons = force(
        "alleluia-british", TYRANTS, "Germanus's Britons", B,
        "The Britons Bishop Germanus of Auxerre, once a soldier, led out against the raiders in Lent: newly baptised, "
        "many of them, in a church of branches built for Easter. He hid them on a grassy ledge above a valley, and "
        "when the raiders came below, the whole army rose up at his cry of Alleluia, three times over.",
        [division("at", "Germanus's division", "Germanus", "Germanus (Leadership 9)", [
            *many(4, "at-medium-infantry", "The newly baptised"),
            u("at-archers", "Archers"),
            *many(2, "at-skirmishers", "Skirmishers on the hillside"),
        ]),
         division("at", "Lupus's division", "Lupus of Troyes", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-light-cavalry", "British horse"),
             u("at-skirmishing-archers", "Skirmishing archers"),
         ])],
        notes=["Lupus, Bishop of Troyes, came to Britain with Germanus; whether he led men at the battle is not "
               "known, and the list gives him a rolled tyrant's Leadership.",
               "Hidden on the ledge: the Britons start out of sight, and their charge the turn they rise counts "
               "as a surprise, if the players agree."])
    picts = force(
        "alleluia-pictish", PICTS, "The Pictish Raiders", PI,
        "Raiders from beyond the Wall, come south with the Saxons for plunder, and marching up the valley with "
        "their booty in the belief that the Britons were unready.",
        [division("pi", "The Pictish raiders", "A Pictish chief", PICT, [
            *many(4, "pi-warband", "Pict warbands"),
            u("pi-bowmen", "Skirmishers with bows"),
        ])],
        notes=["Bede and Constantius name neither people's leader."])
    saxons = force(
        "alleluia-saxon", SAXONS, "The Saxon Raiders", SX,
        "Saxon pirates raiding with the Picts. They broke and ran at the echoing cry before a blow was struck, "
        "leaving their arms and plunder behind, and many drowned in the river they had just crossed.",
        [division("sx", "The Saxon raiders", "A Saxon chief", SAXON, [
            *many(4, "sx-warband", "Saxon warbands"),
            u("sx-skirmishers", "Skirmishers"),
        ])],
        period="tyrants",
        notes=["The raiders panicked before they fought: when the Britons rise, every raider unit takes a break "
               "test, if the players agree."])
    return battle(
        "alleluia", "The Alleluia Victory", "c. 429", "Germanus of Auxerre", None,
        {B: "Germanus", PI: "unknown", SX: "unknown"},
        "Germanus, Bishop of Auxerre and once a Roman soldier, came to Britain to preach against the Pelagian heresy, "
        "and found the Britons threatened by a raid of Picts and Saxons. He took command, baptised many of the army "
        "at Easter, and led it into the hills, hiding it in a valley the raiders would come through. As they came "
        "on, he and his priests cried Alleluia three times, the whole army took up the cry, and the hills threw it "
        "back so loudly that the raiders thought a great host was upon them. They fled without a blow, many "
        "drowning in the river behind them. Tradition puts the field near Mold in north Wales.",
        [britons, picts, saxons],
        alliances=[[PI, SX]])


# ─── Aylesford, 455 ───────────────────────────────────────────────────────────────────────────────────────────

def aylesford():
    saxons = force(
        "aylesford-saxon", SAXONS, "Hengist and Horsa's Saxons", SX,
        "The Jutes and Saxons Vortigern had brought over to fight the Picts, settled in Thanet, who turned on him "
        "when he would pay them no more. They met the Britons at a ford on the Medway, where Horsa fell.",
        saxon_host("Hengist", "Hengist (Leadership 9)", [
            ("Horsa", "Horsa (Leadership 8)", [u("sx-slingers", "Slingers")]),
            ("Aesc", SAXON, [u("sx-skirmishers", "Skirmishers")]),
        ], "tyrants"),
        period="tyrants",
        notes=["Aesc, Hengist's son, who became king with him after the battle, leads the third division."])
    britons = force(
        "aylesford-british", TYRANTS, "The Britons of Kent", B,
        "The Britons who rose against the Saxons, led, says the Historia Brittonum, by Vortigern's son Vortimer, "
        "and with him his brother Catigern, who fell at the ford. Local tradition buries him under Kit's Coty House.",
        [division("at", "Vortimer's division", "Vortimer", "Vortimer (Leadership 8)", [
            u("at-bodyguard-horse", "Vortimer's companions"),
            *many(4, "at-medium-infantry", "British levies"),
            u("at-archers", "Archers"),
            u("at-skirmishers", "Skirmishers"),
        ]),
         division("at", "Catigern's division", "Catigern", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-heavy-cavalry", "Catigern's horse"),
             u("at-skirmishing-archers", "Skirmishing archers"),
         ]),
         division("at", "The men of the Medway", "A British chief", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-light-cavalry", "British light horse"),
             u("at-skirmishers", "Skirmishers"),
         ])],
        notes=["The Anglo-Saxon Chronicle says Hengist and Horsa fought Vortigern himself; the Historia Brittonum "
               "gives the war to his son Vortimer, who leads here. The list lets only one of them be general."])
    return battle(
        "aylesford", "Aylesford", "455", "Battle of Aylesford",
        art("/art/knackfuss-landing-of-hengist-and-horsa-960.jpg", "The Landing of Hengist and Horsa", "Hermann Knackfuß",
            "c. 1871", C + "Hermann_Knackfuß_-_Landing_of_Saxons_on_the_British_coast,_led_by_Hengist_and_Horsa.jpg"),
        {SX: "Hengist", B: "Vortimer"},
        "Vortigern had hired Hengist and Horsa and their Saxons to fight the Picts, and settled them in Thanet; "
        "they sent for more of their people, and when he would not feed and pay them all, they turned on him. At "
        "Aegelesthrep, a ford on the Medway, they fought the Britons. Horsa was killed, and so, says the Historia "
        "Brittonum, was Vortimer's brother Catigern. The chronicle says Hengist and his son Aesc took the kingdom "
        "afterwards; the Historia does not say who won.",
        [saxons, britons])


# ─── Crayford, 456 ────────────────────────────────────────────────────────────────────────────────────────────

def crayford():
    saxons = force(
        "crayford-saxon", SAXONS, "Hengist and Aesc's Saxons", SX,
        "Hengist and his son Aesc, kings now in Kent, who met the Britons at Crecganford on the Darent and drove "
        "them out of Kent.",
        saxon_host("Hengist", "Hengist (Leadership 9)", [
            ("Aesc", SAXON, [u("sx-skirmishers", "Skirmishers")]),
            ("Octa", "Octa (Leadership 8)", [u("sx-slingers", "Slingers")]),
        ], "tyrants"),
        period="tyrants",
        notes=["Octa, Hengist's son in the Historia Brittonum (his grandson in Bede), leads the third division: "
               "the chronicle names only Hengist and Aesc."])
    britons = force(
        "crayford-british", TYRANTS, "The Britons of Kent", B,
        "The Britons of Kent, of whom the chronicle says 4,000 were killed at the ford. The rest left Kent to the "
        "Saxons and fled in great fear to London.",
        [division("at", "The British centre", "A British king", TYRANT, [
            u("at-bodyguard-foot", "The king's household"),
            *many(4, "at-medium-infantry", "British levies"),
            u("at-archers", "Archers"),
            u("at-skirmishers", "Skirmishers"),
        ]),
         division("at", "The British right", "A British chief", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-heavy-cavalry", "British horse"),
         ]),
         division("at", "The British left", "Another British chief", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-light-cavalry", "British light horse"),
             u("at-skirmishing-archers", "Skirmishing archers"),
         ])],
        notes=["The chronicle names no British leader: every division has a rolled tyrant."])
    return battle(
        "crayford", "Crayford", "456", "Timeline of conflict in Anglo-Saxon Britain",
        art("/art/speed-hengist-960.jpg", "Hengist", "John Speed", "1611", C + "Hengist_-_John_Speed.JPG"),
        {SX: "Hengist", B: "unknown"},
        "A year after Aylesford, the chronicle says, Hengist and Aesc fought the Britons at Crecganford, a crossing "
        "of the Darent, and killed 4,000 of them. The Britons gave up Kent and fled to London in great fear. It is "
        "the last time the chronicle has them fight for Kent.",
        [saxons, britons])


# ─── Andredes ceaster, 491 ────────────────────────────────────────────────────────────────────────────────────

def pevensey():
    saxons = force(
        "pevensey-saxon", SAXONS, "Aelle's South Saxons", SX,
        "Aelle, who had landed with his three sons and three shiploads of men at Cymen's shore fourteen years "
        "before, and his son Cissa, besieging the Britons in the old Roman fort of Anderitum.",
        saxon_host("Aelle", SAXON, [
            ("Cissa", SAXON, [u("sx-skirmishers", "Skirmishers")]),
            ("Wlencing", SAXON, [u("sx-slingers", "Slingers")]),
        ], "arthur", gesith_heavy=True),
        period="arthur",
        notes=["Aelle, Cissa and Wlencing aren't among the book's named heroes: they are heroic commanders of "
               "Leadership 8. Wlencing, Aelle's son, came with him in 477; whether he fought here is not known.",
               "A siege: the South Saxons storm the fort's walls, which the Britons defend as a fortified place."])
    britons = force(
        "pevensey-british", TYRANTS, "The Britons of Anderitum", B,
        "The Britons who held out in Anderitum, the Saxon Shore fort the Romans had built at Pevensey two centuries "
        "before, its great walls still standing. When it fell, the chronicle says, not a single Briton was left alive.",
        [division("at", "The walls", "The lord of Anderitum", TYRANT, [
            u("at-bodyguard-foot", "His household"),
            *many(3, "at-medium-infantry", "Defenders of the walls"),
            u("at-archers", "Archers on the towers"),
            u("at-skirmishing-archers", "Archers on the walls"),
        ]),
         division("at", "The gate", "A British chief", TYRANT, [
             *many(4, "at-medium-infantry", "The townsfolk"),
             u("at-skirmishers", "Slingers on the walls"),
         ])],
        notes=["Who held the fort is not known: both divisions have rolled tyrants."])
    return battle(
        "pevensey", "Andredes ceaster", "491", "Anderitum",
        art("/art/buck-pevensey-castle-960.jpg", "The South-East View of Pevensey Castle", "Samuel and Nathaniel Buck",
            "1737", C + "Pevensey_Castle_Buck_1737.jpg"),
        {SX: "Aelle", B: "unknown"},
        "Aelle had landed in Sussex with his three sons in 477 and driven the Britons into the Weald. In 491, the "
        "chronicle says, he and his son Cissa besieged Andredes ceaster, the Roman fort of Anderitum at Pevensey, "
        "and killed everyone in it, so that not one Briton was left. Aelle is the first king Bede names as ruling "
        "over all the southern English.",
        [saxons, britons])


# ─── Mount Badon, c. 500 ──────────────────────────────────────────────────────────────────────────────────────

def badon():
    britons = force(
        "badon-british", ARTHURIAN, "Arthur's Army", B,
        "The Britons who broke the Saxons at Badon. The Historia Brittonum makes Arthur their war leader, killing "
        "960 men in one charge; Geoffrey of Monmouth brings him to relieve Bath, besieged by Colgrin, Baldulf and "
        "Cheldric, with Cador, Duke of Cornwall, who hunted down the Saxons as they fled.",
        [division("ab", "Arthur's division", "Arthur", "Arthur (Leadership 10)", [
            u("ab-bodyguard-horse", "Arthur's companions"),
            *many(4, "ab-medium-infantry", "British spearmen"),
            u("ab-heavy-cavalry", "Arthur's horse"),
            u("ab-skirmishers", "Skirmishers"),
        ]),
         division("ab", "Cador's division", "Cador, Duke of Cornwall", "Cador, Duke of Cornwall (Leadership 9)", [
             *many(3, "ab-medium-infantry", "Cornish spearmen"),
             u("ab-medium-infantry", "Cador's veterans", "veterans"),
             *many(2, "ab-heavy-cavalry", "Cornish horse"),
             u("ab-light-cavalry", "Cornish light horse"),
         ]),
         division("ab", "The men of Bath", "A British chief", HERO, [
             *many(4, "ab-medium-infantry", "British spearmen"),
             u("ab-archers", "Archers"),
             u("ab-skirmishing-archers", "Skirmishing archers"),
         ])],
        notes=["Gildas, who was born in the year of Badon, names no British leader, and Bede gives the Britons "
               "Ambrosius Aurelianus. Arthur leads here, as the Historia Brittonum and Geoffrey have it.",
               "Gildas calls it a siege, of the Badonic hill: the Saxons may hold a hill, the Britons attacking."])
    saxons = force(
        "badon-saxon", SAXONS, "The Saxon Host", SX,
        "The Saxons Geoffrey of Monmouth names: Colgrin, Baldulf his brother, and Cheldric come from Germany with "
        "a great fleet. Driven from the siege of Bath onto a hill, they held it through a day and a night until "
        "Arthur's charge broke them, Colgrin and Baldulf were killed, and Cheldric fled.",
        saxon_host("Colgrin", "Colgrin (Leadership 9)", [
            ("Baldulf", "Baldulf (Leadership 8)", [u("sx-slingers", "Slingers")]),
            ("Cheldric", "Cheldric (Leadership 8)", [u("sx-skirmishers", "Skirmishers")]),
        ], "arthur", gesith_heavy=True),
        period="arthur",
        notes=["Gildas and Bede name no Saxon leaders; these are Geoffrey's, and the book's."])
    return battle(
        "badon", "Mount Badon", "c. 500", "Battle of Badon",
        art("/art/rhead-arthur-at-mount-badon-960.jpg", "Arthur Leading the Charge at Mount Badon",
            "George Wooliscroft and Louis Rhead", "1898", C + "Arthur_Leading_the_Charge_at_Mount_Badon.png"),
        {B: "Arthur", SX: "Colgrin"},
        "Gildas, writing some forty years later, says the Britons' fortunes ebbed and flowed until the siege of the "
        "Badonic hill, almost the last great slaughter of the invaders, in the year he was born; since then the "
        "Saxons had kept away. He names no general. Bede gives the Britons Ambrosius Aurelianus; the Historia "
        "Brittonum makes it the twelfth of Arthur's battles, in which he alone killed 960 men in one charge, and "
        "the Annales Cambriae have him carry the cross of Christ for three days and nights. No one knows where it "
        "was: Geoffrey of Monmouth put it at Bath.",
        [britons, saxons])


# ─── Cerdicesford, 519 ────────────────────────────────────────────────────────────────────────────────────────

def charford():
    saxons = force(
        "charford-saxon", SAXONS, "Cerdic and Cynric's West Saxons", SX,
        "Cerdic and his son Cynric, who had landed with five ships at Cerdic's shore, beaten the British king "
        "Natanleod and, after the battle at Cerdicesford, began to reign as the first kings of the West Saxons.",
        saxon_host("Cerdic", SAXON, [
            ("Cynric", SAXON, [u("sx-skirmishers", "Skirmishers")]),
            ("Stuf", SAXON, [u("sx-slingers", "Slingers")]),
        ], "arthur"),
        period="arthur",
        notes=["Cerdic and Cynric aren't among the book's named heroes. Stuf and Wihtgar, Cerdic's kinsmen, came in "
               "514 and were given the Isle of Wight; Stuf leads the third division here, though the chronicle "
               "does not say he fought."])
    britons = force(
        "charford-british", TYRANTS, "The Britons of the Avon", B,
        "The Britons who met the West Saxons at the ford over the Avon. The chronicle names no leader; tradition "
        "would have Arthur among them, but no early source does.",
        [division("at", "The ford", "A British king", TYRANT, [
            u("at-bodyguard-horse", "The king's companions"),
            *many(4, "at-medium-infantry", "British levies"),
            u("at-archers", "Archers"),
            u("at-skirmishers", "Skirmishers"),
        ]),
         division("at", "The downs", "A British chief", TYRANT, [
             *many(4, "at-medium-infantry", "British levies"),
             u("at-heavy-cavalry", "British horse"),
             u("at-skirmishing-archers", "Skirmishing archers"),
         ])],
        notes=["The Arthurian British list's general must be a named hero, and the chronicle names none: the "
               "Britons are built on the Age of Tyrants list, with rolled tyrants."])
    return battle(
        "charford", "Cerdicesford", "519", "Cerdic of Wessex",
        art("/art/speed-cerdic-960.jpg", "Cerdic", "John Speed", "1611", C + "Cherdik_-_John_Speed.JPG"),
        {SX: "Cerdic", B: "unknown"},
        "Cerdic and his son Cynric, the chronicle says, landed with five ships in 495, and in 508 killed a British "
        "king, Natanleod, with 5,000 men. In 519 they fought the Britons again at Cerdicesford, thought to be "
        "Charford on the Avon, and from that day the princes of the West Saxons reigned. Historians have long "
        "doubted the chronicle's dates for Wessex, some of them repeated, and some think Cerdic's own name British.",
        [saxons, britons])


# ─── Camlann, 537 ─────────────────────────────────────────────────────────────────────────────────────────────

def camlann():
    arthur = force(
        "camlann-arthurian", ARTHURIAN, "Arthur's Army", AR,
        "The army Arthur brought back from the war on the continent when word came that Mordred had seized the "
        "kingdom and the queen. In Malory, the knights who were left after the quarrel with Lancelot: of all the "
        "host, only Sir Lucan and Sir Bedivere were left standing beside the king at the end.",
        [division("ab", "Arthur's division", "Arthur", "Arthur (Leadership 10)", [
            u("ab-bodyguard-horse", "Arthur's knights"),
            *many(4, "ab-medium-infantry", "British spearmen"),
            u("ab-heavy-cavalry", "Knights of the Round Table"),
            u("ab-skirmishers", "Skirmishers"),
        ]),
         division("ab", "Bedivere's division", "Bedivere", "Bedevere (Leadership 8)", [
             *many(3, "ab-medium-infantry", "British spearmen"),
             u("ab-medium-infantry", "Veterans of the Roman war", "veterans"),
             u("ab-heavy-cavalry", "Bedivere's knights"),
             u("ab-archers", "Archers"),
         ]),
         division("ab", "Lucan's division", "Sir Lucan the Butler", HERO, [
             *many(4, "ab-medium-infantry", "British spearmen"),
             u("ab-heavy-cavalry", "Lucan's knights"),
             u("ab-light-cavalry", "British light horse"),
         ])],
        notes=["Gawain was killed at the landing, and Lancelot was in France. Lucan isn't among the book's heroes: "
               "his division has a rolled one."])
    mordred = force(
        "camlann-rebel", ALLIANCE, "Mordred's Army", RB,
        "The army Mordred raised while Arthur was abroad: Britons who took his side, and, Geoffrey of Monmouth says, "
        "Saxons under Chelric, Picts, Scots and Irish, whom he bought with promises of land. In the French romances "
        "it outnumbered Arthur's two to one.",
        [division("ab", "Mordred's Britons", "Mordred", "Mordred (Leadership 9)", [
            u("ab-bodyguard-horse", "Mordred's knights"),
            *many(4, "ab-medium-infantry", "British spearmen"),
            u("ab-heavy-cavalry", "Rebel knights"),
            u("ab-skirmishers", "Skirmishers"),
        ]),
         division("sx", "Chelric's Saxons", "Chelric", "Chelric (Leadership 8)", [
             *many(4, "sx-warband", "Saxon warbands"),
             u("sx-bowmen", "Bowmen"),
         ]),
         division("pi", "The Picts", "A Pictish chief", PICT, [
             *many(4, "pi-warband", "Pict warbands"),
             u("pi-slingers", "Slingers"),
         ]),
         division("si", "The Scots and Irish", "An Irish chief", SCOT, [
             *many(4, "si-warband", "Scots and Irish warbands"),
             u("si-slingers", "Slingers"),
         ])],
        period="arthur",
        notes=["Geoffrey's Mordred is allied with Chelric's Saxons, the Picts, the Scots and the Irish; the "
               "Perfidious Alliance list lets each fight as a division on its own list's terms."])
    return battle(
        "camlann", "Camlann", "537", "Battle of Camlann",
        art("/art/battle-between-king-arthur-and-sir-mordred-by-william-hatherell-960.jpg",
            "The Battle Between King Arthur and Sir Mordred", "William Hatherell", None,
            C + "Battle_Between_King_Arthur_and_Sir_Mordred_by_William_Hatherell.jpg"),
        {AR: "Arthur", RB: "Mordred"},
        "The Annales Cambriae give it a single line: the strife of Camlann, in which Arthur and Medraut fell. Welsh "
        "tradition counted it one of the three futile battles of Britain. Geoffrey of Monmouth makes Mordred "
        "Arthur's nephew, left to rule while Arthur fought the Romans, who seized the throne and the queen and "
        "allied himself with the Saxons, Picts, Scots and Irish; Arthur came back and met him on the Camel in "
        "Cornwall, where nearly all on both sides were killed. In Malory the armies meet on Salisbury Plain after a "
        "truce broken by a knight drawing his sword on an adder; Arthur kills Mordred with a spear and takes his "
        "death wound from him, and Bedivere throws Excalibur into the lake.",
        [arthur, mordred])


BATTLES = [alleluia, aylesford, crayford, pevensey, badon, charford, camlann]

if __name__ == "__main__":
    for make in BATTLES:
        b = make()
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
        print("wrote", b["id"])
