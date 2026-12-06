"""Writes To Kill a King (Pike & Shotte's British Civil Wars supplement, 1639-1651) army lists as nation JSON.

The book's lists run from the Bishops' Wars through the Royalist and Parliamentarian armies of the English Civil
War to the Scots and the Irish. Each gives an overall commander (Command Rating rolled before the battle),
Infantry/Artillery and Cavalry Commanders, a table of Horse, Foot and Ordnance with their limits and upgrades, and
the dramatis personae. Where the book divides a list by year or campaign (Essex's Early and Late armies, the
Scots in England, as Engagers or at home), it's one list with a period to choose.

Run from the repository root:  python3 scripts/lists/to_kill_a_king.py
"""

from pike_shotte import grouped, FOOT, GUN, HORSE, MUSKET, ORDNANCE, PIKE, ROOT, Army as _Army, cap, musket, pike, up, write

SUPPLEMENT = ROOT / "src/data/supplements/to-kill-a-king"
OUT = SUPPLEMENT / "nations"

ENGLAND, IRELAND = "/flags/england.svg", "/flags/confederate-ireland.svg"
# The King's royal standard, and his lion rampant banner as King of Scots; Parliament's orange-tawny with St George; the
# Covenanters' blue and white saltire; and the Commonwealth's flag of 1649
ROYAL, SCOTS_ROYAL = "/flags/royal-standard-england-1603.svg", "/flags/royal-banner-scotland.svg"
PARLIAMENT, COVENANTER, COMMONWEALTH = "/flags/parliament.svg", "/flags/covenanter.svg", "/flags/commonwealth-1649.svg"

HALF = {"share": {"fraction": 0.5}, "armyWide": True}

# ─── Commanders ─────────────────────────────────────────────────────────────────────────────────────

ROLL = "Random Command Rating: 7 on a 1, 8 on 2-5, 9 on a 6"
INFANTRY = ("Infantry/Artillery Commander, Command Rating 8", 8, 40)
CAVALRY_7 = ("Cavalry Commander, Command Rating 7", 7, 20)
CAVALRY_8 = ("Cavalry Commander, Command Rating 8", 8, 40)


def Army(nid, name, prefix, cavalry=CAVALRY_7, *, famous=(), generals=(), leaders=(), periods=(), overall=None, commanders=None):
    """This book's lists: an overall commander rolled for, and Infantry/Artillery or Cavalry Commanders"""
    return _Army(nid, name, prefix, overall or (40, ROLL, 8), commanders or [INFANTRY, cavalry], famous,
                 generals=generals, leaders=leaders, periods=periods,
                 commander_note="An Infantry/Artillery or a Cavalry Commander: pick which as his rating")


# ─── Dramatis personae: (name, Command Rating, points, rules) ────────────────────────────────────────

INSPIRING = "Inspiring Leader: a unit he joins rallies without a roll, and gets back D3 casualties (never its last)."
LEVEN = ("Lord Leven", 9, 65, ["Tough as Old Boots: friendly units within 12\" of him are Tough Fighters."])
CHARLES = ("King Charles I", 8, 58, ["The King's Guard: one unit of Horse and one Pike unit are Elite and Valiant at no cost: upgrades in the builder."])
RUPERT = ("Prince Rupert", 9, 70, [
    "Headstrong: the cavalry of the battalia he leads have Ferocious Charge, and all the army's cavalry (not cuirassiers) must be Gallopers.",
])
ASTLEY = ("Lord Jacob Astley", 9, 60, ["March On, Boys: infantry within 12\" of him may count as Superbly Drilled, and take a free move once in the battle."])
HOPTON = ("Lord Hopton", 9, 60, ["The pike units of one battalia gain Tough Fighters and Stubborn, at 6 points a unit."])
GRENVILLE = ("Sir Bevil Grenville", 8, 60, ["Large pike blocks within 12\" of him may form Column of Pike, and while they do his Command Rating is 9."])
LISLE = ("George Lisle", 9, 100, ["He may lead the Oxford Musketeers, who gain First Fire, and may take Salvo."])
KIRTON = ("Posthumous Kirton", 8, 60, ["Large pike blocks within 12\" of him may form Column of Pike, and while they do his Command Rating is 9."],
          {"periods": ["1643"]})
BYRON = ("Lord Byron", 8, 60, ["All the units of one infantry battalia are Marauders at no cost."])
ESSEX = ("The Earl of Essex", 8, 45, ["With him the army may take his Lifeguard of cuirassiers and his Guard of Halberdiers: units in the builder."])
SKIPPON = ("Philip Skippon", 8, 55, ["The battalia he leads (one in the battle) is Brave."])
WALLER = ("Sir William Waller", 8, 55, ["Once both armies have deployed, the Parliamentarian player may redeploy one battalia."])
HASELRIG = ("Sir Arthur Haselrig", 8, 55, ["Cuirassiers in a battalia he leads are Stubborn."])
CROMWELL = ("Oliver Cromwell", 9, 85, [
    "Will of Iron: with the Ironsides, a unit he joins gets +1 Morale, and he adds 2 to the combat resolution of any combat he joins.",
    "The Ironsides must be in the battalia he leads.",
])
DINELEY = ("Sir Edward Dineley of Charlton", 8, 45, ["A unit he joins is Brave."])
FAIRFAX_8 = ("Sir Thomas Fairfax", 8, 75, [INSPIRING])
FAIRFAX_9 = ("Sir Thomas Fairfax", 9, 75, [INSPIRING, "He can't be fielded against a Scottish or Irish army."])
SKIPPON_NM = ("Philip Skippon", 8, 55, ["Skippon's Brave Boys (Early only): infantry within 12\" of him are Brave."])
OKEY = ("John Okey", 8, 55, ["Follow Me: a unit of dragoons he joins may re-roll failed combat dice, as Tough Fighters."])
MONTROSE = ("James Graham, Marquis of Montrose", 10, 85, [INSPIRING])
MACCOLLA = ("Alasdair MacColla", 9, 92, ["Bodyguard: his points include MacColla's Bodyguard, a unit in the builder."])
MACCOLLA_REDSHANKS = ("Alasdair MacColla", 9, 90, [
    "Bodyguard: his points include MacColla's Bodyguard, a unit in the builder.",
    "With him the Redshanks may have Morale 4+.",
])
LEWIS_GORDON = ("Lord Lewis Gordon", 9, 75, ["Lion of the Gordons: a unit he joins adds 1 to its combat resolution."])
ONEILL = ("Owen Roe O'Neill", 9, 70, [])
PRESTON = ("Thomas Preston", 8, 40, ["Siege expert: with him the army may take a Storming Party, a unit in the builder."])
MONRO = ("Major-General Robert Monro", 8, 40, [])
JONES = ("Michael Jones", 8, 40, [])
VAUGHAN = ("Sir William Vaughan", 9, 70, ["With him one unit of cavalry is Tough Fighters at no cost: an upgrade in the builder."])

# ─── Unit profiles: (name, category, type, armament, hand-to-hand, shooting, morale, stamina, special, points) ─

SKIRMISH = "Horse Skirmishers / Foot Skirmishers"


def horse(name, arm, h, s, m, st, special, pts, kind="Horse"):
    return (name, HORSE, kind, arm, h, s, m, st, special, pts)


def dragoons(pts=34, arm="Firelocks", special=("Marauder",), name="Dragoons", h=3, s=2, m="5+", st=3):
    return (name, HORSE, SKIRMISH, arm, h, s, m, st, list(special), pts)


def warband(name, arm, h, s, m, st, special, pts):
    return (name, FOOT, "Foot Warband", arm, h, s, m, st, special, pts)


