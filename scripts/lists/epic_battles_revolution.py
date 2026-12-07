"""Writes Black Powder Epic Battles: Revolution! (the American War of Independence at Epic scale) army lists as nation JSON.

The book's two lists, the British Army and the Continental Army (pp. 190-199), are points lists: each unit has a
cost, the "Units in Army" table gives each one's limits across the army, and infantry may be made Small (-8 points)
or Large (+8). The army's general is free; brigade commanders cost 10 points for each point of Staff Rating. The
commanders of note (pp. 192-201) may lead the army for free or join it as brigade commanders at their own cost.

Transcribed from the book's Army Lists chapter (pp. 186-205), first from a review video and then checked against
the book itself. Each unit's stands are the book's Bases column.

Run from the repository root:  python3 scripts/lists/epic_battles_revolution.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from awi_portraits import PORTRAITS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/supplements/epic-battles-revolution/nations"

ANY = 99
INF, CAV, ART = "Infantry", "Cavalry", "Artillery"
MUSKET, RIFLE, SABRE = "Smoothbore Musket", "Rifled Musket", "Sabre"
REG_INF, IRR_INF, REG_CAV, IRR_CAV = "Regular Infantry", "Irregular Infantry", "Regular Cavalry", "Irregular Cavalry"

COMMON_NOTES = [
    "In most cases a brigade must have at least three units, not counting skirmishers, and a brigade commander; "
    "otherwise an army may have as many brigades as you like.",
    "The army's general is free; each brigade commander costs 10 points for each point of Staff Rating.",
    "The lists are meant for armies of three to six brigades of three or four units each, an average force being "
    "twelve units in three brigades. 500-600 points a side makes a good evening's game of about three brigades a "
    "side; 800 points still finishes in an evening, or adds a player on each side.",
    "The roster gives each unit's stands (bases), as the book's lists do: standard infantry four, Small three; "
    "cavalry two, Tiny one; artillery three. The book doesn't say how many a Large unit has, so it's left blank.",
    "Infantry may be made Small for -8 points (two Hand-to-Hand dice, one Shooting die and one Stamina fewer) or "
    "Large for +8 (as many more). A Tiny infantry unit costs -16 points and has only two Hand-to-Hand dice, one "
    "Shooting die and one Stamina: the builder doesn't offer it, so take Small and adjust.",
    "Regular cavalry that fight dismounted use the book's Dismounted Cavalry line: 2 bases, dragoon musket or "
    "carbine, 4/2/4+/2, Small.",
]


def stands_of(cat, special):
    """A unit's Epic Battles stands: infantry four (Small three), cavalry two (Tiny one), artillery three"""
    special = special or ()
    if cat == INF:
        return 3 if "Small" in special else 4
    if cat == CAV:
        return 1 if "Tiny" in special else 2
    return 3


