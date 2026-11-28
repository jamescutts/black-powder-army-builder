"""Writes the Glory Hallelujah! (American Civil War) army lists as nation JSON.

The book gives each side, in each theatre, a list for every year of the war: a table of units with their
costs and limits ("Up to 2", "Up to ½", "At least 1"), the generals' Staff Ratings and costs, and a box of
special rules each unit may take one of. Each nation here is one side in one theatre, with the years as its
campaign periods, so the tables below are transcribed year by year as printed (pp. 78-101), misprints and
all; the notes say where a figure looks wrong.

Run from the repository root:  python3 scripts/lists/glory_hallelujah.py
"""

import json
from fractions import Fraction
from pathlib import Path

from glory_hallelujah_famous import FAMOUS, GROUPS, KINDS, NAMED, NAMED_NOTES

OUT = Path(__file__).resolve().parents[2] / "src/data/supplements/glory-hallelujah/nations"
YEARS = ["1861", "1862", "1863", "1864", "1865"]

# ─── What the book's tables abbreviate to here ───────────────────────────────────────────────────────

INFANTRY = {"SB": "Smoothbore Musket", "RM": "Rifled Musket", "BL": "Breech-loading Rifle", "REP": "Repeating Rifle"}
CAVALRY = {
    "SP": "Shotguns and Pistols",
    "SBC": "Smoothbore Carbine",
    "RC": "Rifled Carbine",
    "BLC": "Breech-loading Carbine",
    "REPC": "Repeating Carbine",
    "RM": "Rifled Musket",
}
# Artillery: name, shooting, six guns
ARTILLERY = {
    "6PDR": ("6 pdr Smoothbore", "3-2-1", False),
    "12PDR": ("12 pdr Smoothbore", "3-2-1", False),
    "HOW": ("12 pdr Howitzer", "3-2-1", False),
    "3IN": ('3" Rifle', "3-2-1", False),
    "12PDR6": ("12 pdr Smoothbore", "5-3-1", True),
    "3IN6": ('3" Rifle', "4-3-1", True),
}
# A four-gun battery made up to six guns by the "converted to a 6 gun battery" rule (+10): its shooting then
SIX_GUN_SHOOTING = {"6PDR": "5-3-1", "12PDR": "5-3-1", "HOW": "5-3-1", "3IN": "4-3-1"}

SPECIAL = {
    "BL": "Breech-loading: may re-roll 1 shooting die, but must test for ammunition",
    "BLC": "Breech-loading: may re-roll 1 shooting die, but must test for ammunition",
    "REP": "Repeating: may re-roll up to 2 shooting dice, but must test for ammunition",
    "REPC": "Repeating: may re-roll up to 2 shooting dice, but must test for ammunition",
    "HOW": "Howitzer: ignores overhead fire restrictions",
}

# ─── The lists, year by year ────────────────────────────────────────────────────────────────────────
# Units: "I|C <arm> <morale> <stamina> <cost> <limit>" or "A <gun> <cost> <limit>", limit being "-" (none),
# a number ("Up to 2"), a fraction ("Up to 1/2" of that arm) or "min1" ("At least 1").
# Generals: Staff Rating -> (cost, "min1" | "max1" | "max2" | None).
# Options: the special rules box, kind -> limit ("any", a number, or a fraction of the units it applies to),
#   with the per-year cost or who it applies to where the book changes them.
# Artillery: batteries attached to each brigade at most, and the most in an artillery brigade (None: none).