CUIRASSIERS = horse("Cuirassiers", "Sword, Pistol", 8, 1, "3+", 4, ["Caracole", "Heavy Cavalry +1"], 53, "Heavy Horse")
CAVALRY = horse("Cavalry", "Sword, Pistol", 8, 1, "4+", 3, ["Caracole"], 41)
REIVERS = horse("Reivers and Mossers", "Sword, Pistol", 4, 1, "5+", 3, ["Marauder"], 30, "Light Skirmish Horse")
PIKEMEN = pike("Pikemen", 6, "4+", 4, ["Hedgehog"], 34)
MUSKETEERS = musket("Musketeers", 3, 2, "5+", 3, [], 27)
COMMANDED = musket("Commanded Shot", 3, 3, "4+", 3, ["First Fire"], 34)
TORIES = (
    "Tories, Bandits and Rebels", FOOT, "Foot Skirmishers", "Matchlock Muskets", 1, 1, "5+", 2, ["Sharpshooters", "Small"], 22,
)
GUNS = {
    "light-gun": ("Light Cannon", ORDNANCE, "Ordnance", "Light Cannon", *GUN, [], 17),
    "medium-gun": ("Medium Cannon", ORDNANCE, "Ordnance", "Medium Cannon", *GUN, [], 21),
    "heavy-gun": ("Heavy Cannon", ORDNANCE, "Ordnance", "Heavy Cannon", *GUN, [], 25),
    "siege": ("Siege Artillery", ORDNANCE, "Ordnance", "Mortar", 1, 2, "5+", 2, [], 25),
}

# ─── Upgrades, as the lists word them ──────────────────────────────────────────────────────────────

CARBINES = lambda limit=None, **more: up("carbines", "Carbines", 1, limit, **more)
FIRELOCKS = lambda limit=None, cost=1, **more: up("firelocks", "Firelocks", cost, limit, **more)
GRENADES = up("grenades", "Grenades", 1)
GALLOPERS = lambda cost=-2, limit=None, **more: up("gallopers", "Gallopers", cost, limit, add=["Gallopers"], remove=["Caracole"], **more)
TRAINED = lambda limit=None, **more: up("trained", "Not Freshly Raised", 3, limit, remove=["Freshly Raised"], **more)
RAW = lambda limit=None, **more: up("raw", "Freshly Raised", -3, limit, add=["Freshly Raised"], **more)


def rule(name, cost, limit=None, **more):
    """An upgrade that gives the unit a special rule of the same name, e.g. Reliable +4"""
    return up(name.lower().replace(" ", "-").replace("+", ""), name, cost, limit, add=[name], **more)


def storming(a, st=3, *, n=1, small=False, elite=True, arm="Firelocks, Assorted Assault Weapons", special=("First Fire",), pts=34, opts=(), periods=None):
    """The storming party: one, or two Small ones where `small`; Elite 4+, a petard and grenades"""
    prof = ("Storming Party", FOOT, "Foot Battle Line", arm, 4, 2, "4+", st, list(special), pts)
    a.add("storming", prof, max=2 if small else n, elite=elite, petard=True, small=(-8, None) if small else None,
          opts=[GRENADES, *opts], periods=periods)


STORM_SMALL = "One Storming Party, or two Small ones: the builder allows two, Small or not."


def guns(a, *keys, per_battalia=None, mortars=None, periods=None):
    """The ordnance the list offers, at most `per_battalia` pieces in each battalia and `mortars` in the army"""
    for k in keys:
        a.add(k, GUNS[k], max=mortars if k == "siege" else None, periods=(periods or {}).get(k))
    if per_battalia:
        a.ordnance_per_battalia(per_battalia)


def pike_and_shot(a, pikes=PIKEMEN, muskets=MUSKETEERS, each=2, by_period=None, key="", per_label="pike block", pike_opts=None, musket_opts=None):
    """A pike block and the musketeers that go with it, `each` of them to a pike block"""
    p = a.add(f"{key}pike", pikes, **(pike_opts or {}))
    m = a.add(f"{key}musket", muskets, **(musket_opts or {}))
    a.per([f"{key}musket"], [f"{key}pike"], each, per_label, muskets[0], by_period=by_period)
    return p, m


# ─── Special rules the book adds ───────────────────────────────────────────────────────────────────

HOME_HOME = "Home, home! (Trained Bands, -3 points): if the unit blunders, or fails a break test while shaken, it leaves the table, and every other Trained Band unit in its battalia must take the same test at once."
SALVO = "Salvo (+3 points): at close range, a musket unit that didn't fire in either player's last turn may fire a salvo, and any unit it hits must take a break test at once. It can be a charge response and goes with First Fire, but not for shaken or disordered units, hedgehogs, dragoons or skirmishers."
COLUMN = "Column of Pike: a Large pike block deeper than it is wide may form a column, gaining +1 Stamina and Eager, but artillery shooting at it gets +1 to hit."
MOUNTED = "Mounted Musketeers (+2 points): they move 9\" as horse but can't shoot mounted, take a move to mount or dismount, drop 1 Hand-to-Hand if caught mounted by cavalry, and can only evade as a charge response. The builder takes 1 off their Hand-to-Hand."
GALLOPER_GUN = "Galloper gun (+4 points): a light gun that moves 6\" manhandled or 9\" limbered, takes a whole move to limber or unlimber but may shoot that turn, and can use all three moves."

# ─── The Early Wars ────────────────────────────────────────────────────────────────────────────────


def covenanter_1639():
    a = Army("scots-covenanter-1639", "Scots Covenanter, Bishops' Wars 1639-1640", "tkcb-", generals=[LEVEN])
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 7, 1, "5+", 3, ["Caracole"], 35),
          opts=[up("closing-fire", "+1 closing fire", 2, HALF), CARBINES()])
    a.add("dragoons", dragoons(arm="Matchlock Muskets"))
    a.add("reivers", REIVERS, max=1)
    pike_and_shot(a, pike("Covenanter Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("Covenanter Musketeers", 3, 2, "5+", 3, [], 27),
                  pike_opts={"large": (6, 3), "tough": False, "opts": [rule("Steady", 5), rule("Tough Fighters", 1)]})
    a.add("commanded", musket("Commanded Shotte", 3, 3, "4+", 3, ["First Fire"], 34), max=2, large=(8, 1))
    storming(a)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "siege", per_battalia=4)
    a.ordnance_per_battalia(3, ["medium-gun", "heavy-gun", "siege"], "artillery pieces other than light")
    return a.build(
        "The Covenanters' army of the Bishops' Wars, 1639-1640: Leslie's veterans home from the German wars, who faced down King Charles at Duns Law and routed the English at Newburn.",
        [COVENANTER],
        ["Up to three artillery pieces in each battalia, or four if they're light: the builder checks four, and three that aren't light."],
    )


def scots_royalist_1639():
    a = Army("scots-royalist-1639", "Scots Royalist, Bishops' Wars 1639", "tksr-")
    a.add("cuirassiers", CUIRASSIERS, max=1)
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 5, 1, "5+", 2, ["Caracole", "Small"], 27), standard=(8, 2))
    a.add("reivers", REIVERS, max=1)
    pike_and_shot(a, pike("Lowland Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("Lowland Musketeers", 3, 2, "5+", 3, [], 27),
                  pike_opts={"opts": [rule("Reliable", 4, 2), up("strathbogie", "Strathbogie Regiment", 5, 2, add=["Steady"])]},
                  musket_opts={"opts": [up("strathbogie", "Strathbogie Regiment", 5, 1, add=["Steady"])]})
    pike_and_shot(a, pike("Highland and Militia Pike", 6, "4+", 4, ["Hedgehog", "Militia"], 29),
                  musket("Highland and Militia Musket", 3, 2, "5+", 3, ["Militia"], 24), key="militia-", per_label="Highland or militia pike block")
    a.add("commanded", musket("Commanded Shotte", 3, 3, "4+", 3, ["First Fire"], 34), max=1)
    a.add("clansmen", warband("Clan Highlanders", "Mixed Hand Weapons and Muskets", 6, 1, "6+", 3, ["Militia", "Clansmen", "Rabble"], 17))
    guns(a, "light-gun", per_battalia=1)
    return a.build(
        "Huntly's Royalists in the north-east of Scotland, 1639: Gentlemen Volunteer cuirassiers, Highlanders drilled as pike and shot, and the Strathbogie Regiment at its core.",
        [SCOTS_ROYAL],
        [
            "The book prices Reliable for the Lowland Pikemen at +34 points a unit, which looks like a misprint: the builder charges +4, as elsewhere in the book.",
            "A Clan Highlander's shooting of 1 is thrown weapons and the front rank of Highland gentlemen's firearms.",
        ],
    )


def english_1639():
    a = Army("english-1639", "English Pre-Civil War, 1639-1641", "tken-")
    a.add("cuirassiers", CUIRASSIERS, max=1)
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 8, 1, "5+", 3, [], 41))
    a.add("dragoons", dragoons(arm="Matchlock Muskets"))
    pike_and_shot(a, pike("Commissioned Pikemen", 6, "4+", 4, ["Hedgehog", "Freshly Raised"], 31),
                  musket("Commissioned Musketeers", 3, 2, "5+", 3, ["Freshly Raised"], 24),
                  pike_opts={"opts": [TRAINED(HALF)]}, musket_opts={"opts": [TRAINED(HALF)]})
    a.add("billmen", ("Levies, Billmen", FOOT, "Foot Infantry Block", "Bill Hook or Halberds", 6, None, "4+", 4,
                      ["Double-handed Infantry Arm", "Freshly Raised"], 33), opts=[TRAINED()])
    a.add("bowmen", ("Levies, Bowmen", FOOT, "Foot Battle Line", "Longbows", 3, 2, "5+", 3, [], 27))
    a.per(["bowmen"], ["billmen"], 1, "unit of billmen", "Levies, Bowmen")
    a.add("commanded", musket("Commanded Shotte", 3, 3, "4+", 3, ["First Fire"], 34), max=1, large=(8, 1))
    guns(a, "light-gun", "medium-gun", "heavy-gun", per_battalia=2)
    return a.build(
        "King Charles's English army of the Bishops' Wars and the first Irish expeditions, 1639-1641: pressed men and trained bands under commissioned officers, with the northern levies' bills and bows.",
        [ROYAL],
        [
            "Up to half the Commissioned Pikemen and Musketeers may lose Freshly Raised; in Ireland any of them may.",
            "Billmen and bowmen come in pairs, one of each, and must stay within an infantry move of each other: the builder checks a bow unit for each bill unit. Levies can't be used in Ireland.",
        ],
    )


