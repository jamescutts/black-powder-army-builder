"""Writes Rebellion! (Black Powder, the American War of Independence, 1775-1783) army lists as nation JSON.

The book has no army lists and no points: its author holds fixed lists "wholly inappropriate" for the war (p. 62)
and rates the troops afresh for each of its 17 scenarios. So these lists are built from those scenarios' stat
tables (pp. 66-147): each unit is the troop type as the book most often rates it at standard size, and the ratings
the book gives it in other battles are upgrades and downgrades. They are `noPoints` lists with no shares, as the
book sets none: the builder counts units and leaves the make-up of the army to the players and their scenario.

Three lists: the Crown's forces (British, Hessians, Loyalists and Indians), the Rebels (Continentals, state troops
and militia) and the French. The commanders of note (pp. 54-61) are the famous generals, with the Staff Ratings and
characteristics the book suggests for them.

Run from the repository root:  python3 scripts/lists/rebellion.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from last_argument_of_kings import ART, CAV, INF, Army, famous, rated  # noqa: E402
from awi_portraits import PORTRAITS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/supplements/rebellion/nations"

MUSKET, RIFLE, SABRE = "Smoothbore Musket", "Rifled Musket", "Sabre"
LIGHT_GUN, MEDIUM_GUN, HEAVY_GUN, HOWITZER = ("Smoothbore Light Artillery", "Smoothbore Artillery",
                                             "Smoothbore Heavy Artillery", "Smoothbore Howitzer")
REG_INF, IRR_INF, REG_CAV, IRR_CAV = "Regular Infantry", "Irregular Infantry", "Regular Cavalry", "Irregular Cavalry"
FOOT_ART = "Artillery"

MUST_SKIRMISH = "Must use skirmish formation"
MAY_SKIRMISH = "May use skirmish formation"

COMMON_NOTES = [
    "Rebellion! has no army lists or points: its author rates the troops afresh for each battle. These lists are "
    "built from its 17 scenarios' stat tables, each unit as the book most often rates it at standard size, so the "
    "builder counts units, not points.",
    "The book sets no shares or brigade organisation: any brigade may take any of the list's units, in any number. "
    "Build to a scenario, or agree the forces with your opponent.",
    "Upgrades and downgrades are the other ratings the book gives the same troops in its battles: pick those that "
    "suit the battle, as the author does. Units the book fields Large or Small change size as the core rules say.",
    "Each famous general's Staff Rating and characteristics are the book's suggestions. The characteristics (Timid, "
    "Aggressive, Headstrong and the like) are the core rules' optional personal qualities.",
]

# Using Black Powder to recreate the rebellion (pp. 62-65), paraphrased
PERIOD_RULES = [
    "Broken brigades (the author's amendment, p. 62): a brigade is broken only when more than half its units are "
    "destroyed or Shaken, as the battles were small.",
    "Morale saves (the author's amendment, p. 62): however good a unit's save, a roll of 1 or 2 always fails, so "
    "that cover and terrain still count against the best troops.",
    "Formations (p. 65): attack column only where a scenario calls for it, to storm fortifications or a crossing. "
    "Square was all but unknown (players may keep it), and there is no mixed formation: skirmishers fought apart "
    "from the battle line.",
    "Woods (p. 65): skirmishers move through woods at full speed and infantry in line at half speed; line of sight "
    "in woods is limited battle by battle, as the woods were thick or open.",
    "Any infantry may take to the trees: in most battles the book lets units use skirmish formation in woods.",
]

# The book's verdict on rules that don't suit the war (pp. 63-65)
CROWN_RULES = [
    "Ferocious Charge (p. 63): the book's favourite way of showing the redcoats' use of the bayonet against rebels "
    "who seldom stood to meet it: re-roll misses when charging into hand-to-hand.",
    "Elite (p. 63): British infantry kept their advance in the face of the enemy's fire: the book usually gives "
    "grenadiers and light infantry Elite 4+, sometimes Elite 3+.",
]


def slug(text):
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-")


class Rebellion(Army):
    """A Last Argument of Kings army with this book's notes and rules in place of that book's"""

    def build(self, blurb, flags, group, notes=(), special_rules=()):
        nation = super().build(blurb, flags, group, notes, special_rules)
        nation["notes"] = COMMON_NOTES + list(notes) + self.notes
        nation["specialRules"] = list(special_rules) + PERIOD_RULES
        if group is None:
            del nation["group"]
        return nation


def morale(save, label=None):
    """A better or worse Morale save than the unit's own, e.g. morale(3) on a 4+ unit"""
    return {"label": label or f"Morale {save}+", "id": f"morale-{save}", "add": [], "group": "morale",
            "morale": save}


