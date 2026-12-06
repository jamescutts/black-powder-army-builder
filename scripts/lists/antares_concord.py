"""Writes the PanHuman Concord list for Beyond the Gates of Antares, from the free Antares 2 army list (v2.11 Q):
https://antaresnexus.com/wp-content/uploads/2022/11/army-list-concord-2.11-q.pdf

Change the tables here and run `python3 scripts/lists/antares_concord.py`, rather than editing the JSON."""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "src/data/supplements/antares-2-army-lists/nations/concord.json"

HL = "hyperlight armour"


def m(count, name, gear=None, stats=None, special=None):
    d = {"count": count, "name": name}
    if gear:
        d["gear"] = gear
    if stats:
        d["stats"] = stats.split()
    if special:
        d["special"] = special
    return d


def buddy(count, name):
    return m(count, name)


def up(id, label, cost, max=None, **kw):
    d = {"id": id, "label": label, "cost": cost}
    if max is not None:
        d["max"] = max
    d.update(kw)
    return d


def lim(min=None, max=None, per=None, none=False):
    d = {}
    if none:
        return {"none": True}
    if min is not None:
        d["min"] = min
    if max is not None:
        d["max"] = max
    if per:
        d["perUnit"] = per
    return d


def both(l):
    return {"strike": l, "drop": l}


INF = "Infantry and weapon teams"
DROP = "Rapid strike (drop) infantry and skimmers"
DRONES = "Weapon, transport and combat drones"
PROBES = "Probes"

# Units of infantry, for the drones and transports allowed one per infantry unit
INFANTRY = ["nuhu-mandarin", "strike-command", "strike-squad", "krasz-assault-squad", "drop-command", "drop-squad"]

