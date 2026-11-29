"""
Writes the American Civil War's historical forces of 1861: First Bull Run (src/data/battles/first-bull-run.json),
built from Glory Hallelujah!'s 1861 lists for the Eastern theatre.

    python3 scripts/forces/acw_1861.py && npm run check:forces

Sources (see SOURCES): Wikipedia's Union and Confederate orders of battle for First Bull Run. Summaries are our own
words; ratings.py sets Staff Ratings.
"""

import json
from pathlib import Path

import ratings
from hundred_days import bde, cmd, force, u

OUT = Path(__file__).resolve().parents[2] / "src" / "data" / "battles"

UE = "union-east"
CE = "confederate-east"
US = "Union"
CS = "Confederate"
ACW = "american-civil-war"


def wiki(slug, label):
    return {"label": f"{label} (Wikipedia)", "url": f"https://en.wikipedia.org/wiki/{slug}"}


# ---------------------------------------------------------------- Builders

def ue_inf(name, unit="ue-inf-sb-s2", **kw):
    return u(unit, name, **kw)


def ue_bde(name, commander, regiments, battery=None):
    units = [r if isinstance(r, dict) else ue_inf(r) for r in regiments]
    if battery:
        units.append(battery)
    return bde("ue-infantry-brigade", name, commander, units)


def ce_inf(name, unit="ce-inf-sb-s2", **kw):
    return u(unit, name, **kw)


def ce_bde(name, commander, regiments, battery=None):
    units = [r if isinstance(r, dict) else ce_inf(r) for r in regiments]
    if battery:
        units.append(battery)
    return bde("ce-infantry-brigade", name, commander, units)


def acw_force(id_, nation, name, formation, side, summary, brigades, commander=None, notes=(), missing=(), period="1861"):
    general = "ue-commanding-general" if nation.startswith("union") else "ce-commanding-general"
    f = force(id_, nation, name, formation, side, summary, brigades, command=[cmd(general, commander)], notes=list(notes))
    f["period"] = period
    if missing:
        f["missing"] = [{"name": n, "reason": r} for n, r in missing]
    return f


# ---------------------------------------------------------------- Notes shared by the forces of 1861

ARMS_US = ("No order of battle gives each regiment's arms. Most volunteer regiments of 1861 still carried smoothbore "
           "muskets, so they're shown as Smoothbore Musket Infantry at Stamina 2; the Regulars are Rifled, at Stamina 3.")
ARMS_CS = ("No order of battle gives each regiment's arms. Most Confederate regiments of 1861 carried smoothbore muskets, "
           "so they're shown as Smoothbore Musket Infantry at Stamina 2, the smaller battalions and detachments among them.")
GUNS = ("The orders of battle don't give the batteries' guns. The regular and Rhode Island batteries known for their "
        "Parrott and James rifles are shown as 3\" Rifle batteries, the rest as smoothbores.")
GUNS_CS = "The orders of battle don't give the batteries' guns; most Confederate batteries of 1861 had 6 pdr smoothbores, so they're shown that way."
DIVISION = ("Glory Hallelujah! doesn't build divisional generals, so the division's commander leads it as the force's "
            "Commanding General.")

# ================================================================ First Bull Run, 21 July 1861

