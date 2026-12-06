"""Writes The Devil's Playground (Pike & Shotte's Thirty Years War supplement, 1618-1648) army lists as nation JSON.

The book's fourteen army lists each give an overall commander, battalia commanders and a table of Horse, Foot and
Ordnance with their points, the limits on how many may be taken and the upgrades they may have, then the dramatis
personae who can lead them. A Pike & Shotte army has no fixed battalia: each commander leads whatever horse, foot and
ordnance the player gives him, so every list here has one battalia type of any number of each, and the book's limits
are army-wide.

Run from the repository root:  python3 scripts/lists/devils_playground.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "src/data/supplements/devils-playground"
OUT = SUPPLEMENT / "nations"

# A battalia takes any number of each: the builder shows a max this high as no limit (lib/limitBadge.ts NO_LIMIT)
ANY = 99

NOUNS = {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Artillery": ["unit", "units"]}

COMMON_NOTES = [
    "A Pike & Shotte army has no set battalia: each battalia commander leads whatever Horse, Foot and Ordnance you give him, so the builder lets every battalia take any number of each, and checks the book's limits across the army.",
    "The overall commander's Command Rating is rolled before the battle; the builder counts him at the lower rating.",
    "Large and small units are marked as such, but their stats aren't changed: Pike & Shotte's rules for unit sizes apply on the table.",
    "The dramatis personae may lead the army or a battalia: pick one as the overall commander's or a battalia commander's rating. They cost what the book prices them at, in place of the commander's points.",
]

SWEDISH_RULES = [
    "Swedish Salvo (+5 points): the unit may fire when it charges.",
    "Swedish Feathers (+4 points): cavalry charging the unit get no charge bonus.",
]

# ─── Dramatis personae: (name, Command Rating, points, rules) ────────────────────────────────────────

BUCQUOY = ("Count of Bucquoy", 8, 40, ["General of Artillery: friendly Ordnance may re-roll the first 1 they roll in the battle."])
TILLY = ("Count von Tilly", 9, 70, ["Father Tilly: units within 12\" of him may re-roll their break tests."])
PAPPENHEIM = ("Count Pappenheim", 8, 55, [
    "Pappenheim's Charge: the Horse in his battalia have Ferocious Charge, and always sweep on into the enemy when they can.",
    "One unit of Cuirassiers, the Pappenheimers, may take Terrifying Charge (+5 points): an upgrade in the builder.",
])
ANHALT = ("Christian I of Anhalt", 7, 0, [
    "Politician, not a Fighter: he blunders on any double, even one within his Command Rating, and three units he commands that aren't militia must be given the Militia rule.",
])
THURN = ("Heinrich von Thurn", 8, 45, ["Resilient: one unit under his command is Steady."])
BRUNSWICK = ("Christian of Brunswick", 7, 25, [
    "Mad and Bad: he adds 2 dice to any combat he's in.",
    "One unit of Horse in the army may be Fanatics (+5 points): an upgrade in the builder.",
])
MANSFELD = ("Ernst von Mansfeld", 8, 45, ["War Feeds War: friendly Mercenary units within 12\" of him get +2 to their break tests."])
SPINOLA = ("Ambrogio Spinola", 9, 70, [
    "The Great Besieger: friendly heavy and siege Ordnance get +1 to hit, and he's Command Rating 10 in a siege.",
])
CARDINAL_INFANTE = ("Cardinal Infante Ferdinand", 8, 45, ["Son of Spain: Spanish Foot within 12\" of him get +1 Hand-to-Hand."])
FREDERICK_HENRY = ("Frederick Henry, Prince of Orange", 9, 80, [
    "Maurice's Legacy: friendly units within 12\" of him get +1 combat resolution, or +2 against the Spanish.",
])
CHRISTIAN_IV = ("Christian IV, King of Denmark", 8, 45, [
    "A King's Resolve: Danish units with Elite within 12\" of him are Valiant.",
    "One unit of Cuirassiers may become the King's Lifeguard, with Lance and Elite 4+ (+10 points): an upgrade in the builder.",
])
BERNARD = ("Bernard of Saxe-Weimar", 7, 25, ["Bernard Ascendant: each time he rolls a double 1 to give an order, his Command Rating goes up by 1."])
WALLENSTEIN = ("Albrecht von Wallenstein", 9, 70, ["War Chest: while he commands the army, its Imperial units lose the Mercenary rule."])
GALLAS = ("Matthias Gallas", 8, 40, ["Wallenstein's Ghost: unless Wallenstein is on the field, he blunders on an 11 or 12."])
VERE = ("Horace Vere", 8, 45, ["Stubborn Defence: friendly Foot in defensive works within 12\" of him are Stubborn."])
GUSTAV = ("King Gustav II Adolf", 10, 95, [
    "Lion of the North: when he joins a unit and gives a Follow Me order, it applies to every unit in his battalia, and the unit he's with gets +1 combat resolution.",
])
TORSTENSSON = ("Lennart Torstensson", 9, 70, ["Double Shotte: while he's in command, his army's artillery may shoot twice a turn."])
HORN = ("Count Gustav Horn", 8, 45, ["Defender's Bonus: he's Command Rating 9 when his side is on the strategic or tactical defensive."])
JOHANN_GEORG = ("Johann Georg I, Elector of Saxony", 8, 35, [
    "Reluctant Ally: his Command Rating drops by 1 each time he blunders.",
    "Lifeguard: one unit of Cuirassiers may become his Lifeguard, with Lance and Elite 4+ (+10 points): an upgrade in the builder.",
])
TURENNE = ("Vicomte de Turenne", 10, 95, [
    "Champion of France: he may redeploy one battalia after both armies have set up, and a unit he rallies gets back 2 casualties (never its last).",
    "If he leads the army, the Guard and French/Swiss Musketeers may take Swedish Salvo and Swedish Feathers.",
])
CONDE = ("Louis de Bourbon, Prince of Condé", 9, 90, [
    "The Great Condé: friendly units within 12\" of him get +D3 combat resolution.",
    "If he leads the army, the Guard and French/Swiss Musketeers may take Swedish Salvo and Swedish Feathers.",
])
RICHELIEU = ("Cardinal Richelieu", 8, 45, ["The Peasants are Revolting: he's Command Rating 9 against an army with any peasants or militia."])
MERCY = ("Franz von Mercy", 8, 50, ["Last Hope: friendly units within 12\" of him are Brave."])

# ─── Unit profiles: (name, category, type, armament, hand-to-hand, shooting, morale, stamina, special, points) ─

HORSE, FOOT, ORDNANCE = "Cavalry", "Infantry", "Artillery"
LS = "Light Skirmish Horse"
PIKE = ("Foot Pike Block", "Pike")
MUSKET = ("Foot Battle Line", "Matchlock Muskets")
GUN = (1, "3-2-1", "5+", 2)

STD = {
    "life-guard": ("Life Guard Cuirassiers", HORSE, "Heavy Horse", "Lance, Sword, Pistol", 8, 1, "3+", 4, ["Lance", "Elite 4+", "Caracole", "Heavy Cavalry +1"], 64),
    "cuirassiers": ("Cuirassiers", HORSE, "Heavy Horse", "Sword, Pistol", 8, 1, "3+", 4, ["Caracole", "Heavy Cavalry +1"], 53),
    "harquebusiers": ("Harquebusiers", HORSE, "Horse", "Sword, Arquebus", 7, 1, "4+", 3, ["Caracole", "Mercenary"], 36),
    "cavalry-regiments": ("Cavalry Regiments", HORSE, LS, "Sword, Pistol, Spear", 7, 1, "4+", 3, [], 39),
    "hussars": ("Hussars", HORSE, LS, "Sword, Bow", 7, 1, "5+", 3, [], 36),
    "cossacks": ("Cossacks", HORSE, LS, "Lance, Axe, Bow", 7, 1, "5+", 3, ["Lance", "Marauder", "Mercenary"], 43),
    "dragoons": ("Dragoons", HORSE, "Horse Skirmisher / Foot Skirmisher", "Firelocks", 3, 2, "5+", 3, ["Fire & Evade", "Dragoons"], 35),
    "merc-pike": ("Mercenary Pikemen", FOOT, *PIKE, 5, None, "4+", 3, ["Hedgehog", "Mercenary"], 26),
    "merc-musket": ("Mercenary Musketeers", FOOT, *MUSKET, 4, 2, "5+", 3, ["First Fire", "Mercenary"], 26),
    "commanded": ("Commanded Musketeers", FOOT, *MUSKET, 4, 2, "4+", 3, ["First Fire"], 33),
    "storming": ("Storming Party", FOOT, "Foot Battle Line", "Firelocks, Assault Weapons, Grenades", 4, 2, "4+", 3, ["First Fire"], 35),
    "swordsmen": ("Swordsmen", FOOT, "Foot Battle Line", "Swords", 6, None, "4+", 2, ["Swordsmen"], 30),
    "militia": ("Militia", FOOT, "Foot Warband", "Mixed", 4, 1, "6+", 2, ["Rabble", "Militia"], 9),
    "levy": ("Peasant Levy", FOOT, "Foot Warband", "Mixed", 2, 1, "6+", 2, ["Rabble", "Militia"], 7),
    "light-gun": ("Light Cannon", ORDNANCE, "Ordnance", "Light Cannon", *GUN, [], 17),
    "medium-gun": ("Medium Cannon", ORDNANCE, "Ordnance", "Medium Cannon", *GUN, [], 21),
    "heavy-gun": ("Heavy Cannon", ORDNANCE, "Ordnance", "Heavy Cannon", *GUN, [], 25),
    "siege": ("Siege Artillery", ORDNANCE, "Ordnance", "Mortar", 1, 2, "5+", 2, [], 25),
}


def pike(name, h, m, st, special, cost):
    return (name, FOOT, *PIKE, h, None, m, st, special, cost)


def musket(name, h, s, m, st, special, cost):
    return (name, FOOT, *MUSKET, h, s, m, st, special, cost)


def cap(n):
    """An upgrade's limit: "One unit can…" is one in the army; None for any unit"""
    return None if n is None else {"max": n, "armyWide": True}