units = [
    {
        "id": "nuhu-mandarin", "name": "NuHu Mandarin", "type": "NuHu Infantry Command", "section": INF, "cost": 15,
        "models": [
            m(1, "NuHu Mandarin", "nano-buddy symbiote, plasma pistol, NuHu Stave", "6 5 6 4 4(7) 9 9",
              ["Agile", "Army Option (IMTel Boost)", "Command 15\"", "Follow", "Nucleus", "Sacrificial Buddy", "Suspensored", "Tough", "Wound"]),
            m(0, "NuHu Mandarin-General", "nano-buddy symbiote, plasma pistol, NuHu Stave", "6 5 6 4 4(7) 9 10",
              ["Agile", "Army Option (IMTel Boost)", "Command 15\"", "Follow", "Hero", "Nucleus", "Sacrificial Buddy", "Suspensored", "Tough 2", "Unique", "Wound 2"]),
            m(0, "NuHu Intelligence Mandarin Jai Galeyous", "nano-buddy symbiote, plasma pistol, NuHu Stave", "6 5 6 4 4(7) 9 9",
              ["Agile", "Army Option (IMTel Boost)", "Command 15\"", "Follow", "Nucleus", "Sacrificial Buddy", "Suspensored", "Thorough IMTel", "Tough 2", "Unique", "Wound 2"]),
            m(0, "Strike/PanHuman Escort", f"plasma carbine, plasma grenades; {HL}", "5 5 6 5 5(7) 7 8"),
            m(0, "Krasz Escort", f"Krasz assault carbine, plasma grenades; {HL}", "5 5 5 7 6(8) 6 8"),
            buddy(2, "Gun buddy with plasma carbine"), buddy(1, "Batter buddy"), buddy(1, "Medi-buddy"), buddy(1, "Spotter buddy"),
        ],
        "upgrades": [
            up("batter", "Additional batter buddy", 2),
            up("spotter", "Additional spotter buddy", 1),
            up("strike-escort", "Strike/PanHuman Escort", 2, 3, group="escort"),
            up("krasz-escort", "Krasz Escort", 2, 3, group="escort"),
            up("jai", "Replace with Jai Galeyous", 1, group="mandarin", oncePerArmy=True),
            up("general", "Upgrade to Mandarin-General", 2, group="mandarin", oncePerArmy=True),
        ],
        "limits": both(lim(max="FL")),
        "grantsOptions": {"imtel-boost": 1},
        "notes": ["A NuHu gives the army one free IMTel Boost Army Option; the army may still have only one, however many NuHu it takes."],
    },
    {
        "id": "strike-command", "name": "Strike Command", "type": "Infantry Command", "section": INF, "cost": 12,
        "models": [
            m(1, "Strike Commander", f"plasma carbine, x-sling with slingnet, plasma grenades; {HL}", "5 5 6 5 5(7) 8 9", ["Command", "Follow", "Tough 2"]),
            m(0, "Commander Josen, Aan Four", f"plasma carbine, x-sling with slingnet, grenade bandolier; {HL}, integrated HL booster", "5 5 6 5 5(8) 9 9",
              ["Command", "Follow", "Hero 15\"", "Tough 2", "Unique", "Wound"]),
            m(0, "Strike Marshal", f"plasma carbine, x-sling with slingnet, plasma grenades; {HL}", "5 5 6 5 5(7) 9 10", ["Command", "Follow", "Hero", "Tough 2", "Unique", "Wound"]),
            m(0, "Kamrana Josen, CiC XEF", f"plasma pistol, x-sling with slingnet, plasma grenades; {HL}", "5 5 6 5 5(7) 9 10",
              ["Army Options (Well Prepared ×2, Get Up ×2, IMTel Boost)", "Command", "Follow", "Hero 15\"", "Tough 2", "Unique", "Wound 2"]),
            m(2, "Strike Escort", f"plasma carbine, plasma grenades; {HL}", "5 5 6 5 5(7) 7 8"),
            buddy(1, "Spotter buddy"), buddy(1, "Medi-buddy"),
        ],
        "upgrades": [
            up("gun-buddy", "Gun buddy with plasma carbine", 1, 2),
            up("escort", "Strike Escort", 2, 2),
            up("marshal", "Upgrade to Strike Marshal", 3, group="commander", oncePerArmy=True),
            up("josen", "Replace with Commander Josen, Aan Four", 3, group="commander", oncePerArmy=True, selectors=["strike"]),
            up("kamrana", "Replace with Kamrana Josen, CiC XEF", 6, group="commander", oncePerArmy=True,
               grantsOptions={"well-prepared": 2, "get-up": 2, "imtel-boost": 1}),
        ],
        "limits": {"strike": lim(max="FL"), "drop": lim(max=1)},
        "limitedChoice": True,
    },
    {
        "id": "drone-commander", "name": "Drone Commander", "type": "Drone Command", "section": INF, "cost": 15,
        "models": [
            m(1, "C3 Drone Commander", "tool appendages, x-sling with slingnet, plasma grenades, twin plasma carbines", "6 7 6 5 11 8 9",
              ["Ace", "Assault", "Command", "Follow", "Self-Repair", "Suspensored", "Transport Space 3"]),
            buddy(1, "Spotter buddy"), buddy(2, "Gun buddy with plasma carbine"), buddy(1, "Batter buddy"),
        ],
        "upgrades": [up("batter", "Additional batter buddy", 2)],
        "limits": both(lim(max=1)),
        "limitedChoice": True,
    },
    {
        "id": "strike-squad", "name": "Strike Squad", "type": "PanHuman Infantry", "section": INF, "cost": 10,
        "models": [
            m(1, "Strike Leader", f"plasma carbine, x-sling with slingnet, plasma grenades; {HL}", "5 5 5 5 5(7) 7 8", ["Tough"]),
            m(3, "Strike Trooper", f"plasma carbine, plasma grenades; {HL}", "5 5 5 5 5(7) 7 8"),
            m(1, "Lance Trooper", f"plasma lance, plasma grenades; {HL}", "5 5 5 5 5(7) 7 8"),
            buddy(1, "Spotter buddy"),
        ],
        "upgrades": [up("trooper", "Strike Trooper", 2, 3)],
        "limits": {"strike": lim(min="FL"), "drop": lim(max="FL")},
    },
    {
        "id": "strike-support-team", "name": "Strike Support Team", "type": "PanHuman Weapon Team", "section": INF, "cost": 8,
        "models": [
            m(0, "Strike Crew Leader", f"plasma pistol; {HL}", "5 5 5 5 5(7) 7 8", ["Tough"]),
            m(2, "Strike Crew", f"plasma pistol; {HL}", "5 5 5 5 5(7) 7 8"),
            buddy(1, "Spotter buddy"), buddy(1, "Batter buddy"),
            m(1, "Plasma Cannon", None, "5 – – – 11 – –"),
        ],
        "upgrades": [
            up("leader", "Strike Crew Leader", 2),
            up("spotter", "Additional spotter buddy", 1),
            up("x-launcher", "Replace plasma cannon with x-launcher and special munitions", 2),
        ],
        "limits": {"strike": lim(max="FL"), "drop": lim(max="halfFL")},
    },
    {
        "id": "krasz-assault-squad", "name": "Krasz Assault Squad", "type": "PanHuman Infantry", "section": INF, "cost": 14,
        "models": [
            m(1, "Krasz Leader", f"Krasz assault carbine, x-sling with slingnet, plasma grenades; {HL}", "5 5 5 7 6(8) 6 8", ["Tough 2", "Savage Strike"]),
            m(3, "Krasz Trooper", f"Krasz assault carbine, plasma grenades; {HL}", "5 5 5 7 6(8) 6 8", ["Savage Strike"]),
            m(1, "Krasz Lancer", f"Krasz assault lance, plasma grenades; {HL}", "5 5 5 7 6(8) 6 8", ["Savage Strike"]),
            buddy(1, "Spotter buddy"),
        ],
        "upgrades": [
            up("trooper", "Krasz Trooper", 2, 3),
            up("fractal", "Fractal charges for the whole unit", 1),
        ],
        "limits": both(lim(per=["strike-squad"])),
        "notes": ["Core Strike Squads can be upgraded to Krasz Assault Squads, as long as there's still no more than one Krasz squad per Strike Squad."],
    },
    {
        "id": "drop-command", "name": "Drop Command", "type": "Infantry Command", "section": DROP, "cost": 14,
        "models": [
            m(1, "Drop Commander", f"plasma carbine and underslung x-sling with slingnet, plasma grenades; {HL} with S-Chute", "7 5(6) 6 6 5(7) 8 9",
              ["Command", "Follow", "Suspensored", "Tough 2"]),
            m(2, "Drop Escort", f"plasma carbine and underslung x-sling, plasma grenades; {HL} with S-Chute", "7 5(6) 6 6 5(7) 7 8", ["Suspensored"]),
            buddy(1, "Spotter buddy"), buddy(1, "Medi-buddy"),
        ],
        "upgrades": [
            up("escort", "Drop Escort", 2, 2),
            up("fractal", "Fractal charges for the whole unit", 1),
        ],
        "limits": {"strike": lim(max=1), "drop": lim(max="FL")},
        "limitedChoice": True,
    },
    {
        "id": "drop-squad", "name": "Drop Squad", "type": "PanHuman Infantry", "section": DROP, "cost": 14,
        "models": [
            m(1, "Drop Leader", f"plasma carbine and underslung x-sling with slingnet, plasma grenades; {HL} with S-Chute", "7 5(6) 5 6 5(7) 7 8",
              ["Tough", "Suspensored"]),
            m(2, "Drop Trooper", f"plasma carbine and underslung x-sling, plasma grenades; {HL} with S-Chute", "7 5(6) 5 6 5(7) 7 8", ["Suspensored"]),
            m(2, "Drop Lancer", f"plasma lance, plasma grenades; {HL} with S-Chute", "7 5(6) 5 6 5(7) 7 8", ["Suspensored"]),
            buddy(1, "Spotter buddy"),
        ],
        "upgrades": [
            up("trooper", "Drop Trooper", 2, 3),
            up("lancer-carbine", "Drop Lancer's plasma lance for plasma carbine with x-sling", 0, 2),
            up("fractal", "Fractal charges for the whole unit", 1),
        ],
        "limits": {"strike": lim(max="FL"), "drop": lim(min="FL")},
    },
]

