"""Writes the Blood in the Sands (Napoleon's campaign in Egypt, 1798-1801) army lists as nation JSON.

Blood in the Sands is Tim Richardson's (The Napoleonic Wargamer's) unofficial, fan-made supplement for Black
Powder. Its Army Selectors (pp. 119-140) give four lists, each a table of stats and points and a set of
brigade boxes: the French Army of the Orient, the Mamelukes' Army of the Beys, the Ottoman Army of the Sublime
Porte, and Abercromby's British expedition of 1801. The famous generals and their costs come from the army
chapters (pp. 34-90).

Where a brigade box and the stat table give a unit different points, the box's price is used, since that's
where it's bought; each list's notes say where they differ.

Run from the repository root:  python3 scripts/lists/blood_in_the_sands.py
"""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/data/supplements/blood-in-the-sands/nations"

ATTRIBUTION = {"author": "Tim Richardson (The Napoleonic Wargamer)"}

PER_1000 = (
    "Maximums and minimums are per every 1,000 points unless otherwise stated. The builder applies them as "
    "written, which is right for armies up to 1,000 points; scale them up yourself for larger armies."
)


# ─── Building blocks ────────────────────────────────────────────────────────────────────────────────


def unit(uid, name, category, kind, armament, h2h, sh, mor, sta, special=(), cost=None):
    u = {"id": uid, "name": name, "category": category, "type": kind, "armament": armament}
    if h2h is not None:
        u["handToHand"] = str(h2h)
    if sh is not None:
        u["shooting"] = str(sh)
    u["morale"] = str(mor)
    u["stamina"] = str(sta)
    if special:
        u["special"] = list(special)
    if cost is not None:
        u["cost"] = cost
    return u


def commander(uid, name, ratings, special=(), famous=()):
    """A general bought at a Staff Rating: ratings is {rating: cost} or {rating: (cost, note)}; famous are
    named generals offered as his Staff Rating, (name, rating, cost, rules)"""
    variants = []
    for rating, cost in ratings.items():
        note = ""
        if isinstance(cost, tuple):
            cost, note = cost
        variants.append({"label": f"Staff rating {rating}{f' ({note})' if note else ''}", "cost": cost, "staffRating": rating})
    for gname, rating, cost, rules in famous:
        variants.append({
            "label": f"{gname} (Staff rating {rating})",
            "cost": cost,
            "staffRating": rating,
            "famous": True,
            "name": gname,
            "special": list(rules),
        })
    u = {"id": uid, "name": name, "category": "Command", "type": "Command", "armament": "-", "variants": variants}
    if special:
        u["special"] = list(special)
    return u


def named(uid, gname, rating, cost, rules):
    """A famous general who leads the army"""
    return {
        "id": uid,
        "name": gname,
        "category": "Command",
        "type": "Named Commander",
        "armament": "-",
        "special": list(rules),
        # His own rating, so the builder knows him for the same man as a brigade commander's famous choice of him
        "staffRating": rating,
        "variants": [{"label": f"Staff rating {rating}", "cost": cost, "staffRating": rating, "famous": True}],
    }


def slot(label, unit_ids, lo, hi, **extra):
    return {"label": label, "unitIds": list(unit_ids), "min": lo, "max": hi, **extra}


def regiments(label, regiment_label, lo, hi, sub_slots, **extra):
    """A slot of regiments, e.g. 0-3 Line regiments of 1-3 battalions"""
    return {
        "label": label,
        "unitIds": [],
        "min": 0,
        "max": 0,
        "regiment": {"label": regiment_label, "min": lo, "max": hi, "slots": sub_slots, **extra},
    }


def option(oid, label, applies, cost=None, **extra):
    o = {"id": oid, "label": label}
    if cost is not None:
        o["cost"] = cost
    o["appliesTo"] = list(applies)
    o.update(extra)
    return o


def large(applies, cost=8):
    return option("large", "Large", applies, cost, group="size", size="large")


def small(applies, cost=-8):
    return option("small", "Small", applies, cost, group="size", size="small")


def veteran(applies, cost=8, large_cost=None, **extra):
    o = option("veteran", "Veteran", applies, cost, addSpecial=["Reliable", "Elite 5+"], **extra)
    if large_cost is not None:
        o["sizeCost"] = {"large": large_cost}
    return o


def tough(applies, cost=5, large_cost=8, **extra):
    o = option("tough-fighters", "Tough Fighters", applies, cost, addSpecial=["Tough Fighter"], **extra)
    if large_cost is not None:
        o["sizeCost"] = {"large": large_cost}
    return o


def wavering(applies, cost=-8, **extra):
    return option("wavering", "Wavering", applies, cost, addSpecial=["Wavering"], **extra)


def freshly(applies, cost=-5, **extra):
    return option("freshly-raised", "Freshly Raised", applies, cost, addSpecial=["Freshly Raised"], **extra)


def brigade(bid, name, lo, hi, cmd, slots, **extra):
    b = {"id": bid, "name": name, "min": lo, "max": hi}
    if cmd:
        b["commanderUnitId"] = cmd
    b["slots"] = slots
    b.update(extra)
    return b


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(OUT.parents[4])}")


# ─── The French: the Army of the Orient (pp. 119-121) ─────────────────────────────────────────────

FRENCH_INFANTRY_RULES = ["Pas de Charge", "Must Form Square (1801 only)", "Column of Companies", "Closed Column", "Mixed Formation"]
BATON = "A Marshal's baton in every knapsack"

KLEBER = ("Jean-Baptiste Kléber", 8, 75, [
    "Adds 2 dice to any combat he's in; Decisive",
    "The Tower of Strength: +1 combat resolution in any combat he joins",
    "Steady Under Fire: his infantry brigade may re-roll its first failed Break Test, if he's within 12\" of the unit testing (doesn't stack with Steady)",
])
DESAIX = ("Louis Desaix", 9, 85, [
    "Adds 2 dice to any combat he's in; Decisive and Aggressive",
    "The Just Sultan: infantry within 18\" of him may be given a Rally order even when Disordered (they stay Disordered)",
    "Calculated Counter-Stroke: if an enemy charges French infantry within 18\" of him and doesn't break them in the first round, the French in that combat re-roll failed hits in the next round (not in built-up areas)",
    "Uncanny Arrival: +2 to the command roll to bring his brigade on from reserve",
])
DUMAS = ("Thomas-Alexandre Dumas", 8, 35, [
    "Staff Rating 9 when ordering cavalry; adds 3 dice to any combat he's in; Aggressive and Decisive",
    "Horsemanship and Heroism: a cavalry unit he joins in hand-to-hand is Tough Fighters",
    "Outspoken Republican: on a blunder within 36\", he joins the nearest unit he was ordering, and it and the others ordered make three moves at the nearest visible enemy, charging if they can (if they can't, three moves back, Disordered)",
])
NAPOLEON = ("Napoleon Bonaparte", 9, 100, [
    "Adds 2 dice to any combat he's in; Aggressive and Decisive",
    "\"Forty centuries look down upon you\": once a game, at the start of a French Command phase, French units within 12\" that can see him are Inspired until the next French turn: Elite 5+ (or +2 to their Elite roll), must re-roll failed Morale saves, and +2 combat resolution",
    "Le Petit Caporal: if he's within 12\" of a battery and hasn't used his re-roll or his address that turn, he joins it and it gets +1 to hit (one battery a turn, not siege artillery)",
    "Mirage of Glory: on his re-roll, a double 1 gives three free moves to those ordered and, if you like, another brigade of up to 4 units not yet ordered; a double 6 isn't a blunder, but each unit ordered takes a casualty with no save and is Disordered",
])


