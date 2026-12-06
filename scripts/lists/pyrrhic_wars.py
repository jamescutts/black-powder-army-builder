"""Generates The Pyrrhic Wars army lists (Hail Caesar), src/data/supplements/the-pyrrhic-wars.

    python3 scripts/lists/pyrrhic_wars.py

Twelve lists, in the book's four parts: the wars in Greece (Macedonian Successors, Early Epirote, Southern Illyrian
Kingdoms, pages 18-23), Italy (Pyrrhus in Italy, Republican Roman, Magna Graecia, Southern & Central Italian, pages
42-49), Sicily (Sicilian Pyrrhic, Carthaginian, Syracusan, pages 62-67) and the last campaigns (Late Pyrrhic,
Antigonid, pages 90-93). Every army is divisions of four or more units (skirmishers not counted), each led by a
commander of Leadership 8; the general may be raised to Leadership 9, and four of the lists may be led by Pyrrhus
himself (page 17).

The book's army composition is kept as shares of the army's units: "at least" shares as one kind of unit allowed
per so many of another (unitRatioCaps), "up to" shares as a fraction of all the army's units, rounding up
(armyUnitCaps). An upgrade that changes a unit's profile (kontos, small units, heavier armour) swaps it for that
profile at its points; one that only adds a rule adds it.

Flags (public/flags) are drawn for the site from the peoples' own emblems: the Vergina sun, Epirus' thunderbolt of
Zeus, the Illyrian star, SPQR, Taras' trident, the Samnite triple-disc breastplate, the sign of Tanit, the
Sicilian triskeles and the Antigonid shield.
"""

import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "src/data/supplements/the-pyrrhic-wars"
OUT = SUPPLEMENT / "nations"

ANY = 99
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}


# ─── Units ──────────────────────────────────────────────────────────────────────────────────────────────────────

def kind_of(name, mo, st, cat):
    """Its type, as the book's names and saves give it: "Heavy infantry", "Light cavalry (small)", "Skirmishers" """
    n = name.lower()
    if cat == "Support":
        return "Elephants"
    if cat == "Artillery":
        return "Artillery"
    if "skirmisher" in n:
        k = "Skirmishers"
    else:
        weight = next((w for w in ("heavy", "medium", "light") if w in n), None)
        weight = weight or {"4+": "heavy", "5+": "medium"}.get(str(mo), "light")
        k = f"{weight.capitalize()} {'cavalry' if cat == 'Cavalry' else 'infantry'}"
    return k + (" (small)" if st == 4 else "")


def make_unit(p, key, name, arm, cl, su, sr, lr, mo, st, rules, pts, kind=None):
    n = name.lower()
    cat = ("Support" if "elephant" in n else "Artillery" if "artillery" in n or "gastraphetes" in n or "onager" in n
           else "Cavalry" if "cavalry" in n else "Infantry")
    u = {"id": p + key, "name": name, "category": cat, "type": kind or kind_of(name, mo, st, cat), "armament": arm,
         "clash": str(cl), "sustained": str(su), "shortRange": str(sr), "longRange": str(lr), "morale": str(mo),
         "stamina": str(st)}
    special = [*rules, *(["Small"] if st == 4 and cat != "Artillery" else [])]
    if special:
        u["special"] = special
    u["cost"] = pts
    return u


class Army:
    """One list's units, upgrades and limits, gathered as they're declared"""

    def __init__(self, p):
        self.p = p
        self.units = []
        self.options = []
        self.foot, self.skirm, self.horse, self.other = [], [], [], []
        self.unit_caps = []
        self.ratio_caps = []

    def id(self, key):
        return self.p + key

    def ids(self, *keys):
        return [self.p + k for k in keys]

    def add(self, key, name, arm, cl, su, sr, lr, mo, st, rules, pts, kind=None, max=None):
        """A unit to buy, in the division slot its kind belongs in; `max` for the book's "up to N units" """
        u = make_unit(self.p, key, name, arm, cl, su, sr, lr, mo, st, rules, pts, kind)
        self.units.append(u)
        if u["category"] == "Cavalry":
            self.horse.append(u["id"])
        elif u["category"] in ("Support", "Artillery"):
            self.other.append(u["id"])
        elif u["type"].startswith("Skirmishers"):
            self.skirm.append(u["id"])
        else:
            self.foot.append(u["id"])
        if max is not None:
            self.unit_caps.append({"unitIds": [u["id"]], "max": max, "label": unit_label(u, max)})
        return u["id"]

    def profile(self, key, base_key, name=None, arm=None, pts=None, rules=None, **stats):
        """A unit's other profile, reached by an upgrade (kontos, heavier armour, a small unit): only by swapping"""
        base = next(u for u in self.units if u["id"] == self.id(base_key))
        u = {**base, "id": self.id(key)}
        if name:
            u["name"] = name
        if arm:
            u["armament"] = arm
        for k, v in stats.items():
            u[{"sr": "shortRange", "mo": "morale", "cl": "clash", "su": "sustained", "st": "stamina"}[k]] = str(v)
        if rules is not None:
            u["special"] = [*rules, *(["Small"] if u["stamina"] == "4" else [])]
            if not u["special"]:
                del u["special"]
        else:
            u["special"] = [r for r in base.get("special", []) if r != "Small"] + (["Small"] if u["stamina"] == "4" else [])
        u["type"] = kind_of(u["name"], u["morale"], int(u["stamina"]), u["category"])
        if base["type"].startswith("Skirmishers"):
            u["type"] = "Skirmishers" + (" (small)" if u["stamina"] == "4" else "")
        u.pop("cost")
        u["cost"] = pts
        self.units.append(u)
        return u["id"]

    def kontos(self, base_key, sr="3/0", plus=3):
        """The book's "equip with kontos, changing Short Range to 3/0 and gaining Kontos" """
        base = next(u for u in self.units if u["id"] == self.id(base_key))
        rules = [r for r in base.get("special", []) if r != "Small"] + ["Kontos"]
        return self.profile(base_key + "-kontos", base_key, name=f"{base['name']} with kontos", arm="Kontos",
                            pts=base["cost"] + plus, rules=rules, sr=sr)

    def upgrade(self, oid, label, keys, cost=None, add=None, remove=None, swap=None, group=None, limit=None):
        o = {"id": oid, "label": label, "appliesTo": self.ids(*keys)}
        if cost is not None:
            o["cost"] = cost
        if add:
            o["addSpecial"] = add
        if remove:
            o["removeSpecial"] = remove
        if swap:
            o["swapTo"] = {self.id(a): self.id(b) for a, b in swap.items()}
        if group:
            o["group"] = group
        if limit:
            o["limit"] = limit
        self.options.append(o)

    def half_of(self, *keys):
        """Up to half of these units, across the army"""
        return {"armyWide": True, "share": {"unitIds": self.ids(*keys), "fraction": 0.5}}

    # ─── The army's composition ───

    def at_least(self, per, cap, frac, per_noun, cap_noun):
        """
        At least `frac` of (per + cap) must be `per`: so up to each `cap` per `ratio` of `per`, e.g. two thirds
        infantry → one other unit per two infantry units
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
        """At least `frac` of the army's units must be infantry other than skirmishers"""
        self.at_least(self.foot, self.skirm + self.horse + self.other, frac,
                      ("infantry unit (not skirmishers)", "infantry units (not skirmishers)"),
                      ("other unit (skirmishers, cavalry, elephants or artillery)",
                       "other units (skirmishers, cavalry, elephants or artillery)"))

    def foot_share(self, keys, frac, what):
        """At least `frac` of the non-skirmisher infantry must be `what`, e.g. pike-armed phalanx"""
        mine = self.ids(*keys)
        self.at_least(mine, [f for f in self.foot if f not in mine], frac, (f"{what} unit", f"{what} units"),
                      (f"infantry unit other than {what}", f"infantry units other than {what}"))

    def cavalry(self, frac):
        self.up_to(self.horse, self.all(), frac, "cavalry", "units in the army")

    def light_cavalry(self, keys, at_least):
        """At least half the cavalry must be light cavalry, or (Late Pyrrhic, Antigonid) no more than half may be"""
        light = self.ids(*keys)
        rest = [h for h in self.horse if h not in light]
        if at_least:
            self.at_least(light, rest, Fraction(1, 2), ("light cavalry unit", "light cavalry units"),
                          ("cavalry unit other than light cavalry", "cavalry units other than light cavalry"))
        else:
            self.up_to(light, self.horse, Fraction(1, 2), "light cavalry", "cavalry units")

    def elephants(self, key="elephants", tenth=False, max=None):
        if tenth:
            self.up_to(self.ids(key), self.all(), Fraction(1, 10), "elephants", "units in the army")
        else:
            self.unit_caps.append({"unitIds": self.ids(key), "max": max, "label": "elephant unit" if max == 1
                                   else "elephant units"})

    def artillery(self, light, other, max):
        self.unit_caps.append({"unitIds": self.ids(light, other), "max": max, "label": "artillery units"})
        self.at_least(self.ids(light), self.ids(other), Fraction(1, 2), ("light artillery unit", ""),
                      ("medium artillery unit", ""))

    def missile_skirmishers(self, missile, of, label="units of skirmishers with slings"):
        """Up to half the skirmishers may have slings (or slings and bows)"""
        self.up_to(self.ids(*missile), self.ids(*of), Fraction(1, 2), label, "skirmisher units")

    def all(self):
        return self.foot + self.skirm + self.horse + self.other