def sizes(a, key, *, large=True, small=True):
    if large:
        a.upgrade(key, {"label": "Large", "id": "large", "add": [], "group": "size", "size": "large"})
    if small:
        a.upgrade(key, {"label": "Small", "id": "small", "add": [], "group": "size", "size": "small"})


def unit(a, key, name, cat, kind, arm, h2h, sh, mor, sta, special=(), up=(), *, large=True, small=True):
    """A unit with its upgrades; a morale() upgrade becomes a statBonus against the unit's own save"""
    a.add(key, name, cat, kind, arm, h2h, sh, mor, sta, special)
    for o in up:
        if isinstance(o, dict) and "morale" in o:
            o = dict(o)
            o["statBonus"] = {"morale": o.pop("morale") - mor}
        a.upgrade(key, o)
    if cat != ART:
        sizes(a, key, large=large, small=small)


def guns(a, rules=()):
    """The book's artillery, told apart by range (p. 62), often fielded in pairs"""
    up = ["Marauders"]
    unit(a, "light-art", "Light Artillery (3- and 4-pounders)", ART, FOOT_ART, LIGHT_GUN, 1, "3-2-1", 4, 2,
         ['Range 36"', *rules], up)
    unit(a, "medium-art", "Medium Artillery (6-pounders)", ART, FOOT_ART, MEDIUM_GUN, 1, "3-2-1", 4, 2,
         ['Range 48"', *rules], up)
    unit(a, "heavy-art", "Heavy Artillery (12-pounders and heavier)", ART, FOOT_ART, HEAVY_GUN, 1, "3-2-1", 4, 2,
         ['Range 60"', *rules], up)
    unit(a, "howitzer", "Howitzers", ART, FOOT_ART, HOWITZER, 1, "2-2-2", 4, 2, ['Range 48"', *rules], up)


def command(a, chief, brigade):
    a.command(
        [rated("Average Commander", 8), rated("Excellent Commander", 9), rated("Poor Commander", 7),
         rated("Idiot Commander", 6), *chief],
        [rated("Average Commander", 8), rated("Excellent Commander", 9), rated("Poor Commander", 7),
         rated("Idiot Commander", 6), *brigade],
    )


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


# ─── The Crown's forces (pp. 18-27, 50-51; commanders pp. 54-57) ───────────────────────────────────────────────

GAGE = famous("Lieutenant-General Thomas Gage", 6, [
    "His British units gain Reliable, but he struggles along with a Staff Rating of 6",
], "1775")
HOWE = famous("Lieutenant-General Sir William Howe", 9, [
    "An exceptional battlefield commander, he failed to exploit his victories: if using personal qualities, Timid "
    "(Low Aggression)",
], "1775-1778")
CARLETON = famous("Lieutenant-General Sir Guy Carleton", 8, [
    "Competent if unimaginative; his pursuit of the rebels in 1776 lacked vigour: players may make him Timid (Low "
    "Aggression)",
])
CORNWALLIS = famous("Lieutenant-General Charles, Earl Cornwallis", 9, [
    "The most tactically able British commander of the war; if using personal qualities, Aggressive (High "
    "Aggression)",
])
BURGOYNE = famous("Major-General Sir John Burgoyne", 7, [
    "Brave and audacious but too much the gambler: Aggressive and Decisive",
], "1777")
CLINTON = famous("Lieutenant-General Sir Henry Clinton", 8, [
    "Headstrong as a subordinate. As Commander-in-Chief, the book suggests leaving him off the table and letting his "
    "subordinates act on their own",
])
TARLETON = famous("Colonel Banastre Tarleton", 8, [
    "Brave, inspirational and impetuous: Aggressive (High Aggression); Headstrong (High Independence) if he commands "
    "the army. The book allows him Staff Rating 9 at his best",
], "1778-1781")
WEBSTER = famous("Colonel James Webster", 9, [
    "When a unit he is with is disordered by shooting, roll a die: on 1-3 it ignores the disorder, on a 6 it is "
    "disordered and Webster is killed",
], "1778-1781")
RIEDESEL = famous("Major-General Friedrich, Baron von Riedesel", 8, [
    "A professional officer who led his Germans with great skill and bravery; perhaps higher than 8, as the "
    "scenario suggests",
], "1776-1781")