def army_of_the_orient():
    p = "bsf-"
    infantry = [p + "ligne", p + "legere", p + "maltese"]
    light_cav = [p + "hussar", p + "chasseur", p + "guides", p + "dromedary"]
    batons = {7: 0, 8: 25, 9: 50}
    units = [
        commander(p + "div-cmd", "Divisional Commander", batons,
                  [f"Can take '{BATON}' (+10 points): pick it with the Staff Rating"]),
        commander(p + "inf-cmd", "Infantry Brigade Commander", batons,
                  [f"Can take '{BATON}' (+10 points): pick it with the Staff Rating"], famous=[KLEBER, DESAIX]),
        commander(p + "cav-cmd", "Cavalry Brigade Commander", batons,
                  [f"Can take '{BATON}' (+10 points): pick it with the Staff Rating"], famous=[DUMAS]),
        named(p + "cmd-napoleon", *NAPOLEON),
        named(p + "cmd-kleber", *KLEBER),
        named(p + "cmd-desaix", *DESAIX),
        named(p + "cmd-dumas", *DUMAS),
        unit(p + "ligne", "Ligne", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             FRENCH_INFANTRY_RULES, 38),
        unit(p + "legere", "Légère", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Pas de Charge", "Sharpshooter", "Skirmish", "Must Form Square (1801 only)", "Column of Companies",
              "Closed Column", "Light Infantry Mixed Formation"], 41),
        unit(p + "maltese", "Maltese Legion", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Unreliable"], 35),
        unit(p + "hussar", "Hussars", "Cavalry", "Regular Cavalry", "Sabre", 6, None, 4, 3, ["Marauder"], 41),
        unit(p + "chasseur", "Chasseurs à Cheval", "Cavalry", "Regular Cavalry", "Sabre", 6, None, 4, 3, ["Marauder"], 41),
        unit(p + "guides", "Guides", "Cavalry", "Regular Cavalry", "Sabre", 5, None, 3, 3, ["Small", "Elite 5+"], 40),
        unit(p + "dromedary", "Dromedary Regiment (Camels)", "Cavalry", "Regular Cavalry", "Sabre", 4, 1, 4, 2,
             ["Small", "Marauder", "Mounted Infantry: dismounted they're Regular Infantry skirmishers with Smoothbore Muskets, 3/2/4+/2"], 36),
        unit(p + "dragoon", "Dragoons", "Cavalry", "Regular Cavalry", "Sabre", 7, None, 4, 3, ["Heavy Cavalry D1"], 44),
        unit(p + "foot-arty", "Line Foot Artillery", "Artillery", "Smoothbore Artillery", "Smoothbore Cannon", 2, "3-2-1", 4, 2,
             ["Howitzers"], 30),
        unit(p + "horse-arty", "Line Horse Artillery", "Artillery", "Smoothbore Artillery", "Smoothbore Cannon", 1, "3-2-1", 4, 1,
             ["Marauder", "Howitzers"], 30),
    ]
    # A baton is +10 on any Staff Rating: offered with each rating, as France 1815's lists offer it
    for u in units[:3]:
        u["variants"][len(batons):len(batons)] = [
            {"label": f"Staff rating {r}, Marshal's baton", "cost": c + 10, "staffRating": r} for r, c in batons.items()
        ]

    infantry_options = [
        veteran(infantry, large_cost=None),
        tough(infantry, large_cost=None),
        small(infantry),
        wavering(infantry, -6),
    ]
    cavalry_options = lambda ids, with_small: [veteran(ids), tough(ids, large_cost=None)] + ([small(ids)] if with_small else [])

    brigades = [
        brigade(p + "infantry-brigade", "Infantry Brigade", 1, 20, p + "inf-cmd", [
            regiments("Line Infantry Regiments (0-3)", "Line Infantry Regiment", 0, 3,
                      [slot("Ligne battalions (1-3)", [p + "ligne"], 1, 3)]),
            regiments("Légère Infantry Regiment (0-1)", "Légère Infantry Regiment", 0, 1,
                      [slot("Légère battalions (1-3)", [p + "legere"], 1, 3)]),
            regiments("Maltese Legion (0-1, 1 in the army)", "Maltese Legion", 0, 1,
                      [slot("Maltese battalions (1-2)", [p + "maltese"], 1, 2)], armyMax=1),
            slot("Foot Artillery Battery", [p + "foot-arty"], 0, 1),
        ], maxRegimentsTotal={"slotIndices": [0, 1, 2], "min": 1, "max": 3}, options=infantry_options,
            note="1 to 3 infantry regiments: up to 3 Line, 1 Légère and 1 Maltese Legion (one in the army), each of 1 to 3 battalions (the Maltese 1 or 2)."),
        brigade(p + "light-cavalry-brigade", "Light Cavalry Brigade", 0, 1, p + "cav-cmd", [
            slot("Light cavalry regiments (1-2)", light_cav, 1, 2,
                 unitLimits=[{"unitId": u, "max": 1} for u in light_cav]),
            slot("Horse Artillery Battery", [p + "horse-arty"], 0, 1),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade"], "min": 3},
            options=cavalry_options(light_cav, False),
            note="Only with 3 or more infantry brigades. 1 or 2 regiments, no more than one of each: Hussars, Chasseurs à Cheval, Guides, the Dromedary Regiment."),
        brigade(p + "medium-cavalry-brigade", "Medium Cavalry Brigade", 0, 1, p + "cav-cmd", [
            slot("Dragoon regiments (1-2)", [p + "dragoon"], 1, 2),
            slot("Hussar regiment (if none in the Light Cavalry Brigade)", [p + "hussar"], 0, 1),
            slot("Horse Artillery Battery", [p + "horse-arty"], 0, 1),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade"], "min": 3},
            maxBattalions={"max": 2, "countSlotIndices": [0, 1], "noun": "regiments"},
            options=cavalry_options([p + "dragoon", p + "hussar"], True),
            note="Only with 3 or more infantry brigades. 1 or 2 regiments: 1 or 2 Dragoons, and a Hussar regiment if the Light Cavalry Brigade has none."),
    ]
    return {
        "id": "army-of-the-orient",
        "name": "The Army of the Orient",
        "blurb": "Bonaparte's veteran demi-brigades in Egypt and Syria, 1798-1801: Ligne and Légère infantry in their great squares, dragoons, hussars and the camel-mounted Dromedary Regiment.",
        "flagFile": "/flags/france.svg",
        "attribution": ATTRIBUTION,
        "units": units,
        "brigades": brigades,
        "armyUnitCaps": [{"unitIds": [p + "hussar"], "max": 1, "label": "Hussars (one regiment in the army)"}],
        "upgradesModelled": True,
        "notes": [
            PER_1000,
            "Combined Grenadiers: at deployment every battalion of a demi-brigade may detach its grenadier company, making a Tiny (1 battalion), Small (2) or standard (3+) unit of Grenadiers (Reliable, Elite 5+); the battalions lose a Hand-to-Hand die and become Unreliable. They're formed on the table, not bought, so aren't built here.",
            "The stat table prices Foot Artillery at 27 points; the brigade box adds a battery for 30, which the builder uses.",
            "Chasseurs à Cheval have no stat line; the builder gives them the Hussars' (they cost the same, 41 points).",
            "The book has no limit on infantry brigades, so the builder allows any number; the cavalry brigades each need three of them.",
            "Named generals cost what the book adds for them (Napoleon +100, Desaix +85, Kléber +75, Dumas +35), since a Staff Rating 7 commander is free.",
        ],
        "specialRules": [
            f"{BATON}: roll each of a commander's personal qualities (Black Powder 1st ed. p. 94): 1 Low, 2-4 Normal, 5-6 High. In 2nd edition, roll one die for him: 1 Low initiative (−1 Command Rating more than 36\" from the C-in-C), 5-6 High (re-roll one order once a game without the C-in-C; +1 Command Rating more if it's a Follow Me).",
            "Pas de Charge: French infantry in Attack Column are Reliable, and a commander adds +1 to his Staff Rating ordering them in Attack Column (on top of the +1 for a column).",
            "French infantry: Attack Column, Line, Closed Column and Column of Companies (Clash of Eagles pp. 98, 108), Mixed Formation; Légère also Skirmish and Light Infantry Mixed Formation. Must Form Square only applies in 1801.",
            "May form Brigade Square (Black Powder p. 91), in place of l'ordre mixte.",
            "Mounted Infantry (the Dromedary Regiment): mounting or dismounting is an order. A unit may fire the turn it dismounts at −1 to hit. Dismounted, they're infantry skirmishers (3/2/4+/2, Smoothbore Musket), may flee from a charge like horse artillery, and can't counter-charge.",
            "Both artillery types include howitzers (Black Powder pp. 92-93).",
        ],
    }


# ─── The Mamelukes: the Army of the Beys (pp. 122-125) ────────────────────────────────────────────

MURAD = ("Murad Bey", 8, 65, [
    "Staff Rating 9 when ordering cavalry; adds 3 dice to any combat he's in; Aggressive and Decisive",
    "Swift as the Desert Wind: one brigade of (unarmoured) Mamelukes may outflank, arriving from turn 2 on a hidden die's side, and may not charge the turn it arrives. As C-in-C, his command bands are doubled, so he re-rolls up to 48\" without penalty",
    "Commander of the Hajj: as C-in-C, every Fellaheen unit may re-roll its Freshly Raised roll, keeping the second",
])
MAMELUKE_CAV_RULES = ["Individual Fighters", "Ferocious Charge", "Fanatics"]
AZAB_CAV_RULES = ["Marauder", "Individual Fighters", "May not charge formed enemy"]
# The Beys' auxiliary infantry: Azabs, Bashi-bazouks and Derbents
AUXILIARIES = ["May not form square", "Skirmish in terrain they couldn't otherwise enter"]


def army_of_the_beys():
    p = "bsm-"
    bey = {6: 0, 7: 25, 8: (50, "max 1 in the army")}
    units = [
        commander(p + "div-cmd", "Divisional Commander", {6: 0, 7: 25, 8: 50}),
        named(p + "cmd-murad", *MURAD),
        commander(p + "cav-cmd", "Cavalry Commander (Bey)", bey, famous=[MURAD]),
        commander(p + "jan-cmd", "Cairo Janissary Commander (Bey)", {6: 0, 7: 25}),
        commander(p + "irr-cmd", "Irregular Infantry Commander (Bey)", {6: 0}),
        commander(p + "arty-cmd", "Field Artillery Commander (Bey)", {6: 0, 7: (25, "1 in the army")}),
        unit(p + "cairo-janissary", "Cairo Janissaries", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Janissary", "Cannot Form Square", "Column of Companies", "Fieldworks"], 38),
        unit(p + "fellaheen", "Fellaheen", "Infantry", "Warband", "Improvised Weapons", 5, 1, 5, 4,
             ["Large", "Freshly Raised", "Fanatic", "Improvised Weapons", "Cannot Form Square", "Column of Companies", "Fieldworks"], 24),
        unit(p + "azab", "Azabs", "Infantry", "Warband Infantry", "Swords and Shield", 6, None, 4, 3,
             ["Tough Fighter", "Fanatic", *AUXILIARIES], 32),
        unit(p + "bashi-bazouk", "Bashi-bazouks", "Infantry", "Regular Infantry", "Festooned", 6, 3, 4, 3,
             ["Skirmisher", "Tough Fighter", "Sharpshooter", "Festooned", *AUXILIARIES], 40),
        unit(p + "derbent", "Derbents", "Infantry", "Regular Infantry", "Musket and Sword", 6, 3, 4, 3,
             ["Mixed Skirmish Formation", *AUXILIARIES], 28),
        unit(p + "mameluke", "Mamelukes", "Cavalry", "Regular Cavalry", "Sword and Pistols", 6, None, 5, 3,
             ["Marauder", *MAMELUKE_CAV_RULES], 36),
        unit(p + "armoured-mameluke", "Armoured Mamelukes", "Cavalry", "Regular Cavalry", "Sword and Pistols", 6, None, 4, 3,
             ["Marauder", "Heavy Cavalry D1", *MAMELUKE_CAV_RULES], 36),
        unit(p + "azab-horse", "Azab Cavalry", "Cavalry", "Regular Cavalry", "Sword and Pistols", 5, 1, 5, 3, AZAB_CAV_RULES, 32),
        unit(p + "light-guns", "Light Gun Battery", "Artillery", "Smoothbore Artillery", "Cannon", 1, "3-2-1", 4, 1,
             ["Marauder", "Horse Artillery", "Poor Powder", "Crossfire", "Fieldworks"], 27),
        unit(p + "field-split", "Field Battery (split)", "Artillery", "Smoothbore Artillery", "Heavy Cannon", 1, "3-2-1", 4, 2,
             ["Poor Powder", "Crossfire", "Fieldworks"], 30),
        unit(p + "field-full", "Field Battery (full)", "Artillery", "Smoothbore Artillery", "Heavy Cannon", 1, "4-3-2", 4, 3,
             ["Large Battery", "Poor Powder", "Crossfire", "Fieldworks"], 38),
    ]
    cav = [p + "mameluke", p + "azab-horse"]
    irregulars = [p + "derbent", p + "azab"]
    brigades = [
        brigade(p + "light-cavalry-brigade", "Light Cavalry Brigade", 1, 4, p + "cav-cmd", [
            slot("Mamelukes (1-6) or Azab cavalry (1-4)", cav, 1, 6, singleUnitType=True,
                 unitLimits=[{"unitId": p + "azab-horse", "max": 4}]),
            slot("Light Gun Battery", [p + "light-guns"], 0, 1),
        ], options=[
            tough(cav, limit={"share": {"fraction": 0.5}}),
            large(cav),
            small(cav),
            wavering(cav),
            option("camels", "Camels", [p + "azab-horse"], cost=4, sizeCost={"large": 7}, addSpecial=["Camels"],
                   statBonus={"shooting": 1}, limit={"share": {"fraction": 0.5}}),
        ], note="1 to 6 Mamelukes, or 1 to 4 Azab cavalry. Brigades of Mamelukes must outnumber those without."),
        brigade(p + "medium-cavalry-brigade", "Medium Cavalry Brigade", 0, 1, p + "cav-cmd", [
            slot("Armoured Mamelukes (1-4)", [p + "armoured-mameluke"], 1, 4),
        ], options=[
            veteran([p + "armoured-mameluke"], large_cost=11, limit={"max": 1}),
            large([p + "armoured-mameluke"]),
            small([p + "armoured-mameluke"]),
            wavering([p + "armoured-mameluke"]),
        ]),
        brigade(p + "janissary-brigade", "Cairo Janissary Brigade", 0, 2, p + "jan-cmd", [
            regiments("Ortas of Cairo Janissaries (1-2)", "Cairo Janissary orta", 1, 2,
                      [slot("Cairo Janissaries (2 units)", [p + "cairo-janissary"], 2, 2)]),
            slot("Bashi-bazouks", [p + "bashi-bazouk"], 0, 1),
        ], options=[
            large([p + "cairo-janissary"]),
            small([p + "cairo-janissary", p + "bashi-bazouk"]),
            wavering([p + "cairo-janissary", p + "bashi-bazouk"]),
            freshly([p + "cairo-janissary", p + "bashi-bazouk"]),
        ], note="1 or 2 ortas, each of 2 units of Cairo Janissaries, and up to 1 unit of Bashi-bazouks."),
        brigade(p + "irregular-brigade", "Irregular Infantry Brigade", 0, 2, p + "irr-cmd", [
            slot("Derbents (0-4)", [p + "derbent"], 0, 4),
            slot("Azabs (0-4)", [p + "azab"], 0, 4),
        ], maxBattalions={"min": 1, "max": 8, "noun": "units"}, options=[
            veteran(irregulars, large_cost=11),
            large(irregulars),
            tough([p + "derbent"]),
            small(irregulars),
            wavering(irregulars),
            freshly(irregulars),
        ], note="Up to 4 Derbents and up to 4 Azabs. Greek sailors can be fielded as Veteran Derbents."),
        brigade(p + "fellaheen-brigade", "Fellaheen Brigade", 0, 3, p + "irr-cmd", [
            slot("Fellaheen (1-6)", [p + "fellaheen"], 1, 6),
        ]),
        brigade(p + "artillery-brigade", "Field Artillery Brigade", 0, 2, p + "arty-cmd", [
            slot("Field Battery (full)", [p + "field-full"], 0, 1),
            slot("Field Batteries (split)", [p + "field-split"], 0, 2),
        ], maxBattalions={"min": 1, "max": 2, "noun": "batteries"},
            maxRatio={"brigadeTypeIds": [p + "light-cavalry-brigade", p + "medium-cavalry-brigade"], "ratio": 1},
            note="1 or 2 batteries: up to 1 full and up to 2 split. No more Field Artillery Brigades than Mameluke brigades; only one Field Artillery Commander may be Staff Rating 7."),
    ]
    return {
        "id": "army-of-the-beys",
        "name": "The Army of the Beys",
        "blurb": "Murad and Ibrahim Bey's Mamelukes of Egypt, 1798-1799: a host of splendid horsemen with Cairo Janissaries, Albanian bashi-bazouks, derbents, fellaheen and entrenched guns.",
        "flagFile": "/flags/ottoman-empire.svg",
        "attribution": ATTRIBUTION,
        "units": units,
        "brigades": brigades,
        # A Bey at Staff Rating 8 "(max 1 in army)": the cavalry Beys, the only ones offered it, not the
        # Divisional Commander, whose 8 has no such limit; and "only 1 Field Artillery Commander can be SR:7"
        "commanderRatingLimits": [
            {"rating": 8, "max": 1, "unitIds": [p + "cav-cmd"], "label": "Beys"},
            {"rating": 7, "max": 1, "unitIds": [p + "arty-cmd"], "label": "Field Artillery Commanders"},
        ],
        # "At least half the units in the army (rounded up) must be Mamelukes", armoured or not
        "armyUnitCaps": [{
            "unitIds": [p + "mameluke", p + "armoured-mameluke"],
            "label": "Mamelukes",
            "minShare": {"of": [u["id"] for u in units if u["category"] != "Command"], "fraction": 0.5, "ofLabel": "units"},
        }],
        "upgradesModelled": True,
        "notes": [
            PER_1000,
            "At least half the army's units, rounding up, must be Mamelukes (armoured or not). Light Cavalry Brigades of Mamelukes must also outnumber those of Azabs; the builder doesn't check that.",
            "Only one Bey may be Staff Rating 8 (Murad Bey, a famous general, aside) and only one Field Artillery Commander Staff Rating 7. The Divisional Commander's Staff Rating 8 isn't limited.",
            "The brigade boxes and the stat table disagree on some points; the builder uses the boxes: Derbents 28 (table 42), Azab cavalry 32 (table 38) and Camelry +4 (table 39), Armoured Mamelukes 36 (table 42).",
            "Murad Bey costs what the book adds for him (+65 points), since a Staff Rating 6 commander is free.",
        ],
        "specialRules": [
            "Victory or martyrdom: Mameluke units with a commander attached never take Break Tests from closing or artillery fire, and can't be Disordered by closing fire.",
            "Crazy Heads: on a blunder (double 6), the commander and his brigade's cavalry that haven't moved act as a 6 on the Blunder Table, and its infantry stay put, Disordered. A commander gets +1 Command Rating to order cavalry to charge.",
            "Static commander: in a scenario that picks the defender at random, this army always defends. Once deployed, the C-in-C may not move, but he ignores distance penalties to 24\" (not 12\") for a commander who can see him.",
            "Fieldworks: infantry may start the game in fieldworks, and artillery deployed in them is Immobile. They count as hard cover (+2 to saves against shots crossing their front), but a voluntary order to leave them is at −1. As defender, at least half the infantry must start entrenched.",
            "Janissary: Elite 5+ (unless the unit has another Elite), Baktasi, Tough Fighter, but Unreliable.",
            "Festooned: count as having muskets and rifles to shoot and pistols and swords in hand-to-hand, and are never unarmed.",
            "Improvised Weapons: −1 to hit shooting and in hand-to-hand; shooting counts as smoothbore muskets.",
            "Individual Fighters: they get no +1 for charging cavalry that charged or counter-charged them, but cavalry following up in a pursuit get no +1 against them either.",
            "Camels: enemy cavalry not on camels get no charge bonus against them.",
            "May not charge formed enemy: Azab cavalry may not charge formed, unshaken enemy in the front (see Clash of Eagles' Cossack rules).",
            "Mameluke artillery: Poor Powder (−1 to hit, stacking with long range), Crossfire (fire from outside a target's 90° front arc counts as enfilading) and Fieldworks.",
        ],
    }


# ─── The Ottomans: the Army of the Sublime Porte (pp. 126-134) ────────────────────────────────────

SEID_MUSTAFA = ("Seid Mustafa Bey", 8, 75, [
    "Adds 2 dice to any combat he's in; Defensive",
    "Hold the Line: units within 12\" of him in fortifications or defended positions may re-roll either or both dice of their first Morale test; at least half the army (two thirds as defender) must start in fieldworks",
    "Rigid Command: he may only use his re-roll on units in prepared defences",
    "At the Bey's Pleasure: he may never give Follow Me orders and moves at most 24\" a turn, but commanders count as 12\" closer to him for his re-roll",
])
MEHMET_ALI = ("Mohammed Ali Pasha", 8, 75, [
    "Adds 1 die to any combat he's in; Defensive and Decisive",
    "The Pasha's Eye: he may use his re-roll on an order that passed, keeping the second roll",
    "Men of Many Nations: if his re-roll orders two or more types of unit (not Mamelukes or Janissaries), they're Reliable for it",
    "By the Pasha's Command: once a game, at the start of the Command phase, Derbents that can see him may make an initiative move, even when Disordered, and may still be ordered as usual",
])
JANISSARY_RULES = ["Janissary", "Cannot Form Square", "Column of Companies", "Fieldworks"]
BASHI_RULES = ["Mixed Rifle Formation", "Tough Fighter", "Sharpshooter", "Festooned"]
REYAS_RULES = ["Small", "Skirmisher", "Sharpshooter", "Mixed Rifle Formation", "Jezails count as rifles"]
SIPAHI_RULES = ["Individual Fighters", "Ferocious Charge", "Lance"]


def army_of_the_sublime_porte():
    p = "bso-"
    sr = {6: 0, 7: 25, 8: (50, "max 1 in the army")}
    div = commander(p + "div-cmd", "Divisional Commander", {6: 0, 7: 25, 8: 50},
                    ["The Sultan (+25 points): all commanders get +1 to their C-in-C re-rolls, and Solaks and Guard Cavalry may be taken"])
    div["variants"] += [
        {"label": f"Staff rating {r}, the Sultan", "cost": c + 25, "staffRating": r, "tags": ["sultan"]}
        for r, c in ((6, 0), (7, 25), (8, 50))
    ]
    units = [
        div,
        named(p + "cmd-seid-mustafa", *SEID_MUSTAFA),
        named(p + "cmd-mehmet-ali", *MEHMET_ALI),
        commander(p + "aga", "Janissary Odjak Commander (Aga)", sr),
        commander(p + "binbasi", "Nizâm-ı Cedîd Commander (Binbaşı)", {6: 0, 7: 25}),
        commander(p + "sekbanbasi", "Sekban Commander (Sekbanbaşı)", sr),
        commander(p + "pasha", "Turkish Guard Commander (Pasha)", sr),
        commander(p + "bey", "Cavalry Commander (Bey)", {6: 0, 7: 25}),
        commander(p + "militia-bey", "Irregular Infantry Commander (Bey)", {6: 0}),
        commander(p + "arty-binbasi", "Artillery Commander (Binbaşı)", {6: 0, 7: 25}),
        unit(p + "kazan", "Kazan", "Support", "Brigade Upgrade", "-", None, None, "-", "-",
             ["Placed with the brigade commander. Once, a unit of his that fails a Morale test (6 or less) may count it as 7+; on 4 or less it must"], 25),
        unit(p + "benluk", "Janissaries (Benluk)", "Infantry", "Regular Infantry", "Smoothbore Musket and Sword", 6, 3, 4, 3,
             JANISSARY_RULES, 42),
        unit(p + "solak", "Janissaries (Solak)", "Infantry", "Regular Infantry", "Smoothbore Musket and Sword", 6, 3, 4, 3,
             ["Janissary", "Elite 4+", "Cannot Form Square", "Column of Companies", "Fieldworks"], 44),
        unit(p + "djemaat", "Janissaries (Djemaat)", "Infantry", "Regular Infantry", "Smoothbore Musket and Sword", 5, 2, 4, 3,
             JANISSARY_RULES, 36),
        unit(p + "coroudjis", "Janissaries (Coroudjis)", "Infantry", "Regular Infantry", "Smoothbore Musket and Sword", 5, 2, 4, 3,
             ["Janissary", "Skirmish", "Cannot Form Square", "Column of Companies", "Fieldworks"], 40),
        unit(p + "oglan", "Janissaries (Oglans)", "Infantry", "Regular Infantry", "Smoothbore Musket and Sword", 5, 2, 5, 3,
             ["Baktasi", "Elite 6+", "Cannot Form Square", "Column of Companies", "Fieldworks"], 34),
        unit(p + "nizam", "Nizâm-ı Cedîd", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["New Army", "Must Form Square", "Column of Companies", "Lacking Initiative", "Fieldworks"], 36),
        unit(p + "bashi-bazouk", "Bashi-bazouks", "Infantry", "Regular Infantry", "Festooned", 5, 2, 4, 3,
             BASHI_RULES, 42),
        unit(p + "bashi-bazouk-jan", "Bashi-bazouks", "Infantry", "Regular Infantry", "Festooned", 5, 2, 4, 3,
             BASHI_RULES, 44),
        unit(p + "reyas", "Reyas", "Infantry", "Regular Infantry", "Jezail and Sword", 4, 2, 4, 3, REYAS_RULES, 22),
        unit(p + "reyas-sekban", "Reyas", "Infantry", "Regular Infantry", "Jezail and Sword", 4, 2, 4, 3, REYAS_RULES, 18),
        unit(p + "azab", "Azabs", "Infantry", "Warband Infantry", "Sword and Shield", 6, None, 4, 3, ["Tough Fighter", "Fanatic"], 32),
        unit(p + "derbent", "Derbents", "Infantry", "Regular Infantry", "Muskets and Sword", 6, 3, 4, 3, ["Mixed Skirmish Formation"], 42),
        unit(p + "fellaheen", "Fellaheen", "Infantry", "Warband Infantry", "Improvised Weapons", 5, 1, 5, 4,
             ["Large", "Freshly Raised", "Fanatic", "Improvised Weapons"], 24),
        unit(p + "cairo-janissary", "Cairo Janissaries", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             JANISSARY_RULES, 38),
        unit(p + "guard-cavalry", "Guard Cavalry", "Cavalry", "Regular Cavalry", "Lance, Sword and Pistol or Bow", 8, 1, 3, 3,
             ["Elite 4+", *SIPAHI_RULES], 54),
        unit(p + "sipahi", "Sipahi", "Cavalry", "Regular Cavalry", "Lance, Sword, Pistols or Bow", 5, 1, 4, 3, SIPAHI_RULES, 38),
        unit(p + "sipahi-large", "Large Sipahi", "Cavalry", "Regular Cavalry", "Lance, Sword, Pistols or Bow", 7, 1, 4, 4,
             [*SIPAHI_RULES, "Large"], 42),
        unit(p + "istanbul-sipahi", "Istanbul Sipahi", "Cavalry", "Regular Cavalry", "Lance, Sword, Pistols or Bow", 6, 1, 4, 3,
             ["Ferocious Charge", "Lance"], 44),
        unit(p + "istanbul-sipahi-large", "Large Istanbul Sipahi", "Cavalry", "Regular Cavalry", "Lance, Sword, Pistols or Bow", 8, 1, 4, 4,
             ["Ferocious Charge", "Lance", "Large"], 48),
        unit(p + "deli", "Deli", "Cavalry", "Irregular Cavalry", "Lance, Sword, Pistols or Bow", 6, None, 4, 3,
             ["Individual Fighters", "Ferocious Charge", "Marauder", "Lance"], 34),
        unit(p + "arab-horse", "Arab Cavalry", "Cavalry", "Irregular Cavalry", "Sword, Pistols", 5, 1, 5, 3,
             ["Marauder", "Individual Fighters", "May not charge formed enemy"], 30),
        unit(p + "arab-camel", "Arab Camelry", "Cavalry", "Irregular Cavalry", "Muskets and Sword", 6, 3, 4, 3,
             ["Marauder", "Individual Fighters", "Camels", "May not charge formed enemy"], 36),
        unit(p + "yorouk", "Yorouks", "Cavalry", "Irregular Cavalry", "Sword, Pistols", 5, 1, 5, 3,
             ["Marauder", "Individual Fighters", "May not charge formed enemy"], 28),
        unit(p + "mounted-bashi-bazouk", "Mounted Bashi-bazouks (as Yorouks)", "Cavalry", "Irregular Cavalry", "Sword, Pistols", 5, 1, 5, 3,
             ["Marauder", "Individual Fighters", "May not charge formed enemy"], 28),
        unit(p + "mameluke", "Mamelukes", "Cavalry", "Regular Cavalry", "Sword and Pistols", 6, None, 5, 3,
             ["Individual Fighters", "Marauder"], 36),
        unit(p + "armoured-mameluke", "Armoured Mamelukes", "Cavalry", "Irregular Cavalry", "Sword and Pistol", 5, 1, 4, 3,
             ["Individual Fighters", "Ferocious Charge", "Heavy Cavalry D1"], 40),
        unit(p + "light-guns", "Light Gun Battery", "Artillery", "Smoothbore Artillery", "Cannon", 1, "3-2-1", 4, 1,
             ["Marauder", "Horse Artillery"], 27),
        unit(p + "div-light-guns", "Light Gun Battery", "Artillery", "Smoothbore Artillery", "Cannon", 1, "3-2-1", 4, 1,
             ["Marauder", "Horse Artillery"], 20),
        unit(p + "light-mortar", "Light Mortar Battery", "Artillery", "Smoothbore Mortar", "Field Mortar", 1, "3-3-3", 4, 2,
             ["Curtain Barrage", "Large Battery", "Immobile", "Poor Powder", "Crossfire", "Fieldworks"], 20),
        unit(p + "field-full", "Field Battery (full)", "Artillery", "Smoothbore Artillery", "Heavy Cannon", 1, "4-3-2", 4, 3,
             ["Large Battery", "Poor Powder", "Crossfire", "Fieldworks"], 42),
        unit(p + "medium-mortar", "Medium Mortar Battery", "Artillery", "Smoothbore Mortar", "Field Mortar", 1, "4-4-4", 4, 3,
             ["Curtain Barrage", "Large Battery", "Immobile", "Poor Powder", "Crossfire", "Fieldworks"], 42),
        unit(p + "position", "Position Battery", "Artillery", "Smoothbore Artillery", "Enormous Cannon", 2, "6-3-2", 4, 3,
             ["Enormous Gun", "Poor Powder", "Crossfire", "Fieldworks"], 52),
        unit(p + "heavy-mortar", "Heavy Mortar Battery", "Artillery", "Smoothbore Mortar", "Siege Mortar", 1, "5-5-5", 4, 3,
             ["Curtain Barrage", "Large Battery", "Siege Mortar", "Immobile", "Poor Powder", "Crossfire", "Fieldworks"], 52),
    ]
    guard_jan = [p + "benluk", p + "solak"]
    jan = [p + "djemaat", p + "coroudjis", p + "oglan"]
    baktasi = lambda ids: option("baktasi", "Baktasi", ids, 6, sizeCost={"large": 9}, addSpecial=["Baktasi"])
    kazan = slot("Kazan", [p + "kazan"], 0, 1)
    orta = lambda label, uid, lo, hi: regiments(f"{label}s ({lo}-{hi})", label, lo, hi,
                                               [slot("Oda (battalions, 1-2)", [uid], 1, 2)])
    cavalry_types = [p + "deli", p + "arab-horse", p + "yorouk", p + "mameluke", p + "armoured-mameluke"]
    militia = [p + "derbent", p + "azab"]
    all_brigades = ["guard-janissary", "janissary", "nizam", "sekban", "guard-cavalry", "sipahi", "deli", "militia"]
    brigades = [
        brigade(p + "guard-janissary-brigade", "Guard Janissary Brigade", 0, 1, p + "aga", [
            kazan,
            orta("Benluk orta", p + "benluk", 0, 4),
            orta("Solak orta", p + "solak", 0, 4),
        ], maxRegimentsTotal={"slotIndices": [1, 2], "min": 1, "max": 4},
            maxChoices={"max": 1, "choices": [{"slotIndex": 1}, {"slotIndex": 2}], "label": "Benluks or Solaks"},
            options=[large(guard_jan), baktasi(guard_jan)],
            note="1 to 4 ortas, of Benluks or of Solaks, each of 1 or 2 oda. Solaks only in an army led by the Sultan."),
        brigade(p + "janissary-brigade", "Janissary Brigade", 0, 4, p + "aga", [
            kazan,
            orta("Djemaat orta", p + "djemaat", 0, 4),
            orta("Coroudjis orta", p + "coroudjis", 0, 3),
            orta("Oglan orta", p + "oglan", 0, 3),
            slot("Reyas or Bashi-bazouks", [p + "reyas", p + "bashi-bazouk-jan"], 0, 2,
                 unitLimits=[{"unitId": p + "reyas", "max": 1}], singleUnitType=True),
            slot("Light Gun Battery", [p + "light-guns"], 0, 1),
        ], maxRegimentsTotal={"slotIndices": [1, 2, 3], "min": 1, "max": 4},
            maxChoices={"max": 1, "choices": [{"slotIndex": 1}, {"slotIndex": 2}, {"slotIndex": 3}], "label": "one type of orta"},
            options=[
                large(jan),
                small(jan),
                tough([p + "djemaat", p + "coroudjis"], large_cost=None),
                baktasi(jan),
                option("99th-orta", "99th Orta", [p + "djemaat"], 12, sizeCost={"large": 16}, scope="regiment",
                       addSpecial=["Baktasi (permanent: never lost, and no Morale test if its re-roll is a 1)"],
                       limit={"max": 1, "armyWide": True}),
                option("wavering", "Wavering", jan, -8, scope="regiment", addSpecial=["Wavering"]),
            ],
            note="1 to 4 ortas of Djemaat, or 1 to 3 of Coroudjis, or 1 to 3 of Oglans, each of 1 or 2 oda. Up to 1 unit of Reyas or 2 of Bashi-bazouks, and a Light Gun Battery. One Djemaat orta in the army may be the 99th."),
        brigade(p + "nizam-brigade", "Nizâm-ı Cedîd Brigade", 0, 4, p + "binbasi", [
            regiments("Ortas of Nizâm-ı Cedîd (1-3)", "Nizâm-ı Cedîd orta", 1, 3,
                      [slot("Tabur (battalions, 1-2)", [p + "nizam"], 1, 2)]),
            slot("Light Gun Battery", [p + "light-guns"], 0, 1),
            slot("Reyas", [p + "reyas"], 0, 1),
        ], options=[
            large([p + "nizam"]),
            small([p + "nizam"]),
            wavering([p + "nizam"], sizeCost={"small": -4, "large": -12}),
            freshly([p + "nizam"], -2, sizeCost={"small": -1, "large": -4}),
        ]),
        brigade(p + "sekban-brigade", "Sekban Brigade", 0, 3, p + "sekbanbasi", [
            slot("Bashi-bazouks (1-4)", [p + "bashi-bazouk"], 1, 4),
            slot("Mounted Bashi-bazouks (0-2) or Azabs (0-4)", [p + "mounted-bashi-bazouk", p + "azab"], 0, 4,
                 singleUnitType=True, unitLimits=[{"unitId": p + "mounted-bashi-bazouk", "max": 2}]),
            slot("Derbents", [p + "derbent"], 0, 2),
            slot("Reyas", [p + "reyas-sekban"], 0, 1),
            slot("Fellaheen", [p + "fellaheen"], 0, 4),
            regiments("Cairo Janissaries (not with the Sultan; 1 brigade in the army)", "Cairo Janissary pair", 0, 2,
                      [slot("Cairo Janissaries (2 units)", [p + "cairo-janissary"], 2, 2)],
                      limitBrigadesAbove={"count": 0, "maxBrigades": 1}),
        ], options=[
            large([p + "bashi-bazouk", p + "azab"]),
            small([p + "bashi-bazouk", p + "azab", p + "derbent", p + "cairo-janissary"]),
            baktasi([p + "cairo-janissary"]),
        ], note="1 to 4 Bashi-bazouks, with up to 2 mounted Bashi-bazouks (Yorouks) or up to 4 Azabs; up to 2 Derbents, 1 Reyas and 4 Fellaheen. If the Sultan doesn't lead the army, one Sekban brigade may add 2 or 4 Cairo Janissaries."),
        brigade(p + "guard-cavalry-brigade", "Kapıkulu Guard Cavalry Brigade", 0, 2, p + "pasha", [
            regiments("Guard Cavalry (2 or 4)", "Guard Cavalry pair", 1, 2,
                      [slot("Guard Cavalry (2 units)", [p + "guard-cavalry"], 2, 2)]),
        ], options=[large([p + "guard-cavalry"])], note="Only in an army led by the Sultan. 2 or 4 units of Guard Cavalry."),
        brigade(p + "sipahi-brigade", "Sipahi Brigade", 1, 20, p + "bey", [
            regiments("Sipahi (2 or 4)", "Sipahi pair", 1, 2, [slot("Sipahi (2 units)", [p + "sipahi"], 2, 2)]),
            regiments("Istanbul Sipahi (0 or 2)", "Istanbul Sipahi pair", 0, 1,
                      [slot("Istanbul Sipahi (2 units)", [p + "istanbul-sipahi"], 2, 2)]),
        ], options=[
            option("large", "Large", [p + "sipahi", p + "istanbul-sipahi"],
                   swapTo={p + "sipahi": p + "sipahi-large", p + "istanbul-sipahi": p + "istanbul-sipahi-large"}),
            wavering([p + "sipahi", p + "istanbul-sipahi"]),
            freshly([p + "sipahi", p + "istanbul-sipahi"]),
        ], note="2 or 4 Sipahi, and 0 or 2 Istanbul Sipahi; any may be Large (42 and 48 points)."),
        brigade(p + "deli-brigade", "Deli Brigade", 1, 20, p + "bey", [
            slot("Deli, Arab cavalry and Yorouks (0-4 of each), or Mamelukes (1-6) and Armoured Mamelukes (0-2)",
                 cavalry_types, 1, 12,
                 unitLimits=[{"unitId": p + "deli", "max": 4}, {"unitId": p + "arab-horse", "max": 4},
                             {"unitId": p + "yorouk", "max": 4}, {"unitId": p + "mameluke", "max": 6},
                             {"unitId": p + "armoured-mameluke", "max": 2}],
                 mutuallyExclusiveGroups=[
                     {"unitIds": [p + "deli", p + "arab-horse", p + "yorouk"], "label": "Deli, Arab cavalry and Yorouks"},
                     {"unitIds": [p + "mameluke", p + "armoured-mameluke"], "label": "Mamelukes"},
                 ]),
        ], options=[
            large(cavalry_types),
            small(cavalry_types),
            wavering(cavalry_types, -5),
            option("camels", "Camels", [p + "arab-horse"], swapTo={p + "arab-horse": p + "arab-camel"},
                   limit={"share": {"fraction": 0.5}}),
        ], note="Up to 4 each of Deli, Arab cavalry and Yorouks, or a brigade of Mamelukes alone: 1 to 6 Mamelukes and up to 2 Armoured Mamelukes. Only one Mameluke brigade if the Sultan leads the army."),
        brigade(p + "militia-brigade", "Militia Brigade", 0, 2, p + "militia-bey", [
            slot("Derbents (0-4) and Azabs (0-4), or Fellaheen (1-6)", [p + "derbent", p + "azab", p + "fellaheen"], 1, 8,
                 unitLimits=[{"unitId": p + "derbent", "max": 4}, {"unitId": p + "azab", "max": 4},
                             {"unitId": p + "fellaheen", "max": 6}],
                 mutuallyExclusiveGroups=[
                     {"unitIds": militia, "label": "Derbents and Azabs"},
                     {"unitIds": [p + "fellaheen"], "label": "Fellaheen"},
                 ]),
        ], options=[
            veteran([p + "derbent"], large_cost=11),
            large(militia),
            tough([p + "derbent"]),
            small([p + "derbent"]),
            wavering(militia + [p + "fellaheen"]),
            freshly(militia),
        ]),
        brigade(p + "artillery-brigade", "Divisional Artillery Brigade (Tabur Cengi)", 0, 2, p + "arty-binbasi", [
            slot("Light Gun or Mortar Batteries (0-2), Medium Gun or Mortar Batteries (0-2), or a Position Battery or Heavy Mortars (0-1)",
                 [p + "div-light-guns", p + "light-mortar", p + "field-full", p + "medium-mortar", p + "position", p + "heavy-mortar"], 1, 2,
                 mutuallyExclusiveGroups=[
                     {"unitIds": [p + "div-light-guns", p + "light-mortar"], "label": "Light"},
                     {"unitIds": [p + "field-full", p + "medium-mortar"], "label": "Medium"},
                     {"unitIds": [p + "position", p + "heavy-mortar"], "label": "Position or Heavy"},
                 ],
                 unitGroupLimits=[{"unitIds": [p + "position", p + "heavy-mortar"], "max": 1, "label": "Position or Heavy Mortar"}]),
        ], maxRatio={"brigadeTypeIds": [p + f"{b}-brigade" for b in all_brigades], "ratio": 3},
            note="One per 3 other brigades. Up to 2 Light gun or mortar batteries, or up to 2 Medium, or 1 Position battery or Heavy Mortars."),
    ]
    return {
        "id": "army-of-the-sublime-porte",
        "name": "The Army of the Sublime Porte",
        "blurb": "Sultan Selim III's armies at Mount Tabor, Acre and Abukir, 1799-1801: janissary ortas and the new Nizâm-ı Cedîd, sekban irregulars, Sipahi and Deli horse, and enormous guns.",
        "flagFile": "/flags/ottoman-empire.svg",
        "attribution": ATTRIBUTION,
        "units": units,
        "brigades": brigades,
        # By the Sultan's Command is on every Ottoman commander: the C-in-C and the famous generals count too
        "commanderRatingLimits": [{"rating": 8, "max": 1, "includeFamous": True}],
        "brigadeCommanderRating": {
            "maxRating": 6,
            "maxShareAbove": 0.5,
            "label": "By the Sultan's Command: at least half the commanders must be Staff Rating 6",
            "includeArmyCommander": True,
        },
        # 1-4 Janissary Brigades and 1-4 Nizâm-ı Cedîd Brigades, but each needs none once the other is taken
        "brigadeGroupMins": [{
            "brigadeTypeIds": [p + "janissary-brigade", p + "nizam-brigade"],
            "min": 1,
            "label": "Janissary or Nizâm-ı Cedîd Brigade",
        }],
        "commandRules": [
            {"tag": "sultan", "when": False, "label": "Solaks only in an army led by the Sultan",
             "slots": [{"brigadeTypeId": p + "guard-janissary-brigade", "slotIndex": 2}]},
            {"tag": "sultan", "when": False, "label": "Only in an army led by the Sultan",
             "brigadeTypeIds": [p + "guard-cavalry-brigade"]},
            # "Benluks are limited a single brigade per three additional Janissary brigades": the Guard brigade is 0-1
            {"tag": "sultan", "when": False, "label": "Without the Sultan, needs 3 Janissary Brigades",
             "requires": {"brigadeTypeId": p + "guard-janissary-brigade", "brigadeTypeIds": [p + "janissary-brigade"], "min": 3}},
            {"tag": "sultan", "when": True, "label": "No Cairo Janissaries in an army led by the Sultan",
             "slots": [{"brigadeTypeId": p + "sekban-brigade", "slotIndex": 5}]},
            {"tag": "sultan", "when": True, "label": "Only 1 Mameluke brigade in an army led by the Sultan",
             "brigadesHolding": {"unitIds": [p + "mameluke", p + "armoured-mameluke"], "max": 1}},
        ],
        "upgradesModelled": True,
        "notes": [
            PER_1000,
            "The Sultan is an upgrade to the Divisional Commander (+25 points), picked with his Staff Rating; once a game regardless of points. With him, Solaks and Guard Cavalry may be taken, Cairo Janissaries may not, and only one Mameluke brigade; without him, a Guard Janissary Brigade (of Benluks) needs three Janissary Brigades.",
            "The army needs at least one Janissary or Nizâm-ı Cedîd Brigade: each list's minimum drops to 0 when the other is taken.",
            "By the Sultan's Command counts every commander: the C-in-C, and Seid Mustafa or Mohammed Ali, as well as the brigades'.",
            "The Janissary rule already gives Baktasi and Tough Fighter, yet the brigade boxes sell Baktasi (+6, +9 Large) to any Janissary unit and Tough Fighters (+5) to Djemaat and Coroudjis. The builder offers them as the boxes do.",
            "Mounted Bashi-bazouks have their own line in the stat table (Irregular Cavalry, Festooned, 6/1/5+/3, Marauder, 44 points), but the Sekban box fields them with the Yorouks' rules for 28; the builder follows the box.",
            "The stat table has a split Field Battery (30 points) that no brigade box offers, so the builder leaves it out.",
            "The brigade boxes price some units differently from each other and from the table; the builder uses each box's own price. Light Guns cost 27 points in a Janissary or Nizâm-ı Cedîd brigade and 20 in the Divisional Artillery (table 20); Reyas 22 in a Janissary or Nizâm-ı Cedîd brigade and 18 in a Sekban brigade (table 18); Bashi-bazouks 44 in a Janissary brigade and 42 in a Sekban brigade (table 44). The boxes and the table also disagree on Djemaat 36 (table 32), Coroudjis 40 (34), Oglans 34 (30) and Armoured Mamelukes 40 (32).",
            "Arab Camelry cost +6 points in the Deli box; the builder uses the table's 36 (Arab cavalry 30), the same.",
            "A Kazan may be bought by a brigade with at least one Janissary unit; the builder offers it to the Janissary brigades.",
            "Named generals cost what the book adds for them (+75 points each), since a Staff Rating 6 commander is free.",
        ],
        "specialRules": [
            "By the Sultan's Command: at least half the commanders must be Staff Rating 6 and at most one Staff Rating 8; none may be 9 or 10. When the Sultan is on the field, every order is measured from his base, in 24\" bands (Marauders as usual).",
            "Janissary: Elite 5+ (unless it has another Elite), Baktasi, Tough Fighter, but Unreliable.",
            "Baktasi: must re-roll the first failed save of a turn; if the re-roll is a 1, the unit loses the rule at the end of the phase and takes a Morale test as if shot. The 99th Orta never loses it and takes no test.",
            "Kazan: placed with the brigade commander; once, a unit of his brigade that rolls 6 or less on a Morale test may count it as 7+ (on 4 or less, it must).",
            "New Army: Nizâm-ı Cedîd have bayonets: Must Form Square, Column of Companies, Lacking Initiative. They may never support, or be supported by, Janissary units (Oglans aren't Janissary, so may).",
            "Fieldworks: infantry may start in fieldworks, Position batteries must, and artillery in them is Immobile. +2 to saves against shots crossing their front; a voluntary order to leave them is at −1. As defender, at least half the infantry starts entrenched.",
            "Festooned: count as having muskets and rifles to shoot and pistols and swords in hand-to-hand, and are never unarmed. Jezails count as rifles.",
            "Improvised Weapons: −1 to hit in hand-to-hand and shooting.",
            "Individual Fighters: they get no +1 for charging cavalry that charged or counter-charged, but cavalry following up in a pursuit get no +1 against them either.",
            "May not charge formed enemy: Arab cavalry and Yorouks may not charge formed, unshaken enemy in the front (see Clash of Eagles' Cossack rules). Camels: enemy cavalry not on camels get no charge bonus against them.",
            "Ottoman artillery: Poor Powder (−1 to hit, stacking with long range), Crossfire (fire from outside a target's front arc counts as enfilading) and Fieldworks; mortars are Immobile.",
            "Enormous Gun: −3 to Morale saves at long range, −4 medium, −5 close, and a unit that takes a casualty tests as if shaken by closing fire. After firing it must reload: at the end of the next Shooting phase roll a die, +1 per Reloading token and per crew Stamina left, −1 if Shaken or Disordered; 7+ and it fires next turn.",
            "Curtain Barrage: mortars may fire at an enemy an Ottoman unit charged this turn, Disordering it even in combat; a 1 to hit falls on the Ottomans instead, who test as if shaken by closing fire and are Disordered. Siege Mortars give −3 to Morale saves at any range.",
        ],
    }


# ─── The British: the Abercromby Expedition, 1801 (pp. 135-140) ─────────────────────────────────

ABERCROMBY = ("Sir Ralph Abercromby", 9, 85, [
    "Adds 1 die to any combat he's in; Decisive",
    "\"Follow Me, Lads!\": leading an assault, units within 12\" that can see him re-roll failed Break Tests from it, and +1 to the first combat result in it",
    "The Old Soldier's Eye: once a turn, a commander within 24\" may move one die of an order up or down by 1 (not a blunder)",
    "\"Steady, Men!\": if he hasn't used his re-roll that turn, he may give a Rally order to a unit within 12\", even one Disordered",
])
MOORE = ("Sir John Moore", 9, 75, [
    "Adds 2 dice to any combat he's in; Independent and Decisive",
    "\"Those must be the Guards\": he ignores his first blunder of the game (the order still fails and can't be re-rolled)",
    "A strict disciplinarian: every unit in his brigade is Steady",
])
BRITISH_INFANTRY = ["Must Form Square", "Cannot Form Attack Column", "Mixed Formation", "Skirmish in terrain they couldn't otherwise enter"]
AUXILIARY = ["Must Form Square", "Cannot Form Attack Column", "Skirmish in terrain they couldn't otherwise enter"]
FIRST_SR8_FREE = "The first Staff Rating 8 commander in the army is free (as Staff Rating 7)"


def abercromby_expedition():
    p = "bsb-"
    sr = {7: 0, 8: 25, 9: 50}
    units = [
        commander(p + "div-cmd", "Divisional Commander", sr, [FIRST_SR8_FREE]),
        named(p + "cmd-abercromby", *ABERCROMBY),
        named(p + "cmd-moore", *MOORE),
        commander(p + "inf-cmd", "Infantry Brigade Commander", sr, [FIRST_SR8_FREE], famous=[MOORE]),
        commander(p + "guards-cmd", "Guards Brigade Commander", {8: 0, 9: 30},
                  ["Doesn't count as the army's free Staff Rating 8 commander"]),
        commander(p + "cav-cmd", "Light Cavalry Brigade Commander", sr, [FIRST_SR8_FREE]),
        commander(p + "arty-cmd", "Artillery Brigade Commander", sr, [FIRST_SR8_FREE]),
        commander(p + "sepoy-cmd", "Sepoy Brigade Commander", {7: 0, 8: 25}, [FIRST_SR8_FREE]),
        commander(p + "naval-cmd", "Naval Landing Party Commander", {7: 0, 8: 25}, [FIRST_SR8_FREE]),
        unit(p + "foot-guards", "Foot Guards", "Infantry", "Regular Infantry", "Smoothbore Musket", 7, 3, 3, 4,
             ["Up Guards and at 'em!", "Steady Line", "Reliable", "Elite 5+", "First Fire", *BRITISH_INFANTRY], 52),
        unit(p + "line", "Line Infantry", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["First Fire", *BRITISH_INFANTRY], 38),
        unit(p + "light", "Light Infantry", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["May Skirmish", "Sharpshooter", "First Fire", "Light Infantry Mixed Formation", *BRITISH_INFANTRY], 41),
        unit(p + "highlanders", "Highlanders", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Tough Fighter", "First Fire", *BRITISH_INFANTRY], 42),
        unit(p + "sailors", "Sailors", "Infantry", "Warband Infantry", "Cutlass and Pistols", 6, 2, 4, 3,
             ["Tough Fighter", "Jack Tars"], 38),
        unit(p + "marines", "Marines", "Infantry", "Regular Infantry", "Smoothbore Musket", 5, 2, 4, 3,
             ["Elite 5+", "Tough Fighter", "Small", *AUXILIARY], 32),
        unit(p + "chasseurs-britanniques", "Chasseurs Britanniques", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 3, 3,
             AUXILIARY, 38),
        unit(p + "swiss", "Swiss Regiment", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Elite 5+", "Tough Fighter", "Reliable", *AUXILIARY], 44),
        unit(p + "corsican-rangers", "Corsican Rangers", "Infantry", "Regular Infantry", "Rifled Musket", 6, 3, 4, 3,
             ["May Skirmish", "Sharpshooter", *AUXILIARY], 41),
        unit(p + "dillon", "Dillon's Regiment", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 4, 3,
             ["Tough Fighter", *AUXILIARY], 41),
        unit(p + "minorca", "Minorca (Stuart's) Regiment", "Infantry", "Regular Infantry", "Smoothbore Musket", 5, 2, 5, 3,
             ["Freshly Raised", "Bird Catchers", *AUXILIARY], 33),
        unit(p + "sepoys", "Sepoys", "Infantry", "Regular Infantry", "Smoothbore Musket", 6, 3, 3, 3, AUXILIARY, 38),
        unit(p + "light-dragoons", "Light Dragoons", "Cavalry", "Regular Cavalry", "Carbine and Sabre", 6, None, 4, 3,
             ["Marauder", "Gallop at Everything", "May Dismount"], 41),
        unit(p + "light-dragoons-small", "Light Dragoons (Small)", "Cavalry", "Regular Cavalry", "Carbine and Sabre", 4, None, 4, 2,
             ["Small", "Marauder", "Gallop at Everything", "May Dismount"], 30),
        unit(p + "hompesch", "Hompesch Hussars", "Cavalry", "Regular Cavalry", "Carbines and Sabre", 4, None, 4, 2,
             ["Small", "Marauder", "May Dismount"], 30),
        unit(p + "foot-arty", "Royal Artillery", "Artillery", "Smoothbore Artillery", "Cannon", 1, "3-2-1", 4, 1,
             ["Reliable", "Howitzers", "No Shrapnel"], 27),
        unit(p + "foot-arty-half", "Royal Artillery (half battery)", "Artillery", "Smoothbore Artillery", "Cannon", 1, "2-1-1", 4, 1,
             ["Reliable", "Howitzers", "No Shrapnel"], 20),
        unit(p + "horse-arty", "Royal Horse Artillery", "Artillery", "Smoothbore Artillery", "Cannon", 1, "3-2-1", 4, 2,
             ["Marauder", "Reliable", "Howitzers", "No Shrapnel"], 30),
    ]
    british = [p + "line", p + "light", p + "highlanders"]
    foreign = [p + "swiss", p + "chasseurs-britanniques", p + "dillon", p + "minorca", p + "corsican-rangers"]
    one_bn = lambda uid: [slot("Battalion", [uid], 1, 1)]
    british_options = lambda ids: [
        veteran(ids),
        large(ids),
        tough(ids),
        small(ids),
        wavering(ids, -6),
        freshly(ids),
    ]
    brigades = [
        brigade(p + "infantry-brigade", "British Infantry Brigade", 0, 4, p + "inf-cmd", [
            slot("Line Infantry (0-3)", [p + "line"], 0, 3),
            slot("Light Infantry (0-1)", [p + "light"], 0, 1),
            slot("Highlanders (0-1)", [p + "highlanders"], 0, 1),
            slot("Foot Guards (Royal Scots; 1 brigade in the army)", [p + "foot-guards"], 0, 1,
                 unitCaps=[{"unitId": p + "foot-guards", "armyMax": 1}]),
        ], maxBattalions={"min": 1, "max": 4, "countSlotIndices": [0, 1, 2], "noun": "regiments"},
            options=british_options(british) + [option("guards-large", "Large", [p + "foot-guards"], 8, group="size", size="large")],
            note="1 to 4 regiments of one battalion: up to 3 Line, 1 Light and 1 Highlander. One brigade in the army may add a Foot Guards regiment (the Royal Scots)."),
        brigade(p + "guards-brigade", "Foot Guards Brigade", 0, 1, p + "guards-cmd", [
            slot("Foot Guards regiments (1-2)", [p + "foot-guards"], 1, 2),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade", p + "foreign-brigade", p + "sepoy-brigade"], "min": 3},
            options=[large([p + "foot-guards"])],
            note="Only with 3 or more infantry brigades."),
        brigade(p + "foreign-brigade", "Foreign Infantry Brigade", 0, 1, p + "inf-cmd", [
            slot("Swiss Regiments (0-2)", [p + "swiss"], 0, 2),
            slot("Chasseurs Britanniques", [p + "chasseurs-britanniques"], 0, 1),
            slot("Dillon's Regiment", [p + "dillon"], 0, 1),
            slot("Minorca Regiment", [p + "minorca"], 0, 1),
            slot("Corsican Rangers", [p + "corsican-rangers"], 0, 1),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade"], "min": 2},
            maxBattalions={"min": 1, "max": 4, "noun": "regiments"},
            note="Only with 2 or more British Infantry Brigades. 1 to 4 regiments of one battalion."),
        brigade(p + "light-cavalry-brigade", "British Light Cavalry Brigade", 0, 1, p + "cav-cmd", [
            slot("Light Dragoons (1-2)", [p + "light-dragoons"], 1, 2),
            slot("Hompesch Hussars", [p + "hompesch"], 0, 1),
            slot("Small unit of Light Dragoons", [p + "light-dragoons-small"], 0, 1),
            slot("Royal Horse Artillery", [p + "horse-arty"], 0, 1),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade", p + "foreign-brigade", p + "sepoy-brigade", p + "guards-brigade"], "min": 3},
            note="Only with 3 or more infantry brigades."),
        brigade(p + "sepoy-brigade", "Indian Sepoy Brigade", 0, 1, p + "sepoy-cmd", [
            slot("Sepoy regiments (0-4)", [p + "sepoys"], 0, 4),
            slot("British Line Infantry (if 3 Sepoy regiments or fewer)", [p + "line"], 0, 1,
                 ),
        ], maxBattalions={"min": 1, "max": 4, "noun": "regiments"},
            requires={"brigadeTypeIds": [p + f"{b}-brigade" for b in ("infantry", "guards", "foreign", "light-cavalry", "artillery", "naval")], "min": 3},
            options=[large([p + "sepoys"]), tough([p + "sepoys"]), small([p + "sepoys"]), wavering([p + "sepoys"]), freshly([p + "sepoys"])],
            note="Only with 3 or more other brigades. Up to 4 Sepoy regiments of one battalion; with 3 or fewer, a British Line regiment may join them."),
        brigade(p + "artillery-brigade", "Foot Artillery Brigade", 0, 1, p + "arty-cmd", [
            slot("Foot Artillery Batteries (1-2)", [p + "foot-arty"], 1, 2),
            slot("Royal Horse Artillery (if none in the Light Cavalry Brigade)", [p + "horse-arty"], 0, 1),
        ], requires={"brigadeTypeIds": [p + "infantry-brigade"], "min": 2},
            note="Only with 2 or more British Infantry Brigades."),
        brigade(p + "naval-brigade", "Naval Landing Party", 0, 1, p + "naval-cmd", [
            slot("Sailors (1-2)", [p + "sailors"], 1, 2),
            slot("Marines", [p + "marines"], 1, 1),
            slot("Half battery of foot artillery (with 1 unit of Sailors)", [p + "foot-arty-half"], 0, 1,
                 requiresBrigadeCount={"unitIds": [p + "sailors"], "min": 1, "max": 1, "noun": "unit of Sailors"}),
            slot("Battery of foot artillery (with 2 units of Sailors)", [p + "foot-arty"], 0, 1,
                 requiresBrigadeCount={"unitIds": [p + "sailors"], "min": 2, "noun": "units of Sailors"}),
        ], requires={"brigadeTypeIds": [p + f"{b}-brigade" for b in ("infantry", "guards", "foreign", "light-cavalry", "artillery", "sepoy")], "min": 3},
            note="Only with 3 or more other brigades. 1 or 2 Sailors and a unit of Marines; a half battery of foot artillery with one unit of Sailors, a full battery with two."),
    ]
    return {
        "id": "abercromby-expedition",
        "name": "The Abercromby Expedition",
        "blurb": "Sir Ralph Abercromby's army that landed at Abukir in 1801: redcoats and Highlanders, the Guards, Swiss, émigré and Corsican auxiliaries, light dragoons, sailors and marines, and sepoys from India.",
        "flagFile": "/flags/britain.svg",
        "attribution": ATTRIBUTION,
        "units": units,
        "brigades": brigades,
        "armyUnitCaps": [
            {"unitIds": [p + "horse-arty"], "max": 1, "label": "Royal Horse Artillery (one battery, in the Light Cavalry or Foot Artillery Brigade)"},
        ],
        "upgradesModelled": True,
        "notes": [
            PER_1000,
            "The best man, and the best soldier: the first Staff Rating 8 commander in the army is free (as if Staff Rating 7). The builder charges him 25 points, so take 25 off.",
            "Sepoy brigades may detach their grenadier companies at deployment (every regiment or none) to form Combined Indian Grenadiers (Reliable, Elite 5+), Tiny to Large by how many regiments; their parents lose Reliable. They're formed on the table, so aren't built here.",
            "A Light Infantry regiment's battalion is printed as 'Line infantry' in the box; the builder gives it Light Infantry.",
            "The British Light Cavalry Brigade has no upgrades in the box, so none are offered.",
            "The Naval Landing Party's half battery has a price (20 points) but no stat line in the book; the builder gives it the Royal Artillery's with lighter shooting (2-1-1).",
            "Named generals cost what the book adds for them (Abercromby +85, Moore +75), since a Staff Rating 7 commander is free.",
        ],
        "specialRules": [
            "Cannot Form Attack Column: British infantry fight in Line or March Column, and may break into skirmish order occupying terrain.",
            "Up Guards and at 'em!: Foot Guards have Steady Line and are Elite 5+ (only the Guards have Steady Line in this supplement).",
            "Steady Line: a formed British unit that isn't Disordered or Shaken, charged so it can react, may stand and fire as usual, or fire and counter-charge, meeting the chargers halfway without the closing fire bonus.",
            "First Fire: a unit in line firing its first shot of the game, having moved no more than once, adds a die (the move doesn't matter for closing fire).",
            "Jack Tars: a casualty on friendly artillery within 12\" may be moved to a unit of Sailors that isn't Disordered or Shaken (and wouldn't be shaken by it). Sailors who destroy a battery in hand-to-hand may be replaced by one like it.",
            "Bird Catchers: the Minorca Regiment re-rolls its first roll to Capture the Colour.",
            "Gallop at Everything: Light Dragoons (not the Hompesch Hussars) get +1 to orders to charge, and when they win, must pursue and overrun.",
            "May Dismount: an order turns British cavalry into a skirmishing unit of the same size: Regular Infantry, Carbines and Sabres, 4/2/4+/2, Small, Skirmishers, Sharpshooters, keeping casualties and effects.",
            "British artillery is Reliable and includes howitzers (Black Powder pp. 92-93), but has no Shrapnel: it wasn't in service until 1803.",
        ],
    }


if __name__ == "__main__":
    for nation in (army_of_the_orient(), army_of_the_beys(), army_of_the_sublime_porte(), abercromby_expedition()):
        write(nation)