def unit_label(u, n):
    noun = "unit" if n == 1 else "units"
    return f"{noun} of {u['name']}"


# ─── Shared entries ─────────────────────────────────────────────────────────────────────────────────────────────

def skirmishers(a, name="Skirmishers", key="skirmishers"):
    return a.add(key, name, "Javelins", 3, 2, 2, 0, 0, 4, [], 11)


def slingers(a, name="Skirmishers with slings", key="slingers"):
    return a.add(key, name, "Slings", 2, 2, 2, 2, 0, 4, ["Slings"], 12)


def archers(a, name="Skirmishers with bows", key="archers", max=None):
    return a.add(key, name, "Bows", 2, 2, 2, 2, 0, 4, [], 12, max=max)


def elephants(a):
    return a.add("elephants", "Elephants with javelin-armed crew", "Javelins", 4, 3, 1, 0, "4+", 6, ["Elephant"], 23)


def epirote_phalangites(a, pts=32, rules=("Phalanx", "Pikes"), name="Epirote phalangites"):
    return a.add("phalangites", name, "Pikes", 7, 7, "3/0", 0, "4+", 6, list(rules), pts)


def greek_hoplites(a, name="Greek mercenary hoplites", pts=32, rules=("Phalanx", "Long Spears"), key="hoplites"):
    return a.add(key, name, "Long spears", 7, 7, "3/0", 0, "4+", 6, list(rules), pts)


def peloponnesians(a, key="hoplites", group=None):
    a.upgrade("peloponnesians", "Peloponnesian mercenary hoplites", [key], cost=3, add=["Drilled"], group=group)


def light_infantry(a, key, name, arm="Javelins", small=True, small_option=False, pts=20):
    """Light infantry, with the book's small unit as an entry of its own, or as its "Field as Small Unit" upgrade"""
    a.add(key, name, arm, 5, 5, 3, 0, "6+", 6, [], pts)
    if small and not small_option:
        a.add(key + "-small", name, arm, 3, 3, 2, 0, "6+", 4, [], pts - 7)
    if small_option:
        a.profile(key + "-small", key, pts=pts - 7, cl=3, su=3, sr=2, st=4)
        a.upgrade(key + "-small", "Small unit", [key], swap={key: key + "-small"}, group="size")


def italian_medium(a, key, name, arm="Spears", small=True):
    a.add(key, name, arm, 6, 6, 3, 0, "5+", 6, [], 23)
    if small:
        a.add(key + "-small", name, arm, 4, 4, 2, 0, "5+", 4, [], 16)


def epirote_cavalry(a, rules=("Drilled", "Elite"), kontos=True, heavy_max=None, arm="Spears & javelins",
                    medium=True, med_pts=33, heavy_pts=36):
    if medium:
        a.add("medium-cavalry", "Epirote medium cavalry", arm, 8, 5, 3, 0, "5+", 6, list(rules), med_pts)
    a.add("heavy-cavalry", "Epirote heavy cavalry", arm, 9, 6, 3, 0, "4+", 6, list(rules), heavy_pts, max=heavy_max)


def thessalian_cavalry(a):
    return a.add("thessalian-cavalry", "Thessalian medium cavalry", "Spears & javelins", 8, 5, 3, 0, "5+", 6,
                 ["Drilled"], 30)


# ─── Commanders and divisions ───────────────────────────────────────────────────────────────────────────────────

PYRRHUS = {
    "label": "Pyrrhus of Epirus (Leadership 10)",
    "name": "Pyrrhus of Epirus",
    "cost": 50,
    "staffRating": 10,
    "role": "general",
    "famous": True,
    "special": [
        "Fighting Value 4",
        "I'll Make Them Brave: once a game he may give a rally order as a division order, without moving to join "
        "a unit",
    ],
}


def commander(a, general9="General", pyrrhus=False):
    variants = [
        {"label": "Commander (Leadership 8)", "cost": 0, "staffRating": 8,
         "special": ["Fighting Value 2, or 3 as the army's general"]},
        {"label": f"{general9} (Leadership 9)", "cost": 25, "staffRating": 9, "role": "general",
         "special": ["Fighting Value 3"]},
    ]
    if pyrrhus:
        variants.append(PYRRHUS)
    return {"id": a.id("commander"), "name": "Division Commander", "category": "Command", "type": "Command",
            "armament": "-", "variants": variants}


def division(a):
    """Four or more units that aren't skirmishers, and up to half as many skirmishers as other infantry"""
    slots = [
        {"label": "Infantry", "unitIds": a.foot, "min": 0, "max": ANY},
        {"label": "Skirmishers", "unitIds": a.skirm, "min": 0, "max": ANY},
        {"label": "Cavalry", "unitIds": a.horse, "min": 0, "max": ANY},
    ]
    counted = [0, 2]
    if a.other:
        slots.append({"label": "Elephants and artillery" if len(a.other) > 1 else "Elephants",
                      "unitIds": a.other, "min": 0, "max": ANY})
        counted.append(3)
    return {
        "id": a.id("division"),
        "name": "Division",
        "min": 1,
        "max": 20,
        "commanderUnitId": a.id("commander"),
        "slots": slots,
        "maxBattalions": {"max": ANY, "min": 4, "countSlotIndices": counted, "noun": "units other than skirmishers"},
        "atLeastAsMany": {"unitIds": a.foot, "asUnitIds": a.skirm, "ratio": 2,
                          "label": "Up to half as many skirmishers as other infantry in the division"},
        "options": a.options,
    }


COMMON = {
    "unitNouns": {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Support": ["unit", "units"],
                  "Artillery": ["unit", "units"]},
    "generalLeadsBrigade": True,
    "upgradesModelled": True,
}

ORG = [
    "Each division needs at least four units other than skirmishers and a commander (Leadership 8, Fighting "
    "Value 2), and may hold up to half as many skirmishers as other infantry.",
]
GENERAL = "One commander is the army's general, with Fighting Value 3; he may be raised to Leadership 9 for 25 points."
WITH_PYRRHUS = "Or the army may be led by Pyrrhus himself, for 50 points (page 17)."
SHARES = ("The book's shares of the army are checked as you build: \"at least\" shares as so many other units per "
          "unit of that kind, \"up to\" shares as a fraction of the army's units, rounding up.")


def nation(a, nid, name, blurb, flag, cmd, notes, special=None):
    n = {
        "id": nid,
        "flagFile": f"/flags/{flag}.svg",
        "name": name,
        "blurb": blurb,
        "units": [cmd, *a.units],
        "brigades": [division(a)],
        "unitRatioCaps": a.ratio_caps,
        "armyUnitCaps": a.unit_caps,
        **COMMON,
        "notes": [*ORG, *notes, SHARES],
    }
    if special:
        n["specialRules"] = special
    return n


# ─── Macedonian Successors (pages 18-19) ────────────────────────────────────────────────────────────────────────

