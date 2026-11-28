"""Glory Hallelujah!'s famous units and formations (pp. 102-111) and famous commanders (pp. 66-72), for
glory_hallelujah.py to add to its lists.

Each formation is a brigade type of its own, offered in the years the book gives for it (in every year
where it gives none). Each famous general is a choice of Staff Rating on the general who may be him: the
Commanding General, a Brigade General, or a cavalry brigade's general.
"""

ALL = ["1861", "1862", "1863", "1864", "1865"]

# Option kinds, as the formations' special rules boxes give them: id -> (label, rules gained, H2H change)
KINDS = {
    "brave": ("Brave", ["Brave"], 0),
    "elite6": ("Elite 6", ["Elite 6"], 0),
    "elite5": ("Elite 5+", ["Elite 5+"], 0),
    "elite4": ("Elite 4+", ["Elite 4+"], 0),
    "tough": ("Tough Fighters", ["Tough Fighters"], 0),
    "stubborn": ("Stubborn", ["Stubborn"], 0),
    "rebel": ("Rebel Yell", ["Rebel Yell"], 0),
    "wavering": ("Wavering", ["Wavering"], 0),
    "unreliable": ("Unreliable", ["Unreliable"], 0),
    "elephant": ("Seen the Elephant", ["Seen the Elephant"], 0),
    "untested1": ("Untested, +1", ["Untested (+1 to the roll)"], 0),
    "untested2": ("Untested, +2", ["Untested (+2 to the roll)"], 0),
    "multi7": ("Sabre and revolver (Hand-to-Hand 7)", [], 1),
    "multi8": ("Sabre and revolver (Hand-to-Hand 8)", [], 2),
    "breech": ("Breech-loading rifles", ["Breech-loading: may re-roll 1 shooting die, but must test for ammunition"], 0),
}
# Options that can't be taken together on one unit
GROUPS = {"elite6": "elite", "elite5": "elite", "elite4": "elite", "untested1": "untested", "untested2": "untested",
          "multi7": "weapons", "multi8": "weapons"}

IMMUNE = "Immune to Rebel Yell"

# Units: key -> (name, category, armament, H2H, shooting, morale, stamina, cost, special)
# Options: (kind, cost, applies to: "all" | "infantry" | "cavalry" | [keys], share of those or None)
# One per regiment ("one"), the book's "up to two" ("two": only clashing ones are kept apart), or "two-or" where
# Rebel Yell and Tough Fighters are one choice