# ─── The Royalists ─────────────────────────────────────────────────────────────────────────────────

KINGS_GUARD = [up("kings-guard", "King's Guard (with King Charles)", 0, 1, add=["Elite 4+", "Valiant"])]
OXFORD_GUNS = ("light-gun", "medium-gun", "heavy-gun", "siege")


def early_royalist():
    a = Army("early-royalist", "Early Royalist, 1642", "tker-", CAVALRY_8, famous=[RUPERT], generals=[CHARLES])
    a.add("lifeguard", horse("Gentlemen Pensioners and Lifeguard of Horse", "Sword, Pistol", 7, 1, "3+", 5,
                             ["Caracole", "Small", "Heavy Cavalry +1"], 46, "Heavy Horse"), max=1)
    a.add("cavalry", horse("Cavalry", "Sword", 8, 0, "4+", 3, ["Gallopers"], 39),
          opts=[up("pistols", "Pistols", 1, 4, statBonus={"shooting": 1}), *KINGS_GUARD], elite=1)
    a.add("dragoons", dragoons(32, "Matchlock Muskets"), opts=[FIRELOCKS(1, 2)])
    pike_and_shot(a, pike("Pikemen", 6, "4+", 4, ["Hedgehog", "Large", "Freshly Raised"], 37),
                  musket("Musketeers", 1, 1, "5+", 2, ["Small", "Freshly Raised"], 16),
                  pike_opts={"standard": (-6, None), "small": (-12, None), "opts": [TRAINED(3), *KINGS_GUARD]},
                  musket_opts={"standard": (8, 4), "opts": [TRAINED(4)]})
    a.add("commanded", musket("Commanded Shot and Dismounted Dragoons", 1, 1, "4+", 2, ["Small", "Freshly Raised"], 22), max=2,
          standard=(8, None), opts=[FIRELOCKS(1), TRAINED(), rule("First Fire", 1, 1)])
    storming(a, arm="Matchlock Muskets", special=(), pts=33, opts=[FIRELOCKS(), rule("First Fire", 1)])
    a.add("recruits", warband("Freshly Raised Recruits", "Mixed", 2, None, "6+", 2, ["Rabble", "Militia"], 6))
    guns(a, "light-gun", "medium-gun", "heavy-gun", per_battalia=1)
    a.option("galloper-gun", "Galloper gun", "light-gun", 4, 1, addSpecial=["Galloper gun"])
    return a.build(
        "The King's army of 1642, raised by commission of array: dashing horse under Rupert, raw foot in great pike blocks, and the Gentlemen Pensioners round the King at Edgehill.",
        [ROYAL],
        [
            "Up to four units of cavalry may have pistols, all in the same battalia.",
            "The Storming Party can only be taken when your opponent's army has field defences.",
        ],
        [GALLOPER_GUN],
    )


def early_oxford():
    a = Army("early-oxford", "Early Oxford Army, 1643-1644", "tkeo-", CAVALRY_8, famous=[RUPERT], generals=[CHARLES, ASTLEY])
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 8, 1, "4+", 3, ["Gallopers"], 35), opts=KINGS_GUARD)
    a.add("dragoons", dragoons(35, special=("Fire & Evade", "Marauder")))
    pike_and_shot(a, PIKEMEN, musket("Musketeers", 1, 1, "5+", 2, ["Small"], 19),
                  pike_opts={"large": (6, 3), "small": (-6, None), "elite": 2, "opts": KINGS_GUARD},
                  musket_opts={"standard": (8, None)})
    a.add("commanded", musket("Commanded and Independent Shot", 3, 3, "4+", 3, ["First Fire"], 34), max=2, small=(-8, None), opts=[FIRELOCKS()])
    storming(a, small=True, elite=False)
    guns(a, *OXFORD_GUNS, per_battalia=1)
    return a.build(
        "The King's Oxford Army re-equipped in red and blue after Edgehill, 1643-1644: veteran foot under Astley, victors at Bristol, Cropredy Bridge and Lostwithiel.",
        [ROYAL],
        ["The Storming Party can only be taken when your opponent uses field fortifications.", STORM_SMALL],
    )


def late_oxford():
    a = Army("late-oxford", "Late Oxford Army, 1644-1645", "tklo-", CAVALRY_8, famous=[RUPERT], generals=[CHARLES, ASTLEY])
    a.add("cavalry", CAVALRY, special=[], opts=[
        GALLOPERS(limit=HALF), up("eager", "Eager (Gallopers)", 3, add=["Eager"]), rule("Steady", 5),
        rule("Marauder", 5, 1), up("caracole", "Caracole", 0, add=["Caracole"]), *KINGS_GUARD,
    ])
    a.add("dragoons", dragoons(27, special=("Marauder", "Small"), h=1, s=1, m="5+", st=2), max=1, standard=(8, 1))
    pike_and_shot(a, pike("Pikemen", 6, "4+", 4, ["Hedgehog", "Stubborn"], 39), musket("Musketeers", 3, 2, "5+", 3, ["Stubborn", "First Fire"], 33),
                  pike_opts={"small": (-6, None), "opts": [rule("Tough Fighters", 1, 3), rule("Reliable", 4, 3), rule("Steady", 5, 3), *KINGS_GUARD]},
                  musket_opts={"opts": [rule("Tough Fighters", 1, 6), rule("Reliable", 4, 6), rule("Steady", 5, 6), rule("Salvo", 3, 6)]})
    a.add("commanded", musket("Commanded and Independent Shot", 3, 3, "4+", 3, ["First Fire"], 34), max=4, large=(8, 2), opts=[FIRELOCKS(2)])
    storming(a, small=True)
    guns(a, "light-gun", "medium-gun", per_battalia=2)
    return a.build(
        "The Oxford Army's last campaigns, from Second Newbury to Naseby, 1644-1645: veteran foot outnumbered and eked out with garrison troops, the Oxford Horse charging as Gallopers beside the Northern Horse.",
        [ROYAL],
        [
            "Up to half the cavalry may be Gallopers, all in one battalia, and only Gallopers may be Eager. One cavalry unit that isn't a Galloper may be a Marauder.",
            "At least two units of cavalry must have Caracole, at no cost: an upgrade in the builder.",
            STORM_SMALL,
        ],
        [SALVO],
    )


