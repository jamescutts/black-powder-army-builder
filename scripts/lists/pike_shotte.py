"""Shared building blocks for the Pike & Shotte army lists (devils_playground.py, to_kill_a_king.py).

A Pike & Shotte army has no set battalia: each battalia commander leads whatever horse, foot and ordnance the
player gives him, so every list has one battalia type of any number of each, and its book's limits are army-wide.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# A battalia takes any number of each: the builder shows a max this high as no limit (lib/limitBadge.ts NO_LIMIT)
ANY = 99

NOUNS = {"Infantry": ["unit", "units"], "Cavalry": ["unit", "units"], "Artillery": ["unit", "units"]}

COMMON_NOTES = [
    "A Pike & Shotte army has no set battalia: each battalia commander leads whatever Horse, Foot and Ordnance you give him, so the builder lets every battalia take any number of each, and checks the book's limits across the army.",
    "The overall commander's Command Rating is rolled before the battle; the builder counts him at the rating he's most likely to roll.",
    "The dramatis personae may lead the army or a battalia: pick one as the overall commander's or a battalia commander's rating. They cost what the book prices them at, in place of the commander's points.",
]

HORSE, FOOT, ORDNANCE = "Cavalry", "Infantry", "Artillery"
LS = "Light Skirmish Horse"
PIKE = ("Foot Pike Block", "Pike")
MUSKET = ("Foot Battle Line", "Matchlock Muskets")
GUN = (1, "3-2-1", "5+", 2)


def pike(name, h, m, st, special, cost):
    return (name, FOOT, *PIKE, h, None, m, st, special, cost)


def musket(name, h, s, m, st, special, cost):
    return (name, FOOT, *MUSKET, h, s, m, st, special, cost)


def cap(n):
    """An upgrade's limit: "One unit can…" is one in the army; None for any unit"""
    return None if n is None else {"max": n, "armyWide": True}


def famous_variant(person):
    """(name, Command Rating, points, rules), and optionally a dict of more fields, e.g. {"periods": [...]}"""
    n, r, c, rules = person[:4]
    v = {"label": f"{n} (Command Rating {r})", "cost": c, "staffRating": r, "famous": True, "name": n, "special": list(rules)}
    if len(person) > 4:
        v.update(person[4])
    return v