def crown():
    a = Rebellion("rebellion-crown", "The Crown's Forces", "rbc-")
    command(a, [HOWE, CORNWALLIS, CLINTON, CARLETON, BURGOYNE, GAGE], [CORNWALLIS, CLINTON, TARLETON, WEBSTER, RIEDESEL])

    # British regulars
    unit(a, "line", "British Line Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, [],
         ["Ferocious Charge", "Crack", "First Fire", "Steady", "Superbly Drilled", morale(3, "Veteran (Morale 3+)")])
    unit(a, "grenadiers", "British Grenadiers", INF, REG_INF, MUSKET, 7, 3, 3, 3, ["Elite 4+"],
         ["Ferocious Charge", "Steady", "Crack", {"label": "Elite 3+", "id": "elite-3", "add": ["Elite 3+"],
                                                  "removeSpecial": ["Elite 4+"]}])
    unit(a, "light", "British Light Infantry", INF, REG_INF, MUSKET, 6, 3, 3, 3, ["Elite 4+", "Marauders", MAY_SKIRMISH],
         ["Ferocious Charge", "Steady", "Crack", {"label": "Elite 3+", "id": "elite-3", "add": ["Elite 3+"],
                                                  "removeSpecial": ["Elite 4+"]}])
    unit(a, "guards", "Brigade of Guards", INF, REG_INF, MUSKET, 8, 4, 4, 4, ["Large"], ["Ferocious Charge", "Steady"],
         large=False)
    unit(a, "marksmen", "Marksmen and Scouts", INF, IRR_INF, MUSKET, 6, 3, 3, 3, ["Sharpshooters", MUST_SKIRMISH],
         [morale(4), morale(5)], large=False)
    unit(a, "light-dragoons", "British Light Dragoons", CAV, REG_CAV, SABRE, 6, None, 3, 3, ["Marauders"],
         [morale(4)], large=False)
    unit(a, "foot-dragoons", "Dismounted Dragoons", INF, REG_INF, "Smoothbore Carbine", 4, 2, 4, 2, ["Small", MUST_SKIRMISH],
         large=False, small=False)

    # The Germans
    unit(a, "hessian", "Hessian Musketeers and Fusiliers", INF, REG_INF, MUSKET, 6, 3, 4, 3, [],
         ["First Fire", "Steady", morale(3, "Veteran (Morale 3+)")])
    unit(a, "hessian-grenadiers", "Hessian Grenadiers", INF, REG_INF, MUSKET, 6, 3, 3, 4, [],
         ["Steady", "Ferocious Charge"])
    unit(a, "jagers", "Jägers", INF, REG_INF, RIFLE, 4, 2, 3, 3, ["Small", "Sharpshooters", "Marauders", MUST_SKIRMISH],
         [morale(4)], large=False, small=False)

    # Loyalists and Indians
    unit(a, "loyalists", "Loyalist Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, [],
         ["First Fire", "Unreliable", morale(5, "Raw (Morale 5+)")])
    unit(a, "loyalist-light", "Loyalist Light Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, ["Marauders", MAY_SKIRMISH],
         ["First Fire", "Sharpshooters"])
    unit(a, "loyalist-rifles", "Loyalist Riflemen", INF, IRR_INF, RIFLE, 1, 1, 4, 1, ["Tiny", "Sharpshooters",
                                                                                     MUST_SKIRMISH],
         large=False, small=False)
    unit(a, "loyalist-cav", "Loyalist Cavalry (Legion Dragoons)", CAV, REG_CAV, SABRE, 6, None, 4, 3, [],
         ["Marauders", morale(5)])
    unit(a, "indians", "Indian Warriors", INF, IRR_INF, "Muskets and hand weapons", 6, 1, 5, 3,
         ["Wavering", "Unreliable", MUST_SKIRMISH], ["Bloodthirsty"], large=False)

    guns(a)
    return a.build(
        "The King's army in America: redcoat regulars and their grenadiers and light infantry, the hired regiments "
        "of Hesse and Brunswick with their jägers, Loyalist provincials and legions, and Indian allies, from Bunker "
        "Hill to Yorktown.",
        ["/flags/britain-1707.svg"], None,
        notes=[
            "From the Crown forces' stat tables in the book's scenarios. British line infantry are most often 6/3/4+/3, "
            "grenadiers and light infantry 7/3/3+/3 and 6/3/3+/3.",
            "Hessians fought in close order and moved more slowly than the British (p. 52): at Chatterton's Hill the "
            "book limits them to two moves an order.",
            "Indians fought in the woods and seldom stood in a hard battle: the book makes them Wavering, and gives "
            "them Bloodthirsty only when fighting in large numbers in woods (p. 63).",
            "Loyalist riflemen are Ferguson's corps and the like: a Tiny unit, as the book fields them.",
        ],
        special_rules=CROWN_RULES,
    )