ST500 = "Every ST500 Interceptor has an integral HL booster, twin plasma carbines, Suspensored, Hit and Run and Fast, and takes Transport Space 2 plus 1 for its rider."


def interceptor_upgrades():
    return [
        up("trooper", "Interceptor Trooper", 3),
        up("pistol", "Plasma carbine for plasma pistol", 0, 4),
        up("cannon", "Spotter buddy and compacted plasma cannon", 1),
        up("lance", "ST500's twin plasma carbines for plasma lance", 0, 4),
    ]


units += [
    {
        "id": "interceptor-command", "name": "Interceptor Command Squad", "type": "PanHuman Mounted Command", "section": DROP, "cost": 15,
        "models": [
            m(1, "Interceptor Commander", f"plasma carbine; {HL}; on ST500 Interceptor", "10 5 5 5 5(8) 7 9", ["Command", "Follow", "Tough 2"]),
            m(2, "Interceptor Trooper", f"plasma carbine; {HL}; on ST500 Interceptor", "10 5 5 5 5(8) 7 8"),
            buddy(1, "Compactor buddy"),
        ],
        "upgrades": interceptor_upgrades(),
        "limits": both(lim(max=1)),
        "limitedChoice": True,
        "notes": ["Dismounts as Strike Command or Strike Support Team with the Command sub-type.", ST500],
    },
    {
        "id": "interceptor-squad", "name": "Interceptor Squad", "type": "PanHuman Mount", "section": DROP, "cost": 13,
        "models": [
            m(1, "Interceptor Leader", f"plasma carbine; {HL}; on ST500 Interceptor", "10 5 5 5 5(8) 7 8", ["Tough"]),
            m(2, "Interceptor Trooper", f"plasma carbine; {HL}; on ST500 Interceptor", "10 5 5 5 5(8) 7 8"),
            buddy(1, "Compactor buddy"),
        ],
        "upgrades": interceptor_upgrades(),
        "limits": {"strike": lim(max="FL"), "drop": lim(per=["drop-squad"])},
        "notes": ["Dismounts as Strike Squad or Strike Support Team.", ST500],
    },
    {
        "id": "d1-support-drone", "name": "C3D1 Squad Support Drone", "type": "Drone", "section": DRONES, "cost": 7,
        "models": [m(1, "D1 Squad Support Drone", "plasma light support", "6 7 6 – 8 8 8", ["Self-Repair", "Suspensored", "Transport Space 2"])],
        "upgrades": [up("spotter", "Spotter buddy", 1), up("batter", "Batter buddy", 2)],
        "limits": both(lim(per=INFANTRY + ["drone-commander"])),
        "notes": ["One per infantry unit or Drone Commander."],
    },
    {
        "id": "d2-medium-drone", "name": "C3D2 Medium Drone", "type": "Drone", "section": DRONES, "cost": 10,
        "models": [
            m(1, "C3D202 medium drone", "plasma cannon", "6 7 6 – 10 8 8", ["Self-Repair", "Suspensored", "Transport Space 3"]),
            buddy(1, "Spotter buddy"), buddy(1, "Batter buddy"),
        ],
        "upgrades": [
            up("d201", "Plasma light support (D201) for plasma cannon", 0, group="gun"),
            up("d206", "Fractal cannon (D206) for plasma cannon", 0, group="gun"),
            up("d204", "Compression cannon (D204) for plasma cannon", 1, group="gun"),
            up("spotter", "Additional spotter buddy", 1),
        ],
        "limits": both(lim(max="2FL")),
    },
    {
        "id": "heavy-weapons-team", "name": "Strike Heavy Weapons Team", "type": "PanHuman Weapon Team", "section": DRONES, "cost": 10,
        "models": [
            m(0, "Strike Crew Leader", f"plasma pistol; {HL}", "5 5 5 5 5(7) 7 8", ["Tough"]),
            m(3, "Strike Crew", f"plasma pistol; {HL}", "5 5 5 5 5(7) 7 8"),
            buddy(1, "Spotter buddy"), buddy(1, "Batter buddy"),
            m(1, "Plasma Bombard", None, "4 – – – 13 – –"),
        ],
        "upgrades": [
            up("spotter", "Additional spotter buddy", 1),
            up("batter", "Additional batter buddy", 2),
            up("leader", "Strike Crew Leader", 2),
            up("x-howitzer", "Replace plasma bombard with x-howitzer and special munitions", 2),
        ],
        "limits": {"strike": lim(max="FL"), "drop": lim(max=1)},
        "minFL": 2,
    },
    {
        "id": "t7-transport", "name": "C3T7 Transport Drone", "type": "Vehicle", "section": DRONES, "cost": 18,
        "models": [
            m(1, "C3T7L Transport drone", "plasma light support", "5 5 6 – 11 7 7", ["Large", "Self-Repair", "MOD2", "Suspensored", "Transport 10"]),
            m(0, "C3T7H Transport drone", "plasma light support", "5 5 6 – 13 8 8", ["Large", "Self-Repair", "MOD2", "Suspensored", "Transport 10"]),
            buddy(1, "Spotter buddy"), buddy(1, "Batter buddy"),
        ],
        "upgrades": [
            up("t7h", "Upgrade T7L to T7H with enhanced machine intelligence", 2, minFL=2),
            up("batter", "Additional batter buddy", 2),
        ],
        "limits": both(lim(per=INFANTRY)),
        "notes": ["One per infantry unit."],
    },
    {
        "id": "m400-combat-drone", "name": "C3M400 Series Combat Drone", "type": "Vehicle", "section": DRONES, "cost": 22,
        "models": [
            m(1, "M4 Pulsar Combat Drone", "plasma light support and plasma cannon", "5 5 6 – 13 8 8", ["Large", "MOD2", "Self-Repair", "Suspensored"]),
            m(0, "Obsolete M407 Assault Drone", "plasma light support and 2× twin plasma carbine turrets", "5 5 5 – 12 7 8", ["Large", "MOD2", "Self-Repair", "Suspensored"]),
            buddy(1, "Spotter buddy"), buddy(1, "Batter buddy"),
        ],
        "upgrades": [
            up("m402", "M402 Engineering variant: fractal cannon for plasma cannon", 0, group="variant"),
            up("m404", "M404 variant: compression cannon for plasma cannon", 1, group="variant"),
            up("m407", "Obsolete M407 Assault variant", 0, group="variant"),
            up("m407-pls", "M407 twin plasma carbine turret for plasma light support turret", 2, 2, requires="m407"),
            up("batter", "Additional batter buddy", 2),
            up("spotter", "Additional spotter buddy", 1),
        ],
        "limits": both(lim(max="FL+1")),
        "minFL": 2,
    },
    {
        "id": "m250-heavy-combat-drone", "name": "C3M250 Series Heavy Combat Drone", "type": "Vehicle", "section": DRONES, "cost": 27,
        "models": [
            m(1, "M25 Nova Heavy Combat Drone", "plasma light support and plasma bombard", "4 5 6 – 15 8 8", ["Extra-Large", "MOD2", "Self-Repair", "Suspensored"]),
            buddy(1, "Spotter buddy"), buddy(2, "Batter buddy"),
        ],
        "upgrades": [
            up("m502", "M502 Siege variant: fractal disintegrator for plasma bombard", 0, group="variant"),
            up("m504", "M504 variant: compression bombard for plasma bombard", 1, group="variant"),
            up("m506", "M506 Artillery Drone: x-howitzer and special munitions for plasma bombard", 4, group="variant"),
            up("spotter", "Additional spotter buddy", 1),
        ],
        "limits": both(lim(max="halfFL")),
        "minFL": 3,
    },
    {
        "id": "gp-drone", "name": "C3D1/GP Drone", "type": "Drone", "section": DRONES, "cost": 8,
        "models": [
            m(1, "D1/GP drone", "subverter matrix module and breaching kit", "6 7 – – 8 8 8", ["Self-Repair", "Suspensored", "Transport Space 2"]),
            buddy(1, "Batter buddy"),
        ],
        "upgrades": [up("spotter", "Spotter buddy", 1), up("batter", "Additional batter buddy", 2)],
        "limits": both(lim(max="FL")),
        "notes": ["The subverter matrix counts as a weapon for damage table purposes."],
    },
]