FAMOUS = {
    "union-east": [
        dict(
            id="iron-brigade", name="The Iron Brigade", periods=["1862", "1863"], max=1,
            units={
                "inf": ("Iron Brigade Infantry", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 43, [IMMUNE]),
                "bty": ("Battery B, 4th US Artillery", "Artillery", "12 pdr Smoothbore (6 guns)", "1", "5-3-1", "4+", "2", 37,
                        ["Six-gun battery", IMMUNE]),
            },
            slots=[("Infantry Regiments", ["inf"], 2, 5), ("Battery B, 4th US Artillery", ["bty"], 0, 1)],
            per_regiment="one",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("elite5", 4, "all", None),
                     ("elite4", 6, "all", None), ("tough", 1, "infantry", None), ("stubborn", 5, "infantry", None)],
            note="1st Brigade, 1st Division, I Corps: the Black Hats in their prime, from 1862 to Gettysburg, with the battery that often fought alongside them.",
        ),
        dict(
            id="irish-brigade", name="The Irish Brigade", max=1,
            units={
                "sb": ("Irish Brigade Infantry, Smoothbore", "Infantry", "Smoothbore Musket", "6", "3", "3+", "4", 45,
                       ["Pour It On (four shooting dice in closing fire and at short range)", "Fág an Bealach! (ignores For God's sake, come on! tests)", IMMUNE]),
                "rm": ("Irish Brigade Infantry, Rifled", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 47,
                       ["Fág an Bealach! (ignores For God's sake, come on! tests)", IMMUNE]),
            },
            slots=[("Infantry Regiments", ["sb", "rm"], 2, 5, {"sb": 4, "rm": 1})],
            per_regiment="one",
            options=[("brave", 5, "all", None), ("elite5", 2, "all", None), ("elite4", 4, "all", None),
                     ("tough", 1, "infantry", None), ("stubborn", 5, "infantry", None)],
            note="2nd Brigade, 1st Division, II Corps, which assaulted Marye's Heights at Fredericksburg and held the line against Pickett's Charge.",
        ),
        dict(
            id="union-regulars", name="Union Regulars", max=1,
            units={"inf": ("US Regulars", "Infantry", "Rifled Musket", "6", "3", "4+", "3", 39, [])},
            slots=[("Regular Infantry Regiments", ["inf"], 2, 5)],
            per_regiment="one",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("elite5", 4, "all", None),
                     ("tough", 1, "infantry", None), ("stubborn", 5, "infantry", None),
                     ("breech", 3, "infantry", 2, ["1863", "1864", "1865"])],
            note="2nd Brigade, 2nd Division, V Corps. From 1863, two of its regiments must have breech-loading rifles (+3 points each), which the builder doesn't insist on.",
        ),
        dict(
            id="wolverines", name="Custer's Wolverines", periods=["1863", "1864", "1865"], max=1, commander="cavalry",
            units={
                "blc": ("Michigan Cavalry, Breech-loading Carbine", "Cavalry", "Breech-loading Carbine", "6", "3", "4+", "3", 45,
                        ["Breech-loading: may re-roll 1 shooting die, but must test for ammunition", IMMUNE]),
                "rep": ("Michigan Cavalry, Repeating Rifle", "Cavalry", "Repeating Rifle", "6", "3", "4+", "3", 51,
                        ["Repeating: may re-roll up to 2 shooting dice, but must test for ammunition", IMMUNE]),
            },
            slots=[("Michigan Cavalry Regiments", ["blc", "rep"], 2, 4, {"blc": 4, "rep": 2})],
            per_regiment="one",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("multi7", 2, "cavalry", None)],
            note="The 1st, 5th, 6th and 7th Michigan Cavalry, so no more than four regiments.",
        ),
        dict(
            id="xi-corps", name='XI Corps Brigade ("The Flying Dutchmen")', periods=["1863"], max=6,
            units={
                "s2": ("XI Corps Infantry (Stamina 2)", "Infantry", "Rifled Musket", "6", "3", "4+", "2", 35, []),
                "s3": ("XI Corps Infantry (Stamina 3)", "Infantry", "Rifled Musket", "6", "3", "4+", "3", 39, []),
            },
            slots=[("Infantry Regiments", ["s2", "s3"], 4, 5, None, {"s3": 3})],
            per_regiment="one",
            options=[("wavering", -4, "all", None), ("unreliable", -3, "all", None), ("elephant", -2, "all", None)],
            note="Three divisions of two brigades, each of four or five regiments, with no more than three Stamina 3 regiments across the corps. Its artillery, a brigade of five batteries, comes from the main 1863 list.",
        ),
    ],
    "confederate-east": [
        dict(
            id="stonewall-brigade", name="The Stonewall Brigade", periods=["1861", "1862", "1863"], max=1,
            commander="stonewall",
            units={
                "sb": ("Stonewall Brigade Infantry, Smoothbore", "Infantry", "Smoothbore Musket", "6", "3", "3+", "4", 44, []),
                "rm": ("Stonewall Brigade Infantry, Rifled", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 47, []),
                "bty": ("Rockbridge Artillery", "Artillery", "6 pdr Smoothbore", "1", "3-2-1", "4+", "2", 23, []),
            },
            slots=[("Virginia Infantry Regiments", ["sb", "rm"], 2, 5, {"sb": 3, "rm": 2}), ("Battery", ["bty"], 0, 1)],
            per_regiment="two-or",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("elite5", 4, "all", None),
                     ("tough", 1, "infantry", None), ("rebel", 3, "infantry", None), ("stubborn", 5, "infantry", None)],
            note="The 2nd, 4th, 5th, 27th and 33rd Virginia, from First Manassas to April 1863; from May 1863 it's taken from the main list. Jackson may lead it in 1861. The book names no battery: the Rockbridge Artillery served with it.",
        ),
        dict(
            id="foot-cavalry", name="Jackson's Foot Cavalry", periods=["1862"], max=3,
            units={
                "sb": ("Foot Cavalry Infantry, Smoothbore", "Infantry", "Smoothbore Musket", "6", "3", "3+", "4", 44, []),
                "rm": ("Foot Cavalry Infantry, Rifled", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 47, []),
            },
            slots=[("Infantry Regiments", ["sb", "rm"], 2, 5, {"sb": 3, "rm": 2})],
            per_regiment="two-or",
            options=[("brave", 5, "all", "1/2"), ("elite6", 2, "all", "1/2"), ("elite5", 4, "all", "1/3"),
                     ("rebel", 3, "infantry", None), ("tough", 1, "infantry", "1/2"), ("stubborn", 5, "infantry", "1/2")],
            note="Jackson's command in the Shenandoah Valley: up to three brigades. Up to five regiments may take two special rules, the rest one each.",
        ),
        dict(
            id="texas-brigade", name="The Texas Brigade", periods=["1862", "1863"], max=1,
            units={
                "sb": ("Texas Brigade Infantry, Smoothbore", "Infantry", "Smoothbore Musket", "6", "3", "3+", "4", 48, ["Rebel Yell", "Uppity"]),
                "rm": ("Texas Brigade Infantry, Rifled", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 51, ["Rebel Yell", "Uppity"]),
            },
            slots=[("Infantry Regiments", ["sb", "rm"], 2, 5, {"sb": 2, "rm": 3}, None, {"1863": {"max": 4}})],
            per_regiment="two",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("elite5", 4, "all", None),
                     ("stubborn", 5, "infantry", None), ("tough", 1, "all", "1/2")],
            note="Hood's, then Robertson's, Texans of the Army of Northern Virginia: up to five regiments until December 1862, four after.",
        ),
        dict(
            id="texas-brigade-late", name="The Texas Brigade (1864 and beyond)", periods=["1864", "1865"], max=1,
            units={"rm": ("Texas Brigade Infantry, Rifled", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 51, ["Rebel Yell", "Uppity"])},
            slots=[("Infantry Regiments", ["rm"], 2, 4)],
            per_regiment="one",
            options=[("brave", 5, "all", None), ("rebel", 5, "all", None), ("elite5", 4, "all", None),
                     ("stubborn", 5, "all", None), ("tough", 1, "infantry", "1/2"), ("elephant", -2, "all", None)],
            note="Gregg's Texans in the Wilderness and after: still above average, but past their best.",
        ),
        dict(
            id="barksdale", name="Barksdale's Mississippians", periods=["1863"], max=1,
            units={"rm": ("Mississippi Infantry", "Infantry", "Rifled Musket", "6", "3", "3+", "4", 51, ["Rebel Yell", "Uppity"])},
            slots=[("Mississippi Infantry Regiments", ["rm"], 2, 4)],
            per_regiment="two",
            options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("stubborn", 5, "infantry", None)],
            note="The 13th, 17th, 18th and 21st Mississippi of Longstreet's corps, who took the Peach Orchard at Gettysburg.",
        ),
        dict(
            id="pickett", name="Pickett's Division Brigade", periods=["1863"], max=3,
            units={"rm": ("Virginia Infantry (Pickett's)", "Infantry", "Rifled Musket", "6", "3", "4+", "3", 39, [])},
            slots=[("Virginia Infantry Regiments", ["rm"], 2, 5)],
            per_regiment="two-or",
            options=[("brave", 5, "all", None), ("elite5", 4, "all", None), ("rebel", 3, "all", None),
                     ("tough", 1, "all", None), ("stubborn", 5, "all", None)],
            note="Garnett's, Kemper's and Armistead's brigades of five Virginia regiments each.",
        ),
        dict(
            id="elite-anv", name="Elite Brigade of the ANV", periods=["1863"], max=4,
            units={"rm": ("Elite ANV Infantry", "Infantry", "Rifled Musket", "6", "3", "4+", "3", 39, [])},
            slots=[("Infantry Regiments", ["rm"], 4, 6)],
            per_regiment="two-or",
            options=[("brave", 5, "all", "1/2"), ("elite6", 2, "all", None), ("rebel", 3, "all", "1/2"),
                     ("tough", 1, "all", None), ("stubborn", 5, "all", None)],
            note="Benning's, Kershaw's, Wofford's and Law's brigades, each of four to six regiments.",
        ),
        dict(
            id="jenkins", name="Jenkins's Mounted Infantry", periods=["1863"], max=1, commander="cavalry",
            units={
                "cav": ("Jenkins's Mounted Infantry", "Cavalry", "Rifled Musket", "6", "3", "4+", "3", 45, []),
                "bty": ("Horse Artillery, 12 pdr Howitzer", "Artillery", "12 pdr Howitzer", "1", "3-2-1", "4+", "2", 37,
                        ["Horse Artillery", "Howitzer: ignores overhead fire restrictions"]),
            },
            slots=[("Mounted Infantry Regiments", ["cav"], 2, 4), ("Horse Artillery", ["bty"], 0, 1)],
            per_regiment="one",
            options=[("rebel", 3, "cavalry", "1/2"), ("tough", 2, "cavalry", "1/2"), ("brave", 3, "cavalry", "1/2")],
            note="Jenkins's brigade at Gettysburg, armed with rifles rather than carbines.",
        ),
        dict(
            id="stuart-cavalry", name="Stuart's Elite Cavalry Brigade", periods=["1862", "1863"], max=3, commander="cavalry",
            units={
                "sbc": ("Elite Cavalry, Smoothbore Carbine", "Cavalry", "Smoothbore Carbine", "6", "3", "3+", "4", 47, []),
                "rc": ("Elite Cavalry, Rifled Carbine", "Cavalry", "Rifled Carbine", "6", "3", "3+", "4", 50, []),
            },
            slots=[("Cavalry Regiments", ["sbc", "rc"], 2, 6, {"sbc": 2, "rc": 4}, None,
                    {"1863": {"unitLimits": {"sbc": 2, "rc": 6}}})],
            per_regiment="two-or",
            options=[("rebel", 3, "cavalry", None), ("tough", 2, "cavalry", "1/2"), ("brave", 3, "cavalry", "3/4"),
                     ("multi7", 2, "cavalry", None), ("multi8", 4, "cavalry", None), ("elite6", 2, "all", None),
                     ("elite5", 4, "all", None)],
            note="W. H. F. Lee's, Fitz Lee's and Hampton's brigades, up to six regiments each. By 1864 they're taken from the main list.",
        ),
    ],
}