class Army:
    def __init__(self, nid, name, p):
        self.id, self.name, self.p = nid, name, p
        self.units, self.options, self.caps = [], [], []
        self.chief, self.brigadier = [], []

    def uid(self, key):
        return self.p + key

    def add(self, key, name, cat, kind, arm, h2h, sh, mor, sta, cost, special=(), up=(), *, most=None, least=None,
            infantry_size=True, stands=None):
        u = {"id": self.uid(key), "name": name, "category": cat, "type": kind, "armament": arm,
             "handToHand": str(h2h)}
        if sh is not None:
            u["shooting"] = str(sh)
        u["morale"] = str(mor)
        u["stamina"] = str(sta)
        u["stands"] = stands or stands_of(cat, special)
        if special:
            u["special"] = list(special)
        u["cost"] = cost
        self.units.append(u)
        for label, c, *rest in up:
            o = {"id": f"{slug(label)}-{key}", "label": label, "cost": c, "appliesTo": [u["id"]]}
            extra = rest[0] if rest else {}
            o.update(extra)
            if "addSpecial" not in o and "removeSpecial" not in o:
                o["addSpecial"] = [label.replace("Upgrade to ", "")]
            self.options.append(o)
        if cat == INF and infantry_size and "Small" not in (special or ()):
            self.options.append({"id": f"large-{key}", "label": "Large", "cost": 8, "appliesTo": [u["id"]],
                                 "group": "size", "size": "large"})
            # The book doesn't say how many stands a Large unit has, so the builder leaves them blank
            self.options.append({"id": f"small-{key}", "label": "Small", "cost": -8, "appliesTo": [u["id"]],
                                 "group": "size", "size": "small", "stands": 3})
        if most is not None or least is not None:
            c = {"unitIds": [u["id"]], "label": name}
            if most is not None:
                c["max"] = most
            if least is not None:
                c["min"] = least
            self.caps.append(c)

    def build(self, blurb, flag, notes=(), special_rules=()):
        ids = lambda cat: [u["id"] for u in self.units if u["category"] == cat]
        command = lambda uid, name, variants: {"id": uid, "name": name, "category": "Command", "type": "Command",
                                               "armament": "-", "variants": variants}
        return {
            "id": self.id,
            "name": self.name,
            "blurb": blurb,
            "flagFile": flag,
            "units": [
                command(self.uid("cinc"), "Commander-in-Chief", ratings(free=True) + self.chief),
                command(self.uid("commander"), "Brigade Commander", ratings() + self.brigadier),
                *self.units,
            ],
            "brigades": [{
                "id": self.uid("brigade"),
                "name": "Brigade",
                "min": 1,
                "max": 20,
                "commanderUnitId": self.uid("commander"),
                "slots": [{"label": cat, "unitIds": ids(cat), "min": 0, "max": ANY} for cat in (INF, CAV, ART)
                          if ids(cat)],
                "options": self.options,
                "minUnits": {
                    "min": 3,
                    "unitIds": [u["id"] for u in self.units if "Skirmishers" not in u.get("special", [])],
                    "label": "at least three units, not counting skirmishers (in most cases, the book says)",
                },
            }],
            "armyUnitCaps": self.caps,
            "upgradesModelled": True,
            "notes": COMMON_NOTES + list(notes),
            "specialRules": list(special_rules),
        }


def slug(text):
    return "-".join("".join(c if c.isalnum() else " " for c in text.lower()).split())


def ratings(free=False):
    """Staff Ratings 6-9: free for the army's general, 10 points a point for a brigade commander"""
    names = {8: "Average Commander", 9: "Excellent Commander", 7: "Poor Commander", 6: "Idiot Commander"}
    return [{"label": f"{names[r]} (Staff Rating {r})", "cost": 0 if free else 10 * r, "staffRating": r}
            for r in (8, 9, 7, 6)]


# Each Commander of Note's portrait, by a word of his name
PICTURES = {"Cornwallis": "cornwallis", "Howe": "howe", "Tarleton": "tarleton", "Riedesel": "riedesel",
            "Washington": "washington", "Gates": "gates", "Morgan": "morgan", "Lafayette": "lafayette"}


def famous(name, rating, cost, rules, label=None):
    """A Commander of Note; a rating of None (Washington's, rolled at the start of the battle) shows no badge"""
    v = {"label": label or f"{name} (Staff Rating {rating})", "cost": cost, "famous": True, "name": name,
         "special": list(rules)}
    if rating is not None:
        v["staffRating"] = rating
    key = next(k for word, k in PICTURES.items() if word in name)
    v["portrait"] = PORTRAITS[key]
    return v


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


def artillery(a, howitzers):
    a.add("light-art", "Light Artillery Battery", ART, "Artillery", "Light Smoothbore Artillery", 1, "3-2-1",
          4, 2, 23, ['Range 18"'], most=3)
    a.add("medium-art", "Medium Artillery Battery", ART, "Artillery", "Medium Smoothbore Artillery", 1,
          "3-2-1", 4, 2, 27, ['Range 24"'], most=3)
    if howitzers:
        a.add("howitzer", "Howitzer Battery", ART, "Artillery", "Howitzer", 1, "2-2-2", 4, 2, 25,
              ['Range 18"'], most=1)


def light_cavalry(a, loyalist_or_militia):
    a.add("light-cav", "Regular Light Cavalry", CAV, REG_CAV, SABRE, 4, None, 4, 2, 34,
          ["Marauders", "Small"],
          [("Upgrade to Ferocious Charge", 5)] if a.p == "ebb-" else (), most=2)
    a.add("light-cav-tiny", "Regular Light Cavalry (Tiny)", CAV, REG_CAV, SABRE, 3, None, 4, 1, 22,
          ["Marauders", "Tiny"], most=2)
    loyalist_or_militia(a)


