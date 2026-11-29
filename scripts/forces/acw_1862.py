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

# ================================================================ Fort Donelson, 11–16 February 1862

DONELSON_GUNS = "The orders of battle don't give the field batteries' guns; they're shown as 6 pdr smoothbores."
HEAVY = ("The fort's water batteries, whose heavy guns drove off Foote's gunboats on the 14th, aren't built: the list has "
         "no siege or garrison artillery.")


def cw_cav(name, commander, units):
    return bde("cw-cavalry-brigade", name, commander, units)


FORT_DONELSON = {
    "id": "fort-donelson", "name": "Fort Donelson", "date": "11–16 February 1862", "campaign": ACW,
    "summary": "A week after taking Fort Henry, Grant marched his army across to Fort Donelson on the Cumberland and closed "
               "round its landward lines in freezing weather, while Foote's gunboats were battered by the fort's water "
               "batteries. On the 15th the Confederates broke out, rolling McClernand's division back and opening the "
               "road to Nashville, but their generals lost their nerve and ordered the army back into its trenches. "
               "Grant counter-attacked, C. F. Smith's division took the outer works on the right, and that night Floyd "
               "and Pillow fled, leaving Buckner to accept Grant's demand of unconditional surrender for some twelve "
               "thousand men.",
    "sources": [wiki("Battle_of_Fort_Donelson_order_of_battle:_Union", "Battle of Fort Donelson order of battle: Union"),
                wiki("Battle_of_Fort_Donelson_order_of_battle:_Confederate", "Battle of Fort Donelson order of battle: Confederate"),
                wiki("Battle_of_Fort_Donelson", "Battle of Fort Donelson")],
    "forces": [
        acw_force(
            "fort-donelson-mcclernand", UW, "McClernand's 1st Division", "Grant's District of Cairo", US,
            "Held the Federal right, stretched thin to the river south of the fort. Morrison's brigade made a failed "
            "attack on Heiman's works on the 13th; on the 15th the Confederate breakout fell on Oglesby's and Wallace's "
            "Illinois regiments, which fought until their ammunition ran out and were driven back a mile.",
            [uw_bde("Oglesby's 1st Brigade", "Col Richard J. Oglesby",
                    ["8th Illinois", "18th Illinois", "29th Illinois", "30th Illinois", "31st Illinois"],
                    [u("uw-art-6pdr", "Battery D, 2nd Illinois Light Artillery (Timmony)")]),
             uw_bde("W. H. L. Wallace's 2nd Brigade", "Col William H. L. Wallace",
                    ["11th Illinois", "20th Illinois", "45th Illinois", "48th Illinois"],
                    [u("uw-art-6pdr", "Battery B, 1st Illinois Light Artillery (Taylor)"),
                     u("uw-art-how", "Battery D, 1st Illinois Light Artillery (McAllister)")]),
             uw_bde("Morrison's 3rd Brigade", "Col William R. Morrison", ["17th Illinois", "49th Illinois"],
                    [u("uw-art-6pdr", "Battery H, 1st Missouri Light Artillery (Welker)"),
                     u("uw-art-6pdr", "Battery K, 1st Missouri Light Artillery (Stone)")]),
             bde("uw-cavalry-brigade", "Dickey's Cavalry", "Col T. Lyle Dickey",
                 [u("uw-cav-sbc-s2", "4th Illinois Cavalry"),
                  u("uw-cav-rc-s2", "Oglesby's cavalry companies (2nd Illinois, 2nd and 4th US, and Illinois companies)")])],
            "Brig-Gen John A. McClernand",
            notes=[DIVISION, ARMS, DONELSON_GUNS + " McAllister's 24 pdr howitzers are a 12 pdr Howitzer battery.",
                   "Oglesby's brigade had nine separate cavalry companies; they're one regiment here, beside the 4th "
                   "Illinois Cavalry under Dickey."],
            period="1862",
        ),
        acw_force(
            "fort-donelson-smith", UW, "C. F. Smith's 2nd Division", "Grant's District of Cairo", US,
            "Held the Federal left, facing Buckner. On the afternoon of the 15th, with the Confederates drawn off to the "
            "breakout, Smith led Lauman's brigade, the 2nd Iowa in front, up through the felled trees and took the outer "
            "line of rifle pits; the ground it held made the fort untenable.",
            [uw_bde("McArthur's 1st Brigade", "Col John McArthur", ["9th Illinois", "12th Illinois", "41st Illinois"]),
             uw_bde("Cook's 3rd Brigade", "Col John Cook",
                    ["7th Illinois", "28th Illinois", "50th Illinois", "12th Iowa", "52nd Indiana", "13th Missouri"],
                    [u("uw-art-6pdr", "Battery D, 1st Missouri Light Artillery (Richardson)")]),
             uw_bde("Lauman's 4th Brigade", "Col Jacob G. Lauman",
                    ["2nd Iowa", "7th Iowa", "14th Iowa", "25th Indiana", u("uw-inf-rm-s2", "Birge's Western Sharpshooters")])],
            "Brig-Gen Charles F. Smith",
            notes=[DIVISION, ARMS + " Birge's Western Sharpshooters, with their target rifles, are Rifled Musket Infantry.",
                   DONELSON_GUNS,
                   "McArthur's brigade was sent to McClernand's right on the 14th and fought there in the breakout; it's "
                   "with its own division here."],
            period="1862",
            missing=[("52nd Illinois", "Came up by river and spent the battle guarding prisoners")],
        ),
        acw_force(
            "fort-donelson-lew-wallace", UW, "Lew Wallace's 3rd Division", "Grant's District of Cairo", US,
            "Formed on the 14th from the regiments arriving by steamer, it held the centre. When McClernand gave way on the "
            "15th, Wallace sent Cruft's brigade to help and then stopped the Confederate advance with Thayer's; in the "
            "afternoon Morgan L. Smith's two regiments led his counter-attack, retaking the ground lost in the morning.",
            [uw_bde("Cruft's 1st Brigade", "Col Charles Cruft", ["31st Indiana", "44th Indiana", "17th Kentucky", "25th Kentucky"],
                    [u("uw-art-6pdr", "Battery A, 1st Illinois Light Artillery (Wood)")]),
             uw_bde("2nd Brigade", None, ["46th Illinois", "57th Illinois", "58th Illinois", "20th Ohio"]),
             uw_bde("Thayer's 3rd Brigade", "Col John M. Thayer", ["1st Nebraska", "58th Ohio", "68th Ohio", "76th Ohio"]),
             uw_bde("M. L. Smith's 5th Brigade", "Col Morgan L. Smith", ["11th Indiana", "8th Missouri"])],
            "Brig-Gen Lew Wallace",
            notes=[DIVISION, ARMS, DONELSON_GUNS,
                   "The 2nd Brigade's commander isn't given; its Illinois regiments fought beside Thayer's.",
                   "Morgan L. Smith's brigade belonged to C. F. Smith's division but was lent to Wallace on the 15th, and "
                   "led his counter-attack."],
            period="1862",
        ),
        acw_force(
            "fort-donelson-buckner", CW, "Buckner's Right Wing", "The Fort Donelson garrison", CS,
            "Held the Confederate right in the outer works. On the 15th Buckner's men joined the breakout and helped drive "
            "McClernand back, then were ordered back to their trenches, to find Smith's Iowans had taken the rifle pits "
            "they'd left. Buckner, left in command when Floyd and Pillow fled, surrendered the army next morning.",
            [cw_bde("Hanson's Brigade", "Col Roger W. Hanson",
                    [u("cw-inf-sb-s3", "2nd Kentucky"), "14th Mississippi", "41st Tennessee"],
                    [u("cw-art-6pdr", "Graves's Kentucky Battery")]),
             cw_bde("Brown's 3rd Brigade", "Col John C. Brown", ["3rd Tennessee", "18th Tennessee", "32nd Tennessee"],
                    [u("cw-art-6pdr", "Porter's Tennessee Battery"), u("cw-art-6pdr", "Green's Kentucky Battery")])],
            "Brig-Gen Simon B. Buckner",
            notes=[DIVISION.replace("division's", "wing's"), ARMS + " The 2nd Kentucky, Hanson's own, is at Stamina 3, as the list needs one large regiment.",
                   DONELSON_GUNS, HEAVY,
                   "The 2nd Kentucky, 14th Mississippi and 41st Tennessee were attached to Brown's brigade; they're a "
                   "brigade of their own under Hanson here."],
            period="1862",
        ),
        acw_force(
            "fort-donelson-pillow", CW, "Pillow's Left Wing", "The Fort Donelson garrison", CS,
            "Held the long line of the Confederate left and led the breakout on the 15th, striking McClernand's flank at "
            "dawn and driving him back to open the Forge road. Pillow then ordered his brigades back into their works, "
            "and that night he and Floyd slipped away across the river, leaving the army to surrender.",
            [cw_bde("Heiman's 1st Brigade", "Col Adolphus Heiman",
                    ["27th Alabama", "10th Tennessee", "42nd Tennessee", "48th Tennessee", "53rd Tennessee"],
                    [u("cw-art-6pdr", "Maney's Tennessee Battery")]),
             cw_bde("Davidson's 2nd Brigade", "Col Thomas J. Davidson",
                    ["8th Kentucky", "1st Mississippi", "23rd Mississippi", u("cw-inf-sb-s3", "7th Texas")],
                    [u("cw-art-6pdr", "French's Mercer Battery")]),
             cw_bde("Drake's 3rd Brigade", "Col Joseph Drake", ["3rd Alabama Battalion", "15th Arkansas", "4th Mississippi"],
                    [u("cw-art-6pdr", "Goochland Battery (Guy)")]),
             cw_bde("Baldwin's 7th Brigade", "Col William E. Baldwin", ["26th Mississippi", "26th Tennessee"],
                    [u("cw-art-6pdr", "Kanawha Artillery (Jackson)")])],
            "Brig-Gen Gideon J. Pillow",
            notes=[DIVISION.replace("division's", "wing's"), ARMS + " The 7th Texas is at Stamina 3, as the list needs one large regiment.",
                   DONELSON_GUNS,
                   "Davidson fell ill during the siege and his brigade passed to Simonton and then Gregg.",
                   "Baldwin's other three regiments fought with Brown's brigade under Buckner."],
            period="1862",
        ),
        acw_force(
            "fort-donelson-floyd", CW, "Floyd's Command", "Floyd's and Johnson's brigades, the fort's garrison and Forrest's cavalry", CS,
            "Floyd brought his Virginia brigades from Bowling Green to take over the defence. In the breakout Wharton's and "
            "McCausland's men fought beside Pillow's, and Forrest's cavalry rode round the Federal flank, taking guns and "
            "prisoners. When the generals decided to surrender, Floyd escaped by steamer with most of his Virginians, and "
            "Forrest led his troopers out through the flooded bottoms.",
            [cw_bde("Wharton's 5th Brigade", "Col Gabriel C. Wharton", ["51st Virginia", "56th Virginia"],
                    [u("cw-art-6pdr", "Gauley Artillery (Adams)")]),
             cw_bde("McCausland's 6th Brigade", "Col John McCausland", ["20th Mississippi", "36th Virginia", "50th Virginia"],
                    [u("cw-art-6pdr", "Ross's Tennessee Battery")]),
             cw_bde("Head's Garrison Brigade", "Col John W. Head",
                    [u("cw-inf-sb-s3", "30th Tennessee"), "49th Tennessee", "50th Tennessee", "1st Tennessee Battalion"],
                    [u("cw-art-6pdr", "Stankiewicz's Tennessee Battery")]),
             cw_cav("Forrest's Cavalry", "Lt-Col Nathan Bedford Forrest",
                    [u("cw-cav-sbc-s3", "3rd Tennessee Cavalry (Forrest)"), u("cw-cav-sp-s2", "9th Tennessee Cavalry (Gantt)"),
                     u("cw-cav-sbc-s2", "1st Kentucky Cavalry (four companies)")])],
            "Brig-Gen John B. Floyd",
            notes=[ARMS + " The 30th Tennessee is at Stamina 3, as the list needs one large regiment.", DONELSON_GUNS, HEAVY,
                   "Floyd, the senior general, commanded the whole army; his force is the brigades that came with him and "
                   "Bushrod Johnson, the garrison and the cavalry.",
                   "Head's regiments were posted one by one along the lines and never fought as a brigade.",
                   "Forrest is the list's own Nathan Bedford Forrest, at Staff Rating 9.",
                   "The 1862 list allows one Shotguns and Pistols regiment: Gantt's 9th Tennessee."],
            period="1862",
            missing=[("Culbertson's Tennessee Battery", "Manned the fort's heavy guns")],
        ),
    ],
}

