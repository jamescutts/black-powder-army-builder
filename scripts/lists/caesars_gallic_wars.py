"""Generates the Caesar's Gallic Wars army lists (Hail Caesar), src/data/supplements/caesars-gallic-wars.

    python3 scripts/lists/caesars_gallic_wars.py

Six lists, from the book's chapter on the armies (pages 11-21): the Republican Roman army of the Gallic Wars, with
its auxiliaries, and the Helvetii, Gauls, Belgae, Britons and Germani. Every division has a commander of
Leadership 8 at no cost; the general may be raised to Leadership 9 for 25 points, and the Celtic armies may take one
Druid, who leads a division as its commander (page 16).

The book's army composition is kept as shares of the army's units: "at least" shares as one kind of unit allowed
per so many of another (unitRatioCaps), "up to" shares as a fraction of the army's units, rounding up
(armyUnitCaps). Wagons and baggage are for the optional baggage rule (page 8) and aren't counted in the shares.

Flags (public/flags): SPQR is reused; the Helvetii's torc, the Gallic boar standard, the Belgic coin horse, the
Uffington white horse for the Britons and the Germani's stag are drawn for the site.
"""

import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "src/data/supplements/caesars-gallic-wars"
OUT = SUPPLEMENT / "nations"

ANY = 99
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}

SWORDS = "Swords & javelins"


class Army:
    """One list's units and limits, gathered as they're declared"""

    def __init__(self, p):
        self.p = p
        self.units = []
        self.foot, self.horse, self.guns, self.baggage = [], [], [], []
        self.light, self.medium, self.heavy = [], [], []
        self.unit_caps = []
        self.ratio_caps = []

    def ids(self, *keys):
        return [self.p + k for k in keys]

    def add(self, key, name, cat, kind, arm, cl, su, sr, lr, mo, st, rules, pts):
        u = {"id": self.p + key, "name": name, "category": cat, "type": kind, "armament": arm, "clash": str(cl),
             "sustained": str(su), "shortRange": str(sr), "longRange": str(lr), "morale": str(mo), "stamina": str(st)}
        if rules:
            u["special"] = list(rules)
        u["cost"] = pts
        self.units.append(u)
        {"Infantry": self.foot, "Cavalry": self.horse, "Artillery": self.guns, "Support": self.baggage}[cat].append(u["id"])
        weight = kind.split()[0].lower()
        if cat in ("Infantry", "Cavalry") and weight in ("light", "medium", "heavy"):
            getattr(self, weight).append(u["id"])
        return u["id"]

    def all(self):
        """The units the book's shares count: everything but the baggage"""
        return self.foot + self.horse + self.guns

    # ─── The army's composition ───

    def at_least(self, per, cap, frac, per_noun, cap_noun):
        """
        At least `frac` of (per + cap) must be `per`: so up to `each` of `cap` per `ratio` of `per`, e.g. three
        quarters infantry → one other unit per three infantry units
        """
        r = (1 - Fraction(frac)) / Fraction(frac)
        each, ratio = r.numerator, r.denominator
        self.ratio_caps.append({
            "capUnitIds": cap, "perUnitIds": per, "ratio": ratio, "each": each,
            "perLabel": per_noun[0] if ratio == 1 else f"{WORDS[ratio]} {per_noun[1]}",
            "label": cap_noun[0] if each == 1 else cap_noun[1],
        })

    def up_to(self, cap, of, frac, label, of_label):
        self.unit_caps.append({"unitIds": cap, "share": {"of": of, "fraction": float(Fraction(frac)),
                                                         "ofLabel": of_label}, "label": label})

    def infantry(self, frac):
        """At least `frac` of the army's units must be infantry"""
        self.at_least(self.foot, self.horse + self.guns, frac, ("infantry unit", "infantry units"),
                      ("unit other than infantry", "units other than infantry"))

    def light_troops(self, frac):
        """At least `frac` of the army's units must be light infantry or light cavalry"""
        light = self.light
        self.at_least(light, [u for u in self.all() if u not in light], frac,
                      ("light infantry or light cavalry unit", "light infantry or light cavalry units"),
                      ("unit other than light troops", "units other than light troops"))

    def shares(self, medium, cavalry, heavy):
        """The book's "up to" shares of the army: medium troops, any cavalry, heavy troops"""
        self.up_to(self.medium, self.all(), medium, "medium infantry or medium cavalry", "units in the army")
        self.up_to(self.horse, self.all(), cavalry, "cavalry", "units in the army")
        self.up_to(self.heavy, self.all(), heavy, "heavy infantry or heavy cavalry", "units in the army")