def probe(id, name, cost, count, plural, extra):
    return {
        "id": id, "name": name, "type": "Probe", "section": PROBES, "cost": cost,
        "models": [m(count, plural, None, "10 – – – 5 – –", ["Probe"])],
        "upgrades": [up("probe", f"Additional {plural[:-1].lower() if plural.endswith('s') else plural}", 1, extra)],
        "limits": both(lim(max=1)),
        "unique": True,
    }


units += [
    probe("scout-probes", "Scout Probe Shard", 3, 4, "Scout probes", "2FL"),
    probe("targeter-probes", "Targeter Probe Shard", 5, 4, "Targeter probes", "FL"),
    probe("medi-probes", "Medi-Probe Shard", 6, 3, "Medi-probes", "FL"),
    probe("hound-probes", "Hound Probe Shard", 5, 4, "Hound probes", "2FL"),
]

army = {
    "id": "concord",
    "name": "PanHuman Concord",
    "blurb": "The Concord Combined Command (C3): hyperlight-armoured Strike and Drop troopers, drones and NuHu, the military shard of the IMTel.",
    "units": [],
    "brigades": [],
    "notes": [
        "Choose a Strike Force or a Drop Force. The game's size in points sets its Force Level (FL), which sets how many of each unit it may take.",
        "Force Levels: FL1 30–85 points, FL2 86–135, FL3 136–170, FL4 171–200, and one more for every 50 points after that.",
        "Only 1 in 4 units in the army may be Limited Choice, and a Unique model or unit can be taken only once.",
        "Up to 10% of the army's points can be spent on Army Options.",
    ],
    "specialRules": [
        "Hyperlight armour: +1 Res against shots within 10\", +2 beyond 10\", and +3 against any blast.",
        "S-Chutes: M7, +1 Ag, and may treat difficult ground as suspensored vehicles do.",
        "Subverter matrix: after its unit acts, attacks enemy vehicles, drones, probes and buddies within 15\", destroying probes and contesting order dice.",
    ],
    "antares": {
        "version": "2.11 Q",
        "sourceUrl": "https://antaresnexus.com/wp-content/uploads/2022/11/army-list-concord-2.11-q.pdf",
        "sections": [INF, DROP, DRONES, PROBES],
        "selectors": [
            {
                "id": "strike", "name": "Strike Force",
                "blurb": "The IMTel's basic, multi-disciplinary force, built around its adaptable Strike Squads.",
                "core": {"unitIds": ["strike-squad", "strike-command", "d1-support-drone"], "extra": 2},
            },
            {
                "id": "drop", "name": "Drop Force",
                "blurb": "Drop troops: the spearhead of a Concord invasion, or fast raids into enemy territory with pin-point precision.",
                "core": {"unitIds": ["drop-squad", "drop-command", "interceptor-squad", "d2-medium-drone"], "extra": 2},
            },
        ],
        "units": units,
        "armyOptions": [
            {"id": "block", "name": "Block!", "cost": 1, "max": "2FL", "summary": "Return drawn order dice to the bag"},
            {"id": "countershard", "name": "Countershard+2", "cost": 1, "per": 2, "max": "2FL", "summary": "Counter the opponent's IMTel dice at +2"},
            {"id": "extra-shot", "name": "Extra Shot", "cost": 2, "max": "FL", "summary": "A Lucky Hit grants an extra shot"},
            {"id": "get-up", "name": "Get Up!", "cost": 2, "max": "FL", "summary": "Succeed a Recovery Test on 1–9"},
            {"id": "imtel-boost", "name": "IMTel Boost", "cost": 2, "max": 1, "summary": "An extra order die that's an IMTel die: add a bonus, recover or bluff"},
            {"id": "marksman", "name": "Marksman", "cost": 2, "max": 1, "summary": "Re-roll all the dice from one shooting"},
            {"id": "pull-together", "name": "Pull Yourself Together", "cost": 2, "max": "FL", "summary": "Remove 1 pin at the end of a turn (once a turn)"},
            {"id": "superior-shard", "name": "Superior Shard", "cost": 2, "max": 1, "summary": "Remove one enemy order die for a turn (once a turn)"},
            {"id": "well-prepared", "name": "Well Prepared", "cost": 1, "max": "2FL", "summary": "Add +2 to the target number of any single re-roll"},
        ],
    },
}

OUT.write_text(json.dumps(army, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {OUT} ({len(units)} units)")