def cornish():
    oxford_cav = ("Cavalry Commander, Command Rating 8 (Oxford Horse only)", 8, 40)
    non_oxford = ("Cavalry Commander, Command Rating 7 (not the Oxford Horse)", 7, 20)
    a = Army("cornish-1643", "Royalist Cornish Army, 1643", "tkco-", generals=[HOPTON], leaders=[GRENVILLE],
             commanders=[INFANTRY, non_oxford, oxford_cav])
    a.add("local-horse", horse("Local Horse", "Sword, Pistol", 7, 1, "4+", 3, [], 39), opts=[up("hth-8", "Hand-to-Hand 8", 2, statBonus={"handToHand": 1})])
    a.add("oxford-horse", horse("Oxford Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Gallopers"], 39), max=3, opts=[CARBINES(2)])
    a.add("dragoons", dragoons(32, "Matchlock Muskets"))
    pike_and_shot(a, pike("Cornish Pikemen", 6, "4+", 4, ["Hedgehog", "Stubborn", "Tough Fighters"], 40),
                  musket("Cornish Musketeers", 3, 2, "5+", 3, ["Stubborn"], 32), each=1, per_label="Cornish pike block",
                  pike_opts={"large": (6, None), "max": 5}, musket_opts={"large": (8, 1)})
    pike_and_shot(a, pike("Local Train Bands Pikemen", 5, "5+", 3, ["Hedgehog", "Militia"], 18),
                  musket("Local Train Bands Musketeers", 1, 1, "5+", 2, ["Militia", "Small"], 16), key="tb-", per_label="train band pike block",
                  pike_opts={"max": 1}, musket_opts={"standard": (8, None)})
    a.add("commanded", musket("Oxford Musketeers and Commanded Foot", 3, 3, "4+", 3, ["First Fire"], 34), max=3, large=(8, 1))
    storming(a, small=True)
    guns(a, "light-gun", "medium-gun")
    a.caps.append({"unitIds": [a.uid("light-gun"), a.uid("medium-gun")], "max": 2, "label": "Artillery pieces"})
    return a.build(
        "Sir Ralph Hopton's Cornish army of 1643: five hard-fighting Cornish regiments in great pike-and-shot formations, victorious at Stratton and Lansdown and spent at the storm of Bristol.",
        [ROYAL],
        ["Oxford Horse must be led by a Command Rating 8 Cavalry Commander.", STORM_SMALL],
        [COLUMN],
    )