# ─── Shared entries ─────────────────────────────────────────────────────────────────────────────────────────────

def wagons(a):
    return a.add("wagons", "Wagons and baggage", "Support", "Baggage", "-", 3, 1, 1, 0, 0, 6,
                 ["See the optional baggage rule (page 8)"], 11)


def light_infantry(a, javelins_pts, javelin_rules):
    a.add("light-infantry-javelins", "Light infantry with javelins", "Infantry", "Light infantry", "Javelins", 5, 5, 3, 0, "6+", 6,
          javelin_rules, javelins_pts)
    a.add("light-infantry-slings", "Light infantry with slings", "Infantry", "Light infantry", "Slings", 4, 4, 3, 3, "6+", 6, [],
          21)
    a.add("light-infantry-bows", "Light infantry with bows", "Infantry", "Light infantry", "Bows", 4, 4, 3, 3, "6+", 6, [], 21)


def warbands(a, medium, heavy, fanatic):
    """The tribes' warbands: each (points, rules)"""
    a.add("medium-warband", "Medium infantry warband", "Infantry", "Medium infantry", SWORDS, 9, 6, 2, 0, "5+", 6,
          medium[1], medium[0])
    a.add("heavy-warband", "Heavy infantry warband", "Infantry", "Heavy infantry", SWORDS, 9, 7, 2, 0, "4+", 6,
          heavy[1], heavy[0])
    a.add("fanatic-warband", "Medium infantry fanatic warband", "Infantry", "Medium infantry", SWORDS, 9, 6, 2, 0,
          "5+", 6, fanatic[1], fanatic[0])


def cavalry(a, light, medium, heavy):
    """The tribes' horsemen: each (points, rules)"""
    a.add("light-cavalry", "Light cavalry", "Cavalry", "Light cavalry", "Javelins", 7, 5, 3, 0, "6+", 6, light[1],
          light[0])
    a.add("medium-cavalry", "Medium cavalry", "Cavalry", "Medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6, medium[1],
          medium[0])
    a.add("heavy-cavalry", "Heavy cavalry", "Cavalry", "Heavy cavalry", "Spears", 9, 6, 3, 0, "4+", 6, heavy[1],
          heavy[0])


# ─── Commanders and divisions ───────────────────────────────────────────────────────────────────────────────────

DRUID = {
    "label": "Druid (Leadership 8)",
    "name": "Druid",
    "cost": 50,
    "staffRating": 8,
    "role": "division",
    "special": [
        "The Gods are Watching!: when a unit in his division is shaken, he may order it to stand fast, testing as "
        "normal; if it succeeds, the unit discards all but one of its casualty markers and may make one move "
        "forward",
    ],
}


def commander(a, druid):
    variants = [
        {"label": "Commander (Leadership 8)", "cost": 0, "staffRating": 8},
        {"label": "General (Leadership 9)", "cost": 25, "staffRating": 9, "role": "general"},
    ]
    if druid:
        variants.append(DRUID)
    return {"id": a.p + "commander", "name": "Division Commander", "category": "Command", "type": "Command",
            "armament": "-", "variants": variants}


def division(a):
    slots = [{"label": "Infantry", "unitIds": a.foot, "min": 0, "max": ANY},
             {"label": "Cavalry", "unitIds": a.horse, "min": 0, "max": ANY}]
    if a.guns:
        slots.append({"label": "Artillery", "unitIds": a.guns, "min": 0, "max": ANY})
    slots.append({"label": "Wagons and baggage", "unitIds": a.baggage, "min": 0, "max": ANY})
    return {"id": a.p + "division", "name": "Division", "min": 1, "max": 20, "commanderUnitId": a.p + "commander",
            "slots": slots}


COMMON = {
    "unitNouns": {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Artillery": ["unit", "units"],
                  "Support": ["wagon", "wagons"]},
    "generalLeadsBrigade": True,
    "upgradesModelled": True,
}

ORG = "Each division has a commander of Leadership 8, at no cost; the army's general may be raised to Leadership 9 for 25 points."
DRUID_NOTE = ("One Druid may lead a division as its commander, for 50 points: The Gods are Watching! lets him stand "
              "a shaken unit of his division fast (page 16).")