class Army:
    """One army list: its units, the battalia's upgrades and the army-wide limits, built up unit by unit"""

    def __init__(self, nid, name, prefix, overall, battalia, famous):
        self.id, self.name, self.p = nid, name, prefix
        self.units, self.options, self.caps, self.ratios = [], [], [], []
        self.slot_limits = {}
        self.group_limits = []
        o_cost, o_lo, o_hi = overall
        b_rating, b_cost = battalia
        fam = [
            {"label": f"{n} (Command Rating {r})", "cost": c, "staffRating": r, "famous": True, "name": n, "special": list(rules)}
            for n, r, c, rules in famous
        ]
        self.units.append({
            "id": prefix + "overall", "name": "Overall Commander", "category": "Command", "type": "Command", "armament": "-",
            "variants": [{"label": f"Random Command Rating: {o_lo}, or {o_hi} on a 6", "cost": o_cost, "staffRating": o_lo}] + fam,
        })
        self.units.append({
            "id": prefix + "commander", "name": "Battalia Commander", "category": "Command", "type": "Command", "armament": "-",
            "special": ["Leads infantry, cavalry or artillery"],
            "variants": [{"label": f"Command Rating {b_rating}", "cost": b_cost, "staffRating": b_rating}] + fam,
        })

    def uid(self, key):
        return self.p + key

    def add(self, key, profile=None, *, name=None, cost=None, special=None, max=None, min=None, elite=False,
            large=None, small=None, petard=False, tough=False, extra=()):
        """A unit: profile is a STD key or a full profile tuple; elite/large/small are (points, limit) or True"""
        prof = STD[profile or key] if isinstance(profile, str) or profile is None else profile
        pname, cat, kind, arm, h, s, m, st, spec, pts = prof
        u = {"id": self.uid(key), "name": name or pname, "category": cat, "type": kind, "armament": arm, "handToHand": str(h)}
        if s is not None:
            u["shooting"] = str(s)
        u["morale"] = m
        u["stamina"] = str(st)
        rules = list(special if special is not None else spec)
        if rules:
            u["special"] = rules
        u["cost"] = cost if cost is not None else pts
        self.units.append(u)

        label = u["name"]
        if max is not None:
            self.caps.append({"unitIds": [u["id"]], "max": max, "label": label})
        if min is not None:
            self.caps.append({"unitIds": [u["id"]], "min": min, "label": label})
        if elite:
            limit = None if elite is True else elite
            self.option(f"elite-{key}", "Elite 4+", key, 6, limit, addSpecial=["Elite 4+"])
        if large:
            c, limit = large
            self.option(f"large-{key}", "Large", key, c, limit, group="size", addSpecial=["Large"])
        if small:
            c, limit = small
            self.option(f"small-{key}", "Small", key, c, limit, group="size", addSpecial=["Small"])
        if petard:
            self.option(f"petard-{key}", "Petard", key, 20, None, addSpecial=["Petard"])
        if tough:
            self.option(f"tough-{key}", "Tough Fighters", key, 2, None, addSpecial=["Tough Fighters"])
        for e in extra:
            oid, olabel, c, limit, more = e
            self.option(f"{oid}-{key}", olabel, key, c, limit, **more)
        return u["id"]

    def option(self, oid, label, key, cost, limit, **extra):
        o = {"id": oid, "label": label, "cost": cost, "appliesTo": [self.uid(key)]}
        if limit is not None:
            o["limit"] = cap(limit)
        o.update(extra)
        self.options.append(o)

    def per(self, keys, per_keys, each, per_label, label, ratio=1):
        """At most `each` of these units for every `ratio` of the others, e.g. two musketeers per pike block"""
        self.ratios.append({
            "capUnitIds": [self.uid(k) for k in keys],
            "perUnitIds": [self.uid(k) for k in per_keys],
            "ratio": ratio,
            "each": each,
            "perLabel": per_label,
            "label": label,
        })

    def battalia_limit(self, key, n):
        self.slot_limits[self.uid(key)] = n

    def build(self, blurb, flags, notes=(), special_rules=()):
        ids = lambda cat: [u["id"] for u in self.units if u["category"] == cat]
        ordnance = {"label": "Ordnance", "unitIds": ids(ORDNANCE), "min": 0, "max": ANY}
        if self.slot_limits:
            ordnance["unitLimits"] = [{"unitId": u, "max": n} for u, n in self.slot_limits.items()]
        if self.group_limits:
            ordnance["unitGroupLimits"] = self.group_limits
        battalia = {
            "id": self.p + "battalia",
            "name": "Battalia",
            "min": 1,
            "max": 20,
            "commanderUnitId": self.p + "commander",
            "slots": [
                {"label": "Horse", "unitIds": ids(HORSE), "min": 0, "max": ANY},
                {"label": "Foot", "unitIds": ids(FOOT), "min": 0, "max": ANY},
                ordnance,
            ],
            "options": self.options,
        }
        nation = {"id": self.id, "name": self.name, "blurb": blurb}
        if len(flags) == 1:
            nation["flagFile"] = flags[0]
        else:
            nation["flagFiles"] = list(flags)
        nation.update({"unitNouns": NOUNS, "units": self.units, "brigades": [battalia]})
        if self.caps:
            nation["armyUnitCaps"] = self.caps
        if self.ratios:
            nation["unitRatioCaps"] = self.ratios
        nation["upgradesModelled"] = True
        nation["notes"] = COMMON_NOTES + list(notes)
        if special_rules:
            nation["specialRules"] = list(special_rules)
        return nation


