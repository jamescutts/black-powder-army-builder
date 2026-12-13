"""Writes The Last Argument of Kings (Black Powder, the wars of the 18th century, 1700-1775) army lists as nation JSON.

The book's lists have no points. Each gives a table of unit templates, a command table of Staff Ratings with their
restrictions, and each unit type's share of the army, e.g. "Prussian infantry (30-50% per army)", with its optional
upgrades. So every list here is `noPoints`: the builder counts units, not points, and checks the shares against the
army's units ("up to" shares rounding up, as the site does for every book; "at least" shares rounding up too).

The book sets no brigade organisation, so each list has one brigade type taking any number of infantry, cavalry and
artillery, as the Pike & Shotte battalia does, and its limits are army-wide. Famous generals lead the army. Their
dates ("1704-1711 only") are in their names but aren't checked.

The lists (pages 24-99): the British in Europe (with the allies of the British, p. 25), the Swedes, the Russians, the
Ottomans, the Austrians, the French in Europe, the Highland Army of the '45 and the Prussians; then the colonial
wars: the British and French in America (each its own list with the colonial templates, p. 93), the Native
Americans, the Europeans in India and the native armies of India.

Run from the repository root:  python3 scripts/lists/last_argument_of_kings.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/supplements/last-argument-of-kings/nations"

# A brigade takes any number of each: the builder shows a max this high as no limit (lib/limitBadge.ts NO_LIMIT)
ANY = 99

INF, CAV, ART = "Infantry", "Cavalry", "Artillery"
MUSKET, SWORD, GUNS = "Smoothbore Musket", "Sword", "Smoothbore Artillery"
REG_INF, IRR_INF, REG_CAV, IRR_CAV = "Regular Infantry", "Irregular Infantry", "Regular Cavalry", "Irregular Cavalry"

SKIRMISH = "Always allowed to skirmish"

COMMON_NOTES = [
    "The Last Argument of Kings has no points: each unit type is a share of the army's units, so the builder counts "
    "units, not points.",
    "The book offers its shares as a guide to a balanced game. The builder checks them against the army's units, "
    "commanders not counted, rounding up: \"up to 20%\" of a 12-unit army allows 3.",
    "The book sets no brigade organisation: any brigade can take any of the list's infantry, cavalry and artillery, "
    "and the limits are checked across the army.",
    "Dates in a general's or unit's name (\"1704-1711 only\") are the book's, but the builder doesn't check them.",
]

# The period rules (pp. 16-19), paraphrased
PERIOD_RULES = [
    "Formations: no attack column in this period. A march column forms line only by turning left or right, so it "
    "presents its flank to do so (only the Prussians of the Seven Years' War may form line on the head of a column).",
    "Platoon Firing: one extra die when shooting at troops who don't use it; cancelled when both sides have it, and "
    "not for Shaken or Disordered units.",
    "Moving and firing (optional): an infantry unit that has moved more than once can't fire.",
    "Interpenetration (optional): a unit that interpenetrates, or is interpenetrated by, a friend loses half its move.",
    "Plug bayonets: a unit may fit bayonets before a charge, or when charged (then one die of closing fire), and "
    "can't fire again for the rest of the game; fighting without them, it loses two dice in hand-to-hand.",
    "Capture the colours: a unit broken in mêlée loses its colours to the victor on a 6, a beaten unit that retires "
    "on a double 6. A unit without its colours has -1 on Break tests; in a drawn game, most colours taken wins.",
    "Dragoons: may dismount at the end of a move without an order, and fire mounted at -1. Remounting needs an order "
    "and half a move.",
    "Cavalry charging infantry: infantry count +1 in combat resolution for each flank secured by terrain against "
    "cavalry, and a 6 in closing fire disorders the cavalry and sends it back. Disordered cavalry can't close with "
    "steady infantry.",
    "Artillery: foot artillery, once deployed, may only turn to fire. One battalion gun (a light gun) to every three "
    "battalions, rather than more dice.",
]

ELEPHANT_RULES = (
    "Elephants (pp. 18-19): always Heavy Cavalry +D3; cavalry beaten in mêlée by them take -1 on Break tests; a 3+ "
    "Morale save against infantry with mêlée weapons only (armoured: one pip better against muskets, not cannon); move "
    "as infantry, never more than twice; a broken unit stampedes 24\" away, through anything in its path, and is "
    "removed, those it passes through taking a Break test at -1."
)


def slug(text):
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-").replace("--", "-").replace("--", "-")


class Army:
    """One list: its units, upgrades and army-wide limits, built up entry by entry"""

    def __init__(self, nid, name, p, *, inf=True, cav=True, art=True, brigade_name="Brigade",
                 commander_name="Brigade Commander", slot_labels=None):
        self.id, self.name, self.p = nid, name, p
        self.units, self.options, self.caps, self.ratios, self.ratings = [], [], [], [], []
        self.cats = [c for c, on in ((INF, inf), (CAV, cav), (ART, art)) if on]
        self.brigade_name, self.commander_name = brigade_name, commander_name
        self.slot_labels = slot_labels or {}
        self.army_command = None
        self.brigade_command = None
        self.command_optional = False
        self.specials = []
        self.hidden = set()
        self.notes = []

    def uid(self, key):
        return self.p + key

    # ─── Command ───

    def command(self, chief, brigade, *, optional=False):
        """The army's commander and the brigades' as their Staff Ratings: each a list of variants made with
        rated() or famous()"""
        self.army_command = {"id": self.uid("cinc"), "name": "Commander-in-Chief", "category": "Command",
                             "type": "Command", "armament": "-", "variants": list(chief)}
        self.brigade_command = {"id": self.uid("commander"), "name": self.commander_name, "category": "Command",
                                "type": "Command", "armament": "-", "variants": list(brigade)}
        self.command_optional = optional

    def rating(self, rating, lo=None, hi=None, brigades_only=False, label=None):
        """How many of the army's generals may (or must) have a Staff Rating; famous generals aren't counted"""
        r = {"rating": rating}
        if lo is not None:
            r["min"] = lo
        if hi is not None:
            r["max"] = hi
        if brigades_only:
            r["unitIds"] = [self.uid("commander")]
            r["label"] = label or "Brigade commanders"
        self.ratings.append(r)

    # ─── Units ───

    def add(self, key, name, cat, kind, arm, h2h, sh, mor, sta, special=(), *, up=(), share=None, at_least=None,
            most=None, hidden=False):
        """A template from the list's table: share and at_least are fractions of the army's units, most a number"""
        u = {"id": self.uid(key), "name": name, "category": cat, "type": kind, "armament": arm, "handToHand": str(h2h)}
        if sh is not None:
            u["shooting"] = str(sh)
        u["morale"] = str(mor)
        u["stamina"] = str(sta)
        if special:
            u["special"] = list(special)
        u["cost"] = 0
        self.units.append(u)
        if hidden:
            # Only had through another unit's upgrade (a swapTo), not offered in the brigade
            self.hidden.add(u["id"])
        for o in up:
            self.upgrade(key, o)
        if share is not None or at_least is not None or most is not None:
            self.limit([key], name, share=share, at_least=at_least, most=most)
        return u["id"]

    def upgrade(self, key, o):
        """An optional upgrade: a rule's name, or a dict of the option's fields with a "label" """
        if isinstance(o, str):
            o = {"label": o}
        o = dict(o)
        label = o.pop("label")
        rules = o.pop("add", None)
        o.setdefault("addSpecial", [label] if rules is None else list(rules))
        if not o["addSpecial"]:
            del o["addSpecial"]
        if "max" in o:
            o["limit"] = {"max": o.pop("max"), "armyWide": True}
        if "half" in o:
            o.pop("half")
            o["limit"] = {"share": {"fraction": 0.5}, "armyWide": True}
        keys = o.pop("keys", [key])
        oid = o.pop("id", slug(label)) + "-" + key
        self.options.append({"id": oid, "label": label, "cost": 0, "appliesTo": [self.uid(k) for k in keys], **o})

    def fighting(self):
        return [u["id"] for u in self.units if u["category"] != "Command"]

    def ids(self, cat):
        return [u["id"] for u in self.units if u["category"] == cat]

    def limit(self, keys, label, *, share=None, at_least=None, most=None, of=None, of_label=None):
        """A cap across the army: a share of the army's units (or of `of`), or a number"""
        c = {"unitIds": [self.uid(k) for k in keys]}
        if most is not None:
            c["max"] = most
        # Filled in once every unit is known (build), as the share is of them all
        if share is not None:
            c["share"] = {"of": of, "fraction": share, "ofLabel": of_label or "units in the army"}
        if at_least is not None:
            c["minShare"] = {"of": of, "fraction": at_least, "ofLabel": of_label or "units in the army"}
        c["label"] = label
        self.caps.append(c)

    def per(self, keys, per_keys, ratio, per_label, label, each=1):
        """At most `each` of these units for every `ratio` of the others, e.g. one gun per three infantry units"""
        self.ratios.append({
            "capUnitIds": [self.uid(k) for k in keys],
            "perUnitIds": [self.uid(k) for k in per_keys],
            "ratio": ratio,
            "each": each,
            "perLabel": per_label,
            "label": label,
        })

    def guns_per_infantry(self, ratio, label, per_label=None):
        words = {2: "two", 3: "three", 5: "five"}
        self.ratios.append({
            "capUnitIds": self.ids(ART),
            "perUnitIds": self.ids(INF),
            "ratio": ratio,
            "each": 1,
            "perLabel": per_label or f"{words[ratio]} infantry units",
            "label": label,
        })

    def cavalry_share(self, fraction):
        self.caps.append({"unitIds": self.ids(CAV), "share": {"of": None, "fraction": fraction,
                                                               "ofLabel": "units in the army"}, "label": "Cavalry"})

    # ─── The list ───

    def build(self, blurb, flags, group, notes=(), special_rules=()):
        fighting = self.fighting()
        for c in self.caps:
            for k in ("share", "minShare"):
                if k in c and c[k]["of"] is None:
                    c[k]["of"] = fighting
                elif k in c and isinstance(c[k]["of"], list) and c[k]["of"] and not c[k]["of"][0].startswith(self.p):
                    c[k]["of"] = [self.uid(x) for x in c[k]["of"]]
        labels = {INF: "Infantry", CAV: "Cavalry", ART: "Artillery", **self.slot_labels}
        brigade = {
            "id": self.uid("brigade"),
            "name": self.brigade_name,
            "min": 1,
            "max": 20,
            "commanderUnitId": self.uid("commander"),
            "slots": [{"label": labels[cat], "unitIds": [u for u in self.ids(cat) if u not in self.hidden], "min": 0,
                       "max": ANY} for cat in self.cats],
            "options": self.options,
        }
        nation = {"id": self.id, "name": self.name, "blurb": blurb, "group": group}
        if len(flags) == 1:
            nation["flagFile"] = flags[0]
        else:
            nation["flagFiles"] = list(flags)
        nation["unitNouns"] = {INF: ["unit", "units"], CAV: ["unit", "units"], ART: ["unit", "units"]}
        nation["noPoints"] = True
        nation["units"] = [self.army_command, self.brigade_command, *self.units]
        nation["brigades"] = [brigade]
        if self.command_optional:
            nation["armyCommandOptional"] = True
        if self.ratings:
            nation["commanderRatingLimits"] = self.ratings
        if self.caps:
            nation["armyUnitCaps"] = self.caps
        if self.ratios:
            nation["unitRatioCaps"] = self.ratios
        nation["upgradesModelled"] = True
        nation["notes"] = COMMON_NOTES + list(notes) + self.notes
        nation["specialRules"] = list(special_rules) + PERIOD_RULES
        return nation