UNION_EAST = {
    "1861": dict(
        title="The Enthusiasts",
        generals={6: (40, "min1"), 7: (60, "min1"), 8: (70, None)},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 -; I SB 4 3 36 1/2; I RM 4 3 39 -; I BL 4 3 42 1
            C SBC 4 2 35 1; C RC 4 2 38 -; C SBC 4 3 39 1; C RC 4 3 42 -
            A 6PDR 23 -; A HOW 28 1; A 12PDR 27 2; A 12PDR6 35 1; A 3IN 31 1; A 3IN6 41 2""",
        options=dict(unreliable="any", freshly="any", h2h5="any", h2h4="any", wavering="any", steady="any",
                     multi7="any", horse=3),
        attach=1, artillery_brigade=None,
    ),
    "1862": dict(
        title="The Union Learns",
        generals={7: (60, "min1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 1/10; I RM 4 2 35 -; I SB 4 3 36 1/10; I RM 4 3 39 -; I BL 4 3 42 2
            C SBC 4 2 35 1; C RC 4 2 38 -; C SBC 4 3 39 1; C RC 4 3 42 -; C BLC 4 3 45 5
            A 3IN 31 1; A 12PDR 27 1; A 3IN6 41 -; A 12PDR6 37 -""",
        options=dict(unreliable="1/2", freshly="1/2", h2h5="any", h2h4="any", wavering="1/2", sharpshooter="any",
                     multi7="any", lances=1, brave=("1/4", 5, "units"), horse=5),
        attach=1, artillery_brigade=4,
    ),
    "1863": dict(
        title="The Union Resurgent",
        generals={7: (60, "min1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 1/10; I RM 4 2 35 1/3; I SB 4 3 36 1/10; I RM 4 3 39 -; I BL 4 3 42 2
            C BLC 4 2 41 -; C BLC 4 3 45 -; C BLC 3 3 49 1
            A 3IN 31 1; A 12PDR 27 1; A 3IN6 41 1/2; A 12PDR6 37 1/2""",
        options=dict(unreliable="1/4", freshly="1/4", h2h5="any", h2h4="any", wavering="1/4",
                     brave=("1/3", 5, "units"), multi7="any", elephant=("1/4", "units"), horse=6),
        attach=1, artillery_brigade=6,
    ),
    "1864": dict(
        title="Grant Takes Command",
        generals={7: (60, "max1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 5; I RM 4 2 35 -; I SB 4 3 36 5; I RM 4 3 39 9/10; I BL 4 3 42 5; I REP 4 3 45 2
            C BLC 4 2 41 -; C BLC 4 3 45 -; C BLC 3 4 53 -; C REPC 4 3 48 2; C REPC 3 3 52 2
            A 3IN 31 2/3; A 12PDR 27 1/2; A 3IN6 41 1; A 12PDR6 37 1""",
        options=dict(unreliable="1/4", freshly="1/4", h2h5="any", h2h4="any", wavering="1/4",
                     brave=("1/2", 5, "units"), uppity=3, elephant=("any", "infcav"), multi7="any", horse=6),
        attach=1, artillery_brigade=5,
    ),
    "1865": dict(
        title="The Behemoth",
        generals={7: (60, "max1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I RM 4 2 35 -; I RM 4 3 39 -; I BL 4 3 42 5; I REP 4 3 45 2
            C BLC 4 2 41 -; C BLC 4 3 45 -; C BLC 3 3 49 -; C REPC 4 3 48 2; C REPC 3 3 52 2
            A 3IN 31 -; A 12PDR 27 -; A 3IN6 41 1; A 12PDR6 37 1""",
        options=dict(h2h5="any", h2h4="any", brave=("any", 5, "units"), uppity=2, elephant=("any", "infcav"),
                     multi7="any", horse=6),
        attach=2, artillery_brigade=5,
    ),
}

CONFEDERATE_EAST = {
    "1861": dict(
        title="The Gifted Amateurs",
        generals={7: (60, "min1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 -; I SB 4 3 36 1/2; I RM 4 3 39 -
            C SP 4 2 32 -; C SBC 4 2 35 -; C RC 4 2 38 -; C SP 4 3 36 -; C SBC 4 3 39 -; C RC 4 3 42 -
            A 6PDR 23 -; A HOW 28 1; A 3IN6 41 1""",
        options=dict(unreliable="any", freshly="any", h2h5="any", h2h4="any", wavering="any",
                     tough=("1/4", "infcav3"), rebel=("1/2", "infcav3"), brave=("1/4", 3, "infcav3"),
                     multi8="any", horse=2),
        attach=1, artillery_brigade=None, legion=True,
    ),
    "1862": dict(
        title="The Year of Victories",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 3/4; I SB 4 3 36 -; I RM 4 3 39 3/4; I RM 3 3 43 5
            C SP 4 2 32 1; C SBC 4 2 35 -; C RC 4 2 38 3/4; C SP 4 3 36 1; C SBC 4 3 39 -; C RC 4 3 42 3/4; C RC 3 3 46 3
            A 6PDR 23 -; A 12PDR 27 1; A HOW 32 2; A 3IN 41 3""",
        options=dict(unreliable="1/2", freshly="1/4", h2h5="1/2", h2h4="1/2", wavering="1/4",
                     tough=("1/2", "infcav34"), rebel=("any", "infcav34"), brave=("1/2", 3, "infcav34"),
                     multi8="any", horse=5),
        attach=1, artillery_brigade=6, legion=True,
    ),
    "1863": dict(
        title="The Zenith",
        generals={7: (60, None), 8: (70, None), 9: (85, "max2")},
        units="""
            I SB 4 2 32 1/10; I RM 4 2 35 -; I SB 4 3 36 1/10; I RM 4 3 39 -
            C SBC 4 2 35 1/10; C RC 4 2 41 -; C SBC 4 3 39 1/10; C RC 4 3 42 -; C RC 3 3 46 -
            A 3IN 31 1/3; A 6PDR 23 -; A 12PDR 27 -; A HOW 32 2""",
        options=dict(freshly="1/4", h2h5="1/4", h2h4="1/4", wavering="1/4", tough=("1/2", "infcav34"),
                     rebel=("any", "infcav34"), brave=("1/2", 3, "infcav34"), elephant=("1/4", "infcav"),
                     multi8="any", horse=6),
        attach=1, artillery_brigade=4,
    ),
    "1864": dict(
        title="On the Defensive",
        generals={7: (60, "max1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I RM 4 2 35 -; I RM 4 3 36 -; I RM 3 3 43 5
            C RM 4 2 41 1; C RM 4 3 45 -; C RM 3 3 49 3
            A 3IN 31 1/3; A 12PDR 27 -; A 3IN6 41 1; A 12PDR6 37 1""",
        options=dict(freshly="1/4", h2h5="any", h2h4="1/2", wavering="1/4", tough=("1/2", "infcav34"),
                     brave=("1/2", 5, "units"), elephant=("any", "infcav"), multi8="any", horse=5),
        attach=1, artillery_brigade=4,
    ),
    "1865": dict(
        title="Noble in Defeat",
        generals={7: (70, "max1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I RM 4 2 35 1/2; I RM 4 3 39 -
            C RM 4 2 35 1/2; C RM 4 3 41 -
            A 3IN 31 1/3; A 12PDR 27 -; A 3IN6 41 1; A 12PDR6 37 1""",
        options=dict(freshly="1/2", h2h5="any", h2h4="any", wavering="1/2", tough=("1/4", "infcav34"),
                     brave=("1/4", 5, "units"), elephant=("any", "infcav"), multi8="any", horse=2),
        attach=1, artillery_brigade=4,
    ),
}

UNION_WEST = {
    "1861": dict(
        title="Holding Their Own",
        generals={6: (40, "min1"), 7: (60, None), 8: (70, None), 9: (85, "max1")},
        # The book prints the Stamina 3 Smoothbore Musket line twice and no Stamina 3 Rifled Musket
        units="""
            I SB 4 2 32 -; I RM 4 2 35 1/3; I SB 4 3 36 -
            C SBC 4 2 35 -; C RC 4 2 38 1/2; C SBC 4 3 39 -; C RC 4 3 42 1/2
            A 6PDR 23 -; A HOW 32 1; A 12PDR 27 2; A 3IN 31 1""",
        options=dict(unreliable="any", freshly="any", h2h5="any", h2h4="any", wavering="any", steady="any",
                     multi7="any", horse=3, sixgun=1),
        attach=2, artillery_brigade=None,
    ),
    "1862": dict(
        title="Union Unvanquished",
        generals={6: (40, "min1"), 7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 1/2; I SB 4 3 36 -; I RM 4 3 39 1/2; I BL 4 3 42 1
            C SBC 4 2 35 1; C RC 4 2 38 -; C SBC 4 3 39 1; C RC 4 3 42 -; C BLC 4 3 45 1
            A 6PDR 23 -; A 12PDR 27 2; A HOW 32 2; A 3IN 31 1""",
        options=dict(unreliable="1/2", freshly="1/2", h2h5="any", h2h4="any", elephant=("1/4", "units"),
                     multi7="any", brave=("1/4", 5, "units"), horse=5, sixgun=2),
        attach=2, artillery_brigade=5,
    ),
    "1863": dict(
        title="The Union Pushes On",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 1/5; I RM 4 2 35 1/3; I SB 4 3 36 -; I RM 4 3 39 2/3; I BL 4 3 42 1
            C SBC 4 2 35 -; C RC 4 2 38 2/3; C BLC 4 2 41 1; C SBC 4 3 39 -; C RC 4 3 42 2/3; C BLC 4 3 45 1
            A 6PDR 23 -; A 12PDR 27 2; A HOW 32 2; A 3IN 31 2""",
        options=dict(unreliable="1/4", freshly="1/4", h2h5="any", h2h4="any", wavering="1/4", multi7="any",
                     brave=("1/3", 5, "units"), elephant=("1/4", "units"), horse=5),
        attach=2, artillery_brigade=4,
    ),
    "1864": dict(
        title="War is all Hell!",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 -; I SB 4 3 36 -; I RM 4 3 39 2/3; I BL 4 3 42 1
            C RM 4 2 41 1; C RM 4 3 45 2; C BLC 4 2 41 -; C BLC 4 3 45 -; C BLC 3 4 53 -; C REPC 4 3 48 2; C REPC 3 3 52 2
            A 6PDR 23 -; A 12PDR 27 2; A HOW 32 2; A 3IN 31 3""",
        options=dict(unreliable="1/4", freshly="1/4", h2h5="any", h2h4="any", wavering="1/4", multi7="any",
                     brave=("1/2", 5, "units"), elephant=("any", "infcav"), horse=6),
        attach=1, artillery_brigade=6,
    ),
    "1865": dict(
        title="Unstoppable",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 -; I SB 4 3 36 -; I RM 4 3 39 3/4; I BL 4 3 42 3; I REP 4 3 45 1
            C RM 4 2 41 2; C RM 4 3 45 2; C BLC 4 2 41 -; C BLC 4 3 45 -; C BLC 3 3 49 -; C REPC 4 3 48 2; C REPC 3 3 52 2
            A 6PDR 23 -; A 12PDR 27 3; A HOW 32 2; A 3IN 31 3""",
        options=dict(h2h5="any", h2h4="any", multi7="any", brave=("any", 5, "units"), elephant=("any", "infcav"),
                     horse=6),
        attach=1, artillery_brigade=5,
    ),
}

CONFEDERATE_WEST = {
    "1861": dict(
        title="The Early Successes",
        generals={6: (40, "min1"), 7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 1/3; I SB 4 3 36 min1; I RM 4 3 39 1/3
            C SP 4 2 32 -; C SBC 4 2 35 -; C RC 4 2 38 1/3; C SP 4 3 36 -; C SBC 4 3 39 -; C RC 4 3 42 1/3
            A 6PDR 23 -; A HOW 32 1""",
        options=dict(unreliable="any", freshly="any", h2h5="any", h2h4="any", wavering="any",
                     tough=("1/4", "infcav3"), rebel=("1/2", "infcav3"), multi8="any", brave=("1/4", 3, "infcav3"),
                     horse=2),
        attach=2, artillery_brigade=None, legion=True,
    ),
    "1862": dict(
        title="Confederate Triumphant",
        generals={6: (40, "min1"), 7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 1/2; I SB 4 3 36 min1; I RM 4 3 39 1/2
            C SP 4 2 32 1; C SBC 4 2 35 -; C RC 4 2 38 1/2; C SP 4 3 36 -; C SBC 4 3 39 -; C RC 4 3 42 1/2
            A 6PDR 23 -; A 12PDR 27 1; A HOW 32 1; A 3IN 31 1""",
        options=dict(unreliable="1/2", freshly="1/4", h2h5="1/2", h2h4="1/2", wavering="1/4",
                     tough=("1/2", "infcav34"), rebel=("any", "infcav34"), brave=("1/2", 3, "infcav34"),
                     multi8="any", horse=4),
        attach=2, artillery_brigade=None, legion=True,
    ),
    "1863": dict(
        title="On the Back Foot",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 -; I RM 4 2 35 2/3; I SB 4 3 36 min1; I RM 4 3 39 2/3
            C SP 4 2 32 -; C SBC 4 2 35 -; C RC 4 2 41 2/3; C SP 4 3 41 -; C SBC 4 3 39 -; C RC 4 3 42 2/3; C RC 3 3 46 1
            A 6PDR 23 -; A 3IN 31 1; A 12PDR 27 1; A HOW 32 1""",
        options=dict(freshly="1/4", h2h5="1/4", h2h4="1/4", wavering="1/4", tough=("1/2", "infcav34"),
                     rebel=("any", "infcav34"), brave=("1/2", 3, "infcav34"), elephant=("1/4", "infcav"),
                     multi8="any", horse=3),
        attach=2, artillery_brigade=5,
    ),
    "1864": dict(
        title="Desperation!",
        generals={7: (60, None), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 min1; I RM 4 2 35 -; I SB 4 3 36 -; I RM 4 3 39 2/3
            C SP 4 2 32 1; C SBC 4 2 35 -; C RC 4 2 38 2/3; C SP 4 3 36 -; C SBC 4 3 39 -; C RC 4 3 42 2/3
            A 6PDR 23 -; A HOW 32 1; A 12PDR 27 2; A 3IN 31 2""",
        options=dict(freshly="1/4", h2h5="any", h2h4="1/2", wavering="1/4", tough=("1/2", "infcav34"),
                     brave=("1/2", 5, "units"), elephant=("any", "infcav"), multi8="any", horse=3),
        attach=1, artillery_brigade=5,
    ),
    "1865": dict(
        title="Scraping the Barrel",
        generals={7: (60, "min1"), 8: (70, None), 9: (85, "max1")},
        units="""
            I SB 4 2 32 min1; I RM 4 2 35 min1; I SB 4 3 36 -; I RM 4 3 39 2/3
            C SP 4 2 32 1/2; C SBC 4 2 35 -; C RC 4 2 38 2/3; C SP 4 3 36 1/2; C SBC 4 3 39 -; C RC 4 3 42 2/3
            A 6PDR 23 -; A HOW 32 1; A 12PDR 27 2; A 3IN 31 2""",
        options=dict(freshly="1/2", h2h5="any", h2h4="any", wavering="1/2", brave=("1/4", 5, "units"),
                     elephant=("any", "infcav"), multi8="any", horse=2),
        attach=1, artillery_brigade=4,
    ),
}

NATIONS = [
    dict(
        id="union-east", prefix="ue", side="Union", flag="/flags/usa-1861.svg", lists=UNION_EAST,
        name="Union, Eastern Theatre",
        blurb="The Army of the Potomac and the Union forces in Virginia, Maryland and Pennsylvania, from First Bull Run to Appomattox.",
        artillery_name="Artillery Brigade",
        org=[
            "1861: batteries are attached to brigades, one at most to each, and there are no artillery brigades.",
            "1862: batteries are attached to brigades, one at most to each, or grouped into artillery brigades of up to four.",
            "1863: batteries are attached to brigades, one at most to each, or grouped into artillery brigades for the corps; up to six more batteries may come from the artillery reserve, attached to brigades or as one artillery brigade. The book gives no size for the corps' artillery brigades, so up to six are allowed here.",
            "1864: batteries are attached to brigades, one at most to each, or grouped into artillery brigades of up to five.",
            "1865: batteries are attached to brigades, two at most to each, or grouped into artillery brigades of up to five.",
            "1861: if US Regulars are fielded (the Steady regiments), they may also be made Brave (+5 points). Not built here, as each regiment takes only one special rule.",
        ],
        misprints=[
            "1861: the 12 pdr Howitzer battery costs 28 and the six-gun 12 pdr Smoothbore 35, against 32 and 37 in the other years' lists; the book's figures are kept.",
        ],
    ),
    dict(
        id="confederate-east", prefix="ce", side="Confederate", flag="/flags/csa-1861.svg", lists=CONFEDERATE_EAST,
        name="Confederate, Eastern Theatre",
        blurb="The Army of Northern Virginia and the Confederate forces in the East, from First Manassas to Appomattox.",
        artillery_name="Artillery Battalion",
        org=[
            "1861: batteries are attached to brigades, one at most to each, and there are no artillery battalions.",
            "1862: batteries are attached to brigades, one at most to each (as in Jackson's Valley campaign), or grouped into a division's artillery battalion of four to six.",
            "1863-1865: batteries are attached to brigades, one at most to each, or grouped into artillery battalions of two to four. A corps' artillery, usually up to two more battalions, may be fielded if at least a division is.",
            "1861-1862: a Confederate army may have one Legion, a brigade of a regiment each of infantry and cavalry and a battery.",
        ],
        misprints=[
            "1861: the 12 pdr Howitzer battery costs 28, against 32 in the later lists.",
            '1862: the 3" Rifle battery (four guns, 3-2-1) costs 41, the price of a six-gun battery; 31 elsewhere.',
            "1864: the Stamina 3 Rifled Musket infantry costs 36, against 39 elsewhere.",
            "1865: a Staff Rating 7 general costs 70, against 60 elsewhere; the Stamina 2 cavalry costs 35 and the Stamina 3 cavalry 41.",
            "1863: the Stamina 2 Rifled Carbine cavalry costs 41, against 38 elsewhere.",
        ],
    ),
    dict(
        id="union-west", prefix="uw", side="Union", flag="/flags/usa-1861.svg", lists=UNION_WEST,
        name="Union, Western Theatre",
        blurb="The Union armies of the West, from Missouri and Kentucky through Shiloh, Vicksburg and Chattanooga to Sherman's march through Georgia and the Carolinas.",
        artillery_name="Artillery Brigade",
        org=[
            "1861: batteries are attached to brigades, two at most to each, and there are no artillery brigades.",
            "1862: batteries are attached to brigades, two at most to each, or grouped into artillery brigades of up to five.",
            "1863: batteries are attached to brigades, two at most to each, or grouped into a division's artillery brigade, typically of three or four (up to four here).",
            "1864: batteries are attached to brigades, one at most to each, or grouped into an artillery brigade of up to six.",
            "1865: batteries are attached to brigades, one at most to each, or grouped into artillery brigades of up to five.",
            "1861: if US Regulars are fielded (the Steady regiments), they may also be made Brave (+5 points). Not built here, as each regiment takes only one special rule.",
        ],
        misprints=[
            "1861: the book prints the Stamina 3 Smoothbore Musket infantry twice and no Stamina 3 Rifled Musket infantry, so there's none here; add one at 39 points if you think it was meant.",
        ],
    ),
    dict(
        id="confederate-west", prefix="cw", side="Confederate", flag="/flags/csa-1861.svg", lists=CONFEDERATE_WEST,
        name="Confederate, Western Theatre",
        blurb="The Confederate armies of the West, from Missouri and Kentucky through Shiloh, Vicksburg and Chickamauga to Atlanta, Franklin and Nashville.",
        artillery_name="Artillery Battalion",
        org=[
            "1861-1862: batteries are attached to brigades, two at most to each, and there are no artillery battalions.",
            "1863: batteries are grouped into artillery battalions of two to five, or detached to brigades (two at most to each here, as the book gives no limit).",
            "1864: batteries are attached to brigades, one at most to each, or grouped into artillery battalions of up to five.",
            "1865: batteries are attached to brigades, one at most to each, and the rest grouped into battalions of up to four.",
            "1861-1862: a Confederate army may have one Legion, a brigade of a regiment each of infantry and cavalry and a battery.",
        ],
        misprints=[
            "1863: the Stamina 2 Rifled Carbine cavalry costs 41 and the Stamina 3 Shotgun and Pistol cavalry 41, against 38 and 36 elsewhere.",
        ],
    ),
]

COMMON_NOTES = [
    "Pick the year at the top of the builder: each year is the book's list for that year, with its own units, costs, limits and generals.",
    "Units are standard sized regiments and batteries, all of Stamina 2 for artillery. Unit limits such as \"Up to ½\" are a share of that arm (infantry, cavalry or artillery), rounding up.",
    "Brigades are typically four or five regiments, with perhaps one or two of three, and very occasionally one of two or six. The builder allows two to six in any brigade.",
    "Artillery batteries should never be more than a third of the army's units.",
    "Horse artillery may be attached to infantry or cavalry brigades; foot artillery only supports infantry brigades. The builder doesn't check which.",
    "Each unit may take only one of its list's special rules.",
    "Divisional generals (an optional rule when two or more divisions are fielded) aren't built here, so famous generals who served as divisional commanders are offered only as the army's commander or a brigade's. Nor are the guerrilla, ranger and partisan forces.",
    "Famous generals are offered in the years the book allows, at their own cost and outside the year's limits on Staff Ratings: those who command the army as commanders of their own, those who lead a brigade as a choice on its general.",
    "Marauders cost double their points.",
]

SPECIAL_RULES = [
    "Brigade morale: an attached battery counts towards its brigade's size but not its losses, so a brigade of four regiments and a battery breaks only when three of its regiments are broken.",
    "In large games, a division breaks when half its brigades are broken, and the army when half its divisions are.",
    "Marauders: artillery can't be marauders.",
]

# ─── Building them ───────────────────────────────────────────────────────────────────────────────────


def slug(text):
    return "".join(c if c.isalnum() else "-" for c in text.lower()).replace('"', "in").strip("-").replace("--", "-")


def parse_rows(text):
    for row in text.replace("\n", ";").split(";"):
        parts = row.split()
        if not parts:
            continue
        if parts[0] == "A":
            yield dict(cat="Artillery", code=parts[1], morale=4, stamina=2, cost=int(parts[2]), limit=parts[3])
        else:
            cat = "Infantry" if parts[0] == "I" else "Cavalry"
            yield dict(cat=cat, code=parts[1], morale=int(parts[2]), stamina=int(parts[3]), cost=int(parts[4]), limit=parts[5])


def unit_entry(prefix, row, uid):
    if row["cat"] == "Artillery":
        gun, shooting, six = ARTILLERY[row["code"]]
        special = [s for s in [SPECIAL.get(row["code"].rstrip("6")), "Six-gun battery" if six else None] if s]
        return dict(
            id=uid, name=f"{gun} Battery{' (6 guns)' if six else ''}", category="Artillery", type="Artillery",
            armament=gun, handToHand="1", shooting=shooting, morale="4+", stamina="2",
            **({"special": special} if special else {}), cost=row["cost"],
        )
    arms = INFANTRY if row["cat"] == "Infantry" else CAVALRY
    arm = arms[row["code"]]
    quality = f"Stamina {row['stamina']}" if row["morale"] == 4 else f"Morale {row['morale']}+, Stamina {row['stamina']}"
    special = SPECIAL.get(row["code"])
    return dict(
        id=uid, name=f"{arm} {row['cat']} ({quality})", category=row["cat"], type=row["cat"], armament=arm,
        handToHand="6", shooting="3", morale=f"{row['morale']}+", stamina=str(row["stamina"]),
        **({"special": [special]} if special else {}), cost=row["cost"],
    )


def fraction(text):
    return float(Fraction(text))


def build(nation):
    p = nation["prefix"]
    lists = nation["lists"]
    units = {}  # key -> entry
    years_of = {}  # unit id -> years offered
    caps = []
    ids_by_key = {}

    def unit_id(row):
        key = (row["cat"], row["code"], row["morale"], row["stamina"], row["cost"])
        if key in ids_by_key:
            return ids_by_key[key]
        base = f"{p}-{row['cat'][:3].lower()}-{slug(row['code'])}-{'m3-' if row['morale'] == 3 else ''}s{row['stamina']}"
        if row["cat"] == "Artillery":
            base = f"{p}-art-{slug(row['code'])}"
        uid = base if base not in ids_by_key.values() else f"{base}-{row['cost']}"
        ids_by_key[key] = uid
        units[uid] = unit_entry(p, row, uid)
        return uid

    rows_by_year = {}
    for year in YEARS:
        rows = list(parse_rows(lists[year]["units"]))
        rows_by_year[year] = rows
        for row in rows:
            uid = unit_id(row)
            years_of.setdefault(uid, []).append(year)

    # Six-gun conversions (Union West 1861-1862): each four-gun battery's six-gun self, reached only by the upgrade
    six_swaps = {}
    for year in YEARS:
        if "sixgun" not in lists[year]["options"]:
            continue
        for row in rows_by_year[year]:
            if row["cat"] != "Artillery" or row["code"] not in SIX_GUN_SHOOTING:
                continue
            base = ids_by_key[(row["cat"], row["code"], 4, 2, row["cost"])]
            if base in six_swaps:
                continue
            six = dict(units[base], id=f"{base}-6", name=units[base]["name"].replace(" Battery", " Battery (6 guns)"),
                       shooting=SIX_GUN_SHOOTING[row["code"]], cost=row["cost"] + 10)
            six["special"] = [*six.get("special", []), "Six-gun battery"]
            units[six["id"]] = six
            six_swaps[base] = six["id"]

    all_units = list(units.values())
    by_cat = lambda c: [u["id"] for u in all_units if u["category"] == c]
    infantry, cavalry, artillery = by_cat("Infantry"), by_cat("Cavalry"), by_cat("Artillery")
    infcav = infantry + cavalry
    stamina = lambda ids, test: [i for i in ids if test(int(units[i]["stamina"]))]
    sets = {
        "units": infcav + artillery,
        "regiments": infcav,
        "infcav": infcav,
        "st2": stamina(infcav, lambda s: s == 2),
        "infcav3": stamina(infcav, lambda s: s == 3),
        "infcav34": stamina(infcav, lambda s: s >= 3),
    }
    four_gun = [i for i in artillery if i not in six_swaps.values()]

    # Army-wide unit limits, year by year
    for year in YEARS:
        for row in rows_by_year[year]:
            uid = ids_by_key[(row["cat"], row["code"], row["morale"], row["stamina"], row["cost"])]
            limit, name = row["limit"], units[uid]["name"]
            arm = {"Infantry": infantry, "Cavalry": cavalry, "Artillery": artillery}[row["cat"]]
            if limit == "-":
                continue
            if limit == "min1":
                caps.append(dict(unitIds=[uid], min=1, periods=[year], label=name))
            elif "/" in limit:
                caps.append(dict(unitIds=[uid], share=dict(of=arm, fraction=fraction(limit)), periods=[year], label=name))
            else:
                caps.append(dict(unitIds=[uid], max=int(limit), periods=[year], label=name))
    caps.append(dict(unitIds=artillery, share=dict(of=sets["units"], fraction=1 / 3), label="batteries"))

    # Generals: one Staff Rating table a year, shared by the army's commander and its brigades'
    variants, rating_limits = {}, []
    for year in YEARS:
        for rating, (cost, note) in sorted(lists[year]["generals"].items()):
            label = f"Staff rating {rating}"
            if label in variants and variants[label]["cost"] != cost:
                label = f"{label} ({year})"
            variants.setdefault(label, dict(label=label, cost=cost, staffRating=rating, periods=[]))["periods"].append(year)
            if note:
                kind, n = note[:3], int(note[3:])
                rating_limits.append(dict(rating=rating, **({"min": n} if kind == "min" else {"max": n}), periods=[year]))
    for v in variants.values():
        if v["periods"] == YEARS:
            del v["periods"]
    general_variants = sorted(variants.values(), key=lambda v: (v["staffRating"], v["label"]))

    # Famous generals: a Commanding General one is a commander of his own; one who leads a brigade is a choice
    # of its general's Staff Rating, by name
    def ratings(entries, name=None, special=None):
        out = []
        for rating, cost, years, note in entries:
            label = f"Staff rating {rating}" + (f" ({note})" if note else "")
            if name:
                label = f"{name} ({label})"
            v = dict(label=label, cost=cost, staffRating=rating, famous=True)
            if years != YEARS:
                v["periods"] = years
            if name:
                v["name"] = name
                v["special"] = special
            out.append(v)
        return out

    def with_named(role):
        return general_variants + [
            v for r, name, entries, special in NAMED.get(nation["id"], []) if r == role
            for v in ratings(entries, name, special)
        ]

    roles = {r for r, *_ in NAMED.get(nation["id"], [])}
    commanders = [
        dict(id=f"{p}-commanding-general", name="Commanding General", category="Command", type="Command",
             armament="-", variants=general_variants),
        *[
            dict(id=f"{p}-cmd-{slug(name.split()[-1])}", name=name, category="Command", type="Named Commander",
                 armament="-", special=special, variants=ratings(entries))
            for r, name, entries, special in NAMED.get(nation["id"], []) if r == "commanding"
        ],
        dict(id=f"{p}-brigade-general", name="Brigade General", category="Command", type="Command",
             armament="-", variants=with_named("brigade")),
        dict(id=f"{p}-cavalry-general", name="Cavalry Brigade General", category="Command", type="Command",
             armament="-", variants=with_named("cavalry")),
    ]
    if "stonewall" in roles:
        commanders.append(dict(id=f"{p}-stonewall-general", name="Stonewall Brigade General", category="Command",
                               type="Command", armament="-", variants=with_named("stonewall")))

    # The special rules box: one option per rule, offered in the years that list it, with each year's own
    # limit and cost
    def option_defs(year):
        opts = lists[year]["options"]
        out = []

        def limited(spec, applies):
            if spec == "any":
                return {}
            if isinstance(spec, int):
                return {"limit": {"max": spec, "armyWide": True}}
            return {"limit": {"share": {"fraction": fraction(spec)}, "armyWide": True}}

        def add(oid, label, cost, applies, spec, **extra):
            o = dict(id=oid, label=label, cost=cost, appliesTo=applies, group="special", **extra)
            lim = limited(spec, applies)
            if "sharedWith" in extra:
                lim.setdefault("limit", {"armyWide": True})["sharedWith"] = extra.pop("sharedWith")
                o.pop("sharedWith", None)
            o.update(lim)
            out.append(o)

        for kind, spec in opts.items():
            if kind == "unreliable":
                add("unreliable", "Unreliable", -5, sets["units"], spec, addSpecial=["Unreliable"])
            elif kind == "freshly":
                add("freshly-raised", "Freshly Raised", -3, sets["regiments"], spec, addSpecial=["Freshly Raised"])
            elif kind == "h2h5":
                add("hand-to-hand-5", "Hand-to-Hand 5", -1, sets["st2"], spec, statBonus={"handToHand": -1})
            elif kind == "h2h4":
                add("hand-to-hand-4", "Hand-to-Hand 4", -2, sets["st2"], spec, statBonus={"handToHand": -2})
            elif kind == "wavering":
                st2 = [i for i in sets["units"] if units[i]["stamina"] == "2"]
                st3 = [i for i in sets["units"] if units[i]["stamina"] == "3"]
                both = st2 + st3
                for oid, cost, applies, other in [("wavering", -4, st2, "wavering-3"), ("wavering-3", -6, st3, "wavering")]:
                    o = dict(id=oid, label="Wavering", cost=cost, appliesTo=applies, group="special", addSpecial=["Wavering"])
                    o["limit"] = {"armyWide": True, "sharedWith": [other]}
                    if spec != "any":
                        o["limit"]["share"] = {"unitIds": both, "fraction": fraction(spec)}
                    out.append(o)
            elif kind == "steady":
                add("steady-infantry", "Steady (US Regulars)", 5, stamina(infantry, lambda s: s == 3), 2, addSpecial=["Steady"])
                add("steady-cavalry", "Steady (US Regulars)", 5, stamina(cavalry, lambda s: s == 3), 1, addSpecial=["Steady"])
            elif kind == "sharpshooter":
                add("sharpshooter", "Sharpshooter", 3, [i for i in infantry if units[i]["armament"] == INFANTRY["BL"]],
                    spec, addSpecial=["Sharpshooter"])
            elif kind in ("multi7", "multi8"):
                add("multiple-weapons-7", "Sabre and revolver (Hand-to-Hand 7)", 2, cavalry, spec, statBonus={"handToHand": 1})
                if kind == "multi8":
                    add("multiple-weapons-8", "Sabre and revolver (Hand-to-Hand 8)", 4, cavalry, spec, statBonus={"handToHand": 2})
            elif kind == "lances":
                add("lances", "Lances (Rush's Lancers)", 5, [i for i in cavalry if units[i]["armament"] == CAVALRY["RC"]],
                    spec, addSpecial=["Lancers"])
            elif kind == "brave":
                share, cost, over = spec
                add("brave", "Brave", cost, sets[over], share, addSpecial=["Brave"])
            elif kind == "tough":
                share, over = spec
                applies = sets[over]
                inf = [i for i in applies if i in infantry]
                cav = [i for i in applies if i in cavalry]
                for oid, cost, ids, other in [("tough-fighters", 1, inf, "tough-fighters-cavalry"),
                                              ("tough-fighters-cavalry", 2, cav, "tough-fighters")]:
                    o = dict(id=oid, label="Tough Fighters", cost=cost, appliesTo=ids, group="special",
                             addSpecial=["Tough Fighters"])
                    o["limit"] = {"armyWide": True, "sharedWith": [other]}
                    if share != "any":
                        o["limit"]["share"] = {"unitIds": applies, "fraction": fraction(share)}
                    out.append(o)
            elif kind == "rebel":
                share, over = spec
                add("rebel-yell", "Rebel Yell", 3, sets[over], share, addSpecial=["Rebel Yell"])
            elif kind == "elephant":
                share, over = spec
                add("seen-the-elephant", "Seen the Elephant", -2, sets[over], share, addSpecial=["Seen the Elephant"])
            elif kind == "uppity":
                add("uppity", "Uppity", 1, infantry, spec, addSpecial=["Uppity"])
            elif kind == "horse":
                add("horse-artillery", "Horse Artillery", 5, artillery, spec, addSpecial=["Horse Artillery"])
            elif kind == "sixgun":
                add("six-gun", "Six-gun battery", None, list(six_swaps), spec, swapTo=six_swaps)
            else:
                raise ValueError(kind)
        for o in out:
            if o.get("cost") is None:
                o.pop("cost", None)
        return out

    per_year = {year: {o["id"]: o for o in option_defs(year)} for year in YEARS}
    options = []
    seen = []
    for year in YEARS:
        for oid in per_year[year]:
            if oid not in seen:
                seen.append(oid)
    for oid in seen:
        years = [y for y in YEARS if oid in per_year[y]]
        base = per_year[years[0]][oid]
        o = dict(base)
        if years != YEARS:
            o["periods"] = years
        overrides = {}
        for y in years[1:]:
            this = per_year[y][oid]
            diff = {k: v for k, v in this.items() if base.get(k) != v}
            diff.update({k: None for k in base if k not in this})
            if diff:
                overrides[y] = diff
        if overrides:
            o["periodOverrides"] = overrides
        options.append(o)

    # Brigades
    def periods_for(ids):
        return {i: years_of[i] for i in ids if i in years_of and years_of[i] != YEARS}

    def battery_slot(label, max_key):
        maxes = {y: lists[y][max_key] for y in YEARS}
        first = maxes[YEARS[0]]
        slot = dict(label=label, unitIds=four_gun, min=0, max=first)
        unit_periods = periods_for(four_gun)
        if unit_periods:
            slot["unitPeriods"] = unit_periods
        over = {y: {"max": m} for y, m in maxes.items() if m != first}
        if over:
            slot["periodOverrides"] = over
        return slot

    def regiment_slot(label, ids):
        slot = dict(label=label, unitIds=ids, min=2, max=6)
        unit_periods = periods_for(ids)
        if unit_periods:
            slot["unitPeriods"] = unit_periods
        return slot

    cmd = f"{p}-brigade-general"
    brigades = [
        dict(id=f"{p}-infantry-brigade", name="Infantry Brigade", min=0, max=30, commanderUnitId=cmd,
             slots=[regiment_slot("Infantry Regiments", infantry), battery_slot("Attached Batteries", "attach")],
             options=options),
        dict(id=f"{p}-cavalry-brigade", name="Cavalry Brigade", min=0, max=30, commanderUnitId=f"{p}-cavalry-general",
             slots=[regiment_slot("Cavalry Regiments", cavalry), battery_slot("Attached Batteries", "attach")],
             options=options),
    ]
    art_years = [y for y in YEARS if lists[y]["artillery_brigade"]]
    if art_years:
        sizes = {y: lists[y]["artillery_brigade"] for y in art_years}
        first = sizes[art_years[0]]
        slot = dict(label="Batteries", unitIds=four_gun, min=2, max=first)
        unit_periods = periods_for(four_gun)
        if unit_periods:
            slot["unitPeriods"] = unit_periods
        over = {y: {"max": m} for y, m in sizes.items() if m != first}
        if over:
            slot["periodOverrides"] = over
        brigade = dict(id=f"{p}-artillery-brigade", name=nation["artillery_name"], min=0, max=30, commanderUnitId=cmd,
                       slots=[slot], options=options)
        if art_years != YEARS:
            brigade["periods"] = art_years
        brigades.append(brigade)
    legion_years = [y for y in YEARS if lists[y].get("legion")]
    if legion_years:
        def one(label, ids):
            slot = dict(label=label, unitIds=ids, min=1, max=1)
            unit_periods = periods_for(ids)
            if unit_periods:
                slot["unitPeriods"] = unit_periods
            return slot
        brigades.append(dict(
            id=f"{p}-legion", name="Legion", min=0, max=1, commanderUnitId=cmd, periods=legion_years,
            slots=[one("Infantry Regiment", infantry), one("Cavalry Regiment", cavalry), one("Battery", four_gun)],
            options=options,
        ))

    # Famous units and formations, each a brigade type of its own
    famous_units = []
    for f in FAMOUS.get(nation["id"], []):
        fid = f["id"]
        ids = {key: f"{p}-{fid}-{key}" for key in f["units"]}
        for key, (name, cat, arm, h2h, shooting, morale, stam, cost, special) in f["units"].items():
            famous_units.append(dict(
                id=ids[key], name=name, category=cat, type=cat, armament=arm, handToHand=h2h, shooting=shooting,
                morale=morale, stamina=stam, **({"special": special} if special else {}), cost=cost,
            ))
        cats = {ids[k]: v[1] for k, v in f["units"].items()}
        slots = []
        for slot in f["slots"]:
            label, keys, lo, hi, *rest = slot
            limits, army_caps, over = (rest + [None, None, None])[:3]
            entry = dict(label=label, unitIds=[ids[k] for k in keys], min=lo, max=hi)
            if limits:
                entry["unitLimits"] = [dict(unitId=ids[k], max=n) for k, n in limits.items()]
            if army_caps:
                entry["unitCaps"] = [dict(unitId=ids[k], armyMax=n) for k, n in army_caps.items()]
            if over:
                entry["periodOverrides"] = {
                    y: {k: ([dict(unitId=ids[u], max=n) for u, n in v.items()] if k == "unitLimits" else v)
                        for k, v in o.items()}
                    for y, o in over.items()
                }
            slots.append(entry)
        opts = []
        for opt in f["options"]:
            kind, cost, applies, limit, *periods = opt
            label, gains, h2h = KINDS[kind]
            if applies == "all":
                applied = list(cats)
            elif applies in ("infantry", "cavalry"):
                applied = [i for i, c in cats.items() if c.lower() == applies]
            else:
                applied = [ids[k] for k in applies]
            o = dict(id=f"{fid}-{kind}", label=label, cost=cost, appliesTo=applied)
            group = "special" if f["per_regiment"] == "one" else GROUPS.get(kind)
            if f["per_regiment"] == "two-or" and kind in ("rebel", "tough"):
                group = "yell-or-tough"
            if group:
                o["group"] = group
            if gains:
                o["addSpecial"] = gains
            if h2h:
                o["statBonus"] = {"handToHand": h2h}
            if isinstance(limit, int):
                o["limit"] = {"max": limit, "armyWide": True}
            elif limit:
                o["limit"] = {"share": {"fraction": fraction(limit)}, "armyWide": True}
            if periods:
                o["periods"] = periods[0]
            opts.append(o)
        commander = {"cavalry": f"{p}-cavalry-general", "stonewall": f"{p}-stonewall-general"}.get(f.get("commander"), cmd)
        brigade = dict(id=f"{p}-{fid}", name=f["name"], min=0, max=f["max"], commanderUnitId=commander, slots=slots,
                       options=opts, note=f["note"])
        if f.get("periods") and f["periods"] != YEARS:
            brigade["periods"] = f["periods"]
        if f.get("regiments"):
            lo, hi = f["regiments"]
            brigade["maxBattalions"] = dict(min=lo, max=hi, noun="regiments")
        brigades.append(brigade)
    for cap in caps:
        if cap.get("label") == "batteries":
            cap["unitIds"] += [u["id"] for u in famous_units if u["category"] == "Artillery"]
            cap["share"]["of"] += [u["id"] for u in famous_units]

    notes = [*COMMON_NOTES, *nation["org"], *NAMED_NOTES.get(nation["id"], [])]
    if FAMOUS.get(nation["id"]):
        notes.append(
            "Famous units and formations are brigades of their own, offered in the years the book gives for them: "
            + ", ".join(f["name"] for f in FAMOUS[nation["id"]]) + ". Each brigade's card says what it was and any rule the builder doesn't check."
        )
    if any(f["per_regiment"] != "one" for f in FAMOUS.get(nation["id"], [])):
        notes.append("Where a famous formation's regiments may take up to two special rules, the builder keeps apart only those that can't be combined (two Elite ratings, or Rebel Yell with Tough Fighters where the book says or); check you've taken no more than two.")
    if nation["misprints"]:
        notes.append("Costs are as the book prints them, though some look like misprints: " + " ".join(nation["misprints"]))

    return dict(
        id=nation["id"],
        name=nation["name"],
        blurb=nation["blurb"],
        flagFile=nation["flag"],
        periods=[dict(id=y, label=y, years="") for y in YEARS],
        periodRequired=True,
        unitNouns={"Infantry": ["infantry regiment", "infantry regiments"], "Cavalry": ["cavalry regiment", "cavalry regiments"]},
        units=[*commanders, *all_units, *famous_units],
        brigades=brigades,
        armyUnitCaps=caps,
        commanderRatingLimits=rating_limits,
        upgradesModelled=True,
        notes=notes,
        specialRules=SPECIAL_RULES,
    )


def dumps(value, indent=0):
    """JSON with two-space indents, but lists of plain values (unit ids, periods) kept on one line"""
    pad = "  " * indent
    if isinstance(value, dict):
        if not value:
            return "{}"
        items = [f'{pad}  {json.dumps(k)}: {dumps(v, indent + 1)}' for k, v in value.items()]
        return "{\n" + ",\n".join(items) + f"\n{pad}}}"
    if isinstance(value, list) and any(isinstance(v, (dict, list)) for v in value):
        return "[\n" + ",\n".join(f"{pad}  {dumps(v, indent + 1)}" for v in value) + f"\n{pad}]"
    return json.dumps(value, ensure_ascii=False)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for nation in NATIONS:
        data = build(nation)
        (OUT / f"{nation['id']}.json").write_text(dumps(data) + "\n")
        print(nation["id"], len(data["units"]), "units,", len(data["brigades"][0]["options"]), "options")


if __name__ == "__main__":
    main()