def western():
    hopton_forth = (80, "Hopton and his second, Lord Forth: each a Random Command Rating, 7 on a 1, 8 on 2-5, 9 on a 6", 8)
    a = Army("western-1644", "Royalist Western Army, 1644", "tkwe-", CAVALRY_8, leaders=[LISLE], overall=hopton_forth)
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 8, 1, "4+", 3, ["Gallopers"], 39),
          opts=[up("not-gallopers", "Not Gallopers", 2, HALF, remove=["Gallopers"]), CARBINES(2)])
    a.add("dragoons", dragoons(35), max=1)
    pike_and_shot(a, pike("Hopton's Army Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("Hopton's Army Musketeers", 3, 2, "5+", 3, ["Stubborn"], 32))
    a.add("commanded", musket("Hopton's Army Commanded Shotte", 1, 1, "5+", 2, ["First Fire", "Small"], 17), max=1, standard=(8, 1))
    a.add("oxford-musket", musket("Forth's Oxford Musketeers", 5, 3, "5+", 5, ["Large"], 41), max=2, standard=(-8, None),
          opts=[rule("First Fire", 0, 2), rule("Salvo", 3, 2)])
    guns(a, *OXFORD_GUNS, per_battalia=2)
    return a.build(
        "The army Hopton raised to strike at London in 1644, joined by Lord Forth's Oxford contingent: good foot and reliable horse under two uneasy commanders, beaten at Cheriton.",
        [ROYAL],
        [
            "Hopton (no longer Command Rating 9) and Lord Forth must both be fielded, each with a random Command Rating: the overall commander's points are for the two of them, and either may give orders to any battalia.",
            "Hopton's and Forth's troops can't be in the same battalia. The Oxford Musketeers must be together in one battalia.",
            "Up to half the cavalry may lose Gallopers; those that keep it must all be in the same battalia.",
            "First Fire and Salvo for the Oxford Musketeers come with George Lisle leading them.",
        ],
        [SALVO],
    )


def northern():
    periods = [("1643", "1643", ""), ("1644", "1644", "")]
    a = Army("northern-royalist", "Royalist Northern Army, 1643-1644", "tkno-", CAVALRY_8, famous=[RUPERT], leaders=[KIRTON], periods=periods)
    a.add("cavalry", horse("Cavalry", "Sword", 8, 0, "4+", 3, [], 39), opts=[
        up("pistols", "Pistols", 2, statBonus={"shooting": 1}), rule("Marauder", 5, 2),
        GALLOPERS(limit=HALF, periodOverrides={"1644": {"limit": None}}),
    ])
    a.add("dragoons", dragoons(32, "Matchlock Muskets"))
    pike_and_shot(a, PIKEMEN, MUSKETEERS, each=1, by_period={"1644": 2}, pike_opts={
        "large": (6, None), "small": (-6, None),
        "opts": [rule("Brave", 5, 2, periods=["1644"]), rule("Valiant", 5, 2, periods=["1644"])],
    })
    a.options[[o["id"] for o in a.options].index("large-pike")]["periods"] = ["1643"]
    a.options[[o["id"] for o in a.options].index("small-pike")]["periods"] = ["1644"]
    a.add("commanded", musket("Commanded Shotte", 3, 3, "5+", 4, ["First Fire"], 34), max=1)
    guns(a, *OXFORD_GUNS, per_battalia=2, mortars=1)
    return a.build(
        "The Earl of Newcastle's army, master of the North until the Scots came: numerous foot, the Whitecoats among them, and borderers' horse, destroyed at Marston Moor in 1644.",
        [ROYAL],
        [
            "1643: one musketeer unit per pike block, and up to half the cavalry may be Gallopers. 1644: two musketeer units per pike block, and all the cavalry must be Gallopers.",
            "Gallopers must all be in the same battalia.",
            "1644's upgrade of the cavalry to Hand-to-Hand 8 (+2 points) is left out: the book's cavalry already have 8.",
        ],
        [COLUMN],
    )


def welsh_marches():
    periods = [("byron", "Byron", "1643-1644"), ("rupert", "Rupert", "1644"), ("flying", "Flying Column", "")]
    a = Army("welsh-marches", "Welsh Marches and Anglo-Irish Royalists, 1643-1646", "tkwm-", CAVALRY_8, famous=[RUPERT, BYRON], periods=periods)
    a.add("lifeguard", horse("Lifeguard Troop of Horse", "Sword, Pistol", 6, 1, "4+", 3, ["Heavy Cavalry +1", "Small"], 45, "Heavy Horse"),
          max=1, periods=["rupert"])
    a.add("cavalry", horse("Cavalry", "Sword", 8, 1, "4+", 3, [], 41), opts=[
        CARBINES(3, periodOverrides={"rupert": {"limit": cap(2)}, "flying": {"limit": cap(2)}}),
        rule("Tough Fighters", 1, 1, periods=["byron"]),
        GALLOPERS(periods=["rupert", "flying"]),
    ])
    a.add("dragoons", dragoons(30), opts=[rule("Tough Fighters", 2, periods=["rupert", "flying"])])
    pike_and_shot(a, PIKEMEN, MUSKETEERS, pike_opts={
        "periods": ["byron", "rupert"],
        "opts": [rule("Tough Fighters", 1, periods=["byron"]), up("ruperts-own", "Rupert's own regiment", 3, 1, add=["Valiant"], periods=["rupert"])],
    }, musket_opts={"periods": ["byron", "rupert"], "opts": [rule("First Fire", 1, 2, periods=["byron"])]})
    pike_and_shot(a, pike("Lancashire Levies Pike", 5, "4+", 4, ["Hedgehog", "Freshly Raised"], 30),
                  musket("Lancashire Levies Musketeers", 3, 2, "5+", 4, ["Freshly Raised"], 27), key="levy-", per_label="levied pike block",
                  pike_opts={"periods": ["rupert"], "opts": [TRAINED()]}, musket_opts={"periods": ["rupert"], "opts": [TRAINED()]})
    a.add("commanded", musket("Commanded Shotte and Firelock Companies", 3, 3, "5+", 4, ["First Fire"], 34),
          max={("byron", "rupert"): 2, "flying": 4}, opts=[
              FIRELOCKS(periods=["byron", "rupert"]),
              rule("Tough Fighters", 1, periods=["byron"]),
              up("large", "Large", 8, 1, group="size", size="large", periodOverrides={"flying": {"limit": cap(2)}}, periods=["byron", "flying"]),
              up("mounted", "Mounted", 2, add=["Mounted Musketeers"], statBonus={"handToHand": -1}, periods=["flying"]),
          ])
    storming(a, periods=["byron", "rupert"])
    guns(a, "light-gun", "medium-gun", "heavy-gun", per_battalia=2, periods={"medium-gun": ["byron", "rupert"], "heavy-gun": ["byron", "rupert"]})
    a.caps.append({"unitIds": [a.uid("light-gun")], "max": 2, "periods": ["flying"], "label": "Light Cannon"})
    return a.build(
        "The King's forces on the Welsh Marches, 1643-1646: Byron's veterans shipped home from Ireland, beaten at Nantwich, then Rupert's army raised along the Marches for the relief of Newark and the march to Marston Moor.",
        [ROYAL],
        [
            "Byron: the army that overran Cheshire with the regiments back from Ireland. Rupert: his army of 1644, with new Lancashire levies, and all its cavalry Gallopers. Flying Column: Rupert's raids of horse, dragoons and mounted musketeers, with no pike or musketeer units, and at most two light guns.",
            "A Storming Party is one in the army, Byron and Rupert only.",
        ],
        [MOUNTED],
    )


# ─── The Parliamentarians ──────────────────────────────────────────────────────────────────────────

STORM_4 = 4


def essex():
    periods = [("early", "Early", "1642-1643"), ("late", "Late", "1644")]
    a = Army("essex", "Army of the Earl of Essex, 1642-1644", "tkes-", CAVALRY_8, famous=[SKIPPON], generals=[ESSEX], periods=periods)
    a.add("cuirassiers", CUIRASSIERS, max={"early": 1})
    a.add("lifeguard", horse("The Earl's Lifeguard", "Sword, Pistol", 8, 1, "3+", 4, ["Caracole", "Small", "Elite 4+", "Heavy Cavalry +1"], 45,
                             "Heavy Horse"), max=1)
    a.add("horse", horse("Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Caracole"], 41), opts=[CARBINES(HALF)])
    a.add("dragoons", dragoons())
    pike_and_shot(a, PIKEMEN, MUSKETEERS, by_period={"late": 3}, pike_opts={"opts": [
        up("large", "Large", 6, 3, group="size", size="large", periods=["early"]),
    ]})
    pike_and_shot(a, pike("Trained Band Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("Trained Band Musketeers", 3, 2, "5+", 3, [], 27),
                  key="tb-", per_label="trained band pike block", pike_opts={"max": 3, "large": (6, None)}, musket_opts={"large": (8, 2)})
    a.add("halberdiers", ("Guard of Halberdiers", FOOT, "Foot Battle Line", "Halberd", 4, None, "4+", 3,
                          ["Double-handed Infantry Arms", "Small"], 28), max=1)
    a.add("commanded", COMMANDED, max=3, large=(8, 1), opts=[FIRELOCKS(1)])
    storming(a, STORM_4)
    guns(a, *OXFORD_GUNS, per_battalia=3, mortars=1)
    return a.build(
        "Parliament's principal army under the Earl of Essex, 1642-1644: well armed from the Tower and Hull, its foot at Edgehill and Newbury backed by the London Trained Bands, until the disaster at Lostwithiel.",
        [PARLIAMENT],
        [
            "Early: up to two musketeer units per pike block, and one unit of Cuirassiers. Late: up to three per pike block.",
            "The Trained Bands must all be in one battalia.",
            "The Earl's Lifeguard and his Guard of Halberdiers come only with the Earl of Essex.",
        ],
    )


def waller():
    periods = [("1643", "1643", ""), ("1644", "1644", "")]
    a = Army("waller", "Armies of Sir William Waller, 1643-1644", "tkwa-", CAVALRY_8, famous=[HASELRIG], generals=[WALLER], periods=periods)
    a.add("cuirassiers", CUIRASSIERS, max={"1643": 1})
    a.add("horse", horse("Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Caracole"], 41),
          opts=[CARBINES(3), rule("Tough Fighters", 2, 3, periods=["1644"])])
    a.add("dragoons", dragoons())
    pike_and_shot(a, PIKEMEN, MUSKETEERS, by_period={"1644": 3}, musket_opts={"opts": [rule("Reliable", 4, 3)]})
    pike_and_shot(a, pike("Trained Band Pikemen", 6, "4+", 4, ["Hedgehog", "Home, home!"], 31),
                  musket("Trained Band Musketeers", 3, 2, "5+", 3, ["Home, home!"], 24), key="tb-", per_label="trained band pike block",
                  pike_opts={"max": 2, "large": (6, None), "periods": ["1644"]}, musket_opts={"large": (8, 2), "periods": ["1644"]})
    a.add("commanded", musket("Commanded Shot and Garrison Musketeers", 3, 3, "4+", 3, ["First Fire"], 34), max=3, large=(8, 1), opts=[FIRELOCKS(1)])
    storming(a, STORM_4)
    guns(a, *OXFORD_GUNS, per_battalia=1, mortars=1)
    return a.build(
        "'William the Conqueror's armies, 1643-1644: the Bristol army of Lansdown and Roundway Down, then the Southern Association's horse and the London Trained Bands, victors at Cheriton.",
        [PARLIAMENT],
        [
            "1643: up to two musketeer units per pike block, and one unit of Cuirassiers. 1644: two pike blocks may have three musketeer units each, the rest two: the builder allows three a block.",
            "The Trained Bands must all be in one battalia.",
        ],
        [HOME_HOME],
    )


def fairfax():
    a = Army("fairfax-northern", "Fairfax's Northern Army, 1642-1644", "tkfn-", CAVALRY_8, generals=[FAIRFAX_8])
    a.add("horse", horse("Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Caracole"], 41))
    a.add("dragoons", dragoons())
    pike_and_shot(a)
    a.add("commanded", musket("Commanded Musketeers and Yorkshire Garrison", 3, 3, "4+", 3, ["First Fire"], 34))
    a.add("cudgellers", warband("Cudgellers", "Mixed", 2, 1, "6+", 2, ["Rabble", "Militia"], 7), large=(8, None))
    guns(a, "light-gun", "medium-gun", per_battalia=1)
    return a.build(
        "Lord Fairfax and his son Sir Thomas's army in Yorkshire, 1642-1644: chased out by Newcastle, then victors at Nantwich and on the left at Marston Moor, with clubmen and cudgellers behind the regulars.",
        [PARLIAMENT],
    )


IRONSIDES = horse("Ironsides and Veteran Cavalry", "Sword, Pistol", 8, 1, "3+", 4, ["Elite 4+", "Stubborn"], 60)


def eastern_association():
    a = Army("eastern-association", "Army of the Eastern Association, 1643-1645", "tkea-", CAVALRY_8, famous=[CROMWELL])
    a.add("ironsides", IRONSIDES, max=3, large=(8, 1), opts=[rule("Fanatics", 5, 1), CARBINES()])
    a.add("horse", horse("Association Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Caracole"], 41), large=(8, 1), opts=[CARBINES()])
    a.add("dragoons", dragoons(), large=(8, 1))
    pike_and_shot(a, pike_opts={"large": (6, 3), "opts": [rule("Tough Fighters", 1, 3)]}, musket_opts={"opts": [rule("First Fire", 1, 2)]})
    pike_and_shot(a, pike("Trained Band Pikemen", 6, "4+", 4, ["Hedgehog", "Home, home!"], 27),
                  musket("Trained Band Musketeers", 3, 2, "5+", 3, ["Home, home!"], 24), key="tb-", per_label="trained band pike block")
    a.add("commanded", COMMANDED, max=2, large=(8, 2), opts=[FIRELOCKS()])
    storming(a, STORM_4, n=2)
    guns(a, "light-gun", "medium-gun", "heavy-gun", per_battalia=2)
    a.caps.append({"unitIds": [a.uid("heavy-gun")], "max": 1, "label": "Heavy Cannon"})
    return a.build(
        "The Eastern Association's army, 1643-1645: Manchester's well-supplied East Anglians and Cromwell's Ironsides, who broke the Royalist horse at Marston Moor.",
        [PARLIAMENT],
        [
            "The Ironsides must all be in one battalia, led by Cromwell if he's fielded; with him one unit of them may be Large, as his double regiment.",
            "One unit of Association Horse may be Large, as the Earl of Manchester's double regiment.",
        ],
        [HOME_HOME],
    )