NAVAL = dict(
    id="naval", name="Naval Landing Party", max=30,
    units={
        "marines": ("US Marines", "Infantry", "Muzzle-loading Rifle", "6", "3", "4+", "3", 39,
                    ["Ahoy! Who are you?: can't take brigade orders, ordered one by one", IMMUNE]),
        "sailors": ("Sailors, Rifles", "Infantry", "Muzzle-loading Rifle", "6", "3", "3+", "3", 43,
                    ["Ahoy! Who are you?: can't take brigade orders, ordered one by one", IMMUNE]),
        "cutlass": ("Sailors, Cutlass and Pistol", "Infantry", "Cutlass and Pistol", "8", "3", "3+", "3", 36,
                    ["Ahoy! Who are you?: can't take brigade orders, ordered one by one", IMMUNE]),
    },
    slots=[("Marines and Sailors", ["marines", "sailors", "cutlass"], 2, 6, None,
            {"marines": 2, "sailors": 1, "cutlass": 3})],
    per_regiment="two",
    options=[("brave", 5, ["marines"], None), ("elite6", 2, "all", None), ("elite5", 4, "all", None),
             ("tough", 1, "all", None), ("stubborn", 5, "all", None)],
    note="Marines and sailors landed from the fleet, as at Fort Fisher: their own brigade, under a general on foot and with no attached artillery. They may instead join an infantry brigade under its commander, which the builder doesn't do.",
)