# Generals the book names, at their own ratings: the variant label for a brigade commander, by force
NAMED = {
    "fort-donelson-floyd": {"Lt-Col Nathan Bedford Forrest": "Nathan Bedford Forrest (Staff rating 9)"},
}


def named(battle):
    for f in battle["forces"]:
        for name, label in NAMED.get(f["id"], {}).items():
            b = next(b for b in f["brigades"] if b.get("commander", {}).get("name") == name)
            b["commander"]["variant"] = label
            f["notes"] = [n.replace(f"{name} at 8, ", "") for n in f["notes"]]


GREEN = {
    "fort-donelson-mcclernand": {"Col William R. Morrison": 6},
    "fort-donelson-smith": {"Col John Cook": 6},
    "fort-donelson-lew-wallace": {"Col Charles Cruft": 6},
    "fort-donelson-buckner": {"Col Roger W. Hanson": 6},
    "fort-donelson-pillow": {None: 6},
    "fort-donelson-floyd": {None: 6},
    "mill-springs-thomas": {"Col Samuel P. Carter": 6},
    "mill-springs-crittenden": {"Brig-Gen William H. Carroll": 6},
}


BATTLES = (MILL_SPRINGS, FORT_DONELSON)

if __name__ == "__main__":
    for b in BATTLES:
        ratings.apply(b)
        green(b, GREEN)
        named(b)
        if b["id"] in ART:
            b["art"] = ART[b["id"]]
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        print(f"{b['name']}: {len(b['forces'])} forces")