def clubmen():
    overall = (35, "Random Command Rating: 6 on a 1, 7 on 2-5, 8 on a 6", 7)
    commanders = [("Infantry/Artillery Commander, Command Rating 7", 7, 35), CAVALRY_8, ("'Allied' Commander, Command Rating 9", 9, 60)]
    a = Army("clubmen", "Clubmen Army, 1645", "tkcl-", generals=[DINELEY], overall=overall, commanders=commanders)
    a.add("allied-horse", horse("'Allied' Horse", "Sword, Pistol", 8, 1, "4+", 3, [], 41), max=2, opts=[rule("Stubborn", 5)])
    a.add("clubman-horse", horse("'Clubman' Horse", "Sword, Pistol", 7, 1, "5+", 3, [], 28), max=2)
    a.add("allied-dragoons", dragoons(name="'Allied' Dragoons"), max=1)
    clubmen = a.add("clubmen", warband("Clubmen", "Pike", 2, 1, "6+", 2, ["Rabble", "Militia"], 7))
    pike_and_shot(a, pike("Pikemen", 5, "5+", 2, ["Hedgehog", "Freshly Raised"], 18), musket("Musketeers", 2, 1, "5+", 2, ["Small", "Freshly Raised"], 17),
                  each=1, pike_opts={"max": 2, "opts": [rule("Tough Fighters", 1, 1)]}, musket_opts={"standard": (1, None)})
    pike_and_shot(a, pike("'Allied' Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("'Allied' Musketeers", 3, 2, "5+", 3, [], 27), key="allied-",
                  per_label="'Allied' pike block", pike_opts={"max": 1, "opts": [rule("Reliable", 4)]}, musket_opts={"opts": [rule("Reliable", 4)]})
    a.add("allied-commanded", musket("'Allied' Commanded Shot", 3, 3, "4+", 3, ["First Fire"], 34), max=1, large=(8, 1),
          opts=[FIRELOCKS(), rule("Reliable", 4)])
    guns(a, "light-gun")
    a.caps.append({"unitIds": [a.uid("light-gun")], "max": 1, "label": "Light Cannon"})
    return a.build(
        "A great gathering of Clubmen, 1645: countrymen of every opinion banded together against the soldiers of both sides, with 'Allied' Parliamentarian regiments in support.",
        [ENGLAND],
        [
            "Clubmen must outnumber the army's other Foot units.",
            "'Allied' units stand for Parliamentarian troops working with the Clubmen; the 'Allied' Musketeers must be in the same battalia as the 'Allied' Pikemen.",
            "A Clubmen unit's shooting of 1 is thrown stones and the odd firearm.",
        ],
    )


def new_model():
    periods = [("early", "Early", "1645"), ("late", "Late", "1645-1651")]
    a = Army("new-model-army", "New Model Army, 1645-1651", "tknm-", CAVALRY_8, famous=[CROMWELL], generals=[FAIRFAX_9], leaders=[SKIPPON_NM, OKEY],
             periods=periods)
    a.add("ironsides", IRONSIDES, max=4, large=(8, 1), opts=[CARBINES()])
    a.add("horse", horse("Association and New Model Horse", "Sword, Pistol", 8, 1, "4+", 3, [], 41))
    a.add("dragoons", dragoons(), large=(8, 1))
    pike_and_shot(a, pike("Veteran Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("Veteran Musketeers", 3, 2, "5+", 3, ["First Fire"], 28),
                  by_period={"late": 3}, per_label="veteran pike block",
                  pike_opts={"max": {"early": 2}, "opts": [rule("Stubborn", 5, periods=["early"]), rule("Reliable", 4, periods=["late"])]},
                  musket_opts={"opts": [
                      rule("Reliable", 4),
                      FIRELOCKS(2, periodOverrides={"late": {"limit": cap(3)}}),
                      up("large", "Large", 8, 2, group="size", size="large", periodOverrides={"late": {"limit": cap(3)}}),
                  ]})
    storming(a, STORM_4, n=2)
    pike_and_shot(a, pike("Newly Raised and Militia Pikemen", 6, "5+", 4, ["Freshly Raised"], 27),
                  musket("Newly Raised and Militia Musketeers", 3, 2, "5+", 3, ["Freshly Raised"], 24), key="new-", per_label="newly raised pike block",
                  pike_opts={"opts": [TRAINED()]}, musket_opts={"opts": [TRAINED(), rule("First Fire", 1)]})
    a.add("commanded", COMMANDED, max=3, large=(8, 2), opts=[FIRELOCKS()])
    guns(a, *OXFORD_GUNS, per_battalia=3, mortars=1)
    return a.build(
        "Parliament's New Model Army, 1645-1651: Fairfax's and Cromwell's veteran horse and firepower-heavy foot, from Naseby and Langport to Preston, Dunbar and Worcester.",
        [COMMONWEALTH, PARLIAMENT],
        [
            "Early: up to two Veteran Pikemen units, two Veteran Musketeers per pike block. Late: any number of pikemen, three musketeers per pike block.",
            "The Ironsides must all be in one battalia, led by Cromwell if he's fielded; with him one unit of them may be Large, as his double regiment.",
            "One standard-size unit of dragoons may be a storming party, at the storming party's upgrade costs.",
        ],
    )


# ─── The Scots ─────────────────────────────────────────────────────────────────────────────────────


def covenanter():
    periods = [("england", "England", "1644-1647"), ("engager", "Engager", "1648-1651"), ("home", "Home Front", "1644-1646")]
    leven = (*LEVEN, {"periods": ["england", "engager"]})
    a = Army("scots-covenanter", "Scots Covenanter, 1642-1651", "tksc-", generals=[leven], periods=periods)
    lancers = a.add("lancers", horse("Scots Lancers", "Lance, Sword, Pistol", 6, 1, "5+", 3, ["Lance"], 38), periods=["england", "engager"])
    cavalry = a.add("cavalry", horse("Cavalry", "Sword, Pistol", 7, 1, "5+", 3, ["Caracole"], 35), opts=[
        rule("First Fire", 1), CARBINES(2, periods=["england", "engager"]), RAW(HALF, periods=["home"]),
    ])
    a.caps.append({"unitIds": [lancers], "share": {"of": [lancers, cavalry], "fraction": 0.5}, "periods": ["england"], "label": "Scots Lancers"})
    a.add("dragoons", dragoons(arm="Matchlock Muskets", special=("Fire & Evade", "Marauder")), max=1, small=(-8, None))
    a.add("reivers", horse("Reivers and Mossers", "Sword, Pistol", 4, 1, "5+", 3, ["Fire & Evade", "Marauder"], 32, "Light Skirmisher Horse"),
          periods=["engager"], opts=[CARBINES()])
    a.add("pike", pike("Covenanter Pikemen", 6, "4+", 4, ["Hedgehog"], 34), opts=[
        rule("Reliable", 4, HALF, periods=["england"]), RAW(HALF, periods=["engager", "home"]),
        up("halberds", "Halberds", 2, 1, add=["Double-handed Infantry Arm"], remove=["Hedgehog"], periods=["engager", "home"]),
    ])
    a.add("musket", musket("Covenanter Musketeers", 1, 1, "5+", 2, ["Small"], 19), standard=(8, None),
          opts=[rule("Reliable", 4, HALF, periods=["england"])])
    a.add("commanded", COMMANDED, max=1, large=(8, 1))
    storming(a, STORM_4, opts=[rule("Bad War", 0, periods=["england", "home"])])
    a.add("highlanders", warband("Highlanders", "Mixed", 6, 1, "6+", 3, ["Militia", "Clansmen", "Swordsmen"], 24), periods=["engager", "home"],
          opts=[rule("Bad War", 0, periods=["home"])])
    guns(a, *OXFORD_GUNS, per_battalia=3)
    a.caps.append({"unitIds": [a.uid("siege")], "max": 2, "periods": ["england", "engager"], "label": "Siege Artillery"})
    a.caps.append({"unitIds": [a.uid("siege")], "max": 1, "periods": ["home"], "label": "Siege Artillery"})
    a.caps.append({"unitIds": [a.uid("light-gun")], "max": 2, "periods": ["home"], "label": "Light Cannon"})
    return a.build(
        "The Army of the Covenant, 1642-1651: Leven's Scots in Ulster and England, at Marston Moor and Newark, the Engagers who marched for the King to Preston, and the forces at home against Montrose.",
        [COVENANTER],
        [
            "England: the army that fought for Parliament in England and in Ireland. Engager: the later armies that invaded for the Stuarts. Home Front: the troops fighting Montrose and the Royalist rebels.",
            "England: up to half the Scots horse may be Lancers. Engager: all of them may be. Home Front: no Lancers, half the cavalry must be Freshly Raised, and every unit of dragoons must be Small.",
            "Engager and Home Front: half the pike blocks must be Freshly Raised. A unit with halberds is a battle line, not a pike block.",
            "A Highlander's shooting of 1 is thrown weapons and the front rank of Highland gentlemen's firearms.",
        ],
        [SALVO],
    )


GORDON_HORSE = horse("Gordon Horse", "Sword, Pistol", 8, 1, "4+", 3, ["Gallopers"], 39)
SCOTS_CAVALRY = horse("Cavalry", "Sword, Pistol", 7, 1, "5+", 3, ["Caracole"], 35)
SCOTS_PIKE = pike("Scottish Pikemen", 6, "5+", 4, ["Hedgehog"], 30)
SCOTS_MUSKET = musket("Scottish Musketeers", 3, 2, "5+", 3, [], 27)
IRISH_PIKE = (
    "Irish Brigade Pikemen", FOOT, "Foot Pike Block", "Pike, Assorted Melee Weapons", 7, None, "4+", 4, ["Hedgehog", "Stubborn", "Elite 4+"], 46,
)
IRISH_MUSKET = musket("Irish Brigade Musketeers", 4, 2, "4+", 3, ["Stubborn", "Elite 4+"], 43)
IRISH_COMMANDED = musket("Irish Commanded Musket", 3, 3, "4+", 3, ["First Fire"], 38)
CLANSMEN = warband("Highland Clansmen", "Mixed", 7, 1, "5+", 3, ["Eager", "Clansmen", "Swordsmen"], 34)
STRATHBOGIE = lambda n: up("strathbogie", "Strathbogie Regiment", 4, n, add=["Reliable"])
IRISH_SALVO = [up("salvo", "Salvo", 3, group="salvo", add=["Salvo"]), up("salvo-once", "Salvo once a game", 2, group="salvo", add=["Salvo (once)"])]
MONTROSE_NOTES = [
    "The Irish Brigade's pike units must all be in one battalia; its musketeers may fight in other battalias, in support of the horse.",
    "A Highlander's shooting of 1 is thrown weapons and the front rank of Highland gentlemen's firearms.",
    "MacColla's Bodyguard comes only with Alasdair MacColla, and is paid for in his points.",
]


def bodyguard(a):
    a.add("bodyguard", musket("MacColla's Bodyguard", 5, 1, "3+", 2, ["Small", "Stubborn", "Swordsmen", "Elite 4+", "Valiant"], 0), max=1)
    a.units[-1]["armament"] = "Matchlock Muskets, Assorted Melee Weapons"


def montrose_1644():
    a = Army("montrose-1644", "Scots Royalist Army of Montrose, 1644", "tkm4-", generals=[MONTROSE], leaders=[MACCOLLA])
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 5, 1, "5+", 2, ["Small", "Caracole"], 27), max=2, standard=(6, None))
    pike_and_shot(a, SCOTS_PIKE, SCOTS_MUSKET, pike_opts={"max": 2, "small": (-6, None)}, musket_opts={"small": (-6, None)}, per_label="Scottish pike block")
    pike_and_shot(a, IRISH_PIKE, IRISH_MUSKET, key="irish-", per_label="Irish pike block",
                  pike_opts={"max": 3, "small": (-6, None)}, musket_opts={"small": (-8, None), "opts": IRISH_SALVO})
    a.add("irish-commanded", IRISH_COMMANDED, max=1)
    a.add("clansmen", CLANSMEN)
    bodyguard(a)
    guns(a, "light-gun", mortars=None)
    a.caps.append({"unitIds": [a.uid("light-gun")], "max": 1, "label": "Light Cannon"})
    return a.build(
        "Montrose's year of miracles begins, 1644: MacColla's Irish Brigade and the Highland clans, with hardly any horse, victors at Tippermuir and Aberdeen.",
        [SCOTS_ROYAL],
        MONTROSE_NOTES,
        [SALVO],
    )