def portrait(file, title, artist, date=None, focus="50% 20%"):
    """A public-domain portrait from Wikimedia Commons, by its file's name, served from public/portraits at 250px
    under the name scripts/localise-images.mjs gives it; `page` credits it"""
    import re
    import unicodedata
    from urllib.parse import quote
    stem = unicodedata.normalize("NFKD", file.rsplit(".", 1)[0])
    stem = re.sub(r"[^a-z0-9]+", "-", "".join(c for c in stem if not unicodedata.combining(c)).lower()).strip("-")
    p = {"src": f"/portraits/{stem}-250.jpg", "title": title, "artist": artist,
         "page": "https://commons.wikimedia.org/wiki/File:" + quote(file.replace(" ", "_")), "focus": focus}
    if date:
        p["date"] = date
    return p


def rated(label, rating, note=None):
    return {"label": f"{label} (Staff Rating {rating}{f', {note}' if note else ''})", "cost": 0, "staffRating": rating}


def famous(name, rating, rules, dates=None, picture=None):
    when = f", {dates} only" if dates else ""
    v = {"label": f"{name} (Staff Rating {rating}{when})", "cost": 0, "staffRating": rating, "famous": True,
         "name": name, "special": list(rules)}
    if picture:
        v["portrait"] = picture
    return v


EXCELLENT = lambda: rated("Excellent Commander", 9)
AVERAGE = lambda: rated("Average Commander", 8)
POOR = lambda: rated("Poor Commander", 7)
IDIOT = lambda: rated("Idiot Commander", 6)


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


EUROPE, FORTY_FIVE, COLONIES = "The wars in Europe", "The Forty-Five", "The colonies"

BRITAIN, FRANCE = "/flags/britain-1707.svg", "/flags/france-bourbon.svg"

# ─── Famous generals (their special rules, paraphrased) ──────────────────────────────────────────────────────

