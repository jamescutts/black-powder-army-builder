"""
Writes the American Civil War's historical forces of 1862, battle by battle in the order they were fought
(src/data/battles/<battle-id>.json), built from Glory Hallelujah!'s 1862 lists; the builders and the green
generals' ratings are acw_1861.py's.

    python3 scripts/forces/acw_1862.py && npm run check:forces

Sources (see each battle's sources): Wikipedia's Union and Confederate orders of battle for each battle. Summaries
are our own words; ratings.py sets Staff Ratings.
"""

import json

import ratings
from acw_1861 import ACW, ART, CS, US, OUT, acw_force, cw_bde, green, uw_bde, wiki
from hundred_days import bde, u

UW = "union-west"
CW = "confederate-west"

ARMS = ("No order of battle gives each regiment's arms, so they're shown as Smoothbore Musket Infantry at Stamina 2 "
        "unless noted.")
GUNS = "The orders of battle don't give the batteries' guns, so they're shown as 6 pdr smoothbores."
DIVISION = ("Glory Hallelujah! doesn't build divisional generals, so the division's commander leads it as the force's "
            "Commanding General.")

# ================================================================ Mill Springs, 19 January 1862

MILL_SPRINGS = {
    "id": "mill-springs", "name": "Mill Springs", "date": "19 January 1862", "campaign": ACW,
    "summary": "Crittenden, his small army camped with its back to the flooded Cumberland, marched through a night of "
               "rain to attack Thomas's division at Logan's Cross Roads before it could be reinforced. The attack, made "
               "with flintlock muskets that misfired in the wet, broke against the 10th Indiana and 4th Kentucky; "
               "Zollicoffer, short-sighted, rode up to a Federal colonel in the smoke and was shot dead. A bayonet charge "
               "by the 9th Ohio turned the Confederate left, and Crittenden's army fled back over the river, leaving its "
               "guns and wagons. It was the first real Union victory of the war in the West.",
    "sources": [wiki("Battle_of_Mill_Springs_order_of_battle:_Union", "Battle of Mill Springs order of battle: Union"),
                wiki("Battle_of_Mill_Springs_order_of_battle:_Confederate", "Battle of Mill Springs order of battle: Confederate"),
                wiki("Battle_of_Mill_Springs", "Battle of Mill Springs")],
    "forces": [
        acw_force(
            "mill-springs-thomas", UW, "Thomas's First Division", "Buell's Army of the Ohio", US,
            "Met the Confederate dawn attack at Logan's Cross Roads with Manson's two regiments, fed McCook's and "
            "Carter's brigades into the line as they came up, and broke the Confederate left with the 9th Ohio's bayonet "
            "charge. It followed the beaten army to its entrenchments at Beech Grove, which were found empty next morning.",
            [uw_bde("Manson's 2nd Brigade", "Col Mahlon D. Manson", ["10th Indiana", "4th Kentucky"],
                    [u("uw-art-6pdr", "Battery C, 1st Ohio Light Artillery (Kenny)")]),
             uw_bde("McCook's 3rd Brigade", "Col Robert L. McCook", ["2nd Minnesota", "9th Ohio"],
                    [u("uw-art-6pdr", "9th Ohio Battery (Wetmore)")]),
             uw_bde("Carter's 12th Brigade", "Col Samuel P. Carter", ["12th Kentucky", "1st Tennessee", "2nd Tennessee"],
                    [u("uw-art-6pdr", "Battery B, 1st Ohio Light Artillery (Standart)")])],
            "Brig-Gen George H. Thomas",
            notes=[DIVISION, ARMS, GUNS,
                   "The three batteries were listed with Carter's brigade; one goes to each brigade here."],
            period="1862",
            missing=[("1st Kentucky Cavalry (Wolford, four companies)", "A single cavalry regiment: a cavalry brigade needs two"),
                     ("10th Kentucky, 14th Ohio and the regiments near Somerset", "Came up only for the pursuit to Beech Grove")],
        ),
        acw_force(
            "mill-springs-crittenden", CW, "Crittenden's Division", "District of East Tennessee", CS,
            "Marched nine miles through the rain in the night to attack Thomas. Zollicoffer's brigade went in first and "
            "drove back the Federal pickets, but its old flintlocks would barely fire in the wet. After Zollicoffer was "
            "killed, Carroll's brigade came up to join the fight, and the whole line gave way to the Federal counter-attack.",
            [cw_bde("Zollicoffer's 1st Brigade", "Brig-Gen Felix K. Zollicoffer",
                    [u("cw-inf-sb-s3", "15th Mississippi"), "19th Tennessee", "20th Tennessee", "25th Tennessee"],
                    [u("cw-art-6pdr", "Rutledge's Tennessee Battery")]),
             cw_bde("Carroll's 2nd Brigade", "Brig-Gen William H. Carroll",
                    ["16th Alabama", "17th Tennessee", "28th Tennessee", "29th Tennessee"]),
             bde("cw-cavalry-brigade", "Branner's and McClellan's Cavalry", "Lt-Col Benjamin M. Branner",
                 [u("cw-cav-sp-s2", "4th Tennessee Cavalry Battalion (Branner)"), u("cw-cav-sbc-s2", "5th Tennessee Cavalry Battalion (McClellan)")])],
            "Maj-Gen George B. Crittenden",
            notes=[DIVISION, GUNS,
                   "Most of the Confederates carried old flintlock muskets, so the infantry is Smoothbore Musket Infantry at "
                   "Stamina 2, but the 15th Mississippi, which bore the brunt of the fighting, is at Stamina 3 as the list "
                   "needs one large regiment.",
                   "The two cavalry battalions, with Carroll's brigade, weren't a brigade of their own. The 1862 list "
                   "allows only one Shotguns and Pistols regiment, so McClellan's is Smoothbore Carbine Cavalry."],
            period="1862",
            missing=[("Caswell Artillery (McClung)", "Not engaged"),
                     ("Bledsoe's, Sanders's and Roberts's cavalry companies", "Single companies, too few for a regiment")],
        ),
    ],
}

GREEN = {
    "mill-springs-thomas": {"Col Samuel P. Carter": 6},
    "mill-springs-crittenden": {"Brig-Gen William H. Carroll": 6},
}


BATTLES = (MILL_SPRINGS,)

if __name__ == "__main__":
    for b in BATTLES:
        ratings.apply(b)
        green(b, GREEN)
        if b["id"] in ART:
            b["art"] = ART[b["id"]]
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        print(f"{b['name']}: {len(b['forces'])} forces")