def montrose_1645():
    a = Army("montrose-1645", "Scots Royalist Army of Montrose, 1645", "tkm5-", generals=[MONTROSE], leaders=[LEWIS_GORDON, MACCOLLA])
    a.add("gordon-horse", GORDON_HORSE, max=2)
    a.add("cavalry", SCOTS_CAVALRY, max=2)
    a.add("lowland-horse", horse("Lowland Recruits", "Sword", 4, None, "6+", 2, ["Militia"], 16), opts=[up("lances", "Lances", 5, add=["Lance"])])
    a.add("mounted-irish", ("Mounted Irish Musketeers", HORSE, SKIRMISH, "Matchlock Muskets", 3, 2, "5+", 3, ["Marauder"], 28), max=1)
    pike_and_shot(a, SCOTS_PIKE, SCOTS_MUSKET, per_label="Scottish pike block", pike_opts={"opts": [STRATHBOGIE(1)]}, musket_opts={"opts": [STRATHBOGIE(2)]})
    pike_and_shot(a, IRISH_PIKE, IRISH_MUSKET, key="irish-", per_label="Irish pike block",
                  pike_opts={"max": 2, "small": (-6, None)}, musket_opts={"small": (-8, None), "opts": IRISH_SALVO})
    a.add("irish-commanded", IRISH_COMMANDED, max=1)
    a.add("clansmen", CLANSMEN)
    bodyguard(a)
    guns(a, "light-gun")
    a.caps.append({"unitIds": [a.uid("light-gun")], "max": 2, "label": "Light Cannon"})
    return a.build(
        "Montrose's army of 1645, now with the Gordons' horse: Inverlochy, Auldearn, Alford and Kilsyth, before the end at Philiphaugh.",
        [SCOTS_ROYAL],
        ["Gordon Horse must all be in one battalia, and Lowland Recruits can't be fielded with them.", *MONTROSE_NOTES],
        [SALVO],
    )


def montrose_traditional():
    a = Army("montrose-traditional", "'Traditional' Montrose Army, 1644-1646", "tkmt-", generals=[MONTROSE], leaders=[LEWIS_GORDON, MACCOLLA])
    a.add("gordon-horse", GORDON_HORSE, max=2, opts=[up("lances", "Lances", 5, 1, add=["Lance"])])
    a.add("cavalry", SCOTS_CAVALRY, max=2)
    pike_and_shot(a, SCOTS_PIKE, SCOTS_MUSKET, each=1, per_label="Scottish pike block",
                  pike_opts={"opts": [STRATHBOGIE(1)]}, musket_opts={"opts": [STRATHBOGIE(2)]})
    fierce = [rule("Ferocious Charge", 3), rule("Fanatics", 5)]
    a.add("irish-pike", IRISH_PIKE, max=3, small=(-6, None), opts=fierce)
    a.add("irish-musket", musket("Irish Brigade Musketeers", 4, 2, "4+", 3, ["Stubborn", "Elite 4+", "Swordsmen"], 47), max=6, small=(-8, None), opts=fierce)
    a.add("irish-commanded", IRISH_COMMANDED)
    storming(a, arm="Muskets, Assorted Assault Weapons", elite=False)
    a.add("highlanders", warband("Highlanders", "Mixed", 7, 1, "5+", 3, ["Ferocious Charge", "Eager", "Clansmen", "Swordsmen"], 38))
    a.add("archers", ("Highlander Archers", FOOT, "Foot Battle Line", "Longbow, Sword", 4, 2, "5+", 3, [], 28))
    bodyguard(a)
    guns(a, *OXFORD_GUNS, mortars=1)
    a.caps.append({"unitIds": [a.uid(k) for k in OXFORD_GUNS], "max": 2, "label": "Artillery pieces"})
    return a.build(
        "Montrose's army as legend has it, for the romantics: Gaelic heroes, swashbuckling Irish musketeers and Highland bowmen, with the Gordon lancers.",
        [SCOTS_ROYAL],
        [
            "The Irish Brigade's pike units must all be in one battalia; its musketeers may fight in other battalias, and without the pike.",
            "MacColla's Bodyguard comes only with Alasdair MacColla, and is paid for in his points.",
            "The Storming Party stands for Huntly's storm of Aberdeen in 1646.",
        ],
    )


