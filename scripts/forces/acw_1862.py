"""
Writes the American Civil War's historical forces of 1862, battle by battle in the order they were fought
(src/data/battles/<battle-id>.json), built from Glory Hallelujah!'s 1862 lists; the builders and the green
generals' ratings are acw_1861.py's.

    python3 scripts/forces/acw_1862.py && npm run check:forces

Sources (see each battle's sources): Wikipedia's Union and Confederate orders of battle for each battle. Summaries
are our own words; ratings.py sets Staff Ratings.
"""

import json

import commanders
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

# ================================================================ Pea Ridge, 7–8 March 1862

PR_GUNS = ("The batteries are built from the guns the order of battle gives them: mostly 6 pdrs, with a howitzer "
           "section, are 6 pdr batteries; those mostly of howitzers or 12 pdrs take those.")

PEA_RIDGE = {
    "id": "pea-ridge", "name": "Pea Ridge", "date": "7–8 March 1862", "campaign": ACW,
    "summary": "Van Dorn marched his army through a freezing night round the Federal entrenchments on Little Sugar Creek "
               "to attack Curtis from behind. The march fell behind, and the army came on in two halves either side of "
               "Big Mountain: at Leetown McCulloch and McIntosh were shot dead within minutes of each other and their "
               "division fell apart, while round Elkhorn Tavern Price's Missourians drove Carr's division back all day. "
               "Next morning Curtis turned his whole army about, Sigel's massed guns pounded the Confederate line, and "
               "the Federal infantry swept it from the field. Missouri was safe for the Union.",
    "sources": [wiki("Battle_of_Pea_Ridge_order_of_battle:_Union", "Battle of Pea Ridge order of battle: Union"),
                wiki("Battle_of_Pea_Ridge_order_of_battle:_Confederate", "Battle of Pea Ridge order of battle: Confederate"),
                wiki("Battle_of_Pea_Ridge", "Battle of Pea Ridge")],
    "forces": [
        acw_force(
            "pea-ridge-sigel", UW, "Sigel's Divisions", "Osterhaus's 1st and Asboth's 2nd Divisions, Curtis's Army of the Southwest", US,
            "Mostly German regiments from St. Louis. On the 7th Osterhaus took a scratch force north to Leetown and held "
            "off McCulloch's division until it broke on the death of its generals. On the 8th Sigel brought both "
            "divisions round to the Federal left and opened the morning with the great cannonade that drove the "
            "Confederate gunners from their pieces before the infantry advance.",
            [uw_bde("Osterhaus's 1st Brigade", "Col Peter J. Osterhaus", ["25th Illinois", "44th Illinois", "17th Missouri"],
                    [u("uw-art-6pdr", "4th Ohio Battery (Hoffman)")]),
             uw_bde("Greusel's 2nd Brigade", "Col Nicholas Greusel", ["36th Illinois", "12th Missouri"],
                    [u("uw-art-12pdr", "Welfley's Missouri Battery")]),
             uw_bde("Schaefer's Brigade (Asboth's)", "Col Frederick Schaefer", ["2nd Missouri", "15th Missouri", "3rd Missouri (three companies)"],
                    [u("uw-art-6pdr", "1st Missouri Flying Battery (Elbert)", options=["horse-artillery"]),
                     u("uw-art-6pdr", "2nd Ohio Battery (Chapman)")]),
             bde("uw-cavalry-brigade", "Asboth's Cavalry", "Brig-Gen Alexander Asboth",
                 [u("uw-cav-sbc-s2", "4th Missouri Cavalry"), u("uw-cav-rc-s2", "5th Missouri Cavalry")])],
            "Brig-Gen Franz Sigel",
            notes=[DIVISION.replace("the division's commander leads it", "Sigel, who led both divisions as a wing, leads them"),
                   ARMS, PR_GUNS, "Elbert's battery, the 'flying artillery', is Horse Artillery.",
                   "The two Missouri cavalry regiments were unbrigaded in Asboth's division; Asboth leads them here. The list allows one Smoothbore Carbine regiment, so the 5th is Rifled Carbine Cavalry."],
            period="1862",
        ),
        acw_force(
            "pea-ridge-davis", UW, "Davis's 3rd Division", "Curtis's Army of the Southwest", US,
            "Marched to Leetown on the 7th to join Osterhaus, and met Hébert's Confederate infantry in the woods and "
            "fields round Oberson's farm, where the Indiana and Illinois regiments were driven back and then drove the "
            "Confederates in turn, capturing Hébert. On the 8th it held the centre of the line that swept the field.",
            [uw_bde("Pattison's 1st Brigade", "Col Thomas Pattison", ["8th Indiana", "18th Indiana", "22nd Indiana"],
                    [u("uw-art-3in", "1st Indiana Battery (Klauss)")]),
             uw_bde("White's 2nd Brigade", "Col Julius White", ["37th Illinois", "59th Illinois"],
                    [u("uw-art-6pdr", "Battery A, 2nd Illinois Light Artillery (Davidson)")]),
             bde("uw-cavalry-brigade", "Bussey's Cavalry", "Col Cyrus Bussey",
                 [u("uw-cav-rc-s2", "3rd Iowa Cavalry"), u("uw-cav-rc-s2", "1st Missouri Cavalry (Ellis)"),
                  u("uw-cav-sbc-s2", "Bowen's Missouri Cavalry Battalion")])],
            "Col Jefferson C. Davis",
            notes=[DIVISION, ARMS, PR_GUNS + " Klauss's, with four rifled guns, is a 3\" Rifle battery.",
                   "Bussey led the army's cavalry at Leetown, where the Texans' charge overran it; the 3rd Iowa, the 1st "
                   "Missouri Cavalry from Davis's division and Bowen's battalion are put together under him here. The list allows one "
                   "Smoothbore Carbine regiment, so the two larger are Rifled Carbine Cavalry."],
            period="1862",
            missing=[("Bowen's mountain howitzers", "Four guns with the cavalry battalion, which the list can't attach to it as a battery")],
        ),
        acw_force(
            "pea-ridge-carr", UW, "Carr's 4th Division", "Curtis's Army of the Southwest", US,
            "Sent north to Elkhorn Tavern on the morning of the 7th, it met the whole of Price's command coming down the "
            "Telegraph Road from behind the Federal army. Dodge's and Vandever's brigades, outnumbered three to one, held "
            "on all day and were pushed back only slowly; Carr was wounded three times and stayed in the saddle.",
            [uw_bde("Dodge's 1st Brigade", "Col Grenville M. Dodge", ["4th Iowa", "35th Illinois"],
                    [u("uw-art-6pdr", "1st Iowa Battery (Jones)")]),
             uw_bde("Vandever's 2nd Brigade", "Col William Vandever", ["9th Iowa", "Phelps's Missouri Regiment"],
                    [u("uw-art-6pdr", "3rd Iowa Battery (Hayden)")])],
            "Col Eugene A. Carr",
            notes=[DIVISION, ARMS, PR_GUNS],
            period="1862",
            missing=[("3rd Illinois Cavalry", "A single cavalry regiment: a cavalry brigade needs two"),
                     ("24th Missouri (five companies)", "With army headquarters; too few for a regiment")],
        ),
        acw_force(
            "pea-ridge-mcculloch", CW, "McCulloch's Division", "Van Dorn's Army of the West", CS,
            "Came round the west side of Big Mountain to Leetown. McIntosh's Texans charged and took a Federal battery, "
            "but McCulloch, riding forward to see, was shot dead, and McIntosh was killed leading the infantry minutes "
            "later; Hébert was captured in the woods. With no one to command it, the division drifted away, and only part "
            "of it found its way round to Price for the second day.",
            [cw_bde("Hébert's Brigade", "Col Louis Hébert",
                    [u("cw-inf-sb-s3", "3rd Louisiana"), "4th Arkansas", "14th Arkansas", "15th Arkansas", "16th Arkansas", "17th Arkansas"],
                    [u("cw-art-12pdr", "Good's Texas Battery"), u("cw-art-6pdr", "Provence's Arkansas Battery")]),
             cw_bde("Churchill's Dismounted Regiments", "Col Thomas J. Churchill",
                    ["1st Arkansas Mounted Rifles (dismounted)", "2nd Arkansas Mounted Rifles (dismounted)", "4th Texas Cavalry Battalion (dismounted)"],
                    [u("cw-art-how", "Gaines's Arkansas Battery")]),
             bde("cw-cavalry-brigade", "McIntosh's Cavalry Brigade", "Brig-Gen James M. McIntosh",
                 [u("cw-cav-sbc-s3", "3rd Texas Cavalry"), u("cw-cav-sbc-s2", "6th Texas Cavalry"), u("cw-cav-sbc-s2", "9th Texas Cavalry"),
                  u("cw-cav-sbc-s2", "11th Texas Cavalry"), u("cw-cav-sp-s2", "1st Arkansas Cavalry Battalion"),
                  u("cw-cav-sbc-s2", "1st Texas Cavalry Battalion"), u("cw-art-6pdr", "Hart's Arkansas Battery", options=["horse-artillery"])])],
            "Brig-Gen Benjamin McCulloch",
            notes=[DIVISION, ARMS + " The 3rd Louisiana is at Stamina 3, as the list needs one large regiment, and the "
                   "3rd Texas Cavalry, the largest of the Texans, likewise.",
                   PR_GUNS + " Gaines's, of rifled 12 pdrs and howitzers, is a 12 pdr Howitzer battery, as the list allows one "
                   "12 pdr battery and Good's takes it.",
                   "The mounted rifles and the Texas battalion fought on foot in Hébert's brigade, which had nine regiments; "
                   "they're a brigade of their own under Churchill here. Hart's battery is horse artillery with the cavalry.",
                   "The list allows one Shotguns and Pistols regiment: the 1st Arkansas Cavalry Battalion."],
            period="1862",
            missing=[("19th and 20th Arkansas", "Not engaged")],
        ),
        acw_force(
            "pea-ridge-pike", CW, "Pike's Indian Brigade", "Van Dorn's Army of the West", CS,
            "Cherokee regiments from the Indian Territory under Albert Pike. At Leetown they joined the charge of the Texas "
            "cavalry that overran a Federal battery, but scattered under the fire of Union guns and took no further real "
            "part; Stand Watie's regiment covered the retreat.",
            [bde("cw-cavalry-brigade", "Pike's Brigade", None,
                 [u("cw-cav-sp-s2", "1st Cherokee Mounted Rifles (Drew)"), u("cw-cav-sbc-s2", "2nd Cherokee Mounted Rifles (Watie)")])],
            "Brig-Gen Albert Pike",
            notes=["Pike led his brigade himself; it's a force of one brigade, its commander unnamed.",
                   "The Cherokees carried shotguns and rifles of their own; the list allows one Shotguns and Pistols "
                   "regiment, so Watie's is Smoothbore Carbine Cavalry. They fought mostly on foot.",
                   "A force of cavalry alone can't field the large infantry regiment the 1862 list needs, which shows as a "
                   "historical departure."],
            period="1862",
            missing=[("1st Choctaw and Chickasaw, 1st Creek Mounted Rifles and Welch's Texas squadron", "Not engaged")],
        ),
        acw_force(
            "pea-ridge-price", CW, "Price's Missourians", "Van Dorn's Army of the West", CS,
            "Led round the east of Big Mountain by Van Dorn himself, the Missouri brigades and the State Guard came down "
            "on Elkhorn Tavern from the north and pushed Carr's division back step by step all day, taking the tavern at "
            "dusk. Next morning, short of ammunition, whose train had been sent away, they were driven from the field by "
            "Sigel's guns and Curtis's whole army.",
            [cw_bde("Little's 1st Missouri Brigade", "Col Lewis Henry Little",
                    [u("cw-inf-sb-s3", "2nd Missouri"), "3rd Missouri", "1st Missouri Cavalry (Gates, dismounted)"],
                    [u("cw-art-6pdr", "Wade's Missouri Battery"), u("cw-art-6pdr", "Clark's Missouri Battery")]),
             cw_bde("Slack's 2nd Missouri Brigade", "Col William Y. Slack",
                    ["Hughes's Missouri Battalion", "Bevier's Missouri Battalion", "Rosser's Missouri Battalion"],
                    [u("cw-art-how", "Landis's Missouri Battery"), u("cw-art-6pdr", "Jackson's Missouri Battery (Lucas)")]),
             cw_bde("Rains's 8th Division, Missouri State Guard", "Brig-Gen James S. Rains",
                    ["1st Infantry (Rains's)", "2nd Infantry (Rains's)", "3rd Infantry (Rains's)", "4th Infantry (Rains's)"],
                    [u("cw-art-12pdr", "Bledsoe's Missouri Battery")]),
             cw_bde("Clark's 3rd Division, Missouri State Guard", "Col John B. Clark Jr",
                    ["1st Infantry (Clark's)", "2nd Infantry (Clark's)", "3rd Infantry (Clark's)", "4th and 5th Infantry (Clark's)", "6th Infantry (Clark's)"],
                    [u("cw-art-6pdr", "Tull's Missouri Battery")]),
             bde("cw-cavalry-brigade", "Price's Missouri Cavalry", "Lt-Col James T. Cearnal",
                 [u("cw-cav-sp-s2", "Cearnal's Missouri Cavalry Battalion"), u("cw-cav-sbc-s2", "Riggins's Missouri Cavalry Battalion")])],
            "Maj-Gen Sterling Price",
            notes=[DIVISION.replace("the division's commander leads it", "Price leads his wing"),
                   ARMS + " The 2nd Missouri is at Stamina 3, as the list needs one large regiment.", PR_GUNS,
                   "Van Dorn commanded the army and rode with this wing; Price, wounded, led it in the fighting.",
                   "Price's Missouri brigades had joined the Confederate army; the State Guard's divisions hadn't. Gates's "
                   "1st Missouri Cavalry fought dismounted beside the infantry. Cearnal's and Riggins's battalions weren't "
                   "brigaded; they're put together here."],
            period="1862",
            missing=[("Greene's 3rd Missouri Brigade", "Partly organised; the order of battle doesn't name its units"),
                     ("The other State Guard divisions", "The order of battle names only their batteries: Kneisley's, Kelly's, Gorham's, Guibor's and MacDonald's"),
                     ("Shelby's Cavalry Company", "A single company, too few for a regiment")],
        ),
    ],
}