USCT = dict(
    id="usct", name="USCT Brigade", periods=["1863", "1864", "1865"], max=4,
    units={
        "inf": ("USCT Infantry", "Infantry", "Muzzle-loading Rifle", "6", "3", "4+", "Untested", 39, ["Untested"]),
        "cav": ("USCT Cavalry", "Cavalry", "Breech-loading Carbine", "6", "3", "4+", "Untested", 45,
                ["Untested", "Breech-loading: may re-roll 1 shooting die, but must test for ammunition"]),
    },
    slots=[("USCT Infantry Regiments", ["inf"], 0, 6, None, {"inf": 8}), ("USCT Cavalry Regiments", ["cav"], 0, 2, None, {"cav": 2})],
    regiments=(2, 6),
    per_regiment="two",
    options=[("brave", 5, "all", None), ("elite6", 2, "all", None), ("untested1", 4, "all", None),
             ("untested2", 8, "all", None), ("multi7", 2, "cavalry", None)],
    note="United States Coloured Troops, from mid-1863: up to eight infantry and two cavalry regiments in the army. Untested units roll for their Stamina when first tested, adding any modifier bought, to no more than 4.",
)

FAMOUS["union-east"] += [NAVAL, USCT]
FAMOUS["union-west"] = [NAVAL, USCT]