MARLBOROUGH = famous("The Duke of Marlborough", 9, [
    "Strategic Genius: in the first turn he joins any one brigade, which takes three moves without rolling for its order",
    "Important Individual: never leads a unit into mêlée or joins one; if he's killed or captured the allies can do no better than a draw",
], "1704-1711", portrait("1st Duke of Marlborough.jpg", "John Churchill, 1st Duke of Marlborough", "Godfrey Kneller", "1702", "50% 14%"))
CHARLES_XII = famous("King Charles XII", 9, [
    "Inspirational Bravery: units within 12\" of him get +1 on Break tests; he must join the brigade furthest forward, and its units when they charge, if he can reach them",
    "Courageous Fighter: +2 combat resolution for a unit he joins",
], "1700-1718", portrait("David von Krafft - King Charles XII of Sweden.jpg", "Charles XII of Sweden", "David von Krafft", focus="50% 22%"))
PETER = famous("Peter the Great", 9, [
    "Master Strategist: as commander-in-chief he may place one piece of terrain up to 12\" x 12\" (a hill, a marsh, a village, not a castle or redoubt) anywhere outside the enemy's deployment area",
], "1700-1730", portrait("D'après J.-M. Nattier, Portrait de Pierre Ier (1717–1725, château de Versailles).jpg", "Peter the Great", "workshop of Jean-Marc Nattier", "1717", "50% 26%"))
EUGENE = famous("Prince Eugene of Savoy", 9, [
    "Inspirational: a unit he joins rallies and recovers a casualty without a roll (his last action of the turn)",
    "Reckless: he joins and leads the charge of any unit within 12\" of him that declares one (+1 combat resolution); if it's destroyed, so is he",
], "1690-1738", portrait("Prince Eugene of Savoy - Kupetzky.jpg", "Prince Eugene of Savoy", "Jan Kupecký", "1717", "50% 18%"))
SAXE = famous("Marshal Maurice de Saxe", 9, [
    "A Redoubtable Foe: as commander-in-chief he may place one redoubt (for a battalion and a gun) for every two brigades, in his deployment zone",
    "Dropsy: may not join a mêlée or give a Follow Me order",
], "1742-1748", portrait("Maurice de Saxe (1696-1750) 1.jpg", "Maurice de Saxe, Marshal of France", "after Jean-Étienne Liotard", focus="50% 14%"))
FREDERICK = famous("Frederick the Great", 9, [
    "Always the commander-in-chief of a Prussian army",
    "Discipline and Obedience: each turn his first order fails only on a blunder (double 6), his second on 11 or more and his third on 10 or more; after that he orders as Staff Rating 9 (the -1 for each 12\" still applies)",
], picture=portrait("Friedrich Zweite Alt.jpg", "Frederick the Great", "Anton Graff", "1781", "50% 18%"))
CHARLIE = famous("Bonnie Prince Charlie", 7, [
    "Too often overruled by his council to be an effective commander",
], picture=portrait("Allan Ramsay - Prince Charles Edward Stuart, 1720 - 1788. Eldest Son of Prince James Francis Edward Stuart - PG 3762 - National Galleries of Scotland.jpg",
                    "Prince Charles Edward Stuart", "Allan Ramsay", "1745", "50% 22%"))
PONTIAC = famous("Chief Pontiac of the Ottawa", 7, [
    "The only Native American leader who can command the army as its commander-in-chief",
], "1763-1766", portrait("Pontiac-chief-artist-impression-414px.jpg", "Pontiac (an artist's impression: no portrait of him from life survives)", "unknown artist", focus="50% 30%"))

HOLCROFT_BLOOD = ("Colonel Holcroft Blood (1704-1711): a gun or battery of light guns in base contact with him may always "
                  "move, whatever is rolled for its brigade, and cross the Nebel or other rough going (at half pace, and "
                  "only once a turn). He isn't a brigade commander and gives no orders.")


# ─── The British in Europe (p. 24) and their allies (p. 25) ────────────────────────────────────────────────────

def british_units(a, america=False):
    """The British templates, shared with the British in America"""
    a.add("guards", "British Guards", INF, REG_INF, MUSKET, 7, 3, 3, 4, ["First Fire", "Platoon Firing"],
          up=["Crack", "Elite 4+", "Valiant"], most=3)
    a.add("infantry", "British Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire", "Platoon Firing"],
          up=["Crack", "Steady", {"label": "Freshly Raised", "id": "freshly-raised"}],
          share=None if america else 0.5, at_least=None if america else 0.4)
    a.add("highlanders", "Highland Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=["Ferocious Charge"], most=2)
    a.add("yeomen", "British Yeomen", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=[{"label": "Freshly Raised", "group": "raw"}, {"label": "Untested", "group": "raw"}])
    a.add("light-infantry", "British Light Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, [SKIRMISH],
          up=["Elite", "Marauders", "Sharpshooters"], share=None if america else 0.1)
    a.add("horse", "British Horse", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +1"],
          up=["Determined Charge", {"label": "Heavy Cavalry +D3", "removeSpecial": ["Heavy Cavalry +1"]},
              "Tough Fighters"], share=0.2)
    a.add("dragoons", "British Dragoons", CAV, REG_CAV, SWORD, 6, 2, 4, 3, ["Dragoons"],
          up=["Marauders", "Tough Fighters", {"label": "Freshly Raised", "id": "freshly-raised"}], share=0.2)
    a.add("artillery", "British Light Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2, ["Foot artillery"],
          up=[] if america else [{"label": "Colonel Holcroft Blood", "max": 1}])
    a.per(["horse"], ["dragoons"], 1, "dragoon regiment", "British Horse")


def british_command(a):
    a.command([AVERAGE(), EXCELLENT(), POOR(), MARLBOROUGH], [AVERAGE(), EXCELLENT(), POOR()])
    a.rating(9, hi=1)
    a.rating(7, lo=1)


def british():
    a = Army("british-1700", "The British Army in Europe (1700-1775)", "lkb-")
    british_command(a)
    british_units(a)
    a.add("allied-infantry", "Allied Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=[{"label": "Grenadiers", "add": ["Crack", "Tough Fighters"]},
              {"label": "Platoon Firing", "id": "platoon-firing"},
              {"label": "Freshly Raised", "group": "raw"}, {"label": "Untested", "group": "raw"}], share=0.25)
    a.add("allied-dragoons", "Allied Dragoons", CAV, REG_CAV, SWORD, 6, 2, 4, 3, ["Dragoons"],
          up=["Marauders", "Tough Fighters", "Freshly Raised"], share=0.1)
    a.cavalry_share(0.4)
    a.guns_per_infantry(3, "British Light Artillery")
    return a.build(
        "Marlborough's redcoats and the army of Dettingen, Fontenoy and Minden, with the Dutch, Hessian and "
        "Hanoverian allies who fought beside them.",
        [BRITAIN], EUROPE,
        notes=[
            "At least one commander must be Staff Rating 7: the British army had more than its share of poor generals.",
            "British Infantry and Dragoons may be Freshly Raised in some battles of the '45.",
            "Allied Infantry and Dragoons stand for the Dutch, Hessians and Hanoverians. Only grenadiers take the "
            "Grenadiers upgrade (Crack, Tough Fighters); the Dutch of the War of the Spanish Succession may have "
            "Platoon Firing, and those of the War of the Austrian Succession may be Freshly Raised or Untested.",
            "Colonel Holcroft Blood (1704-1711 only, one in the army) is taken as an upgrade of a British Light Artillery unit.",
        ],
        special_rules=[HOLCROFT_BLOOD],
    )