# ================================================================ First Kernstown, 23 March 1862

UE = "union-east"
CE = "confederate-east"


def ue_bde(name, commander, regiments, battery=None):
    units = [r if isinstance(r, dict) else u("ue-inf-rm-s2", r) for r in regiments] + ([battery] if battery else [])
    return bde("ue-infantry-brigade", name, commander, units)


def ce_bde(name, commander, regiments, battery=None):
    units = [r if isinstance(r, dict) else u("ce-inf-sb-s2", r) for r in regiments] + ([battery] if battery else [])
    return bde("ce-infantry-brigade", name, commander, units)


EAST_ARMS_US = ("No order of battle gives each regiment's arms. By 1862 most of the Union's Eastern regiments had rifled "
                "muskets, and the list allows few smoothbores, so they're shown as Rifled Musket Infantry at Stamina 2.")
EAST_ARMS_CS = ("No order of battle gives each regiment's arms. Many of the Confederates still carried smoothbores in "
                "early 1862, so they're shown as Smoothbore Musket Infantry at Stamina 2 unless noted.")

KERNSTOWN = {
    "id": "kernstown", "name": "First Kernstown", "date": "23 March 1862", "campaign": ACW,
    "summary": "Told by Ashby's scouts that only a rearguard was left at Winchester, Jackson attacked south of the town with "
               "his small army, tired from a long march, and found Shields's whole division there. Jackson sent his "
               "brigades round the Federal right along Sandy Ridge, where they fought behind a stone wall until their "
               "ammunition gave out; when Garnett ordered the Stonewall Brigade back without leave, the line collapsed. "
               "It was Jackson's only defeat, but it alarmed Washington into keeping troops in the Valley that McClellan "
               "had counted on.",
    "sources": [wiki("First_Battle_of_Kernstown_order_of_battle:_Union", "First Battle of Kernstown order of battle: Union"),
                wiki("First_Battle_of_Kernstown_order_of_battle:_Confederate", "First Battle of Kernstown order of battle: Confederate"),
                wiki("First_Battle_of_Kernstown", "First Battle of Kernstown")],
    "forces": [
        acw_force(
            "kernstown-shields", UE, "Shields's Division", "Banks's V Corps", US,
            "Shields had been wounded the evening before, and Kimball fought the battle. When Jackson's brigades appeared "
            "on Sandy Ridge, Tyler's brigade went in against the stone wall and was held, until Kimball's and Sullivan's "
            "regiments came up on its flank and broke the Confederate line at dusk.",
            [ue_bde("Kimball's 1st Brigade", "Col Nathan Kimball", ["14th Indiana", "4th Ohio", "8th Ohio", "67th Ohio", "84th Pennsylvania"],
                    u("ue-art-3in6", "Battery H, 1st Ohio Light Artillery (Huntington)")),
             ue_bde("Sullivan's 2nd Brigade", "Col Jeremiah C. Sullivan", ["5th Ohio", "13th Indiana", "62nd Ohio"],
                    u("ue-art-12pdr6-37", "Battery L, 1st Ohio Light Artillery (Robinson)")),
             ue_bde("Tyler's 3rd Brigade", "Col Erastus B. Tyler", ["7th Indiana", "7th Ohio", "29th Ohio", "110th Pennsylvania", "1st West Virginia"],
                    u("ue-art-3in", "Battery E, 4th US Artillery (Clark)")),
             bde("ue-cavalry-brigade", "Brodhead's Cavalry", "Col Thornton F. Brodhead",
                 [u("ue-cav-rc-s2", "1st Michigan Cavalry"), u("ue-cav-sbc-s2", "1st West Virginia Cavalry"),
                  u("ue-cav-rc-s2", "1st Ohio and 1st Pennsylvania Cavalry companies")])],
            "Col Nathan Kimball",
            notes=["Shields, wounded the day before, directed the battle from his bed in Winchester; Kimball, the senior "
                   "colonel in the field, leads the division as its Commanding General, and his own brigade too.",
                   EAST_ARMS_US,
                   "The orders of battle don't give the batteries' guns; the 1862 list has no 6 pdrs, so they're 3\" Rifle "
                   "and 12 pdr batteries, one to each brigade.",
                   "The Ohio and Pennsylvania cavalry companies are one regiment here; the list allows one Smoothbore "
                   "Carbine regiment, so the others are Rifled Carbine Cavalry."],
            period="1862",
            missing=[("39th Illinois", "Not engaged"),
                     ("Jenks's and Keeper's West Virginia batteries", "A brigade takes only one battery"),
                     ("Cole's, Firey's and Horner's Maryland cavalry companies", "Single companies, too few for a regiment")],
        ),
        acw_force(
            "kernstown-jackson", CE, "Jackson's Valley Army", "Valley District, Department of Northern Virginia", CS,
            "Jackson's small army marched forty miles in two days to catch what it thought was a rearguard. Fulkerson's "
            "brigade and the Stonewall Brigade went up Sandy Ridge and held a stone wall against Tyler's and Kimball's "
            "attacks all afternoon, until their cartridges ran out and Garnett pulled the Stonewall Brigade back. Jackson "
            "had Garnett arrested for it.",
            [bde("ce-stonewall-brigade", "The Stonewall Brigade", "Brig-Gen Richard B. Garnett",
                 [u("ce-stonewall-brigade-sb", "2nd Virginia"), u("ce-stonewall-brigade-sb", "4th Virginia"),
                  u("ce-stonewall-brigade-sb", "5th Virginia"), u("ce-stonewall-brigade-rm", "27th Virginia"),
                  u("ce-stonewall-brigade-rm", "33rd Virginia"), u("ce-stonewall-brigade-bty", "Rockbridge Artillery (McLaughlin)")]),
             ce_bde("Burks's 2nd Brigade", "Col Jesse S. Burks", ["21st Virginia", "42nd Virginia", "1st Virginia Battalion (Irish)"],
                    u("ce-art-6pdr", "Hampden Artillery (Marye)")),
             ce_bde("Fulkerson's 3rd Brigade", "Col Samuel V. Fulkerson", ["23rd Virginia", "37th Virginia"],
                    u("ce-art-6pdr", "Danville Artillery (Lanier)"))],
            "Maj-Gen Thomas J. Jackson",
            notes=[EAST_ARMS_CS,
                   "Jackson is the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9.",
                   "The Stonewall Brigade's list takes at most three smoothbore regiments, so the 27th and 33rd are its "
                   "Rifled ones, as at First Bull Run.",
                   "The orders of battle don't give the batteries' guns; they're 6 pdr smoothbores."],
            period="1862", general="ce-cmd-jackson",
            missing=[("7th Virginia Cavalry (Ashby) and Chew's Battery", "A single cavalry regiment, though a very large one: a cavalry brigade needs two"),
                     ("West Augusta and Alleghany Artilleries", "Listed with the Stonewall Brigade, which takes only one battery"),
                     ("48th Virginia and Pleasants's Battery", "Not engaged")],
        ),
    ],
}