def british():
    a = Army("ebr-british", "The British Army", "ebb-")
    a.chief = [
        famous("Lieutenant-General Charles, Earl Cornwallis", 9, 0, [
            "Any unit he is in base contact with gains Elite 4+ to recover from disorder",
        ]),
        famous("Lieutenant-General Sir William Howe", 9, 0, [
            "Timid: -1 to his Staff Rating when ordering a charge against the enemy, +1 to any order to retreat away "
            "from it",
        ]),
    ]
    a.brigadier = [
        famous("Lieutenant-General Charles, Earl Cornwallis", 9, 95, [
            "Any unit he is in base contact with gains Elite 4+ to recover from disorder",
        ]),
        famous("Lieutenant-General Sir William Howe", 9, 90, [
            "Timid: -1 to his Staff Rating when ordering a charge against the enemy, +1 to any order to retreat away "
            "from it",
        ]),
        famous("Colonel Banastre Tarleton", 8, 90, [
            "Staff Rating 9 when giving a charge or 'Follow me!' order",
            "Any unit he leads into melee gains Tough Fighters",
        ]),
        famous("Friedrich, Baron von Riedesel", 8, 95, [
            "All infantry units in his brigade gain Superbly Drilled",
        ]),
    ]

    a.add("guards", "British Guards", INF, REG_INF, MUSKET, 7, 3, 3, 3, 50, ["Elite 4+", "Ferocious Charge"],
          most=1)
    a.add("grenadiers", "British Grenadiers", INF, REG_INF, MUSKET, 7, 3, 3, 3, 47,
          ["Elite 4+", "Tough Fighters"], [("Upgrade to Crack", 3)], most=1)
    a.add("line", "British Line Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, 37, ["First Fire"],
          [("Upgrade to Steady", 5)], most=8, least=2)
    a.add("light", "British Light Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, 39,
          ["Sharpshooters", "May skirmish"], [("Upgrade to Elite 4+", 5)], most=1)
    a.add("light-skirmishers", "British Light Infantry Skirmishers", INF, REG_INF, MUSKET, 4, 2, 4, 2, 31,
          ["Sharpshooters", "Skirmishers", "Small"], most=2)
    a.add("highlanders", "Highlanders", INF, REG_INF, MUSKET, 7, 3, 4, 3, 38, ["Tough Fighters"],
          [("Upgrade to Ferocious Charge", 3)], most=1)
    a.add("loyalist", "Loyalist Infantry", INF, REG_INF, MUSKET, 6, 3, 5, 3, 32, [],
          [("Upgrade to First Fire", 1)], most=4)
    a.add("loyalist-rifles", "Loyalist Riflemen", INF, IRR_INF, RIFLE, 4, 2, 4, 2, 28,
          ["Skirmishers", "Small"], [("Upgrade to Sharpshooters", 3)], most=1)
    a.add("loyalist-militia", "Loyalist Militia", INF, IRR_INF, MUSKET, 4, 3, 5, 3, 21,
          ["Unreliable", "Wavering"], [("Remove Wavering", 6, {"removeSpecial": ["Wavering"]})], most=4)
    a.add("hessian", "Hessian Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, 41, ["First Fire", "Reliable"],
          most=4)
    a.add("hessian-grenadiers", "Hessian Grenadiers", INF, REG_INF, MUSKET, 7, 3, 3, 3, 48,
          ["Elite 4+", "Tough Fighters"], [("Upgrade to Steady", 5)], most=1)
    a.add("jagers", "Hessian Jägers", INF, REG_INF, RIFLE, 4, 2, 4, 2, 31,
          ["Sharpshooters", "Skirmishers", "Small"], [("Upgrade to Elite 4+", 6)], most=1)
    a.add("indians", "Indian Warband", INF, IRR_INF, "Musket & Tomahawk", 4, 2, 4, 2, 25,
          ["Sharpshooters", "Skirmishers", "Small"], [("Upgrade to Tough Fighters", 1)], most=2)

    def loyalist_cavalry(a):
        a.add("loyalist-cav", "Loyalist Light Cavalry", CAV, REG_CAV, SABRE, 4, None, 5, 2, 34,
              ["Marauders", "Small"], most=2)
        a.add("mounted-rifles", "Mounted Riflemen", CAV, IRR_CAV, RIFLE, 2, 2, 4, 2, 36,
              ["Marauders", "Mounted Infantry", "Small", "Must dismount to fire"], most=1)

    light_cavalry(a, loyalist_cavalry)
    artillery(a, howitzers=True)
    return a.build(
        "The King's army at Epic scale: Guards, grenadiers, redcoats and Highlanders, Hessians and their jägers, "
        "Loyalist provincials and militia, Indian warbands, light dragoons and the Royal Artillery.",
        "/flags/britain-1707.svg",
        notes=[
            "Cornwallis or Howe may be the army's general for free; any of the four Commanders of Note may be bought "
            "as a brigade commander.",
            "British Light Infantry made Small are the Light Infantry Skirmishers, at 31 points.",
        ],
    )