# ─── The Swedes (p. 35) ──────────────────────────────────────────────────────────────────────────────────────

def swedish():
    a = Army("swedish-1700", "The Swedish Army (1700-1775)", "lks-")
    a.command([AVERAGE(), POOR(), CHARLES_XII], [AVERAGE(), POOR()])
    a.add("guards", "Swedish Guards", INF, REG_INF, "Smoothbore Musket & Pike", 7, 2, 3, 4, ["First Fire", "Brave"],
          up=["Elite 4+", "Tough Fighters", "Terrifying Charge"], share=0.1)
    a.add("infantry", "Swedish Infantry", INF, REG_INF, "Smoothbore Musket & Pike", 7, 2, 4, 3, ["First Fire"],
          up=["Stubborn", "Ferocious Charge"], share=0.5, at_least=0.3)
    a.add("garrison", "Swedish Garrison Regiment", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire", "Untested"],
          up=["Wavering"])
    a.add("horse", "Swedish Horse", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +D3"],
          up=["Determined Charge", {"label": "Tough Fighters", "group": "fighting"},
              {"label": "Ferocious Charge", "group": "fighting"}], share=0.1)
    a.add("dragoons", "Swedish Dragoons", CAV, REG_CAV, SWORD, 8, 2, 4, 3, ["Dragoons", "Heavy Cavalry +1"],
          up=["Ferocious Charge"], share=0.4)
    a.add("artillery", "Swedish Light Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2)
    a.cavalry_share(0.5)
    a.per(["horse"], ["dragoons"], 2, "two dragoon regiments", "Swedish Horse")
    a.guns_per_infantry(3, "Swedish Light Artillery")
    return a.build(
        "The army of Charles XII in the Great Northern War, aggressive and well led, charging home with musket and "
        "pike; and the Swedes of the Seven Years' War.",
        ["/flags/sweden.svg"], EUROPE,
        notes=[
            "After 1718 the army may have no more than two Average Commanders (Staff Rating 8); before then, any number. "
            "The builder doesn't check this.",
            "The Garrison Regiment stands for the infantry raised after Poltava, or any Swedish infantry of the Seven Years' War.",
            "Only light artillery could keep up with the Swedish advance; any calibre may be used in sieges or defence.",
        ],
    )


# ─── The Russians (p. 38) ─────────────────────────────────────────────────────────────────────────────────────

def russian():
    a = Army("russian-1700", "The Russian Army (1700-1775)", "lkr-")
    a.command([AVERAGE(), POOR(), IDIOT(), PETER], [AVERAGE(), POOR(), IDIOT()])
    a.rating(8, hi=2)
    a.rating(7, lo=1)
    a.rating(6, lo=1)
    a.add("guards", "Russian Guards", INF, REG_INF, MUSKET, 6, 3, 4, 4, ["First Fire", "Brave"],
          up=["Elite 4+", "Stubborn", "Valiant"], share=0.1)
    a.add("infantry", "Russian Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=["Steady", "Valiant",
              {"label": "Pike (before 1726)", "id": "pike", "add": [], "statBonus": {"handToHand": 1, "shooting": -1}}],
          share=0.5, at_least=0.4)
    a.add("garrison", "Russian Garrison Regiment", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["Untested"], up=["Wavering"])
    a.add("jaegers", "Russian Jaegers (after 1761)", INF, REG_INF, MUSKET, 6, 3, 4, 3, [SKIRMISH],
          up=["Marauders", "Sharpshooters"], most=1)
    a.add("horse-guards", "Russian Horse Guards", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +1"],
          up=["Elite", {"label": "Heavy Cavalry +D3", "removeSpecial": ["Heavy Cavalry +1"]}], share=0.1)
    a.add("cuirassiers", "Russian Cuirassiers (after 1730)", CAV, REG_CAV, SWORD, 9, None, 3, 3, ["Heavy Cavalry +D3"],
          up=["Determined Charge"], share=0.1)
    a.add("dragoons", "Russian Dragoons", CAV, REG_CAV, SWORD, 6, 2, 4, 3, ["Dragoons"], share=0.4)
    a.add("cossacks", "Cossacks/Hussars", CAV, REG_CAV, SWORD, 6, 1, 5, 3, ["Marauders"], share=0.1)
    a.add("artillery", "Russian Light Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2)
    a.cavalry_share(0.5)
    a.per(["horse-guards", "cuirassiers"], ["dragoons"], 2, "two dragoon regiments", "Horse Guards and Cuirassiers")
    a.guns_per_infantry(3, "Russian Light Artillery")
    return a.build(
        "Peter the Great's new army, which beat Charles XII at Poltava, and the steady Russian infantry who stood "
        "against Frederick at Zorndorf and Kunersdorf.",
        ["/flags/russia.svg"], EUROPE,
        notes=[
            "At least one commander must be Staff Rating 7 and one Staff Rating 6, and no more than two Staff Rating 8: "
            "the Russian army was not well served by its generals.",
            "Before 1726 Russian Infantry may trade a Shooting die for a Hand-to-Hand die, for their pikes.",
            "Horse Guards were only used after 1730, but the template may stand for the horse grenadiers of the Great "
            "Northern War. Cuirassiers came after 1730, Jaegers after 1761.",
            "After 1757 the artillery may include field howitzers, no more than 30% of the guns (not checked).",
        ],
    )


# ─── The Ottomans (pp. 44-45) ─────────────────────────────────────────────────────────────────────────────────

def ottoman():
    a = Army("ottoman-1700", "The Ottoman Army (1700-1775)", "lko-")
    a.command([rated("Sultan or Pasha", 8)], [AVERAGE(), POOR(), IDIOT()])
    a.rating(8, hi=1, brigades_only=True)
    a.rating(6, lo=1, brigades_only=True)
    a.add("janissaries", "Janissaries", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["Bloodthirsty"],
          up=["Elite 4+", "Tough Fighters"], share=0.25)
    a.add("regulars", "Ottoman Regular Infantry", INF, REG_INF, MUSKET, 6, 2, 4, 3, ["First Fire"],
          up=["Freshly Raised", "Unreliable",
              {"label": "Nizam-i-Jedid (Shooting 3)", "id": "nizam", "add": [], "statBonus": {"shooting": 1}}],
          share=0.25)
    a.add("irregulars", "Ottoman Irregular Infantry", INF, IRR_INF, "Mêlée weapons", 6, 1, 5, 3,
          ["Bloodthirsty", "Default formation: Warband"],
          up=["Freshly Raised", "Untested", "Wavering", {"label": "Fanatics", "max": 2}])
    a.add("skirmishers", "Ottoman Skirmishers", INF, IRR_INF, MUSKET, 4, 2, 4, 2, ["Default formation: Skirmish Order"],
          up=["Marauders", "Sharpshooters", "Unreliable"], share=0.2)
    a.add("suvarileri", "Suvarileri", CAV, REG_CAV, SWORD, 9, None, 3, 3, ["Heavy Cavalry +D3"],
          up=["Elite", "Reliable"], most=1)
    a.add("sipahis", "Sipahis", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +1"],
          up=["Determined Charge", "Valiant",
              {"label": "Heavy Cavalry +D3", "group": "shock", "removeSpecial": ["Heavy Cavalry +1"]},
              {"label": "Lancers", "group": "shock"}], share=0.3)
    a.add("irregular-cavalry", "Ottoman Irregular Cavalry", CAV, IRR_CAV, SWORD, 6, 2, 4, 3,
          ["Default formation: Skirmish Order"],
          up=["Bloodthirsty", "Marauders", {"label": "Unreliable", "group": "nerve"},
              {"label": "Wavering", "group": "nerve"}], share=0.3)
    a.add("elephants", "Elephants", CAV, REG_CAV, "Lance & Bow", 8, 2, 4, 3, ["Elephants"],
          up=[{"label": "Armoured", "id": "armoured"},
              {"label": "Battalion gun", "add": ["Battalion gun on board (24\", 3-2-1)"]}], most=1)
    a.add("artillery", "Ottoman Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2, ["Any calibre"])
    a.guns_per_infantry(2, "Ottoman Artillery", "two infantry regiments")
    return a.build(
        "The Sultan's armies on the Danube, from Prut to Belgrade: janissaries and sipahis, hosts of irregulars, "
        "and more guns than anyone.",
        ["/flags/ottoman-empire.svg"], EUROPE,
        notes=[
            "The army is led by the Sultan or a Pasha, Staff Rating 8. Of his brigade commanders, no more than one may be "
            "Staff Rating 8 and at least one must be Staff Rating 6.",
            "With either of the There Can Be Only One rules, the brigade commanders are instead half Staff Rating 7 and "
            "half Staff Rating 8, and none need be 6 (not checked).",
            "Sipahis may be Heavy Cavalry +D3 or Lancers, not both. They're regulars, so they may deploy in line; they "
            "can also stand for Mamluks.",
            "Up to two units of Irregular Infantry may be Fanatics.",
            "The book sets no limit on the Ottoman artillery, but suggests no more than one gun for every two infantry "
            "regiments; the builder holds to that.",
        ],
        special_rules=[
            "The Flag of the Prophet: carried with the Sultan (or the army commander). Once a turn one unit within 6\" of it "
            "may re-roll its Break test, while he lives; no unit more than once a battle.",
            "Mob Rule: Ottoman infantry may form line to defend an obstacle or position (trained units such as janissaries "
            "in the open too), but always charge as a warband; infantry contacted in line lose a mêlée die.",
            "There Can Be Only One (optional): only the Sultan gives orders, his brigade commanders just Follow Me and "
            "Rally; or, less harshly, the commanders give only brigade, Follow Me and Rally orders. If the Sultan is "
            "killed or captured, every Ottoman unit takes a Break test.",
            ELEPHANT_RULES,
        ],
    )


# ─── The Austrians (p. 49) ────────────────────────────────────────────────────────────────────────────────────

def austrian():
    a = Army("austrian-1700", "The Austrian Army (1700-1775)", "lka-")
    a.command([AVERAGE(), POOR(), EUGENE], [AVERAGE(), POOR()])
    a.rating(8, hi=3)
    infantry = ["grenadiers", "infantry", "light-infantry"]
    a.add("grenadiers", "Austrian Grenadiers", INF, REG_INF, MUSKET, 6, 3, 3, 3, ["First Fire"],
          up=["Elite 4+", "Stubborn"])
    a.add("infantry", "Austrian Regular Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=[{"label": "Reichsarmee: Freshly Raised", "id": "reichsarmee-raw", "add": ["Freshly Raised"], "group": "reich"},
              {"label": "Reichsarmee: Untested", "id": "reichsarmee-untested", "add": ["Untested"], "group": "reich"}],
          share=0.5)
    a.add("light-infantry", "Austrian Light Infantry", INF, REG_INF, MUSKET, 4, 3, 4, 2, [SKIRMISH],
          up=["Marauders", "Sharpshooters", "Unreliable"], share=0.3)
    a.limit(["grenadiers"], "Austrian Grenadiers", share=0.2, of=infantry, of_label="infantry units")
    a.add("cuirassiers", "Austrian Cuirassiers", CAV, REG_CAV, SWORD, 9, None, 3, 3, ["Heavy Cavalry +D3"],
          up=["Elite", "Reliable"], share=0.1)
    a.add("dragoons", "Austrian Dragoons", CAV, REG_CAV, SWORD, 8, 2, 4, 3, ["Heavy Cavalry +1"],
          up=["Determined Charge"], share=0.2)
    a.add("hussars", "Hussars", CAV, REG_CAV, SWORD, 6, 2, 4, 3, ["Marauders"],
          up=["Bloodthirsty", "Superbly Drilled"], share=0.2)
    a.add("artillery", "Austrian Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2, ["Any calibre; may include mortars"])
    a.guns_per_infantry(2, "Austrian Artillery", "two infantry regiments")
    return a.build(
        "The Habsburg army of Prince Eugene and Maria Theresa: grenadiers and cuirassiers, Croats and Hungarian "
        "hussars, and a great weight of guns by the end of the Seven Years' War.",
        ["/flags/austria.svg"], EUROPE,
        notes=[
            "No more than three commanders may be Staff Rating 8: the Austrian army was better in defence than attack.",
            "Grenadiers may be no more than 20% of the army's infantry.",
            "Only units of the Reichsarmee may be Freshly Raised or Untested.",
            "The book suggests giving the hussars Superbly Drilled, for their speed.",
        ],
    )


# ─── The French in Europe (p. 57) ─────────────────────────────────────────────────────────────────────────────

def french_units(a, america=False):
    a.add("guards", "French Guards", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=["Crack", "Superbly Drilled",
              {"label": "Morale 3+ (before 1745)", "id": "morale-3", "add": [], "statBonus": {"morale": -1}}],
          most=6)
    a.add("infantry", "French Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          share=None if america else 0.5, at_least=None if america else 0.3)
    a.add("foreign", "Foreign Infantry", INF, REG_INF, MUSKET, 6, 3, 3, 3, ["First Fire"],
          up=["Elite", "Reliable", "Tough Fighters"], share=0.2)
    a.add("militia", "French Militia", INF, REG_INF, MUSKET, 4, 3, 5, 3, up=["Untested"])
    a.add("light-infantry", "French Light Infantry", INF, REG_INF, MUSKET, 4, 3, 4, 3, [SKIRMISH],
          up=["Marauders", "Sharpshooters"], share=None if america else 0.1)
    a.add("gendarmerie", "Gendarmerie", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +1"],
          up=["Determined Charge", {"label": "Heavy Cavalry +D3", "removeSpecial": ["Heavy Cavalry +1"]}, "Valiant"],
          share=0.2)
    a.add("line-cavalry", "French Line Cavalry", CAV, REG_CAV, SWORD, 8, None, 4, 3, ["Heavy Cavalry +1"],
          up=[{"label": "Cuirassiers du Roi", "id": "cuirassiers-du-roi", "add": [], "max": 1,
               "swapTo": {a.uid("line-cavalry"): a.uid("cuirassiers-du-roi")}}], share=0.4)
    a.add("cuirassiers-du-roi", "Cuirassiers du Roi", CAV, REG_CAV, SWORD, 9, None, 4, 3,
          ["Heavy Cavalry +D3", "Black Powder's Cuirassier template"], hidden=True)
    a.add("dragoons", "French Dragoons", CAV, REG_CAV, SWORD, 6, 2, 4, 3, ["Dragoons"], up=["Marauders"], share=0.4)
    a.add("hussars", "French Hussars", CAV, REG_CAV, SWORD, 6, None, 4, 3, up=["Marauders"], share=0.2)
    a.add("artillery", "French Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2, ["Foot artillery"])
    a.add("horse-artillery", "French Horse Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 1,
          ["Light gun (such as a 3-pounder)"], most=1)


def french_command(a):
    a.command([AVERAGE(), POOR(), SAXE], [AVERAGE(), POOR()])
    a.rating(7, lo=2)


FRENCH_NOTES = [
    "At least two commanders must be Staff Rating 7: French generals were chosen for their breeding, not their ability.",
    "Foreign Infantry are the Swiss, German and Irish regiments. Not every upgrade suits every one: the Irish might "
    "be Tough Fighters, the Germans Reliable; only the Swiss Guard may claim all three.",
    "One unit of Line Cavalry may be the Cuirassiers du Roi, on the rulebook's Cuirassier template: take it as the "
    "Line Cavalry's upgrade, not as a unit of its own.",
]


def french():
    a = Army("french-1700", "The French Army in Europe (1700-1775)", "lkf-")
    french_command(a)
    french_units(a)
    a.cavalry_share(0.5)
    a.guns_per_infantry(3, "French Artillery", "three battalions")
    return a.build(
        "The armies of Louis XIV and Louis XV, from Blenheim to Fontenoy and Minden: the Maison du Roi, the Irish "
        "and Swiss regiments, and more cavalry than most.",
        [FRANCE], EUROPE, notes=FRENCH_NOTES,
    )


# ─── The Highland Army of 1745-46 (p. 68) ─────────────────────────────────────────────────────────────────────

def highland():
    a = Army("jacobite-1745", "The Highland Army of 1745-46", "lkh-")
    # Murray may lead a force of the army's own when it splits (p. 70), as he and Lord Lewis Gordon did
    a.command([CHARLIE, AVERAGE(), POOR()], [AVERAGE(), POOR()])
    a.rating(8, hi=3, brigades_only=True)
    a.rating(7, lo=1, brigades_only=True)
    a.add("clan", "Highland Clan", INF, REG_INF, MUSKET, 7, 2, 4, 3, ["First Fire", "Terrifying Charge (vs. infantry only)"],
          up=["Stubborn", "Tough Fighters"])
    a.add("clan-warband", "Highland Clan (warband)", INF, IRR_INF, "Pistol, Broadsword & Targe", 7, 1, 4, 3,
          ["Tough Fighters", "Terrifying Charge (vs. infantry only)", "Default formation: Warband"], up=["Stubborn"])
    a.limit(["clan", "clan-warband"], "Highland Clans", share=0.5, at_least=0.3)
    a.add("lowland", "Lowland Infantry", INF, REG_INF, MUSKET, 5, 3, 4, 3, ["Freshly Raised"],
          up=["First Fire", "Untested", "Valiant"], share=0.5, at_least=0.3)
    a.add("piquets", "French Piquets", INF, REG_INF, MUSKET, 4, 2, 4, 2, ["First Fire", "Reliable", "Small unit"],
          up=["Valiant"], most=2)
    a.add("skirmishers", "Highland Skirmishers", INF, IRR_INF, MUSKET, 4, 2, 4, 2, ["Default formation: Skirmish Order"],
          up=["Marauders", "Sharpshooters"], share=0.1)
    a.add("horse", "Jacobite Horse", CAV, REG_CAV, SWORD, 4, None, 4, 2, ["Dragoons", "Small unit"],
          up=["Tough Fighters"], share=0.2)
    a.add("artillery", "Jacobite Light Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2)
    a.guns_per_infantry(5, "Jacobite Light Artillery")
    return a.build(
        "Bonnie Prince Charlie's Jacobites of the '45: the clans who charged home at Prestonpans and Falkirk, the "
        "Lowland regiments, and the Irish and Scots piquets sent from France.",
        ["/flags/jacobite-standard.svg"], FORTY_FIVE,
        notes=[
            "Bonnie Prince Charlie leads the army; when it splits, another commander may lead a part of it, as Lord "
            "George Murray did in the campaign (p. 70). Of the brigade commanders, no more than three may be Staff Rating 8, "
            "and at least one must be Staff Rating 7: the few good Jacobite commanders argued among themselves.",
            "The two Highland Clan templates are two views of how they fought: in four ranks, a volley then the charge; or "
            "the warband of romance. Together they're 30-50% of the army, and about half the clans should take the upgrades.",
            "The government army of the '45 is the British list (its Highland Infantry, Yeomen and Freshly Raised regulars).",
        ],
    )


# ─── The Prussians (p. 85) ────────────────────────────────────────────────────────────────────────────────────

def prussian():
    a = Army("prussian-1740", "The Prussian Army (1740-1772)", "lkp-")
    a.command([FREDERICK, AVERAGE(), EXCELLENT()], [AVERAGE(), EXCELLENT()])
    a.rating(9, hi=1)
    a.add("guards", "Prussian Guards", INF, REG_INF, MUSKET, 6, 3, 3, 4, ["First Fire", "Superbly Drilled"],
          up=["Elite 4+", "Platoon Firing", "Reliable", "Stubborn", "Valiant"], share=0.2)
    a.add("infantry", "Prussian Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire", "Superbly Drilled"],
          up=["Platoon Firing", "Steady", {"label": "Crack", "half": True}], share=0.5, at_least=0.3)
    a.add("garrison", "Prussian Garrison Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["Untested"],
          up=["First Fire", "Unreliable"])
    a.add("militia", "Prussian Militia", INF, REG_INF, MUSKET, 4, 2, 5, 3, ["Wavering"])
    a.add("jaegers", "Prussian Jaegers", INF, REG_INF, MUSKET, 6, 3, 4, 3, [SKIRMISH],
          up=["Marauders", "Sharpshooters", "Superbly Trained"], most=1)
    a.add("cuirassiers", "Prussian Cuirassiers", CAV, REG_CAV, SWORD, 9, None, 3, 3, ["Heavy Cavalry +D3"],
          up=["Elite", "Reliable"], share=0.1)
    a.add("dragoons", "Prussian Dragoons", CAV, REG_CAV, SWORD, 8, 2, 4, 3, ["Dragoons", "Heavy Cavalry +1"],
          up=["Reliable"], share=0.3)
    a.add("hussars", "Prussian Hussars", CAV, REG_CAV, SWORD, 6, None, 4, 3, ["Marauders"],
          up=[{"label": "Bosniaks", "id": "bosniaks", "add": ["Lancers"]}], share=0.1)
    a.add("artillery", "Prussian Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2,
          ["Any calibre; howitzers and mortars too"])
    a.cavalry_share(0.4)
    a.guns_per_infantry(3, "Prussian Artillery")
    return a.build(
        "Frederick the Great's army of the Silesian wars and the Seven Years' War: the best drilled infantry in "
        "Europe, cuirassiers on black horses and dragoons in sky blue.",
        ["/flags/prussia.png"], EUROPE,
        notes=[
            "No more than one Excellent Commander (Staff Rating 9) besides Frederick: he promoted on ability and was well served.",
            "Up to half the Prussian Infantry may be Crack.",
            "A unit of Hussars may be Bosniaks, with the Lancers rule.",
            "One gun to three infantry units is about right for a balanced game; with battalion guns the book allows more "
            "(not checked).",
            "Not every Prussian regiment need have Platoon Firing, garrison and new regiments especially.",
        ],
        special_rules=[
            "Prussians of the Seven Years' War, alone in this period, may form line on the head of a column (p. 18 of "
            "the Black Powder rulebook).",
        ],
    )


# ─── The colonies: America (p. 93) ────────────────────────────────────────────────────────────────────────────

SMALL_RULE = ("Units in America may be Small (one Shooting die and two Hand-to-Hand dice fewer) where they were much "
              "smaller than the average on the battlefield: an upgrade for every unit in the builder.")


def colonial_america(a, militia_up, light_rules):
    a.add("colonial-infantry", "Colonial Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=["Freshly Raised"], share=0.3)
    a.add("colonial-militia", "Colonial Militia", INF, REG_INF, MUSKET, 6, 3, 4, 3, up=militia_up,
          share=0.5, at_least=0.1)
    a.add("colonial-light", "Colonial Light Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["Marauders", *light_rules],
          up=["Bloodthirsty", "Sharpshooters"], share=0.3)


def small_everywhere(a):
    for u in a.units:
        key = u["id"][len(a.p):]
        if u["category"] in (INF, CAV):
            a.upgrade(key, {"label": "Small", "id": "small", "add": [], "group": "size", "size": "small"})


def british_america():
    a = Army("british-america-1700", "The British Army in America (1700-1775)", "lkba-")
    british_command(a)
    british_units(a, america=True)
    colonial_america(a, [{"label": "Wavering", "group": "militia"}, {"label": "Untested", "group": "militia"}],
                     ["May fight formed or in skirmish order"])
    small_everywhere(a)
    a.cavalry_share(0.4)
    a.guns_per_infantry(3, "British Light Artillery")
    return a.build(
        "Redcoats, rangers and provincials in the forests of North America, from Queen Anne's War to the fall of "
        "Quebec and Pontiac's War.",
        [BRITAIN], COLONIES,
        notes=[
            "The British list (p. 24) with the colonial templates (p. 93). Colonial Infantry are the regiments raised by "
            "the colonies; Colonial Light Infantry the rangers.",
            "In America the British Infantry and Light Infantry shares are left out, as the army took a high proportion "
            "of colonial troops and the book says the light infantry may be many more.",
            "At least one commander must be Staff Rating 7.",
            "British militia may be Wavering, or Untested if better trained. Native Americans charging colonial militia "
            "may have Terrifying Charge in some battles.",
            "The book suggests rangers take Bloodthirsty, to get to grips with the enemy.",
            SMALL_RULE,
        ],
    )


def french_america():
    a = Army("french-america-1700", "The French Army in America (1700-1775)", "lkfa-")
    french_command(a)
    french_units(a, america=True)
    colonial_america(a, ["Freshly Raised"], ["Coureurs de bois always fight in skirmish order"])
    small_everywhere(a)
    a.cavalry_share(0.5)
    a.guns_per_infantry(3, "French Artillery", "three battalions")
    return a.build(
        "Montcalm's regulars, the Compagnies franches de la Marine, the hardy Canadian militia and the coureurs de "
        "bois, from Monongahela to the Plains of Abraham.",
        [FRANCE], COLONIES,
        notes=[
            "The French list (p. 57) with the colonial templates (p. 93). Colonial Infantry are the colonial marines; "
            "Colonial Light Infantry the coureurs de bois; the Native American list gives their allies.",
            "In America the French Infantry and Light Infantry shares are left out, as the army took a high proportion "
            "of colonial troops. Cavalry hardly appeared in the forests.",
            *FRENCH_NOTES[:1],
            "French militia may be Freshly Raised, and were tougher than the British colonial levy; players may still "
            "make them Wavering, as at Quebec.",
            SMALL_RULE,
        ],
    )


# ─── The Native Americans (p. 95) ─────────────────────────────────────────────────────────────────────────────

def native_american():
    a = Army("native-american-1700", "Native American Armies (1700-1775)", "lkn-", cav=False, art=False,
             brigade_name="War Band", commander_name="War Chief", slot_labels={INF: "Warriors"})
    a.command([PONTIAC], [rated("War Chief", 7)], optional=True)
    a.add("skirmishers", "Native American Skirmishers", INF, IRR_INF, "Smoothbore Musket or Bow", 3, 2, 4, 2,
          ["Marauders", "Default formation: Skirmish Order"], up=["Bloodthirsty"], share=0.6, at_least=0.4)
    a.add("warband", "Native American Warband", INF, IRR_INF, MUSKET, 4, 2, 4, 3,
          ["Bloodthirsty", "Default formation: Warband"],
          up=["Sharpshooters", {"label": "Untested", "group": "heart"}, {"label": "Valiant", "group": "heart"}],
          share=0.6, at_least=0.4)
    nation = a.build(
        "The warriors of the eastern woodlands, allies of the French and British alike, and Pontiac's confederacy "
        "that rose against the British in 1763.",
        ["/flags/hiawatha-belt.svg"], COLONIES,
        notes=[
            "Every war chief must command at least three units, but the army may have as many as it needs.",
            "Only Pontiac may lead the army as its commander-in-chief; without him, the war chiefs lead on their own.",
            "Some warbands may be Untested if not committed to the cause, others Valiant.",
        ],
    )
    nation["brigades"][0]["slots"][0]["min"] = 3
    return nation


# ─── The colonies: India (pp. 98-99) ──────────────────────────────────────────────────────────────────────────

TREACHEROUS = ("Treacherous: at the start of the battle roll a die for each such commander. On a 1 he's undecided: his "
               "brigade won't move, and fires only when fired on or as closing fire. Each later turn roll again for him: "
               "on a 6 he joins the fight, on a 1 he and his brigade leave the field.")


def colonial_india():
    a = Army("colonial-india-1700", "Colonial European Armies in India (1700-1775)", "lkci-")
    a.command(
        [rated("Exceptional General, such as Clive or Lally", 9), rated("Exceptional General, such as Clive or Lally", 8),
         AVERAGE(), POOR(), rated("Allied Indian Commander-in-Chief", 8, "Treacherous"),
         rated("Allied Indian Commander-in-Chief", 7, "Treacherous")],
        [AVERAGE(), POOR(), rated("Allied Indian Commander", 8, "Treacherous"),
         rated("Allied Indian Commander", 7, "Treacherous")],
    )
    a.add("european-infantry", "Colonial European Infantry", INF, REG_INF, MUSKET, 6, 3, 3, 3, ["First Fire"],
          up=["Elite 4+", "Reliable", {"label": "Stubborn", "group": "steady"}, {"label": "Steady", "group": "steady"}],
          share=0.25)
    a.add("sepoys", "Sepoys", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["First Fire"],
          up=["Freshly Raised", "Tough Fighters", "Unreliable", "Untested"], share=0.6, at_least=0.4)
    a.add("native-infantry", "Native Indian Infantry", INF, IRR_INF, MUSKET, 6, 3, 5, 3,
          ["Bloodthirsty", "Default formation: Warband"], up=["Fanatics", "Unreliable", "Untested", "Wavering"],
          share=0.4)
    a.add("european-horse", "Colonial European Horse", CAV, REG_CAV, SWORD, 4, 1, 3, 3, ["Small unit"],
          up=["Ferocious Charge", "Valiant"], share=0.1)
    a.add("native-horse", "Native Indian Horse", CAV, REG_CAV, SWORD, 6, None, 4, 3,
          up=["Heavy Cavalry +1", "Lancers", "Wavering"], share=0.4)
    a.add("artillery", "Colonial European Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2)
    a.guns_per_infantry(3, "Colonial European Artillery", "three battalions")
    return a.build(
        "The armies of the East India Companies, British and French: a few European regulars, many more sepoys, and "
        "the horse and foot of their Indian allies, from Arcot to Plassey and Wandiwash.",
        ["/flags/east-india-company.svg", FRANCE], COLONIES,
        notes=[
            "The commanders are the European armies' (Average 8, Poor 7); an exceptional general such as Robert Clive or "
            "the comte de Lally may be Staff Rating 8 or even 9.",
            "Allied Indian commanders, and an Indian commander-in-chief, are Treacherous: pick them as their Staff Ratings.",
            "The upgrades make most European regulars into grenadiers, so they stand apart from the sepoys and can face "
            "large native armies. Choose the sepoys' upgrades by how they fought in the battle refought.",
            "Allied Indian armies can be taken from the list of the native armies of India.",
        ],
        special_rules=[TREACHEROUS],
    )


def native_india():
    a = Army("native-india-1700", "Native Armies of India (1700-1775)", "lkni-")
    a.command([rated("Commander-in-Chief (Nawab, etc.)", 7, "rolled 1-3"),
               rated("Commander-in-Chief (Nawab, etc.)", 8, "rolled 4-6")],
              [rated("Average Commander", 8, "Treacherous"), rated("Poor Commander", 7, "Treacherous")])
    a.rating(8, hi=1, brigades_only=True)
    a.rating(7, lo=1, brigades_only=True)
    a.add("infantry", "Native Indian Infantry", INF, IRR_INF, MUSKET, 6, 3, 5, 3,
          ["Bloodthirsty", "Default formation: Warband"], up=["Fanatics", "Unreliable", "Untested", "Wavering"],
          at_least=0.5)
    a.add("skirmishers", "Native Indian Skirmishers", INF, IRR_INF, MUSKET, 3, 2, 4, 2,
          ["Default formation: Skirmish Order"], up=["Marauders"], share=0.1)
    a.add("horse", "Native Indian Horse", CAV, REG_CAV, SWORD, 6, None, 4, 3,
          up=["Determined Charge", "Heavy Cavalry +1", "Lancers", "Wavering"], share=0.4)
    a.add("elephants", "Native Indian Elephants", CAV, REG_CAV, "Lance & Bow", 8, 2, 4, 3, ["Elephants"],
          up=[{"label": "Armoured", "id": "armoured"},
              {"label": "Battalion gun", "add": ["Battalion gun on board (24\", 3-2-1)"]}], most=1)
    a.add("artillery", "Native Indian Artillery", ART, "Artillery", GUNS, 1, "3-2-1", 4, 2,
          ["Mostly large calibre; no light guns"])
    a.guns_per_infantry(2, "Native Indian Artillery")
    return a.build(
        "The armies of the Mughal successor states, the nawabs and the Marathas: great hosts of horse, matchlock "
        "infantry, heavy guns and war elephants.",
        ["/flags/maratha.svg"], COLONIES,
        notes=[
            "The commander-in-chief's Staff Rating is rolled before the battle: 7 on 1-3, 8 on 4-6. Pick the one rolled.",
            "Of the brigade commanders, no more than one may be Staff Rating 8 and at least one must be 7; all are Treacherous.",
            "Native horse is light horse, its armour mostly ineffective. Upgrade the general's bodyguard or a few special "
            "units to Heavy Cavalry or Lancers, but not too many.",
            "Indian artillery could hardly be moved once deployed.",
        ],
        special_rules=[TREACHEROUS, ELEPHANT_RULES],
    )


def main():
    for build in (british, swedish, russian, ottoman, austrian, french, highland, prussian, british_america,
                  french_america, native_american, colonial_india, native_india):
        write(build())


if __name__ == "__main__":
    main()