# Famous generals: who may be them, in which years, at what Staff Rating and cost
# (role: "commanding" | "brigade" | "cavalry" | "stonewall")
NAMED = {
    "union-east": [
        ("commanding", "George B. McClellan", 8, 100, ["1862"]),
        ("commanding", "Ulysses S. Grant", 9, 120, ["1864", "1865"]),
        ("cavalry", "George A. Custer", 8, 75, ["1863"]),
    ],
    "union-west": [
        ("brigade", "Ulysses S. Grant, 1861", 8, 90, ["1861"]),
        ("commanding", "Ulysses S. Grant, 1862", 8, 90, ["1862"]),
        ("commanding", "Ulysses S. Grant", 9, 120, ["1863"]),
        ("commanding", "William T. Sherman", 9, 90, ALL),
    ],
    "confederate-east": [
        ("commanding", "Robert E. Lee, to June 1863", 10, 120, ["1862", "1863"]),
        ("commanding", "Robert E. Lee, from July 1863", 9, 100, ["1863", "1864", "1865"]),
        ("commanding", "Thomas J. \"Stonewall\" Jackson", 9, 90, ["1862", "1863"]),
        ("stonewall", "Thomas J. Jackson", 9, 90, ["1861"]),
        ("commanding", "James Longstreet", 8, 85, ["1862", "1863", "1864", "1865"]),
        ("commanding", "John Bell Hood", 8, 80, ["1863"]),
        ("brigade", "John Bell Hood", 8, 80, ["1862", "1863"]),
        ("cavalry", "J. E. B. Stuart", 9, 90, ALL),
    ],
    "confederate-west": [
        ("commanding", "Braxton Bragg", 8, 65, ALL),
        ("commanding", "John Bell Hood", 8, 80, ["1863", "1864", "1865"]),
        ("cavalry", "Nathan Bedford Forrest", 9, 90, ALL),
    ],
}

# What each famous general does, for the list's special rules (our own summary of the book's)
NAMED_RULES = {
    "union-east": [
        "McClellan (Commanding General, 1862): hesitant, re-rolling any order that gives three moves and taking the second roll; he can't join a unit. His army may field one extra infantry brigade of up to four regiments from the 1862 list (Rifled Musket, Stamina 2, under a plain Staff Rating 8 general), not its largest, which can't advance past the table's halfway line.",
        "Grant (Commanding General, 1864-1865): decisive, re-rolling a failed order but blundering if it fails again. Brigades under him, and the whole army when he commands it, break only once more than half of their units (or brigades) are lost.",
        "Custer (cavalry brigade general, 1863): aggressive (+1 to charge orders) and headstrong (+1 more if he's the first to give orders that turn). From 1864 he commands a cavalry division, which isn't built here.",
    ],
    "union-west": [
        "Grant: a brigade (or division) commander in 1861, then Commanding General, at Staff Rating 8 in 1862 and 9 from 1863. Decisive, re-rolling a failed order but blundering if it fails again. Brigades under him, and the whole army when he commands it, break only once more than half of their units (or brigades) are lost.",
        "Sherman (Commanding General): decisive, re-rolling a failed order but blundering if it fails again. In the East in 1861 he was simply a Staff Rating 8 brigade commander.",
    ],
    "confederate-east": [
        "Lee (Commanding General): Staff Rating 10 up to June 1863, 9 after. From 1863 any unit testing morale within 12\" of him may re-roll a failed test. But if he gives a rally order within 12\" of the enemy, on a 4+ the unit retires a move and takes him with it; and if he leads a unit into melee, on a 3+ it retires instead of charging.",
        "Jackson: decisive. Any unit within 12\" of him may re-roll a failed break test. He may lead the Stonewall Brigade in 1861, and command the army (as with his Foot Cavalry) in 1862 and until May 1863.",
        "Longstreet (Commanding General or corps commander, from 1862): decisive, but a failed re-roll is only a blunder on a 12.",
        "Hood: a brigade general in 1862-1863, and Commanding General in 1863. Aggressive (+1 to charge orders) and headstrong (+1 more if he's the first to give orders that turn).",
        "Stuart (cavalry brigade general): aggressive (+1 to charge orders) and headstrong (+1 more if he's the first to give orders that turn). Eastern armies only.",
    ],
    "confederate-west": [
        "Bragg (Commanding General): can't give Follow me or Rally on me orders.",
        "Hood (Commanding General, from 1863): aggressive (+1 to charge orders) and headstrong (+1 more if he's the first to give orders that turn).",
        "Forrest (cavalry brigade general): adds two dice to a unit he's with in hand-to-hand combat; aggressive (+1 to charge orders) and headstrong (+1 more if he's the first to give orders that turn). Western armies only.",
    ],
}
