"""Generates the Wars of the Samurai army lists (Pike & Shotte), src/data/supplements/wars-of-the-samurai.

    python3 scripts/lists/wars_of_the_samurai.py

Unlike the other Pike & Shotte books, the Sengoku armies are organised: each sonae (battalia) is led by a taishō
and has set limits on its horse and skirmishers, the daimyō's hatamoto stands outside every sonae, and the army
buys stratagems with its points. One list for a samurai clan with no clan rules, one for each clan the book
gives rules for, the Ikkō-ikki and the shinobi of Iga.
"""

from pike_shotte import grouped, ANY, ROOT, famous_variant, write

SUPPLEMENT = ROOT / "src/data/supplements/wars-of-the-samurai"
OUT = SUPPLEMENT / "nations"

HORSE, FOOT, ORDNANCE, SUPPORT = "Cavalry", "Infantry", "Artillery", "Support"
NOUNS = {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Artillery": ["unit", "units"]}

EARLY, LATE = "early", "late"
PERIODS = [
    {"id": EARLY, "label": "Before 1575", "years": "to Nagashino"},
    {"id": LATE, "label": "After 1575", "years": "from Nagashino"},
]

# (name, type, armament, hand-to-hand, shooting, morale, stamina, special, points)
UNITS = {
    "hatamoto-horse": ("Hatamoto (horse)", HORSE, "Horse", "Yari, sword", 9, None, "3+", 4,
                       ["Elite 3+", "Fanatics", "Hatamoto", "Tough Fighters"], 37),
    "hatamoto-foot": ("Hatamoto (foot)", FOOT, "Infantry Battle Line", "Yari, sword", 6, None, "3+", 4,
                      ["Elite 3+", "Fanatics", "Hatamoto", "Swordsmen", "Tough Fighters"], 28),
    "samurai-horse": ("Samurai horsemen or mounted sōhei", HORSE, "Horse", "Yari, sword", 9, None, "4+", 4,
                      ["Brave", "Tough Fighters", "Valiant"], 56),
    "samurai-yumi": ("Foot samurai with yumi", FOOT, "Infantry Battle Line", "Yumi, sword", 6, 3, "4+", 4,
                     ["Bows", "Brave", "Swordsmen", "Tough Fighters", "Valiant"], 53),
    "samurai-yari": ("Foot samurai with yari", FOOT, "Infantry Battle Line", "Yari, sword", 6, None, "4+", 4,
                     ["Brave", "Swordsmen", "Tough Fighters", "Valiant"], 47),
    "ronin": ("Rōnin", FOOT, "Infantry Battle Line", "Yari, sword", 6, None, "4+", 4,
              ["Mercenary", "Swordsmen", "Tough Fighters"], 37),
    "sohei": ("Sōhei", FOOT, "Infantry Battle Line", "Naginata, sword", 6, None, "4+", 4,
              ["Double-handed Infantry Arms", "Elite 5+", "Fanatics", "Tough Fighters"], 46),
    "sohei-yumi": ("Sōhei with yumi", FOOT, "Infantry Battle Line", "Naginata, sword, yumi", 6, 1, "4+", 4,
                   ["Double-handed Infantry Arms", "Elite 5+", "Fanatics", "Tough Fighters"], 48),
    "sohei-teppo": ("Sōhei with teppō", FOOT, "Infantry Battle Line", "Naginata, sword, teppō", 6, 1, "4+", 4,
                    ["Double-handed Infantry Arms", "Elite 5+", "Fanatics", "Tough Fighters"], 49),
    "ashigaru-yari": ("Ashigaru with yari", FOOT, "Infantry Battle Line", "Yari, sword", 5, None, "5+", 4,
                      ["Nagae Yari"], 29),
    "ashigaru-teppo": ("Ashigaru with teppō", FOOT, "Infantry Battle Line", "Teppō", 3, 2, "5+", 3, [], 27),
    "ashigaru-teppo-skirm": ("Ashigaru skirmishers with teppō", FOOT, "Infantry Skirmishers", "Teppō", 1, 1, "5+", 2,
                             ["Small"], 19),
    "ashigaru-yumi": ("Ashigaru with yumi", FOOT, "Infantry Battle Line", "Yumi", 3, 2, "5+", 3, ["Bows"], 24),
    "ashigaru-yumi-skirm": ("Ashigaru skirmishers with yumi", FOOT, "Infantry Skirmishers", "Yumi", 1, 1, "5+", 2,
                            ["Bows", "Small"], 17),
    "peasant-yari": ("Peasants with yari", FOOT, "Infantry Battle Line", "Yari, sword", 4, None, "6+", 4,
                     ["Freshly Raised +1", "Militia", "Tough Fighters"], 24),
    "peasant-teppo": ("Peasants with teppō", FOOT, "Infantry Battle Line", "Teppō", 2, 2, "6+", 3,
                      ["Freshly Raised +1", "Militia"], 23),
    "peasant-yumi": ("Peasants with yumi", FOOT, "Infantry Battle Line", "Yumi", 2, 2, "6+", 3,
                     ["Bows", "Freshly Raised +1", "Militia"], 20),
    "ozutsu": ("Ōzutsu", ORDNANCE, "Artillery (Ordnance)", "Light Cannon", 2, "3-2-1", "5+", 2, [], 17),
    "taiho": ("Taihō", ORDNANCE, "Artillery (Ordnance)", "Medium Cannon", 1, "3-2-1", "5+", 2, [], 21),
}

ASHIGARU = ["ashigaru-yari", "ashigaru-teppo", "ashigaru-teppo-skirm", "ashigaru-yumi", "ashigaru-yumi-skirm"]
SKIRMISHERS = ["ashigaru-teppo-skirm", "ashigaru-yumi-skirm"]
SOHEI = ["sohei", "sohei-yumi", "sohei-teppo"]
FOOT_SAMURAI = ["samurai-yumi", "samurai-yari"]
PEASANTS = ["peasant-yari", "peasant-teppo", "peasant-yumi"]
TEPPO = ["ashigaru-teppo", "ashigaru-teppo-skirm", "sohei-teppo", "peasant-teppo"]
YUMI = ["samurai-yumi", "sohei-yumi", "ashigaru-yumi", "ashigaru-yumi-skirm", "peasant-yumi"]

STRATAGEMS = [
    ("ambush", "Ambush", 25, "Before deployment, write down a piece of concealing terrain in your half of the table where one unit hides, with Marauders. It's revealed when an enemy comes within one of its moves, and may shoot at or charge one of them at once."),
    ("feigned-retreat", "Feigned Retreat", 25, "Once a game, one sonae moves until it's beyond 12\" of the enemy (disordered if it leaves a combat, unless its taishō passes a command roll). Enemy sonae that started within 12\" must pass a command roll or pursue one move."),
    ("flank-march", "Flank March", 25, "One sonae starts off the table. From the second turn the soutaishō may roll to bring it on at a point on any edge the next turn (the enemy picks the point on a blunder)."),
    ("forced-march", "Forced March", 15, "Your deployment zone is 6\" deeper."),
    ("local-guides", "Local Guides", 15, "Pick one piece of terrain: your army moves through it as open ground."),
    ("one-night-castle", "One-Night Castle", 25, "Before deployment, place a small wooden building up to 6\" by 6\" in your deployment zone (2+D6 structure points with Walls & Breaches)."),
    ("scouts", "Scouts", 15, "Choose who deploys first. If both armies have Scouts, neither does."),
    ("woodpecker-force", "Woodpecker Force", 25, "A unit hides in cover anywhere outside the enemy's deployment area. When an enemy unit comes within 12\", its taishō rolls: on a failure his units within 12\" take a break test, and the nearest steady one must charge it."),
]

NOBUNAGA = ("Oda Nobunaga", 10, 80, [
    "Demon King: a follow me order he gives when he joins a unit succeeds automatically. Once a game he may give a follow me order to a whole sonae, which must take the test.",
    "A unit he joins gets +2 to its combat result.",
])
HIDEYOSHI = ("Toyotomi Hideyoshi", 9, 60, [
    "A Leader, Not a Superior: his rally orders succeed automatically and remove 2 casualties (never the last). Or once he may forgo it to give one enemy taishō Dubious Loyalty.",
    "The first time a castle's structure points are reduced by his army, take off another D6.",
    "A unit he joins gets +1 to its combat result.",
])
IEYASU = ("Tokugawa Ieyasu", 10, 60, [
    "Patience and Forbearance: after deployment he may move one sonae up to three moves (with an order roll only to charge), and may join a unit in it.",
    "A unit he joins gets +2 to its combat result.",
])

RULES = {
    "hatamoto": "Hatamoto: the daimyō's bodyguard stays within one move of the soutaishō, takes orders only from him, and attacks any enemy within 2\" of his jinmaku. If he's killed it attacks the nearest enemy until destroyed.",
    "uma": "Uma-jirushi: with the hatamoto, it gives friendly units within 6\" +1 to their combat result. If the hatamoto is destroyed it's captured (3 VP), and the army takes -1 to its combat results until the end of its next turn.",
    "jinmaku": "Jinmaku: the soutaishō's screened headquarters. While he's inside, he rolls each turn for tsukai dice (two, four or six as he passes by 1, 2 or 3+), which let a taishō re-roll an order die; one more die for each 12\" past the first.",
    "nagae": "Nagae Yari: double hand-to-hand dice against horse to the front, and horse charging them from the front get no charge bonus (while steady). Not disordered by moving through or being moved through by friends, or by obstacles.",
    "challenges": "Challenges: after a successful order, a commander may challenge an enemy commander within 6\". Both roll a die and add their Command Rating; the higher by 2 or more takes the other's head. Refusing costs -1 Command Rating.",
    "dubious": "Dubious Loyalty: a sonae (one in the army) may take it for -5 points for its commander and each of its units. When it fails a whole-sonae order or blunders, roll: 4-5 it withdraws and idles for the turn, 6-7 it leaves the field.",
    "shinobi": "Shinobi: before deployment, assign shinobi models to secret missions (assassination, counter-espionage, distraction, misdirection, sabotage, sedition, spying).",
}

SPECIAL_RULES = [RULES["hatamoto"], RULES["uma"], RULES["jinmaku"], RULES["nagae"], RULES["challenges"], RULES["dubious"], RULES["shinobi"]]

COMMON_NOTES = [
    "Each sonae is led by a taishō and must have at least three units; the hatamoto stands outside every sonae with the soutaishō, and stratagems and shinobi models are bought as their own entry.",
    "The soutaishō's Command Rating is rolled before the battle (8 on 1-3, 9 on 4-6): the builder counts him at 8.",
    "Up to 50 points may be spent on stratagems, each at most once. Shinobi models may be bought for 5 points each if the players agree.",
    "The book's shares of the army are checked as \"up to\" a share of it, rounding up: a quarter of the units for horse, skirmishers and artillery, half the infantry for samurai, rōnin and sōhei.",
    "Dubious Loyalty, which a player may buy for one sonae at -5 points a model, isn't priced by the builder: take the points off yourself.",
]


def unit(prefix, key, *, name=None, cost=None, special=None, add=()):
    n, cat, kind, arm, h, s, m, st, spec, pts = UNITS[key]
    u = {"id": prefix + key, "name": name or n, "category": cat, "type": kind, "armament": arm, "handToHand": str(h)}
    if s is not None:
        u["shooting"] = str(s)
    u["morale"] = m
    u["stamina"] = str(st)
    rules = list(special if special is not None else spec) + list(add)
    if rules:
        u["special"] = rules
    u["cost"] = cost if cost is not None else pts
    return u


class Samurai:
    """One army list: its units, each brigade type's upgrades and the army-wide limits"""

    def __init__(self, nid, name, prefix, *, personae=(), periods=False):
        self.id, self.name, self.p = nid, name, prefix
        self.periods = periods
        self.units, self.caps, self.ratios, self.brigades = [], [], [], []
        self.options = []
        self.units.append({
            "id": prefix + "soutaisho", "name": "Soutaishō", "category": "Command", "type": "Command", "armament": "-",
            "special": ["Commander-in-chief"],
            "variants": [{"label": "Random Command Rating: 8 on 1-3, 9 on 4-6", "cost": 40, "staffRating": 8}]
            + [famous_variant(f) for f in personae],
        })

    def id_(self, key):
        return self.p + key

    def ids(self, keys):
        return [self.p + k for k in keys if any(u["id"] == self.p + k for u in self.units)]

    def add(self, *keys, **kw):
        for k in keys:
            self.units.append(unit(self.p, k, **kw))

    def taisho(self, label="Taishō", variants=((8, 40), (7, 20)), special=None, key="taisho"):
        u = {"id": self.p + key, "name": label, "category": "Command", "type": "Command", "armament": "-"}
        if special:
            u["special"] = list(special)
        u["variants"] = [{"label": f"Command Rating {r}", "cost": c, "staffRating": r} for r, c in variants]
        self.units.append(u)
        return u["id"]

    def option(self, oid, label, cost, keys, limit=None, **more):
        o = {"id": oid, "label": label, "cost": cost, "appliesTo": self.ids(keys)}
        if not o["appliesTo"]:
            return
        if limit is not None:
            o["limit"] = {"max": limit, "armyWide": True} if isinstance(limit, int) else limit
        o.update(more)
        self.options.append(o)

    def rule(self, name, cost, keys, limit=None, group=None, oid=None, **more):
        """An upgrade that gives the unit a special rule of that name"""
        if group:
            more["group"] = group
        self.option(oid or name.lower().replace(" ", "-").replace("+", ""), name, cost, keys, limit, addSpecial=[name], **more)

    def cap(self, keys, label, *, max=None, min=None, share=None, of_label=None, periods=None):
        c = {"unitIds": self.ids(keys)}
        if max is not None:
            c["max"] = max
        if min is not None:
            c["min"] = min
        if share:
            of, fraction = share
            c["share"] = {"of": self.ids(of), "fraction": fraction}
            if of_label:
                c["share"]["ofLabel"] = of_label
        if periods:
            c["periods"] = periods
        c["label"] = label
        self.caps.append(c)

    def slot(self, label, keys, lo=0, hi=ANY, **more):
        s = {"label": label, "unitIds": self.ids(keys), "min": lo, "max": hi}
        s.update(more)
        return s

    def brigade(self, key, name, slots, *, commander="taisho", lo=0, hi=20, units_min=None, note=None, **more):
        b = {"id": self.p + key, "name": name, "min": lo, "max": hi}
        if commander:
            b["commanderUnitId"] = self.p + commander
        b["slots"] = slots
        if units_min:
            b["maxBattalions"] = {"max": ANY, "min": units_min, "noun": "units"}
        b.update(more)
        if note:
            b["note"] = note
        self.brigades.append(b)
        return b

    def stratagems(self, free=(), shinobi=(5, 12)):
        """The stratagems (at most 50 points, each once) and shinobi models, bought as one entry with no commander"""
        for sid, label, cost, text in STRATAGEMS:
            u = {"id": self.p + "stratagem-" + sid, "name": label, "category": SUPPORT, "type": "Stratagem", "armament": "-",
                 "special": [text], "cost": 0 if sid in free else cost}
            if sid in free:
                u["special"].append("Free for this clan, once a game.")
            self.units.append(u)
        each, most = shinobi
        self.units.append({
            "id": self.p + "shinobi", "name": "Shinobi", "category": SUPPORT, "type": "Shinobi", "armament": "-",
            "special": [RULES["shinobi"]],
            "variants": [{"label": f"{n} shinobi", "cost": n * each} for n in range(1, most + 1)],
        })
        ids = [self.p + "stratagem-" + s[0] for s in STRATAGEMS]
        weights = {self.p + "stratagem-" + sid: (0 if sid in free else cost) for sid, _, cost, _ in STRATAGEMS}
        self.brigade("stratagems", "Stratagems & Shinobi", [
            {"label": "Stratagems", "unitIds": ids, "min": 0, "max": len(ids),
             "unitLimits": [{"unitId": i, "max": 1} for i in ids]},
            {"label": "Shinobi", "unitIds": [self.p + "shinobi"], "min": 0, "max": 1},
        ], commander=None, lo=0, hi=1,
            maxBattalions={"max": 50, "countSlotIndices": [0], "weights": weights, "noun": "points of stratagems"},
            note="Up to 50 points of stratagems, each at most once")

    def build(self, blurb, flag, notes=(), special_rules=SPECIAL_RULES, common_notes=COMMON_NOTES):
        for b in self.brigades:
            opts = [o for o in self.options if set(o["appliesTo"]) & {i for s in b["slots"] for i in s["unitIds"]}]
            if opts:
                b["options"] = [dict(o, appliesTo=[i for i in o["appliesTo"] if any(i in s["unitIds"] for s in b["slots"])]) for o in opts]
        nation = {"id": self.id, "name": self.name, "blurb": blurb, "flagFile": flag, "unitNouns": NOUNS}
        if self.periods:
            nation["periods"] = PERIODS
            nation["periodRequired"] = True
        nation.update({"units": self.units, "brigades": self.brigades})
        if self.caps:
            nation["armyUnitCaps"] = self.caps
        if self.ratios:
            nation["unitRatioCaps"] = self.ratios
        nation["upgradesModelled"] = True
        nation["notes"] = list(common_notes) + list(notes)
        if special_rules:
            nation["specialRules"] = list(special_rules)
        return nation


# ---------------------------------------------------------------------------------------------------------------
# The samurai clans

CLAN_UNITS = ["hatamoto-horse", "hatamoto-foot", "samurai-horse", "samurai-yumi", "samurai-yari", "ronin", *SOHEI,
              *ASHIGARU, "ozutsu", "taiho"]
NON_SKIRMISH_FOOT = ["hatamoto-foot", "samurai-yumi", "samurai-yari", "ronin", *SOHEI, "ashigaru-yari", "ashigaru-teppo", "ashigaru-yumi"]
ALL_FIGHTING = CLAN_UNITS + PEASANTS


def clan(nid, name, prefix, *, personae=(), period=None, horse_per_sonae=1, sohei=1, hatamoto=1, free=(),
         extra_units=(), upgrades=None, notes=(), blurb, flag):
    """A samurai clan army: period is None for both periods (chosen in the builder), or EARLY or LATE where the
    clan only fought in one of them"""
    a = Samurai(nid, name, prefix, personae=personae, periods=period is None)
    a.taisho(special=["Leads a sonae"])
    a.add(*CLAN_UNITS)
    for k in extra_units:
        a.units.append(k(prefix))
    horse_ids = [u["id"][len(prefix):] for u in a.units if u["category"] == HORSE and not u["id"].endswith("hatamoto-horse")]
    line_foot = [k for k in NON_SKIRMISH_FOOT if k != "hatamoto-foot"]

    # Upgrades any clan army may take
    a.rule("Uma-jirushi", 5, ["hatamoto-horse", "hatamoto-foot"], limit=1, oid="uma-jirushi")
    a.option("naginata", "Naginata or nodachi", 2, ["samurai-yari"], addSpecial=["Double-handed Infantry Arms"],
             group="arms")
    a.option("stockade", "Improvised stockade", 5, ["ashigaru-teppo", "ashigaru-yumi"], addSpecial=["Stockade"])
    if upgrades:
        upgrades(a)

    hatamoto_slot = a.slot("Hatamoto", ["hatamoto-horse", "hatamoto-foot"], 1, hatamoto)
    a.brigade("hatamoto", "Hatamoto", [hatamoto_slot], commander=None, lo=1, hi=1,
              note="The daimyō's bodyguard, with the soutaishō" + (" (a second one free, in place of the Oda clan rules)" if hatamoto > 1 else ""))
    a.brigade("sonae", "Sonae", [
        a.slot("Horse", horse_ids, 0, horse_per_sonae),
        a.slot("Infantry", line_foot),
        a.slot("Skirmishers", SKIRMISHERS, 0, 2, requiresBrigadeCount={"unitIds": a.ids(line_foot), "min": 1}),
    ], lo=1, units_min=3, note=f"At least 3 units; up to {'two' if horse_per_sonae == 2 else 'one'} horse, and two skirmishers if it has other infantry")
    a.brigade("horse-sonae", "Horse Sonae", [a.slot("Horse", horse_ids, 3)], note="All horse: at least 3 units")
    art = a.brigade("artillery-sonae", "Artillery Sonae", [a.slot("Artillery", ["ozutsu", "taiho"], 1, 2 if period != LATE else 4)],
                    hi=1 if period != LATE else 2, note="Up to 2 artillery units in the army (4 in one or two sonae after 1575)")
    if period is None:
        art["periodOverrides"] = {LATE: {"max": 2}}
        art["slots"][0]["periodOverrides"] = {LATE: {"max": 4}}

    everything = [u["id"][len(prefix):] for u in a.units if u["category"] in (HORSE, FOOT, ORDNANCE)]
    infantry = [u["id"][len(prefix):] for u in a.units if u["category"] == FOOT]
    others = [k for k in everything if k not in NON_SKIRMISH_FOOT]
    a.cap(others, "horse, skirmishers or artillery", share=(everything, 0.25))
    a.cap([k for k in infantry if k not in ASHIGARU], "samurai, rōnin, sōhei or hatamoto", share=(infantry, 0.5), of_label="infantry")
    if period != LATE:
        a.cap(["ashigaru-teppo", "ashigaru-teppo-skirm"], "armed with teppō", share=(ASHIGARU, 0.25), of_label="ashigaru",
              periods=[EARLY] if period is None else None)
    if period != EARLY:
        a.cap(["ashigaru-teppo", "ashigaru-teppo-skirm"], "armed with teppō", share=(ASHIGARU, 0.5), of_label="ashigaru",
              periods=[LATE] if period is None else None)
    a.cap(["ozutsu", "taiho"], "artillery", max=2 if period != LATE else 4, periods=[EARLY] if period is None else None)
    if period is None:
        a.cap(["ozutsu", "taiho"], "artillery", max=4, periods=[LATE])
    a.cap(SOHEI, "sōhei", max=sohei)
    a.stratagems(free=free)
    clan_notes = ["The soutaishō uses the Jinmaku rule.", *notes]
    return a.build(blurb, flag, clan_notes)


def oda_rules(a):
    a.rule("Superbly Drilled", 5, ASHIGARU, oid="oda-drilled")
    a.rule("Tough Fighters", 2, ["ashigaru-yari"], oid="oda-tough")
    teppo_fire(a)


def teppo_fire(a):
    a.rule("First Fire", 1, ["ashigaru-teppo", "ashigaru-teppo-skirm", "sohei-teppo"], group="teppo-drill")
    a.rule("Sharpshooters", 3, ["ashigaru-teppo", "ashigaru-teppo-skirm", "sohei-teppo"], group="teppo-drill", oid="teppo-sharpshooters")


def matsudaira_rules(a):
    a.rule("Stubborn", 5, ["samurai-horse", *FOOT_SAMURAI])


def toyotomi_rules(a):
    oda_rules(a)
    # "A hatamoto unit without cost, instead of using the Oda Clan special rules": the second hatamoto is free
    for k, c in (("hatamoto-horse", 37), ("hatamoto-foot", 28)):
        a.option(f"free-{k}", "Second hatamoto, free", -c, [k],
                 limit={"max": 1, "armyWide": True, "sharedWith": [f"free-{o}" for o in ("hatamoto-horse", "hatamoto-foot") if o != k]})


def takeda_rules(a):
    a.rule("Ferocious Charge", 5, ["hatamoto-horse", "samurai-horse"], group="charge")
    a.rule("Terrifying Charge", 5, ["hatamoto-horse", "samurai-horse"], group="charge")
    teppo_fire(a)


def uesugi_rules(a):
    a.rule("Superbly Drilled", 5, ["hatamoto-foot", *FOOT_SAMURAI, "ronin", *SOHEI, *ASHIGARU])


def hojo_rules(a):
    a.rule("Superbly Drilled", 5, ["hatamoto-foot", *FOOT_SAMURAI, "ronin", *SOHEI, *ASHIGARU])
    a.option("hojo-free", "Free (Hōjō clan rule)", -29, ["ashigaru-yari"], limit=1)


def shimazu_rules(a):
    a.rule("Sharpshooters", 3, [*YUMI, "samurai-horse-yumi"])


def shimazu_bow_horse(prefix):
    """Shimazu horse may take yumi (Shooting 1) for +2: a unit of its own, so it can shoot"""
    UNITS["samurai-horse-yumi"] = ("Samurai horsemen with yumi", HORSE, "Horse", "Yari, sword, yumi", 9, 1, "4+", 4,
                                   ["Brave", "Tough Fighters", "Valiant"], 58)
    return unit(prefix, "samurai-horse-yumi")


def mori_rules(a):
    a.rule("Marauders", 5, ["samurai-horse", *FOOT_SAMURAI])


def imagawa_rules(a):
    a.rule("Crack", 3, ["samurai-horse", *FOOT_SAMURAI], oid="crack")
    a.rule("Crack", 4, ["hatamoto-horse", "hatamoto-foot"], oid="crack-hatamoto")
    a.rule("Superbly Drilled", 5, ["hatamoto-horse", "hatamoto-foot", "samurai-horse", *FOOT_SAMURAI])


def date_rules(a):
    a.option("nodachi-free", "Nodachi (free)", 0, FOOT_SAMURAI, limit=4, addSpecial=["Double-handed Infantry Arms"], group="arms")
    a.rule("Eager", 3, ["samurai-horse", *FOOT_SAMURAI])


def both(*fs):
    def go(a):
        for f in fs:
            f(a)
    return go


KAMON = "/flags/kamon-{}.svg"


def generic():
    return clan("samurai-clan", "Samurai Clan Army", "wsc-", personae=(NOBUNAGA, HIDEYOSHI, IEYASU),
                blurb="A daimyō's army of the Sengoku Jidai, taking none of the clan rules: samurai and ashigaru in their sonae around the hatamoto.",
                flag=KAMON.format("ashikaga"),
                notes=["The dramatis personae may lead the army as its soutaishō: pick one as his rating, in place of his 40 points."])


def oda():
    return clan("oda", "Oda Clan", "wso-", personae=(NOBUNAGA, HIDEYOSHI), upgrades=oda_rules,
                blurb="Oda Nobunaga's army, first to drill its ashigaru with the long nagae yari and to fire its teppō in volleys: the clan that came nearest to uniting Japan.",
                flag=KAMON.format("oda"),
                notes=["Ashigaru may be Superbly Drilled (+5), nagae yari units Tough Fighters (+2), and teppō units First Fire (+1) or Sharpshooters (+3).",
                       "Hideyoshi led Oda armies as Nobunaga's general before he founded his own clan."])


def toyotomi():
    return clan("toyotomi", "Toyotomi Clan", "wst-", personae=(HIDEYOSHI,), period=LATE, upgrades=toyotomi_rules, hatamoto=2,
                blurb="Toyotomi Hideyoshi's army from 1586, as imperial regent: Nobunaga's methods, and samurai from across Japan drawn to his banner.",
                flag=KAMON.format("toyotomi"),
                notes=["The clan came into being in 1586, so the list uses the rules for battles after 1575.",
                       "The clan uses the Oda rules, or instead takes a second hatamoto unit free: the builder doesn't stop you taking both, so take one or the other."])


def matsudaira():
    return clan("matsudaira", "Matsudaira Clan", "wsm-", personae=(IEYASU,), period=EARLY, upgrades=matsudaira_rules,
                blurb="The dour, rustic samurai of Mikawa under Matsudaira Motoyasu, the future Tokugawa Ieyasu, until 1569.",
                flag=KAMON.format("matsudaira"),
                notes=["The clan became the Tokugawa in 1569, so the list uses the rules for battles before 1575.",
                       "Samurai may be Stubborn (+5)."])


def tokugawa():
    return clan("tokugawa", "Tokugawa Clan", "wstk-", personae=(IEYASU,), upgrades=both(oda_rules, matsudaira_rules),
                blurb="Tokugawa Ieyasu's army from 1569: Nobunaga's ally at Anegawa and Nagashino, and in the end master of Japan.",
                flag=KAMON.format("tokugawa"),
                notes=["The clan uses both the Oda and the Matsudaira rules."])


def takeda():
    return clan("takeda", "Takeda Clan", "wstd-", horse_per_sonae=2, upgrades=takeda_rules,
                blurb="Takeda Shingen, the Tiger of Kai, and his feared horsemen of the interior highlands.",
                flag=KAMON.format("takeda"),
                notes=["Horse may have Ferocious Charge or Terrifying Charge (+5), each sonae may have two units of horse, and teppō units may be First Fire (+1) or Sharpshooters (+3)."])


def uesugi():
    return clan("uesugi", "Uesugi Clan", "wsu-", sohei=2, upgrades=uesugi_rules,
                blurb="Uesugi Kenshin, devotee of Bishamon, and his army drilled in the 'winding wheel' formation.",
                flag=KAMON.format("uesugi"),
                notes=["Infantry may be Superbly Drilled (+5), and the army may have two units of sōhei."])


def hojo():
    return clan("hojo", "Hōjō Clan", "wsh-", upgrades=hojo_rules,
                blurb="The wealthy Hōjō of the Kantō plain, rivals of the Uesugi and the Takeda, until Hideyoshi's siege of Odawara in 1590.",
                flag=KAMON.format("hojo"),
                notes=["One unit of ashigaru with yari is free, and infantry may be Superbly Drilled (+5)."])


def shimazu():
    return clan("shimazu", "Shimazu Clan", "wss-", upgrades=shimazu_rules, free=("feigned-retreat",),
                extra_units=(shimazu_bow_horse,),
                blurb="The Shimazu of Kyūshū, masters of the feigned retreat and of the yumi.",
                flag=KAMON.format("shimazu"),
                notes=["Feigned Retreat is free, samurai horsemen may take yumi (Shooting 1, +2), and units with yumi may be Sharpshooters (+3)."])


def mori():
    return clan("mori", "Mōri Clan", "wsmo-", upgrades=mori_rules, free=("flank-march",),
                blurb="Mōri Motonari's clan of western Honshū, which won its lands by deception and surprise, and its fleet.",
                flag=KAMON.format("mori"),
                notes=["Flank March is free, and samurai may be Marauders (+5)."])


def imagawa():
    return clan("imagawa", "Imagawa Clan", "wsi-", upgrades=imagawa_rules,
                blurb="The noble Imagawa of Suruga, of the shōgun's bloodline, until Okehazama in 1560.",
                flag=KAMON.format("imagawa"),
                notes=["Samurai may be Crack (+3, +4 for the hatamoto) and Superbly Drilled (+5)."])


def date():
    return clan("date", "Date Clan", "wsd-", upgrades=date_rules,
                blurb="The Date of the north under the one-eyed dragon, Masamune: fierce charges and the great nodachi.",
                flag=KAMON.format("date"),
                notes=["Up to four units of samurai foot may have nodachi (Double-handed Infantry Arms) free, and samurai may be Eager (+3)."])


# ---------------------------------------------------------------------------------------------------------------
# The Ikkō-ikki and the shinobi


def ikko_ikki():
    a = Samurai("ikko-ikki", "Ikkō-ikki", "wsk-")
    a.taisho(special=["Leads a sonae"])
    a.add("samurai-horse", *FOOT_SAMURAI, "ronin", *SOHEI, *ASHIGARU, *PEASANTS)
    a.option("naginata", "Naginata or nodachi", 2, ["samurai-yari"], addSpecial=["Double-handed Infantry Arms"])
    a.option("stockade", "Improvised stockade", 5, ["ashigaru-teppo", "ashigaru-yumi"], addSpecial=["Stockade"])
    samurai = ["samurai-horse", *FOOT_SAMURAI, "ronin", "ashigaru-yari", "ashigaru-teppo", "ashigaru-yumi"]
    a.brigade("sonae-samurai", "Sonae with samurai or ashigaru", [
        a.slot("Samurai, rōnin or ashigaru", samurai, 0, 1),
        a.slot("Ashigaru skirmishers", SKIRMISHERS, 0, 2),
        a.slot("Sōhei", SOHEI),
        a.slot("Peasants", PEASANTS),
    ], hi=4, units_min=3,
        maxChoices={"max": 1, "choices": [{"slotIndex": 0}, {"slotIndex": 1}], "label": "one unit of samurai or ashigaru (or two of skirmishers)"},
        note="At least 3 units, with one unit of samurai, rōnin or ashigaru (or two of ashigaru skirmishers): up to four such sonae")
    a.brigade("sonae", "Sonae", [a.slot("Sōhei", SOHEI), a.slot("Peasants", PEASANTS)], lo=0, units_min=3,
              note="At least 3 units of sōhei and peasants")
    everything = [u["id"][len(a.p):] for u in a.units if u["category"] in (HORSE, FOOT)]
    infantry = [u["id"][len(a.p):] for u in a.units if u["category"] == FOOT]
    a.cap(["samurai-horse", *SKIRMISHERS], "horse or skirmishers", share=(everything, 0.25))
    a.cap([k for k in everything if k not in PEASANTS], "other than peasants", share=(everything, 0.75))
    a.cap(SOHEI, "sōhei", share=(everything, 0.5))
    a.cap(TEPPO, "armed with teppō", share=(infantry, 0.25), of_label="infantry")
    a.stratagems()
    return a.build(
        "The leagues of the Jōdo Shinshū faithful: sōhei and armed peasants under the abbots of Ishiyama Hongan-ji, who defied Nobunaga for a decade.",
        KAMON.format("ikko-ikki"),
        notes=["An Ikkō-ikki army has no hatamoto, no artillery and no jinmaku.",
               "At least a quarter of the units must be peasants: the builder checks that the rest are no more than three quarters, rounding up.",
               "Samurai horsemen count as the sonae's samurai unit. Two units of ashigaru skirmishers count as one unit of ashigaru, so a sonae may have two of them instead."],
        special_rules=[RULES["nagae"], RULES["challenges"], RULES["dubious"], RULES["shinobi"]],
        common_notes=[
            "Each sonae is led by a taishō and must have at least three units; stratagems and shinobi models are bought as their own entry.",
            COMMON_NOTES[1], COMMON_NOTES[2],
            "The book's shares of the army are checked as \"up to\" a share of it, rounding up: a quarter of the units for horse and skirmishers, half for sōhei, a quarter of the infantry for teppō.",
            COMMON_NOTES[4]],
    )


def shinobi():
    a = Samurai("shinobi-of-iga", "Shinobi of Iga", "wsg-")
    a.taisho(label="Shinobi Commander", variants=((8, 0),), special=["Leads a single unit", "May not issue or be issued challenges"])
    stubborn = lambda key, cost, add=("Stubborn",), drop=(): unit(
        a.p, key, cost=cost, special=[r for r in UNITS[key][8] if r not in drop] + list(add))
    a.units += [
        stubborn("samurai-yumi", 58), stubborn("samurai-yari", 52), stubborn("ronin", 42),
        unit(a.p, "ashigaru-teppo"), unit(a.p, "ashigaru-yumi"),
        stubborn("ashigaru-teppo-skirm", 29, add=("Fire and Evade", "Sharpshooters", "Stubborn")),
        stubborn("ashigaru-yumi-skirm", 29, add=("Fire and Evade", "Sharpshooters", "Stubborn")),
        stubborn("peasant-yari", 33, drop=("Freshly Raised +1", "Militia")),
        stubborn("peasant-teppo", 38, add=("Fire and Evade", "Sharpshooters", "Stubborn"), drop=("Freshly Raised +1", "Militia")),
        stubborn("peasant-yumi", 33, drop=("Freshly Raised +1", "Militia")),
    ]
    a.option("naginata", "Naginata or nodachi", 2, ["samurai-yari"], addSpecial=["Double-handed Infantry Arms"])
    a.rule("Sharpshooters", 3, ["samurai-yumi"])
    every = [u["id"][len(a.p):] for u in a.units if u["category"] == FOOT]
    a.brigade("band", "Shinobi Band", [a.slot("Unit", every, 1, 1)], lo=1, hi=40,
              note="Each unit is its own sonae, under a commander with Command Rating 8")
    missile = ["ashigaru-teppo", "ashigaru-yumi", *SKIRMISHERS, "peasant-teppo", "peasant-yumi"]
    a.cap(missile, "ashigaru or peasant missile troops", share=(every, 0.5))
    a.cap(["ashigaru-teppo", "ashigaru-teppo-skirm", "peasant-teppo"], "armed with teppō", share=(missile, 0.5), of_label="missile troops")
    a.cap([*FOOT_SAMURAI, "ronin"], "samurai infantry or rōnin", max=3)
    a.stratagems(shinobi=(3, 8))
    return a.build(
        "The commoners of Iga Province, who fought the daimyō with ambush, stealth and subterfuge, until Nobunaga's invasion of 1581.",
        KAMON.format("iga"),
        notes=["The army has no sonae: each unit is its own, led by a commander of Command Rating 8. The book doesn't price these commanders, so the builder counts them free.",
               "All its units change formation and evade as infantry skirmishers, and the army breaks when a quarter of its units are lost.",
               "Peasants lose Militia and Freshly Raised and gain Stubborn (33 points; 38 with teppō, which also gain Fire and Evade and Sharpshooters). Samurai and rōnin gain Stubborn (+5).",
               "Shinobi models cost 3 points each, up to eight."],
        special_rules=[RULES["challenges"], RULES["shinobi"]],
        common_notes=[COMMON_NOTES[1], "Up to 50 points may be spent on stratagems, each at most once."],
    )


LISTS = [generic, oda, toyotomi, matsudaira, tokugawa, takeda, uesugi, hojo, shimazu, mori, imagawa, date, ikko_ikki, shinobi]

SUPPLEMENT_JSON = {
    "id": "wars-of-the-samurai",
    "ruleset": "pike-and-shotte",
    "name": "Wars of the Samurai",
    "blurb": "Pike & Shotte supplement covering the wars of Japan's Sengoku Jidai: the samurai clans, the Ikkō-ikki and the shinobi of Iga.",
    "year": 1467,
    "link": {"label": "Wars of the Samurai at Warlord Games", "url": "https://store.warlordgames.com/products/wars-of-the-samurai-pike-shotte-supplement-with-yasuke-the-black-samurai-special-miniature"},
    "terms": {"brigade": "sonae", "brigades": "sonae", "armyCommander": "soutaishō"},
}


# The headings the book's lists are shown under
GROUPS = {
    "The samurai clans": ["samurai-clan", "oda", "toyotomi", "matsudaira", "tokugawa", "takeda", "uesugi", "hojo", "shimazu",
                          "mori", "imagawa", "date"],
    "Other armies": ["ikko-ikki", "shinobi-of-iga"],
}


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    for make in LISTS:
        nation = grouped(make(), GROUPS)
        write(OUT / f"{nation['id']}.json", nation)