def macedonian():
    a = Army("ms-")
    a.add("phalangites", "Macedonian phalangites", "Pikes", 7, 7, "3/0", 0, "4+", 6, ["Phalanx", "Pikes"], 32)
    greek_hoplites(a, "Mercenary hoplites", rules=("Elite", "Long Spears"))
    a.add("light-infantry", "Light infantry", "Spears & javelins", 5, 5, 3, 0, "6+", 6, [], 20)
    a.profile("thracians", "light-infantry", name="Thracian light infantry with rhomphaia", arm="Rhomphaia",
              pts=21, rules=["Double-handed Weapons"], sr="3/0")
    a.add("light-infantry-small", "Light infantry", "Spears & javelins", 3, 3, 2, 0, "6+", 4, [], 13)
    skirmishers(a)
    slingers(a)
    archers(a)
    a.add("agema", "Agema medium cavalry", "Spears", 9, 6, 3, 0, "5+", 6, ["Drilled", "Elite"], 35)
    a.profile("agema-heavy", "agema", name="Agema heavy cavalry", pts=36, mo="4+")
    a.add("medium-cavalry", "Medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6, ["Drilled"], 30)
    a.add("light-cavalry", "Light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    elephants(a)
    a.add("oxybeles", "Light artillery oxybeles (bolt throwers)", "Bolt throwers", 1, 1, 2, 2, 0, 3, [], 15, max=2)

    a.upgrade("veterans", "Veterans", ["phalangites"], cost=3, add=["Drilled"], group="quality",
              limit=a.half_of("phalangites"))
    a.upgrade("guard", "Guard", ["phalangites"], cost=9, add=["Drilled", "Elite", "Stubborn"], group="quality",
              limit={"max": 1, "armyWide": True})
    a.upgrade("illyrians", "Illyrians", ["light-infantry"], cost=1, add=["Tough Fighters"], group="origin",
              limit=a.half_of("light-infantry"))
    a.upgrade("aetolians", "Aetolians", ["light-infantry"], cost=3, add=["Feigned Flight"], group="origin",
              limit=a.half_of("light-infantry"))
    a.upgrade("thracians", "Thracians with rhomphaia", ["light-infantry"], swap={"light-infantry": "thracians"},
              group="origin")
    a.upgrade("agrianians", "Agrianians", ["light-infantry-small"], cost=4, add=["Elite", "Marksmen"],
              limit={"max": 3, "armyWide": True})
    a.upgrade("rhodians", "Rhodian slingers", ["slingers"], cost=2, add=["Marksmen"], limit={"max": 1, "armyWide": True})
    a.upgrade("cretans", "Cretan archers", ["archers"], cost=2, add=["Marksmen"], limit={"max": 1, "armyWide": True})
    a.upgrade("agema-heavy", "Heavy cavalry", ["agema"], swap={"agema": "agema-heavy"})
    a.kontos("agema")
    a.kontos("agema-heavy")
    a.kontos("medium-cavalry")
    a.upgrade("kontos", "Kontos", ["agema", "medium-cavalry"],
              swap={"agema": "agema-kontos", "agema-heavy": "agema-heavy-kontos", "medium-cavalry": "medium-cavalry-kontos"})
    a.profile("light-cavalry-kontos", "light-cavalry", name="Light cavalry with kontos", arm="Kontos", pts=19,
              rules=["Kontos"], sr="2/0")
    a.upgrade("thessalians", "Thessalians", ["light-cavalry"], cost=2, add=["Feigned Flight"])
    a.upgrade("light-kontos", "Kontos", ["light-cavalry"], swap={"light-cavalry": "light-cavalry-kontos"},
              limit={"max": 1, "armyWide": True})

    a.infantry(Fraction(2, 3))
    a.foot_share(["phalangites"], Fraction(1, 2), "pike phalanx")
    a.cavalry(Fraction(1, 3))
    a.elephants(tenth=True)
    a.missile_skirmishers(["slingers", "archers"], ["skirmishers", "slingers", "archers"],
                          "units of skirmishers with slings or bows")

    return nation(a, "macedonian-successors", "Macedonian Successors",
                  "The kingdoms of Alexander's successors: the pike phalanx and the Companion cavalry of Demetrius, "
                  "Lysimachus and Pyrrhus' other rivals.",
                  "vergina-sun", commander(a), [
                      GENERAL,
                      "At least two thirds of the army's units must be infantry other than skirmishers, and at least "
                      "half of those pike phalanx. Up to a third may be cavalry, and one in ten elephants.",
                      "Up to half the phalangites may be veterans (+3), and one unit guard (+9).",
                      "Up to half the skirmishers may have slings or bows.",
                      "The Agema and the medium cavalry take the kontos all or none: every unit of the kind, or none.",
                  ])


# ─── Early Epirote (pages 20-21) ────────────────────────────────────────────────────────────────────────────────

def early_epirote():
    a = Army("ee-")
    epirote_phalangites(a)
    greek_hoplites(a)
    a.add("light-infantry", "Epirote light infantry", "Spears & javelins", 5, 5, 3, 0, "6+", 6, [], 20)
    a.add("light-infantry-small", "Epirote light infantry", "Spears & javelins", 3, 3, 2, 0, "6+", 4, [], 13)
    a.add("aetolians", "Aetolian light infantry", "Spears & javelins", 5, 5, 3, 0, "6+", 6, ["Feigned Flight"], 23)
    a.add("illyrians", "Illyrian light infantry", "Spears & javelins", 5, 3, 3, 0, "6+", 6, ["Tough Fighters"], 21)
    skirmishers(a)
    slingers(a)
    epirote_cavalry(a)
    thessalian_cavalry(a)
    a.add("illyrian-light-cavalry", "Illyrian light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4,
          ["Feigned Flight"], 19)
    a.add("thessalian-light-cavalry", "Thessalian light cavalry", "Kontos", 5, 3, "2/0", 0, "6+", 4, ["Kontos"], 19)
    elephants(a)

    a.upgrade("veterans", "Veterans", ["phalangites"], cost=3, add=["Drilled"], limit=a.half_of("phalangites"))
    keys = ["medium-cavalry", "heavy-cavalry", "thessalian-cavalry"]
    for k in keys:
        a.kontos(k)
    a.upgrade("kontos", "Kontos", keys, swap={k: k + "-kontos" for k in keys})

    a.infantry(Fraction(2, 3))
    a.foot_share(["phalangites"], Fraction(1, 2), "pike phalanx")
    a.cavalry(Fraction(1, 3))
    a.elephants(tenth=True)
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers"])

    return nation(a, "early-epirote", "Early Epirote",
                  "Pyrrhus' early wars against Demetrius, Lysimachus and the Illyrians: Epirote phalangites and "
                  "cavalry, with Thessalian and Illyrian horse.",
                  "epirus-thunderbolt", commander(a, pyrrhus=True), [
                      GENERAL, WITH_PYRRHUS,
                      "At least two thirds of the army's units must be infantry other than skirmishers, and at least "
                      "half of those pike phalanx. Up to a third may be cavalry, and one in ten elephants.",
                      "Up to half the phalangites may be veterans (+3), and up to half the skirmishers have slings.",
                      "The Epirote medium and heavy cavalry each take the kontos all or none: every unit of the kind, "
                      "or none.",
                  ])


# ─── Southern Illyrian Kingdoms (pages 22-23) ───────────────────────────────────────────────────────────────────

def southern_illyrian():
    a = Army("si-")
    a.add("bodyguard", "General's bodyguard heavy infantry", "Spears", 7, 7, 3, 0, "4+", 6,
          ["Stubborn", "Tough Fighters"], 28, max=1)
    a.add("nobles", "Medium infantry warrior nobility", "Spears", 6, 6, 3, 0, "5+", 6, ["Tough Fighters"], 24)
    a.add("warriors", "Light infantry tribal warriors", "Spears & javelins", 5, 5, 3, 0, "6+", 6, [], 20)
    a.add("light-infantry", "Light infantry", "Spears & javelins", 3, 3, 2, 0, "6+", 4, ["Marauders"], 15)
    a.add("levy", "Tribal levy light infantry warband", "Spears & javelins", 8, 6, 2, 0, "6+", 6, ["Levy"], 20)
    skirmishers(a)
    slingers(a)
    a.add("noble-cavalry", "Noble medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, ["Tough Fighters"], 20, max=2)
    a.add("light-cavalry", "Light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4, [], 17)

    long_spears = {}
    for k in ("bodyguard", "nobles", "warriors"):
        base = next(u for u in a.units if u["id"] == a.id(k))
        rules = [r for r in base.get("special", []) if r != "Small"] + ["Long Spears"]
        a.profile(k + "-long-spears", k, arm="Long spears", pts=base["cost"] + 3, rules=rules, sr="3/0")
        long_spears[k] = k + "-long-spears"
    a.upgrade("long-spears", "Long spears", ["bodyguard", "nobles"],
              swap={k: v for k, v in long_spears.items() if k != "warriors"})
    a.upgrade("warriors-long-spears", "Long spears", ["warriors"], swap={"warriors": "warriors-long-spears"},
              limit=a.half_of("warriors"))
    a.upgrade("warriors-tough", "Tough Fighters", ["warriors"], cost=1, add=["Tough Fighters"])
    a.upgrade("light-tough", "Tough Fighters", ["light-infantry"], cost=1, add=["Tough Fighters"],
              limit=a.half_of("light-infantry"))
    a.profile("noble-cavalry-standard", "noble-cavalry", name="Noble medium cavalry", pts=28, cl=8, su=5, sr=3, st=6)
    a.profile("chosen-cavalry", "noble-cavalry", name="Chosen noble medium cavalry", pts=31,
              rules=["Tough Fighters", "Brave"], cl=8, su=5, sr=3, st=6)
    a.upgrade("standard", "Standard-sized unit", ["noble-cavalry"], swap={"noble-cavalry": "noble-cavalry-standard"},
              group="size")
    a.upgrade("chosen", "Standard-sized and chosen", ["noble-cavalry"], swap={"noble-cavalry": "chosen-cavalry"},
              group="size", limit={"max": 1, "armyWide": True})
    a.upgrade("marksmen", "Marksmen", ["slingers"], cost=2, add=["Marksmen"], limit=a.half_of("slingers"))

    a.infantry(Fraction(4, 5))
    a.foot_share(["warriors", "light-infantry", "levy"], Fraction(1, 2), "light infantry")
    a.cavalry(Fraction(1, 5))
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers"])

    return nation(a, "southern-illyrian-kingdoms", "Southern Illyrian Kingdoms",
                  "The Hellenised Illyrian kingdoms of Dardania and the Taulantii: warrior nobles and tribal "
                  "spearmen that troubled Macedon and Epirus.",
                  "illyrian-star", commander(a), [
                      GENERAL,
                      "At least four in five of the army's units must be infantry other than skirmishers, and at "
                      "least half of those light infantry. Up to a fifth may be cavalry.",
                      "One general's bodyguard at most, and up to two units of noble cavalry; one of those, made "
                      "standard-sized, may be chosen men (Brave, +3 more).",
                      "Up to half the tribal warriors may take long spears, and up to half the skirmishers have "
                      "slings (half of those Marksmen).",
                  ])


# ─── Pyrrhus in Italy (pages 42-43) ─────────────────────────────────────────────────────────────────────────────

def pyrrhus_in_italy():
    a = Army("pi-")
    a.add("macedonian-veterans", "Macedonian veteran phalangites", "Pikes", 7, 7, "3/0", 0, "4+", 6,
          ["Drilled", "Phalanx", "Pikes", "Stubborn"], 36, max=1)
    a.add("epirote-veterans", "Epirote veteran phalangites", "Pikes", 7, 7, "3/0", 0, "4+", 6,
          ["Drilled", "Phalanx", "Pikes"], 35)
    epirote_phalangites(a)
    a.add("tarentines", "Tarentine imitation phalangites", "Pikes", 6, 6, "3/0", 0, "5+", 6,
          ["Levy", "Phalanx", "Pikes"], 26)
    greek_hoplites(a)
    a.add("citizen-hoplites", "Citizen hoplite medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6,
          ["Long Spears", "Phalanx"], 29)
    a.add("italians", "Allied Italian medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    italian_medium(a, "lucanians", "Lucanian, Apulian or Bruttian medium infantry")
    light_infantry(a, "lucanian-light", "Lucanian, Apulian or Bruttian light infantry")
    light_infantry(a, "greek-light", "Greek mercenary light infantry", small=False)
    light_infantry(a, "samnites", "Samnite light infantry", small_option=True)
    a.add("lucanian-skirmishers", "Lucanian skirmishers", "Javelins", 3, 2, 2, 0, 0, 4, [], 11)
    skirmishers(a)
    slingers(a)
    archers(a)
    epirote_cavalry(a)
    thessalian_cavalry(a)
    a.add("thessalian-light-cavalry", "Thessalian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Drilled"], 19)
    a.add("tarentine-light-cavalry", "Tarentine light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4,
          ["Drilled", "Stubborn"], 20)
    a.add("apulian-cavalry", "Apulian medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, [], 19)
    elephants(a)

    a.upgrade("peloponnesians", "Peloponnesian mercenary hoplites", ["hoplites"], cost=3, add=["Drilled"])
    a.upgrade("pila", "Pila", ["italians"], cost=3, add=["Pilum"], limit=a.half_of("italians"))
    a.upgrade("illyrians", "Illyrian mercenaries", ["greek-light"], cost=1, add=["Tough Fighters"], group="origin",
              limit={"max": 1, "armyWide": True})
    a.upgrade("aetolians", "Aetolian mercenaries", ["greek-light"], cost=3, add=["Feigned Flight"], group="origin",
              limit={"max": 1, "armyWide": True})
    a.upgrade("samnite-drilled", "Drilled", ["samnites"], cost=3, add=["Drilled"])
    a.upgrade("samnite-pila", "Pila", ["samnites"], cost=3, add=["Pilum"])
    a.upgrade("samnite-tough", "Tough Fighters", ["samnites"], cost=1, add=["Tough Fighters"])
    a.profile("heavy-skirmishers", "lucanian-skirmishers", name="Lucanian heavy skirmishers", pts=14,
              rules=["Brave"], mo="6+")
    a.upgrade("heavy-skirmishers", "Heavy skirmishers", ["lucanian-skirmishers"],
              swap={"lucanian-skirmishers": "heavy-skirmishers"}, limit={"max": 1, "armyWide": True})
    a.upgrade("cretans", "Cretan archers", ["archers"], cost=2, add=["Marksmen"], limit={"max": 1, "armyWide": True})
    keys = ["medium-cavalry", "heavy-cavalry", "thessalian-cavalry"]
    for k in keys:
        a.kontos(k)
    a.upgrade("kontos", "Kontos", keys, swap={k: k + "-kontos" for k in keys})

    a.unit_caps.append({"unitIds": a.ids("epirote-veterans"), "share": {
        "of": a.ids("epirote-veterans", "phalangites"), "fraction": 0.5, "ofLabel": "Epirote phalangite units"},
        "label": "veterans"})
    a.infantry(Fraction(1, 2))
    a.foot_share(["macedonian-veterans", "epirote-veterans", "phalangites", "tarentines"], Fraction(1, 4),
                 "pike phalanx")
    a.cavalry(Fraction(1, 2))
    a.up_to(a.ids("heavy-cavalry"), a.horse, Fraction(1, 2), "heavy cavalry", "cavalry units")
    a.elephants(tenth=True)
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers"])

    return nation(a, "pyrrhus-in-italy", "Pyrrhus in Italy",
                  "Pyrrhus' army at Heraclea and Asculum: his Epirote phalanx and elephants, with Tarentines, "
                  "Samnites and the Greek colonies' allies.",
                  "epirus-thunderbolt", commander(a, pyrrhus=True), [
                      GENERAL, WITH_PYRRHUS,
                      "At least half the army's units must be infantry other than skirmishers, and at least a quarter "
                      "of those pike phalanx. Up to half may be cavalry (no more than half of it heavy), and one in "
                      "ten elephants.",
                      "One unit of Macedonian veteran phalangites at most; up to half the Epirote phalangites may be "
                      "veterans.",
                      "Up to half the allied Italians may take pila, and up to half the skirmishers have slings.",
                      "The Epirote medium and heavy cavalry each take the kontos all or none: every unit of the kind, "
                      "or none.",
                  ])


# ─── Republican Roman (pages 44-45) ─────────────────────────────────────────────────────────────────────────────

def republican_roman():
    a = Army("rr-")
    a.add("hastati", "Hastati medium infantry", "Long spears", 4, 4, "2/0", 0, "5+", 4, ["Drilled", "Long Spears"], 20)
    a.add("hastati-heavy", "Hastati heavy infantry", "Long spears", 5, 5, "2/0", 0, "4+", 4,
          ["Drilled", "Long Spears"], 23)
    a.add("principes", "Principes medium infantry", "Long spears", 4, 4, "2/0", 0, "5+", 4,
          ["Drilled", "Long Spears"], 20)
    a.add("principes-heavy", "Principes heavy infantry", "Long spears", 5, 5, "2/0", 0, "4+", 4,
          ["Drilled", "Long Spears"], 23)
    a.add("triarii", "Triarii heavy infantry", "Long spears", 5, 5, "3/0", 0, "4+", 4,
          ["Drilled", "Elite", "Stubborn"], 25)
    a.add("italians", "Allied Italian medium infantry", "Spears & javelins", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("campanian-hoplites", "Campanian citizen hoplite medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6,
          ["Long Spears", "Phalanx"], 29)
    a.add("campanians", "Campanian medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("campanian-heavy", "Campanian heavy infantry", "Spears", 7, 7, 3, 0, "4+", 6, [], 26, max=1)
    light_infantry(a, "levy-light", "Levy light infantry")
    skirmishers(a)
    slingers(a)
    a.add("cavalry", "Roman or Allied Italian medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, [], 19)
    a.add("italian-light-cavalry", "Allied Italian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("campanian-light-cavalry", "Campanian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4,
          ["Elite", "Feigned Flight"], 21)

    a.profile("hastati-pila", "hastati-heavy", name="Hastati heavy infantry with pila", arm="Pila", pts=23,
              rules=["Drilled", "Pilum"], sr=2)
    a.upgrade("pila", "Pila instead of long spears", ["hastati-heavy"], swap={"hastati-heavy": "hastati-pila"})
    a.upgrade("valiant", "Valiant", ["triarii"], cost=2, add=["Valiant"])
    a.profile("italians-small", "italians", pts=16, cl=4, su=4, sr=2, st=4)
    a.upgrade("rorarii", "Rorarii levy", ["italians"], cost=-3, add=["Levy"])
    a.upgrade("italians-small", "Small unit", ["italians"], swap={"italians": "italians-small"})
    a.upgrade("pila-campanians", "Pila", ["campanians"], cost=3, add=["Pilum"])
    a.upgrade("equites", "Equites", ["cavalry"], cost=2, add=["Elite"], limit={"max": 1, "armyWide": True})

    legion = a.ids("hastati", "hastati-heavy", "principes", "principes-heavy", "triarii")
    a.infantry(Fraction(3, 4))
    a.at_least(legion, [f for f in a.foot if f not in legion], Fraction(1, 2),
               ("unit of hastati, principes or triarii", ""), ("other infantry unit", ""))
    for line, word in ((("hastati", "hastati-heavy"), "hastati"), (("principes", "principes-heavy"), "principes")):
        a.ratio_caps.append({"capUnitIds": a.ids("triarii"), "perUnitIds": a.ids(*line), "ratio": 2, "each": 1,
                             "perLabel": f"two units of {word}", "label": "unit of triarii"})
    a.cavalry(Fraction(1, 4))
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers"])

    return nation(a, "republican-roman", "Republican Roman",
                  "The Roman Republic of the Third Samnite War and the war with Pyrrhus: hastati, principes and "
                  "triarii, with Latin, Italian and Campanian allies.",
                  "spqr", commander(a), [
                      GENERAL,
                      "At least three quarters of the army's units must be infantry other than skirmishers, and at "
                      "least half of those hastati, principes and triarii. Up to a quarter may be cavalry.",
                      "Each unit of triarii needs two units of hastati and two of principes.",
                      "Up to half the skirmishers may have slings.",
                  ])


# ─── Magna Graecia (pages 46-47) ────────────────────────────────────────────────────────────────────────────────

def magna_graecia():
    a = Army("mg-")
    a.add("tyrant-guard", "Tyrant Guard hoplite heavy infantry", "Long spears", 7, 7, "3/0", 0, "4+", 6,
          ["Drilled", "Long Spears", "Phalanx"], 35, max=1)
    a.add("citizen-hoplites", "Citizen hoplite medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6,
          ["Long Spears", "Phalanx"], 29)
    greek_hoplites(a)
    a.add("campanians", "Campanian medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("campanian-heavy", "Campanian heavy infantry", "Spears", 7, 7, 3, 0, "4+", 6, [], 26)
    a.add("levied-citizens", "Levied citizens medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6,
          ["Levy", "Long Spears"], 23)
    a.add("tarentines", "Tarentine imitation phalangite heavy infantry", "Pikes", 6, 6, "3/0", 0, "5+", 6,
          ["Levy", "Phalanx", "Pikes"], 26)
    light_infantry(a, "light-infantry", "Light infantry")
    skirmishers(a)
    slingers(a)
    archers(a, max=1)
    a.add("light-cavalry", "Greek-style light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("campanian-nobles", "Campanian noble medium cavalry", "Spears", 5, 3, 2, 0, "6+", 4,
          ["Drilled", "Elite", "Feigned Flight"], 23, max=1)
    a.add("medium-cavalry", "Greek-style medium cavalry", "Spears & javelins", 6, 3, 2, 0, "5+", 4, [], 19)

    peloponnesians(a)
    a.upgrade("pila", "Pila", ["campanians"], cost=3, add=["Pilum"])
    a.upgrade("tarentine-cavalry", "Tarentine light cavalry", ["light-cavalry"], cost=3, add=["Drilled", "Stubborn"],
              group="origin")
    a.upgrade("campanian-cavalry", "Campanian light cavalry", ["light-cavalry"], cost=4,
              add=["Elite", "Feigned Flight"], group="origin")
    a.profile("campanian-guard", "campanian-nobles", name="Campanian Guard medium cavalry", pts=24,
              rules=["Drilled", "Elite", "Stubborn"], cl=6, mo="5+")
    a.upgrade("guard", "Campanian Guard", ["campanian-nobles"], swap={"campanian-nobles": "campanian-guard"})

    a.infantry(Fraction(2, 3))
    a.foot_share(["tyrant-guard", "citizen-hoplites", "hoplites", "tarentines"], Fraction(1, 4), "hoplites")
    a.cavalry(Fraction(1, 3))

    return nation(a, "magna-graecia", "Magna Graecia",
                  "The Greek cities of southern Italy and Sicily before Rome: Tarentum, Thurii and their neighbours, "
                  "with citizen hoplites, mercenaries and Campanian horse.",
                  "taras-trident", commander(a, "Mercenary Strategos"), [
                      "One commander is the army's general, with Fighting Value 3; he may be made a Mercenary "
                      "Strategos, Leadership 9, for 25 points.",
                      "At least three quarters of the army's units must be infantry other than skirmishers, and up to a "
                      "quarter may be cavalry; Campanian and Tarentine armies may have two thirds infantry and a third "
                      "cavalry. The builder checks the Campanian and Tarentine shares: keep to the stricter ones for "
                      "another city.",
                      "At least a quarter of the infantry (not skirmishers) must be hoplites; only Tarentines may count "
                      "imitation phalangites as hoplites, which the builder allows for any army.",
                      "One unit of Tyrant Guard, one of archers and one of Campanian noble cavalry at most.",
                  ])


# ─── Southern & Central Italian (pages 48-49) ───────────────────────────────────────────────────────────────────

def italian():
    a = Army("sc-")
    a.add("samnites", "Samnite medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("linen-legion", "Samnite Linen Legion medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, ["Stubborn"], 24)
    a.add("linen-legion-heavy", "Samnite Linen Legion heavy infantry", "Spears", 7, 7, 3, 0, "4+", 6, ["Stubborn"], 27)
    light_infantry(a, "samnite-light", "Samnite light infantry", small_option=True)
    a.add("samnite-skirmishers", "Samnite skirmishers", "Javelins", 3, 2, 2, 0, 0, 4, [], 11)
    a.add("samnite-slingers", "Samnite skirmishers with slings", "Slings", 2, 2, 2, 2, 0, 4, ["Slings"], 12)
    archers(a, "Samnite skirmishers with bows", "samnite-archers", max=1)
    a.add("samnite-light-cavalry", "Samnite light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("samnite-nobles", "Samnite noble medium cavalry", "Javelins", 6, 3, 2, 0, "5+", 4,
          ["Drilled", "Tough Fighters"], 22, max=1)
    a.add("oscans", "Oscan medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("oscan-heavy", "Oscan heavy infantry", "Pila", 7, 7, 3, 0, "4+", 6, ["Pilum"], 29, max=1)
    italian_medium(a, "lucanians", "Lucanian, Apulian or Bruttian medium infantry")
    light_infantry(a, "lucanian-light", "Lucanian, Apulian or Bruttian light infantry")
    skirmishers(a, "Apulian or Bruttian skirmishers")
    slingers(a, "Apulian or Bruttian skirmishers with slings")
    archers(a, "Apulian or Bruttian skirmishers with bows", max=1)
    a.add("lucanian-skirmishers", "Lucanian skirmishers", "Javelins", 3, 2, 2, 0, 0, 4, [], 11)
    a.add("lucanian-light-cavalry", "Lucanian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Feigned Flight"], 19)
    a.add("apulian-light-cavalry", "Apulian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Marauders"], 19)
    a.add("apulian-cavalry", "Apulian medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, [], 19)
    a.add("apulian-nobles", "Apulian noble heavy cavalry", "Spears", 7, 4, 2, 0, "4+", 4,
          ["Drilled", "Tough Fighters"], 25, max=1)

    a.upgrade("samnite-pila", "Pila", ["samnites"], cost=3, add=["Pilum"], limit=a.half_of("samnites"))
    a.upgrade("linen-pila", "Pila", ["linen-legion", "linen-legion-heavy"], cost=3, add=["Pilum"])
    a.upgrade("light-drilled", "Drilled", ["samnite-light"], cost=3, add=["Drilled"])
    a.upgrade("light-tough", "Tough Fighters", ["samnite-light"], cost=1, add=["Tough Fighters"])
    a.upgrade("light-pila", "Pila", ["samnite-light"], cost=3, add=["Pilum"], limit=a.half_of("samnite-light"))
    a.upgrade("oscan-pila", "Pila", ["oscans"], cost=3, add=["Pilum"])
    a.upgrade("picked-men", "Picked men", ["oscans"], cost=4, add=["Drilled", "Tough Fighters"],
              limit={"max": 1, "armyWide": True})
    a.profile("oscan-long-spears", "oscan-heavy", name="Oscan heavy infantry with long spears", arm="Long spears",
              pts=32, rules=["Long Spears", "Phalanx"], sr="3/0")
    a.upgrade("long-spears", "Long spears instead of pila", ["oscan-heavy"], swap={"oscan-heavy": "oscan-long-spears"})
    a.profile("heavy-skirmishers", "lucanian-skirmishers", name="Lucanian heavy skirmishers", pts=14,
              rules=["Brave"], mo="6+")
    a.upgrade("heavy-skirmishers", "Heavy skirmishers", ["lucanian-skirmishers"],
              swap={"lucanian-skirmishers": "heavy-skirmishers"}, limit={"max": 2, "armyWide": True})

    a.infantry(Fraction(2, 3))
    a.foot_share(["samnite-light", "lucanian-light", "lucanian-light-small"], Fraction(1, 4), "light infantry")
    a.cavalry(Fraction(1, 3))

    return nation(a, "southern-central-italian", "Southern & Central Italian",
                  "The Italian peoples from the Samnite Wars to Pyrrhus: Samnites and their Linen Legion, Oscans, "
                  "Lucanians, Bruttians and Apulian horsemen.",
                  "samnite-discs", commander(a, "Samnite general"), [
                      "One commander is the army's general, with Fighting Value 3. If at least half the army is "
                      "Samnite units, he may be a Samnite, Leadership 9, for 25 points; the builder leaves that to you.",
                      "At least two thirds of the army's units must be infantry other than skirmishers, and at least a "
                      "quarter of those light infantry. Up to a third may be cavalry.",
                      "Up to half the Samnite medium infantry and half the Samnite light infantry may take pila; one "
                      "Oscan unit may be picked men, and up to two units of Lucanian skirmishers heavy skirmishers.",
                  ])


# ─── Sicilian Pyrrhic (pages 62-63) ─────────────────────────────────────────────────────────────────────────────

def sicilian_pyrrhic():
    a = Army("sp-")
    a.add("macedonian-veterans", "Macedonian veteran phalangites", "Pikes", 7, 7, "3/0", 0, "4+", 6,
          ["Drilled", "Phalanx", "Pikes", "Stubborn"], 36, max=1)
    a.add("epirote-veterans", "Epirote veteran phalangites", "Pikes", 7, 7, "3/0", 0, "4+", 6,
          ["Drilled", "Phalanx", "Pikes"], 35, max=1)
    epirote_phalangites(a)
    a.add("tarentines", "Tarentine imitation phalangites", "Pikes", 6, 6, "3/0", 0, "5+", 6,
          ["Levy", "Phalanx", "Pikes"], 26)
    greek_hoplites(a)
    a.add("citizen-hoplites", "Citizen hoplite medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6,
          ["Long Spears", "Phalanx"], 29)
    a.add("italians", "Italian mercenary medium infantry", "Spears", 6, 6, 3, 0, "5+", 6, [], 23)
    a.add("syracusans", "Syracusan citizen hoplite medium infantry", "Long spears", 6, 6, "3/0", 0, "4+", 6,
          ["Levy", "Long Spears", "Phalanx"], 27, kind="Medium infantry")
    light_infantry(a, "italian-light", "Italian mercenary light infantry", small_option=True)
    skirmishers(a)
    archers(a, max=1)
    slingers(a)
    epirote_cavalry(a, heavy_max=1)
    thessalian_cavalry(a)
    a.add("thessalian-light-cavalry", "Thessalian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Drilled"], 19)
    elephants(a)
    a.add("gastraphetes", "Gastraphetes-armed troops (light artillery)", "Gastraphetes", 1, 1, 2, 2, 0, 3, [], 15)
    a.add("onagers", "Medium artillery onagers", "Onagers", 1, 1, 0, 3, 0, 3, [], 20)

    peloponnesians(a)
    a.upgrade("samnites", "Samnite mercenaries", ["italian-light"], cost=1, add=["Tough Fighters"],
              limit={"max": 1, "armyWide": True})
    a.upgrade("balearics", "Balearic slingers", ["slingers"], cost=2, add=["Marksmen"],
              limit={"max": 1, "armyWide": True})
    keys = ["heavy-cavalry", "thessalian-cavalry"]
    for k in keys:
        a.kontos(k)
    a.upgrade("kontos", "Kontos", keys, swap={k: k + "-kontos" for k in keys})

    a.infantry(Fraction(3, 4))
    a.foot_share(["macedonian-veterans", "epirote-veterans", "phalangites", "tarentines"], Fraction(1, 4),
                 "pike phalanx")
    # As a share, not per unit: a second "at least" kept as so many per unit would lock against the pike's, with
    # neither able to come first
    a.up_to([f for f in a.foot if f != a.id("italian-light")], a.foot, Fraction(3, 4),
            "infantry other than light infantry", "infantry units (not skirmishers)")
    a.cavalry(Fraction(1, 5))
    a.light_cavalry(["thessalian-light-cavalry"], at_least=True)
    a.elephants(max=1)
    a.artillery("gastraphetes", "onagers", 5)
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers", "archers"])

    return nation(a, "sicilian-pyrrhic", "Sicilian Pyrrhic",
                  "Pyrrhus in Sicily: a small core of his veterans with the Greek cities' hoplites, mercenaries and "
                  "the Syracusan siege train, against Carthage.",
                  "epirus-thunderbolt", commander(a, pyrrhus=True), [
                      GENERAL, WITH_PYRRHUS,
                      "At least three quarters of the army's units must be infantry other than skirmishers; at least "
                      "a quarter of those pike phalanx, and a quarter light infantry.",
                      "Up to a fifth of the army may be cavalry, at least half of it light cavalry. One elephant unit "
                      "at most, and up to five artillery units, at least half of them light (gastraphetes).",
                      "One unit each of Macedonian and Epirote veteran phalangites and of Epirote heavy cavalry at "
                      "most. One skirmisher unit may have bows, and up to half slings (one of them Balearic).",
                      "The Thessalian medium cavalry take the kontos all or none: every unit, or none.",
                  ])


# ─── Carthaginian (pages 64-65) ─────────────────────────────────────────────────────────────────────────────────

def carthaginian():
    a = Army("ca-")
    a.add("citizens", "Carthaginian citizen heavy infantry", "Long spears", 7, 7, "3/0", 0, "4+", 6,
          ["Long Spears"], 29)
    a.add("sacred-band", "Sacred Band heavy infantry", "Long spears", 7, 7, "3/0", 0, "4+", 6,
          ["Elite", "Long Spears", "Tough Fighters"], 33, max=1)
    greek_hoplites(a, "Greek mercenary hoplite heavy infantry")
    a.add("libyans", "Libyan medium infantry", "Long spears", 6, 6, "3/0", 0, "5+", 6, ["Long Spears"], 26)
    a.add("scutarii", "Spanish scutarii medium infantry", "Pila", 6, 6, 3, 0, "5+", 6, ["Pilum"], 26)
    a.add("celtiberians", "Celtiberian medium infantry warband", "Spears", 8, 6, 2, 0, "5+", 6, ["Wild Fighters"], 27)
    a.add("ligurians", "Ligurian light infantry", "Two-handed weapons", 6, 5, "2/0", 0, "6+", 6,
          ["Double-handed Weapons"], 21)
    a.add("islanders", "Ligurian, Corsican or Sardinian light infantry", "Javelins", 5, 5, 3, 0, "6+", 6, [], 20)
    a.add("libyan-warband", "Libyan light infantry warband", "Spears & javelins", 7, 5, 2, 0, "6+", 6, [], 21)
    a.add("caetrati", "Spanish caetrati light infantry", "Javelins", 3, 2, 2, 0, "6+", 4, [], 12)
    skirmishers(a)
    slingers(a, "Spanish Balearic skirmishers")
    archers(a, "Sardinian skirmishers")
    a.add("spanish-cavalry", "Spanish medium cavalry", "Spears & javelins", 8, 5, 3, 0, "5+", 6, ["Drilled"], 30)
    a.add("italian-cavalry", "Italian mercenary medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, [], 19)
    a.add("carthaginian-cavalry", "Carthaginian medium cavalry", "Spears", 5, 3, 2, 0, "5+", 4, [], 18, max=1)
    a.add("numidians", "Numidian light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Feigned Flight"], 19)
    a.add("spanish-light-cavalry", "Spanish light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Marauders"], 19)
    elephants(a)

    a.upgrade("phalanx", "Phalanx", ["citizens", "sacred-band", "libyans"], cost=3, add=["Phalanx"])

    a.infantry(Fraction(3, 4))
    a.cavalry(Fraction(1, 5))
    a.light_cavalry(["numidians", "spanish-light-cavalry"], at_least=True)
    a.elephants(max=1)

    return nation(a, "carthaginian", "Carthaginian",
                  "Carthage against Pyrrhus and up to the Second Punic War: citizen spearmen and the Sacred Band, "
                  "Libyans, Spaniards, Gauls and Numidian horse.",
                  "tanit", commander(a, "Mercenary Strategos"), [
                      "One commander is the army's general, with Fighting Value 3; he may be made a Mercenary "
                      "Strategos, Leadership 9, for 25 points.",
                      "At least three quarters of the army's units must be infantry other than skirmishers. Up to a "
                      "fifth may be cavalry, at least half of it light cavalry. One elephant unit at most.",
                      "One unit each of the Sacred Band and of Carthaginian cavalry at most.",
                      "The book suggests the foreign troops fight in divisions of their own.",
                  ])


# ─── Syracusan (pages 66-67) ────────────────────────────────────────────────────────────────────────────────────

def syracusan():
    a = Army("sy-")
    greek_hoplites(a, "Mercenary hoplite heavy infantry")
    a.add("citizens", "Syracusan citizen hoplites", "Long spears", 6, 6, "3/0", 0, "4+", 6,
          ["Levy", "Long Spears", "Phalanx"], 27, kind="Medium infantry")
    a.add("campanian-heavy", "Campanian heavy infantry", "Spears", 7, 7, 3, 0, "4+", 6, [], 26, max=1)
    a.add("scutarii", "Spanish scutarii medium infantry", "Pila", 6, 6, 3, 0, "5+", 6, ["Pilum"], 26)
    a.add("samnites", "Samnite medium infantry", "Spears & javelins", 6, 6, 3, 0, "5+", 6, ["Stubborn"], 24)
    a.add("celtiberians", "Celtiberian medium infantry warband", "Spears", 8, 6, 2, 0, "5+", 6, ["Wild Fighters"], 27,
          max=1)
    a.add("italian-light", "Italian mercenary light infantry", "Javelins", 5, 5, 3, 0, "6+", 6, [], 20)
    a.add("caetrati", "Spanish caetrati light infantry", "Javelins", 3, 2, 2, 0, "6+", 4, [], 12)
    skirmishers(a)
    archers(a, max=1)
    slingers(a)
    a.add("spanish-cavalry", "Spanish medium cavalry", "Spears & javelins", 8, 5, 3, 0, "5+", 6, ["Drilled"], 30)
    a.add("greek-cavalry", "Greek medium cavalry", "Spears & javelins", 8, 5, 3, 0, "5+", 6, [], 27)
    a.add("spanish-light-cavalry", "Spanish light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, ["Marauders"], 19)
    a.add("greek-light-cavalry", "Greek light cavalry", "Javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("gastraphetes", "Gastraphetes-armed troops (light artillery)", "Gastraphetes", 1, 1, 2, 2, 0, 3, [], 15)
    a.add("onagers", "Medium artillery onagers", "Onagers", 1, 1, 0, 3, 0, 3, [], 20)

    peloponnesians(a, group="quality")
    a.upgrade("tyrant-guard", "Tyrant Guard", ["hoplites"], cost=6, add=["Drilled", "Elite"], group="quality",
              limit={"max": 1, "armyWide": True})
    a.upgrade("samnite-light", "Samnite mercenaries", ["italian-light"], cost=1, add=["Tough Fighters"],
              limit={"max": 1, "armyWide": True})
    a.upgrade("balearics", "Balearic slingers", ["slingers"], cost=2, add=["Marksmen"],
              limit={"max": 1, "armyWide": True})
    a.upgrade("thessalians", "Thessalians with kontos", ["greek-cavalry"], cost=6, add=["Drilled", "Kontos"],
              limit={"max": 1, "armyWide": True})
    a.upgrade("tarentines", "Tarentines with kontos", ["greek-light-cavalry"], cost=5,
              add=["Drilled", "Kontos", "Stubborn"], group="origin")
    a.upgrade("campanians", "Campanian light cavalry", ["greek-light-cavalry"], cost=4,
              add=["Elite", "Feigned Flight"], group="origin")

    a.infantry(Fraction(3, 4))
    a.foot_share(["hoplites", "citizens"], Fraction(1, 4), "hoplites")
    a.cavalry(Fraction(1, 4))
    a.light_cavalry(["spanish-light-cavalry", "greek-light-cavalry"], at_least=True)
    a.artillery("gastraphetes", "onagers", 3)
    a.missile_skirmishers(["slingers"], ["skirmishers", "slingers", "archers"])

    return nation(a, "syracusan", "Syracusan",
                  "The Tyrants of Syracuse in the early 3rd century BC: mercenary hoplites from across the "
                  "Mediterranean beside a declining citizen army.",
                  "triskeles", commander(a), [
                      GENERAL,
                      "At least three quarters of the army's units must be infantry other than skirmishers, and at "
                      "least a quarter of those hoplites. Up to a quarter may be cavalry, at least half of it light "
                      "cavalry. Up to three artillery units, at least half of them light (gastraphetes).",
                      "One unit of mercenary hoplites may be Tyrant Guard; one each of Campanian heavy infantry and "
                      "Celtiberians at most. One skirmisher unit may have bows, and up to half slings (one of them "
                      "Balearic).",
                  ])


# ─── Late Pyrrhic (pages 90-91) ─────────────────────────────────────────────────────────────────────────────────

def late_pyrrhic():
    a = Army("lp-")
    epirote_phalangites(a, 35, ("Drilled", "Phalanx", "Pikes"))
    greek_hoplites(a, pts=35, rules=("Drilled", "Long Spears", "Phalanx"))
    a.add("thureophoroi", "Aetolian heavy peltasts (thureophoroi)", "Javelins", 6, 6, 3, 0, "5+", 6,
          ["Tough Fighters"], 25, kind="Medium infantry")
    a.add("galatians", "Galatian medium infantry warband", "Spears & javelins", 9, 6, 2, 0, "5+", 6,
          ["Wild Fighters"], 28)
    light_infantry(a, "peltasts", "Aetolian or Acarnanian light infantry peltasts", small_option=True)
    a.add("illyrians", "Illyrian light infantry", "Long spears", 5, 5, "3/0", 0, "6+", 6, ["Long Spears"], 23)
    a.add("illyrian-peltasts", "Illyrian light infantry peltasts", "Javelins", 3, 3, 2, 0, "6+", 4, [], 13)
    skirmishers(a)
    slingers(a)
    archers(a)
    epirote_cavalry(a, rules=("Drilled",), arm="Spears", med_pts=30, heavy_pts=33)
    a.add("galatian-cavalry", "Galatian medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6, ["Tough Fighters"], 28)
    a.add("light-cavalry", "Greek mercenary light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("thessalian-light-cavalry", "Thessalian light cavalry", "Kontos", 5, 3, 2, 0, "6+", 4,
          ["Drilled", "Kontos"], 21)
    elephants(a)

    a.upgrade("veterans", "Veterans", ["phalangites"], cost=3, add=["Elite"])
    a.upgrade("tough", "Tough Fighters", ["peltasts"], cost=1, add=["Tough Fighters"])
    a.upgrade("rhodians", "Rhodian slingers", ["slingers"], cost=2, add=["Marksmen"])
    a.upgrade("cretans", "Cretan archers", ["archers"], cost=2, add=["Marksmen"])
    a.kontos("heavy-cavalry")
    a.upgrade("kontos", "Kontos", ["heavy-cavalry"], swap={"heavy-cavalry": "heavy-cavalry-kontos"})

    pike = a.ids("phalangites")
    galatians = a.ids("galatians", "galatian-cavalry")
    a.infantry(Fraction(3, 4))
    a.foot_share(["phalangites"], Fraction(1, 4), "pike phalanx")
    # The upper limit on pike, and the Galatians' share, as shares of the army rather than so many per unit: as
    # per-unit caps they'd lock against the pike's own minimum, with nothing able to come first
    a.up_to(pike, a.foot, Fraction(1, 2), "pike phalanx", "infantry units (not skirmishers)")
    unskirmished = a.foot + a.horse + a.other
    a.up_to([u for u in unskirmished if u not in galatians], unskirmished, Fraction(4, 5),
            "units other than Galatians", "units other than skirmishers")
    a.cavalry(Fraction(1, 5))
    a.light_cavalry(["light-cavalry", "thessalian-light-cavalry"], at_least=False)
    a.elephants(max=2)

    return nation(a, "late-pyrrhic", "Late Pyrrhic",
                  "Pyrrhus' last campaigns, from the Aous to Sparta and Argos: a smaller phalanx, Galatian "
                  "mercenaries and the first thureophoroi.",
                  "epirus-thunderbolt", commander(a, pyrrhus=True), [
                      GENERAL, WITH_PYRRHUS,
                      "At least three quarters of the army's units must be infantry other than skirmishers, and "
                      "between a quarter and a half of those pike phalanx. At least a fifth of the units other than "
                      "skirmishers must be Galatians.",
                      "Up to a fifth of the army may be cavalry, no more than half of it light cavalry. Up to two "
                      "elephant units.",
                  ])


# ─── Antigonid (pages 92-93) ────────────────────────────────────────────────────────────────────────────────────

def antigonid():
    a = Army("an-")
    epirote_phalangites(a, 35, ("Drilled", "Phalanx", "Pikes"), name="Antigonid phalangites")
    greek_hoplites(a, "Greek hoplites", 35, ("Drilled", "Long Spears", "Phalanx"))
    a.add("thureophoroi", "Thracian heavy peltasts (thureophoroi)", "Javelins", 6, 6, 3, 0, "5+", 6,
          ["Tough Fighters"], 24, kind="Medium infantry")
    a.add("galatians", "Galatian medium infantry warband", "Spears & javelins", 9, 6, 2, 0, "5+", 6,
          ["Wild Fighters"], 28)
    light_infantry(a, "peltasts", "Light infantry peltasts", small_option=True)
    a.add("thracians", "Thracian light infantry", "Rhomphaia", 6, 5, "2/0", 0, "6+", 6,
          ["Double-handed Weapons", "Tough Fighters"], 22, max=1)
    a.add("illyrians", "Illyrian light infantry", "Long spears", 5, 5, "3/0", 0, "6+", 6,
          ["Long Spears", "Phalanx"], 26)
    a.add("illyrian-peltasts", "Illyrian light infantry peltasts", "Javelins", 3, 3, 2, 0, "6+", 4, [], 13)
    skirmishers(a)
    slingers(a)
    archers(a)
    a.add("medium-cavalry", "Macedonian medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6, ["Drilled"], 30)
    a.add("heavy-cavalry", "Macedonian heavy cavalry", "Spears", 9, 6, 3, 0, "4+", 6, ["Drilled"], 33)
    a.add("galatian-cavalry", "Galatian medium cavalry", "Spears", 8, 5, 3, 0, "5+", 6, ["Tough Fighters"], 28)
    a.add("greek-cavalry", "Greek medium cavalry", "Spears", 6, 3, 2, 0, "5+", 4, [], 19)
    a.add("light-cavalry", "Thracian or Greek light cavalry", "Spears & javelins", 5, 3, 2, 0, "6+", 4, [], 17)
    a.add("thessalian-light-cavalry", "Thessalian light cavalry", "Kontos", 5, 3, 2, 0, "6+", 4,
          ["Drilled", "Kontos"], 21)
    elephants(a)

    a.upgrade("peltastoi", "Peltastoi", ["phalangites"], cost=3, add=["Elite"], limit={"max": 1, "armyWide": True})
    a.upgrade("tough", "Tough Fighters", ["peltasts"], cost=1, add=["Tough Fighters"])
    a.upgrade("rhodians", "Rhodian slingers", ["slingers"], cost=2, add=["Marksmen"])
    a.upgrade("cretans", "Cretan archers", ["archers"], cost=2, add=["Marksmen"])
    a.kontos("heavy-cavalry")
    a.upgrade("kontos", "Kontos", ["heavy-cavalry"], swap={"heavy-cavalry": "heavy-cavalry-kontos"})

    a.infantry(Fraction(3, 4))
    a.foot_share(["phalangites"], Fraction(1, 4), "pike phalanx")
    a.cavalry(Fraction(1, 5))
    a.light_cavalry(["light-cavalry", "thessalian-light-cavalry"], at_least=False)
    a.elephants(max=1)

    return nation(a, "antigonid", "Antigonid",
                  "The early Antigonid kings of Macedon, Antigonus Gonatas above all: a phalanx short of true "
                  "Macedonians, with Galatian, Thracian, Illyrian and Greek mercenaries.",
                  "antigonid-shield", commander(a), [
                      GENERAL,
                      "At least three quarters of the army's units must be infantry other than skirmishers, and at "
                      "least a quarter of those pike phalanx. Up to a fifth may be cavalry, no more than half of it "
                      "light cavalry. One elephant unit at most.",
                      "One phalangite unit may be peltastoi (Elite, +3); one unit of Thracians with rhomphaia at most.",
                  ])


SUPPLEMENT_JSON = {
    "id": "the-pyrrhic-wars",
    "ruleset": "hail-caesar",
    "name": "The Pyrrhic Wars",
    "blurb": "Hail Caesar supplement covering Pyrrhus of Epirus' wars in Greece, Italy and Sicily against the "
             "Macedonians, Rome and Carthage, 281-272 BC.",
    "year": -280,
    "link": {
        "label": "The Pyrrhic Wars at Warlord Games",
        "url": "https://store.warlordgames.com/products/the-pyrrhic-wars-hail-caesar-supplement-with-pyrrhus-on-foot-book-miniature",
    },
}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    lists = [macedonian(), early_epirote(), southern_illyrian(), pyrrhus_in_italy(), republican_roman(),
             magna_graecia(), italian(), sicilian_pyrrhic(), carthaginian(), syracusan(), late_pyrrhic(), antigonid()]
    for n in lists:
        write(OUT / f"{n['id']}.json", n)