FIRST_BULL_RUN = {
    "id": "first-bull-run", "name": "First Bull Run (First Manassas)", "date": "21 July 1861", "campaign": ACW,
    "summary": "The war's first great battle, fought by two armies of volunteers who had hardly drilled together. McDowell "
               "marched out of Washington to turn Beauregard's left along Bull Run; his flanking column crossed at Sudley "
               "Ford and drove the Confederates back from Matthews Hill onto Henry Hill. There Jackson's Virginians held, "
               "Johnston's brigades came up from the Shenandoah by rail, and a counter-attack in the late afternoon broke "
               "the Federal line, which fell back over Bull Run and then fled in disorder towards Washington.",
    "sources": [wiki("First_Battle_of_Bull_Run_order_of_battle:_Union", "First Battle of Bull Run order of battle: Union"),
                wiki("First_Battle_of_Bull_Run_order_of_battle:_Confederate", "First Battle of Bull Run order of battle: Confederate"),
                wiki("First_Battle_of_Bull_Run", "First Battle of Bull Run")],
    "forces": [
        acw_force(
            "first-bull-run-tyler", UE, "Tyler's First Division", "McDowell's Army of Northeastern Virginia", US,
            "Opened the battle with a feint at the Stone Bridge. Sherman's brigade then crossed Bull Run by a farm ford and "
            "joined the fight for Henry Hill, where the 69th and 79th New York were thrown back, and Keyes's brigade "
            "pushed up the slope beyond; Richardson's brigade stood guard at Blackburn's Ford.",
            [ue_bde("Keyes's 1st Brigade", "Col Erasmus D. Keyes", ["1st Connecticut", "2nd Connecticut", "3rd Connecticut", "2nd Maine"]),
             ue_bde("Schenck's 2nd Brigade", "Brig-Gen Robert C. Schenck", ["2nd New York Militia", "1st Ohio", "2nd Ohio"],
                    u("ue-art-3in", "Battery E, 2nd US Artillery (Carlisle)")),
             ue_bde("Sherman's 3rd Brigade", "Col William T. Sherman", ["13th New York", "69th New York", "79th New York", "2nd Wisconsin"],
                    u("ue-art-12pdr", "Battery E, 3rd US Artillery (Ayres)")),
             ue_bde("Richardson's 4th Brigade", "Col Israel B. Richardson", ["1st Massachusetts", "2nd Michigan", "3rd Michigan", "12th New York"],
                    u("ue-art-12pdr", "Battery M, 2nd US Artillery (Hunt)"))],
            "Brig-Gen Daniel Tyler",
            notes=[DIVISION, ARMS_US, GUNS],
            missing=[("Battery G, 1st US Artillery (two sections)", "Hains's 30 pdr Parrott and Edwards's section, split between Schenck and Richardson; a brigade takes only one battery")],
        ),
        acw_force(
            "first-bull-run-hunter", UE, "Hunter's Second Division", "McDowell's Army of Northeastern Virginia", US,
            "The head of the flanking column, it crossed at Sudley Ford after a long night march. Burnside's brigade ran into "
            "Evans on Matthews Hill and, with Porter's, drove the Confederates back to Henry Hill; Griffin's guns, pushed "
            "forward onto the hill, were lost when a Virginia regiment they took for friends fired into them.",
            [ue_bde("Porter's 1st Brigade", "Col Andrew Porter",
                    ["8th New York Militia", "14th Brooklyn (14th New York Militia)", "27th New York",
                     ue_inf("US Regular Infantry Battalion (Sykes)", "ue-inf-rm-s3", options=["steady-infantry"]),
                     "US Marine Battalion"],
                    u("ue-art-3in6", "Battery D, 5th US Artillery (Griffin)")),
             ue_bde("Burnside's 2nd Brigade", "Col Ambrose E. Burnside", ["2nd New Hampshire", "71st New York Militia", "1st Rhode Island", "2nd Rhode Island"],
                    u("ue-art-3in6", "2nd Rhode Island Battery (Reynolds)"))],
            "Col David Hunter",
            notes=[DIVISION, ARMS_US, GUNS,
                   "Sykes's battalion of Regulars is Steady, as the 1861 list allows. The Marines' four companies are an "
                   "ordinary regiment here: the list's Marines come only in a Naval Landing Party."],
            missing=[("US Cavalry Battalion (Palmer)", "Seven companies of Regular cavalry: a cavalry brigade needs two regiments")],
        ),
        acw_force(
            "first-bull-run-heintzelman", UE, "Heintzelman's Third Division", "McDowell's Army of Northeastern Virginia", US,
            "Followed Hunter round by Sudley Ford and carried the fight onto Henry Hill. Ricketts's and Griffin's batteries "
            "went up with it and were taken and retaken through the afternoon; the 11th New York Fire Zouaves were broken "
            "by Stuart's cavalry, and Howard's brigade, the last to arrive, was the first swept away in the rout.",
            [ue_bde("Franklin's 1st Brigade", "Col William B. Franklin", ["5th Massachusetts", "11th Massachusetts", "1st Minnesota"],
                    u("ue-art-3in6", "Battery I, 1st US Artillery (Ricketts)")),
             ue_bde("Willcox's 2nd Brigade", "Col Orlando B. Willcox", ["1st Michigan", "4th Michigan", "11th New York (Fire Zouaves)", "38th New York"],
                    u("ue-art-6pdr", "Battery D, 2nd US Artillery (Arnold)")),
             ue_bde("Howard's 3rd Brigade", "Col Oliver O. Howard", ["3rd Maine", "4th Maine", "5th Maine", "2nd Vermont"])],
            "Col Samuel P. Heintzelman",
            notes=[DIVISION, ARMS_US, GUNS],
            missing=[("4th Pennsylvania", "Its ninety days up, it marched home the morning of the battle")],
        ),
        acw_force(
            "first-bull-run-miles", UE, "Miles's Fifth Division", "McDowell's Army of Northeastern Virginia", US,
            "Held in reserve at Centreville and on the army's left by Blackburn's Ford. Blenker's brigade, mostly German "
            "regiments, covered the road as the beaten army streamed back through Centreville.",
            [ue_bde("Blenker's 1st Brigade", "Col Louis Blenker", ["8th New York", "29th New York", "39th New York (Garibaldi Guard)", "27th Pennsylvania"],
                    u("ue-art-6pdr", "Battery A, 2nd US Artillery (Tidball)")),
             ue_bde("Davies's 2nd Brigade", "Col Thomas A. Davies", ["16th New York", "18th New York", "31st New York", "32nd New York"],
                    u("ue-art-6pdr", "Battery G, 2nd US Artillery (Greene)"))],
            "Col Dixon S. Miles",
            notes=[DIVISION, ARMS_US, GUNS],
            missing=[("Brookwood's New York Battery", "The 8th New York Militia's own guns; a brigade takes only one battery")],
        ),
        acw_force(
            "first-bull-run-shenandoah", CE, "Johnston's Army of the Shenandoah", "Joseph E. Johnston's army, come by rail from Winchester", CS,
            "Slipped away from Patterson in the Valley and came to Manassas by the railroad. Bee's and Bartow's brigades "
            "met the Federal flanking attack and were driven back to Henry Hill, where Jackson's brigade stood \"like a "
            "stone wall\"; Elzey's brigade arrived from the railroad in time for the final counter-attack. Bee and Bartow "
            "were killed.",
            [bde("ce-stonewall-brigade", "Jackson's 1st Brigade", "Brig-Gen Thomas J. Jackson",
                 [u("ce-stonewall-brigade-sb", "2nd Virginia"), u("ce-stonewall-brigade-sb", "4th Virginia"),
                  u("ce-stonewall-brigade-sb", "5th Virginia"), u("ce-stonewall-brigade-rm", "27th Virginia"),
                  u("ce-stonewall-brigade-rm", "33rd Virginia"), u("ce-stonewall-brigade-bty", "Rockbridge Artillery")]),
             ce_bde("Bartow's 2nd Brigade", "Col Francis S. Bartow", ["7th Georgia", "8th Georgia"],
                    u("ce-art-6pdr", "Wise Artillery (Pelham)")),
             ce_bde("Bee's 3rd Brigade", "Brig-Gen Barnard E. Bee", ["4th Alabama", "2nd Mississippi", "11th Mississippi (two companies)", "6th North Carolina"],
                    u("ce-art-6pdr", "Staunton Artillery (Imboden)")),
             ce_bde("Kirby Smith's 4th Brigade", "Brig-Gen Edmund Kirby Smith", ["1st Maryland Battalion", "3rd Tennessee", "10th Virginia"],
                    u("ce-art-6pdr", "Culpeper Artillery (Beckham)"))],
            "Gen Joseph E. Johnston",
            notes=[ARMS_CS, GUNS_CS,
                   "The Stonewall Brigade's list takes at most three smoothbore regiments, so the two smallest, the 27th and "
                   "33rd, are its Rifled ones.",
                   "Kirby Smith was wounded as his brigade came into action, and Elzey led it in the counter-attack."],
            missing=[("1st Virginia Cavalry (Stuart)", "A single cavalry regiment: a cavalry brigade needs two"),
                     ("Thomas Artillery (Stanard)", "Not attached to a brigade")],
        ),
        acw_force(
            "first-bull-run-left", CE, "Beauregard's Left", "Evans's, Cocke's and Early's brigades, Army of the Potomac", CS,
            "Evans's little demi-brigade saw the Federal column coming round by Sudley and turned to meet it on Matthews "
            "Hill, holding it for an hour with Wheat's Louisiana Tigers. Cocke's brigade and Hampton's Legion joined the "
            "fight for Henry Hill, and Early's brigade, marched across from the right, came in on the Federal flank at "
            "Chinn Ridge to finish the battle.",
            [ce_bde("Evans's 7th (Demi) Brigade", "Col Nathan G. Evans",
                    ["1st Louisiana Special Battalion (Wheat's Tigers)", "4th South Carolina", ce_inf("Hampton's Legion (infantry)", "ce-inf-sb-s3")],
                    u("ce-art-6pdr", "Lynchburg Artillery, second section (Davidson)")),
             ce_bde("Cocke's 5th Brigade", "Col Philip St George Cocke", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia", "49th Virginia (three companies)"],
                    u("ce-art-6pdr", "Loudoun Artillery (Rogers)")),
             ce_bde("Early's 6th Brigade", "Col Jubal A. Early", ["7th Louisiana", "13th Mississippi", "7th Virginia", "24th Virginia (six companies)"],
                    u("ce-art-how", "Washington Artillery, 1st and 4th Companies (Squires)"))],
            "Brig-Gen P. G. T. Beauregard",
            notes=[ARMS_CS, GUNS_CS,
                   "Hampton's Legion fought as infantry alone, unattached to any brigade; it's in Evans's brigade here, "
                   "beside whom it fought, as a large regiment at Stamina 3."],
            missing=[("Schaeffer's Virginia Battalion", "Three companies, too few for a regiment"),
                     ("30th Virginia Cavalry and the cavalry squadrons", "Troops and squadrons parcelled out among the brigades")],
        ),
        acw_force(
            "first-bull-run-right", CE, "Beauregard's Right", "Bonham's, Longstreet's, Jones's and Ewell's brigades, Army of the Potomac", CS,
            "Held the fords of Bull Run below the Stone Bridge, where Beauregard had planned to attack. His orders went "
            "astray, and the brigades spent the day crossing and recrossing the stream under the Federal guns; only late "
            "in the afternoon did Bonham and Longstreet push over to follow the beaten Federals towards Centreville.",
            [ce_bde("Bonham's 1st Brigade", "Brig-Gen Milledge L. Bonham",
                    ["11th North Carolina", "2nd South Carolina", "3rd South Carolina", "7th South Carolina", "8th South Carolina", "8th Louisiana"],
                    u("ce-art-6pdr", "Alexandria Artillery (Kemper)")),
             ce_bde("Ewell's 2nd Brigade", "Brig-Gen Richard S. Ewell", ["5th Alabama", "6th Alabama", "6th Louisiana"]),
             ce_bde("Jones's 3rd Brigade", "Brig-Gen David R. Jones", ["17th Mississippi", "18th Mississippi", "5th South Carolina"],
                    u("ce-art-6pdr", "Washington Artillery, 2nd Company (Miller)")),
             ce_bde("Longstreet's 4th Brigade", "Brig-Gen James Longstreet", ["5th North Carolina", "1st Virginia", "11th Virginia", "17th Virginia"],
                    u("ce-art-6pdr", "Washington Artillery, 3rd Company (Garnett)"))],
            None,
            notes=[ARMS_CS, GUNS_CS,
                   "Beauregard commanded the whole of the line along Bull Run, and the right had no commander of its own, "
                   "so its Commanding General is left unnamed."],
            missing=[("Richmond Howitzers, 1st Battery (Shields)", "Bonham's second battery; a brigade takes only one"),
                     ("Washington Artillery, 1st Company (Rosser)", "Listed with Ewell as well as Early; it's with Early's brigade"),
                     ("Cavalry squadrons", "Parcelled out among the brigades")],
        ),
    ],
}