# Common upgrades, as the lists word them
HALBERDS = ("halberds", "Halberds", 0, None, {"addSpecial": ["Double-handed infantry weapon"], "removeSpecial": ["Hedgehog"]})
BILLS = ("bills", "Bills", 0, None, {"addSpecial": ["Double-handed infantry weapon"], "removeSpecial": ["Hedgehog"]})
LONGBOWS = ("longbows", "Longbows", -3, 2, {"addSpecial": ["Longbows"], "removeSpecial": ["First Fire"]})


def storming(a):
    a.add("storming", max=1, elite=1, petard=True)


def siege(a):
    a.add("siege", max=1)


def mercenaries(a, musket_profile=None):
    a.add("merc-pike")
    a.add("merc-musket", musket_profile)
    a.per(["merc-musket"], ["merc-pike"], 2, "mercenary pike block", "Mercenary Musketeers")


MERC_MUSKET_25 = musket("Mercenary Musketeers", 3, 2, "5+", 3, ["First Fire", "Mercenary"], 25)


# ─── The lists ─────────────────────────────────────────────────────────────────────────────────────


def hre_early():
    a = Army("holy-roman-empire-1618", "Holy Roman Empire, 1618-1624", "dph-", (40, 8, 9), (8, 40), [BUCQUOY])
    a.add("life-guard", max=1)
    for k in ("cuirassiers", "harquebusiers", "cavalry-regiments", "hussars", "cossacks"):
        a.add(k)
    a.add("elite-pike", pike("Empire Elite Pikemen", 6, "3+", 4, ["Elite 4+", "Hedgehog"], 44), max=2, large=(6, None))
    a.add("elite-musket", musket("Empire Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), small=(-8, 2))
    a.per(["elite-musket"], ["elite-pike"], 2, "elite pike block", "Empire Elite Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("Hungarian/Austrian Veteran Pikemen", 5, "3+", 3, ["Hedgehog"], 33), elite=True)
    a.add("vet-musket", musket("Hungarian/Austrian Veteran Musketeers", 3, 2, "4+", 3, ["First Fire"], 32), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Hungarian/Austrian Veteran Musketeers")
    mercenaries(a, MERC_MUSKET_25)
    storming(a)
    a.add("swordsmen", max=2)
    a.add("militia", min=1, large=(6, None))
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    return a.build(
        "Emperor Ferdinand II's armies against the Bohemian revolt, 1618-1624: Bucquoy's Walloons, Hungarians and Austrians, Cossacks and Croats, and the mercenary regiments that won White Mountain.",
        ["/flags/austria.svg"],
    )


def catholic_league():
    a = Army("catholic-league", "Catholic League, 1618-1635", "dpc-", (40, 8, 9), (8, 40), [TILLY, PAPPENHEIM])
    a.add("life-guard", max=1)
    for k in ("cuirassiers", "harquebusiers", "cavalry-regiments", "hussars"):
        a.add(k)
    a.add("lisowczycy", "cossacks", name="Lisowczyk's Mercenary Cossacks")
    a.add("dragoons")
    a.add("elite-pike", pike("Catholic Elite Pikemen", 6, "4+", 4, ["Elite 4+", "Hedgehog"], 40), max=2, large=(6, None))
    a.add("elite-musket", musket("Catholic Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), small=(-8, 2))
    a.per(["elite-musket"], ["elite-pike"], 2, "elite pike block", "Catholic Elite Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("Bavarian Veteran Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), elite=True)
    a.add("vet-musket", musket("Bavarian Veteran Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Bavarian Veteran Musketeers")
    mercenaries(a)
    storming(a)
    a.add("swordsmen", max=2)
    a.add("militia")
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    a.option("pappenheimers-cuirassiers", "The Pappenheimers (with Pappenheim)", "cuirassiers", 5, 1, addSpecial=["Terrifying Charge"])
    return a.build(
        "Maximilian of Bavaria's Catholic League under Tilly and Pappenheim, 1618-1635: the Bavarian veterans who won at White Mountain, Stadtlohn and Lutter, and sacked Magdeburg.",
        ["/flags/bavaria.svg"],
        ["The Pappenheimers upgrade is only for an army Count Pappenheim is in."],
    )


def palatinate():
    a = Army("palatinate-bohemia", "Palatinate & Bohemia, 1618-1623", "dpp-", (20, 7, 8), (7, 20), [ANHALT, THURN])
    a.add("cuirassiers", max=1)
    for k in ("harquebusiers", "cavalry-regiments", "hussars"):
        a.add(k)
    a.add("vet-pike", pike("Bohemian Veteran Pikemen", 6, "4+", 4, ["Hedgehog"], 34), elite=True)
    a.add("vet-musket", musket("Bohemian Veteran Musketeers", 4, 2, "4+", 3, ["First Fire"], 33), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Bohemian Veteran Musketeers")
    a.add("commanded", max=2)
    mercenaries(a)
    a.add("levy", min=2)
    a.add("medium-gun")
    a.add("heavy-gun", max=1)
    return a.build(
        "Frederick V, the Winter King, and the Bohemian Estates in revolt, 1618-1623: Bohemian veterans, hired regiments and peasant levies, from Prague's defenestration to White Mountain.",
        ["/flags/bohemia.svg"],
        ["Christian I of Anhalt costs nothing, but three units he commands that aren't militia must be given the Militia rule."],
    )


def protestant_german():
    a = Army("protestant-german-state", "Protestant German State, 1618-1630", "dpg-", (20, 7, 8), (7, 20), [BRUNSWICK, MANSFELD])
    for k in ("cuirassiers", "harquebusiers", "cavalry-regiments"):
        a.add(k)
    a.add("hussars", cost=37)
    a.add("vet-pike", pike("German Veteran Pikemen", 6, "4+", 4, ["Hedgehog"], 34), elite=True)
    a.add("vet-musket", musket("German Veteran Musketeers", 4, 2, "4+", 3, ["First Fire"], 33), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "German Veteran Musketeers")
    a.add("commanded", max=2)
    mercenaries(a)
    a.add("militia")
    a.add("medium-gun")
    a.add("heavy-gun")
    siege(a)
    for k in ("cuirassiers", "harquebusiers", "cavalry-regiments", "hussars"):
        a.option(f"fanatics-{k}", "Fanatics (with Christian of Brunswick)", k, 5, 1, addSpecial=["Fanatic"])
    return a.build(
        "The Protestant princes and their hired captains, Christian of Brunswick and Ernst von Mansfeld, who kept the Palatine cause alive across Germany after White Mountain.",
        ["/flags/brunswick.svg"],
        ["One unit of Horse may be Fanatics only in an army Christian of Brunswick is in; the builder lets one take it, whichever kind of Horse it is."],
    )


def spanish():
    a = Army("spanish-1618", "Spanish, 1618-1648", "dps-", (20, 7, 8), (8, 40), [SPINOLA, CARDINAL_INFANTE])
    a.add("life-guard", max=1)
    a.add("cuirassiers", max=2)
    a.add("harquebusiers", special=["Caracole"], cost=39, max=2)
    a.add("lancers", ("Spanish Lancers", HORSE, LS, "Sword, Pistol, Lance", 7, 1, "4+", 3, ["Lance"], 44))
    a.add("ginetes", ("Ginetes", HORSE, LS, "Sword, Javelin", 7, 1, "5+", 3, [], 35))
    a.add("stradiots", ("Stradiots/Italian Cavalry", HORSE, LS, "Sword, Crossbow", 7, 1, "5+", 3, ["Mercenary"], 33))
    a.add("elite-pike", pike("Spanish Elite Pikemen", 6, "4+", 4, ["Elite 4+", "Hedgehog"], 40), max=1, large=(6, None))
    a.add("elite-musket", musket("Spanish Elite Musketeers", 4, 2, "4+", 3, ["Elite 4+", "First Fire"], 39), small=(-8, None))
    a.per(["elite-musket"], ["elite-pike"], 4, "elite pike block (4 only if they're small and the block large; 2 otherwise)", "Spanish Elite Musketeers")
    a.add("vet-pike", pike("Spanish Veteran Pikemen", 6, "4+", 4, ["Hedgehog"], 34), large=(6, None))
    a.add("vet-musket", musket("Spanish Veteran Musketeers", 4, 2, "4+", 3, ["First Fire"], 33), small=(-8, None))
    a.per(["vet-musket"], ["vet-pike"], 4, "veteran pike block (4 only if they're small and the block large; 2 otherwise)", "Spanish Veteran Musketeers")
    mercenaries(a)
    a.add("swordsmen", max=2)
    a.add("militia")
    a.add("medium-gun")
    a.add("heavy-gun")
    siege(a)
    return a.build(
        "The tercios of the Army of Flanders and Habsburg Spain, 1618-1648: Spanish and Italian pike and shot, lancers and ginetes, under Spinola and the Cardinal Infante, until Rocroi.",
        ["/flags/spain-burgundy.svg"],
        ["Spanish musketeers come two to a standard pike block of their kind, or four small units to a large one. The builder allows four a block, so check you have two unless they're small and the block large."],
    )


def united_provinces():
    a = Army("united-provinces", "United Provinces, 1618-1648", "dpu-", (40, 8, 9), (8, 40), [FREDERICK_HENRY])
    a.add("cuirassiers", tough=True)
    a.add("harquebusiers", special=["Caracole"], cost=39)
    a.add("cavalry-regiments")
    a.add("border-horse", ("English Border Horse", HORSE, LS, "Lance, Pistol", 7, 1, "5+", 3, ["Lance", "Mercenary"], 37))
    a.add("vet-pike", pike("Dutch Veteran Pikemen", 6, "4+", 4, ["Superbly Drilled", "Hedgehog"], 39), elite=True)
    a.add("vet-musket", musket("Dutch Veteran Musketeers", 4, 2, "4+", 3, ["Superbly Drilled", "First Fire"], 38), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Dutch Veteran Musketeers")
    a.add("commanded", special=["Superbly Drilled", "First Fire"], cost=38, max=2)
    a.add("walloon-pike", pike("Walloon Pikemen", 5, "4+", 3, ["Hedgehog"], 29))
    a.add("walloon-musket", musket("Walloon Musketeers", 4, 2, "5+", 3, ["First Fire"], 29))
    a.per(["walloon-musket"], ["walloon-pike"], 2, "Walloon pike block", "Walloon Musketeers")
    mercenaries(a)
    a.add("militia")
    a.add("medium-gun")
    a.add("heavy-gun")
    siege(a)
    return a.build(
        "The Dutch Republic's army of Maurice of Nassau and Frederick Henry in the Eighty Years War's last decades: drilled Dutch and Walloon foot, English and Scots volunteers, and siege trains.",
        ["/flags/united-provinces.svg"],
    )


def danish():
    a = Army("danish", "Danish, 1625-1629", "dpd-", (40, 8, 9), (8, 40), [CHRISTIAN_IV, BERNARD])
    a.add("cuirassiers", max=2)
    a.add("harquebusiers")
    a.add("cavalry-regiments", ("Cavalry Regiments", HORSE, "Light Horse", "Sword, Pistol", 7, 1, "4+", 3, ["Mercenary"], 36))
    a.add("dragoons")
    a.add("elite-pike", pike("Danish Elite Pikemen", 6, "4+", 4, ["Elite 4+", "Hedgehog"], 40), max=1)
    a.add("elite-musket", musket("Danish Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38))
    a.per(["elite-musket"], ["elite-pike"], 2, "elite pike block", "Danish Elite Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("German Veteran Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), elite=True)
    a.add("vet-musket", musket("German Veteran Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "German Veteran Musketeers")
    mercenaries(a)
    storming(a)
    a.add("swordsmen", max=2)
    a.add("levy", max=2)
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    a.option("kings-lifeguard-cuirassiers", "King's Lifeguard (with Christian IV)", "cuirassiers", 10, 1, addSpecial=["Lance", "Elite 4+"])
    return a.build(
        "Christian IV's intervention in Germany, 1625-1629: Danish guards, German hired regiments and the Lower Saxon Circle's levies, beaten by Tilly at Lutter.",
        ["/flags/denmark.svg"],
        ["The King's Lifeguard upgrade is only for an army Christian IV is in."],
    )


def hre_middle():
    a = Army("holy-roman-empire-1625", "Holy Roman Empire, 1625-1635", "dpw-", (40, 8, 9), (8, 40), [WALLENSTEIN, PAPPENHEIM, GALLAS])
    a.add("life-guard", max=1)
    a.add("cuirassiers")
    a.add("harquebusiers")
    a.add("croats", ("Croat Cavalry", HORSE, LS, "Sword, Pistol, Spear", 7, 1, "4+", 3, [], 39))
    a.add("hussars")
    a.add("cossacks", special=["Lance", "Marauder"], cost=46)
    a.add("dragoons")
    a.add("elite-pike", pike("Imperial Elite Pikemen", 6, "4+", 4, ["Elite 4+", "Hedgehog"], 40), max=1, large=(6, 1))
    a.add("elite-musket", musket("Imperial Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), small=(-8, 2))
    a.per(["elite-musket"], ["elite-pike"], 2, "elite pike block", "Imperial Elite Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("Bohemian/German Veteran Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), min=2, elite=True)
    a.add("vet-musket", musket("Bohemian/German Veteran Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), min=2, elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Bohemian/German Veteran Musketeers")
    mercenaries(a)
    storming(a)
    a.add("swordsmen", max=2)
    a.add("militia")
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    a.option("pappenheimers-cuirassiers", "The Pappenheimers (with Pappenheim)", "cuirassiers", 5, 1, addSpecial=["Terrifying Charge"])
    return a.build(
        "Wallenstein's great Imperial army, 1625-1635: the Generalissimo's paid regiments, Croats and Cossacks, from Dessau Bridge to Lützen and on to Nördlingen.",
        ["/flags/austria.svg"],
        ["The Pappenheimers upgrade is only for an army Count Pappenheim is in."],
    )


def english():
    a = Army("english", "English, 1618-1630", "dpe-", (40, 8, 9), (8, 40), [VERE])
    a.add("life-guard", max=1)
    demi = a.add("demi-lancers", ("Demi-Lancers", HORSE, "Heavy Horse", "Sword, Pistol", 8, 1, "3+", 4, ["Caracole", "Heavy Cavalry +1"], 53))
    a.add("petronels", ("Petronels (Harquebusiers)", HORSE, "Horse", "Sword, Arquebus", 7, 1, "4+", 3, ["Caracole", "Mercenary"], 36))
    a.add("border-horse", ("Border Horse", HORSE, LS, "Sword, Pistol, Spear", 7, 1, "4+", 3, [], 39))
    a.ratios.append({"capUnitIds": [demi], "perUnitIds": [a.uid("border-horse")], "ratio": 2, "each": 1,
                     "perLabel": "two Border Horse", "label": "Demi-Lancers"})
    a.add("guard-pike", pike("Guard Elite Pikemen", 6, "4+", 4, ["Elite 4+", "Hedgehog"], 40), max=1, extra=[HALBERDS])
    a.add("guard-musket", musket("Guard Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), small=(-8, 2))
    a.per(["guard-musket"], ["guard-pike"], 2, "elite pike block", "Guard Elite Musketeers")
    a.add("tb-pike", pike("Trained Bands Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), elite=True, extra=[BILLS])
    a.add("tb-musket", musket("Trained Bands Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), elite=True, extra=[LONGBOWS])
    a.per(["tb-musket"], ["tb-pike"], 2, "trained band pike block", "Trained Bands Musketeers")
    mercenaries(a)
    storming(a)
    a.add("swordsmen", max=2)
    a.add("militia")
    a.add("medium-gun")
    a.add("heavy-gun")
    siege(a)
    return a.build(
        "James I's and Charles I's English expeditions: Horace Vere's volunteers in the Palatinate and the regiments that served the Dutch, trained bands, demi-lancers and border horse.",
        ["/flags/england.svg"],
        ["Two Border Horse must be fielded for every Demi-Lancers unit: the builder allows one Demi-Lancers for every two Border Horse."],
    )


def swedish_early():
    a = Army("swedish-1618", "Swedish, 1618-1634", "dpsw-", (40, 8, 9), (8, 40), [GUSTAV, TORSTENSSON, HORN, THURN, BERNARD])
    a.add("cuirassiers", max=2)
    finns = a.add("finns", ("Finnish Hakkapelitta", HORSE, "Light Horse", "Sword, Pistol", 9, 1, "4+", 4, ["Ferocious Charge", "Gallopers"], 50))
    a.add("swedish-cavalry", ("Swedish Cavalry", HORSE, "Light Horse", "Sword, Pistol", 8, 1, "4+", 4, ["Gallopers"], 43))
    a.add("harquebusiers", special=["Mercenary"])
    a.add("light-cavalry", ("Light Cavalry", HORSE, "Light Horse", "Sword, Pistol", 7, 1, "5+", 3, ["Marauder"], 40))
    a.add("dragoons")
    a.ratios.append({"capUnitIds": [finns], "perUnitIds": [a.uid("swedish-cavalry"), a.uid("light-cavalry")], "ratio": 1, "each": 1,
                     "perLabel": "light cavalry unit (Swedish Cavalry or Light Cavalry)", "label": "Finnish Hakkapelitta"})
    salvo = ["First Fire", "Swedish Salvo", "Swedish Feathers"]
    a.add("guard-pike", pike("Swedish/German Guard Pikemen", 5, "3+", 4, ["Stubborn", "Hedgehog"], 42), max=2, elite=True)
    a.add("guard-musket", musket("Swedish/German Guard Musketeers", 4, 2, "4+", 3, ["Stubborn"] + salvo, 47), max=4, elite=True)
    a.add("commanded", musket("Swedish Commanded Musketeers", 4, 2, "4+", 3, salvo, 42), max=2, large=(8, 1))
    a.add("vet-pike", pike("Swedish/German Veteran Pikemen", 5, "3+", 4, ["Hedgehog"], 37), elite=True)
    a.add("vet-musket", musket("Swedish/German Veteran Musketeers", 4, 2, "4+", 3, salvo, 42), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 3, "veteran pike block", "Swedish/German Veteran Musketeers")
    a.add("gs-pike", pike("German/Scots Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), elite=True)
    a.add("gs-musket", musket("German/Scots Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), elite=True, extra=[
        ("longbows", "Longbows (Scots)", -3, 2, {"addSpecial": ["Longbows"], "removeSpecial": ["First Fire"]}),
    ])
    a.per(["gs-musket"], ["gs-pike"], 3, "German/Scots pike block", "German/Scots Musketeers")
    mercenaries(a)
    storming(a)
    a.add("militia")
    light = a.add("light-gun", ("Light Cannon", ORDNANCE, "Ordnance", "Light Cannon", 1, "3-2-1", "4+", 2, [], 19))
    a.add("medium-gun", ("Medium Cannon", ORDNANCE, "Ordnance", "Medium Cannon", 1, "3-2-1", "4+", 2, [], 23))
    a.battalia_limit("light-gun", 3)
    a.ratios.append({"capUnitIds": [a.uid("medium-gun")], "perUnitIds": [light], "ratio": 3, "each": 1,
                     "perLabel": "three Light Cannon", "label": "Medium Cannon"})
    return a.build(
        "Gustavus Adolphus's army, 1618-1634: Swedish and Finnish horse, the brigades of Swedish, German and Scots foot, and light guns that won Breitenfeld and Lützen.",
        ["/flags/sweden.svg"],
        [
            "Finnish Hakkapelitta can't outnumber the light cavalry: the builder counts Swedish Cavalry and Light Cavalry.",
            "Up to three Light Cannon in each battalia, and one Medium Cannon for every three Light Cannon in the army.",
            "Only Scots units of German/Scots Musketeers may swap their muskets for longbows.",
        ],
        SWEDISH_RULES,
    )


def saxon():
    a = Army("saxon", "Saxon, 1618-1648", "dpx-", (20, 7, 8), (7, 20), [JOHANN_GEORG])
    a.add("cuirassiers", max=2)
    a.add("harquebusiers", max=2)
    a.add("cavalry", ("Cavalry", HORSE, "Light Horse", "Sword, Pistol", 7, 1, "4+", 3, ["Mercenary"], 36))
    a.add("militia-cavalry", ("Militia Cavalry", HORSE, "Light Horse", "Sword, Pistol", 6, 1, "5+", 3, ["Mercenary"], 30))
    a.add("saxon-pike", pike("Saxon Pikemen", 6, "4+", 3, ["Hedgehog"], 30), elite=1)
    a.add("saxon-musket", musket("Saxon Musketeers", 3, 2, "5+", 3, ["First Fire"], 28), elite=2)
    mercenaries(a)
    # "At least one Mercenary unit per Saxon unit" is the same as no more Saxon than Mercenary units
    a.ratios.append({"capUnitIds": [a.uid("saxon-pike")], "perUnitIds": [a.uid("merc-pike")], "ratio": 1, "each": 1,
                     "perLabel": "Mercenary Pikemen", "label": "Saxon Pikemen"})
    a.ratios.append({"capUnitIds": [a.uid("saxon-musket")], "perUnitIds": [a.uid("merc-musket")], "ratio": 1, "each": 1,
                     "perLabel": "Mercenary Musketeers", "label": "Saxon Musketeers"})
    a.add("militia")
    a.add("levy")
    a.add("medium-gun")
    a.add("heavy-gun")
    a.option("lifeguard-cuirassiers", "Lifeguard (with Johann Georg)", "cuirassiers", 10, 1, addSpecial=["Lance", "Elite 4+"])
    return a.build(
        "Elector Johann Georg's reluctant Saxon army, 1618-1648: Saxon pike and shot stiffened with hired regiments, Sweden's ally at Breitenfeld and the Emperor's after Prague.",
        ["/flags/saxony.svg"],
        [
            "The army needs at least one Mercenary Pikemen for each Saxon Pikemen, and one Mercenary Musketeers for each Saxon Musketeers.",
            "The Lifeguard upgrade is only for an army Johann Georg is in.",
        ],
    )


def french():
    a = Army("french-1635", "French, 1635-1648", "dpf-", (40, 8, 9), (8, 40), [TURENNE, CONDE, RICHELIEU, BERNARD])
    a.add("guard-gendarmes", ("Guard Gendarmes", HORSE, "Heavy Horse", "Lance, Sword, Pistol", 8, 1, "3+", 4, ["Lance", "Elite 4+", "Caracole", "Heavy Cavalry +1"], 64), max=1)
    a.add("gendarmes", "cuirassiers", name="Gendarmes")
    a.add("harquebusiers")
    a.add("cavalry-regiments")
    a.add("croats", ("Croat Cavalry", HORSE, LS, "Sword, Bow", 7, 1, "5+", 3, ["Mercenary"], 33))
    a.add("dragoons", max=1)
    swedish = [
        ("salvo", "Swedish Salvo (with Turenne or Condé)", 5, None, {"addSpecial": ["Swedish Salvo"]}),
        ("feathers", "Swedish Feathers (with Turenne or Condé)", 4, None, {"addSpecial": ["Swedish Feathers"]}),
    ]
    a.add("guard-pike", pike("Guard Pikemen", 6, "3+", 4, ["Elite 4+", "Hedgehog"], 44), max=1, large=(6, 1))
    a.add("guard-musket", musket("Guard Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), extra=swedish)
    a.per(["guard-musket"], ["guard-pike"], 2, "Guard pike block", "Guard Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("French/Swiss Veteran Pikemen", 5, "3+", 3, ["Hedgehog"], 33), elite=True)
    a.add("vet-musket", musket("French/Swiss Veteran Musketeers", 4, 2, "4+", 3, ["First Fire"], 33), elite=True, extra=swedish)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "French/Swiss Veteran Musketeers")
    mercenaries(a, MERC_MUSKET_25)
    storming(a)
    a.add("militia")
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    return a.build(
        "Louis XIII's and the young Louis XIV's armies in the open war with Spain and the Empire, 1635-1648: Richelieu's new regiments, gendarmes and Swiss, led by Condé at Rocroi and Turenne on the Rhine.",
        ["/flags/france-bourbon.svg"],
        [
            "Swedish Salvo and Swedish Feathers are only for an army the Vicomte de Turenne or the Prince of Condé leads.",
            "The list gives Turenne the Defender's Bonus rule, but his own page gives him Champion of France; the builder uses his page.",
        ],
        SWEDISH_RULES,
    )


def hre_late():
    a = Army("holy-roman-empire-1635", "Late Holy Roman Empire & Bavaria, 1635-1648", "dpl-", (40, 8, 9), (8, 40), [MERCY, GALLAS])
    a.add("life-guard", max=1)
    for k in ("cuirassiers", "harquebusiers", "cavalry-regiments", "hussars", "cossacks"):
        a.add(k)
    a.add("elite-pike", pike("Imperial Elite Pikemen", 6, "3+", 4, ["Elite 4+", "Hedgehog"], 44), max=1, large=(6, 1))
    a.add("elite-musket", musket("Imperial Elite Musketeers", 3, 2, "4+", 3, ["Elite 4+", "First Fire"], 38), small=(-8, 2))
    a.per(["elite-musket"], ["elite-pike"], 2, "elite pike block", "Imperial Elite Musketeers")
    a.add("commanded", max=2, large=(8, 1))
    a.add("vet-pike", pike("Bavarian/HRE Veteran Pikemen", 5, "3+", 3, ["Hedgehog"], 33), elite=True)
    a.add("vet-musket", musket("Bavarian/HRE Veteran Musketeers", 3, 2, "4+", 3, ["First Fire"], 32), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 2, "veteran pike block", "Bavarian/HRE Veteran Musketeers")
    mercenaries(a, MERC_MUSKET_25)
    storming(a)
    a.add("militia", ("Militia", FOOT, "Foot Warband", "Mixed", 4, 1, "5+", 2, ["Rabble", "Militia"], 13))
    a.per(["militia"], ["merc-pike"], 2, "mercenary pike block", "Militia")
    for k in ("light-gun", "medium-gun", "heavy-gun"):
        a.add(k)
    siege(a)
    return a.build(
        "The Emperor's and Bavaria's armies of the war's last years, 1635-1648: Gallas's Imperialists and Franz von Mercy's Bavarians, fighting the French and Swedes to Freiburg and Nördlingen.",
        ["/flags/austria.svg", "/flags/bavaria.svg"],
    )


def swedish_late():
    a = Army("swedish-1635", "Late Swedish, 1635-1648", "dpy-", (40, 8, 9), (9, 40), [TORSTENSSON, HORN, BERNARD])
    a.add("cuirassiers", max=2)
    finns = a.add("finns", ("Finnish Hakkapelitta", HORSE, "Light Horse", "Sword, Pistol", 9, 1, "4+", 4, ["Ferocious Charge", "Gallopers"], 50))
    a.add("swedish-cavalry", ("Swedish Cavalry", HORSE, "Light Horse", "Sword, Pistol", 8, 1, "4+", 4, ["Gallopers"], 43))
    a.add("harquebusiers", special=["Mercenary"])
    a.add("light-cavalry", ("Light Cavalry", HORSE, "Light Horse", "Sword, Pistol", 7, 1, "5+", 3, ["Marauder"], 40))
    a.add("dragoons")
    a.ratios.append({"capUnitIds": [finns], "perUnitIds": [a.uid("swedish-cavalry"), a.uid("light-cavalry")], "ratio": 2, "each": 1,
                     "perLabel": "two light cavalry units (Swedish Cavalry or Light Cavalry)", "label": "Finnish Hakkapelitta"})
    salvo = ["First Fire", "Swedish Salvo", "Swedish Feathers"]
    a.add("vet-pike", pike("Swedish/German Veteran Pikemen", 5, "3+", 4, ["Hedgehog"], 37), elite=True)
    a.add("vet-musket", musket("Swedish/German Veteran Musketeers", 4, 2, "4+", 3, salvo, 42), elite=True)
    a.per(["vet-musket"], ["vet-pike"], 3, "veteran pike block", "Swedish/German Veteran Musketeers")
    a.add("commanded", musket("Swedish Commanded Musketeers", 4, 2, "4+", 3, salvo, 42), max=2, large=(8, 1))
    a.add("gv-pike", pike("German Veteran Pikemen", 5, "3+", 3, ["Hedgehog", "Mercenary"], 30), max=1, elite=1)
    a.add("gv-musket", musket("German Veteran Musketeers", 4, 2, "4+", 3, ["First Fire", "Mercenary"], 30), elite=True)
    a.per(["gv-musket"], ["gv-pike", "merc-pike"], 3, "mercenary pike block", "German Veteran Musketeers")
    mercenaries(a)
    storming(a)
    a.add("militia")
    light = a.add("light-gun")
    medium = a.add("medium-gun")
    a.group_limits.append({"unitIds": [light, medium], "max": 3, "label": "artillery pieces"})
    a.ratios.append({"capUnitIds": [medium], "perUnitIds": [light], "ratio": 3, "each": 1,
                     "perLabel": "three Light Cannon", "label": "Medium Cannon"})
    return a.build(
        "Sweden's armies after Gustavus, 1635-1648: Banér's, Torstensson's and Wrangel's veterans and German regiments, paid by France, victors at Wittstock, Breitenfeld again and Jankau.",
        ["/flags/sweden.svg"],
        [
            "Up to three artillery pieces in each battalia, and one Medium Cannon for every three Light Cannon in the army.",
            "German Veteran Musketeers come three to a mercenary pike block: the builder counts German Veteran Pikemen and Mercenary Pikemen.",
        ],
        SWEDISH_RULES,
    )


LISTS = [
    hre_early, catholic_league, palatinate, protestant_german, spanish, united_provinces, danish,
    hre_middle, english, swedish_early, saxon, french, hre_late, swedish_late,
]

SUPPLEMENT_JSON = {
    "id": "devils-playground",
    "ruleset": "pike-and-shotte",
    "name": "The Devil's Playground",
    "blurb": "Pike & Shotte supplement covering the Thirty Years War, 1618-1648: the Empire, the Catholic League and Spain against the Bohemians, Danes, Swedes and French, from White Mountain to Rocroi.",
    "year": 1618,
    "link": {
        "label": "The Devil's Playground at Warlord Games",
        "url": "https://store.warlordgames.com/products/digital-the-devils-playground-pike-shotte-supplement-pdf",
    },
}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    for make in LISTS:
        nation = make()
        write(OUT / f"{nation['id']}.json", nation)
