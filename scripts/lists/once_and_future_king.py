"""Generates the Once and Future King army lists (Hail Caesar), src/data/supplements/once-and-future-king.

    python3 scripts/lists/once_and_future_king.py

Seven lists (pages 16-49): the Arthurian British, the Britons of the Age of Tyrants, and Arthur's enemies and
allies, the Saxons, Picts, Scots or Irish, Welsh and Romans. Every army is divisions of four or more units
(skirmishers not counted), each led by a heroic commander: a named hero, free, who can lead only once, or the
list's generic one. The army's general is one of the division commanders. A unit's upgrade that changes its
profile (veterans, heavy infantry, small units) swaps it for that profile, at its points.

The Perfidious Alliance (page 50) is Mordred's or Paschent's army of divisions from any of the seven, built from
their own lists. Merlin, the Ladies of Arthur's court, druids and seers aren't built here: the notes say so.

Flags (public/flags): Arthur's arms, the Picts' crescent and V-rod, and the Romans' Chi-Rho on purple are drawn for
the site; Uther's red dragon on gold, the Saxons' white dragon and Wales are made from public-domain drawings (the
flag of Wales, Hogweard's Wessex dragon), and the green harp is AVeryLuckyLeprechaun's CC0 drawing.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "src/data/supplements/once-and-future-king"
OUT = SUPPLEMENT / "nations"

FOOT, HORSE = "Infantry", "Cavalry"
ANY = 99

# The two eras the book's heroes belong to, for the lists that have heroes of both
TYRANTS, ARTHUR = "tyrants", "arthur"
AGES = [
    {"id": TYRANTS, "label": "Age of Tyrants", "years": "c.430-490"},
    {"id": ARTHUR, "label": "Age of Arthur", "years": "c.490-540"},
]

HEROIC = [
    "Heroic Leadership: each commander is attached to a unit of his division and moves with it; he can give "
    "'Follow me' only to that unit. If the general falls, every unit in the army takes a break test; if a "
    "division's commander falls, every unit in his division does.",
]
CHRISTIAN = "Christian: +1 combat attack against a pagan army."
PAGAN = "Pagan: +1 combat attack against a Christian army."


def unit(p, key, name, kind, arm, cl, su, sr, lr, mo, st, rules, pts, cat=None):
    small = "small" in kind.lower() or "Small" in rules
    u = {"id": p + key, "name": name, "category": cat or (HORSE if "cavalry" in kind.lower() else FOOT),
         "type": kind.replace(" (small)", ""), "armament": arm,
         "clash": str(cl), "sustained": str(su), "shortRange": str(sr), "longRange": str(lr), "morale": str(mo),
         "stamina": str(st)}
    rules = [r for r in rules if r != "Small"] + (["Small"] if small else [])
    if rules:
        u["special"] = rules
    u["cost"] = pts
    return u


# The heroes' attributed arms, from the French armorials of the Round Table, as plain shields: (file stem, artist,
# licence, Commons file). Every drawing is credited where it's shown. Gaheris is the French Gaheriet (as the book
# says), so Gareth is Guerrehet; Geraint is the French romances' Erec. Ector, Hoel, Auguselus and Lamorak have none
# drawn, and Cador's is in another style.
C = "https://commons.wikimedia.org/wiki/File:"
ARMS = {
    "Arthur": ("arthur", "Ssire", "CC BY-SA 3.0", "Blason_imaginaire_Arthur.svg"),
    "Agravain": ("agravain", "Jean-Mahmoud", "CC BY-SA 3.0", "Blason_Agravain.svg"),
    "Bedevere": ("bedevere", "Kaliforniyka", "CC BY-SA 3.0", "Blason_imaginaire_de_B%C3%A9doier.svg"),
    "Bors": ("bors", "Ssire", "CC BY-SA 3.0", "Blason_imaginaire_Bohort.svg"),
    "Gaheris": ("gaheris", "Yves LG", "CC BY-SA 3.0", "Blason_imaginaire_de_Gaheriet.svg"),
    "Galahad": ("galahad", "Jpgibert", "CC BY 4.0", "Blason_imaginaire_Galaad.svg"),
    "Gareth": ("gareth", "Chatsam", "CC BY-SA 3.0", "Blason_Guerrehet.svg"),
    "Gawain": ("gawain", "Yves LG", "CC BY-SA 3.0", "Blason_imaginaire_de_Gauvain.svg"),
    "Geraint": ("geraint", "Chatsam", "CC BY-SA 3.0", "Blason_%C3%89rec.svg"),
    "Kay": ("kay", "Chatsam", "CC BY-SA 3.0", "Blason_Keu_table_ronde.svg"),
    "Lancelot": ("lancelot", "Chatsam", "CC BY-SA 3.0", "Blason_Lancelot.svg"),
    "Percival": ("percival", "Jean-Mahmoud", "CC BY-SA 3.0", "Blason_Perceval.svg"),
    "Tristan": ("tristan", "Yves LG", "CC BY-SA 3.0", "Blason_imaginaire_de_Tristan.svg"),
    "Loth": ("loth", "Bibar", "CC BY-SA 4.0", "Blason_imaginaire_Loth_le_Preux.svg"),
}


def arms(name):
    stem, artist, licence, page = ARMS[name]
    return {"src": f"/portraits/ok-{stem}-250.png", "title": f"Attributed arms of {name}",
            "artist": f"{artist} ({licence})", "page": C + page, "arms": True}


def hero(name, title, lead, fight, rules, periods=None, general_only=False):
    """A named hero: free, unique, with his Fighting Value among his rules"""
    v = {
        "label": f"{name}{', ' + title if title else ''} (Leadership {lead})",
        "cost": 0,
        "staffRating": lead,
        "famous": True,
        "name": f"{name}{', ' + title if title else ''}",
        "special": [f"Fighting Value {fight}", *rules],
    }
    if name in ARMS:
        v["portrait"] = arms(name)
    if general_only:
        # The army's general, or (not built here) an allied division's commander
        v["role"] = "general"
    if periods:
        v["periods"] = periods
    return v


def commander(p, generic, heroes):
    return {"id": p + "commander", "name": "Division Commander", "category": "Command", "type": "Command",
            "armament": "-", "variants": [generic, *heroes]}


def generic(label, lead, rules):
    return {"label": label, "cost": 0, "staffRating": lead, "special": rules}


def division(p, foot, skirm, horse, options, name="Division"):
    """A division: four or more units that aren't skirmishers, and up to half as many skirmishers as other foot"""
    return {
        "id": p + "division",
        "name": name,
        "min": 1,
        "max": 20,
        "commanderUnitId": p + "commander",
        "slots": [
            {"label": "Infantry", "unitIds": foot, "min": 0, "max": ANY},
            {"label": "Skirmishers", "unitIds": skirm, "min": 0, "max": ANY},
            {"label": "Cavalry", "unitIds": horse, "min": 0, "max": ANY},
        ],
        "maxBattalions": {"max": ANY, "min": 4, "countSlotIndices": [0, 2], "noun": "units other than skirmishers"},
        "atLeastAsMany": {"unitIds": foot, "asUnitIds": skirm, "ratio": 2,
                          "label": "Up to half as many skirmishers as other infantry in the division"},
        "options": options,
    }