BAGGAGE = ("Wagons and baggage are for the optional baggage rule (page 8): units within 6\" of the baggage train add "
           "+1 to their Morale Saves, if all the players agree. They aren't counted in the army's shares.")
SHARES = ("The book's shares of the army are checked as you build: \"at least\" shares as so many other units per "
          "unit of that kind, \"up to\" shares as a fraction of the army's units, rounding up.")
LIGHT_TROOPS = ("The book's light infantry may skirmish, and where an order of battle gives light infantry with "
                "javelins, they may have bows or slings instead (page 16).")


def nation(a, nid, name, blurb, flag, druid, composition, notes=(), special=None):
    n = {
        "id": nid,
        "flagFile": f"/flags/{flag}.svg",
        "name": name,
        "blurb": blurb,
        "units": [commander(a, druid), *a.units],
        "brigades": [division(a)],
        "unitRatioCaps": a.ratio_caps,
        "armyUnitCaps": a.unit_caps,
        **COMMON,
        "notes": [ORG, *([DRUID_NOTE] if druid else []), composition, *notes, BAGGAGE, SHARES],
    }
    if special:
        n["specialRules"] = special
    return n


# ─── Republican Roman Army of the Gallic Wars (pages 11-12) ─────────────────────────────────────────────────────

def roman():
    a = Army("cgw-ro-")
    legion = [
        a.add("legionaries", "Legionary heavy infantry", "Infantry", "Heavy infantry", "Swords & pila", 7, 7, 3, 0,
              "4+", 6, ["Drilled", "Elite 4+"], 32),
        a.add("raw-legionaries", "Raw legionary heavy infantry", "Infantry", "Heavy infantry", "Swords & pila", 6, 6,
              3, 0, "4+", 6, ["Drilled"], 27),
    ]
    a.add("ala", "Ala (legionary cavalry)", "Cavalry", "Light cavalry", "Spears & javelins", 7, 5, 3, 0, "6+", 6, [],
          16)
    a.add("scorpion", "Scorpion bolt thrower", "Artillery", "Light artillery", "Bolt thrower", 1, 1, 2, 2, 0, 3, [], 9)
    a.add("ballista", "Ballista bolt thrower", "Artillery", "Medium artillery", "Bolt thrower", 1, 1, 0, 3, 0, 3,
          ["Counts as light artillery for morale (-1 Morale Save modifier)"], 10)
    a.add("onager", "Onager stone thrower", "Artillery", "Medium artillery", "Stone thrower", 1, 1, 0, 2, 0, 3,
          ["Bombards defences as heavy artillery, adding +1 to its Long Range value"], 10)
    aux = [
        a.add("italic-heavy", "Italic heavy infantry", "Infantry", "Heavy infantry", "Swords & pila", 7, 7, 3, 0,
              "4+", 6, [], 26),
        a.add("italic-medium", "Italic medium infantry", "Infantry", "Medium infantry", "Swords & pila", 7, 6, 3, 0,
              "5+", 6, [], 24),
        a.add("medium-warband", "Medium infantry warband", "Infantry", "Medium infantry", SWORDS, 9, 6, 2, 0, "5+",
              6, [], 25),
        a.add("heavy-warband", "Heavy infantry warband", "Infantry", "Heavy infantry", SWORDS, 9, 7, 2, 0, "4+", 6,
              [], 27),
        a.add("light-infantry-javelins", "Light infantry with javelins", "Infantry", "Light infantry", "Javelins", 5, 5, 3, 0,
              "6+", 6, [], 20),
        a.add("light-infantry-slings", "Light infantry with slings", "Infantry", "Light infantry", "Slings", 4, 4, 3, 3, "6+", 6,
              [], 21),
        a.add("light-infantry-bows", "Light infantry with bows", "Infantry", "Light infantry", "Bows", 4, 4, 3, 3, "6+", 6, [],
              21),
        a.add("gallic-light-cavalry", "Gallic (Celtiberian) light cavalry", "Cavalry", "Light cavalry", "Javelins",
              7, 5, 3, 0, "6+", 6, [], 22),
        a.add("gallic-medium-cavalry", "Gallic (Celtiberian) medium cavalry", "Cavalry", "Medium cavalry", "Spears",
              8, 5, 3, 0, "5+", 6, [], 24),
        a.add("gallic-heavy-cavalry", "Gallic (Celtiberian) heavy cavalry", "Cavalry", "Heavy cavalry", "Spears",
              9, 6, 3, 0, "4+", 6, [], 27),
        a.add("german-light-cavalry", "German light cavalry", "Cavalry", "Light cavalry", "Javelins", 7, 5, 3, 0,
              "6+", 6, ["Wild Fighters (3 re-rolls)"], 25),
        a.add("german-medium-cavalry", "German medium cavalry", "Cavalry", "Medium cavalry", "Javelins", 8, 5, 3, 0,
              "5+", 6, ["Wild Fighters (3 re-rolls)"], 27),
        a.add("german-heavy-cavalry", "German heavy cavalry", "Cavalry", "Heavy cavalry", "Javelins", 9, 6, 3, 0,
              "4+", 6, ["Wild Fighters (3 re-rolls)"], 30),
        a.add("numidian-light-cavalry", "Numidian light cavalry", "Cavalry", "Light cavalry", "Javelins", 7, 5, 3, 0,
              "6+", 6, ["Feigned Flight"], 25),
    ]
    wagons(a)
    a.infantry(Fraction(3, 4))
    a.at_least(legion, [f for f in a.foot if f not in legion], Fraction(1, 2),
               ("Roman legionary unit", "Roman legionary units"),
               ("infantry unit other than legionaries", "infantry units other than legionaries"))
    a.up_to(a.horse, a.all(), Fraction(1, 4), "cavalry", "units in the army")
    a.up_to(aux, a.all(), Fraction(1, 2), "auxiliaries", "units in the army")
    return nation(
        a, "caesars-legions", "Republican Roman",
        "Caesar's legions in Gaul, 58-50 BC: cohorts of veteran and raw legionaries, their bolt throwers, and "
        "auxiliaries from Italy, Spain, Gaul, Germany and Numidia.",
        "spqr", False,
        "At least three quarters of the army's units must be infantry, and at least half the infantry Roman "
        "legionaries. Up to a quarter of the units may be cavalry, and up to half auxiliaries (the Italic infantry, "
        "warbands, light infantry and the Gallic, German and Numidian cavalry, page 12).",
        ["A legion may be one large unit, nine regular units and a cavalry unit, or a division of four or five units "
         "for Caesar's understrength legions (page 10)."])


