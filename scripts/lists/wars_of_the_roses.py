"""Generates The Wars of the Roses army list (Hail Caesar), src/data/supplements/the-wars-of-the-roses.

    python3 scripts/lists/wars_of_the_roses.py

The book has one army list for both sides (pages 46-49): divisions of four or more units, each led by a free
commander whose Leadership is rolled, or by one of the book's named nobles at his points (pages 26-41). The
army's general is one of the division commanders. A small unit is its own profile in the book, with its own
points, so it's a separate unit the "Small unit" option swaps to.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "src/data/supplements/the-wars-of-the-roses"
OUT = SUPPLEMENT / "nations"

FOOT, HORSE, GUNS, SUPPORT = "Infantry", "Cavalry", "Artillery", "Support"
ANY = 99
P = "wr-"

ARROWS = ["Arrow Storm", "Longbow", "Point-Blank Range"]

# key: (name, category, type, armament, clash, sustained, short range, long range, morale save, stamina, rules, points)
# and the small unit's (clash, sustained, short, long, morale save, stamina, points), where it may deploy as one
UNITS = [
    ("household", ("Household", FOOT, "Infantry", "Bills & longbows", 7, 7, 3, 6, "4+", 6, ARROWS, 35),
     (5, 5, 2, 4, "4+", 4, 26)),
    ("billmen", ("Billmen", FOOT, "Infantry", "Bills", 7, 7, "3/0", 0, "4+", 6, [], 26),
     (5, 5, "2/0", 0, "4+", 4, 20)),
    ("longbowmen", ("Longbowmen", FOOT, "Infantry", "Longbows", 5, 5, 3, 6, "5+", 6,
                    ["Arrow Storm", "Point-Blank Range", "Longbow", "Marksmen"], 33),
     # The book gives the small unit a better Morale save than the standard one: kept as printed
     (3, 3, 2, 4, "4+", 4, 25)),
    ("scots-irish-archers", ("Scots or Irish archers", FOOT, "Infantry", "Bows", 5, 5, 3, 3, "5+", 6, ["Arrow Storm"], 25),
     (3, 3, 2, 2, "4+", 4, 17)),
    ("light-horse", ("Light horse", HORSE, "Cavalry", "Spears", 5, 3, "2/0", 0, "5+", 4,
                     ["Feigned Flight", "Marauders", "Small"], 24), None),
    ("men-at-arms", ("Mounted men-at-arms", HORSE, "Cavalry", "Lance", 7, 4, "2/0", 0, "4+", 4,
                     ["Lance", "Steady", "Stubborn", "Small"], 32), None),
    ("crossbowmen", ("Crossbowmen", FOOT, "Infantry", "Crossbows", 3, 3, 2, 2, "5+", 4, ["Crossbow", "Small"], 16), None),
    ("handgunners", ("Handgunners", FOOT, "Infantry", "Handguns", 3, 3, 2, 2, "5+", 4,
                     ["Handgun", "Mercenaries", "Pavise", "Small"], 16), None),
    ("halberdiers", ("Continental halberdiers", FOOT, "Infantry", "Halberds", 7, 7, "3/0", 0, "4+", 6, ["Mercenaries"], 26),
     (5, 5, "2/0", 0, "4+", 4, 19)),
    ("halberdiers-xbow", ("Continental halberdiers & crossbowmen", FOOT, "Infantry", "Halberds & crossbows", 7, 7, 3, 3, "4+", 6,
                          ["Crossbow", "Mercenaries"], 29),
     (5, 5, 2, 2, "4+", 4, 21)),
    ("pikemen", ("Continental pikemen", FOOT, "Infantry", "Pikes", 7, 7, "3/0", 0, "4+", 6, ["Medieval Pikes", "Mercenaries"], 29),
     (5, 5, "2/0", 0, "4+", 4, 21)),
    ("pikemen-xbow", ("Continental pikemen & crossbowmen", FOOT, "Infantry", "Pikes & crossbows", 7, 7, 3, 3, "4+", 6,
                      ["Medieval Pikes", "Mercenaries", "Crossbow"], 32),
     (5, 5, 2, 2, "4+", 4, 23)),
    ("spearmen", ("Spearmen", FOOT, "Infantry", "Long spears", 7, 7, "3/0", 0, "4+", 6, ["Long Spears"], 29),
     (5, 5, "2/0", 0, "4+", 4, 21)),
    ("spearmen-bows", ("Spearmen & bowmen", FOOT, "Infantry", "Spears & bows", 7, 7, "3/0", 3, "4+", 6, ["Long Spears"], 31),
     (5, 5, "2/0", 2, "4+", 4, 23)),
    ("kerns", ("Kerns", FOOT, "Infantry", "Swords & bows", 5, 4, 3, 2, "6+", 6, ["Mercenaries"], 21),
     (3, 3, 2, 1, "6+", 4, 14)),
    ("gun", ("Gun (24\" range)", GUNS, "Artillery", "Gun", 1, 1, "0/3", "2-1", "6+", 3, [], 20), None),
    ("ribaldequin", ("Ribaldequin (18\" range)", GUNS, "Artillery", "Ribaldequin", 1, 2, "0/3", "3-1", "6+", 3, [], 20), None),
]

# Upgrades and downgrades: key -> [(id, label, points, rules gained, rules lost, group)]
VETERANS = ("veterans", "Veterans", 6, ["Drilled", "Steady"], [], None)
HANDGUNS = ("handguns", "Handguns for crossbows", 0, ["Handgun"], ["Crossbow"], None)
GARRISON = ("garrison", "Northern Marches or Calais garrison", 6, ["Drilled", "Tough Fighters"], [], "quality")
LEVIES = ("levies", "Shire levies", -3, ["Levy"], [], "quality")
MEN_AT_ARMS = ("men-at-arms", "With men-at-arms", 6, ["Steady", "Stubborn"], [], None)
CONTINENTAL_CREW = ("continental", "Continental crew", 3, ["Marksmen", "Mercenaries"], [], None)
OPTIONS = {
    "household": [GARRISON, MEN_AT_ARMS, LEVIES],
    "billmen": [MEN_AT_ARMS, LEVIES],
    "longbowmen": [("levies", "Shire levies", -6, ["Levy"], ["Marksmen"], None)],
    "light-horse": [GARRISON, LEVIES],
    "crossbowmen": [("continental", "Continental mercenaries", 3, ["Marksmen", "Mercenaries", "Steady"], [], None)],
    "halberdiers": [VETERANS],
    "halberdiers-xbow": [VETERANS, HANDGUNS],
    "pikemen": [VETERANS],
    "pikemen-xbow": [VETERANS, HANDGUNS],
    "kerns": [("gallowglass", "Gallowglass", 6, ["Wild Fighters", "Double-Handed Weapons"], [], None)],
    "gun": [CONTINENTAL_CREW],
    "ribaldequin": [CONTINENTAL_CREW],
}

# The named nobles (pages 26-41): (name, title, side, Leadership, Fighting Value, points, rules)
NOBLES = [
    ("Richard Plantagenet", "Duke of York", "Yorkist", 9, 3, 50,
     ["Veteran Leader: if he fails an order test for a unit, that unit may still make a free move, unless he rolled a blunder"]),
    ("Richard Neville", "Earl of Salisbury", "Yorkist", 8, 2, 30,
     ["Feud (Percy): his division's units gain Stubborn in combat with a division commanded by a Percy"]),
    ("Richard Neville", "Earl of Warwick", "Warwick's own", 8, 2, 40,
     ["Dissembler: +1 to his side's Treachery rolls", "Reassuring: a unit he joins gains Steady"]),
    ("Humphrey Stafford", "Duke of Buckingham", "Lancastrian", 8, 2, 30, ["Reassuring: a unit he joins gains Steady"]),
    ("William Neville", "Lord Fauconberg", "Yorkist", 9, 2, 40,
     ["Knight of Great Reverence: a unit he joins gains Brave and Drilled"]),
    ("John Neville", "Marquess Montagu", "Yorkist, then a Neville rebel", 8, 3, 40,
     ["Acts before he thinks: a unit he's part of re-rolls all its close combat attacks in the first round of a combat, "
      "but blunders on 10, 11 or 12"]),
    ("John de Mowbray", "3rd Duke of Norfolk", "Yorkist", 8, 2, 30,
     ["Feud (de la Pole): his division's units gain Stubborn in combat with a division commanded by a de la Pole"]),
    ("John de Mowbray", "4th Duke of Norfolk", "Yorkist", 8, 2, 20, ["Unpopular: blunders on 11 or 12"]),
    ("John Howard", "Duke of Norfolk", "Yorkist", 8, 2, 30,
     ["Dependable: may re-roll the first order test of the game that blunders; the second roll stands"]),
    ("William Herbert", "Earl of Pembroke", "Yorkist", 8, 3, 40,
     ["Constant Campaigning: once a battle, at the start of a turn, a unit he has joined may remove a casualty marker",
      "Feud (Tudor): his division's units gain Stubborn in combat with Jasper Tudor's division"]),
    ("Henry Beaufort", "Duke of Somerset", "Lancastrian", 9, 3, 60,
     ["Feud (Warwick, York): his division's units gain Stubborn in combat with a division commanded by Warwick or York",
      "Lancastrian Leader: every unit in his division gains Brave"]),
    ("Henry Percy", "Earl of Northumberland", "Lancastrian", 8, 3, 40,
     ["Feud (Neville): his division's units gain Stubborn in combat with a division commanded by a Neville"]),
    ("Henry Holland", "Duke of Exeter", "Lancastrian", 8, 3, 30,
     ["Bloodthirsty: defeated enemies are at -1 to break tests in hand-to-hand combat, but a unit he's with that wins "
      "a combat must follow up or make a sweeping advance"]),
    ("James Butler", "Earl of Ormond and Wiltshire", "Lancastrian", 8, 2, 20,
     ["Coward: -1 to break tests, and Wavering for the rest of the battle once a friendly division is broken (as general, "
      "then no 'Where is your courage?' order)"]),
    ("William Hastings", "Lord Hastings", "Yorkist", 8, 2, 30,
     ["Wealthy and influential: a unit he joins gets +1 to its Morale saves"]),
    ("John de Vere", "Earl of Oxford", "Lancastrian", 9, 3, 50,
     ["Tenacious: his division's units within 6\" of him may re-roll failed morale tests"]),
    ("Jasper Tudor", "Earl of Pembroke", "Lancastrian", 8, 3, 40,
     ["Feud (Herbert): his division's units gain Stubborn in combat with William Herbert's division",
      "Reassuring: a unit he joins gains Steady"]),
    ("Thomas Stanley", "Lord Stanley", "His own side", 8, 2, 10,
     ["Wait and See: his division goes on a flank and won't move until a division is broken, then joins the side that "
      "broke it (or the side not attacking his units)"]),
    ("Edward IV", "before Towton", "Yorkist", 8, 3, 50,
     ["The Sun in Splendour: a unit he's with may re-roll failed attacks in the first round of hand-to-hand combat",
      "Inspiring: a unit he joins gains Brave"]),
    ("Edward IV", "Towton onwards", "Yorkist", 9, 4, 70,
     ["The Sun in Splendour: a unit he's with may re-roll failed attacks in the first round of hand-to-hand combat",
      "Inspiring: a unit he joins gains Brave"]),
    ("Richard III", "at Barnet and Tewkesbury", "Yorkist", 8, 3, 50,
     ["Warrior Born: grants Brave and Drilled to any division he joins"]),
    ("Henry VII", "King of England", "Tudor", 7, 2, 30,
     ["Thinker, Not a Fighter: may use the Leadership of another friendly commander within 12\" for order tests"]),
]


# Each noble's arms, in NOBLES' order, as a plain shield: (file, whose arms, artist, licence, Commons file). The
# Garter knights' full achievements would crowd a small avatar. Every drawing is CC BY-SA, so credited with it.
C = "https://commons.wikimedia.org/wiki/File:"
ROYAL = ("royal", "the kings of England", "Sodacan", "CC BY-SA 3.0", "Royal_Arms_of_England_(1399-1603).svg")
MOWBRAY = ("mowbray", "Mowbray, Dukes of Norfolk", "Thom.lanaud", "CC BY-SA 4.0",
           "Coat_of_Arms_of_Thomas_de_Mowbray,_1st_Duke_of_Norfolk.svg")
PORTRAITS = [
    ("york", "Richard, Duke of York", "Sodacan", "CC BY-SA 3.0", "Arms_of_Richard_of_York,_3rd_Duke_of_York.svg"),
    ("salisbury", "Richard Neville, Earl of Salisbury", "MostEpic", "CC BY-SA 4.0",
     "Arms_of_Richard_Neville,_5th_Earl_of_Salisbury.svg"),
    ("warwick", "Richard Neville, Earl of Warwick", "MostEpic", "CC BY-SA 4.0", "Arms_of_Richard_Neville,_16th_Earl_of_Warwick.svg"),
    ("buckingham", "Stafford", "Lobsterthermidor", "CC BY-SA 3.0", "StaffordArms.svg"),
    ("fauconberg", "William Neville, Lord Fauconberg", "Thom.lanaud", "CC BY-SA 4.0",
     "Coat_of_Arms_of_William_Neville,_1st_Earl_of_Kent.svg"),
    ("montagu", "John Neville, Marquess Montagu", "Thom.lanaud", "CC BY-SA 4.0",
     "Coat_of_Arms_of_John_Neville,_1st_Marquess_of_Montagu.svg"),
    MOWBRAY,
    MOWBRAY,
    ("howard", "John Howard, Duke of Norfolk", "Saltspan", "CC BY-SA 4.0", "Howard_arms_(John,_duke_of_Norfolk).svg"),
    ("herbert", "Herbert, Earls of Pembroke", "117-M-I-K-E", "CC BY-SA 4.0", "Arms_of_the_Earls_of_Pembroke_(no_coronet).svg"),
    ("somerset", "Beaufort, Dukes of Somerset", "Sodacan", "CC BY-SA 3.0", "Beaufort_Arms_(France_modern).svg"),
    ("percy", "Percy, Earls of Northumberland", "Newm30", "CC BY-SA 4.0",
     "Arms_of_Henry_Percy,_1st_Earl_of_Northumberland_after_1381.svg"),
    ("exeter", "Holland, Dukes of Exeter", "Ipankonin", "CC BY-SA 3.0", "Holland_Dukes_of_Exeter_Arms.svg"),
    ("ormond", "James Butler, Earl of Wiltshire and Ormond", "Thom.lanaud", "CC BY-SA 4.0",
     "Coat_of_Arms_of_James_Butler,_1st_Earl_of_Wiltshire.svg"),
    ("hastings", "Hastings", "MostEpic", "CC BY-SA 4.0", "Arms_of_the_Earl_of_Huntingdon.svg"),
    ("oxford", "de Vere, Earls of Oxford", "Wdgwdgwdg", "CC BY-SA 4.0", "Arms_of_de_Vere.svg"),
    ("jasper", "Jasper Tudor", "Ipankonin", "CC BY-SA 3.0", "Jasper_Tudor_Arms.svg"),
    ("stanley", "Stanley", "Wikimandia", "CC BY-SA 4.0", "Stanley_arms.svg"),
    ROYAL,
    ROYAL,
    ROYAL,
    ROYAL,
]
assert len(PORTRAITS) == len(NOBLES)

# The sides a list can be built for, each flying its rose, and the sides each noble fought for, in NOBLES' order:
# Warwick and Montagu turned Lancastrian in 1470-71, Oxford and Jasper Tudor fought on for Henry Tudor, and Stanley
# was for whoever was winning
SIDES = [
    {"id": "yorkist", "label": "Yorkist", "years": "", "flag": "/flags/rose-york.svg"},
    {"id": "lancastrian", "label": "Lancastrian", "years": "", "flag": "/flags/rose-lancaster.svg"},
    {"id": "tudor", "label": "Tudor", "years": "", "flag": "/flags/rose-tudor.svg"},
]
Y, L, T = "yorkist", "lancastrian", "tudor"
NOBLE_SIDES = [
    [Y], [Y], [Y, L], [L], [Y], [Y, L], [Y], [Y], [Y], [Y],  # York to Herbert
    [L], [L], [L], [L], [Y], [L, T], [L, T], [Y, L, T],  # Somerset to Stanley
    [Y], [Y], [Y], [T],  # the kings
]
assert len(NOBLE_SIDES) == len(NOBLES)


def portrait(stem, whose, artist, licence, page):
    return {"src": f"/portraits/wr-{stem}-250.png", "title": f"Arms of {whose}", "artist": f"{artist} ({licence})",
            "page": C + page, "arms": True}


def uid(key):
    return P + key


def unit(key, profile, name=None, cost=None):
    nm, cat, kind, arm, cl, su, sr, lr, mo, st, rules, pts = profile
    u = {"id": uid(key), "name": name or nm, "category": cat, "type": kind, "armament": arm,
         "clash": str(cl), "sustained": str(su), "shortRange": str(sr), "longRange": str(lr), "morale": mo, "stamina": str(st)}
    if rules:
        u["special"] = list(rules)
    u["cost"] = pts if cost is None else cost
    return u


def build():
    units, options = [], []
    commander = {
        "id": uid("commander"), "name": "Division Commander", "category": "Command", "type": "Command", "armament": "-",
        # Each choice carries its own rules, so a noble's Fighting Value isn't shown beside the generic one's
        # Counted at the worst roll, 7, with the roll itself among his rules so the roster and PDF say so
        "variants": [{"label": "Rolled Leadership: 7 on 1, 8 on 2-5, 9 on 6", "cost": 0, "staffRating": 7,
                      "special": ["Leadership rolled before the battle: 7 on a 1, 8 on 2-5, 9 on a 6",
                                  "Fighting Value 2", "Dismiss the Horses!"]}]
        + [{
            "label": f"{name}, {title} ({side}, Leadership {lead})",
            "cost": pts,
            "staffRating": lead,
            "famous": True,
            "name": f"{name}, {title}",
            # Edward IV before and after Towton is one man, who can lead only once
            **({"who": name} if name == "Edward IV" else {}),
            "special": [f"Fighting Value {fight}", "Dismiss the Horses!", *rules],
            "portrait": portrait(*pic),
            "periods": sides,
        } for (name, title, side, lead, fight, pts, rules), pic, sides in zip(NOBLES, PORTRAITS, NOBLE_SIDES)],
    }
    joint = {"id": uid("joint"), "name": "Joint commander", "category": SUPPORT, "type": "Command", "armament": "-",
             "special": ["Joint Commander"], "cost": 20}
    units += [commander, joint]

    for key, profile, small in UNITS:
        units.append(unit(key, profile))
        if small:
            cl, su, sr, lr, mo, st, pts = small
            nm, cat, kind, arm, *_rest = profile
            rules = [*profile[10], "Small"]
            units.append(unit(f"{key}-small", (nm, cat, kind, arm, cl, su, sr, lr, mo, st, rules, pts), name=f"{nm} (small)"))
            options.append({"id": f"small-{key}", "label": "Small unit", "appliesTo": [uid(key)], "swapTo": {uid(key): uid(f"{key}-small")}})
        for oid, label, pts, add, remove, group in OPTIONS.get(key, []):
            o = {"id": f"{oid}-{key}", "label": label, "cost": pts, "appliesTo": [uid(key)]}
            if group:
                o["group"] = group
            if add:
                o["addSpecial"] = add
            if remove:
                o["removeSpecial"] = remove
            options.append(o)

    ids = lambda cat: [uid(k) for k, p, _ in UNITS if p[1] == cat]
    longbows = [uid("household"), uid("longbowmen")]
    other_foot = [i for i in ids(FOOT) if i not in longbows]
    division = {
        "id": uid("division"),
        "name": "Division",
        "min": 1,
        "max": 20,
        "commanderUnitId": uid("commander"),
        "slots": [
            {"label": "Foot", "unitIds": ids(FOOT), "min": 0, "max": ANY},
            {"label": "Horse", "unitIds": ids(HORSE), "min": 0, "max": ANY},
            {"label": "Artillery", "unitIds": ids(GUNS), "min": 0, "max": ANY},
            {"label": "Joint commander (optional)", "unitIds": [uid("joint")], "min": 0, "max": 1},
        ],
        "maxBattalions": {"max": ANY, "min": 4, "countSlotIndices": [0, 1, 2], "noun": "units"},
        "options": options,
    }
    return {
        "id": "wars-of-the-roses",
        "name": "Wars of the Roses",
        "blurb": "Lancastrian, Yorkist or Tudor: the book's one list for every side, from the first St Albans in 1455 to Stoke Field in 1487.",
        "flagFiles": ["/flags/rose-york.svg", "/flags/rose-lancaster.svg", "/flags/rose-tudor.svg"],
        # Its "periods" are the sides: pick one, and only the nobles who fought for it are offered
        "periods": SIDES,
        "periodWord": "side",
        # Chosen first, with no "Any": the side decides which nobles can be the general and lead the divisions
        "periodChosenFirst": True,
        "unitNouns": {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Artillery": ["piece", "pieces"]},
        "units": units,
        "brigades": [division],
        "unitRatioCaps": [
            {"capUnitIds": other_foot, "perUnitIds": longbows, "ratio": 1, "each": 1,
             "perLabel": "unit of longbowmen (or household with longbows)", "label": "other foot unit"},
            {"capUnitIds": ids(HORSE), "perUnitIds": ids(FOOT) + ids(GUNS), "ratio": 9, "each": 1,
             "perLabel": "nine other units", "label": "cavalry unit"},
            {"capUnitIds": ids(GUNS), "perUnitIds": [uid("commander")], "ratio": 1, "each": 1,
             "perLabel": "division", "label": "artillery piece"},
        ],
        "upgradesModelled": True,
        "notes": [
            "Each division needs at least four units and comes with a commander for free. His Leadership is rolled before "
            "the battle (7 on a 1, 8 on 2-5, 9 on a 6); the builder counts him at 7, the lowest, and the roster gives the roll. Or pick one of the book's nobles as "
            "the commander, at his points.",
            "The army's general is one of the division commanders: he commands his own division as well as the army "
            "(Roving Generals).",
            "A division may add a joint commander for 20 points, who takes over if its commander falls.",
            "At least half the army's foot must be longbowmen, households with longbows included: the builder allows no "
            "more other foot than longbowmen.",
            "No more than 10% of the army's units may be cavalry, and no more artillery pieces than divisions, though "
            "the guns needn't be in separate divisions.",
            "No more than half the divisions, rounding up, may hold mercenary units.",
            "A small unit has its own profile and points in the book: pick the unit, then Small unit.",
        ],
        # The general is one of the division commanders (Roving Generals): the player picks which
        "generalLeadsBrigade": True,
        # "No more than half the divisions (rounding up) in the army may contain mercenary units"
        "brigadeSpecialCaps": [{"special": "Mercenaries", "maxShare": 0.5, "label": "Mercenary units"}],
        "specialRules": [
            "Arrow Storm: archers have three Arrow tokens and spend one to shoot (closing shots included); once they're "
            "gone they can't shoot at long range, but still support in combat.",
            "Point-Blank Range: Morale saves are no better than 5+ against longbowmen shooting from 6\" or less.",
            "Dismiss the Horses!: a foot unit joined by a commander adds +1 to its break test from hand-to-hand combat; if "
            "it's broken or shattered, roll for the commander (slain on a 1, captured on 2-4).",
            "Mercenaries: a shaken mercenary unit that fails to rally stays shaken and leaves by its own table edge.",
            "Artillery misfires on a blunder, and a gun is abandoned when the enemy comes within 12\" (6\" behind "
            "barricades or stakes) with no friendly unit within 6\".",
            "Treachery, Feud, Capture and Escape: optional rules for scenarios and campaigns (pages 43-44).",
        ],
    }


SUPPLEMENT_JSON = {
    "id": "the-wars-of-the-roses",
    "ruleset": "hail-caesar",
    "name": "The Wars of the Roses",
    "blurb": "Hail Caesar supplement covering the Wars of the Roses, 1455-1487: the houses of Lancaster and York fight for the English crown.",
    "year": 1455,
    "link": {
        "label": "The Wars of the Roses at Warlord Games",
        "url": "https://store.warlordgames.com/products/the-wars-of-the-roses-hail-caesar-supplement-with-richard-iii-king-of-england-special-miniature",
    },
}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    nation = build()
    write(OUT / f"{nation['id']}.json", nation)