class Army:
    """One army list: its units, the battalia's upgrades and the army-wide limits, built up unit by unit.

    overall is the overall commander as (points, label, Command Rating); commanders the battalia commander's
    ratings as [(label, Command Rating, points)]. The dramatis personae in `famous` may lead the army or a
    battalia; those in `generals` only the army, and those in `leaders` only a battalia.
    """

    def __init__(self, nid, name, prefix, overall, commanders, famous=(), *, std=None, generals=(), leaders=(),
                 commander_note="Leads infantry, cavalry or artillery", periods=()):
        self.id, self.name, self.p, self.std = nid, name, prefix, std or {}
        # The book's campaign periods as (id, label, years): the list is built for one of them
        self.periods = list(periods)
        self.unit_periods = {}
        self.units, self.options, self.caps, self.ratios = [], [], [], []
        self.slot_limits = {}
        self.group_limits = []
        o_cost, o_label, o_rating = overall
        self.units.append({
            "id": prefix + "overall", "name": "Overall Commander", "category": "Command", "type": "Command", "armament": "-",
            "variants": [{"label": o_label, "cost": o_cost, "staffRating": o_rating}]
            + [famous_variant(f) for f in list(generals) + list(famous)],
        })
        commander = {"id": prefix + "commander", "name": "Battalia Commander", "category": "Command", "type": "Command", "armament": "-"}
        if commander_note:
            commander["special"] = [commander_note]
        commander["variants"] = [{"label": label, "cost": cost, "staffRating": rating} for label, rating, cost in commanders] + [
            famous_variant(f) for f in list(famous) + list(leaders)
        ]
        self.units.append(commander)

    def uid(self, key):
        return self.p + key

    def add(self, key, profile=None, *, name=None, cost=None, special=None, max=None, min=None, elite=False,
            large=None, small=None, standard=None, petard=False, tough=False, extra=(), opts=(), periods=None):
        """A unit: profile is a key of the list's table or a full profile tuple; elite/large/small are (points, limit)
        or True; extra are (id, label, points, limit, fields) upgrades, opts the same made with up()"""
        prof = self.std[profile or key] if isinstance(profile, str) or profile is None else profile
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
        if periods:
            self.unit_periods[u["id"]] = list(periods)
        # max may be a number, or {period: number} where it differs by period (None for every period)
        for when, n in (max.items() if isinstance(max, dict) else [(None, max)]):
            if n is None:
                continue
            c = {"unitIds": [u["id"]], "max": n, "label": label}
            if when:
                c["periods"] = [when] if isinstance(when, str) else list(when)
            self.caps.append(c)
        if min is not None:
            self.caps.append({"unitIds": [u["id"]], "min": min, "label": label})
        if elite:
            limit = None if elite is True else elite
            self.option(f"elite-{key}", "Elite 4+", key, 6, limit, addSpecial=["Elite 4+"])
        if large:
            c, limit = large
            self.option(f"large-{key}", "Large", key, c, limit, group="size", size="large")
        if small:
            c, limit = small
            self.option(f"small-{key}", "Small", key, c, limit, group="size", size="small")
        if standard:
            c, limit = standard
            self.option(f"standard-{key}", "Standard size", key, c, limit, group="size", size="standard")
        if petard:
            self.option(f"petard-{key}", "Petard", key, 20, None, addSpecial=["Petard"])
        if tough:
            self.option(f"tough-{key}", "Tough Fighters", key, 2, None, addSpecial=["Tough Fighters"])
        for e in list(extra) + list(opts):
            oid, olabel, c, limit, more = e
            self.option(f"{oid}-{key}", olabel, key, c, limit, **more)
        return u["id"]

    def option(self, oid, label, key, cost, limit, **extra):
        o = {"id": oid, "label": label, "cost": cost, "appliesTo": [self.uid(key)]}
        if limit is not None:
            o["limit"] = cap(limit) if isinstance(limit, int) else limit
        o.update(extra)
        self.options.append(o)

    def per(self, keys, per_keys, each, per_label, label, ratio=1, by_period=None):
        """At most `each` of these units for every `ratio` of the others, e.g. two musketeers per pike block;
        by_period gives another `each` in some periods, e.g. {"late": 3}"""
        r = {
            "capUnitIds": [self.uid(k) for k in keys],
            "perUnitIds": [self.uid(k) for k in per_keys],
            "ratio": ratio,
            "each": each,
            "perLabel": per_label,
            "label": label,
        }
        if by_period:
            r["periodOverrides"] = {p: {"each": n} for p, n in by_period.items()}
        self.ratios.append(r)

    def battalia_limit(self, key, n):
        self.slot_limits[self.uid(key)] = n

    def ordnance_per_battalia(self, n, keys=None, label="artillery pieces"):
        """At most n artillery pieces (of these, or any) in each battalia"""
        ids = [self.uid(k) for k in keys] if keys else [u["id"] for u in self.units if u["category"] == ORDNANCE]
        self.group_limits.append({"unitIds": ids, "max": n, "label": label})

    def build(self, blurb, flags, notes=(), special_rules=(), common_notes=COMMON_NOTES):
        ids = lambda cat: [u["id"] for u in self.units if u["category"] == cat]

        def slot(label, cat):
            s = {"label": label, "unitIds": ids(cat), "min": 0, "max": ANY}
            when = {u: p for u, p in self.unit_periods.items() if u in s["unitIds"]}
            if when:
                s["unitPeriods"] = when
            return s

        ordnance = slot("Ordnance", ORDNANCE)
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
                slot("Horse", HORSE),
                slot("Foot", FOOT),
                ordnance,
            ],
            "options": self.options,
        }
        nation = {"id": self.id, "name": self.name, "blurb": blurb}
        if len(flags) == 1:
            nation["flagFile"] = flags[0]
        else:
            nation["flagFiles"] = list(flags)
        nation["unitNouns"] = NOUNS
        if self.periods:
            # A period may carry its own flag as a fourth element, shown when the list is built for it
            nation["periods"] = [{"id": i, "label": l, "years": y, **({"flag": f[0]} if f else {})}
                                 for i, l, y, *f in self.periods]
            nation["periodRequired"] = True
        nation.update({"units": self.units, "brigades": [battalia]})
        if self.caps:
            nation["armyUnitCaps"] = self.caps
        if self.ratios:
            nation["unitRatioCaps"] = self.ratios
        nation["upgradesModelled"] = True
        nation["notes"] = list(common_notes) + list(notes)
        if special_rules:
            nation["specialRules"] = list(special_rules)
        return nation


def up(oid, label, cost, limit=None, add=None, remove=None, **more):
    """An upgrade for Army.add(opts=...): its rules gained or lost, and how many in the army may take it"""
    if add:
        more["addSpecial"] = list(add)
    if remove:
        more["removeSpecial"] = list(remove)
    return (oid, label, cost, limit, more)


def grouped(nation, groups):
    """The nation with its heading among the book's lists (from {heading: [ids]}), placed after its blurb"""
    group = next((g for g, ids in groups.items() if nation["id"] in ids), None)
    if group is None:
        return nation
    out = {}
    for k, v in nation.items():
        out[k] = v
        if k == "blurb":
            out["group"] = group
    return out


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")