# ─── The tribes (pages 17-21) ───────────────────────────────────────────────────────────────────────────────────

def tribe(p, light_frac, medium, cav, heavy, infantry=Fraction(3, 4)):
    a = Army(p)
    return a, (lambda: (a.infantry(infantry), a.light_troops(light_frac), a.shares(medium, cav, heavy)))


def composition(infantry, light, medium, cav, heavy, light_what="light infantry or light cavalry"):
    return (f"At least {infantry} of the army's units must be infantry, and at least {light} light troops "
            f"({light_what}). Up to {medium} may be medium infantry or medium cavalry, up to {cav} cavalry of any "
            f"kind, and up to {heavy} heavy infantry or heavy cavalry.")


WF = lambda n: f"Wild Fighters ({n} re-roll{'s' if n > 1 else ''})"


def helvetii():
    a, compose = tribe("cgw-he-", Fraction(3, 5), Fraction(1, 4), Fraction(1, 10), Fraction(1, 10))
    warbands(a, (22, [WF(1)]), (30, ["Tough Fighters"]), (32, [WF(1), "Fanatic", "Frenzied Charge"]))
    light_infantry(a, 24, [WF(1), "Feigned Flight"])
    cavalry(a, (26, [WF(1), "Feigned Flight"]), (27, ["Tough Fighters"]), (30, ["Tough Fighters"]))
    wagons(a)
    compose()
    return nation(
        a, "helvetii", "Helvetii",
        "The Helvetii on their great migration of 58 BC, braver than the Gauls: a mass of light troops around their "
        "strongmen's heavy warriors.",
        "torc", True,
        composition("three quarters", "60%", "a quarter", "a tenth", "a tenth"))


def gauls():
    a, compose = tribe("cgw-ga-", Fraction(2, 5), Fraction(1, 3), Fraction(1, 3), Fraction(1, 4),
                       infantry=Fraction(2, 3))
    warbands(a, (28, ["Tough Fighters"]), (30, ["Tough Fighters"]), (33, ["Fanatic", "Frenzied Charge"]))
    light_infantry(a, 23, ["Feigned Flight"])
    cavalry(a, (26, [WF(1), "Feigned Flight"]), (27, ["Tough Fighters"]), (30, ["Tough Fighters"]))
    wagons(a)
    compose()
    return nation(
        a, "gauls", "Gauls",
        "The wealthiest tribes of Gaul, from the Aedui and Arverni to Vercingetorix's great rising: better equipped "
        "than their neighbours, and with cavalry better than Rome's.",
        "boar-standard", True,
        composition("two thirds", "40%", "a third", "a third", "a quarter"),
        ["The book's light troops for the Gauls are \"light infantry or cavalry\"; the builder counts light "
         "infantry and light cavalry, as the other tribes' lists give it."])