# ─── The Irish ─────────────────────────────────────────────────────────────────────────────────────


def irish_confederate():
    a = Army("irish-confederate", "Irish Confederate, 1642-1652", "tkic-", generals=[ONEILL, PRESTON], leaders=[MACCOLLA_REDSHANKS])
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 8, 1, "4+", 3, ["Rabble"], 36), max=4, opts=[
        up("lances", "Lances", 5, add=["Lance"]), up("trained", "Well trained and officered", 5, remove=["Rabble"]), rule("Reliable", 4, 1),
    ])
    a.add("dragoons", dragoons(arm="Matchlock Muskets"), max=1)
    pike_id = a.add("pike", ("Confederate Pikemen", FOOT, *PIKE, 8, None, "4+", 5, ["Hedgehog", "Large"], 40),
                 opts=[RAW(HALF), rule("Reliable", 4, HALF), rule("Tough Fighters", 1)])
    a.add("musket", musket("Confederate Musketeers", 1, 1, "5+", 2, ["Small"], 19), opts=[
        RAW(HALF), up("standard", "Standard size", 8, group="size", size="standard"),
        up("large", "Large", 16, {"per": {"unitIds": [pike_id], "ratio": 1}, "armyWide": True}, group="size", size="large"),
        rule("Reliable", 4, 4), rule("Tough Fighters", 1),
    ])
    a.per(["musket"], ["pike"], 2, "pike block", "Confederate Musketeers")
    a.add("commanded", musket("Commanded Musketeers", 3, 3, "4+", 3, ["First Fire"], 34), max=1, large=(8, 1))
    a.add("tories", TORIES, max=2, standard=(8, None))
    a.add("redshanks", warband("Redshanks", "Musket, Sword, Shield", 7, 1, "5+", 3, ["Ferocious Charge", "Swordsmen"], 39), max=1,
          opts=[up("morale-4", "Morale 4+ (with MacColla)", 1, statBonus={"morale": -1})])
    storming(a, arm="Muskets, Assorted Assault Weapons", elite=False)
    a.caps[-1]["label"] = "Storming Party (with Thomas Preston)"
    bodyguard(a)
    guns(a, "light-gun", "medium-gun")
    a.caps.append({"unitIds": [a.uid("light-gun"), a.uid("medium-gun")], "max": 2, "label": "Artillery pieces"})
    return a.build(
        "The Confederate Catholics of Ireland, 1642-1652: Owen Roe O'Neill's Ulster army and Preston's Leinstermen, with great pike blocks and expert shots, victors over the Scots at Benburb.",
        [IRELAND],
        [
            "Only Reliable units may be Tough Fighters. Each Confederate Musketeers unit made Large (+8 points on top of standard size) needs a pike block of its own.",
            "The Storming Party comes only with Thomas Preston; MacColla's Bodyguard only with Alasdair MacColla, paid for in his points.",
        ],
    )


def anglo_scots():
    a = Army("anglo-scots", "Anglo-Scots Army in Ireland, 1642-1649", "tkas-", generals=[MONRO, JONES])
    a.add("lancers", horse("Lancers", "Lance, Sword, Pistol", 6, 1, "5+", 3, ["Lance"], 38), max=1)
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 7, 1, "5+", 3, ["Caracole"], 35), max=4, opts=[CARBINES(2)])
    a.add("dragoons", dragoons(35, special=("Fire & Evade", "Marauder"), name="Dragoon"), max=1)
    scots = [up("scots", "Scots", 0, add=["Bad War", "Untested"])]
    pike_and_shot(a, pike("British and New Scots Pikemen", 6, "4+", 4, ["Hedgehog"], 34), musket("British and New Scots Musketeers", 1, 1, "5+", 2, ["Small"], 19),
                  pike_opts={"opts": scots}, musket_opts={"opts": scots})
    a.add("commanded", COMMANDED, max=1, large=(8, 1))
    storming(a, elite=False)
    guns(a, "light-gun", "medium-gun", "siege")
    a.caps.append({"unitIds": [a.uid(k) for k in ("light-gun", "medium-gun", "siege")], "max": 3, "label": "Artillery pieces"})
    return a.build(
        "The Protestant armies in Ireland, 1642-1649: Munro's Scots sent to Ulster after the rising, the English under Ormond and Michael Jones, and the settlers of the Laggan.",
        [COVENANTER, PARLIAMENT],
        ["A Scottish unit must be Bad War and Untested: the Scots upgrade, at no cost."],
    )


def ormond():
    a = Army("ormond", "Ormond's Irish Royalist Alliance, 1649-1650", "tkor-", famous=[VAUGHAN])
    a.add("cavalry", horse("Cavalry", "Sword, Pistol", 8, 1, "4+", 3, [], 41),
          opts=[up("lances", "Lances", 5, 2, add=["Lance"]), up("vaughan", "Tough Fighters (with Vaughan)", 0, 1, add=["Tough Fighters"])])
    a.add("dragoons", dragoons(name="Dragoon"), max=1)
    pike_and_shot(a, pike("Pikemen", 6, "4+", 4, ["Hedgehog"], 36), musket("Musketeers", 3, 2, "4+", 3, [], 27),
                  pike_opts={"large": (6, None), "opts": [rule("Tough Fighters", 1, 3)]}, musket_opts={"opts": [rule("Tough Fighters", 1, 2)]})
    a.add("commanded", musket("Commanded Musketeers", 3, 3, "4+", 3, ["First Fire"], 34), max=1, large=(8, 1))
    a.add("tories", TORIES, max=2, standard=(8, None))
    storming(a)
    guns(a, "light-gun", "medium-gun", per_battalia=2)
    return a.build(
        "Ormond's alliance of 1649: Confederates, Munster Protestants, Ulster Scots and Royalists joined against the English Parliament, until Cromwell landed at Dublin.",
        [ROYAL, IRELAND],
        ["The book gives the Pikemen Stamina \"4+\", which looks like a misprint: the builder uses 4."],
    )


LISTS = [
    covenanter_1639, scots_royalist_1639, english_1639,
    early_royalist, early_oxford, late_oxford, cornish, western, northern, welsh_marches,
    essex, waller, fairfax, eastern_association, clubmen, new_model,
    covenanter, montrose_1644, montrose_1645, montrose_traditional,
    irish_confederate, anglo_scots, ormond,
]

SUPPLEMENT_JSON = {
    "id": "to-kill-a-king",
    "ruleset": "pike-and-shotte",
    "name": "To Kill a King",
    "blurb": "Pike & Shotte supplement covering the British Civil Wars, 1639-1651: King and Parliament, the Scots and the Irish, from the Bishops' Wars to Worcester.",
    "year": 1639,
    "link": {"label": "To Kill a King at Warlord Games", "url": "https://store.warlordgames.com/products/to-kill-a-king-english-civil-war-supplement"},
}


# The headings the book's lists are shown under
GROUPS = {
    "The Bishops' Wars, 1639-1641": ["scots-covenanter-1639", "scots-royalist-1639", "english-1639"],
    "The King's armies": ["early-royalist", "early-oxford", "late-oxford", "cornish-1643", "western-1644", "northern-royalist", "welsh-marches"],
    "Parliament's armies": ["essex", "waller", "fairfax-northern", "eastern-association", "new-model-army"],
    "The Scots": ["scots-covenanter", "montrose-1644", "montrose-1645", "montrose-traditional"],
    "Ireland": ["irish-confederate", "anglo-scots", "ormond"],
    "Neither side": ["clubmen"],
}


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    for make in LISTS:
        nation = grouped(make(), GROUPS)
        write(OUT / f"{nation['id']}.json", nation)