# ─── The Rebels (pp. 28-45; commanders pp. 58-60) ─────────────────────────────────────────────────────────────

WASHINGTON = famous("General George Washington", 9, [
    "At the start of a battle he commands, roll three dice: if the total is at least the army's number of units his "
    "Staff Rating is 9, otherwise 7",
    "While he commands, every rebel commander blunders on 11 or 12",
    "A unit he is with may re-roll a failed Break test",
    "He may never act as another general's subordinate",
])
GATES = famous("Major-General Horatio Gates", 7, [
    "Timid (Low Aggression) and Hesitant (Low Decisiveness); players may lower his subordinates' Staff Ratings too",
], "1777-1780")
GREENE = famous("Major-General Nathanael Greene", 8, [
    "An able strategist but less able tactician: no more than 8, and 7 may suit. Reluctant to risk his regulars: "
    "Timid when ordering Continental infantry",
], "1780-1781")
MORGAN = famous("Colonel Daniel Morgan", 8, [
    "A tough fighter who could get the best from the militia: at least 8, and 9 in some battles",
])
ARNOLD = famous("Major-General Benedict Arnold", 8, [
    "Brave and inspiring but independently minded: Aggressive (High Aggression) and Headstrong (High Independence)",
], "1775-1780")
STEUBEN = famous("Major-General Friedrich, Baron von Steuben", 8, [
    "Professional and competent; his drill is best shown by better Continental infantry from 1778",
], "1778-1781")
LAFAYETTE = famous("Major-General the Marquis de Lafayette", 8, [
    "Aggressive but not reckless. He and any commander under him roll two dice for the effect of a blunder and "
    "choose which to use",
], "1777-1781")


def rebels():
    a = Rebellion("rebellion-rebels", "The Rebels", "rbr-")
    command(a, [WASHINGTON, GREENE, GATES, LAFAYETTE, MORGAN], [ARNOLD, MORGAN, STEUBEN, LAFAYETTE])

    unit(a, "continentals", "Continental Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, [MAY_SKIRMISH],
         ["First Fire", "Elite 4+", "Steady", morale(3, "Veteran (Morale 3+)")])
    unit(a, "elite-continentals", "Elite Continentals (Maryland, Delaware and veterans)", INF, REG_INF, MUSKET,
         6, 3, 3, 3, ["Steady"], ["First Fire", "Bloodthirsty", "Valiant", morale(2, "Morale 2+")])
    unit(a, "continental-light", "Continental Light Infantry", INF, REG_INF, MUSKET, 6, 3, 4, 3, [MAY_SKIRMISH],
         ["Sharpshooters", "First Fire", "Tough Fighters", morale(3, "Veteran (Morale 3+)")])
    unit(a, "state", "State Troops and Levies", INF, REG_INF, MUSKET, 5, 3, 5, 3, [],
         ["First Fire", morale(4)])
    unit(a, "militia", "Militia", INF, IRR_INF, MUSKET, 4, 3, 5, 3, [MAY_SKIRMISH],
         ["Wavering", "Unreliable", "First Fire", "Ferocious Charge", morale(4, "Veteran (Morale 4+)"),
          morale(3, "Hardened veterans (Morale 3+)")])
    unit(a, "riflemen", "Riflemen", INF, IRR_INF, RIFLE, 2, 2, 4, 2, ["Small", "Sharpshooters", "Marauders",
                                                                     MAY_SKIRMISH],
         [morale(3), morale(5)], large=False, small=False)
    unit(a, "light-dragoons", "Continental Light Dragoons", CAV, REG_CAV, SABRE, 6, None, 4, 3, ["Marauders"],
         [morale(3, "Veteran (Morale 3+)")], large=False)
    unit(a, "mounted-militia", "Mounted Militia", CAV, IRR_CAV, MUSKET, 6, 1, 5, 3, [], ["Wavering"], large=False)

    guns(a)
    return a.build(
        "The Continental Army and the militia of the thirteen states: Washington's regulars, drilled by von Steuben "
        "into a match for the redcoats, the Maryland and Delaware lines, state levies, frontier riflemen and the "
        "militia who stood behind rail fences from Bunker Hill to Cowpens.",
        ["/flags/usa-1777.svg"], None,
        notes=[
            "From the rebels' stat tables in the book's scenarios. Continentals are most often 6/3/4+/3, the best of "
            "them 3+; militia vary most, from 5+ to 3+ for the veterans at Hanging Rock.",
            "Militia are given here at 4/3/5+/3, so that a Large unit is the book's usual 6/4/5+/4: the militia had "
            "few bayonets and fought poorly hand-to-hand.",
            "Southern militia ran in several battles: the book makes them Wavering against British regulars, but "
            "they were far steadier when ambushing a weaker enemy (p. 65).",
            "Continental infantry improve from 1778, after von Steuben's drill (p. 52): take Veteran or Elite 4+ for "
            "the later battles.",
            "French troops fought beside the rebels at Newport and Yorktown: field them from The French list as a "
            "force of their own under Rochambeau.",
        ],
    )