def continental():
    a = Army("ebr-continental", "The Continental Army", "ebc-")
    washington = [
        "If chosen, he is always the army's general",
        "A re-roll he gives a brigade commander uses his Staff Rating, not the brigade commander's",
        "Staff Rating rolled at the start of the battle on three dice: 9 if the roll is more than the number of units "
        "in the Continental army, 8 if equal, 7 if less",
    ]
    gates = [
        "Timid: -1 to his Staff Rating when ordering a charge against the enemy, +1 to any order to retreat away "
        "from it",
        "Optional: his subordinates' Staff Ratings may be reduced, as his command style stymied them",
    ]
    morgan = ["A militia unit he has joined, or is within 3\" of, may re-roll a failed Break Test"]
    a.chief = [
        famous("General George Washington", None, 0, washington,
               label="General George Washington (Staff Rating 7-9, rolled)"),
        famous("Major-General Horatio Gates", 7, 0, gates),
        # Promoted when he leads the army
        famous("Brigadier-General Daniel Morgan", 9, 0, morgan),
    ]
    a.brigadier = [
        famous("Major-General Horatio Gates", 7, 65, gates),
        famous("Colonel Daniel Morgan", 9, 90, morgan),
        famous("The Marquis de Lafayette", 8, 85, [
            "If he blunders he may roll twice on the Blunder table and choose which result to apply",
        ]),
    ]

    a.add("elite", "Elite Continentals", INF, REG_INF, MUSKET, 6, 3, 3, 3, 47, ["Elite 4+", "First Fire"],
          [("Upgrade to Steady", 5)], most=2)
    a.add("continental", "Continental Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, 37, ["First Fire"],
          [("Upgrade to Valiant", 3)], most=8)
    # The book's table gives these Small skirmishers four bases, not three
    a.add("light", "Continental Light Infantry", INF, REG_INF, RIFLE, 4, 2, 4, 2, 31,
          ["Sharpshooters", "Skirmishers", "Small"], most=4, stands=4)
    a.add("state", "State Infantry", INF, REG_INF, MUSKET, 6, 3, 5, 3, 32, [],
          [("Upgrade to First Fire", 1)], most=6)
    a.add("militia", "Militia", INF, IRR_INF, MUSKET, 4, 3, 5, 3, 21, ["Unreliable", "Wavering"],
          [("Remove Wavering", 6, {"removeSpecial": ["Wavering"]})], least=1)
    a.add("riflemen", "Riflemen", INF, IRR_INF, RIFLE, 4, 2, 4, 2, 28, ["Skirmishers", "Small"],
          [("Upgrade to Sharpshooters", 3)], most=4)
    a.add("indians", "Indian Warband", INF, IRR_INF, "Musket & Tomahawk", 4, 2, 4, 2, 25,
          ["Sharpshooters", "Skirmishers", "Small"], [("Upgrade to Tough Fighters", 1)], most=2)

    def mounted_militia(a):
        a.add("mounted-militia", "Mounted Militia", CAV, IRR_CAV, MUSKET, 4, 2, 5, 2, 34,
              ["Marauders", "Mounted Infantry", "Small", "Must dismount to fire"], most=2)

    light_cavalry(a, mounted_militia)
    artillery(a, howitzers=False)
    return a.build(
        "Washington's army at Epic scale: the Maryland and Delaware regiments and the Continental line, light "
        "infantry, state troops, militia and riflemen, light dragoons and mounted militia.",
        "/flags/usa-1777.svg",
        notes=[
            "Elite Continentals are units such as the Maryland and Delaware regiments at battles such as Chatterton's "
            "Hill.",
            "The army must include at least one unit of militia.",
            "Washington, if chosen, is always the army's general. Gates or Morgan may be the general for free (Morgan "
            "then as a Brigadier-General) or be bought as brigade commanders, as may Lafayette.",
        ],
    )


if __name__ == "__main__":
    for nation in (british(), continental()):
        write(nation)