# ================================================================ Shiloh, 6–7 April 1862


def B(name, commander, regiments, batteries=(), large=None, rifled=()):
    """A Shiloh brigade as data: regiments by name, batteries as 6 pdrs unless given as units, its large regiment
    (Stamina 3) and rifled ones by name"""
    return name, commander, regiments, batteries, large, rifled


def west_bde(side, spec):
    name, commander, regiments, batteries, large, rifled = spec
    p = "uw" if side == US else "cw"
    units = []
    for r in regiments:
        kind = "rm" if r in rifled else "sb"
        units.append(u(f"{p}-inf-{kind}-{'s3' if r == large else 's2'}", r))
    for bty in batteries:
        units.append(bty if isinstance(bty, dict) else u(f"{p}-art-6pdr", bty))
    return bde(f"{p}-infantry-brigade", name, commander, units)


SHILOH_ARMS = ARMS + " One regiment in each Confederate force is at Stamina 3, as the 1862 list needs one large regiment."
SHILOH_GUNS = "The orders of battle don't give the batteries' guns, so they're 6 pdr smoothbores unless noted; batteries listed with the division rather than a brigade are shared out among its brigades."
UNION_DIV = (UW, "Grant's Army of the Tennessee")
BUELL_DIV = (UW, "Buell's Army of the Ohio")