def belgae():
    a, compose = tribe("cgw-be-", Fraction(2, 5), Fraction(1, 4), Fraction(1, 3), Fraction(1, 5))
    warbands(a, (30, [WF(2), "Tough Fighters"]), (32, [WF(2), "Tough Fighters"]),
             (33, [WF(2), "Fanatic", "Frenzied Charge"]))
    light_infantry(a, 25, [WF(2), "Feigned Flight"])
    cavalry(a, (26, [WF(2), "Feigned Flight"]), (29, [WF(2), "Tough Fighters"]), (32, [WF(2), "Tough Fighters"]))
    wagons(a)
    compose()
    return nation(
        a, "belgae", "Belgae",
        "The Belgae, bravest of the Gauls in Caesar's telling, from the Axona and the Sabis to Ambiorix's revolt: "
        "well equipped from their own lands' riches.",
        "belgic-horse", True,
        composition("three quarters", "40%", "a quarter", "a third", "a fifth"))


def britons():
    a, compose = tribe("cgw-br-", Fraction(3, 5), Fraction(1, 4), Fraction(1, 10), Fraction(1, 10))
    warbands(a, (28, [WF(3)]), (30, ["Tough Fighters"]), (34, [WF(3), "Fanatic", "Frenzied Charge"]))
    light_infantry(a, 23, ["Feigned Flight"])
    chariots = a.add("chariots", "British light chariots", "Cavalry", "Light chariots", "Javelins", 6, 5, 4, 0,
                     "4+", 6, ["Feigned Flight"], 27)
    cavalry(a, (25, ["Feigned Flight"]), (27, ["Tough Fighters"]), (30, ["Tough Fighters"]))
    wagons(a)
    compose()
    a.up_to([chariots], a.horse, Fraction(1, 2), "chariots", "cavalry units")
    return nation(
        a, "britons", "Britons",
        "The Britons who met Caesar on the beaches in 55 BC and behind Cassivellaunus in 54 BC: masters of hit and "
        "run, with their light chariots.",
        "uffington-horse", True,
        composition("three quarters", "60%", "a quarter", "a tenth", "a tenth") + " Up to half the cavalry may be "
        "chariots, which count as light troops.",
        ["Caesar mentions Britons fighting beside his enemies in Gaul: British infantry or cavalry may be allies to "
         "Gallic and Belgic armies (page 20)."])


def germani():
    a, compose = tribe("cgw-ge-", Fraction(3, 5), Fraction(1, 4), Fraction(1, 3), Fraction(1, 10))
    warbands(a, (31, [WF(3), "Tough Fighters"]), (33, [WF(3), "Tough Fighters"]),
             (34, [WF(3), "Fanatic", "Frenzied Charge"]))
    light_infantry(a, 26, [WF(3), "Feigned Flight"])
    cavalry(a, (28, [WF(3), "Feigned Flight"]), (30, [WF(3), "Tough Fighters"]), (33, [WF(3), "Tough Fighters"]))
    wagons(a)
    compose()
    return nation(
        a, "germani", "Germani",
        "Ariovistus' Suebi and the tribes across the Rhine: wild fighters on foot and on horse, their cavalry more "
        "feared than the Gauls'.",
        "stag", False,
        composition("three quarters", "60%", "a quarter", "a third", "a tenth"))


SUPPLEMENT_JSON = {
    "id": "caesars-gallic-wars",
    "ruleset": "hail-caesar",
    "name": "Caesar's Gallic Wars",
    "blurb": "Hail Caesar supplement covering Caesar's conquest of Gaul, 58-50 BC, year by year, from the Helvetii to "
             "Alesia.",
    "year": -58,
    "link": {
        "label": "Caesar's Gallic Wars at Warlord Games",
        "url": "https://store.warlordgames.com/products/caesars-gallic-wars-hail-caesar-supplement",
    },
}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    for n in [roman(), helvetii(), gauls(), belgae(), britons(), germani()]:
        write(OUT / f"{n['id']}.json", n)