def option(oid, label, applies, cost=None, add=None, remove=None, swap=None, group=None, limit=None):
    o = {"id": oid, "label": label, "appliesTo": applies}
    if cost is not None:
        o["cost"] = cost
    if add:
        o["addSpecial"] = add
    if remove:
        o["removeSpecial"] = remove
    if swap:
        o["swapTo"] = swap
    if group:
        o["group"] = group
    if limit:
        o["limit"] = limit
    return o


def infantry_share(foot, others, pct):
    """At least `pct` of the army's units must be infantry other than skirmishers"""
    ratio = {75: 3, 50: 1}[pct]
    return {"capUnitIds": others, "perUnitIds": foot, "ratio": ratio, "each": 1,
            "perLabel": "three infantry units (not skirmishers)" if ratio == 3 else "infantry unit (not skirmishers)",
            "label": "skirmisher or cavalry unit"}


def cavalry_share(horse, rest, pct):
    ratio = {10: 9, 25: 3}[pct]
    return {"capUnitIds": horse, "perUnitIds": rest, "ratio": ratio, "each": 1,
            "perLabel": "nine other units" if ratio == 9 else "three other units", "label": "cavalry unit"}


COMMON = {
    "unitNouns": {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"]},
    "generalLeadsBrigade": True,
    "upgradesModelled": True,
}

ORG = [
    "Each division needs at least four units other than skirmishers, and may hold up to half as many skirmishers "
    "as other infantry.",
    "The army's general is one of the division commanders, and leads his division too; a named hero can lead only "
    "once. Named heroes cost nothing.",
]
ALLIES_NOTE = ("Allied divisions, no more than half the army's divisions, are built from their own list here and "
               "added in; an ally of another religion has its commander's Leadership 1 lower.")


# ─── Arthurian British (pages 16-27) ────────────────────────────────────────────────────────────────────────────

ARTHURIAN_HEROES = [
    ("Arthur", "", 10, 4, ["Caliburn: an extra round of combat", "Trained for War: a unit he joins gains Drilled"]),
    ("Agravain", "", 8, 3, ["The Hard Hand: a bonus attack die for each 6 in hand-to-hand combat"]),
    ("Auguselus", "King of Albany", 9, 2, ["Re-rolls failed Rally and Follow Me orders",
                                           "+1 Fighting Value against Picts and Scots"]),
    ("Bedevere", "", 8, 3, ["Trusted Hand of the King: once a game, re-roll failed morale saves"]),
    ("Bors", "", 8, 3, ["Warrior of Renown: a unit he joins gains Brave"]),
    ("Cador", "Duke of Cornwall", 9, 2, ["Re-rolls failed Rally and Follow Me orders",
                                         "+1 Fighting Value against the Irish"]),
    ("Ector", "", 8, 3, ["Steady Hand: a unit he joins gains Steady"]),
    ("Gaheris", "", 8, 3, ["Fiery Temper: a unit he joins gains Fanatic and Frenzied Charge (and must retreat, "
                           "give ground or break as the rules say)"]),
    ("Galahad", "", 8, 3, ["Famed Gallantry: a unit he joins gains Elite"]),
    ("Gareth", "", 8, 3, ["Expert Duellist: re-roll attacks, +1 to hit an enemy commander"]),
    ("Gawain", "", 8, "1-6, rolled", ["Waxing & Waning Strength: his Fighting Value is a die roll",
                                      "Healer: removes a casualty on a 6"]),
    ("Geraint", "King of Dumnonia", 8, 3, ["Re-rolls failed Rally and Follow Me orders",
                                           "+1 Leadership against Saxons"]),
    ("Hoel", "King of Brittany", 9, 2, ["Re-rolls failed Rally and Follow Me orders",
                                       "+1 Fighting Value against Saxons"]),
    ("Kay", "", 8, 3, ["Exceptionally Stubborn: an improved Stubborn for a unit he joins"]),
    ("Lamorak", "", 8, 3, ["Martial Prowess: a unit he joins has +1 Stamina"]),
    ("Lancelot", "", 8, 4, ["Greatest of Warriors: re-roll combat attacks; only hit on a 12"]),
    ("Percival", "", 8, 3, ["Grail Hero: carries a holy icon"]),
    ("Tristan", "", 8, 3, ["Esteemed Warrior: a unit he joins gains Tough Fighters"]),
]

TYRANT_LEADERS = [
    ("Vortigern", "", 8, 2, ["Usurper: can't give a General Advance or 'Where is your courage?' order",
                             "Saxon Mercenaries: may field Saxons as allies"]),
    ("Aurelius Ambrosius", "", 9, 3, ["The Last Roman: Saxons he defeats re-roll one die for break tests",
                                      "Motivated: +1 to levy tests"]),
    ("Germanus", "", 9, 1, ["Hallelujah!: may cause the enemy to flee uncontrolled"]),
    ("Vortimer", "", 8, 3, ["Valorous: a unit he joins gains Valiant"]),
    ("Gorlois", "Duke of Cornwall", 8, 3, ["Wise Counsel: wins the roll for who goes first"]),
    ("Loth", "of Lodonesia", 8, 3, ["Mature in Wisdom: re-rolls a result when giving orders",
                                    "Arrogant Troops: as general, all levies are Freshly Raised"]),
    ("Uther Pendragon", "", 9, 3, ["Pendragon: passes Rally tests automatically", "Motivated: +1 to levy tests"]),
]


def british(p, tyrants):
    foot_mi = p + "medium-infantry"
    units = []
    if tyrants:
        units.append(unit(p, "medium-infantry", "British levies", "Medium infantry", "Spears & shields",
                          6, 6, 3, 0, "5+", 6, ["Levy"], 20))
    else:
        units += [
            unit(p, "medium-infantry", "British medium infantry", "Medium infantry", "Spears & shields",
                 6, 6, 3, 0, "5+", 6, [], 23),
            unit(p, "veterans", "British veteran infantry", "Medium infantry", "Spears & shields",
                 7, 7, 3, 0, "5+", 6, ["Elite"], 28),
            unit(p, "veterans-heavy", "British veteran heavy infantry", "Heavy infantry", "Spears & shields",
                 7, 7, 3, 0, "4+", 6, ["Elite"], 29),
        ]
    units += [
        unit(p, "bodyguard-foot", "British heavy infantry bodyguard", "Heavy infantry", "Spears & shields",
             7, 7, 3, 0, "4+", 6, ["Elite", "Tough Fighters"], 30),
        unit(p, "archers", "British light infantry archers", "Light infantry (small)", "Bows",
             3, 3, 2, 2, "6+", 4, [], 15),
        unit(p, "skirmishers", "British skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "skirmishing-archers", "British skirmishing archers", "Skirmishers (small)", "Bows",
             2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "heavy-cavalry", "British heavy cavalry", "Heavy cavalry", "Spears", 9, 6, 3, 0, "4+", 6,
             ["Elite"], 33),
        unit(p, "bodyguard-horse", "British heavy cavalry bodyguard", "Heavy cavalry", "Spears", 9, 6, 3, 0, "4+", 6,
             ["Elite", "Tough Fighters"], 34),
        unit(p, "light-cavalry", "British light cavalry", "Light cavalry (small)", "Javelins or spears",
             5, 3, 2, 0, "6+", 4, ["Feigned Flight"], 19),
    ]
    foot = [foot_mi, p + "bodyguard-foot", p + "archers"]
    skirm = [p + "skirmishers", p + "skirmishing-archers"]
    horse = [p + "heavy-cavalry", p + "bodyguard-horse", p + "light-cavalry"]
    bodyguards = [p + "bodyguard-foot", p + "bodyguard-horse"]

    options = [] if tyrants else [
        option("levies", "Levies", [foot_mi], cost=-3, add=["Levy"], group="quality",
               limit={"armyWide": True, "share": {"unitIds": [foot_mi], "fraction": 0.5}}),
        option("veterans", "Veterans", [foot_mi], swap={foot_mi: p + "veterans"}, group="quality",
               limit={"max": 1, "armyWide": True, "sharedWith": ["veterans-heavy"]}),
        option("veterans-heavy", "Veterans, heavy infantry", [foot_mi], swap={foot_mi: p + "veterans-heavy"},
               group="quality", limit={"max": 1, "armyWide": True, "sharedWith": ["veterans"]}),
    ]

    if tyrants:
        rolled = generic("Rolled tyrant: Leadership 7 on 1-2, 8 on 3-5, 8 and Feared on 6", 7, [
            "Leadership rolled before the battle (Tyrant Qualities): 7 on 1-2, 8 on 3-5, 8 and Feared on a 6",
            "Fighting Value rolled: 1 on 1-2, 2 on 3-5, 3 on a 6 (+1 as general)"])
        # Uther, Gorlois and Loth may also lead divisions under Ambrosius or Uther; the others only the army
        heroes = [hero(n, t, l, f, r, general_only=n not in ("Uther Pendragon", "Gorlois", "Loth"))
                  for n, t, l, f, r in TYRANT_LEADERS]
    else:
        rolled = generic("Hero still to roll (The Gathering of Heroes)", 8, [
            "Rolled on The Gathering of Heroes table (page 18) before the battle: pick him here once rolled"])
        # The general is chosen, not rolled
        rolled["role"] = "division"
        heroes = [hero(n, t, l, f, r) for n, t, l, f, r in ARTHURIAN_HEROES]

    others = skirm + horse
    nation = {
        "id": "age-of-tyrants" if tyrants else "arthurian-british",
        # Uther Pendragon's red dragon, or Arthur's arms (azure, three crowns or)
        "flagFile": "/flags/pendragon.svg" if tyrants else "/flags/arthur-crowns.svg",
        "name": "Britons of the Age of Tyrants" if tyrants else "Arthurian British",
        "blurb": ("The warring British kings before Arthur, from Vortigern and his Saxon mercenaries to Ambrosius "
                  "and Uther Pendragon." if tyrants else
                  "Arthur and his heroes: the Britons' mounted champions and spearmen against the Saxon invaders."),
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [infantry_share(foot, others, 50)] + ([cavalry_share(horse, foot + skirm, 25)] if tyrants else []),
        "armyUnitCaps": [
            {"unitIds": bodyguards, "max": 1, "label": "bodyguard unit"},
            {"unitIds": [p + "archers"], "max": 1, "label": "unit of light infantry archers"},
        ],
        "generalDivisionOnly": {"unitIds": bodyguards, "label": "The bodyguard"},
        **COMMON,
        "notes": [
            *ORG,
            "At least half the army's units must be infantry other than skirmishers.",
            "One bodyguard at most, in the general's division and attached to him: on foot for the infantry "
            "bodyguard, mounted for the cavalry.",
            *(["Every British medium infantry unit must be levies, and none may be veterans.",
               "No more than a quarter of the army's units may be cavalry (Inferior in Cavalry).",
               "The general is one of the leaders listed, or a tyrant rolled on the Tyrant Qualities table; the other "
               "divisions have rolled tyrants. The builder counts a rolled tyrant at Leadership 7, the lowest. Under "
               "Ambrosius, Uther and Gorlois may lead divisions; under Uther, Loth and Gorlois.",
               "Merlin (in his youth) joins on a 6, if the players agree; the Ladies of Arthur's court can't be used."]
              if tyrants else
              ["Only one British heavy infantry unit in the army: the bodyguard or a heavy veteran unit, not both.",
               "Up to half the medium infantry may be levies (-3 points), and one unit veterans (+5), who may be heavy "
               "infantry (+1 more).",
               "The general is a hero of your choice; the other divisions' heroes are rolled on The Gathering of Heroes "
               "table (page 18). Pick each once rolled.",
               "Merlin and the Ladies of Arthur's court (Guinevere, Morgan le Fay, Morgause) may join on a die roll, if "
               "the players agree (pages 24-27)."]),
            ALLIES_NOTE,
        ],
        "specialRules": [
            CHRISTIAN,
            *HEROIC,
            *(["Unwilling Warriors: the British foot of this age are levies, unwilling or untrained."] if tyrants else []),
        ],
        "alliesRules": [{"maxPercent": 50, "byDivisions": True,
                         "nationIds": ["welsh", "saxons"] if tyrants else ["welsh", "scots-irish"],
                         "note": "Saxons only with Vortigern as general" if tyrants else
                         "the Scots only as one division, led by Fergus Mór"}],
    }
    return nation


# ─── Saxons (pages 32-37) ───────────────────────────────────────────────────────────────────────────────────────

SAXON_HEROES = [
    ("Hengist", 9, 4, ["The Stallion: his 'Where is your courage?' always succeeds"], TYRANTS),
    ("Horsa", 8, 4, ["Son of Woden: a unit he joins gains Frenzied Charge"], TYRANTS),
    ("Octa", 8, 3, ["Lust for Cruelty: enemy morale saves -1"], TYRANTS),
    ("Eosa", 8, 3, ["Headstrong: a unit he joins gains Stubborn"], TYRANTS),
    ("Colgrin", 9, 4, ["Oath of Destruction: a unit he joins gains Fanatic"], ARTHUR),
    ("Baldulf", 8, 3, ["Night March: on a 4+, his division makes a free move before the game, and isn't fatigued "
                       "by a forced march"], ARTHUR),
    ("Cheldric", 8, 4, ["Hatred: against Arthurian British or Welsh, a unit he joins gains Wild Fighters"], ARTHUR),
    ("Chelric", 8, 4, ["German Conscripts: one Saxon warband in his division costs 12 points, not 24"], ARTHUR),
]


def saxons():
    p = "sx-"
    units = [
        unit(p, "warband", "Saxon warband", "Medium infantry", "Swords & javelins", 8, 6, 2, 0, "5+", 6, [], 24),
        unit(p, "gesith", "Saxon Gesith warband", "Medium infantry", "Swords & javelins", 8, 6, 2, 0, "5+", 6,
             ["Shield Wall", "Tough Fighters"], 25),
        unit(p, "gesith-heavy", "Saxon Gesith heavy infantry", "Heavy infantry", "Swords & javelins",
             7, 7, 3, 0, "4+", 6, ["Shield Wall", "Tough Fighters"], 27),
        unit(p, "skirmishers", "Skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "slingers", "Skirmishers with slings", "Skirmishers (small)", "Slings", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "bowmen", "Skirmishers with bows", "Skirmishers (small)", "Bows", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "gesith-medium-cavalry", "Saxon Gesith medium cavalry", "Medium cavalry", "Spears or javelins",
             6, 3, 2, 0, "5+", 4, [], 19),
        unit(p, "gesith-heavy-cavalry", "Saxon Gesith heavy cavalry", "Heavy cavalry", "Spears or javelins",
             7, 4, 2, 0, "4+", 4, [], 22),
    ]
    foot = [p + "warband", p + "gesith"]
    skirm = [p + "skirmishers", p + "slingers", p + "bowmen"]
    horse = [p + "gesith-medium-cavalry", p + "gesith-heavy-cavalry"]
    gesith = [p + "gesith", *horse]
    options = [
        option("heavy", "Heavy infantry (not a warband)", [p + "gesith"], swap={p + "gesith": p + "gesith-heavy"}),
        option("pila", "Heavy throwing spears", [p + "gesith"], cost=3, add=["Pilum"]),
    ]
    rolled = generic("Saxon heroic commander (Leadership 8)", 8, ["Fighting Value 2 (3 as general)"])
    heroes = [hero(n, "", l, f, r, [era]) for n, l, f, r, era in SAXON_HEROES]
    return {
        "id": "saxons",
        "flagFile": "/flags/saxon-white-dragon.svg",
        "name": "Saxons",
        "blurb": "Pagan warbands of Saxons, Angles and Jutes, first as Vortigern's mercenaries, then as invaders.",
        "periods": AGES,
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [infantry_share(foot, skirm + horse, 75), cavalry_share(horse, foot + skirm, 10)],
        "armyUnitCaps": [
            {"unitIds": [p + "slingers"], "max": 1, "label": "unit of slingers"},
            {"unitIds": [p + "bowmen"], "max": 1, "label": "unit of skirmishing bowmen"},
        ],
        "generalDivisionOnly": {"unitIds": gesith, "label": "Gesith"},
        **COMMON,
        "notes": [
            *ORG,
            "At least three-quarters of the army's units must be infantry other than skirmishers, and no more than one "
            "in ten cavalry.",
            "At least three-quarters of the units other than skirmishers must be warbands: Gesith upgraded to heavy "
            "infantry are no longer warbands.",
            "Gesith, foot and horse, must be in the general's division.",
            "The Age decides which named heroes may lead: Hengist, Horsa, Octa and Eosa in the Age of Tyrants; Colgrin, "
            "Baldulf, Cheldric and Chelric in the Age of Arthur.",
            ALLIES_NOTE,
        ],
        "specialRules": [
            PAGAN,
            *HEROIC,
            "Pagan Icons: one generic Saxon commander carries a pagan icon, rolled on the table (page 34; +1 for the "
            "general's).",
            "No Retreat: Saxon commanders must be attached to infantry units.",
            "Shieldwall: Gesith infantry may form a shieldwall (page 35).",
            "The Oath of Loyalty: a Gesith unit with a commander attached may re-roll a break test.",
        ],
        "alliesRules": [{"maxPercent": 50, "byDivisions": True, "nationIds": ["picts", "scots-irish"],
}],
    }


# ─── Picts (pages 38-39) ────────────────────────────────────────────────────────────────────────────────────────

def picts():
    p = "pi-"
    units = [
        unit(p, "warband", "Pict warband", "Medium infantry", "Swords & javelins", 8, 6, 2, 0, "5+", 6, [], 24),
        unit(p, "spear-warband", "Pict warband with long spears", "Medium infantry", "Long spears",
             8, 6, "2/0", 0, "5+", 6, [], 27),
        unit(p, "attacotti", "Attacotti warband", "Medium infantry", "Spears", 8, 5, 2, 0, "6+", 6,
             ["Wild Fighters"], 25),
        unit(p, "skirmishers", "Skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "slingers", "Skirmishers with slings", "Skirmishers (small)", "Slings", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "bowmen", "Skirmishers with bows", "Skirmishers (small)", "Bows", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "crossbowmen", "Skirmishers with crossbows", "Skirmishers (small)", "Crossbows", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "medium-cavalry", "Pict medium cavalry", "Medium cavalry", "Spears or javelins", 8, 5, 3, 0, "5+", 6,
             [], 27),
        unit(p, "light-cavalry", "Pict light cavalry", "Light cavalry (small)", "Javelins", 5, 3, 2, 0, "6+", 4, [], 17),
    ]
    foot = [p + "warband", p + "spear-warband", p + "attacotti"]
    skirm = [p + "skirmishers", p + "slingers", p + "bowmen", p + "crossbowmen"]
    horse = [p + "medium-cavalry", p + "light-cavalry"]
    options = [option("bodyguard", "Cavalry bodyguard", [p + "medium-cavalry"], cost=1, add=["Tough Fighters"])]
    rolled = generic("Pict heroic commander (Leadership 8)", 8, ["Fighting Value 2 (3 as general)"])
    heroes = [hero("Drest Gurthinmoch", "King of the Picts", 9, 3,
                   ["Bloodthirsty: a unit he joins gains Eager"], general_only=True)]
    return {
        "id": "picts",
        "flagFile": "/flags/pictish-symbol.svg",
        "name": "Picts",
        "blurb": "The painted raiders of the far north, with their Attacotti, war dogs, druids and seers.",
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [infantry_share(foot, skirm + horse, 75), cavalry_share(horse, foot + skirm, 25)],
        "armyUnitCaps": [
            {"unitIds": [p + "crossbowmen"], "max": 2, "label": "units of crossbowmen"},
            {"unitIds": [p + "medium-cavalry"], "max": 1, "label": "unit of medium cavalry"},
        ],
        **COMMON,
        "notes": [
            *ORG,
            "At least three-quarters of the army's units must be infantry other than skirmishers, and no more than a "
            "quarter cavalry.",
            "Drest Gurthinmoch (or Galan Erilich, or either Drest who followed him) may lead the army as its general.",
            "Druids and seers: roll a die; a seer joins on a 3, a druid on a 4, both on a 5 or 6. Each leads a "
            "division as a commander of Leadership 8 and Fighting Value 1 (page 38).",
            ALLIES_NOTE,
        ],
        "specialRules": [
            PAGAN,
            *HEROIC,
            "War Dogs: one cavalry and one warband unit may have war dogs, free; released once a game in combat, they "
            "make the enemy re-roll one break test.",
            "Druid, The Gods are Watching!: a shaken unit in his division may be ordered to stand fast, and if it "
            "succeeds it sheds all but one casualty and may move forward.",
            "Seer, Curse of the Ancestors: once a battle, an enemy commander testing his Leadership does so at -1.",
        ],
        "alliesRules": [{"maxPercent": 50, "byDivisions": True, "nationIds": ["saxons", "scots-irish"],
}],
    }


# ─── Scots or Irish (pages 40-42) ───────────────────────────────────────────────────────────────────────────────

def scots_irish():
    p = "si-"
    warband = p + "warband"
    units = [
        unit(p, "warband", "Warband", "Medium infantry", "Swords & javelins", 9, 6, 2, 0, "5+", 6, [], 25),
        unit(p, "skirmishers", "Skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "slingers", "Skirmishers with slings", "Skirmishers (small)", "Slings", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "light-cavalry", "Light cavalry", "Light cavalry (small)", "Javelins", 5, 3, 2, 0, "6+", 4, [], 17),
    ]
    foot = [warband]
    skirm = [p + "skirmishers", p + "slingers"]
    horse = [p + "light-cavalry"]
    options = [option("fianna", "Fianna", [warband], cost=1, add=["Tough Fighters"],
                      limit={"armyWide": True, "share": {"unitIds": [warband], "fraction": 0.5}})]
    rolled = generic("Scots or Irish heroic commander (Leadership 8)", 8, ["Fighting Value 4"])
    heroes = [
        hero("Fergus Mór", "King of Dál Riata", 9, 4, ["Raider King: every unit in his division gains Marauders"],
             [ARTHUR], general_only=True),
        hero("Gillomanius", "King of Ireland", 8, 4, ["Spoiling for a Fight: the army's fianna gain Eager"],
             [TYRANTS], general_only=True),
        hero("Gilmaurius", "King of Ireland", 8, 4,
             ["Numberless Hordes: as general, four Irish warbands may be bought for 50 points, not 100"],
             [ARTHUR], general_only=True),
    ]
    return {
        "id": "scots-irish",
        "flagFile": "/flags/green-harp.svg",
        "name": "Scots or Irish",
        "blurb": "Irish raiders and the Scotti of Dál Riata: warbands of fierce, ill-armoured warriors and their fianna.",
        "periods": AGES,
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [infantry_share(foot, skirm + horse, 50), cavalry_share(horse, foot + skirm, 10)],
        **COMMON,
        "notes": [
            *ORG,
            "At least half the army's units must be infantry other than skirmishers, and no more than one in ten cavalry.",
            "Up to half the warbands may be fianna (+1 point, Tough Fighters).",
            "A Scots army may be led by Fergus Mór, an Irish one by Gillomanius (Age of Tyrants) or Gilmaurius (Age of "
            "Arthur). Gilmaurius' Numberless Hordes isn't priced here: take 25 points off for each of four warbands.",
            "Druids and seers: roll a die; a seer joins on a 3, a druid on a 4, both on a 5 or 6. Each leads a "
            "division as a commander of Leadership 8 and Fighting Value 1 (page 40).",
            ALLIES_NOTE,
        ],
        "specialRules": [
            PAGAN,
            *HEROIC,
            "Druid, The Gods are Watching!: a shaken unit in his division may be ordered to stand fast, and if it "
            "succeeds it sheds all but one casualty and may move forward.",
            "Seer, Curse of the Ancestors: once a battle, an enemy commander testing his Leadership does so at -1.",
        ],
        "alliesRules": [{"maxPercent": 50, "byDivisions": True, "nationIds": ["saxons", "picts"],
}],
    }


# ─── Welsh (pages 44-45) ────────────────────────────────────────────────────────────────────────────────────────

def welsh():
    p = "we-"
    bonnedig = p + "bonnedig"
    units = [
        unit(p, "teulu-infantry", "Teulu medium infantry", "Medium infantry", "Spears", 6, 6, 3, 0, "5+", 6,
             ["Stubborn", "Tough Fighters"], 26),
        unit(p, "priodaur", "Priodaur light infantry", "Light infantry", "Spears & javelins", 5, 5, 3, 0, "6+", 6, [], 20),
        unit(p, "bonnedig", "Bonnedig light infantry", "Light infantry (small)", "Javelins", 3, 3, 2, 0, "6+", 4, [], 13),
        unit(p, "bonnedig-bows", "Bonnedig light infantry with bows", "Light infantry (small)", "Bows",
             2, 2, 2, 2, "6+", 4, [], 13),
        unit(p, "taeog", "Taeog skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "taeog-slings", "Taeog skirmishers with slings", "Skirmishers (small)", "Slings", 2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "teulu-cavalry", "Teulu medium cavalry", "Medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6,
             ["Stubborn", "Tough Fighters"], 30),
    ]
    teulu = [p + "teulu-infantry", p + "teulu-cavalry"]
    foot = [p + "teulu-infantry", p + "priodaur", bonnedig]
    skirm = [p + "taeog", p + "taeog-slings"]
    horse = [p + "teulu-cavalry"]
    options = [option("bows", "Bows for javelins", [bonnedig], swap={bonnedig: p + "bonnedig-bows"},
                      limit={"armyWide": True, "share": {"unitIds": [bonnedig], "fraction": 0.5}})]
    rolled = generic("Welsh heroic commander (Leadership 8)", 8, ["Fighting Value 2 (3 as general)"])
    heroes = [
        {"label": "Welsh tyrant, rolled: Leadership 7 on a 1, 8 on 2-4, Iron Fist on 5-6", "cost": 0, "staffRating": 7,
         "special": ["Leadership rolled before the battle: 7 on a 1, 8 on 2-4, on 5-6 Iron Fist (9 until he blunders, "
                     "then 7)", "Fighting Value rolled: 2 on a 1, 3 on 2-4, 4 on 5-6"], "role": "general"},
        hero("Piebio Clafrog", "King of Ergyng", 8, 2,
             ["Insane King: whenever he uses his Leadership, roll a die: 6 on a 1, 10 on a 6"], [ARTHUR],
             general_only=True),
    ]
    return {
        "id": "welsh",
        "flagFile": "/flags/wales.svg",
        "name": "Welsh",
        "blurb": "The Cymry of the western uplands, sometimes Arthur's allies and sometimes his rivals, led by their Teulu.",
        "periods": AGES,
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [
            {"capUnitIds": [p + "teulu-infantry", bonnedig], "perUnitIds": [p + "priodaur"], "ratio": 1, "each": 1,
             "perLabel": "unit of Priodaur", "label": "other infantry unit (not skirmishers)"},
        ],
        "armyUnitCaps": [
            {"unitIds": [p + "teulu-infantry"], "max": 1, "label": "unit of Teulu infantry"},
            {"unitIds": [p + "teulu-cavalry"], "max": 1, "label": "unit of Teulu cavalry"},
        ],
        "generalDivisionOnly": {"unitIds": teulu, "label": "Teulu"},
        **COMMON,
        "notes": [
            *ORG,
            "Teulu infantry and cavalry, one unit of each at most, must be in the general's division.",
            "At least half the infantry other than skirmishers must be Priodaur.",
            "Up to half the Bonnedig may swap their javelins for bows.",
            "The army may be led by Piebio Clafrog (Age of Arthur) or a tyrant whose Leadership and Fighting Value are "
            "rolled; the builder counts the tyrant at Leadership 7, the lowest.",
            ALLIES_NOTE,
        ],
        "specialRules": [
            CHRISTIAN,
            *HEROIC,
            "Holy Icon: one Welsh commander (not a tyrant or Piebio) carries a holy icon, rolled on the table (page 44).",
            "Heroic Last Charge: Teulu broken in hand-to-hand combat make one last attack at half their sustained "
            "value, rounding up, before they're removed.",
        ],
        "alliesRules": [
            {"maxPercent": 50, "byDivisions": True, "nationIds": ["arthurian-british", "age-of-tyrants"],
             "note": "a British force of the same age"},
            {"maxPercent": 50, "byDivisions": True, "nationIds": ["saxons", "picts", "scots-irish"],
             "note": "if the army is led by Piebio Clafrog or a tyrant"},
        ],
    }


# ─── Romans (pages 46-49) ───────────────────────────────────────────────────────────────────────────────────────

def romans():
    p = "ro-"
    com, lim, lan, arch = p + "comitatenses", p + "limitanei", p + "lanciarii", p + "archers"
    mc, hc = p + "medium-cavalry", p + "heavy-cavalry"
    units = [
        unit(p, "comitatenses", "Comitatenses", "Medium infantry", "Spears & javelins", 6, 6, 3, 0, "5+", 6, [], 23),
        unit(p, "comitatenses-heavy", "Comitatenses, heavy infantry", "Heavy infantry", "Spears & javelins",
             7, 7, 3, 0, "4+", 6, [], 26),
        unit(p, "limitanei", "Limitanei", "Medium infantry", "Spears & javelins", 6, 6, 3, 0, "5+", 6, ["Levy"], 20),
        unit(p, "limitanei-heavy", "Limitanei, heavy infantry", "Heavy infantry", "Spears & javelins",
             7, 7, 3, 0, "4+", 6, ["Levy"], 23),
        unit(p, "scholae", "Scholae Palatini", "Heavy infantry", "Spears & javelins", 7, 7, 3, 0, "4+", 6,
             ["Brave", "Drilled", "Elite"], 35),
        unit(p, "lanciarii", "Lanciarii", "Light infantry", "Spears", 5, 5, 3, 0, "6+", 6, [], 20),
        unit(p, "lanciarii-small", "Lanciarii (small)", "Light infantry (small)", "Spears", 3, 3, 2, 0, "6+", 4, [], 13),
        unit(p, "archers", "Light infantry archers", "Light infantry", "Bows", 4, 4, 3, 3, 0, 6, [], 20),
        unit(p, "archers-armoured", "Armoured light infantry archers", "Light infantry", "Bows", 4, 4, 3, 3, "6+", 6,
             [], 21),
        unit(p, "archers-small", "Light infantry archers (small)", "Light infantry (small)", "Bows", 3, 3, 2, 2, 0, 4,
             [], 14),
        unit(p, "skirmishers", "Skirmishers", "Skirmishers (small)", "Javelins", 3, 2, 2, 0, 0, 4, [], 11),
        unit(p, "skirmishers-missile", "Skirmishers with slings or bows", "Skirmishers (small)", "Slings or bows",
             2, 2, 2, 2, 0, 4, [], 12),
        unit(p, "medium-cavalry", "Medium cavalry", "Medium cavalry", "Spears & javelins", 8, 5, 3, 0, "5+", 6, [], 27),
        unit(p, "heavy-cavalry", "Heavy cavalry", "Heavy cavalry", "Spears & javelins", 9, 6, 3, 0, "4+", 6, [], 30),
        unit(p, "cataphracts", "Cataphracts", "Heavy cavalry", "Kontos", 9, 6, "3/0", 0, "4+", 6, ["Kontos"], 34),
        unit(p, "light-cavalry", "Light cavalry", "Light cavalry (small)", "Javelins", 5, 3, 2, 0, "6+", 4,
             ["Feigned Flight"], 19),
    ]
    foot = [com, lim, p + "scholae", lan, arch]
    skirm = [p + "skirmishers", p + "skirmishers-missile"]
    horse = [mc, hc, p + "light-cavalry"]
    options = [
        option("heavy-com", "Heavy infantry", [com], swap={com: p + "comitatenses-heavy"}),
        option("heavy-lim", "Heavy infantry", [lim], swap={lim: p + "limitanei-heavy"}),
        option("pila", "Heavy throwing spears or darts", [com, lim], cost=3, add=["Pilum"]),
        option("drilled-foot", "Drilled", [com], cost=3, add=["Drilled"], group="training"),
        option("elite-foot", "Drilled & Elite", [com], cost=6, add=["Drilled", "Elite"], group="training"),
        option("small-lanciarii", "Small unit", [lan], swap={lan: p + "lanciarii-small"}),
        option("armour", "Body armour", [arch], swap={arch: p + "archers-armoured"}, group="archers",
               limit={"max": 1, "armyWide": True}),
        option("small-archers", "Small unit", [arch], swap={arch: p + "archers-small"}, group="archers"),
        option("cataphracts", "Cataphracts with kontos", [hc], swap={hc: p + "cataphracts"},
               limit={"max": 1, "armyWide": True}),
        option("drilled-horse", "Drilled", [mc, hc], cost=3, add=["Drilled"], group="training"),
        option("elite-horse", "Drilled & Elite", [mc, hc], cost=6, add=["Drilled", "Elite"], group="training"),
    ]
    rolled = generic("Roman commander (Leadership 8)", 8, ["Fighting Value 2 (3 as general)",
                                                           "Not a heroic commander"])
    heroes = [
        hero("Lucius Hiberius", "Procurator of the Republic", 9, 3,
             ["The Golden Eagle Standard: passes his Leadership test for a Rally order automatically",
              "Kings of the Orient: may field the client kingdoms of the East as allies"], general_only=True),
        hero("Frollo", "Tribune of Gaul", 9, 4, [], general_only=True),
    ]
    return {
        "id": "romans",
        "flagFile": "/flags/labarum-purple.svg",
        "name": "Romans",
        "blurb": "The late Roman army of Lucius Hiberius and Frollo, Tribune of Gaul, as Geoffrey of Monmouth imagined it.",
        "units": [commander(p, rolled, heroes), *units],
        "brigades": [division(p, foot, skirm, horse, options)],
        "unitRatioCaps": [infantry_share(foot, skirm + horse, 75), cavalry_share(horse, foot + skirm, 25)],
        "armyUnitCaps": [{"unitIds": [p + "scholae"], "max": 1, "label": "unit of Scholae Palatini"}],
        **COMMON,
        "notes": [
            *ORG,
            "At least three-quarters of the army's units must be infantry other than skirmishers, and no more than a "
            "quarter cavalry.",
            "Roman commanders aren't heroic commanders: they don't have to stay with a unit.",
            "The army may be led by Lucius Hiberius or Frollo. Under Lucius, the Kings of the Orient may join as allies "
            "from the Hail Caesar Army Lists books, in as many divisions as the player likes (page 49).",
            ALLIES_NOTE,
        ],
        "specialRules": [
            CHRISTIAN,
            "Holy Icon: one Roman commander carries a holy icon, rolled on the table (page 44); it's lost if the "
            "general falls.",
        ],
    }


# ─── The Perfidious Alliance (page 50) ───────────────────────────────────────────────────────────────────────────

ALLIANCE_GENERALS = [
    hero("Mordred", "", 9, 3, [
        "Power Hungry: Stubborn",
        "The Perjurer: in combat with Arthur's unit, he and Arthur must both join in with every attack they can; "
        "Mordred is Fanatic there, and his Fighting Value is 4",
    ], periods=[ARTHUR], general_only=True),
    hero("Paschent", "son of Vortigern", 8, 3, [
        "Unlimited Gold: Tough Fighters",
        "The Avenger: in combat with any British unit, he re-rolls one of his own missed attacks",
    ], periods=[TYRANTS], general_only=True),
]


DIVISION_NAMES = {
    "arthurian-british": "Arthurian British", "age-of-tyrants": "Age of Tyrants British", "saxons": "Saxon",
    "picts": "Pictish", "scots-irish": "Scots or Irish", "welsh": "Welsh", "romans": "Roman",
}


def of_list(label, word):
    """ "three infantry units (not skirmishers)" as one list's: "three Pictish infantry units (not skirmishers)" """
    if "other units" in label:
        return label.replace("other units", f"other {word} units")
    count, _, rest = label.partition(" ")
    return f"{count} {word} {rest}" if count in ("three", "nine") else f"{word} {label}"


def alliance(sources):
    """
    Mordred's or Paschent's army: divisions each picked from one of the book's lists, with that list's units,
    upgrades and heroic commanders, the general leading one of them. None of them count as allies, and the
    other lists' kings who can only be an army's general aren't offered; nor is Arthur, the enemy.
    """
    units, brigades, own_only, ratio_caps, unit_caps = [], [], [], [], []
    for n in sources:
        cmd, *rest = n["units"]
        # Only Mordred or Paschent may be the general: every other commander leads a division under him
        variants = [{**v, "role": "division"} for v in cmd["variants"]
                    if v.get("role") != "general" and not v["label"].startswith("Arthur ")]
        units += [{**cmd, "variants": [*variants, *ALLIANCE_GENERALS]}, *rest]
        prefix = cmd["id"].removesuffix("commander")
        for b in n["brigades"]:
            # Each list's upgrades keep to its own divisions (the Saxons' and Romans' pila are two upgrades)
            def oid(o):
                return prefix + o

            options = []
            for o in b.get("options", []):
                o = {**o, "id": oid(o["id"])}
                if "limit" in o and "sharedWith" in o["limit"]:
                    o["limit"] = {**o["limit"], "sharedWith": [oid(x) for x in o["limit"]["sharedWith"]]}
                options.append(o)
            brigade = {**b, "name": f"{DIVISION_NAMES[n['id']]} division", "options": options, "min": 0}
            # The two British lists are of their own ages
            if n["id"] == "arthurian-british":
                brigade["periods"] = [ARTHUR]
            elif n["id"] == "age-of-tyrants":
                brigade["periods"] = [TYRANTS]
            brigades.append(brigade)
        if n.get("generalDivisionOnly"):
            own_only += n["generalDivisionOnly"]["unitIds"]
        # Each list's shares are of its own units, so they say whose
        word = DIVISION_NAMES[n["id"]]
        ratio_caps += [{**c, "label": f"{word} {c['label']}", "perLabel": of_list(c["perLabel"], word)}
                       for c in n.get("unitRatioCaps", [])]
        unit_caps += [{**c, "label": f"{word} {c['label']}"} for c in n.get("armyUnitCaps", [])]

    return {
        "id": "perfidious-alliance",
        "flagFile": "/flags/perfidious-alliance.svg",
        "name": "The Perfidious Alliance",
        "blurb": "Mordred's rebellion against Arthur, or Paschent's vengeance on the Britons: divisions gathered "
                 "from any of the book's armies under one treacherous general.",
        "periods": AGES,
        "periodChosenFirst": True,
        "units": units,
        "brigades": brigades,
        "unitRatioCaps": ratio_caps,
        "armyUnitCaps": unit_caps,
        "generalDivisionOnly": {"unitIds": own_only, "label": "Bodyguards, Gesith and Teulu"},
        **COMMON,
        "notes": [
            "The army is one or more divisions, each picked from one of the book's army lists, with that list's "
            "units, upgrades and heroic commanders.",
            *ORG,
            "Mordred (in the Age of Arthur) or Paschent (in the Age of Tyrants) must be the general, and leads one "
            "of the divisions. The divisions don't count as allied divisions.",
            "Each list's own limits on its units still apply to its divisions: the share of infantry, of cavalry, "
            "and units it allows only once.",
            "Bodyguards, Gesith and Teulu go only in the general's division.",
            "Other lists' kings who can only be an army's general aren't offered, and nor is Arthur.",
            "A division keeps its list's religion: Christian or pagan, as that list says.",
        ],
        "specialRules": [*HEROIC],
    }


SUPPLEMENT_JSON = {
    "id": "once-and-future-king",
    "ruleset": "hail-caesar",
    "name": "Once and Future King",
    "blurb": "Hail Caesar supplement covering Arthurian Britain: the Britons against Saxons, Picts, Scots and Irish, "
             "from Arthur's twelve battles to Camlann.",
    "year": 450,
    "link": {
        "label": "Once and Future King at Warlord Games",
        "url": "https://store.warlordgames.com/products/once-and-future-king-hail-caesar-supplement-with-agravain-special-miniature",
    },
}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    lists = [british("ab-", False), british("at-", True), saxons(), picts(), scots_irish(), welsh(), romans()]
    for nation in [*lists, alliance(lists)]:
        write(OUT / f"{nation['id']}.json", nation)