# ─── The French (pp. 46-49; commanders p. 61) ─────────────────────────────────────────────────────────────────

ROCHAMBEAU = famous("Lieutenant-General the Comte de Rochambeau", 8, [
    "May re-roll a failed order once in each battle",
    "Commands only French troops: he may serve under Washington, but never commands rebel generals or units",
], "1780-1781")
LAUZUN = famous("Colonel Armand-Louis, Duc de Lauzun", 8, [
    "A responsible and skilled officer, his flamboyance no sign of impetuousness",
], "1780-1781")


def french():
    a = Rebellion("rebellion-french", "The French", "rbf-")
    command(a, [ROCHAMBEAU], [LAUZUN])

    unit(a, "fusiliers", "French Fusiliers", INF, REG_INF, MUSKET, 6, 3, 4, 3, [], ["First Fire", "Steady"])
    unit(a, "grenadiers", "French Grenadiers", INF, REG_INF, MUSKET, 7, 3, 3, 3, ["Elite 4+"], ["Steady"])
    unit(a, "chasseurs", "French Chasseurs", INF, REG_INF, MUSKET, 4, 2, 4, 2, ["Small", MAY_SKIRMISH],
         large=False, small=False)
    unit(a, "hussars", "Lauzun's Hussars", CAV, REG_CAV, "Sabre and spear", 6, None, 4, 3, ["Marauders"],
         large=False)
    guns(a)
    return a.build(
        "Rochambeau's expeditionary army and the detachments of d'Estaing's fleet: white-coated regulars in "
        "close order, their grenadiers and chasseurs, and the hussars of Lauzun's Legion, at Newport, Savannah and "
        "Yorktown.",
        ["/flags/france-bourbon.svg"], None,
        notes=[
            "From the French stat tables at Newport and Gloucester Point. The book's French detachments at Newport "
            "were small units; field them Small if you like.",
            "The French fought few battles in America and kept to three-deep close order (p. 52); for a hypothetical "
            "battle the book suggests they may have taken up looser formations. At Newport it limits them to two "
            "moves an order.",
            "The book doesn't use Lancers for Lauzun's hussars, though some carried spears (p. 64).",
            "The French fought beside the rebels: field this list as a force of its own alongside a Rebel army.",
        ],
    )


# Each commander of note's portrait, where there is one (none of Webster survives on Commons)
for general, key in ((GAGE, "gage"), (HOWE, "howe"), (CARLETON, "carleton"), (CORNWALLIS, "cornwallis"),
                     (BURGOYNE, "burgoyne"), (CLINTON, "clinton"), (TARLETON, "tarleton"), (RIEDESEL, "riedesel"),
                     (WASHINGTON, "washington"), (GATES, "gates"), (GREENE, "greene"), (MORGAN, "morgan"),
                     (ARNOLD, "arnold"), (STEUBEN, "steuben"), (LAFAYETTE, "lafayette"), (ROCHAMBEAU, "rochambeau"),
                     (LAUZUN, "lauzun")):
    general["portrait"] = PORTRAITS[key]


if __name__ == "__main__":
    for nation in (crown(), rebels(), french()):
        write(nation)