ART = {
    "first-bull-run": {
        "src": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a4/First_Battle_of_Bull_Run_Kurz_%26_Allison_%28cropped%29.jpg/960px-First_Battle_of_Bull_Run_Kurz_%26_Allison_%28cropped%29.jpg",
        "title": "The Battle of Bull Run",
        "artist": "Kurz & Allison",
        "date": "1889",
        "page": "https://commons.wikimedia.org/wiki/File:First_Battle_of_Bull_Run_Kurz_%26_Allison_(cropped).jpg",
    },
}

# The 1861 lists' green generals: the Union must field one at Staff Rating 6 and one at 7, the Confederates one at
# 7. Each force's are those whose handling of the day best fits it; None names the force's Commanding General.
GREEN = {
    "first-bull-run-tyler": {"Brig-Gen Robert C. Schenck": 6, None: 7},
    "first-bull-run-hunter": {"Col Ambrose E. Burnside": 6, None: 7},
    "first-bull-run-heintzelman": {"Col Oliver O. Howard": 6, "Col Orlando B. Willcox": 7},
    "first-bull-run-miles": {None: 6, "Col Thomas A. Davies": 7},
    "first-bull-run-shenandoah": {"Col Francis S. Bartow": 7},
    "first-bull-run-left": {"Col Philip St George Cocke": 7},
    "first-bull-run-right": {"Brig-Gen Milledge L. Bonham": 7},
}

STANDARD = "Commanders are at Staff Rating 8, the default for historical forces."


def green(battle):
    for f in battle["forces"]:
        lower = GREEN.get(f["id"])
        if not lower:
            continue
        said = []
        for name, rating in lower.items():
            if name is None:
                line = f["command"][0]
                who = line.get("name") or "the Commanding General"
            else:
                line = next(b["commander"] for b in f["brigades"] if b.get("commander", {}).get("name") == name)
                who = name
            line["variant"] = f"Staff rating {rating}"
            said.append(f"{who} at {rating}")
        f["notes"] = [n for n in f["notes"] if n != STANDARD] + [
            f"Commanders are at Staff Rating 8, the default for historical forces, except as the 1861 list requires "
            f"its green generals: {' and '.join(said)}."]


if __name__ == "__main__":
    for b in (FIRST_BULL_RUN,):
        ratings.apply(b)
        green(b)
        if b["id"] in ART:
            b["art"] = ART[b["id"]]
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        print(f"{b['name']}: {len(b['forces'])} forces")