# id, (nation, army), name, commander, summary, brigades, notes, missing
SHILOH_UNION = [
    ("mcclernand", UNION_DIV, "McClernand's 1st Division", "Maj-Gen John A. McClernand",
     "Camped behind Sherman's and Prentiss's divisions, it was fed forward piecemeal to hold the line beside Sherman and "
     "was driven back camp by camp through the morning of the 6th, then joined the counter-attack on the 7th.",
     [B("Hare's 1st Brigade", "Col Abraham M. Hare", ["8th Illinois", "18th Illinois", "11th Iowa", "13th Iowa"],
        ["Battery D, 2nd Illinois Light Artillery"]),
      B("Marsh's 2nd Brigade", "Col C. Carroll Marsh", ["11th Illinois", "20th Illinois", "45th Illinois", "48th Illinois"],
        [u("uw-art-how", "Battery D, 1st Illinois Light Artillery (McAllister)")]),
      B("Raith's 3rd Brigade", "Col Julius Raith", ["17th Illinois", "29th Illinois", "43rd Illinois", "49th Illinois"],
        ["Battery E, 2nd Illinois Light Artillery", "14th Ohio Battery"])],
     ["McAllister's 24 pdr howitzers are a 12 pdr Howitzer battery."],
     [("Carmichael's and Stewart's Illinois cavalry companies", "Single companies, too few for a regiment")]),
    ("wallace", UNION_DIV, "W. H. L. Wallace's 2nd Division", "Brig-Gen William H. L. Wallace",
     "Its Iowa regiments held the sunken road through the Hornet's Nest beside Prentiss for most of the 6th, beating "
     "back attack after attack. Wallace was mortally wounded as the line was surrounded in the afternoon; much of the "
     "division was captured with Prentiss.",
     [B("Tuttle's 1st Brigade", "Col James M. Tuttle", ["2nd Iowa", "7th Iowa", "12th Iowa", "14th Iowa"],
        ["Battery A, 1st Illinois Light Artillery"]),
      B("McArthur's 2nd Brigade", "Brig-Gen John McArthur",
        ["9th Illinois", "12th Illinois", "81st Ohio", "13th Missouri", "Birge's Western Sharpshooters"],
        ["Battery D, 1st Missouri Light Artillery", "Battery H, 1st Missouri Light Artillery"],
        rifled=("Birge's Western Sharpshooters",)),
      B("Sweeny's 3rd Brigade", "Col Thomas W. Sweeny",
        ["8th Iowa", "7th Illinois", "50th Illinois", "52nd Illinois", "57th Illinois", "58th Illinois"],
        ["Battery K, 1st Missouri Light Artillery"])],
     ["Birge's Western Sharpshooters, with their target rifles, are Rifled Musket Infantry."],
     [("Regular and Illinois cavalry companies", "Single companies, too few for a regiment")]),
    ("lew-wallace", UNION_DIV, "Lew Wallace's 3rd Division", "Maj-Gen Lew Wallace",
     "Camped at Crump's Landing five miles downriver, it took the wrong road on the 6th and reached the field only "
     "after dark. Fresh on the 7th, it opened the Federal counter-attack on the right, driving the Confederates back "
     "past Shiloh church.",
     [B("M. L. Smith's 1st Brigade", "Col Morgan L. Smith", ["8th Missouri", "11th Indiana", "24th Indiana"],
        ["Battery L, 1st Missouri Light Artillery"]),
      B("Thayer's 2nd Brigade", "Col John M. Thayer", ["1st Nebraska", "23rd Indiana", "58th Ohio"], ["9th Indiana Battery"]),
      B("Whittlesey's 3rd Brigade", "Col Charles Whittlesey", ["20th Ohio", "76th Ohio", "78th Ohio"]),
      ("cavalry", "Wallace's Cavalry", None,
       [u("uw-cav-sbc-s2", "5th Ohio Cavalry (3rd Battalion)"), u("uw-cav-rc-s2", "11th Illinois Cavalry (3rd Battalion)")])],
     ["The two cavalry battalions weren't brigaded; they're put together here. The list allows one Smoothbore Carbine "
      "regiment, so the Illinois battalion is Rifled Carbine Cavalry."],
     [("68th Ohio and 56th Ohio", "Not engaged")]),
    ("hurlbut", UNION_DIV, "Hurlbut's 4th Division", "Brig-Gen Stephen A. Hurlbut",
     "Came up from its camps near the landing to hold the peach orchard and the left of the Hornet's Nest, where it "
     "stood through the middle of the day before falling back to Grant's last line by the landing.",
     [B("Williams's 1st Brigade", "Col Nelson G. Williams", ["3rd Iowa", "28th Illinois", "32nd Illinois", "41st Illinois"],
        ["Battery C, 1st Missouri Light Artillery (Mann)"]),
      B("Veatch's 2nd Brigade", "Col James C. Veatch", ["25th Indiana", "14th Illinois", "15th Illinois", "46th Illinois"],
        ["Battery B, 1st Michigan Light Artillery"]),
      B("Lauman's 3rd Brigade", "Brig-Gen Jacob G. Lauman", ["31st Indiana", "44th Indiana", "17th Kentucky", "25th Kentucky"])],
     [], [("5th Ohio Cavalry (1st and 2nd Battalions)", "A single cavalry regiment: a cavalry brigade needs two"),
          ("13th Ohio Battery", "Only a section, which fled early")]),
    ("sherman", UNION_DIV, "Sherman's 5th Division", "Brig-Gen William T. Sherman",
     "Camped round Shiloh church on the army's right front, it took the first great attack at dawn. Hildebrand's "
     "brigade broke, but Sherman, wounded and with horses shot under him, held the rest together and fell back fighting "
     "towards the river road; on the 7th it joined the advance that retook its camps.",
     [B("McDowell's 1st Brigade", "Col John A. McDowell", ["6th Iowa", "46th Ohio", "40th Illinois"], ["6th Indiana Battery"]),
      B("Stuart's 2nd Brigade", "Col David Stuart", ["55th Illinois", "54th Ohio", "71st Ohio"],
        ["Battery B, 1st Illinois Light Artillery (Taylor)"]),
      B("Hildebrand's 3rd Brigade", "Col Jesse Hildebrand", ["53rd Ohio", "57th Ohio", "77th Ohio"],
        ["Battery E, 1st Illinois Light Artillery (Waterhouse)"]),
      B("Buckland's 4th Brigade", "Col Ralph P. Buckland", ["48th Ohio", "70th Ohio", "72nd Ohio"])],
     ["Stuart's brigade fought apart from the rest of the division, on the far left by the river."],
     [("4th Illinois Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
    ("prentiss", UNION_DIV, "Prentiss's 6th Division", "Brig-Gen Benjamin M. Prentiss",
     "Peabody's patrol found the Confederate army at dawn and brought on the battle. Overrun in its camps, the division "
     "rallied in the sunken road and, with W. H. L. Wallace's men, held the Hornet's Nest for six hours under Grant's "
     "order to hold at all costs, until it was surrounded and Prentiss surrendered with some two thousand men.",
     [B("Peabody's 1st Brigade", "Col Everett Peabody", ["21st Missouri", "25th Missouri", "16th Wisconsin", "12th Michigan", "15th Iowa"],
        ["5th Ohio Battery", "3rd Ohio Battery"]),
      B("Miller's 2nd Brigade", "Col Madison Miller", ["18th Missouri", "61st Illinois", "16th Iowa", "23rd Missouri", "18th Wisconsin"],
        ["1st Minnesota Battery"])],
     ["The 15th Iowa, 23rd Missouri and 18th Wisconsin were unbrigaded, joining the division the morning of the battle; "
      "they're shared between its brigades here."],
     [("11th Illinois Cavalry", "A single cavalry regiment: a cavalry brigade needs two"),
      ("15th Michigan, 14th Wisconsin and the unassigned batteries", "Reached the army without a division")]),
    ("mccook", BUELL_DIV, "McCook's 2nd Division", "Brig-Gen Alexander McD. McCook",
     "Marched up overnight from Savannah and crossed on the morning of the 7th to take the centre of Buell's line, "
     "where Rousseau's brigade, with its battalions of Regulars, retook McClernand's camps.",
     [B("Rousseau's 4th Brigade", "Brig-Gen Lovell H. Rousseau",
        ["15th US Infantry (1st Battalion)", "16th US Infantry (1st Battalion)", "19th US Infantry (1st Battalion)",
         "1st Ohio", "6th Indiana", "5th Kentucky"],
        [u("uw-art-12pdr", "Battery H, 5th US Artillery (Terrill)")],
        rifled=("15th US Infantry (1st Battalion)", "16th US Infantry (1st Battalion)", "19th US Infantry (1st Battalion)")),
      B("Kirk's 5th Brigade", "Col Edward N. Kirk", ["77th Pennsylvania", "29th Indiana", "30th Indiana", "34th Illinois"]),
      B("Gibson's 6th Brigade", "Col William H. Gibson", ["15th Ohio", "49th Ohio", "32nd Indiana", "39th Indiana"])],
     ["The Regular battalions are Rifled Musket Infantry; Terrill's Regular battery is a 12 pdr battery."], []),
    ("nelson", BUELL_DIV, "Nelson's 4th Division", "Brig-Gen William Nelson",
     "The first of Buell's divisions to arrive, Ammen's brigade crossed in time to steady Grant's last line by the "
     "landing on the evening of the 6th. On the 7th it led Buell's advance on the left, through the peach orchard.",
     [B("Ammen's 10th Brigade", "Col Jacob Ammen", ["6th Ohio", "24th Ohio", "36th Indiana"]),
      B("Hazen's 19th Brigade", "Col William B. Hazen", ["6th Kentucky", "9th Indiana", "41st Ohio"]),
      B("Bruce's 22nd Brigade", "Col Sanders D. Bruce", ["1st Kentucky", "2nd Kentucky", "20th Kentucky"])],
     ["Nelson's division marched ahead of its artillery and fought without it, borrowing guns from Grant's army."],
     [("2nd Indiana Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
    ("crittenden", BUELL_DIV, "Crittenden's 5th Division", "Brig-Gen Thomas L. Crittenden",
     "Crossed overnight and fought between Nelson and McCook on the 7th, pushing the Confederates back across the "
     "ground lost the day before.",
     [B("Boyle's 11th Brigade", "Brig-Gen Jeremiah T. Boyle", ["19th Ohio", "59th Ohio", "9th Kentucky", "13th Kentucky"],
        ["Battery G, 1st Ohio Light Artillery"]),
      B("Smith's 14th Brigade", "Col William S. Smith", ["13th Ohio", "11th Kentucky", "26th Kentucky"],
        ["Batteries H and M, 4th US Artillery"])], [],
     [("3rd Kentucky Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
    ("wood", BUELL_DIV, "Wood's 6th Division", "Brig-Gen Thomas J. Wood",
     "The last of Buell's divisions, it reached the field only in the afternoon of the 7th, as the Confederates were "
     "withdrawing, and was hardly engaged.",
     [B("Garfield's 20th Brigade", "Brig-Gen James A. Garfield", ["64th Ohio", "65th Ohio", "13th Michigan", "51st Indiana"]),
      B("Wagner's 21st Brigade", "Col George D. Wagner", ["15th Indiana", "10th Indiana", "57th Indiana", "24th Kentucky"])], [], []),
]

SHILOH_CONF = [
    ("clark", "Clark's 1st Division", "Polk's I Corps", "Brig-Gen Charles Clark",
     "Went in behind Bragg's and Hardee's lines in the morning of the 6th, its brigades sent wherever the attack stalled: "
     "Stewart's against the Hornet's Nest, Russell's against McClernand.",
     [B("Russell's 1st Brigade", "Col Robert M. Russell", ["11th Louisiana", "12th Tennessee", "13th Tennessee", "22nd Tennessee"],
        ["Bankhead's Tennessee Battery"], large="11th Louisiana"),
      B("Stewart's 2nd Brigade", "Brig-Gen Alexander P. Stewart", ["13th Arkansas", "4th Tennessee", "5th Tennessee", "33rd Tennessee"],
        ["Stanford's Mississippi Battery"])], [], []),
    ("cheatham", "Cheatham's 2nd Division", "Polk's I Corps", "Maj-Gen Benjamin F. Cheatham",
     "Its brigades attacked the Hornet's Nest again and again across Duncan's field through the afternoon of the 6th, "
     "and held the Confederate left against the Federal counter-attack on the 7th.",
     [B("Johnson's 1st Brigade", "Brig-Gen Bushrod R. Johnson", ["Blythe's Mississippi", "2nd Tennessee (Walker's)", "15th Tennessee", "154th Tennessee"],
        ["Polk's Tennessee Battery"], large="154th Tennessee"),
      B("Stephens's 2nd Brigade", "Col William H. Stephens", ["7th Kentucky", "1st Tennessee Battalion", "6th Tennessee", "9th Tennessee"],
        ["Smith's Mississippi Battery"]),
      ("cavalry", "Cheatham's Cavalry", "Col Andrew J. Lindsay",
       [u("cw-cav-sbc-s2", "1st Mississippi Cavalry"), u("cw-cav-sp-s2", "Mississippi and Alabama Battalion (Brewer)")])],
     ["The division's two cavalry units are a brigade here, under Lindsay of the 1st Mississippi."],
     [("47th Tennessee", "Arrived only on the 7th")]),
    ("ruggles", "Ruggles's 1st Division", "Bragg's II Corps", "Brig-Gen Daniel Ruggles",
     "Gibson's brigade was thrown four times against the Hornet's Nest without support, until Ruggles gathered some "
     "sixty guns into a great battery that pounded the position into surrender.",
     [B("Gibson's 1st Brigade", "Col Randall L. Gibson", ["1st Arkansas", "4th Louisiana", "13th Louisiana", "19th Louisiana"]),
      B("Anderson's 2nd Brigade", "Brig-Gen Patton Anderson",
        ["1st Florida Battalion", "17th Louisiana", "20th Louisiana", "9th Texas", "Confederate Guards Response Battalion"],
        ["Washington Artillery, 5th Company"]),
      B("Pond's 3rd Brigade", "Col Preston Pond Jr", ["16th Louisiana", "18th Louisiana", "Crescent Regiment", "Orleans Guard Battalion", "38th Tennessee"],
        ["Ketchum's Alabama Battery"], large="Crescent Regiment")],
     ["Ruggles's great battery was gathered from batteries across the army, not his own."],
     [("Jenkins's Alabama Cavalry Battalion", "A single cavalry unit: a cavalry brigade needs two")]),
    ("withers", "Withers's 2nd Division", "Bragg's II Corps", "Brig-Gen Jones M. Withers",
     "On the Confederate right, it overran Prentiss's camps and Stuart's brigade by the river, then pressed on towards "
     "the landing in the evening until stopped by the guns and gunboats of Grant's last line.",
     [B("Gladden's 1st Brigade", "Brig-Gen Adley H. Gladden", ["21st Alabama", "22nd Alabama", "25th Alabama", "26th Alabama", "1st Louisiana Regulars"],
        ["Robertson's Alabama Battery"], large="22nd Alabama"),
      B("Chalmers's 2nd Brigade", "Brig-Gen James R. Chalmers", ["5th Mississippi", "7th Mississippi", "9th Mississippi", "10th Mississippi", "52nd Tennessee"],
        ["Gage's Alabama Battery"]),
      B("Jackson's 3rd Brigade", "Brig-Gen John K. Jackson", ["17th Alabama", "18th Alabama", "19th Alabama", "2nd Texas"],
        ["Girardey's Georgia Battery"])],
     ["Gladden was mortally wounded early in the attack; Adams and then Deas led his brigade."], []),
    ("hardee", "Hardee's III Corps", "Johnston's Army of Mississippi", "Maj-Gen William J. Hardee",
     "The first line of the Confederate attack, it fell on Sherman's and Prentiss's camps at dawn. Cleburne's brigade "
     "lost a third of its men in the swamps before Shiloh church; Hindman's and Wood's swept through Prentiss's camps.",
     [B("Hindman's Brigade", "Brig-Gen Thomas C. Hindman", ["2nd Arkansas", "6th Arkansas", "7th Arkansas", "3rd Confederate"],
        ["Swett's Mississippi Battery"]),
      B("Cleburne's Brigade", "Brig-Gen Patrick R. Cleburne",
        ["15th Arkansas", "6th Mississippi", "2nd Tennessee (Bate's)", "35th Tennessee", "23rd Tennessee", "24th Tennessee"],
        ["Trigg's Arkansas Battery", "Helena Artillery (Calvert)"], large="6th Mississippi"),
      B("Wood's Brigade", "Brig-Gen Sterling A. M. Wood",
        ["16th Alabama", "8th Arkansas", "9th Arkansas and 3rd Mississippi Battalions", "27th Tennessee", "44th Tennessee", "55th Tennessee"],
        ["Harper's Mississippi Battery"])],
     ["Hardee's corps was three brigades without divisions, Hindman commanding his own and Wood's; it's built as a "
      "force under Hardee. Wood's brigade had seven regiments and battalions; its two battalions are one regiment here."],
     [("Georgia Dragoons", "A single cavalry company")]),
    ("breckinridge", "Breckinridge's Reserve Corps", "Johnston's Army of Mississippi", "Brig-Gen John C. Breckinridge",
     "Brought in on the Confederate right in the late morning, it broke the Federal left by the peach orchard, where "
     "Johnston was killed leading Statham's men forward. It covered the army's retreat on the 7th.",
     [B("Trabue's 1st Brigade", "Col Robert P. Trabue",
        ["4th Alabama and Crews's Tennessee Battalions", "31st Alabama", "3rd Kentucky", "4th Kentucky", "5th Kentucky", "6th Kentucky"],
        ["Byrne's Kentucky Battery", "Cobb's Kentucky Battery"], large="4th Kentucky"),
      B("Bowen's 2nd Brigade", "Brig-Gen John S. Bowen", ["9th Arkansas", "10th Arkansas", "2nd Confederate", "1st Missouri"],
        ["Hudson's Mississippi Battery"]),
      B("Statham's 3rd Brigade", "Col Walter S. Statham",
        ["15th Mississippi", "22nd Mississippi", "19th Tennessee", "20th Tennessee", "28th Tennessee", "45th Tennessee"],
        ["Rutledge's Tennessee Battery"])],
     ["Trabue's brigade had seven regiments and battalions; its two battalions are one regiment here."],
     [("Morgan's Kentucky cavalry squadron", "Too few for a regiment")]),
]

SHILOH = {
    "id": "shiloh", "name": "Shiloh", "date": "6–7 April 1862", "campaign": ACW,
    "summary": "Albert Sidney Johnston gathered every man he could at Corinth and marched to strike Grant's army in its "
               "camps by Pittsburg Landing before Buell's could join it. At dawn on the 6th his army fell on the "
               "unentrenched Federal camps by surprise and drove them back towards the river, but a knot of Federal "
               "divisions held the sunken road of the Hornet's Nest for most of the day, and Johnston was killed in the "
               "afternoon. By nightfall Grant's army was pinned against the Tennessee; overnight Buell's divisions and Lew "
               "Wallace's crossed, and on the 7th the Federals took back all they had lost. With some 23,000 casualties, "
               "Shiloh was the bloodiest battle in American history so far.",
    "sources": [wiki("Battle_of_Shiloh_order_of_battle:_Union", "Battle of Shiloh order of battle: Union"),
                wiki("Battle_of_Shiloh_order_of_battle:_Confederate", "Battle of Shiloh order of battle: Confederate"),
                wiki("Battle_of_Shiloh", "Battle of Shiloh")],
    "forces": [],
}


def _shiloh_brigades(side, specs):
    out = []
    for spec in specs:
        if spec[0] == "cavalry":
            _, name, commander, units = spec
            out.append(bde("uw-cavalry-brigade" if side == US else "cw-cavalry-brigade", name, commander, units))
        else:
            out.append(west_bde(side, spec))
    return out


for key, (nation, army), name, commander, summary, specs, notes, missing in SHILOH_UNION:
    SHILOH["forces"].append(acw_force(f"shiloh-{key}", nation, name, army, US, summary, _shiloh_brigades(US, specs), commander,
                                      notes=[DIVISION, ARMS, SHILOH_GUNS] + notes, missing=missing, period="1862"))
for key, name, formation, commander, summary, specs, notes, missing in SHILOH_CONF:
    SHILOH["forces"].append(acw_force(f"shiloh-{key}", CW, name, formation, CS, summary, _shiloh_brigades(CS, specs), commander,
                                      notes=[DIVISION, SHILOH_ARMS, SHILOH_GUNS] + notes, missing=missing, period="1862"))
SHILOH["forces"].append(acw_force(
    "shiloh-cavalry", CW, "The Army's Cavalry", "Johnston's Army of Mississippi", CS,
    "Unattached to the corps, the cavalry regiments guarded the army's flanks on the 6th. On the 8th Forrest's "
    "troopers turned on Sherman's pursuit at Fallen Timbers and drove it off; Forrest was badly wounded.",
    [bde("cw-cavalry-brigade", "Forrest's Brigade", "Col Nathan Bedford Forrest",
         [u("cw-cav-sbc-s3", "Forrest's Tennessee Cavalry"), u("cw-cav-sp-s2", "1st Alabama Cavalry (Clanton)"),
          u("cw-cav-rc-s2", "8th Texas Cavalry (Wharton, Terry's Rangers)"),
          u("cw-art-6pdr", "Jackson Light Artillery (Hubbard)", options=["horse-artillery"])])],
    None,
    notes=["The army's three unattached cavalry regiments weren't a brigade; they're put together here under Forrest, "
           "the list's own Nathan Bedford Forrest, at Staff Rating 9. Its Commanding General is left unnamed.",
           "The list allows one Shotguns and Pistols regiment: Clanton's. The Texas Rangers carried their own revolvers "
           "and rifles, so they're Rifled Carbine Cavalry.",
           "A force of cavalry alone can't field the large infantry regiment the 1862 list needs, which shows as a "
           "historical departure."],
    period="1862", missing=[("McClung's Tennessee Battery", "Unattached; the cavalry brigade takes Hubbard's")]))

SHILOH_GREEN = {
    "shiloh-mcclernand": "Col Abraham M. Hare", "shiloh-wallace": "Col Thomas W. Sweeny",
    "shiloh-lew-wallace": "Col Charles Whittlesey", "shiloh-hurlbut": "Col Nelson G. Williams",
    "shiloh-sherman": "Col Jesse Hildebrand", "shiloh-prentiss": "Col Madison Miller", "shiloh-mccook": "Col Edward N. Kirk",
    "shiloh-nelson": "Col Sanders D. Bruce", "shiloh-crittenden": "Col William S. Smith", "shiloh-wood": "Col George D. Wagner",
    "shiloh-clark": "Col Robert M. Russell", "shiloh-cheatham": "Col William H. Stephens", "shiloh-ruggles": "Col Preston Pond Jr",
    "shiloh-withers": "Brig-Gen Adley H. Gladden", "shiloh-hardee": "Brig-Gen Sterling A. M. Wood",
    "shiloh-breckinridge": "Col Walter S. Statham", "shiloh-cavalry": None,
}

# ================================================================ First Winchester, 25 May 1862

EAST_GUNS_US = ("The orders of battle don't give the batteries' guns; the 1862 list has no 6 pdrs, so they're 3\" Rifle and "
                "12 pdr batteries, one to a brigade.")
EAST_GUNS_CS = "The orders of battle don't give the batteries' guns; they're 6 pdr smoothbores, one to a brigade."


def foot_cavalry(name, commander, smoothbore, rifled):
    return bde("ce-foot-cavalry", name, commander,
               [u("ce-foot-cavalry-sb", r) for r in smoothbore] + [u("ce-foot-cavalry-rm", r) for r in rifled])


def stonewall(commander, smoothbore, rifled, battery):
    return bde("ce-stonewall-brigade", "The Stonewall Brigade", commander,
               [u("ce-stonewall-brigade-sb", r) for r in smoothbore] + [u("ce-stonewall-brigade-rm", r) for r in rifled]
               + [u("ce-stonewall-brigade-bty", battery)])


FIRST_WINCHESTER = {
    "id": "first-winchester", "name": "First Winchester", "date": "25 May 1862", "campaign": ACW,
    "summary": "Two days after Jackson fell on the Federal post at Front Royal, Banks raced his outflanked army north down "
               "the Valley Pike to Winchester, with Jackson's men marching through the night behind him. At dawn Ewell "
               "attacked from the Front Royal road while Jackson's brigades went for Bower's Hill south of the town; "
               "Taylor's Louisiana brigade swept over the hill's crest, Gordon's line gave way, and Banks's army streamed "
               "through Winchester and on to the Potomac, thirty-five miles away, losing a third of its men and a great "
               "store of supplies.",
    "sources": [wiki("First_Battle_of_Winchester_order_of_battle:_Union", "First Battle of Winchester order of battle: Union"),
                wiki("First_Battle_of_Winchester_order_of_battle:_Confederate", "First Battle of Winchester order of battle: Confederate"),
                wiki("First_Battle_of_Winchester", "First Battle of Winchester")],
    "forces": [
        acw_force(
            "first-winchester-banks", UE, "Banks's Army", "Williams's division and Hatch's cavalry, Department of the Shenandoah", US,
            "Outflanked at Front Royal, Banks fell back to Winchester and turned to fight on the hills south of the town. "
            "Gordon's brigade held Bower's Hill and Donnelly's the Front Royal road through the early morning, until Taylor's "
            "Louisianans charged over the hill and the whole line broke; the cavalry covered the flight to the Potomac.",
            [ue_bde("Donnelly's 1st Brigade", "Col Dudley Donnelly", ["5th Connecticut", "28th New York", "46th Pennsylvania"],
                    u("ue-art-3in6", "Battery M, 1st New York Light Artillery")),
             ue_bde("Gordon's 3rd Brigade", "Col George H. Gordon", ["27th Indiana", "2nd Massachusetts", "29th Pennsylvania", "3rd Wisconsin"],
                    u("ue-art-12pdr6-37", "Battery F, 4th US Artillery")),
             bde("ue-cavalry-brigade", "Hatch's Cavalry Brigade", "Brig-Gen John P. Hatch",
                 [u("ue-cav-rc-s2", "1st Maine Cavalry (2nd Battalion)"), u("ue-cav-sbc-s2", "1st Maryland Cavalry (five companies)"),
                  u("ue-cav-rc-s2", "5th New York Cavalry"), u("ue-cav-rc-s2", "1st Vermont Cavalry"),
                  u("ue-cav-rc-s2", "1st Michigan Cavalry (five companies)")])],
            "Maj-Gen Nathaniel P. Banks",
            notes=["Banks commanded his small army himself; Williams's division and the cavalry are a force under him.",
                   EAST_ARMS_US, EAST_GUNS_US,
                   "The five companies of the 1st Michigan, attached to Williams's division, are with Hatch here. The list "
                   "allows one Smoothbore Carbine regiment, so the rest are Rifled Carbine Cavalry."],
            period="1862",
            missing=[("Battery F, Pennsylvania Light Artillery", "A brigade takes only one battery, and foot artillery can't go to the cavalry"),
                     ("Geary's command", "Guarding the Manassas Gap Railroad, away from the battle")],
        ),
        acw_force(
            "first-winchester-jackson", CE, "Jackson's Division", "Jackson's Army of the Valley", CS,
            "After the night march up the Valley Pike, Winder's Stonewall Brigade took the ridge facing Bower's Hill at "
            "dawn and was held there under the Federal guns. Jackson brought up Campbell's and Fulkerson's brigades on its "
            "left, and when Taylor's Louisianans had cleared the hill they all went forward together into Winchester.",
            [stonewall("Brig-Gen Charles S. Winder", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                       "Rockbridge Artillery (Poague)"),
             foot_cavalry("Campbell's 2nd Brigade", "Col John A. Campbell", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             foot_cavalry("Fulkerson's 3rd Brigade", "Col Samuel V. Fulkerson", ["10th Virginia", "23rd Virginia"], ["37th Virginia"])],
            "Maj-Gen Thomas J. Jackson",
            notes=["Jackson is the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9.",
                   "Campbell's and Fulkerson's Virginians, who had marched with Jackson since the Valley campaign began, are "
                   "the list's Jackson's Foot Cavalry, which it offers in 1862.",
                   "The Stonewall Brigade and the Foot Cavalry take at most three smoothbore regiments each; the rest are "
                   "their Rifled ones."],
            period="1862", general="ce-cmd-jackson",
            missing=[("Wooding's, Carpenter's, Caskie's, Carrington's and Cutshaw's batteries", "The Foot Cavalry brigades take no batteries, and the Stonewall Brigade only its own")],
        ),
        acw_force(
            "first-winchester-ewell", CE, "Ewell's Division", "Jackson's Army of the Valley", CS,
            "Ewell opened the battle on the Front Royal road with Trimble's brigade and the 1st Maryland. Jackson sent "
            "Taylor's Louisiana brigade, with Scott's and Elzey's behind it, round to the left, where Taylor dressed his "
            "line under fire and charged over Bower's Hill to break the Federal right; the cavalry was too scattered to "
            "follow up the rout.",
            [ce_bde("Scott's 2nd Brigade", "Col William C. Scott", ["44th Virginia", "52nd Virginia", "58th Virginia"],
                    u("ce-art-6pdr", "Lusk's Battery")),
             ce_bde("Elzey's 4th Brigade", "Brig-Gen Arnold Elzey", ["12th Georgia", "13th Virginia", "25th Virginia", "31st Virginia"],
                    u("ce-art-6pdr", "Brockenbrough's Battery")),
             ce_bde("Trimble's 7th Brigade", "Brig-Gen Isaac R. Trimble",
                    ["15th Alabama", "21st Georgia", "16th Mississippi", "21st North Carolina", u("ce-inf-sb-s3", "1st Maryland")],
                    u("ce-art-6pdr", "Courtney's Battery")),
             ce_bde("Taylor's 8th Brigade", "Brig-Gen Richard Taylor",
                    ["6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana", "1st Louisiana Special Battalion (Wheat's Tigers)"],
                    u("ce-art-6pdr", "Raine's Battery")),
             bde("ce-cavalry-brigade", "Steuart's Cavalry", "Brig-Gen George H. Steuart",
                 [u("ce-cav-rc-s2", "2nd Virginia Cavalry"), u("ce-cav-sp-s2", "6th Virginia Cavalry"),
                  u("ce-cav-rc-s3", "7th Virginia Cavalry (Ashby)"), u("ce-art-6pdr", "Chew's Battery", options=["horse-artillery"])])],
            "Maj-Gen Richard S. Ewell",
            notes=[DIVISION, EAST_ARMS_CS, EAST_GUNS_CS,
                   "Johnson's 1st Maryland, independent in the order of battle, fought with Trimble on the Front Royal road; "
                   "it's in his brigade here, a large regiment at Stamina 3.",
                   "The cavalry is the order of battle's brigade under Steuart; Ashby's huge 7th Virginia is at Stamina 3. "
                   "The list allows one Shotguns and Pistols regiment: Flournoy's 6th Virginia."],
            period="1862",
            missing=[("Rice's Battery", "A brigade takes only one battery")],
        ),
    ],
}

# ================================================================ Seven Pines, 31 May – 1 June 1862


def guns_us(names):
    """Union batteries of 1862, one to a brigade: the list caps the four-gun 3" Rifle and 12 pdr batteries at one
    each, so they alternate between the six-gun ones"""
    kinds = ["ue-art-3in6", "ue-art-12pdr6-37"]
    return [u(kinds[i % 2], n) if n else None for i, n in enumerate(names)]


def east_us_force(id_, name, formation, commander, summary, brigades, batteries, notes=(), missing=()):
    """A Union Eastern force of 1862: brigades as (name, commander, regiments) or built brigades, with a battery each"""
    built = []
    for spec, bty in zip(brigades, guns_us(batteries) + [None] * (len(brigades) - len(batteries))):
        built.append(ue_bde(*spec, bty) if isinstance(spec, tuple) else spec)
    return acw_force(id_, UE, name, formation, US, summary, built, commander,
                     notes=[DIVISION, EAST_ARMS_US, EAST_GUNS_US] + list(notes), missing=missing, period="1862")


def east_cs_force(id_, name, formation, commander, summary, brigades, notes=(), missing=(), general=None):
    """A Confederate Eastern force of 1862: brigades as (name, commander, regiments, battery or None) or built brigades"""
    built = [ce_bde(s[0], s[1], s[2], u("ce-art-6pdr", s[3]) if s[3] else None) if isinstance(s, tuple) else s for s in brigades]
    return acw_force(id_, CE, name, formation, CS, summary, built, commander,
                     notes=[DIVISION, EAST_ARMS_CS, EAST_GUNS_CS] + list(notes), missing=missing, period="1862", general=general)


MCCLELLAN = "McClellan's Army of the Potomac"
JOHNSTON = "Johnston's Army of Northern Virginia"

SEVEN_PINES = {
    "id": "seven-pines", "name": "Seven Pines (Fair Oaks)", "date": "31 May – 1 June 1862", "campaign": ACW,
    "summary": "With McClellan's army astride the Chickahominy and the river flooded by heavy rain, Johnston struck at the "
               "two Federal corps south of it, six miles from Richmond. His plan went wrong from the start: Longstreet "
               "took the wrong road and the attack began hours late. D. H. Hill's division overran Casey's raw division "
               "at Seven Pines, but Sumner brought Sedgwick's division over the swaying Grapevine Bridge to stop Whiting "
               "at Fair Oaks, and Johnston was badly wounded at dusk. Renewed attacks on 1 June gained nothing, and the "
               "next day Robert E. Lee took command of the army.",
    "sources": [wiki("Battle_of_Seven_Pines_order_of_battle:_Union", "Battle of Seven Pines order of battle: Union"),
                wiki("Battle_of_Seven_Pines_order_of_battle:_Confederate", "Battle of Seven Pines order of battle: Confederate"),
                wiki("Battle_of_Seven_Pines", "Battle of Seven Pines")],
    "forces": [
        east_us_force(
            "seven-pines-casey", "Casey's 3rd Division", f"Keyes's IV Corps, {MCCLELLAN}", "Brig-Gen Silas Casey",
            "The rawest division in the army, holding the most exposed position in its half-built redoubt west of Seven "
            "Pines. It took the full weight of D. H. Hill's attack, fought for some hours, and was driven back through "
            "Couch's line, losing its guns and camps.",
            [("Naglee's 1st Brigade", "Brig-Gen Henry M. Naglee", ["11th Maine", "56th New York", "100th New York", "52nd Pennsylvania", "104th Pennsylvania"]),
             ("Wessells's 2nd Brigade", "Brig-Gen Henry W. Wessells", ["96th New York", "85th Pennsylvania", "101st Pennsylvania", "103rd Pennsylvania"]),
             ("Palmer's 3rd Brigade", "Brig-Gen Innis N. Palmer", ["81st New York", "85th New York", "92nd New York", "98th New York"])],
            ["Battery A, 1st New York Light Artillery", "Battery H, 1st New York Light Artillery", "7th New York Battery"],
            missing=[("8th New York Battery", "A brigade takes only one battery"),
                     ("8th Pennsylvania Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
        east_us_force(
            "seven-pines-couch", "Couch's 1st Division", f"Keyes's IV Corps, {MCCLELLAN}", "Brig-Gen Darius N. Couch",
            "Held the second line at Seven Pines and was driven back in turn as Hill's men came on; Couch, cut off with "
            "Abercrombie's brigade, fell back to Fair Oaks station and fought beside Sedgwick into the evening.",
            [("Peck's 1st Brigade", "Brig-Gen John J. Peck", ["55th New York", "62nd New York", "93rd Pennsylvania", "102nd Pennsylvania"]),
             ("Abercrombie's 2nd Brigade", "Brig-Gen John J. Abercrombie", ["65th New York", "67th New York", "23rd Pennsylvania", "61st Pennsylvania", "82nd Pennsylvania"]),
             ("Devens's 3rd Brigade", "Brig-Gen Charles Devens", ["7th Massachusetts", "10th Massachusetts", "36th New York"])],
            ["Battery C, 1st Pennsylvania Light Artillery", "Battery D, 1st Pennsylvania Light Artillery", "Battery E, 1st Pennsylvania Light Artillery"],
            missing=[("Battery H, 1st Pennsylvania Light Artillery", "A brigade takes only one battery")]),
        east_us_force(
            "seven-pines-kearny", "Kearny's 3rd Division", f"Heintzelman's III Corps, {MCCLELLAN}", "Brig-Gen Philip Kearny",
            "Hurried forward from the rear in the afternoon of the 31st to shore up Keyes's broken line, Berry's and "
            "Jameson's brigades fought through the woods south of the Williamsburg road and held there until dark.",
            [("Jameson's 1st Brigade", "Brig-Gen Charles D. Jameson", ["87th New York", "57th Pennsylvania", "63rd Pennsylvania", "105th Pennsylvania"]),
             ("Birney's 2nd Brigade", "Col J. H. Hobart Ward", ["3rd Maine", "4th Maine", "38th New York", "40th New York"]),
             ("Berry's 3rd Brigade", "Brig-Gen Hiram G. Berry", ["2nd Michigan", "3rd Michigan", "5th Michigan", "37th New York"])],
            [],
            notes=["Birney, under arrest for his handling of the brigade on the 31st, gave it up to Ward."],
            missing=[("Kearny's batteries and the 3rd Pennsylvania Cavalry", "Left guarding the White Oak Swamp bridges; not engaged")]),
        east_us_force(
            "seven-pines-hooker", "Hooker's 2nd Division", f"Heintzelman's III Corps, {MCCLELLAN}", "Brig-Gen Joseph Hooker",
            "Came up on the morning of 1 June and drove the Confederates back through the woods south of the railroad, "
            "the Excelsior Brigade and Grover's brigade leading.",
            [("Grover's 1st Brigade", "Brig-Gen Cuvier Grover", ["1st Massachusetts", "11th Massachusetts", "2nd New Hampshire", "26th Pennsylvania"]),
             ("The Excelsior Brigade", "Brig-Gen Daniel E. Sickles", ["70th New York", "71st New York", "72nd New York", "73rd New York", "74th New York"]),
             ("Patterson's 3rd Brigade", "Brig-Gen Francis E. Patterson", ["5th New Jersey", "8th New Jersey"])],
            ["Battery D, 1st New York Light Artillery", "4th New York Battery", "6th New York Battery"],
            missing=[("6th and 7th New Jersey", "Guarding the White Oak Swamp bridges; not engaged"),
                     ("Battery H, 1st US Artillery", "A brigade takes only one battery")]),
        east_us_force(
            "seven-pines-sedgwick", "Sedgwick's 2nd Division", f"Sumner's II Corps, {MCCLELLAN}", "Brig-Gen John Sedgwick",
            "Sumner marched it over the Grapevine Bridge as the flood rose round it, and it came up at Fair Oaks station "
            "late on the 31st to stop Whiting's attack on the Federal right; Kirby's Napoleons, dragged through the mud, "
            "did much of the work.",
            [("Gorman's 1st Brigade", "Brig-Gen Willis A. Gorman", ["15th Massachusetts", "1st Minnesota", "34th New York", "82nd New York"]),
             ("Burns's 2nd Brigade", "Brig-Gen William W. Burns", ["69th Pennsylvania", "71st Pennsylvania", "72nd Pennsylvania", "106th Pennsylvania"]),
             ("Dana's 3rd Brigade", "Brig-Gen Napoleon J. T. Dana", ["19th Massachusetts", "20th Massachusetts", "7th Michigan", "42nd New York"])],
            ["Battery A, 1st Rhode Island Light Artillery", "Battery I, 1st US Artillery (Kirby)", "Battery B, 1st Rhode Island Light Artillery"],
            missing=[("Battery G, 1st Rhode Island Light Artillery", "A brigade takes only one battery"),
                     ("Massachusetts and Minnesota sharpshooter companies", "Single companies, attached to regiments")]),
        east_us_force(
            "seven-pines-richardson", "Richardson's 1st Division", f"Sumner's II Corps, {MCCLELLAN}", "Brig-Gen Israel B. Richardson",
            "Crossed the Chickahominy behind Sedgwick and on the morning of 1 June met Pickett's and Mahone's attacks "
            "along the railroad, French's and Howard's brigades bearing the brunt; Howard lost his right arm.",
            [("Howard's 1st Brigade", "Brig-Gen Oliver O. Howard", ["5th New Hampshire", "61st New York", "64th New York", "81st Pennsylvania"]),
             bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-sb", "63rd New York"), u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York")]),
             ("French's 3rd Brigade", "Brig-Gen William H. French", ["52nd New York", "57th New York", "66th New York", "53rd Pennsylvania"])],
            ["Battery B, 1st New York Light Artillery", None, "Batteries A and C, 4th US Artillery"],
            notes=["Meagher's brigade is the list's Irish Brigade, with the smoothbores its New Yorkers carried."],
            missing=[("Battery G, 1st New York Light Artillery", "The Irish Brigade takes no battery")]),
        east_cs_force(
            "seven-pines-longstreet", "Longstreet's Division", f"Longstreet's right wing, {JOHNSTON}", "Maj-Gen James Longstreet",
            "Longstreet marched his division down the wrong road, jamming Huger's and delaying the whole attack. Once in, "
            "Kemper's and Jenkins's brigades backed D. H. Hill's assault on the 31st, Jenkins pushing deep beyond Seven "
            "Pines; on 1 June Pickett's, Pryor's and Wilcox's fought along the railroad and fell back.",
            [("Kemper's Brigade", "Col James L. Kemper", ["1st Virginia", "7th Virginia", "11th Virginia", "17th Virginia"], "Rogers's Battery"),
             ("Jenkins's Brigade", "Col Micah Jenkins",
              ["5th South Carolina", "6th South Carolina", "4th South Carolina Battalion", "Palmetto Sharpshooters", "1st Louisiana Zouave Battalion"],
              "Stribling's Battery"),
             ("Pickett's Brigade", "Brig-Gen George E. Pickett", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia"], "Dearing's Battery"),
             ("Wilcox's Brigade", "Brig-Gen Cadmus M. Wilcox", ["9th Alabama", "10th Alabama", "11th Alabama", "19th Mississippi"], "Stanard's Howitzers, 3rd Company"),
             ("Colston's Brigade", "Brig-Gen Raleigh E. Colston", ["3rd Virginia", "13th North Carolina", "14th North Carolina"], None),
             ("Pryor's Brigade", "Brig-Gen Roger A. Pryor", ["8th Alabama", "14th Alabama", "14th Louisiana", "32nd Virginia"], "Macon's Battery")],
            notes=["Longstreet is the list's own James Longstreet; R. H. Anderson led the division itself while Longstreet "
                   "commanded the right wing.",
                   "Jenkins led R. H. Anderson's brigade. The St. Paul's Foot Rifles were attached to the Zouave battalion."],
            missing=[("Donaldsonville Artillery and Brown's Howitzers", "The division's own batteries; a brigade takes only one")],
            general="ce-cmd-longstreet"),
        east_cs_force(
            "seven-pines-dh-hill", "D. H. Hill's Division", f"Longstreet's right wing, {JOHNSTON}", "Maj-Gen Daniel H. Hill",
            "Waited for hours for the signal that never came, then attacked on its own in the early afternoon. Rodes's and "
            "Garland's brigades stormed Casey's redoubt through the abatis, at heavy cost, and drove the Federals back "
            "through Seven Pines.",
            [("Rodes's Brigade", "Brig-Gen Robert E. Rodes",
              ["5th Alabama", "6th Alabama", "12th Alabama", "12th Mississippi", "4th Virginia Heavy Artillery (as infantry)"], "Carter's Battery"),
             ("Featherston's Brigade", "Col George B. Anderson", ["27th Georgia", "28th Georgia", "4th North Carolina", "49th Virginia"], "Hardaway's Alabama Battery"),
             ("Garland's Brigade", "Brig-Gen Samuel Garland Jr",
              ["5th North Carolina", "23rd North Carolina", "24th Virginia", "38th Virginia", "2nd Florida", "2nd Mississippi Battalion"], "Bondurant's Battery"),
             ("Rains's Brigade", "Brig-Gen Gabriel J. Rains", ["13th Alabama", "26th Alabama", "6th Georgia", "23rd Georgia"], "Rhett's South Carolina Battery")],
            notes=["Featherston was ill, and G. B. Anderson led his brigade."],
            missing=[("Wise's Brigade", "Posted south of the James; not engaged")]),
        east_cs_force(
            "seven-pines-huger", "Huger's Division", f"Longstreet's right wing, {JOHNSTON}", "Maj-Gen Benjamin Huger",
            "Held up for hours by Longstreet's column on its road, it was hardly engaged on the 31st. On 1 June Mahone's "
            "and Armistead's brigades attacked Richardson along the railroad and were thrown back.",
            [("Mahone's Brigade", "Brig-Gen William Mahone", ["3rd Alabama", "12th Virginia", "41st Virginia"], None),
             ("Blanchard's Brigade", "Brig-Gen Albert G. Blanchard", ["3rd Georgia", "4th Georgia", "22nd Georgia", "1st Louisiana"], "Huger's Battery"),
             ("Armistead's Brigade", "Brig-Gen Lewis A. Armistead", ["9th Virginia", "14th Virginia", "53rd Virginia", "5th Virginia Battalion"], "Turner's Battery")]),
        east_cs_force(
            "seven-pines-whiting", "Whiting's Division", f"G. W. Smith's left wing, {JOHNSTON}", "Brig-Gen William H. C. Whiting",
            "Smith's own division, led by Whiting. Late in the afternoon of the 31st it attacked towards Fair Oaks station "
            "and ran into Sedgwick's fresh division and Kirby's guns; Hatton was killed, Pettigrew wounded and captured, "
            "and Johnston, riding forward, was struck down.",
            [bde("ce-texas-brigade", "Hood's Texas Brigade", "Brig-Gen John B. Hood",
                 [u("ce-texas-brigade-sb", "18th Georgia"), u("ce-texas-brigade-rm", "1st Texas"),
                  u("ce-texas-brigade-rm", "4th Texas"), u("ce-texas-brigade-rm", "5th Texas")]),
             ("Hampton's Brigade", "Brig-Gen Wade Hampton", ["14th Georgia", "19th Georgia", "16th North Carolina", "Hampton's Legion (infantry)"],
              "Madison Light Artillery (Moody)"),
             ("Whiting's Brigade", "Col Evander M. Law", ["4th Alabama", "2nd Mississippi", "11th Mississippi", "6th North Carolina"], "Balthis's Battery"),
             ("Pettigrew's Brigade", "Brig-Gen J. Johnston Pettigrew", ["2nd Arkansas Battalion", "35th Georgia", "22nd North Carolina", "47th Virginia"],
              "Andrews's Maryland Battery"),
             ("Hatton's Brigade", "Brig-Gen Robert H. Hatton", ["1st Tennessee", "7th Tennessee", "14th Tennessee"], "Braxton's Battery")],
            notes=["Hood's brigade is the list's Texas Brigade; the 18th Georgia, which served in it, is one of its "
                   "Smoothbore regiments. It was little engaged at Seven Pines."],
            missing=[("A. P. Hill's and Magruder's commands", "North of the Chickahominy and in reserve; not engaged")]),
    ],
}

# Generals the book names, at their own ratings: the variant label for a brigade commander, by force
NAMED = {
    "fort-donelson-floyd": {"Lt-Col Nathan Bedford Forrest": "Nathan Bedford Forrest (Staff rating 9)"},
    "shiloh-cavalry": {"Col Nathan Bedford Forrest": "Nathan Bedford Forrest (Staff rating 9)"},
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
    "pea-ridge-sigel": {"Col Frederick Schaefer": 6},
    "pea-ridge-davis": {"Col Thomas Pattison": 6},
    "pea-ridge-carr": {"Col William Vandever": 6},
    "pea-ridge-mcculloch": {"Brig-Gen James M. McIntosh": 6},
    "pea-ridge-pike": {None: 6},
    "pea-ridge-price": {"Col John B. Clark Jr": 6},
    "kernstown-shields": {"Col Jeremiah C. Sullivan": 7},
    "first-winchester-banks": {None: 7},
    "seven-pines-casey": {None: 7}, "seven-pines-couch": {"Brig-Gen Charles Devens": 7},
    "seven-pines-kearny": {"Col J. H. Hobart Ward": 7}, "seven-pines-hooker": {"Brig-Gen Francis E. Patterson": 7},
    "seven-pines-sedgwick": {"Brig-Gen William W. Burns": 7}, "seven-pines-richardson": {"Brig-Gen William H. French": 7},
    **{f: {who: 6} for f, who in SHILOH_GREEN.items()},
    "mill-springs-thomas": {"Col Samuel P. Carter": 6},
    "mill-springs-crittenden": {"Brig-Gen William H. Carroll": 6},
}


BATTLES = (MILL_SPRINGS, FORT_DONELSON, PEA_RIDGE, KERNSTOWN, SHILOH, FIRST_WINCHESTER, SEVEN_PINES)

if __name__ == "__main__":
    for b in BATTLES:
        ratings.apply(b)
        commanders.apply(b)
        green(b, GREEN)
        named(b)
        if b["id"] in ART:
            b["art"] = ART[b["id"]]
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        print(f"{b['name']}: {len(b['forces'])} forces")
