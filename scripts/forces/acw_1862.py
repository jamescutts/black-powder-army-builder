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
        if isinstance(spec, dict):
            out.append(spec)
        elif spec[0] == "cavalry":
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

# ================================================================ Cross Keys and Port Republic, 8–9 June 1862

CROSS_KEYS_PORT_REPUBLIC = {
    "id": "cross-keys-port-republic", "name": "Cross Keys and Port Republic", "date": "8–9 June 1862", "campaign": ACW,
    "summary": "With Frémont following him up the Valley and Shields's division coming up the far side of the South Fork of "
               "the Shenandoah, Jackson stood at Port Republic, where the two Federal columns could meet only by the "
               "town's bridge. On the 8th Ewell held Frémont at Cross Keys, Trimble's volley shattering Stahel's "
               "brigade; on the 9th Jackson turned on Shields's two leading brigades at Port Republic. His first attacks "
               "were thrown back until Taylor's Louisianans took the Federal guns on the Coaling, and Tyler's men "
               "retreated. Jackson burned the bridge behind him and slipped away to join Lee before Richmond, ending his "
               "Valley campaign.",
    "sources": [wiki("Battle_of_Cross_Keys_order_of_battle:_Union", "Battle of Cross Keys order of battle: Union"),
                wiki("Battle_of_Cross_Keys_order_of_battle:_Confederate", "Battle of Cross Keys order of battle: Confederate"),
                wiki("Battle_of_Port_Republic_order_of_battle:_Union", "Battle of Port Republic order of battle: Union"),
                wiki("Battle_of_Port_Republic_order_of_battle:_Confederate", "Battle of Port Republic order of battle: Confederate"),
                wiki("Battle_of_Cross_Keys", "Battle of Cross Keys"), wiki("Battle_of_Port_Republic", "Battle of Port Republic")],
    "forces": [
        east_us_force(
            "cross-keys-port-republic-blenker", "Blenker's Division", "Frémont's Mountain Department, at Cross Keys",
            "Brig-Gen Louis Blenker",
            "Frémont's largest division, mostly German regiments. At Cross Keys Stahel's brigade advanced across the open "
            "fields on the Federal left and walked into a single close-range volley from Trimble's hidden line, which "
            "broke it; the rest of the division did little more.",
            [("Stahel's 1st Brigade", "Brig-Gen Julius Stahel", ["8th New York", "39th New York", "41st New York", "45th New York", "27th Pennsylvania"]),
             ("Koltes's 2nd Brigade", "Col John A. Koltes", ["29th New York", "68th New York", "73rd Pennsylvania"]),
             ("Bohlen's 3rd Brigade", "Brig-Gen Henry Bohlen", ["54th New York", "58th New York", "74th Pennsylvania", "75th Pennsylvania"])],
            ["2nd New York Battery (Schirmer)", "13th New York Battery (Dieckmann)", "Battery I, 1st New York Light Artillery (Wiedrich)"],
            missing=[("Battery C, West Virginia Light Artillery, and a howitzer battery", "A brigade takes only one battery"),
                     ("4th New York Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
        east_us_force(
            "cross-keys-port-republic-fremont", "Frémont's Brigades", "Frémont's Mountain Department, at Cross Keys",
            "Maj-Gen John C. Frémont",
            "Frémont's other brigades held his centre and right at Cross Keys. Milroy's and Schenck's pushed forward on "
            "the right and made some headway against Elzey and Steuart, but were called back when Stahel's attack failed, "
            "and next day Frémont arrived at the river too late to cross.",
            [("Milroy's Brigade", "Brig-Gen Robert H. Milroy", ["2nd West Virginia", "3rd West Virginia", "5th West Virginia", "25th Ohio"]),
             ("Schenck's Brigade", "Brig-Gen Robert C. Schenck", ["32nd Ohio", "55th Ohio", "73rd Ohio", "75th Ohio", "82nd Ohio"]),
             ("Cluseret's Brigade", "Col Gustave P. Cluseret", ["8th West Virginia", "60th Ohio", "13th Pennsylvania Reserves (Bucktails, battalion)"]),
             bde("ue-cavalry-brigade", "Frémont's Cavalry", None,
                 [u("ue-cav-rc-s2", "6th Ohio Cavalry"), u("ue-cav-sbc-s2", "3rd West Virginia Cavalry"),
                  u("ue-cav-rc-s2", "1st Connecticut Cavalry Battalion")]),
             bde("ue-cavalry-brigade", "Bayard's Brigade", "Brig-Gen George D. Bayard",
                 [u("ue-cav-rc-s2", "1st New Jersey Cavalry"), u("ue-cav-rc-s2", "1st Pennsylvania Cavalry"),
                  u("ue-art-3in6", "2nd Maine Battery", options=["horse-artillery"])])],
            ["Battery G, West Virginia Light Artillery (Ewing)", "Battery K, 1st Ohio Light Artillery (De Beck)"],
            notes=["Frémont commanded the army himself; his brigades outside Blenker's division are a force under him.",
                   "The attached cavalry regiments were unbrigaded; they're put together here. Bayard's brigade, lent from "
                   "Shields's division, had the Pennsylvania Bucktails with it, which are with Cluseret's brigade here, "
                   "and its battery serves as horse artillery."],
            missing=[("Battery I, 1st Ohio, 12th Ohio Battery and Rigby's Indiana Battery", "A brigade takes only one battery"),
                     ("1st West Virginia Cavalry detachment", "Too few for a regiment")]),
        east_us_force(
            "cross-keys-port-republic-tyler", "Tyler's Command", "The advance of Shields's division, at Port Republic",
            "Brig-Gen Erastus B. Tyler",
            "Shields's two leading brigades, some three thousand men, held a line from the river to the Coaling, a "
            "charcoal-burners' clearing on the hillside where their guns were massed. They threw back the Stonewall "
            "Brigade's first attacks, but lost the Coaling to Taylor's Louisianans and fell back down the valley.",
            [("Tyler's 3rd Brigade", "Brig-Gen Erastus B. Tyler", ["7th Indiana", "7th Ohio", "29th Ohio", "110th Pennsylvania", "1st West Virginia"]),
             ("Carroll's 4th Brigade", "Col Samuel S. Carroll", ["5th Ohio", "66th Ohio", "84th Pennsylvania"])],
            ["Battery E, 4th US Artillery (Clark)", "Battery H, 1st Ohio Light Artillery (Huntington)"],
            notes=["Shields wasn't present; Tyler commanded the two brigades that fought."],
            missing=[("Battery L, 1st Ohio Light Artillery (Robinson)", "A brigade takes only one battery"),
                     ("1st West Virginia Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
        east_cs_force(
            "cross-keys-port-republic-ewell", "Ewell's Division", "Jackson's Army of the Valley", "Maj-Gen Richard S. Ewell",
            "Fought both battles. At Cross Keys Ewell held a ridge behind Mill Creek with Trimble, Elzey and Steuart, "
            "Trimble wrecking Stahel's attack and then counter-attacking. Next morning it marched to Port Republic, where "
            "Taylor's Louisiana brigade went through the woods to storm the Coaling and decide the battle.",
            [("Steuart's 2nd Brigade", "Brig-Gen George H. Steuart",
              [u("ce-inf-sb-s3", "1st Maryland"), "44th Virginia", "52nd Virginia", "58th Virginia"], "Brockenbrough's Battery"),
             ("Elzey's 4th Brigade", "Brig-Gen Arnold Elzey", ["12th Georgia", "13th Virginia", "25th Virginia", "31st Virginia"], "Lusk's Battery"),
             ("Trimble's 7th Brigade", "Brig-Gen Isaac R. Trimble", ["15th Alabama", "21st Georgia", "16th Mississippi", "21st North Carolina"],
              "Courtney's Battery"),
             ("Taylor's 8th Brigade", "Brig-Gen Richard Taylor",
              ["6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana", "1st Louisiana Special Battalion (Wheat's Tigers)"], "Raine's Battery"),
             bde("ce-cavalry-brigade", "Munford's Cavalry", "Col Thomas T. Munford",
                 [u("ce-cav-rc-s2", "2nd Virginia Cavalry"), u("ce-cav-sp-s2", "6th Virginia Cavalry"),
                  u("ce-art-6pdr", "Chew's Battery", options=["horse-artillery"])])],
            notes=["Steuart and Elzey were both wounded at Cross Keys; Scott and Walker took over their brigades for Port "
                   "Republic. The 1st Maryland is at Stamina 3.",
                   "The list allows one Shotguns and Pistols regiment: Flournoy's 6th Virginia."],
            missing=[("Rice's Battery", "A brigade takes only one battery")]),
        acw_force(
            "cross-keys-port-republic-jackson", CE, "Jackson's Division", "Jackson's Army of the Valley", CS,
            "Jackson's own brigades crossed the river at dawn on the 9th to attack Shields's advance. Winder's Stonewall "
            "Brigade went straight at the Federal line and was thrown back by the guns on the Coaling until Ewell's "
            "brigades came up; Taliaferro's had held the bridge at Cross Keys the day before.",
            [stonewall("Brig-Gen Charles S. Winder", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                       "Rockbridge Artillery (Poague)"),
             foot_cavalry("Campbell's 2nd Brigade", "Col John M. Patton", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             foot_cavalry("Taliaferro's 3rd Brigade", "Brig-Gen William B. Taliaferro", ["10th Virginia", "23rd Virginia"], ["37th Virginia"])],
            "Maj-Gen Thomas J. Jackson",
            notes=["Jackson is the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9.",
                   "Campbell's and Taliaferro's Virginians are the list's Jackson's Foot Cavalry, as at First Winchester; Patton "
                   "led Campbell's brigade."],
            period="1862", general="ce-cmd-jackson",
            missing=[("Wooding's and Carpenter's batteries", "The Foot Cavalry brigades take no batteries")]),
    ],
}

# ================================================================ Gaines' Mill, 27 June 1862

LEE = "Lee's Army of Northern Virginia"

GAINES_MILL = {
    "id": "gaines-mill", "name": "Gaines' Mill", "date": "27 June 1862", "campaign": ACW,
    "summary": "The third of the Seven Days. After Mechanicsville, Porter's V Corps fell back to a strong line behind "
               "Boatswain's Swamp, the last Federal force north of the Chickahominy. Lee threw in A. P. Hill's division "
               "in the early afternoon, then Longstreet's, while Jackson's command lost its way and came up late; the "
               "Federal line held for hours. At dusk Lee sent in every division at once, the largest Confederate attack "
               "of the war, and Hood's Texans broke the centre. Porter's corps escaped across the river in the night, "
               "and McClellan gave up the advance on Richmond to retreat to the James.",
    "sources": [wiki("Seven_Days_Battles_order_of_battle:_Union", "Seven Days Battles order of battle: Union"),
                wiki("Seven_Days_Battles_order_of_battle:_Confederate", "Seven Days Battles order of battle: Confederate"),
                wiki("Battle_of_Gaines'_Mill", "Battle of Gaines' Mill")],
    "forces": [
        east_us_force(
            "gaines-mill-morell", "Morell's 1st Division", f"Porter's V Corps, {MCCLELLAN}", "Brig-Gen George W. Morell",
            "Held the left and centre of Porter's line along Boatswain's Swamp, under attack all afternoon; Martindale's "
            "and Butterfield's brigades broke at last when Hood's Texans came through at dusk.",
            [("Martindale's 1st Brigade", "Brig-Gen John H. Martindale",
              ["2nd Maine", "18th Massachusetts", "22nd Massachusetts", "1st Michigan", "13th New York", "25th New York"]),
             ("Griffin's 2nd Brigade", "Brig-Gen Charles Griffin", ["9th Massachusetts", "4th Michigan", "14th New York", "62nd Pennsylvania"]),
             ("Butterfield's 3rd Brigade", "Brig-Gen Daniel Butterfield",
              ["12th New York", "44th New York", "16th Michigan", "83rd Pennsylvania",
               u("ue-inf-bl-s3", "1st US Sharpshooters (Berdan)", options=["sharpshooter"])])],
            ["3rd Massachusetts Battery", "5th Massachusetts Battery", "Battery C, 1st Rhode Island Light Artillery"],
            notes=["Berdan's Sharpshooters, attached to the division, are with Butterfield here: Breech-loading Rifle "
                   "Infantry, as Sharps rifles, and Sharpshooters, as the 1862 list allows."],
            missing=[("Battery D, 5th US Artillery", "A brigade takes only one battery"),
                     ("17th New York", "Detached with Stoneman")]),
        east_us_force(
            "gaines-mill-sykes", "Sykes's 2nd Division", f"Porter's V Corps, {MCCLELLAN}", "Brig-Gen George Sykes",
            "The Regulars held the Federal right against D. H. Hill's and Ewell's attacks; when the line broke they fell "
            "back in good order, covering the retreat to the bridges.",
            [bde("ue-union-regulars", "Buchanan's 1st Brigade", "Lt-Col Robert C. Buchanan",
                 [u("ue-union-regulars-inf", r) for r in ["3rd US Infantry", "4th US Infantry", "12th US Infantry", "14th US Infantry"]]),
             ("Chapman's 2nd Brigade", "Lt-Col William Chapman",
              [u("ue-inf-rm-s3", r) for r in ["2nd US Infantry", "6th US Infantry", "10th US Infantry", "11th US Infantry", "17th US Infantry"]]),
             ("Warren's 3rd Brigade", "Col Gouverneur K. Warren", ["5th New York (Duryée's Zouaves)", "10th New York"])],
            [None, "Batteries L and M, 3rd US Artillery", "Battery I, 5th US Artillery"],
            notes=["Buchanan's brigade is the list's Union Regulars, which it allows once; Chapman's Regulars are Rifled "
                   "Musket Infantry at Stamina 3."]),
        east_us_force(
            "gaines-mill-mccall", "McCall's 3rd Division", f"Porter's V Corps, {MCCLELLAN}", "Brig-Gen George A. McCall",
            "The Pennsylvania Reserves, who had held Beaver Dam Creek at Mechanicsville the day before, were in Porter's "
            "second line and were fed forward regiment by regiment wherever the front gave way.",
            [("Reynolds's 1st Brigade", "Brig-Gen John F. Reynolds",
              ["1st Pennsylvania Reserves", "2nd Pennsylvania Reserves", "5th Pennsylvania Reserves", "8th Pennsylvania Reserves",
               "13th Pennsylvania Reserves (Bucktails)"]),
             ("Meade's 2nd Brigade", "Brig-Gen George G. Meade",
              ["3rd Pennsylvania Reserves", "4th Pennsylvania Reserves", "7th Pennsylvania Reserves", "11th Pennsylvania Reserves"]),
             ("Seymour's 3rd Brigade", "Brig-Gen Truman Seymour",
              ["9th Pennsylvania Reserves", "10th Pennsylvania Reserves", "12th Pennsylvania Reserves"])],
            ["Battery A, 1st Pennsylvania Light Artillery", "Battery B, 1st Pennsylvania Light Artillery", "Battery G, 1st Pennsylvania Light Artillery"],
            missing=[("Battery C, 5th US Artillery", "A brigade takes only one battery"),
                     ("4th Pennsylvania and 8th Illinois Cavalry", "With the division, but not in the battle"),
                     ("6th Pennsylvania Reserves", "Detached with Casey's command at White House Landing")]),
        east_us_force(
            "gaines-mill-slocum", "Slocum's 1st Division", f"Franklin's VI Corps, {MCCLELLAN}", "Brig-Gen Henry W. Slocum",
            "Sent across the Chickahominy in the afternoon to reinforce Porter, its brigades were split up along the line "
            "to plug gaps, the New Jersey brigade in the centre.",
            [("Taylor's 1st New Jersey Brigade", "Brig-Gen George W. Taylor", ["1st New Jersey", "2nd New Jersey", "3rd New Jersey", "4th New Jersey"]),
             ("Bartlett's 2nd Brigade", "Col Joseph J. Bartlett", ["5th Maine", "16th New York", "27th New York", "96th Pennsylvania"]),
             ("Newton's 3rd Brigade", "Brig-Gen John Newton", ["18th New York", "31st New York", "32nd New York", "95th Pennsylvania"])],
            ["Battery A, 1st New Jersey Light Artillery", "1st Massachusetts Battery", "Battery D, 2nd US Artillery"]),
        east_us_force(
            "gaines-mill-sumner", "French's and Meagher's Brigades", f"Richardson's division, Sumner's II Corps, {MCCLELLAN}",
            "Brig-Gen William H. French",
            "Sent over the river at dusk as Porter's line broke, the two brigades came up cheering and formed across the "
            "line of retreat, steadying the beaten regiments and stopping the Confederate pursuit.",
            [bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-rm", "29th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York")]),
             ("French's 3rd Brigade", "Brig-Gen William H. French",
              ["2nd Delaware", "52nd New York", "57th New York", "64th New York", "66th New York", "53rd Pennsylvania"])],
            [None, "Battery B, 1st New York Light Artillery"],
            notes=["The two brigades crossed together under French; the 29th Massachusetts is the Irish Brigade's one "
                   "Rifled regiment."]),
        acw_force(
            "gaines-mill-cooke", UE, "Cooke's Cavalry", f"Cavalry Reserve, {MCCLELLAN}", US,
            "In the last light Cooke sent the 5th US Cavalry charging into the Confederates coming over the plateau to "
            "save the guns; the charge was shot to pieces and the fleeing horsemen threw the batteries into confusion.",
            [bde("ue-cavalry-brigade", "Cooke's Brigade", "Brig-Gen Philip St. George Cooke",
                 [u("ue-cav-rc-s2", "5th US Cavalry"), u("ue-cav-sbc-s2", "1st US Cavalry (four companies)"),
                  u("ue-cav-rc-s2", "6th Pennsylvania Cavalry (Rush's Lancers)", options=["lances"])])],
            None,
            notes=["Cooke led the cavalry with Porter himself; it's a force of one brigade, its Commanding General unnamed.",
                   "Rush's 6th Pennsylvania carried lances, which the 1862 list allows once."],
            period="1862"),
        east_cs_force(
            "gaines-mill-ap-hill", "A. P. Hill's Light Division", LEE, "Maj-Gen Ambrose P. Hill",
            "Opened the battle in the early afternoon, attacking across Boatswain's Swamp alone for two hours. Brigade "
            "after brigade went in and was thrown back, Gregg's South Carolinians losing heavily, until it was fought out.",
            [("Field's Brigade", "Brig-Gen Charles W. Field", ["40th Virginia", "47th Virginia", "55th Virginia", "60th Virginia"], "Pegram's Battery"),
             ("Gregg's Brigade", "Brig-Gen Maxcy Gregg",
              ["1st South Carolina", "1st South Carolina Rifles", "12th South Carolina", "13th South Carolina", "14th South Carolina"], "McIntosh's Battery"),
             ("J. R. Anderson's Brigade", "Brig-Gen Joseph R. Anderson", ["14th Georgia", "35th Georgia", "45th Georgia", "49th Georgia", "3rd Louisiana Battalion"],
              "Andrews's Maryland Battery"),
             ("Branch's Brigade", "Brig-Gen Lawrence O'B. Branch", ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"],
              "Johnson's Battery"),
             ("Archer's Brigade", "Brig-Gen James J. Archer", ["5th Alabama Battalion", "19th Georgia", "1st Tennessee", "7th Tennessee", "14th Tennessee"],
              "Braxton's Battery"),
             ("Pender's Brigade", "Brig-Gen William D. Pender",
              ["2nd Arkansas Battalion", "16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina", "22nd Virginia Battalion"],
              "Crenshaw's Battery")],
            missing=[("Bachman's South Carolina Battery", "A brigade takes only one battery")]),
        east_cs_force(
            "gaines-mill-longstreet", "Longstreet's Division", LEE, "Maj-Gen James Longstreet",
            "On the Confederate right, it made a feint and then a real attack beside Hill in the late afternoon, and joined "
            "the great assault at dusk, when Pickett's and Wilcox's brigades went over the Federal left.",
            [("Kemper's Brigade", "Brig-Gen James L. Kemper", ["1st Virginia", "7th Virginia", "11th Virginia", "17th Virginia", "24th Virginia"], "Rogers's Battery"),
             ("R. H. Anderson's Brigade", "Col Micah Jenkins",
              ["2nd South Carolina Rifles", "4th South Carolina Battalion", "5th South Carolina", "6th South Carolina", "Palmetto Sharpshooters"], None),
             ("Pickett's Brigade", "Brig-Gen George E. Pickett", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia", "56th Virginia"], None),
             ("Wilcox's Brigade", "Brig-Gen Cadmus M. Wilcox", ["8th Alabama", "9th Alabama", "10th Alabama", "11th Alabama"], "Anderson's Thomas Artillery"),
             ("Pryor's Brigade", "Brig-Gen Roger A. Pryor", ["14th Alabama", "2nd Florida", "14th Louisiana", "1st Louisiana Zouave Battalion", "3rd Virginia"],
              "Donaldsonville Artillery"),
             ("Featherston's Brigade", "Brig-Gen Winfield S. Featherston", ["12th Mississippi", "19th Mississippi", "2nd Mississippi Battalion"],
              "3rd Richmond Howitzers (Smith)")],
            notes=["Longstreet is the list's own James Longstreet."],
            missing=[("Washington Artillery Battalion", "The division's own artillery; a brigade takes only one battery")],
            general="ce-cmd-longstreet"),
        acw_force(
            "gaines-mill-jackson", CE, "Jackson's Division", f"Jackson's command, {LEE}", CS,
            "Jackson's own division took a wrong road and reached the field only late in the afternoon, then was fed in "
            "piecemeal to help Ewell and D. H. Hill; Lawton's big Georgia brigade joined the final assault.",
            [stonewall("Brig-Gen Charles S. Winder", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                       "Rockbridge Artillery (Poague)"),
             foot_cavalry("Jones's 2nd Brigade", "Lt-Col Richard H. Cunningham", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             foot_cavalry("Fulkerson's 3rd Brigade", "Col Samuel V. Fulkerson", ["10th Virginia", "23rd Virginia"], ["37th Virginia"]),
             ce_bde("Lawton's 4th Brigade", "Brig-Gen Alexander R. Lawton",
                    [u("ce-inf-sb-s3", "13th Georgia"), "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"])],
            "Maj-Gen Thomas J. Jackson",
            notes=["Jackson is the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9.",
                   "The Valley Virginians are the list's Jackson's Foot Cavalry; Lawton's brigade, newly joined from Georgia, "
                   "is an ordinary one, its 13th Georgia at Stamina 3.", EAST_ARMS_CS],
            period="1862", general="ce-cmd-jackson",
            missing=[("Carpenter's, Caskie's and Wooding's batteries", "The Foot Cavalry brigades take no batteries")]),
        east_cs_force(
            "gaines-mill-ewell", "Ewell's Division", f"Jackson's command, {LEE}", "Maj-Gen Richard S. Ewell",
            "First of Jackson's command to arrive, it went in on Hill's left against Sykes's Regulars. Taylor's "
            "Louisianans lost Seymour and Wheat, and the attack stalled until Jackson's other divisions came up.",
            [("Elzey's 4th Brigade", "Brig-Gen Arnold Elzey", ["12th Georgia", "13th Virginia", "25th Virginia", "31st Virginia"], None),
             ("Scott's Virginians and the Maryland Line", "Col Bradley T. Johnson",
              [u("ce-inf-sb-s3", "1st Maryland"), "44th Virginia", "52nd Virginia", "58th Virginia"], "Brockenbrough's Baltimore Battery"),
             ("Trimble's 7th Brigade", "Brig-Gen Isaac R. Trimble",
              ["15th Alabama", "21st Georgia", "16th Mississippi", "21st North Carolina", "1st North Carolina Sharpshooters Battalion"], "Courtney's Battery"),
             ("Taylor's 8th Brigade", "Col Isaac G. Seymour",
              ["6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana", "1st Louisiana Special Battalion (Wheat's Tigers)"], "Carrington's Battery")],
            notes=["Elzey's brigade had taken in Scott's three Virginia regiments; they're a brigade of their own here with "
                   "the 1st Maryland, under Johnson. Taylor was ill, and Seymour, killed in the attack, led his brigade."],
            missing=[("2nd Virginia Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
        east_cs_force(
            "gaines-mill-whiting", "Whiting's Division", f"Jackson's command, {LEE}", "Brig-Gen William H. C. Whiting",
            "Came up at dusk for Lee's general assault. Hood led his 4th Texas on foot down the slope, across the swamp and "
            "up the far side without firing until they were on the Federal line, which broke; Law's brigade went through "
            "beside it.",
            [bde("ce-texas-brigade", "Hood's Texas Brigade", "Brig-Gen John B. Hood",
                 [u("ce-texas-brigade-sb", "18th Georgia"), u("ce-texas-brigade-rm", "1st Texas"), u("ce-texas-brigade-rm", "4th Texas"),
                  u("ce-texas-brigade-rm", "5th Texas"), u("ce-texas-brigade-sb", "Hampton's Legion (infantry)")]),
             ("Law's Brigade", "Col Evander M. Law", ["4th Alabama", "2nd Mississippi", "11th Mississippi", "6th North Carolina"], "Balthis's Battery")],
            notes=["Hood's brigade is the list's Texas Brigade; the 18th Georgia and Hampton's Legion are its two Smoothbore regiments."],
            missing=[("Reilly's Rowan Artillery", "The Texas Brigade takes no battery")]),
        east_cs_force(
            "gaines-mill-dh-hill", "D. H. Hill's Division", f"Jackson's command, {LEE}", "Maj-Gen Daniel H. Hill",
            "On the far left of the Confederate line, it attacked Sykes's Regulars round the McGehee house in the great "
            "assault, Garland's and Anderson's brigades turning the Federal flank as the centre gave way.",
            [("Rodes's Brigade", "Brig-Gen Robert E. Rodes", ["3rd Alabama", "5th Alabama", "6th Alabama", "12th Alabama", "26th Alabama"], "Carter's Battery"),
             ("G. B. Anderson's Brigade", "Brig-Gen George B. Anderson", ["2nd North Carolina", "4th North Carolina", "14th North Carolina", "30th North Carolina"],
              "Hardaway's Alabama Battery"),
             ("Garland's Brigade", "Brig-Gen Samuel Garland Jr",
              ["5th North Carolina", "12th North Carolina", "13th North Carolina", "20th North Carolina", "23rd North Carolina"], "Bondurant's Battery"),
             ("Colquitt's Brigade", "Col Alfred H. Colquitt", ["13th Alabama", "6th Georgia", "23rd Georgia", "27th Georgia", "28th Georgia"], "Nelson's Battery"),
             ("Ripley's Brigade", "Brig-Gen Roswell S. Ripley", ["44th Georgia", "48th Georgia", "1st North Carolina", "3rd North Carolina"],
              "Rhett's South Carolina Battery")],
            missing=[("Jones's battalion: Clark's and Peyton's batteries", "A brigade takes only one battery")]),
    ],
}

# ================================================================ Malvern Hill, 1 July 1862


def again(battle, key, new_key, summary, **changes):
    """A force that fought an earlier battle of the campaign, as it stood again here"""
    import copy
    f = copy.deepcopy(next(f for f in battle["forces"] if f["id"] == f"{battle['id']}-{key}"))
    f["id"] = new_key
    f["summary"] = summary
    f.update(changes)
    return f


def artillery(name, commander, batteries, horse=False):
    kinds = ["ue-art-3in6", "ue-art-12pdr6-37"]
    return bde("ue-artillery-brigade", name, commander,
               [u(kinds[i % 2], b, **({"options": ["horse-artillery"]} if horse else {})) for i, b in enumerate(batteries)])


MALVERN_HILL = {
    "id": "malvern-hill", "name": "Malvern Hill", "date": "1 July 1862", "campaign": ACW,
    "summary": "The last of the Seven Days. McClellan's retreating army turned at bay on Malvern Hill, an open plateau above "
               "the James with its flanks covered by creeks and swamps, and Hunt massed some 250 guns along its crest, "
               "with the gunboats firing from the river. Lee's plan to silence them with a grand battery failed when only "
               "a few Confederate batteries got into action and were smashed. A mistaken report of a Federal withdrawal "
               "then set off a series of unsupported attacks by Armistead, Magruder and D. H. Hill up the bare slope, cut "
               "down by canister. \"It was not war,\" D. H. Hill said, \"it was murder.\" McClellan still withdrew to "
               "Harrison's Landing, and Richmond was saved.",
    "sources": [wiki("Seven_Days_Battles_order_of_battle:_Union", "Seven Days Battles order of battle: Union"),
                wiki("Seven_Days_Battles_order_of_battle:_Confederate", "Seven Days Battles order of battle: Confederate"),
                wiki("Battle_of_Malvern_Hill", "Battle of Malvern Hill")],
    "forces": [
        again(GAINES_MILL, "morell", "malvern-hill-morell",
              "Held the western face of Malvern Hill by the Crew house, the point Lee's attacks came against. Griffin's and "
              "Martindale's brigades lay behind the crest while the guns fired over them, rising to meet each Confederate "
              "wave that got close; Cass of the 9th Massachusetts and Woodbury of the 4th Michigan were killed."),
        again(GAINES_MILL, "sykes", "malvern-hill-sykes",
              "The Regulars held the left of Porter's line above the River Road, supporting the batteries that broke the "
              "Confederate attacks across the West farm."),
        east_us_force(
            "malvern-hill-couch", "Couch's 1st Division", f"Keyes's IV Corps, {MCCLELLAN}", "Brig-Gen Darius N. Couch",
            "Held the centre of the Federal line beside Morell, facing D. H. Hill's attack across the open fields at dusk; "
            "its regiments lay down until the Confederates were close and then rose to fire into them.",
            [("Howe's 1st Brigade", "Brig-Gen Albion P. Howe", ["55th New York", "62nd New York", "93rd Pennsylvania", "98th Pennsylvania", "102nd Pennsylvania"]),
             ("Abercrombie's 2nd Brigade", "Brig-Gen John J. Abercrombie", ["65th New York", "67th New York", "23rd Pennsylvania", "31st Pennsylvania", "61st Pennsylvania"]),
             ("Palmer's 3rd Brigade", "Brig-Gen Innis N. Palmer", ["7th Massachusetts", "10th Massachusetts", "36th New York", "2nd Rhode Island"])],
            ["Battery C, 1st Pennsylvania Light Artillery", "Battery D, 1st Pennsylvania Light Artillery"]),
        east_us_force(
            "malvern-hill-richardson", "Richardson's 1st Division", f"Sumner's II Corps, {MCCLELLAN}", "Brig-Gen Israel B. Richardson",
            "Sent forward in the evening to relieve Porter's worn regiments, Caldwell's and Meagher's brigades went in on "
            "the crest as the last Confederate attacks came on, the Irish Brigade charging to clear the slope.",
            [("Caldwell's 1st Brigade", "Brig-Gen John C. Caldwell", ["5th New Hampshire", "7th New York", "61st New York", "81st Pennsylvania"]),
             bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-rm", "29th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York")]),
             ("French's 3rd Brigade", "Brig-Gen William H. French",
              ["2nd Delaware", "52nd New York", "57th New York", "64th New York", "66th New York", "53rd Pennsylvania"])],
            ["Battery B, 1st New York Light Artillery", None, "Battery A, 4th US Artillery"],
            missing=[("Battery C, 4th US Artillery", "A brigade takes only one battery"),
                     ("6th New York Cavalry (four companies)", "Too few for a regiment")]),
        acw_force(
            "malvern-hill-hunt", UE, "Hunt's Artillery Reserve", MCCLELLAN, US,
            "The army's reserve artillery, which with the corps' batteries made the crest of Malvern Hill a wall of guns. "
            "Hunt placed them himself, wheel to wheel, and they wrecked the Confederate batteries one by one as they came "
            "into action, then cut down the infantry attacks with canister.",
            [artillery("Hays's Horse Artillery", "Lt-Col William Hays",
                       ["Battery A, 2nd US Artillery", "Batteries B and L, 2nd US Artillery", "Battery M, 2nd US Artillery",
                        "Batteries C and G, 3rd US Artillery"], horse=True),
             artillery("Getty's Brigade", "Lt-Col George W. Getty",
                       ["Batteries E and G, 1st US Artillery", "Battery K, 1st US Artillery", "Battery G, 4th US Artillery", "Battery A, 5th US Artillery"]),
             artillery("Arndt's 1st New York Battalion", "Maj Albert Arndt",
                       ["Battery A, 1st New York Battalion", "Battery B, 1st New York Battalion", "Battery C, 1st New York Battalion",
                        "Battery D, 1st New York Battalion"]),
             artillery("Petherbridge's and Carlisle's Batteries", "Capt J. Howard Carlisle",
                       ["Battery A, Maryland Light Artillery", "Battery B, Maryland Light Artillery", "Battery E, 2nd US Artillery",
                        "Batteries F and K, 3rd US Artillery"])],
            "Col Henry J. Hunt",
            notes=["Hunt commanded the reserve, and on the day placed the army's guns; it's a force of artillery brigades "
                   "under him. Hays's batteries are horse artillery. A force of guns alone is far over the list's share "
                   "of batteries, which shows as a historical departure.",
                   "The orders of battle don't give the guns; they're 3\" Rifle and 12 pdr batteries of six guns in turn. "
                   "Petherbridge's two Maryland batteries and Carlisle's are one brigade here."],
            period="1862",
            missing=[("Batteries K, 5th US, and the unattached New York batteries", "An artillery brigade takes four batteries at most"),
                     ("The siege train (1st Connecticut Heavy Artillery)", "Siege guns, which the list doesn't have")]),
        again(GAINES_MILL, "dh-hill", "malvern-hill-dh-hill",
              "Hill sent his five brigades up the slope at dusk, taking the shouting further down the line for the signal "
              "to attack. They went forward without support across half a mile of open ground into the massed guns, and "
              "were shot to pieces; G. B. Anderson was wounded, and Gordon led Rodes's brigade."),
        east_cs_force(
            "malvern-hill-magruder", "Magruder's Command", LEE, "Maj-Gen John B. Magruder",
            "Late onto the field after taking the wrong road, Magruder threw in his brigades piecemeal as they arrived, "
            "on Lee's order to press the attack: Wright's and Mahone's of Huger's division first, then Cobb's, "
            "Barksdale's, Toombs's and Anderson's, and McLaws's Semmes and Kershaw at nightfall, all broken in turn "
            "before the guns.",
            [("Cobb's Brigade", "Brig-Gen Howell Cobb", ["16th Georgia", "24th Georgia", "Cobb's Legion (infantry)", "2nd Louisiana", "15th North Carolina"],
              "Troup Artillery (Carlton)"),
             ("Griffith's Brigade", "Col William Barksdale", ["13th Mississippi", "17th Mississippi", "18th Mississippi", "21st Mississippi"],
              "1st Richmond Howitzers (McCarthy)"),
             ("Toombs's Brigade", "Brig-Gen Robert Toombs", ["2nd Georgia", "15th Georgia", "17th Georgia", "20th Georgia"], "Wise Artillery (Brown)"),
             ("G. T. Anderson's Brigade", "Col George T. Anderson", ["1st Georgia Regulars", "7th Georgia", "8th Georgia", "9th Georgia", "11th Georgia"],
              "Hart's Washington Artillery"),
             ("Semmes's Brigade", "Brig-Gen Paul J. Semmes",
              ["10th Georgia", "53rd Georgia", "5th Louisiana", "10th Louisiana", "15th Virginia", "32nd Virginia"], "Manly's Battery"),
             ("Kershaw's Brigade", "Brig-Gen Joseph B. Kershaw", ["2nd South Carolina", "3rd South Carolina", "7th South Carolina", "8th South Carolina"],
              "Alexandria Artillery (Kemper)")],
            notes=["Magruder commanded his own division and D. R. Jones's and McLaws's; their six brigades are one force "
                   "under him. Griffith was mortally wounded at Savage's Station, and Barksdale led his Mississippians."],
            missing=[("Magruder's and Jones's divisional batteries", "A brigade takes only one battery")]),
        east_cs_force(
            "malvern-hill-huger", "Huger's Division", LEE, "Maj-Gen Benjamin Huger",
            "Armistead's brigade, posted to watch the effect of the grand battery, pushed forward after Federal skirmishers, "
            "and its advance was taken for the signal for the general attack. Wright's and Mahone's brigades went in "
            "beside it with Magruder, and Ransom's at dusk; none got near the guns.",
            [("Mahone's Brigade", "Brig-Gen William Mahone", ["6th Virginia", "12th Virginia", "16th Virginia", "41st Virginia", "49th Virginia"],
              "Grimes's Battery"),
             ("Wright's Brigade", "Brig-Gen Ambrose R. Wright", ["44th Alabama", "3rd Georgia", "4th Georgia", "22nd Georgia", "1st Louisiana"],
              "Huger's Battery"),
             ("Armistead's Brigade", "Brig-Gen Lewis A. Armistead",
              ["9th Virginia", "14th Virginia", "38th Virginia", "53rd Virginia", "57th Virginia", "5th Virginia Battalion"], "Stribling's Battery"),
             ("Ransom's Brigade", "Brig-Gen Robert Ransom Jr",
              ["24th North Carolina", "25th North Carolina", "26th North Carolina", "35th North Carolina", "48th North Carolina", "49th North Carolina"], None)],
            notes=["Ransom's brigade, from the Department of North Carolina, was attached to Huger for the Seven Days."],
            missing=[("Moorman's, Ross's and Turner's batteries", "A brigade takes only one battery")]),
    ],
}

# ================================================================ Cedar Mountain, 9 August 1862

POPE = "Pope's Army of Virginia"
JACKSON_WING = f"Jackson's command, {LEE}"


def regulars_bn(name):
    return u("ue-inf-rm-s3", name)


def cs_artillery(name, commander, batteries, kinds=None):
    """A Confederate artillery battalion of 1862: 6 pdrs with two 3" Rifle batteries mixed in, unless given"""
    kinds = kinds or ["ce-art-6pdr", "ce-art-3in", "ce-art-6pdr", "ce-art-3in", "ce-art-6pdr", "ce-art-6pdr"]
    return bde("ce-artillery-brigade", name, commander, [u(kinds[i], b) for i, b in enumerate(batteries)])


CEDAR_MOUNTAIN = {
    "id": "cedar-mountain", "name": "Cedar Mountain", "date": "9 August 1862", "campaign": ACW,
    "summary": "Sent north to stop Pope's new Army of Virginia, Jackson ran into Banks's corps south of Culpeper on a "
               "blazing hot afternoon. After an artillery duel Banks attacked first: Crawford's brigade came out of the "
               "wheatfield and smashed into the Confederate left, routing Garnett's brigade, and Winder was killed by a "
               "shell. Jackson rode into the rout waving his sword still in its scabbard to rally his men, and A. P. "
               "Hill's division came up to counter-attack, driving Banks back two miles in the dusk until Ricketts's "
               "fresh division stopped the pursuit.",
    "sources": [wiki("Battle_of_Cedar_Mountain_order_of_battle:_Union", "Battle of Cedar Mountain order of battle: Union"),
                wiki("Battle_of_Cedar_Mountain_order_of_battle:_Confederate", "Battle of Cedar Mountain order of battle: Confederate"),
                wiki("Battle_of_Cedar_Mountain", "Battle of Cedar Mountain")],
    "forces": [
        east_us_force(
            "cedar-mountain-williams", "Williams's 1st Division", f"Banks's II Corps, {POPE}", "Brig-Gen Alpheus S. Williams",
            "Held Banks's right in the woods north of the Culpeper road. In the late afternoon Crawford's brigade charged "
            "across the wheatfield into the Confederate flank and broke it, but with no supports it was cut to pieces when "
            "Hill's brigades counter-attacked; Gordon's brigade came up too late to save it.",
            [("Crawford's 1st Brigade", "Brig-Gen Samuel W. Crawford", ["5th Connecticut", "10th Maine", "28th New York", "46th Pennsylvania"]),
             ("Gordon's 3rd Brigade", "Brig-Gen George H. Gordon", ["27th Indiana", "2nd Massachusetts", "3rd Wisconsin"])],
            ["Battery F, 4th US Artillery (Muhlenberg)", "Battery M, 1st New York Light Artillery (Cothran)"],
            notes=["The corps' artillery was massed under Best; a battery is attached to each brigade here."],
            missing=[("Collis's Zouaves d'Afrique", "A single company")]),
        east_us_force(
            "cedar-mountain-augur", "Augur's 2nd Division", f"Banks's II Corps, {POPE}", "Brig-Gen Christopher C. Augur",
            "Attacked on the Federal left across the open fields towards Cedar Mountain, Geary's Ohioans and Prince's "
            "brigade pressing Early's line hard until Hill's counter-attack drove them back. Augur and Geary were "
            "wounded and Prince captured.",
            [("Geary's 1st Brigade", "Brig-Gen John W. Geary", ["5th Ohio", "7th Ohio", "29th Ohio", "66th Ohio"]),
             ("Prince's 2nd Brigade", "Brig-Gen Henry Prince",
              ["3rd Maryland", "102nd New York", "109th Pennsylvania", "111th Pennsylvania", regulars_bn("8th and 12th US Infantry (battalion)")]),
             ("Greene's 3rd Brigade", "Brig-Gen George S. Greene", ["1st District of Columbia", "78th New York"])],
            ["4th Maine Battery (Robinson)", "Battery K, 1st New York Light Artillery (Crounse)", "Knap's Pennsylvania Battery"],
            notes=["The Regular battalion is Rifled Musket Infantry at Stamina 3."],
            missing=[("The corps' other batteries", "A brigade takes only one battery")]),
        east_us_force(
            "cedar-mountain-ricketts", "Ricketts's 2nd Division", f"McDowell's III Corps, {POPE}", "Brig-Gen James B. Ricketts",
            "Marched up from Culpeper as Banks's line broke, it formed across the road at dusk and its guns stopped the "
            "Confederate pursuit; Bayard's cavalry covered the retreat.",
            [("Duryée's 1st Brigade", "Brig-Gen Abram Duryée", ["97th New York", "104th New York", "105th New York", "107th Pennsylvania"]),
             ("Tower's 2nd Brigade", "Brig-Gen Zealous B. Tower", ["26th New York", "94th New York", "88th Pennsylvania", "90th Pennsylvania"]),
             ("Hartsuff's 3rd Brigade", "Brig-Gen George L. Hartsuff", ["12th Massachusetts", "13th Massachusetts", "83rd New York", "11th Pennsylvania"]),
             ("Carroll's 4th Brigade", "Col Samuel S. Carroll", ["7th Indiana", "84th Pennsylvania", "110th Pennsylvania", "1st West Virginia"]),
             bde("ue-cavalry-brigade", "Bayard's Cavalry Brigade", "Brig-Gen George D. Bayard",
                 [u("ue-cav-rc-s2", "1st Maine Cavalry"), u("ue-cav-rc-s2", "1st New Jersey Cavalry"),
                  u("ue-cav-rc-s2", "1st Pennsylvania Cavalry"), u("ue-cav-sbc-s2", "1st Rhode Island Cavalry")])],
            ["2nd Maine Battery (Hall)", "5th Maine Battery (Leppien)", "Battery F, 1st Pennsylvania Light Artillery", "Thompson's Pennsylvania Battery"],
            notes=["Ricketts's division was little engaged, arriving as the fighting ended. The list allows one Smoothbore "
                   "Carbine regiment, so the rest of Bayard's are Rifled Carbine Cavalry."]),
        acw_force(
            "cedar-mountain-winder", CE, "Winder's Division", JACKSON_WING, CS,
            "Jackson's old division held the Confederate left. Winder was killed by a shell early in the afternoon, and "
            "when Crawford's brigade burst out of the woods it routed Garnett's brigade and the Stonewall Brigade fell "
            "back, until Jackson himself rallied them and Hill's men arrived.",
            [stonewall("Col Charles A. Ronald", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                       "Rockbridge Artillery"),
             foot_cavalry("Garnett's 2nd Brigade", "Col Thomas S. Garnett", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             ce_bde("Taliaferro's 3rd Brigade", "Col Alexander G. Taliaferro",
                    [u("ce-inf-sb-s3", "47th Alabama"), "48th Alabama", "10th Virginia", "23rd Virginia", "37th Virginia"],
                    u("ce-art-6pdr", "Alleghany Artillery (Carpenter)")),
             bde("ce-cavalry-brigade", "Robertson's Cavalry", "Brig-Gen Beverly H. Robertson",
                 [u("ce-cav-rc-s2", "6th Virginia Cavalry"), u("ce-cav-rc-s3", "7th Virginia Cavalry"),
                  u("ce-cav-rc-s2", "12th Virginia Cavalry"), u("ce-cav-sp-s2", "17th Virginia Cavalry Battalion"),
                  u("ce-art-6pdr", "Chew's Battery", options=["horse-artillery"])])],
            "Brig-Gen Charles S. Winder",
            notes=[DIVISION, EAST_ARMS_CS, EAST_GUNS_CS,
                   "Garnett's Virginians are the list's Jackson's Foot Cavalry. Taliaferro's brigade, with its two new "
                   "Alabama regiments, is an ordinary one; the 47th Alabama is at Stamina 3.",
                   "Robertson's cavalry brigade, the old Ashby cavalry, is with Jackson's division here."],
            period="1862",
            missing=[("Lawton's 4th Brigade", "Guarding the trains; not engaged"),
                     ("Hampden Artillery", "A brigade takes only one battery"),
                     ("2nd and 4th Virginia Cavalry detachments", "Too few for regiments")]),
        east_cs_force(
            "cedar-mountain-ewell", "Ewell's Division", JACKSON_WING, "Maj-Gen Richard S. Ewell",
            "Held the Confederate right on the slopes of Cedar Mountain, its guns firing down on the Federal batteries. "
            "Early's brigade took the brunt of Augur's attack in the fields below and held it; Trimble's and Forno's "
            "came down the mountain to join the counter-attack.",
            [("Early's Brigade", "Brig-Gen Jubal A. Early",
              ["13th Virginia", "25th Virginia", "31st Virginia", "52nd Virginia", "58th Virginia", "12th Georgia"], "Courtney Artillery (Latimer)"),
             ("Hays's Brigade", "Col Henry Forno", ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "14th Louisiana"],
              "Louisiana Guard Battery (D'Aquin)"),
             ("Trimble's Brigade", "Brig-Gen Isaac R. Trimble", ["15th Alabama", "21st Georgia", "21st North Carolina"], "Dement's 1st Maryland Battery")],
            notes=["Hays was recovering from a wound, and Forno led his brigade."],
            missing=[("Brown's Chesapeake and the Bedford Artillery", "A brigade takes only one battery")]),
        east_cs_force(
            "cedar-mountain-ap-hill", "A. P. Hill's Light Division", JACKSON_WING, "Maj-Gen Ambrose P. Hill",
            "Came up from Orange as Jackson's left gave way. Branch's North Carolinians, then Archer's and Pender's "
            "brigades, struck Crawford's broken regiments and swept the Federals back across the wheatfield and down the "
            "Culpeper road into the night.",
            [("Branch's Brigade", "Brig-Gen Lawrence O'B. Branch", ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"],
              "Latham's Battery"),
             ("Archer's Brigade", "Brig-Gen James J. Archer", ["19th Georgia", "1st Tennessee", "7th Tennessee", "14th Tennessee", "5th Alabama Battalion"],
              "Pee Dee Artillery"),
             ("Thomas's Brigade", "Brig-Gen Edward L. Thomas", ["14th Georgia", "35th Georgia", "45th Georgia", "49th Georgia"], "Fredericksburg Artillery"),
             ("Gregg's Brigade", "Brig-Gen Maxcy Gregg",
              ["1st South Carolina", "1st South Carolina Rifles", "12th South Carolina", "13th South Carolina", "14th South Carolina"], "Letcher Artillery"),
             ("Starke's Brigade", "Brig-Gen William E. Starke", ["1st Louisiana", "2nd Louisiana", "9th Louisiana", "10th Louisiana", "15th Louisiana"], None),
             ("Field's Brigade", "Brig-Gen Charles W. Field", ["40th Virginia", "47th Virginia", "55th Virginia", "22nd Virginia Battalion"], "Middlesex Artillery"),
             ("Pender's Brigade", "Brig-Gen William D. Pender", ["16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina"],
              "Purcell Artillery")]),
    ],
}

# ================================================================ Second Manassas, 28–30 August 1862

SECOND_MANASSAS = {
    "id": "second-manassas", "name": "Second Manassas (Second Bull Run)", "date": "28–30 August 1862", "campaign": ACW,
    "summary": "Lee sent Jackson's wing on a fifty-mile march round Pope's right to sack his supply depot at Manassas "
               "Junction, then hid it along an unfinished railroad embankment near the old Bull Run battlefield. Pope, "
               "sure he had Jackson trapped, threw division after division against the embankment on the 29th, never "
               "learning that Longstreet's wing had come through Thoroughfare Gap and was waiting on his left. On the "
               "30th, as the Federals made one more great assault on Jackson, Longstreet's 25,000 men struck their flank "
               "in the largest single attack of the war; Pope's army was driven back across Bull Run, and fell back on "
               "Washington.",
    "sources": [wiki("Second_Battle_of_Bull_Run_order_of_battle:_Union", "Second Battle of Bull Run order of battle: Union"),
                wiki("Second_Battle_of_Bull_Run_order_of_battle:_Confederate", "Second Battle of Bull Run order of battle: Confederate"),
                wiki("Second_Battle_of_Bull_Run", "Second Battle of Bull Run")],
    "forces": [
        east_us_force(
            "second-manassas-sigel", "Sigel's I Corps", POPE, "Maj-Gen Franz Sigel",
            "Opened the attacks on Jackson's line on the morning of the 29th, Schurz's and Milroy's brigades fighting "
            "for the railroad cut; on the 30th McLean's Ohio brigade on Chinn Ridge held off Longstreet's assault long "
            "enough for Pope to form a line on Henry Hill.",
            [("Stahel's Brigade", "Brig-Gen Julius Stahel", ["8th New York", "41st New York", "45th New York", "27th Pennsylvania"]),
             ("McLean's Brigade", "Col Nathaniel C. McLean", ["25th Ohio", "55th Ohio", "73rd Ohio", "75th Ohio"]),
             ("Koltes's Brigade", "Col John A. Koltes", ["29th New York", "68th New York", "73rd Pennsylvania"]),
             ("Schimmelfennig's Brigade", "Col Alexander Schimmelfennig", ["61st Ohio", "74th Pennsylvania", "8th West Virginia"]),
             ("Krzyzanowski's Brigade", "Col Wlodzimierz Krzyzanowski", ["54th New York", "58th New York", "75th Pennsylvania"]),
             ("Milroy's Independent Brigade", "Brig-Gen Robert H. Milroy", ["82nd Ohio", "2nd West Virginia", "3rd West Virginia", "5th West Virginia"])],
            ["2nd New York Battery", "Battery K, 1st Ohio Light Artillery", None, "Battery F, Pennsylvania Light Artillery (Hampton)",
             "Battery L, 2nd New York Artillery (Roemer)", "12th Ohio Battery"],
            notes=["The corps' three divisions, Schenck's, Steinwehr's and Schurz's, were small; their six brigades and "
                   "Milroy's independent one are a force under Sigel."],
            missing=[("Dilger's Battery I, 1st Ohio, and the reserve batteries", "A brigade takes only one battery"),
                     ("Beardsley's cavalry brigade", "Its horses worn out; unfit for the battle")]),
        east_us_force(
            "second-manassas-king", "King's 1st Division", f"McDowell's III Corps, {POPE}", "Brig-Gen Rufus King",
            "On the evening of the 28th Gibbon's brigade, marching along the turnpike, was attacked by Jackson at Brawner's "
            "farm and stood in the open, trading volleys at a hundred yards, until dark: the Iron Brigade's first fight. "
            "On the 30th Hatch led the division in the great assault on the railroad embankment, which was thrown back.",
            [("Hatch's 1st Brigade", "Brig-Gen John P. Hatch",
              ["22nd New York", "24th New York", "30th New York", "84th New York (14th Brooklyn)",
               u("ue-inf-bl-s3", "2nd US Sharpshooters", options=["sharpshooter"])]),
             ("Doubleday's 2nd Brigade", "Brig-Gen Abner Doubleday", ["76th New York", "95th New York", "56th Pennsylvania"]),
             ("Patrick's 3rd Brigade", "Brig-Gen Marsena R. Patrick", ["21st New York", "23rd New York", "35th New York", "80th New York"]),
             bde("ue-iron-brigade", "Gibbon's Iron Brigade", "Brig-Gen John Gibbon",
                 [u("ue-iron-brigade-inf", r) for r in ["19th Indiana", "2nd Wisconsin", "6th Wisconsin", "7th Wisconsin"]]
                 + [u("ue-iron-brigade-bty", "Battery B, 4th US Artillery")])],
            ["1st New Hampshire Battery", "Battery D, 1st Rhode Island Light Artillery", "Battery L, 1st New York Light Artillery"],
            notes=["King, taken ill after Brawner's farm, gave up the division to Hatch.",
                   "Gibbon's brigade is the list's Iron Brigade, with its own Battery B, 4th US.",
                   "The 2nd US Sharpshooters, with Sharps rifles, are Breech-loading Rifle Infantry and Sharpshooters."]),
        east_us_force(
            "second-manassas-ricketts", "Ricketts's 2nd Division", f"McDowell's III Corps, {POPE}", "Brig-Gen James B. Ricketts",
            "Held Thoroughfare Gap against Longstreet on the 28th, too few to stop him. On the 30th its brigades were "
            "sent piecemeal to Chinn Ridge and Henry Hill against Longstreet's attack; Fletcher Webster of the 12th "
            "Massachusetts was killed.",
            [("Duryée's 1st Brigade", "Brig-Gen Abram Duryée", ["97th New York", "104th New York", "105th New York", "107th Pennsylvania"]),
             ("Tower's 2nd Brigade", "Brig-Gen Zealous B. Tower", ["26th New York", "94th New York", "88th Pennsylvania", "90th Pennsylvania"]),
             ("Stiles's 3rd Brigade", "Col John W. Stiles", ["12th Massachusetts", "13th Massachusetts", "83rd New York", "11th Pennsylvania"]),
             ("Thoburn's 4th Brigade", "Col Joseph Thoburn", ["7th Indiana", "84th Pennsylvania", "110th Pennsylvania", "1st West Virginia"])],
            ["2nd Maine Battery", "5th Maine Battery", "Battery F, 1st Pennsylvania Light Artillery", "Thompson's Pennsylvania Battery"]),
        east_us_force(
            "second-manassas-reynolds", "Reynolds's Division", f"Pennsylvania Reserves, with McDowell's III Corps, {POPE}",
            "Brig-Gen John F. Reynolds",
            "The Pennsylvania Reserves held the Federal left on the 30th. As Longstreet's attack broke, Reynolds rode "
            "back to Henry Hill with the colours of the 6th Reserves and held it with Meade's and Seymour's brigades, "
            "covering the army's retreat over Bull Run.",
            [("Meade's 1st Brigade", "Brig-Gen George G. Meade",
              ["3rd Pennsylvania Reserves", "4th Pennsylvania Reserves", "7th Pennsylvania Reserves", "8th Pennsylvania Reserves",
               "13th Pennsylvania Reserves (Bucktails)"]),
             ("Seymour's 2nd Brigade", "Brig-Gen Truman Seymour",
              ["1st Pennsylvania Reserves", "2nd Pennsylvania Reserves", "5th Pennsylvania Reserves", "6th Pennsylvania Reserves"]),
             ("Jackson's 3rd Brigade", "Brig-Gen Conrad F. Jackson",
              ["9th Pennsylvania Reserves", "10th Pennsylvania Reserves", "11th Pennsylvania Reserves", "12th Pennsylvania Reserves"])],
            ["Battery A, 1st Pennsylvania Light Artillery", "Battery B, 1st Pennsylvania Light Artillery", "Battery G, 1st Pennsylvania Light Artillery"],
            missing=[("Battery C, 5th US Artillery (Ransom)", "A brigade takes only one battery")]),
        east_us_force(
            "second-manassas-kearny", "Kearny's 1st Division", f"Heintzelman's III Corps, Army of the Potomac, with {POPE}",
            "Maj-Gen Philip Kearny",
            "On the evening of the 29th Kearny sent Poe's and Robinson's brigades and then Birney's against A. P. Hill's "
            "line on Jackson's left, and broke into it before Early's counter-attack drove them out.",
            [("Robinson's 1st Brigade", "Brig-Gen John C. Robinson", ["20th Indiana", "30th Ohio", "63rd Pennsylvania", "105th Pennsylvania"]),
             ("Birney's 2nd Brigade", "Brig-Gen David B. Birney",
              ["3rd Maine", "4th Maine", "1st and 101st New York", "38th New York", "40th New York", "57th Pennsylvania"]),
             ("Poe's 3rd Brigade", "Col Orlando M. Poe", ["2nd Michigan", "3rd Michigan", "5th Michigan", "37th New York", "99th Pennsylvania"])],
            ["Battery E, 1st Rhode Island Light Artillery", "Battery K, 1st US Artillery"],
            notes=["Birney's brigade had seven regiments; the 1st and 101st New York, both weak, are one here."]),
        east_us_force(
            "second-manassas-hooker", "Hooker's 2nd Division", f"Heintzelman's III Corps, Army of the Potomac, with {POPE}",
            "Maj-Gen Joseph Hooker",
            "On the afternoon of the 29th Grover's brigade made a lone bayonet charge that broke through Jackson's line at "
            "the railroad cut, but with no one to support it was thrown back with heavy loss.",
            [("Grover's 1st Brigade", "Brig-Gen Cuvier Grover", ["1st Massachusetts", "11th Massachusetts", "16th Massachusetts", "2nd New Hampshire", "26th Pennsylvania"]),
             ("The Excelsior Brigade", "Col Nelson Taylor", ["70th New York", "71st New York", "72nd New York", "73rd New York", "74th New York"]),
             ("Carr's 3rd Brigade", "Col Joseph B. Carr", ["5th New Jersey", "6th New Jersey", "7th New Jersey", "8th New Jersey", "2nd New York", "115th Pennsylvania"])],
            [],
            notes=["Hooker's division came to Pope by sea without its batteries."]),
        east_us_force(
            "second-manassas-morell", "Morell's 1st Division", f"Porter's V Corps, Army of the Potomac, with {POPE}",
            "Brig-Gen Daniel Butterfield",
            "Kept back by Porter on the 29th, it led the great assault on Jackson's line at the Deep Cut on the 30th, "
            "Butterfield's men reaching the embankment, where the Confederates, out of ammunition, threw rocks, before "
            "Longstreet's guns on their flank tore the attack apart.",
            [("Roberts's 1st Brigade", "Col Charles W. Roberts", ["2nd Maine", "18th Massachusetts", "1st Michigan", "13th New York", "25th New York"]),
             ("Butterfield's 3rd Brigade", "Col Henry A. Weeks",
              ["16th Michigan", "12th New York", "17th New York", "44th New York", "83rd Pennsylvania",
               u("ue-inf-bl-s3", "1st US Sharpshooters (Berdan)", options=["sharpshooter"])])],
            ["Battery C, 1st Rhode Island Light Artillery", "Battery D, 5th US Artillery"],
            notes=["Morell, with Griffin's brigade, was left at Centreville; Butterfield led the two brigades that fought.",
                   "Berdan's Sharpshooters are Breech-loading Rifle Infantry and Sharpshooters."],
            missing=[("Griffin's 2nd Brigade and the 22nd Massachusetts", "At Centreville; not engaged")]),
        east_us_force(
            "second-manassas-sykes", "Sykes's 2nd Division", f"Porter's V Corps, Army of the Potomac, with {POPE}",
            "Brig-Gen George Sykes",
            "The Regulars supported the assault on the Deep Cut and, when Longstreet struck, fell back to Henry Hill, "
            "where Buchanan's and Chapman's battalions held the last line until nightfall; Warren's Zouaves were nearly "
            "destroyed on the ridge by Hood's Texans.",
            [bde("ue-union-regulars", "Buchanan's 1st Brigade", "Lt-Col Robert C. Buchanan",
                 [u("ue-union-regulars-inf", r) for r in ["3rd US Infantry", "4th US Infantry", "12th US Infantry (1st Battalion)",
                                                          "14th US Infantry (1st Battalion)", "14th US Infantry (2nd Battalion)"]]),
             ("Chapman's 2nd Brigade", "Lt-Col William Chapman",
              [u("ue-inf-rm-s3", r) for r in ["1st and 6th US Infantry", "2nd and 10th US Infantry", "11th US Infantry", "17th US Infantry"]]),
             ("Warren's 3rd Brigade", "Col Gouverneur K. Warren", ["5th New York (Duryée's Zouaves)", "10th New York"])],
            [None, "Batteries E and G, 1st US Artillery", "Battery I, 5th US Artillery"],
            missing=[("Battery K, 5th US Artillery", "A brigade takes only one battery")]),
        east_us_force(
            "second-manassas-reno", "Reno's IX Corps", f"Army of the Potomac, with {POPE}", "Maj-Gen Jesse L. Reno",
            "Two divisions of Burnside's corps sent to join Pope. Nagle's and Ferrero's brigades attacked Jackson's "
            "line on the 29th, and on the 30th Stevens's division covered the retreat; two days later Stevens and "
            "Kearny were killed at Chantilly.",
            [("Christ's Brigade", "Col Benjamin C. Christ", ["8th Michigan", "50th Pennsylvania"]),
             ("Leasure's Brigade", "Col Daniel Leasure", ["46th New York", "100th Pennsylvania"]),
             ("Farnsworth's Brigade", "Col Addison Farnsworth", ["28th Massachusetts", "79th New York"]),
             ("Nagle's Brigade", "Col James Nagle", ["2nd Maryland", "6th New Hampshire", "48th Pennsylvania"]),
             ("Ferrero's Brigade", "Col Edward Ferrero", ["21st Massachusetts", "51st New York", "51st Pennsylvania"])],
            ["8th Massachusetts Battery", "Battery E, 2nd US Artillery", None, "Durell's Pennsylvania Battery"],
            notes=["Stevens's division (Christ, Leasure, Farnsworth) and Reno's own (Nagle, Ferrero) are one force under Reno."]),
        acw_force(
            "second-manassas-cavalry", UE, "Pope's Cavalry", POPE, US,
            "Buford's brigade, the best of Pope's worn-out cavalry, fought Robertson's Confederates at Lewis Ford on the "
            "evening of the 30th, and Bayard's covered the army's left.",
            [bde("ue-cavalry-brigade", "Buford's Brigade", "Brig-Gen John Buford",
                 [u("ue-cav-rc-s2", "1st Michigan Cavalry"), u("ue-cav-rc-s2", "5th New York Cavalry"),
                  u("ue-cav-rc-s2", "1st Vermont Cavalry"), u("ue-cav-sbc-s2", "1st West Virginia Cavalry")]),
             bde("ue-cavalry-brigade", "Bayard's Brigade", "Brig-Gen George D. Bayard",
                 [u("ue-cav-rc-s2", "1st Maine Cavalry"), u("ue-cav-rc-s2", "2nd New York Cavalry"),
                  u("ue-cav-rc-s2", "1st New Jersey Cavalry"), u("ue-cav-rc-s2", "1st Pennsylvania Cavalry"),
                  u("ue-cav-rc-s2", "1st Rhode Island Cavalry")])],
            None,
            notes=["Buford's brigade, of Banks's corps, and Bayard's, of McDowell's, are a force of cavalry here, its "
                   "Commanding General unnamed. The list allows one Smoothbore Carbine regiment; the rest are Rifled "
                   "Carbine Cavalry."],
            period="1862"),
        acw_force(
            "second-manassas-jackson", CE, "Jackson's Division", JACKSON_WING, CS,
            "At Brawner's farm on the 28th Taliaferro's brigades stood up to Gibbon's in a murderous close-range fight. "
            "Along the embankment on the 29th and 30th they held the Deep Cut against Porter's great assault, Starke's "
            "Louisianans throwing stones when their cartridges ran out.",
            [stonewall("Col William S. Baylor", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                       "Rockbridge Artillery (Poague)"),
             foot_cavalry("Jones's Brigade", "Col Bradley T. Johnson", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             ce_bde("Taliaferro's Brigade", "Col Alexander G. Taliaferro",
                    [u("ce-inf-sb-s3", "47th Alabama"), "48th Alabama", "10th Virginia", "23rd Virginia", "37th Virginia"],
                    u("ce-art-6pdr", "Danville Artillery (Wooding)")),
             ce_bde("Starke's Brigade", "Brig-Gen William E. Starke",
                    ["1st Louisiana", "2nd Louisiana", "9th Louisiana", "10th Louisiana", "15th Louisiana", "1st Louisiana Zouave Battalion"],
                    u("ce-art-6pdr", "Baltimore Battery (Brockenbrough)"))],
            "Maj-Gen Thomas J. Jackson",
            notes=["Jackson leads as the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9; Taliaferro, wounded at "
                   "Brawner's farm, and then Starke led the division itself.", EAST_ARMS_CS,
                   "Johnson's Virginians are the list's Jackson's Foot Cavalry."],
            period="1862", general="ce-cmd-jackson",
            missing=[("Carpenter's, Cutshaw's, Rice's, Caskie's, Raine's and the Winchester batteries", "A brigade takes only one battery")]),
        east_cs_force(
            "second-manassas-ap-hill", "A. P. Hill's Light Division", JACKSON_WING, "Maj-Gen Ambrose P. Hill",
            "Held the left of Jackson's line by Sudley Church, the part of the embankment Pope attacked hardest on the "
            "29th. Kearny's and Hooker's men broke in more than once, and Gregg's South Carolinians, nearly out of "
            "ammunition, held on with the bayonet until Early's brigade came to their help.",
            [("Branch's Brigade", "Brig-Gen Lawrence O'B. Branch", ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"],
              "Branch Artillery"),
             ("Pender's Brigade", "Brig-Gen William D. Pender", ["16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina"],
              "Pee Dee Artillery"),
             ("Thomas's Brigade", "Col Edward L. Thomas", ["14th Georgia", "35th Georgia", "45th Georgia", "49th Georgia"], "Crenshaw's Battery"),
             ("Gregg's Brigade", "Brig-Gen Maxcy Gregg",
              ["1st South Carolina", "1st South Carolina Rifles", "12th South Carolina", "13th South Carolina", "14th South Carolina"], "Fredericksburg Artillery"),
             ("Archer's Brigade", "Brig-Gen James J. Archer", ["5th Alabama Battalion", "19th Georgia", "1st Tennessee", "7th Tennessee", "14th Tennessee"],
              "Letcher Artillery"),
             ("Field's Brigade", "Brig-Gen Charles W. Field", ["40th Virginia", "47th Virginia", "55th Virginia", "22nd Virginia Battalion"], "Purcell Artillery")],
            missing=[("Middlesex Artillery", "A brigade takes only one battery")]),
        east_cs_force(
            "second-manassas-ewell", "Ewell's Division", JACKSON_WING, "Maj-Gen Richard S. Ewell",
            "Fought at Brawner's farm, where Ewell lost a leg; Lawton led it along the embankment, Early's and Forno's "
            "brigades coming to Hill's help on the left when his line was broken on the 29th.",
            [("Lawton's Brigade", "Brig-Gen Alexander R. Lawton",
              [u("ce-inf-sb-s3", "13th Georgia"), "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"], "Louisiana Guard Battery (D'Aquin)"),
             ("Trimble's Brigade", "Brig-Gen Isaac R. Trimble",
              ["15th Alabama", "12th Georgia", "21st Georgia", "21st North Carolina", "1st North Carolina Sharpshooters Battalion"], "Dement's 1st Maryland Battery"),
             ("Early's Brigade", "Brig-Gen Jubal A. Early",
              ["13th Virginia", "25th Virginia", "31st Virginia", "44th Virginia", "49th Virginia", "52nd and 58th Virginia"], "Chesapeake Artillery (Brown)"),
             ("Hays's Brigade", "Col Henry Forno", ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "14th Louisiana"], "Johnson's Battery")],
            notes=["Early's brigade had seven regiments; the 52nd and 58th Virginia are one here. The 13th Georgia is at Stamina 3."],
            missing=[("Courtney and Staunton Artilleries", "A brigade takes only one battery")]),
        east_cs_force(
            "second-manassas-hood", "Hood's Division", f"Longstreet's wing, {LEE}", "Brig-Gen John B. Hood",
            "Spearhead of Longstreet's attack on the 30th. The Texans tore through Warren's Zouaves on the Groveton road, "
            "and with Law's brigade and Evans's South Carolinians drove on to Chinn Ridge, where the Federals made their "
            "stand.",
            [bde("ce-texas-brigade", "Hood's Texas Brigade", "Col William T. Wofford",
                 [u("ce-texas-brigade-sb", "18th Georgia"), u("ce-texas-brigade-sb", "Hampton's Legion (infantry)"),
                  u("ce-texas-brigade-rm", "1st Texas"), u("ce-texas-brigade-rm", "4th Texas"), u("ce-texas-brigade-rm", "5th Texas")]),
             ("Law's Brigade", "Col Evander M. Law", ["4th Alabama", "2nd Mississippi", "11th Mississippi", "6th North Carolina"], "Rowan Artillery (Reilly)"),
             ("Evans's Brigade", "Brig-Gen Nathan G. Evans",
              ["17th South Carolina", "18th South Carolina", "22nd South Carolina", "23rd South Carolina", "Holcombe Legion"], "Macbeth Artillery (Boyce)")],
            notes=["Hood's brigade is the list's Texas Brigade; Wofford led it while Hood led the division. Evans, reporting to "
                   "Longstreet, commanded both his own brigade and Hood's division on the 30th; his brigade is with Hood's "
                   "here."],
            missing=[("German and Palmetto Artilleries", "A brigade takes only one battery")]),
        east_cs_force(
            "second-manassas-kemper", "Kemper's Division", f"Longstreet's wing, {LEE}", "Brig-Gen James L. Kemper",
            "Followed Hood in Longstreet's assault, its three brigades wheeling north against Chinn Ridge and Henry Hill; "
            "Jenkins was wounded and Corse's Virginians lost heavily on the ridge.",
            [("Kemper's Brigade", "Col Montgomery D. Corse", ["1st Virginia", "7th Virginia", "11th Virginia", "17th Virginia", "24th Virginia"], "Fauquier Artillery (Stribling)"),
             ("Jenkins's Brigade", "Brig-Gen Micah Jenkins",
              ["1st South Carolina", "2nd South Carolina Rifles", "5th South Carolina", "6th South Carolina", "4th South Carolina Battalion", "Palmetto Sharpshooters"],
              "Loudoun Artillery (Rogers)"),
             ("Pickett's Brigade", "Col Eppa Hunton", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia", "56th Virginia"], None)]),
        east_cs_force(
            "second-manassas-dr-jones", "D. R. Jones's Division", f"Longstreet's wing, {LEE}", "Brig-Gen David R. Jones",
            "On the right of Longstreet's line, its Georgians drove for Henry Hill late on the 30th and were stopped there "
            "by the Regulars and the Pennsylvania Reserves.",
            [("Toombs's Brigade", "Col Henry L. Benning", ["2nd Georgia", "15th Georgia", "17th Georgia", "20th Georgia"], None),
             ("Drayton's Brigade", "Brig-Gen Thomas F. Drayton", ["50th Georgia", "51st Georgia", "Phillips Legion", "15th South Carolina", "3rd South Carolina Battalion"], None),
             ("G. T. Anderson's Brigade", "Col George T. Anderson", ["1st Georgia Regulars", "7th Georgia", "8th Georgia", "9th Georgia", "11th Georgia"],
              "Wise Artillery")],
            notes=["Toombs was under arrest for much of the campaign, and Benning led his brigade."]),
        east_cs_force(
            "second-manassas-wilcox", "Wilcox's Division", f"Longstreet's wing, {LEE}", "Brig-Gen Cadmus M. Wilcox",
            "Held the junction of Longstreet's and Jackson's wings on the 29th, and joined the attack late on the 30th.",
            [("Wilcox's Brigade", "Brig-Gen Cadmus M. Wilcox", ["8th Alabama", "9th Alabama", "10th Alabama", "11th Alabama"], "Thomas Artillery"),
             ("Pryor's Brigade", "Brig-Gen Roger A. Pryor", ["14th Alabama", "2nd Florida", "5th Florida", "8th Florida", "3rd Virginia"], "Donaldsonville Artillery"),
             ("Featherston's Brigade", "Brig-Gen Winfield S. Featherston", ["12th Mississippi", "16th Mississippi", "19th Mississippi", "2nd Mississippi Battalion"],
              "Dixie Artillery")]),
        east_cs_force(
            "second-manassas-rh-anderson", "R. H. Anderson's Division", f"Longstreet's wing, {LEE}", "Maj-Gen Richard H. Anderson",
            "Came up behind Longstreet on the 30th and was thrown in at dusk against Henry Hill, Mahone's brigade losing "
            "its general to a wound.",
            [("Armistead's Brigade", "Brig-Gen Lewis A. Armistead",
              ["9th Virginia", "14th Virginia", "38th Virginia", "53rd Virginia", "57th Virginia", "5th Virginia Battalion"], None),
             ("Mahone's Brigade", "Brig-Gen William Mahone", ["6th Virginia", "12th Virginia", "16th Virginia", "41st Virginia"], None),
             ("Wright's Brigade", "Brig-Gen Ambrose R. Wright", ["44th Alabama", "3rd Georgia", "22nd Georgia", "48th Georgia"], None)],
            notes=["The division's artillery, S. D. Lee's battalion, fought apart from it; it's in Longstreet's artillery force."]),
        acw_force(
            "second-manassas-artillery", CE, "Longstreet's Artillery", f"Longstreet's wing, {LEE}", CS,
            "S. D. Lee's battalion took post on the ridge by the Brawner farm at the hinge of Lee's two wings, and on the "
            "30th its guns enfiladed Porter's assault on the Deep Cut and broke it; the Washington Artillery went forward "
            "with Longstreet's infantry.",
            [cs_artillery("S. D. Lee's Battalion", "Col Stephen D. Lee",
                          ["Brooks Artillery", "Ashland Artillery", "Bath Artillery", "Bedford Artillery", "Portsmouth Artillery", "Parker's Battery"]),
             cs_artillery("The Washington Artillery", "Col James B. Walton",
                          ["Washington Artillery, 1st Company", "Washington Artillery, 2nd Company", "Washington Artillery, 3rd Company",
                           "Washington Artillery, 4th Company"],
                          ["ce-art-12pdr", "ce-art-how-32", "ce-art-how-32", "ce-art-6pdr"])],
            None,
            notes=["The wing's two great artillery battalions are a force here, its Commanding General unnamed. A force of "
                   "guns alone is far over the list's share of batteries, which shows as a historical departure.",
                   "The orders of battle don't give the guns: Lee's battalion is mostly 6 pdrs with two 3\" Rifle batteries, and "
                   "the Washington Artillery its Napoleons and howitzers, as 12 pdr and Howitzer batteries."],
            period="1862",
            missing=[("Turner's, Moorman's and Huger's batteries", "Attached to the reserve, beyond the battalions")]),
        acw_force(
            "second-manassas-stuart", CE, "Stuart's Cavalry", LEE, CS,
            "Rode ahead of Jackson's march to Manassas Junction and screened Longstreet's approach. On the evening of the "
            "30th Robertson's brigade fought Buford's at Lewis Ford and drove it off.",
            [bde("ce-stuart-cavalry", "Robertson's Brigade", "Brig-Gen Beverly H. Robertson",
                 [u("ce-stuart-cavalry-sbc", "2nd Virginia Cavalry"), u("ce-stuart-cavalry-rc", "6th Virginia Cavalry"),
                  u("ce-stuart-cavalry-rc", "7th Virginia Cavalry"), u("ce-stuart-cavalry-rc", "12th Virginia Cavalry"),
                  u("ce-stuart-cavalry-sbc", "17th Virginia Cavalry Battalion")]),
             bde("ce-stuart-cavalry", "Fitzhugh Lee's Brigade", "Brig-Gen Fitzhugh Lee",
                 [u("ce-stuart-cavalry-rc", "1st Virginia Cavalry"), u("ce-stuart-cavalry-rc", "4th Virginia Cavalry"),
                  u("ce-stuart-cavalry-rc", "5th Virginia Cavalry"), u("ce-stuart-cavalry-rc", "9th Virginia Cavalry")])],
            "Maj-Gen J. E. B. Stuart",
            notes=["Stuart's brigades are the list's Stuart's Elite Cavalry."],
            period="1862",
            missing=[("Stuart Horse Artillery (Pelham)", "Stuart's Elite Cavalry brigades take no battery"),
                     ("Hampton's brigade", "Detached; rejoined on 2 September")]),
    ],
}

# ================================================================ Antietam, 17 September 1862

POTOMAC = "McClellan's Army of the Potomac"
LONGSTREET_WING = f"Longstreet's command, {LEE}"


def stuart_bde(name, commander, carbines, rifles):
    return bde("ce-stuart-cavalry", name, commander,
               [u("ce-stuart-cavalry-sbc", r) for r in carbines] + [u("ce-stuart-cavalry-rc", r) for r in rifles])


ANTIETAM = {
    "id": "antietam", "name": "Antietam (Sharpsburg)", "date": "17 September 1862", "campaign": ACW,
    "summary": "Lee's first invasion of the North ended along Antietam Creek, his army backed against the Potomac at "
               "Sharpsburg and half of it still marching from the capture of Harpers Ferry. McClellan, who had read "
               "Lee's lost orders, attacked in three great blows that never came together. At dawn Hooker's and "
               "Mansfield's corps fought Jackson's men back and forth through the Cornfield and the West Woods; at midday "
               "Sumner's divisions broke D. H. Hill's line in the Sunken Road, the Bloody Lane; and in the afternoon "
               "Burnside's corps at last forced the Rohrbach Bridge and drove on Sharpsburg, until A. P. Hill's "
               "division arrived from Harpers Ferry after a seventeen-mile march and struck its flank. Some 23,000 men "
               "were killed, wounded or missing, the bloodiest single day in American history. Lee withdrew across the "
               "Potomac two days later, and Lincoln issued the Emancipation Proclamation.",
    "sources": [wiki("Battle_of_Antietam_order_of_battle:_Union", "Battle of Antietam order of battle: Union"),
                wiki("Battle_of_Antietam_order_of_battle:_Confederate", "Battle of Antietam order of battle: Confederate"),
                wiki("Battle_of_Antietam", "Battle of Antietam")],
    "forces": [
        east_us_force(
            "antietam-doubleday", "Doubleday's 1st Division", f"Hooker's I Corps, {POTOMAC}", "Brig-Gen Abner Doubleday",
            "Opened the battle at dawn down the Hagerstown Pike. Gibbon's Iron Brigade and Phelps's New Yorkers drove "
            "through the Cornfield towards the Dunker Church before Hood's Texans threw them back; Patrick's brigade held "
            "the West Woods' edge.",
            [("Phelps's 1st Brigade", "Col Walter Phelps Jr",
              ["22nd New York", "24th New York", "30th New York", "84th New York (14th Brooklyn)",
               u("ue-inf-bl-s3", "2nd US Sharpshooters", options=["sharpshooter"])]),
             ("Hofmann's 2nd Brigade", "Lt-Col William Hofmann", ["7th Indiana", "76th New York", "95th New York", "56th Pennsylvania"]),
             ("Patrick's 3rd Brigade", "Brig-Gen Marsena R. Patrick", ["21st New York", "23rd New York", "35th New York", "80th New York"]),
             bde("ue-iron-brigade", "Gibbon's Iron Brigade", "Brig-Gen John Gibbon",
                 [u("ue-iron-brigade-inf", r) for r in ["19th Indiana", "2nd Wisconsin", "6th Wisconsin", "7th Wisconsin"]]
                 + [u("ue-iron-brigade-bty", "Battery B, 4th US Artillery")])],
            ["1st New Hampshire Battery", "Battery D, 1st Rhode Island Light Artillery", "Battery L, 1st New York Light Artillery"],
            notes=["Gibbon's brigade is the list's Iron Brigade, with its own Battery B, 4th US, which fought by the "
                   "Miller farm with the infantry around its guns.",
                   "The 2nd US Sharpshooters are Breech-loading Rifle Infantry and Sharpshooters."]),
        east_us_force(
            "antietam-ricketts", "Ricketts's 2nd Division", f"Hooker's I Corps, {POTOMAC}", "Brig-Gen James B. Ricketts",
            "Attacked down the east side of the Cornfield at dawn beside Doubleday, its brigades going in one at a time "
            "and losing a third of their men against Lawton's and Hays's brigades.",
            [("Duryée's 1st Brigade", "Brig-Gen Abram Duryée", ["97th New York", "104th New York", "105th New York", "107th Pennsylvania"]),
             ("Christian's 2nd Brigade", "Col William H. Christian", ["26th New York", "94th New York", "88th Pennsylvania", "90th Pennsylvania"]),
             ("Hartsuff's 3rd Brigade", "Brig-Gen George L. Hartsuff", ["12th Massachusetts", "13th Massachusetts", "83rd New York", "11th Pennsylvania"])],
            ["Battery F, 1st Pennsylvania Light Artillery", "Thompson's Pennsylvania Battery"],
            notes=["Christian left his brigade as it went into action, and Lyle led it."]),
        east_us_force(
            "antietam-meade", "Meade's 3rd Division", f"Pennsylvania Reserves, Hooker's I Corps, {POTOMAC}", "Brig-Gen George G. Meade",
            "Led the I Corps' approach on the 16th and held the East Woods; at dawn its brigades fought in the Cornfield "
            "and stopped the Texans' counter-attack. When Hooker was wounded Meade took over the corps.",
            [("Seymour's 1st Brigade", "Brig-Gen Truman Seymour",
              ["1st Pennsylvania Reserves", "2nd Pennsylvania Reserves", "5th Pennsylvania Reserves", "6th Pennsylvania Reserves",
               "13th Pennsylvania Reserves (Bucktails)"]),
             ("Magilton's 2nd Brigade", "Col Albert L. Magilton",
              ["3rd Pennsylvania Reserves", "4th Pennsylvania Reserves", "7th Pennsylvania Reserves", "8th Pennsylvania Reserves"]),
             ("Anderson's 3rd Brigade", "Lt-Col Robert Anderson",
              ["9th Pennsylvania Reserves", "10th Pennsylvania Reserves", "11th Pennsylvania Reserves", "12th Pennsylvania Reserves"])],
            ["Battery A, 1st Pennsylvania Light Artillery", "Battery B, 1st Pennsylvania Light Artillery", "Battery C, 5th US Artillery"]),
        east_us_force(
            "antietam-richardson", "Richardson's 1st Division", f"Sumner's II Corps, {POTOMAC}", "Maj-Gen Israel B. Richardson",
            "Attacked the Sunken Road in the late morning beside French. The Irish Brigade went up the slope with its green "
            "flags and fought at close range, then Caldwell's and Brooke's brigades flanked the lane and turned it into "
            "the Bloody Lane; Richardson was mortally wounded bringing up guns.",
            [("Caldwell's 1st Brigade", "Brig-Gen John C. Caldwell", ["5th New Hampshire", "7th New York", "61st New York", "64th New York", "81st Pennsylvania"]),
             bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-rm", "29th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York")]),
             ("Brooke's 3rd Brigade", "Col John R. Brooke", ["2nd Delaware", "52nd New York", "57th New York", "66th New York", "53rd Pennsylvania"])],
            ["Battery B, 1st New York Light Artillery", None, "Batteries A and C, 4th US Artillery"]),
        east_us_force(
            "antietam-sedgwick", "Sedgwick's 2nd Division", f"Sumner's II Corps, {POTOMAC}", "Maj-Gen John Sedgwick",
            "Sumner led it into the West Woods in three lines, without scouts, and McLaws's and Walker's divisions caught "
            "it in front and flank; in twenty minutes it lost over two thousand men, and Sedgwick was wounded three times.",
            [("Gorman's 1st Brigade", "Brig-Gen Willis A. Gorman", ["15th Massachusetts", "1st Minnesota", "34th New York", "82nd New York"]),
             ("Howard's 2nd Brigade (Philadelphia)", "Brig-Gen Oliver O. Howard", ["69th Pennsylvania", "71st Pennsylvania", "72nd Pennsylvania", "106th Pennsylvania"]),
             ("Dana's 3rd Brigade", "Brig-Gen Napoleon J. T. Dana", ["19th Massachusetts", "20th Massachusetts", "7th Michigan", "42nd New York", "59th New York"])],
            ["Battery A, 1st Rhode Island Light Artillery", "Battery I, 1st US Artillery"],
            missing=[("Massachusetts and Minnesota sharpshooter companies", "Single companies")]),
        east_us_force(
            "antietam-french", "French's 3rd Division", f"Sumner's II Corps, {POTOMAC}", "Brig-Gen William H. French",
            "Drifted south of Sedgwick and came up against D. H. Hill's line in the Sunken Road, where its brigades, Kimball's "
            "veterans and two of new regiments, attacked again and again until Richardson's men came up on the left.",
            [("Kimball's 1st Brigade", "Brig-Gen Nathan Kimball", ["14th Indiana", "4th Ohio", "8th Ohio", "132nd Pennsylvania", "7th West Virginia"]),
             ("Morris's 2nd Brigade", "Col Dwight Morris", ["14th Connecticut", "108th New York", "130th Pennsylvania"]),
             ("Weber's 3rd Brigade", "Brig-Gen Max Weber", ["1st Delaware", "5th Maryland", "4th New York"])],
            ["Battery G, 1st New York Light Artillery", "Battery B, 1st Rhode Island Light Artillery", "Battery G, 1st Rhode Island Light Artillery"]),
        east_us_force(
            "antietam-sykes", "Sykes's 2nd Division", f"Porter's V Corps, {POTOMAC}", "Brig-Gen George Sykes",
            "McClellan kept Porter's corps in reserve by the Middle Bridge. In the afternoon some of Sykes's Regulars "
            "crossed and pushed up towards Sharpsburg, nearly to the edge of the town, before they were called back.",
            [bde("ue-union-regulars", "Buchanan's 1st Brigade", "Lt-Col Robert C. Buchanan",
                 [u("ue-union-regulars-inf", r) for r in ["3rd US Infantry", "4th US Infantry", "12th US Infantry (two battalions)",
                                                          "14th US Infantry (two battalions)"]]),
             ("Lovell's 2nd Brigade", "Maj Charles S. Lovell",
              [u("ue-inf-rm-s3", r) for r in ["1st and 6th US Infantry", "2nd and 10th US Infantry", "11th US Infantry", "17th US Infantry"]]),
             ("Warren's 3rd Brigade", "Col Gouverneur K. Warren", ["5th New York (Duryée's Zouaves)", "10th New York"])],
            [None, "Batteries E and G, 1st US Artillery", "Battery I, 5th US Artillery"],
            notes=["Buchanan's six battalions are four regiments here, the 12th and 14th US each one."],
            missing=[("Morell's division and the V Corps artillery reserve", "Held in reserve; not engaged"),
                     ("Battery K, 5th US Artillery", "A brigade takes only one battery")]),
        east_us_force(
            "antietam-smith", "Smith's 2nd Division", f"Franklin's VI Corps, {POTOMAC}", "Maj-Gen William F. Smith",
            "Arrived from Crampton's Gap at midday and steadied the Federal centre near the Dunker Church; Irwin's "
            "brigade attacked towards the West Woods and was driven back, and McClellan forbade another attack.",
            [("Hancock's 1st Brigade", "Brig-Gen Winfield S. Hancock", ["6th Maine", "43rd New York", "49th Pennsylvania", "137th Pennsylvania", "5th Wisconsin"]),
             ("Brooks's 2nd Brigade (Vermont)", "Brig-Gen William T. H. Brooks", ["2nd Vermont", "3rd Vermont", "4th Vermont", "5th Vermont", "6th Vermont"]),
             ("Irwin's 3rd Brigade", "Col William H. Irwin", ["7th Maine", "20th New York", "33rd New York", "49th New York", "77th New York"])],
            ["Battery B, Maryland Light Artillery", "1st New York Battery", "Battery F, 5th US Artillery"],
            notes=["Hancock was sent to take Richardson's division when Richardson fell; Cobb led his brigade."],
            missing=[("Slocum's division", "Came up beside Smith's but wasn't engaged")]),
        east_us_force(
            "antietam-willcox", "Willcox's 1st Division", f"Burnside's IX Corps, {POTOMAC}", "Brig-Gen Orlando B. Willcox",
            "Crossed the creek after the Rohrbach Bridge fell and led the IX Corps' afternoon advance on Sharpsburg, "
            "reaching the outskirts of the town.",
            [("Christ's 1st Brigade", "Col Benjamin C. Christ", ["28th Massachusetts", "17th Michigan", "79th New York", "50th Pennsylvania"]),
             ("Welsh's 2nd Brigade", "Col Thomas Welsh", ["8th Michigan", "46th New York", "45th Pennsylvania", "100th Pennsylvania"])],
            ["8th Massachusetts Battery", "Battery E, 2nd US Artillery"]),
        east_us_force(
            "antietam-sturgis", "Sturgis's 2nd Division", f"Burnside's IX Corps, {POTOMAC}", "Brig-Gen Samuel D. Sturgis",
            "Made the attacks on the Rohrbach Bridge, Burnside's Bridge, held all morning by a handful of Georgians on the "
            "bluff above. At one o'clock the 51st New York and 51st Pennsylvania charged across it at last.",
            [("Nagle's 1st Brigade", "Brig-Gen James Nagle", ["2nd Maryland", "6th New Hampshire", "9th New Hampshire", "48th Pennsylvania"]),
             ("Ferrero's 2nd Brigade", "Brig-Gen Edward Ferrero", ["21st Massachusetts", "35th Massachusetts", "51st New York", "51st Pennsylvania"])],
            ["Durell's Pennsylvania Battery", "Battery E, 4th US Artillery"]),
        east_us_force(
            "antietam-rodman", "Rodman's 3rd Division", f"Burnside's IX Corps, {POTOMAC}", "Brig-Gen Isaac P. Rodman",
            "Crossed the Antietam at Snavely's Ford downstream and came up on the far left of the IX Corps' advance, where "
            "A. P. Hill's division, arriving from Harpers Ferry, struck it in the flank; the raw 16th Connecticut broke in "
            "a cornfield and Rodman was mortally wounded.",
            [("Fairchild's 1st Brigade", "Col Harrison S. Fairchild", ["9th New York (Hawkins's Zouaves)", "89th New York", "103rd New York"]),
             ("Harland's 2nd Brigade", "Col Edward Harland", ["8th Connecticut", "11th Connecticut", "16th Connecticut", "4th Rhode Island"])],
            ["Battery A, 5th US Artillery"]),
        east_us_force(
            "antietam-kanawha", "The Kanawha Division", f"Burnside's IX Corps, {POTOMAC}", "Col Eliakim P. Scammon",
            "The Ohio regiments from western Virginia. Crook's brigade helped force the crossing by the Rohrbach Bridge, "
            "and Ewing's followed Rodman's men on the far left into A. P. Hill's counter-attack.",
            [("Ewing's 1st Brigade", "Col Hugh B. Ewing", ["12th Ohio", "23rd Ohio", "30th Ohio"]),
             ("Crook's 2nd Brigade", "Col George Crook", ["11th Ohio", "28th Ohio", "36th Ohio"])],
            ["1st Ohio Battery", "Simmonds's Kentucky Battery"],
            notes=["Cox, its usual commander, led the whole IX Corps for Burnside, so Scammon had the division."],
            missing=[("West Virginia cavalry companies and the Chicago Dragoons", "Single companies")]),
        east_us_force(
            "antietam-williams", "Williams's 1st Division", f"Mansfield's XII Corps, {POTOMAC}", "Brig-Gen Alpheus S. Williams",
            "Came into the Cornfield after the I Corps was spent, Crawford's new Pennsylvania regiments and Gordon's veterans "
            "driving the Confederates back to the Dunker Church; Mansfield was mortally wounded and Williams took the corps.",
            [("Crawford's 1st Brigade", "Brig-Gen Samuel W. Crawford",
              ["10th Maine", "28th New York", "46th Pennsylvania", "124th Pennsylvania", "125th Pennsylvania", "128th Pennsylvania"]),
             ("Gordon's 3rd Brigade", "Brig-Gen George H. Gordon", ["27th Indiana", "2nd Massachusetts", "13th New Jersey", "107th New York", "3rd Wisconsin"])],
            ["4th Maine Battery", "6th Maine Battery"],
            notes=["The XII Corps' artillery was massed under Best; a battery is attached to each brigade here."],
            missing=[("Pennsylvania Zouaves d'Afrique", "A single company")]),
        east_us_force(
            "antietam-greene", "Greene's 2nd Division", f"Mansfield's XII Corps, {POTOMAC}", "Brig-Gen George S. Greene",
            "Followed Williams's brigades through the East Woods and pushed on to the Dunker Church, the deepest Federal "
            "advance of the morning, and held a foothold in the West Woods until the early afternoon.",
            [("Tyndale's 1st Brigade", "Lt-Col Hector Tyndale", ["5th Ohio", "7th Ohio", "66th Ohio", "28th Pennsylvania"]),
             ("Stainrook's 2nd Brigade", "Col Henry J. Stainrook", ["3rd Maryland", "102nd New York", "111th Pennsylvania"]),
             ("Goodrich's 3rd Brigade", "Col William B. Goodrich", ["3rd Delaware", "Purnell Legion", "60th New York", "78th New York"])],
            ["Battery M, 1st New York Light Artillery", "10th New York Battery", "Knap's Pennsylvania Battery"],
            missing=[("Batteries F, Pennsylvania, and F, 4th US", "A brigade takes only one battery")]),
        acw_force(
            "antietam-pleasonton", UE, "Pleasonton's Cavalry Division", POTOMAC, US,
            "Held the centre by the Middle Bridge with the horse batteries, which crossed and shelled the Confederate line "
            "on the Boonsboro road through the afternoon.",
            [bde("ue-cavalry-brigade", "Whiting's 1st Brigade", "Maj Charles J. Whiting",
                 [u("ue-cav-rc-s2", "5th US Cavalry"), u("ue-cav-rc-s2", "6th US Cavalry")]),
             bde("ue-cavalry-brigade", "Farnsworth's 2nd Brigade", "Col John F. Farnsworth",
                 [u("ue-cav-rc-s2", "8th Illinois Cavalry"), u("ue-cav-sbc-s2", "3rd Indiana Cavalry"),
                  u("ue-cav-rc-s2", "1st Massachusetts Cavalry"), u("ue-cav-rc-s2", "8th Pennsylvania Cavalry")]),
             bde("ue-cavalry-brigade", "Rush's 3rd Brigade", "Col Richard H. Rush",
                 [u("ue-cav-rc-s2", "4th Pennsylvania Cavalry"), u("ue-cav-rc-s2", "6th Pennsylvania Cavalry (Rush's Lancers)", options=["lances"])]),
             bde("ue-cavalry-brigade", "McReynolds's 4th Brigade", "Col Andrew T. McReynolds",
                 [u("ue-cav-rc-s2", "1st New York Cavalry"), u("ue-cav-rc-s2", "12th Pennsylvania Cavalry")]),
             bde("ue-cavalry-brigade", "Davis's 5th Brigade", "Col Benjamin F. Davis",
                 [u("ue-cav-rc-s2", "8th New York Cavalry"), u("ue-cav-rc-s2", "3rd Pennsylvania Cavalry")]),
             artillery("US Horse Artillery Brigade", "Capt John C. Tidball",
                       ["Battery A, 2nd US Artillery", "Batteries B and L, 2nd US Artillery", "Battery M, 2nd US Artillery",
                        "Batteries C and G, 3rd US Artillery"], horse=True)],
            "Brig-Gen Alfred Pleasonton",
            notes=["The list allows one Smoothbore Carbine regiment; the rest are Rifled Carbine Cavalry, and Rush's "
                   "Pennsylvanians still carry their lances. The horse batteries are an artillery brigade, as the list "
                   "doesn't attach batteries to its cavalry brigades in 1862.",
                   "The horse artillery's brigade had no commander of its own on the field; Tidball's is named."],
            period="1862"),
        east_cs_force(
            "antietam-mclaws", "McLaws's Division", LONGSTREET_WING, "Maj-Gen Lafayette McLaws",
            "Arrived from Harpers Ferry at dawn after a night march, and Lee sent it straight into the West Woods, where "
            "Kershaw's, Semmes's and Barksdale's brigades and Walker's division wrecked Sedgwick's division in front and "
            "flank.",
            [("Kershaw's Brigade", "Brig-Gen Joseph B. Kershaw", ["2nd South Carolina", "3rd South Carolina", "7th South Carolina", "8th South Carolina"],
              "Pulaski Artillery"),
             ("Cobb's Brigade", "Lt-Col Christopher C. Sanders", ["16th Georgia", "24th Georgia", "Cobb's Legion (infantry)", "15th North Carolina"],
              "Troup Artillery"),
             ("Semmes's Brigade", "Brig-Gen Paul J. Semmes", ["10th Georgia", "53rd Georgia", "15th Virginia", "32nd Virginia"], "Manly's Battery"),
             ("Barksdale's Brigade", "Brig-Gen William Barksdale", ["13th Mississippi", "17th Mississippi", "18th Mississippi", "21st Mississippi"],
              "1st Richmond Howitzers")],
            missing=[("Richmond Fayette Artillery", "A brigade takes only one battery")]),
        east_cs_force(
            "antietam-rh-anderson", "R. H. Anderson's Division", LONGSTREET_WING, "Maj-Gen Richard H. Anderson",
            "Sent up to reinforce D. H. Hill in the Sunken Road at midday, it crowded into the lane and behind it. When "
            "Anderson was wounded and the line was flanked, the brigades broke back towards Sharpsburg.",
            [("Wilcox's Brigade", "Col Alfred Cumming", ["8th Alabama", "9th Alabama", "10th Alabama", "11th Alabama"], "Donaldsonville Artillery"),
             ("Mahone's Brigade", "Col William A. Parham", ["6th Virginia", "12th Virginia", "16th Virginia", "41st Virginia", "61st Virginia"], None),
             ("Featherston's Brigade", "Col Carnot Posey", ["12th Mississippi", "16th Mississippi", "19th Mississippi", "2nd Mississippi Battalion"],
              "Norfolk Artillery (Huger)"),
             ("Armistead's Brigade", "Brig-Gen Lewis A. Armistead", ["9th Virginia", "14th Virginia", "38th Virginia", "53rd Virginia", "57th Virginia"],
              "Moorman's Battery"),
             ("Pryor's Brigade", "Brig-Gen Roger A. Pryor", ["14th Alabama", "2nd Florida", "5th Florida", "8th Florida", "3rd Virginia"],
              "Portsmouth Artillery"),
             ("Wright's Brigade", "Brig-Gen Ambrose R. Wright", ["44th Alabama", "3rd Georgia", "22nd Georgia", "48th Georgia"], "Dixie Artillery")],
            notes=["Mahone's brigade was attached to Pryor's."]),
        east_cs_force(
            "antietam-dr-jones", "D. R. Jones's Division", LONGSTREET_WING, "Brig-Gen David R. Jones",
            "Held the ridge south of Sharpsburg against Burnside. Toombs's Georgians held the bridge all morning; in the "
            "afternoon the IX Corps drove the division back to the edge of the town before A. P. Hill's arrival saved it.",
            [("Toombs's Brigade", "Brig-Gen Robert Toombs", ["2nd Georgia", "15th Georgia", "17th Georgia", "20th Georgia"], None),
             ("Drayton's Brigade", "Brig-Gen Thomas F. Drayton", ["50th Georgia", "51st Georgia", "Phillips Legion", "15th South Carolina", "3rd South Carolina Battalion"], None),
             ("Pickett's Brigade", "Brig-Gen Richard B. Garnett", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia", "56th Virginia"], None),
             ("Kemper's Brigade", "Brig-Gen James L. Kemper", ["1st Virginia", "7th Virginia", "11th Virginia", "17th Virginia", "24th Virginia"], None),
             ("Jenkins's Brigade", "Col Joseph Walker",
              ["1st South Carolina", "2nd South Carolina Rifles", "5th South Carolina", "6th South Carolina", "4th South Carolina Battalion", "Palmetto Sharpshooters"], None),
             ("G. T. Anderson's Brigade", "Col George T. Anderson", ["1st Georgia Regulars", "7th Georgia", "8th Georgia", "9th Georgia", "11th Georgia"],
              "Wise Artillery")],
            notes=["Most of the division's batteries had been left behind at Leesburg."]),
        east_cs_force(
            "antietam-walker", "Walker's Division", LONGSTREET_WING, "Brig-Gen John G. Walker",
            "Came up from Harpers Ferry and was sent from the Confederate right to the West Woods in the morning, where it "
            "struck Sedgwick's flank with McLaws's division; Manning's brigade then charged on into Greene's line by the "
            "Dunker Church and was thrown back.",
            [("Walker's Brigade", "Col Van H. Manning", ["3rd Arkansas", "27th North Carolina", "46th North Carolina", "48th North Carolina", "30th Virginia"],
              "French's Battery"),
             ("Ransom's Brigade", "Brig-Gen Robert Ransom Jr", ["24th North Carolina", "25th North Carolina", "35th North Carolina", "49th North Carolina"],
              "Branch's Battery")]),
        east_cs_force(
            "antietam-hood", "Hood's Division", LONGSTREET_WING, "Brig-Gen John B. Hood",
            "Called from its breakfast at dawn, the division charged out of the West Woods into the Cornfield and threw "
            "back the I Corps' attack. The 1st Texas lost four men in five; asked where his division was, Hood answered "
            "that it was dead on the field.",
            [bde("ce-texas-brigade", "Hood's Texas Brigade", "Col William T. Wofford",
                 [u("ce-texas-brigade-sb", "18th Georgia"), u("ce-texas-brigade-sb", "Hampton's Legion (infantry)"),
                  u("ce-texas-brigade-rm", "1st Texas"), u("ce-texas-brigade-rm", "4th Texas"), u("ce-texas-brigade-rm", "5th Texas")]),
             ("Law's Brigade", "Col Evander M. Law", ["4th Alabama", "2nd Mississippi", "11th Mississippi", "6th North Carolina"], "Rowan Artillery"),
             ("Evans's Brigade", "Col Peter F. Stevens",
              ["17th South Carolina", "18th South Carolina", "22nd South Carolina", "23rd South Carolina", "Holcombe Legion"], "Macbeth Artillery")],
            notes=["Hood's brigade is the list's Texas Brigade. Evans's brigade, reporting to Longstreet, fought in the centre; "
                   "it's with Hood's division here."],
            missing=[("German and Palmetto Artilleries", "A brigade takes only one battery")]),
        acw_force(
            "antietam-artillery", CE, "Longstreet's Artillery", LONGSTREET_WING, CS,
            "S. D. Lee's battalion held the plateau by the Dunker Church against the I and XII Corps' dawn attacks, losing so "
            "many men and horses that Lee called it artillery hell; the Washington Artillery fought on Cemetery Hill in "
            "the centre.",
            [cs_artillery("S. D. Lee's Battalion", "Col Stephen D. Lee",
                          ["Ashland Artillery", "Bedford Artillery", "Brooks Artillery", "Eubank's Battery", "Madison Light Artillery", "Parker's Battery"]),
             cs_artillery("The Washington Artillery", "Col James B. Walton",
                          ["Washington Artillery, 1st Company", "Washington Artillery, 2nd Company", "Washington Artillery, 3rd Company",
                           "Washington Artillery, 4th Company"],
                          ["ce-art-12pdr", "ce-art-how-32", "ce-art-how-32", "ce-art-6pdr"])],
            None,
            notes=["Longstreet's two reserve battalions are a force here, its Commanding General unnamed. A force of guns "
                   "alone is far over the list's share of batteries, which shows as a historical departure.",
                   "The orders of battle don't give the guns: Lee's battalion is mostly 6 pdrs with two 3\" Rifle batteries, and "
                   "the Washington Artillery its Napoleons and howitzers."],
            period="1862",
            missing=[("Pendleton's Reserve Artillery", "Its battalions guarded the Potomac fords behind the army")]),
        east_cs_force(
            "antietam-lawton", "Ewell's Division", f"Jackson's command, {LEE}", "Brig-Gen Alexander R. Lawton",
            "Held the Cornfield at dawn. Lawton's, Trimble's and Hays's brigades fought Hooker's first attack to a "
            "standstill and were all but destroyed: Lawton was wounded and Douglass killed, and Hays's Louisianans lost "
            "more than half their men in half an hour. Early's brigade held the West Woods.",
            [("Lawton's Brigade", "Col Marcellus Douglass", ["13th Georgia", "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"],
              "Johnson's Battery"),
             ("Early's Brigade", "Brig-Gen Jubal A. Early",
              ["13th Virginia", "25th Virginia", "31st Virginia", "44th Virginia", "49th Virginia", "52nd and 58th Virginia"], "Louisiana Guard Battery"),
             ("Trimble's Brigade", "Col James A. Walker", ["15th Alabama", "12th Georgia", "21st Georgia", "21st North Carolina", "1st North Carolina Sharpshooters Battalion"], None),
             ("Hays's Brigade", "Brig-Gen Harry T. Hays", ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "14th Louisiana"], None)],
            notes=["Ewell, wounded at Second Manassas, was away; Lawton led the division and Early took it over when Lawton "
                   "fell. Early's brigade had seven regiments; the 52nd and 58th Virginia are one here."]),
        east_cs_force(
            "antietam-ap-hill", "A. P. Hill's Light Division", f"Jackson's command, {LEE}", "Maj-Gen Ambrose P. Hill",
            "Left at Harpers Ferry to take the surrender, it marched seventeen miles in eight hours and came onto the field "
            "at half past three, Hill in his red battle shirt. Gregg's, Branch's and Archer's brigades struck the flank of "
            "Burnside's advance and drove it back to the creek, saving Lee's army; Branch was killed.",
            [("Branch's Brigade", "Brig-Gen Lawrence O'B. Branch", ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"],
              "Pee Dee Artillery"),
             ("Gregg's Brigade", "Brig-Gen Maxcy Gregg",
              ["1st South Carolina", "1st South Carolina Rifles", "12th South Carolina", "13th South Carolina", "14th South Carolina"], "Crenshaw's Battery"),
             ("Field's Brigade", "Col John M. Brockenbrough", ["40th Virginia", "47th Virginia", "55th Virginia", "22nd Virginia Battalion"], "Fredericksburg Artillery"),
             ("Archer's Brigade", "Brig-Gen James J. Archer", ["5th Alabama Battalion", "19th Georgia", "1st Tennessee", "7th Tennessee", "14th Tennessee"],
              "Purcell Artillery"),
             ("Pender's Brigade", "Brig-Gen William D. Pender", ["16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina"], None)],
            missing=[("Thomas's Brigade", "Left at Harpers Ferry")]),
        acw_force(
            "antietam-jackson", CE, "Jackson's Division", f"Jackson's command, {LEE}", CS,
            "Held the West Woods and the Hagerstown Pike at dawn, with the guns on Nicodemus Heights. J. R. Jones was stunned "
            "by a shell and Starke killed leading a counter-attack to the pike fences; by seven o'clock the division was "
            "reduced to a few hundred men under Grigsby.",
            [stonewall("Col Andrew J. Grigsby", ["4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"], "Rockbridge Artillery"),
             ce_bde("Taliaferro's Brigade", "Col Edward T. H. Warren", ["47th Alabama", "48th Alabama", "23rd Virginia", "37th Virginia"],
                    u("ce-art-6pdr", "Danville Artillery")),
             foot_cavalry("Jones's Brigade", "Capt John E. Penn", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
             ce_bde("Starke's Brigade", "Brig-Gen William E. Starke",
                    ["1st Louisiana", "2nd Louisiana", "9th Louisiana", "10th Louisiana", "15th Louisiana", "1st Louisiana Zouave Battalion"],
                    u("ce-art-6pdr", "Baltimore Battery"))],
            "Maj-Gen Thomas J. Jackson",
            notes=["Jackson leads as the list's own Thomas J. \"Stonewall\" Jackson, at Staff Rating 9; J. R. Jones and then "
                   "Starke led the division itself.", EAST_ARMS_CS,
                   "Jones's Virginians are the list's Jackson's Foot Cavalry."],
            period="1862", general="ce-cmd-jackson",
            missing=[("Carpenter's, Caskie's and Raine's batteries", "A brigade takes only one battery")]),
        east_cs_force(
            "antietam-dh-hill", "D. H. Hill's Division", f"{LEE}", "Maj-Gen Daniel H. Hill",
            "Held the centre in the Sunken Road, a farm lane worn down into a natural trench. For three hours Rodes's and "
            "G. B. Anderson's brigades held it against French's and Richardson's divisions, until a mistaken order took "
            "part of Rodes's men out of the line and the Federals poured fire down its length.",
            [("Ripley's Brigade", "Brig-Gen Roswell S. Ripley", ["4th Georgia", "44th Georgia", "1st North Carolina", "3rd North Carolina"], "Hardaway's Battery"),
             ("Rodes's Brigade", "Brig-Gen Robert E. Rodes", ["3rd Alabama", "5th Alabama", "6th Alabama", "12th Alabama", "26th Alabama"], "Jeff Davis Artillery"),
             ("Garland's Brigade", "Col Duncan K. McRae", ["5th North Carolina", "12th North Carolina", "13th North Carolina", "20th North Carolina", "23rd North Carolina"], None),
             ("G. B. Anderson's Brigade", "Brig-Gen George B. Anderson", ["2nd North Carolina", "4th North Carolina", "14th North Carolina", "30th North Carolina"],
              "Jones's Battery"),
             ("Colquitt's Brigade", "Col Alfred H. Colquitt", ["13th Alabama", "6th Georgia", "23rd Georgia", "27th Georgia", "28th Georgia"], "King William Artillery")],
            notes=["Garland had been killed at South Mountain three days before; McRae led his brigade."]),
        acw_force(
            "antietam-stuart", CE, "Stuart's Cavalry", LEE, CS,
            "Held the Confederate left by the Potomac. Pelham's horse artillery on Nicodemus Heights enfiladed the Federal "
            "attacks down the Hagerstown Pike all morning.",
            [stuart_bde("Hampton's Brigade", "Brig-Gen Wade Hampton", ["Cobb's Legion (cavalry)", "Jeff Davis Legion"],
                        ["1st North Carolina Cavalry", "2nd South Carolina Cavalry"]),
             stuart_bde("Fitzhugh Lee's Brigade", "Brig-Gen Fitzhugh Lee", ["3rd Virginia Cavalry"],
                        ["1st Virginia Cavalry", "4th Virginia Cavalry", "5th Virginia Cavalry", "9th Virginia Cavalry"]),
             stuart_bde("Munford's Brigade", "Col Thomas T. Munford", ["17th Virginia Cavalry Battalion"],
                        ["6th Virginia Cavalry", "7th Virginia Cavalry", "12th Virginia Cavalry"])],
            "Maj-Gen J. E. B. Stuart",
            notes=["Stuart's brigades are the list's Stuart's Elite Cavalry."],
            period="1862",
            missing=[("Pelham's, Chew's and Hart's horse batteries", "Stuart's Elite Cavalry brigades take no battery"),
                     ("2nd and 10th Virginia Cavalry", "Detached at Martinsburg")]),
    ],
}

# ================================================================ Second Corinth, 3–4 October 1862 and Perryville, 8 October 1862

WEST_ARMS = SHILOH_ARMS
CAV = "cavalry"


def west_battle(battle, side, nation, specs, base_notes):
    """Adds a western battle's forces from data: key, formation, name, commander, summary, brigades, notes, missing"""
    for key, formation, name, commander, summary, specs_, notes, missing in specs:
        battle["forces"].append(acw_force(f"{battle['id']}-{key}", nation, name, formation, side, summary,
                                          _shiloh_brigades(side, specs_), commander, notes=base_notes + notes,
                                          missing=missing, period="1862"))


ROSECRANS = "Rosecrans's Army of the Mississippi"
ARMY_TN = "Army of the Tennessee, under Rosecrans"
PRICE = "Price's Corps, Van Dorn's Army of West Tennessee"
LOVELL = "District of the Mississippi, Van Dorn's Army of West Tennessee"
DISMOUNTED = "Dismounted cavalry regiments fought as infantry, and are built as infantry regiments."

CORINTH = {
    "id": "corinth", "name": "Second Corinth", "date": "3–4 October 1862", "campaign": ACW,
    "summary": "After Iuka, Van Dorn joined Price's army to his own and marched on Corinth, the railroad junction the "
               "Federals had held since the spring, hoping to break Grant's hold on northern Mississippi. On the 3rd, in "
               "brutal heat, his three divisions drove Rosecrans's men out of the old Confederate earthworks north of the "
               "town and back to an inner line of batteries. On the morning of the 4th Price's divisions stormed that "
               "line: Hébert's men took Battery Powell and broke into the streets of Corinth, and Maury's charged Battery "
               "Robinett again and again, but Rosecrans's reserves threw both back, while Lovell's division on the right "
               "hardly went in. Van Dorn retreated, losing nearly twice as many men as the defenders, and had to fight his "
               "way past a Federal column at the Hatchie bridge on the 5th.",
    "sources": [wiki("Second_Battle_of_Corinth_order_of_battle:_Union", "Second Battle of Corinth order of battle: Union"),
                wiki("Second_Battle_of_Corinth_order_of_battle:_Confederate", "Second Battle of Corinth order of battle: Confederate"),
                wiki("Second_Battle_of_Corinth", "Second Battle of Corinth")],
    "forces": [],
}

CORINTH_UNION = [
    ("stanley", ROSECRANS, "Stanley's 2nd Division", "Brig-Gen David S. Stanley",
     "In reserve on the 3rd, it held the line round Battery Robinett on the 4th, where Fuller's Ohio Brigade and the 11th "
     "Missouri threw back Maury's charges at bayonet point and then counter-attacked down the slope.",
     [B("Fuller's Ohio Brigade", "Col John W. Fuller", ["27th Ohio", "39th Ohio", "43rd Ohio", "63rd Ohio", "64th Illinois (Yates Sharpshooters)"],
        ["3rd Michigan Battery", u("uw-art-3in", "Battery Robinett (1st US Infantry, siege guns)")], rifled=["64th Illinois (Yates Sharpshooters)"]),
      B("Mower's 2nd Brigade", "Col Joseph A. Mower", ["26th Illinois", "47th Illinois", "5th Minnesota", "11th Missouri", "8th Wisconsin"],
        ["2nd Iowa Battery", "8th Wisconsin Battery"])],
     ["The 64th Illinois, unattached, fought beside Fuller's brigade and is built in it. The 20 pdr Parrotts of Battery "
      "Robinett, served by men of the 1st US Infantry, are a 3\" Rifle battery."],
     [("Battery F, 2nd US Artillery", "A brigade takes at most two batteries"),
      ("Jenks's company, Illinois Cavalry", "A single company")]),
    ("hamilton", ROSECRANS, "Hamilton's 3rd Division", "Brig-Gen Charles S. Hamilton",
     "On the Federal right, it was slow to come into the fight on the 3rd. On the 4th it held the northern approaches by "
     "Battery Powell, and Sullivan's brigade helped retake the battery after Hébert's men had stormed it.",
     [B("Buford's 1st Brigade", "Brig-Gen Napoleon B. Buford", ["48th Indiana", "59th Indiana", "5th Iowa", "4th Minnesota", "26th Missouri"],
        ["Battery M, 1st Missouri Light Artillery", "11th Ohio Battery"]),
      B("Sullivan's 2nd Brigade", "Brig-Gen Jeremiah C. Sullivan", ["56th Illinois", "10th Iowa", "17th Iowa", "10th Missouri", "80th Ohio"],
        ["6th Wisconsin Battery", "12th Wisconsin Battery"])],
     ["Sullivan was wounded on the 4th; Col Samuel A. Holmes took his brigade."],
     [("Company E, 24th Missouri", "A single company"), ("Company C, 5th Missouri Cavalry", "The division's escort")]),
    ("davies", ARMY_TN, "Davies's 2nd Division", "Brig-Gen Thomas A. Davies",
     "It bore the worst of the fighting on the 3rd, driven back from the outer works with Hackleman mortally wounded and "
     "Oglesby shot down. On the 4th it held the line by Battery Powell, where the Confederate assault broke through "
     "into the town before it was thrown back.",
     [B("Hackleman's 1st Brigade", "Brig-Gen Pleasant A. Hackleman", ["52nd Illinois", "2nd Iowa", "7th Iowa", "Union Brigade (Coulter)"],
        ["Battery D, 1st Missouri Light Artillery"]),
      B("Oglesby's 2nd Brigade", "Brig-Gen Richard J. Oglesby", ["9th Illinois", "12th Illinois", "22nd Ohio", "81st Ohio"],
        ["Battery H, 1st Missouri Light Artillery"]),
      B("Baldwin's 3rd Brigade", "Col Silas D. Baldwin", ["7th Illinois", "50th Illinois", "57th Illinois", "Western Sharpshooters (14th Missouri)"],
        ["Battery I, 1st Missouri Light Artillery", "Battery K, 1st Missouri Light Artillery"], rifled=["Western Sharpshooters (14th Missouri)"])],
     ["The division's four batteries are shared out among its brigades, and the Western Sharpshooters, unattached, go "
      "with Baldwin's. The Union Brigade was made up of detachments of the regiments captured at Shiloh, and is one "
      "regiment here.",
      "Hackleman was mortally wounded and Oglesby badly wounded on the 3rd; Col Thomas W. Sweeny and Col August Mersy "
      "took their brigades. Baldwin was wounded too."], []),
    ("mckean", ARMY_TN, "McKean's 6th Division", "Brig-Gen Thomas J. McKean",
     "On the Federal left, it was pushed back from the outer works on the 3rd, McArthur's brigade fighting hard to cover "
     "the withdrawal. On the 4th it held the southern end of the line facing Lovell, who never pressed his attack.",
     [B("McArthur's 1st Brigade", "Brig-Gen John McArthur", ["21st Missouri", "16th Wisconsin", "17th Wisconsin"],
        ["1st Minnesota Battery"]),
      B("Oliver's 2nd Brigade", "Col John M. Oliver", ["15th Michigan", "18th Missouri", "14th Wisconsin", "18th Wisconsin"],
        ["5th Ohio Battery", "Battery F, 2nd Illinois Light Artillery, and 3rd Ohio Battery"]),
      B("Crocker's 3rd Brigade", "Col Marcellus M. Crocker", ["11th Iowa", "13th Iowa", "15th Iowa", "16th Iowa"],
        ["10th Ohio Battery"])],
     ["McArthur led the division until McKean, his senior, took it over on the morning of the 3rd; McArthur then took "
      "the 1st Brigade from Col Benjamin Allen.",
      "Hickenlooper's five batteries are shared out among the brigades; two of them had only two guns each, and are one "
      "battery here."],
     [("Ford's company, Illinois Cavalry", "A single company")]),
    ("mizner", ROSECRANS, "Mizner's Cavalry Division", "Col John K. Mizner",
     "Rosecrans's cavalry watched the roads into Corinth and the army's flanks during the battle, then led the pursuit of "
     "Van Dorn's beaten army towards the Hatchie.",
     [(CAV, "Hatch's 1st Brigade", "Col Edward Hatch",
       [u("uw-cav-sbc-s2", "7th Illinois Cavalry"), u("uw-cav-rc-s2", "11th Illinois Cavalry"), u("uw-cav-rc-s2", "5th Ohio Cavalry")]),
      (CAV, "Lee's 2nd Brigade", "Col Albert L. Lee",
       [u("uw-cav-rc-s2", "2nd Iowa Cavalry"), u("uw-cav-rc-s2", "7th Kansas Cavalry"), u("uw-cav-rc-s2", "3rd Michigan Cavalry")])],
     ["The 1862 list allows one Smoothbore Carbine regiment; the rest are Rifled Carbine Cavalry."], []),
]

CORINTH_CONF = [
    ("hebert", PRICE, "Hébert's 1st Division", "Brig-Gen Louis Hébert",
     "Price's left on the 3rd, it drove Davies's division out of the outer works. On the 4th it stormed Battery Powell "
     "and its Missourians fought their way into the streets of Corinth before Rosecrans's reserves drove them out.",
     [B("Gates's 1st Missouri Brigade", "Col Elijah Gates",
        ["16th Arkansas", "2nd Missouri", "3rd Missouri", "5th Missouri", "1st Missouri Cavalry (dismounted)"],
        ["Wade's Missouri Battery"], large="2nd Missouri"),
      B("Colbert's 2nd Brigade", "Col W. Bruce Colbert",
        ["14th Arkansas", "17th Arkansas", "3rd Louisiana", "40th Mississippi", "27th Texas Cavalry (dismounted)", "3rd Texas Cavalry (dismounted)"],
        ["Dawson's St. Louis Battery", "Clark's Missouri Battery"]),
      B("Green's 3rd Brigade", "Brig-Gen Martin E. Green",
        ["43rd Mississippi", "7th Mississippi Battalion", "4th Missouri", "6th Missouri", "3rd Missouri Cavalry (dismounted)", "2nd Missouri Cavalry (dismounted)"],
        ["Guibor's Missouri Battery", "Landis's Missouri Battery"]),
      B("Martin's 4th Brigade", "Col John D. Martin", ["37th Alabama", "36th Mississippi", "37th Mississippi", "38th Mississippi"],
        ["Lucas's Missouri Battery"])],
     [DISMOUNTED, "Hébert reported sick on the morning of the 4th, and Green led the division in the assault; Col William "
      "H. Moore, who took Green's brigade, and Martin were mortally wounded. The 2nd Missouri Cavalry, of Armstrong's "
      "brigade, fought dismounted with Green's."], []),
    ("maury", PRICE, "Maury's Division", "Brig-Gen Dabney H. Maury",
     "Price's right, it broke through the outer works on the 3rd. On the 4th Moore's brigade charged Battery Robinett, "
     "the 2nd Texas's Colonel Rogers falling on its parapet, and was cut to pieces by the Ohio Brigade's volleys.",
     [B("Moore's Brigade", "Brig-Gen John C. Moore", ["42nd Alabama", "15th Arkansas", "23rd Arkansas", "35th Mississippi", "2nd Texas"],
        ["Bledsoe's Missouri Battery", "Sengstak's Alabama Battery"], large="2nd Texas"),
      B("Cabell's Brigade", "Brig-Gen William L. Cabell",
        ["18th Arkansas", "19th Arkansas", "20th Arkansas", "21st Arkansas", "8th Arkansas Battalion", "12th Arkansas Battalion"],
        ["Appeal Battery"]),
      B("Phifer's Brigade", "Brig-Gen Charles W. Phifer",
        ["3rd Arkansas Cavalry (dismounted)", "6th Texas Cavalry (dismounted)", "9th Texas Cavalry (dismounted)", "Stirman's Arkansas Sharpshooters"],
        ["McNally's Arkansas Battery", "Hoxton's Tennessee Battery"]),
      (CAV, "Armstrong's Cavalry Brigade", "Brig-Gen Frank C. Armstrong",
       [u("cw-cav-sbc-s2", "2nd Arkansas Cavalry"), u("cw-cav-rc-s2", "Wirt Adams's Mississippi Cavalry")])],
     [DISMOUNTED, "The corps' two reserve batteries are shared out among Maury's brigades, and Armstrong's cavalry, "
      "under Price, goes with the division.", "Rogers of the 2nd Texas was killed at Battery Robinett, and Cabell wounded."], []),
    ("lovell", LOVELL, "Lovell's 1st Division", "Maj-Gen Mansfield Lovell",
     "On the Confederate right, it drove McKean's division back on the 3rd, but on the 4th Lovell held his brigades back "
     "and never pressed the attack Van Dorn had ordered. It covered the army's retreat, and Bowen's brigade held the "
     "rear at the Hatchie.",
     [B("Rust's 1st Brigade", "Brig-Gen Albert Rust",
        ["31st Alabama", "35th Alabama", "4th Alabama Battalion", "9th Arkansas", "3rd Kentucky", "7th Kentucky"],
        ["Hudson's Mississippi Battery", "Company B, Pointe Coupee Artillery"]),
      B("Villepigue's 2nd Brigade", "Brig-Gen John B. Villepigue",
        ["1st Confederate Battalion", "12th Louisiana", "Louisiana Zouave Battalion", "33rd Mississippi", "39th Mississippi"],
        ["Company A, Pointe Coupee Artillery", "McClung's Tennessee Battery"]),
      B("Bowen's 3rd Brigade", "Brig-Gen John S. Bowen",
        ["6th Mississippi", "15th Mississippi", "22nd Mississippi", "Caruthers's Mississippi Sharpshooters", "1st Missouri"],
        ["Watson's Louisiana Battery"], large="6th Mississippi"),
      (CAV, "Jackson's Cavalry Brigade", "Col William H. Jackson",
       [u("cw-cav-sbc-s2", "1st Mississippi Cavalry"), u("cw-cav-rc-s2", "7th Tennessee Cavalry")])],
     [], []),
]

west_battle(CORINTH, US, UW, CORINTH_UNION, [DIVISION, ARMS, GUNS])
west_battle(CORINTH, CS, CW, CORINTH_CONF, [DIVISION, WEST_ARMS, GUNS])

CORINTH_GREEN = {
    "corinth-stanley": "Col Joseph A. Mower", "corinth-hamilton": "Brig-Gen Jeremiah C. Sullivan",
    "corinth-davies": "Col Silas D. Baldwin", "corinth-mckean": "Col John M. Oliver", "corinth-mizner": "Col Albert L. Lee",
    "corinth-hebert": "Col John D. Martin", "corinth-maury": "Brig-Gen Charles W. Phifer", "corinth-lovell": "Brig-Gen Albert Rust",
}

# ---------------------------------------------------------------- Perryville

MCCOOK = "McCook's I Corps, Buell's Army of the Ohio"
GILBERT = "Gilbert's III Corps, Buell's Army of the Ohio"
POLK_WING = "Polk's Right Wing, Bragg's Army of Mississippi"
HARDEE_WING = "Hardee's Left Wing, Bragg's Army of Mississippi"
PV_GUNS = ("The Confederate batteries are built from the guns the order of battle gives them; a battery of mixed guns "
           "takes its heavier pieces, or its 6 pdrs where the list's limit of one howitzer, one 12 pdr and one rifled "
           "battery is already used. The Union batteries' guns aren't given, so they're 6 pdr smoothbores.")

PERRYVILLE = {
    "id": "perryville", "name": "Perryville", "date": "8 October 1862", "campaign": ACW,
    "summary": "Bragg had marched into Kentucky hoping to bring the state over to the Confederacy, and Buell's army "
               "followed him from Louisville in three columns. In a drought, both armies were desperate for water, and "
               "the fighting began at dawn over the pools of Doctor's Creek west of Perryville. Thinking he faced only part "
               "of Buell's army, Bragg sent Polk's and Hardee's three divisions against McCook's corps on the Federal left, "
               "which had not expected a battle; they drove it back a mile in the afternoon in some of the war's fiercest "
               "fighting. A trick of the hills kept the sound from Buell's headquarters two miles away, and Gilbert's corps "
               "joined in only in part while Crittenden's hardly fired a shot. That night Bragg learned he faced the whole "
               "Federal army and withdrew, and soon left Kentucky for good.",
    "sources": [wiki("Battle_of_Perryville_order_of_battle:_Union", "Battle of Perryville order of battle: Union"),
                wiki("Battle_of_Perryville_order_of_battle:_Confederate", "Battle of Perryville order of battle: Confederate"),
                wiki("Battle_of_Perryville", "Battle of Perryville")],
    "forces": [],
}

PERRYVILLE_UNION = [
    ("rousseau", MCCOOK, "Rousseau's 3rd Division", "Brig-Gen Lovell H. Rousseau",
     "The main body of McCook's corps, it took the weight of Cheatham's and Buckner's attacks through the afternoon. "
     "Starkweather's brigade and its guns held the high ground on the far left after Jackson's division broke, and Lytle's "
     "and Harris's brigades were driven back past the Russell house, Lytle wounded and taken.",
     [B("Harris's 9th Brigade", "Col Leonard A. Harris", ["38th Indiana", "2nd Ohio", "33rd Ohio", "94th Ohio", "10th Wisconsin"],
        ["5th Indiana Battery"]),
      B("Lytle's 17th Brigade", "Col William H. Lytle", ["42nd Indiana", "88th Indiana", "15th Kentucky", "3rd Ohio", "10th Ohio"],
        ["Battery A, 1st Michigan Light Artillery (Loomis)"]),
      B("Starkweather's 28th Brigade", "Col John C. Starkweather", ["24th Illinois", "79th Pennsylvania", "1st Wisconsin", "21st Wisconsin"],
        ["4th Indiana Battery", "Battery A, 1st Kentucky Light Artillery"])],
     ["Lytle was wounded and captured; Col Curran Pope of the 15th Kentucky, who took over, was wounded too."],
     [("2nd Kentucky Cavalry", "A single cavalry regiment: a cavalry brigade needs two"),
      ("1st Michigan Engineers and Mechanics (three companies)", "Engineers, not built")]),
    ("jackson", MCCOOK, "Jackson's 10th Division", "Brig-Gen James S. Jackson",
     "A division of new regiments, it was posted on the far Federal left on the Open Knob when Cheatham's brigades struck it "
     "in the early afternoon. Jackson was killed in the first minutes, Terrill mortally wounded and Webster killed, and the "
     "green regiments broke.",
     [B("Terrill's 33rd Brigade", "Brig-Gen William R. Terrill", ["80th Illinois", "123rd Illinois", "105th Ohio"],
        ["Parsons's Battery (with a section of Battery D, 1st Ohio)"]),
      B("Webster's 34th Brigade", "Col George P. Webster", ["80th Indiana", "50th Ohio", "98th Ohio", "121st Ohio"],
        ["19th Indiana Battery"])],
     ["The division's commander and both its brigade commanders were killed or mortally wounded; Col Albert S. Hall "
      "took the division."],
     [("101st Indiana", "Guarding the supply train"),
      ("Garrard's detachment", "Single companies of three regiments")]),
    ("sheridan", GILBERT, "Sheridan's 11th Division", "Brig-Gen Philip H. Sheridan",
     "Its brigades took Peters Hill and the water of Doctor's Creek at dawn. Ordered to bring on no general battle, Sheridan "
     "held the hill through the afternoon while McCook was driven back, then threw back Powel's attack and sent his men "
     "on towards Perryville in the evening.",
     [B("Laiboldt's 35th Brigade", "Lt-Col Bernard Laiboldt", ["44th Illinois", "73rd Illinois", "2nd Missouri", "15th Missouri"],
        ["Battery I, 2nd Illinois Light Artillery"]),
      B("McCook's 36th Brigade", "Col Daniel McCook Jr", ["85th Illinois", "86th Illinois", "125th Illinois", "52nd Ohio"]),
      B("Greusel's 37th Brigade", "Col Nicholas Greusel", ["36th Illinois", "88th Illinois", "21st Michigan", "24th Wisconsin"],
        ["Battery G, 1st Missouri Light Artillery"]),
      (CAV, "Gay's Cavalry Brigade", "Capt Ebenezer Gay",
       [u("uw-cav-sbc-s2", "9th Kentucky Cavalry"), u("uw-cav-rc-s2", "2nd Michigan Cavalry"), u("uw-cav-rc-s2", "9th Pennsylvania Cavalry")])],
     ["The division's two batteries are shared out among its brigades. Gay's brigade, the corps' cavalry, fought "
      "beside Sheridan's division and goes with it here.",
      "The 2nd Michigan Cavalry carried revolving rifles; it's built as Rifled Carbine Cavalry."],
     [("Section of the 2nd Minnesota Battery", "Two guns with Gay's cavalry, too few for a battery")]),
    ("mitchell", GILBERT, "Mitchell's 9th Division", "Brig-Gen Robert B. Mitchell",
     "Beside Sheridan on the Springfield road, it sent Gooding's brigade north to shore up McCook's broken line, where it "
     "lost a third of its men by the Russell house. In the evening Carlin's brigade charged through the Confederate left "
     "into the edge of Perryville.",
     [B("Gooding's 30th Brigade", "Col Michael Gooding", ["59th Illinois", "75th Illinois", "22nd Indiana"],
        ["5th Wisconsin Battery"]),
      B("Carlin's 31st Brigade", "Col William P. Carlin", ["21st Illinois", "38th Illinois", "101st Ohio", "15th Wisconsin"],
        ["2nd Minnesota Battery"]),
      B("Caldwell's 32nd Brigade", "Col William W. Caldwell", ["25th Illinois", "35th Illinois", "81st Indiana", "8th Kansas"],
        ["8th Wisconsin Battery"])],
     ["Gooding was wounded and captured."],
     [("74th Illinois", "Guarding the supply train"),
      ("Sherer's company and a detachment of the 2nd Kansas Cavalry", "The division's escort")]),
    ("schoepf", GILBERT, "Schoepf's 1st Division", "Brig-Gen Albin F. Schoepf",
     "Thomas's old division, the victors of Mill Springs, it stood in reserve behind Gilbert's line most of the day. At "
     "dusk Steedman's and Fry's brigades were sent to McCook and came up in time only for the last exchanges.",
     [B("Walker's 1st Brigade", "Col Moses B. Walker", ["82nd Indiana", "12th Kentucky", "17th Ohio", "31st Ohio", "38th Ohio"],
        ["Battery D, 1st Michigan Light Artillery"]),
      B("Fry's 2nd Brigade", "Brig-Gen Speed S. Fry", ["10th Indiana", "74th Indiana", "4th Kentucky", "10th Kentucky", "14th Ohio"],
        ["Battery C, 1st Ohio Light Artillery"]),
      B("Steedman's 3rd Brigade", "Brig-Gen James B. Steedman", ["87th Indiana", "2nd Minnesota", "9th Ohio", "35th Ohio", "18th US Infantry"],
        ["Battery I, 4th US Artillery"], large="18th US Infantry")],
     ["The 18th US Infantry, regulars, are at Stamina 3."],
     [("1st Ohio Cavalry (six companies)", "The division's escort: a single cavalry regiment")]),
]

PERRYVILLE_CONF = [
    ("cheatham", POLK_WING, "Cheatham's 1st Division", "Maj-Gen Benjamin F. Cheatham",
     "Marched north behind the hills to the Federal left, it struck Jackson's division on the Open Knob in the early "
     "afternoon and broke it, Maney's brigade taking Parsons's guns, then drove on against Starkweather's brigade on the "
     "heights beyond.",
     [B("Donelson's 1st Brigade", "Brig-Gen Daniel S. Donelson", ["8th Tennessee", "15th Tennessee", "16th Tennessee", "38th Tennessee", "51st Tennessee"],
        ["Carnes's Tennessee Battery"]),
      B("Stewart's 2nd Brigade", "Brig-Gen Alexander P. Stewart", ["4th Tennessee", "5th Tennessee", "24th Tennessee", "31st Tennessee", "33rd Tennessee"],
        [u("cw-art-3in", "Stanford's Mississippi Battery")]),
      B("Maney's 3rd Brigade", "Brig-Gen George E. Maney", ["41st Georgia", "1st Tennessee", "6th Tennessee", "9th Tennessee", "27th Tennessee"],
        [u("cw-art-how", "Turner's Mississippi Battery")], large="1st Tennessee"),
      B("Smith's 4th Brigade", "Brig-Gen Preston Smith", ["12th Tennessee", "13th Tennessee", "47th Tennessee", "154th Tennessee", "9th Texas"],
        ["Scott's Tennessee Battery"]),
      (CAV, "Wharton's Cavalry Brigade", "Col John A. Wharton",
       [u("cw-cav-rc-s2", "8th Texas Cavalry (Terry's Rangers)"), u("cw-cav-sp-s2", "2nd Georgia Cavalry"),
        u("cw-cav-sbc-s2", "1st Kentucky Cavalry"), u("cw-cav-sbc-s2", "4th Tennessee Cavalry"),
        u("cw-cav-sbc-s2", "Davis's Tennessee Cavalry Battalion")])],
     ["Smith's brigade was held in reserve and barely engaged. Wharton's cavalry, attached to Polk's wing, opened the "
      "attack on the far right and goes with Cheatham's division here.",
      "The list allows one Shotguns and Pistols regiment; the Texas Rangers, with their revolvers and rifles, are "
      "Rifled Carbine Cavalry."], []),
    ("anderson", HARDEE_WING, "Anderson's 2nd Division", "Brig-Gen J. Patton Anderson",
     "Its brigades were parcelled out along Hardee's line: Jones's and Brown's went in against Rousseau's centre beside "
     "Buckner, Adams's struck the flank of Lytle's brigade, and Powel's attacked Sheridan's men on the Springfield road at "
     "dusk and was thrown back.",
     [B("Brown's 1st Brigade", "Brig-Gen John C. Brown", ["1st Florida", "3rd Florida", "41st Mississippi"],
        [u("cw-art-how", "Palmer's Georgia Battery")]),
      B("Adams's 2nd Brigade", "Brig-Gen Daniel W. Adams", ["13th Louisiana", "Austin's Sharpshooter Battalion", "16th Louisiana", "20th Louisiana", "25th Louisiana"],
        ["5th Company, Washington Artillery"], large="13th Louisiana"),
      B("Powel's 3rd Brigade", "Col Samuel Powel", ["45th Alabama", "1st Arkansas", "24th Mississippi", "29th Tennessee"],
        ["Barret's Missouri Battery"]),
      B("Jones's 4th Brigade", "Col Thomas M. Jones", ["27th Mississippi", "30th Mississippi", "34th Mississippi"],
        [u("cw-art-12pdr", "Lumsden's Alabama Battery")])],
     ["Brown was wounded."], []),
    ("buckner", HARDEE_WING, "Buckner's 3rd Division", "Maj-Gen Simon B. Buckner",
     "It crossed Doctor's Creek in the afternoon and threw Johnson's, Cleburne's and Wood's brigades against Rousseau's "
     "line around the Bottom house, driving it back a mile. Liddell's brigade came up at dusk, when Polk, riding forward "
     "in the dark, found himself among a Federal regiment and bluffed his way out.",
     [B("Liddell's 1st Brigade", "Brig-Gen St. John R. Liddell", ["2nd Arkansas", "5th Arkansas", "6th Arkansas", "7th Arkansas", "8th Arkansas"],
        ["Swett's Mississippi Battery"]),
      B("Cleburne's 2nd Brigade", "Brig-Gen Patrick R. Cleburne", ["13th and 15th Arkansas", "2nd Tennessee", "35th Tennessee", "48th Tennessee"],
        [u("cw-art-how", "Calvert's Arkansas Battery (Helena Artillery)")], large="2nd Tennessee"),
      B("Johnson's 3rd Brigade", "Brig-Gen Bushrod R. Johnson",
        ["5th Confederate", "17th Tennessee", "23rd Tennessee", "25th Tennessee", "37th Tennessee", "44th Tennessee"],
        ["Darden's Mississippi Battery"]),
      B("Wood's 4th Brigade", "Brig-Gen Sterling A. M. Wood",
        ["16th Alabama", "33rd Alabama", "3rd Confederate", "15th Mississippi Sharpshooter Battalion", "32nd Mississippi", "33rd Mississippi"],
        [u("cw-art-12pdr", "Semple's Alabama Battery")])],
     ["Wood was wounded, and Cleburne was hit again, as he had been at Richmond in August, but stayed with his men."],
     [("Two companies of the 3rd Georgia Cavalry", "Wood's escort")]),
    ("wheeler", HARDEE_WING, "Wheeler's Cavalry Brigade", None,
     "Covering the army's left on the Lebanon road, Wheeler's troopers held off the head of Crittenden's corps all day, "
     "keeping a third of Buell's army out of the battle.",
     [(CAV, "Wheeler's Brigade", "Col Joseph Wheeler",
       [u("cw-cav-rc-s2", "1st Confederate Cavalry"), u("cw-cav-rc-s2", "6th Confederate Cavalry"), u("cw-cav-rc-s2", "8th Confederate Cavalry"),
        u("cw-cav-sbc-s2", "9th Tennessee Cavalry"), u("cw-cav-sbc-s2", "12th Tennessee Cavalry"),
        u("cw-art-how", "Section of Calvert's Arkansas Battery (Hanley)", options=["horse-artillery"])]),
      (CAV, "Allen's Regiments", "Col William Wirt Allen",
       [u("cw-cav-sbc-s2", "1st Alabama Cavalry"), u("cw-cav-sp-s2", "3rd Alabama Cavalry"), u("cw-cav-sbc-s2", "2nd Georgia Cavalry"),
        u("cw-cav-sbc-s2", "Smith's Georgia Cavalry Battalion"), u("cw-cav-rc-s2", "1st Kentucky Cavalry"), u("cw-cav-rc-s2", "6th Kentucky Cavalry")])],
     ["Wheeler's brigade had eleven regiments and battalions, more than a brigade can take, so it's built in two, the "
      "second under Col William Wirt Allen of the 1st Alabama, who was wounded. Its Commanding General is left unnamed.",
      "A force of cavalry alone can't field the large infantry regiment the 1862 list needs, which shows as a historical "
      "departure."], []),
]

west_battle(PERRYVILLE, US, UW, PERRYVILLE_UNION, [DIVISION, ARMS, PV_GUNS])
west_battle(PERRYVILLE, CS, CW, PERRYVILLE_CONF, [DIVISION, WEST_ARMS, PV_GUNS])

PERRYVILLE_GREEN = {
    "perryville-rousseau": "Col Leonard A. Harris", "perryville-jackson": "Col George P. Webster",
    "perryville-sheridan": "Lt-Col Bernard Laiboldt", "perryville-mitchell": "Col William W. Caldwell",
    "perryville-schoepf": "Col Moses B. Walker",
    "perryville-cheatham": "Brig-Gen Preston Smith", "perryville-anderson": "Col Samuel Powel",
    "perryville-buckner": "Brig-Gen St. John R. Liddell", "perryville-wheeler": None,
}

# ================================================================ Fredericksburg, 13 December 1862

BURNSIDE = "Burnside's Army of the Potomac"
FIRST_CORPS = f"Longstreet's First Corps, {LEE}"
SECOND_CORPS = f"Jackson's Second Corps, {LEE}"
ONE_BATTERY = "A brigade takes only one battery"

FREDERICKSBURG = {
    "id": "fredericksburg", "name": "Fredericksburg", "date": "13 December 1862", "campaign": ACW,
    "summary": "Burnside, given the Army of the Potomac after McClellan, meant to cross the Rappahannock at Fredericksburg "
               "and race Lee to Richmond, but his pontoon bridges came weeks late, and by the time they were laid, under "
               "the fire of Barksdale's Mississippians in the town, Lee's whole army held the heights behind it. On the "
               "13th Franklin's grand division attacked Jackson's line on Prospect Hill to the south, and Meade's "
               "Pennsylvanians broke through an unguarded marsh before Early's counter-attack threw them back. In the "
               "town, Sumner's and Hooker's divisions marched out one after another across the open ground below Marye's "
               "Heights, where Cobb's Georgians stood four deep behind a stone wall with the guns above them; fourteen "
               "charges failed, none reaching the wall. Burnside lost some 12,600 men to Lee's 5,300, and withdrew across "
               "the river two nights later.",
    "sources": [wiki("Battle_of_Fredericksburg_order_of_battle:_Union", "Battle of Fredericksburg order of battle: Union"),
                wiki("Battle_of_Fredericksburg_order_of_battle:_Confederate", "Battle of Fredericksburg order of battle: Confederate"),
                wiki("Battle_of_Fredericksburg", "Battle of Fredericksburg")],
    "forces": [
        east_us_force(
            "fredericksburg-meade", "Meade's 3rd Division", f"Pennsylvania Reserves, Reynolds's I Corps, {BURNSIDE}", "Maj-Gen George G. Meade",
            "Held up for an hour by Pelham's guns on its flank, it charged across the railroad at midday into a marshy wood "
            "left unguarded between Lane's and Archer's brigades and broke into Jackson's line on Prospect Hill. No support "
            "came, and Early's counter-attack drove it back across the plain; Jackson was killed and Sinclair wounded.",
            [("Sinclair's 1st Brigade", "Col William Sinclair",
              ["1st Pennsylvania Reserves", "2nd Pennsylvania Reserves", "6th Pennsylvania Reserves", "13th Pennsylvania Reserves (Bucktails)", "121st Pennsylvania"]),
             ("Magilton's 2nd Brigade", "Col Albert L. Magilton",
              ["3rd Pennsylvania Reserves", "4th Pennsylvania Reserves", "7th Pennsylvania Reserves", "8th Pennsylvania Reserves", "142nd Pennsylvania"]),
             ("Jackson's 3rd Brigade", "Brig-Gen C. Feger Jackson",
              ["5th Pennsylvania Reserves", "9th Pennsylvania Reserves", "10th Pennsylvania Reserves", "11th Pennsylvania Reserves", "12th Pennsylvania Reserves"])],
            ["Battery A, 1st Pennsylvania Light Artillery", "Battery B, 1st Pennsylvania Light Artillery", "Battery C, 5th US Artillery"],
            missing=[("Battery G, 1st Pennsylvania Light Artillery", ONE_BATTERY)]),
        east_us_force(
            "fredericksburg-gibbon", "Gibbon's 2nd Division", f"Reynolds's I Corps, {BURNSIDE}", "Brig-Gen John Gibbon",
            "Attacked on Meade's right into the woods held by Lane's North Carolinians, and broke in for a while beside "
            "the Pennsylvanians before it too was driven back. Gibbon was wounded, and Taylor took the division.",
            [("Root's 1st Brigade", "Col Adrian R. Root", ["16th Maine", "94th New York", "104th New York", "105th New York", "107th Pennsylvania"]),
             ("Lyle's 2nd Brigade", "Col Peter Lyle", ["12th Massachusetts", "26th New York", "90th Pennsylvania", "136th Pennsylvania"]),
             ("Taylor's 3rd Brigade", "Brig-Gen Nelson Taylor", ["13th Massachusetts", "83rd New York", "97th New York", "11th Pennsylvania", "88th Pennsylvania"])],
            ["2nd Maine Battery", "5th Maine Battery", "Thompson's Pennsylvania Battery"],
            missing=[("Battery F, 1st Pennsylvania Light Artillery", ONE_BATTERY)]),
        east_us_force(
            "fredericksburg-doubleday", "Doubleday's 1st Division", f"Reynolds's I Corps, {BURNSIDE}", "Brig-Gen Abner Doubleday",
            "Faced south along the Richmond Stage Road to guard Franklin's open flank against Stuart's cavalry and horse "
            "guns, it skirmished and duelled with Pelham's batteries all day but was never sent into the main attack. The "
            "24th Michigan, new to the Iron Brigade, had its first fight here.",
            [("Phelps's 1st Brigade", "Col Walter Phelps Jr",
              ["22nd New York", "24th New York", "30th New York", "84th New York (14th Brooklyn)",
               u("ue-inf-bl-s3", "2nd US Sharpshooters", options=["sharpshooter"])]),
             ("Gavin's 2nd Brigade", "Col James Gavin", ["7th Indiana", "76th New York", "95th New York", "56th Pennsylvania"]),
             ("Rogers's 3rd Brigade", "Col William F. Rogers", ["21st New York", "23rd New York", "35th New York", "80th New York"]),
             bde("ue-iron-brigade", "Meredith's Iron Brigade", "Brig-Gen Solomon Meredith",
                 [u("ue-iron-brigade-inf", r) for r in ["19th Indiana", "24th Michigan", "2nd Wisconsin", "6th Wisconsin", "7th Wisconsin"]]
                 + [u("ue-iron-brigade-bty", "Battery B, 4th US Artillery")])],
            ["1st New Hampshire Battery", "Battery L, 1st New York Light Artillery"],
            notes=["Meredith's brigade is the list's Iron Brigade, with its own Battery B, 4th US. Meredith was relieved "
                   "during the battle, and Col Lysander Cutler of the 6th Wisconsin took over.",
                   "The 2nd US Sharpshooters are Breech-loading Rifle Infantry and Sharpshooters."]),
        east_us_force(
            "fredericksburg-birney", "Birney's 1st Division", f"Stoneman's III Corps, {BURNSIDE}", "Brig-Gen David B. Birney",
            "Sent across to support Meade, it came up as the Pennsylvanians were driven out of the woods. Its guns and "
            "Ward's brigade, charging into the woods by the railroad, stopped Early's counter-attack.",
            [("Robinson's 1st Brigade", "Brig-Gen John C. Robinson",
              ["20th Indiana", "63rd Pennsylvania", "68th Pennsylvania", "105th Pennsylvania", "114th Pennsylvania", "141st Pennsylvania"]),
             ("Ward's 2nd Brigade", "Brig-Gen J. H. Hobart Ward",
              ["3rd Maine", "4th Maine", "38th New York", "40th New York", "57th Pennsylvania", "99th Pennsylvania"]),
             ("Berry's 3rd Brigade", "Brig-Gen Hiram G. Berry",
              ["17th Maine", "3rd Michigan", "5th Michigan", "1st New York", "37th New York", "101st New York"])],
            ["Battery E, 1st Rhode Island Light Artillery", "Batteries F and K, 3rd US Artillery"],
            missing=[("55th New York", "A brigade takes at most six regiments")]),
        east_us_force(
            "fredericksburg-french", "French's 3rd Division", f"Couch's II Corps, {BURNSIDE}", "Brig-Gen William H. French",
            "The first to attack Marye's Heights, at noon. Its brigades filed out of the town, crossed the millrace on "
            "the bridges under fire and went up the open slope into the volleys of Cobb's brigade behind the stone wall; "
            "none got within forty yards. Kimball was wounded leading the first line.",
            [("Kimball's 1st Brigade", "Brig-Gen Nathan Kimball",
              ["14th Indiana", "24th New Jersey", "28th New Jersey", "4th Ohio", "8th Ohio", "7th West Virginia"]),
             ("Palmer's 2nd Brigade", "Col Oliver H. Palmer", ["14th Connecticut", "108th New York", "130th Pennsylvania"]),
             ("Andrews's 3rd Brigade", "Col John W. Andrews", ["1st Delaware", "4th New York", "10th New York", "132nd Pennsylvania"])],
            ["Battery G, 1st New York Light Artillery", "Battery G, 1st Rhode Island Light Artillery"]),
        east_us_force(
            "fredericksburg-hancock", "Hancock's 1st Division", f"Couch's II Corps, {BURNSIDE}", "Brig-Gen Winfield S. Hancock",
            "Followed French up the slope. Zook's brigade, then the Irish Brigade with sprigs of green box in their caps, "
            "then Caldwell's, each got a little nearer the wall before going to ground; the division lost over two "
            "thousand men, two in every five.",
            [("Zook's 3rd Brigade", "Col Samuel K. Zook",
              ["27th Connecticut", "2nd Delaware", "52nd New York", "57th New York", "66th New York", "53rd Pennsylvania"]),
             bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-rm", "28th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York"),
                  u("ue-irish-brigade-sb", "116th Pennsylvania")]),
             ("Caldwell's 1st Brigade", "Brig-Gen John C. Caldwell",
              ["5th New Hampshire", "7th New York", "61st New York", "64th New York", "81st Pennsylvania", "145th Pennsylvania"])],
            ["Battery B, 1st New York Light Artillery", None, "Battery C, 4th US Artillery"],
            notes=["Meagher's brigade is the list's Irish Brigade. Caldwell was wounded."]),
        east_us_force(
            "fredericksburg-howard", "Howard's 2nd Division", f"Couch's II Corps, {BURNSIDE}", "Brig-Gen Oliver O. Howard",
            "Hall's brigade crossed the river in the pontoon boats on the 11th and cleared Barksdale's Mississippians out "
            "of the town street by street. On the 13th the division followed Hancock towards Marye's Heights, and got no "
            "further than the rest.",
            [("Sully's 1st Brigade", "Brig-Gen Alfred Sully", ["19th Maine", "15th Massachusetts", "1st Minnesota", "34th New York", "82nd New York"]),
             ("Owen's Philadelphia Brigade", "Col Joshua T. Owen", ["69th Pennsylvania", "71st Pennsylvania", "72nd Pennsylvania", "106th Pennsylvania"]),
             ("Hall's 3rd Brigade", "Col Norman J. Hall",
              ["19th Massachusetts", "20th Massachusetts", "7th Michigan", "42nd New York", "59th New York", "127th Pennsylvania"])],
            ["Battery A, 1st Rhode Island Light Artillery", None, "Battery B, 1st Rhode Island Light Artillery"],
            notes=["Hall was wounded, and Col William R. Lee took his brigade."],
            missing=[("Massachusetts and Minnesota sharpshooter companies", "Single companies")]),
        east_us_force(
            "fredericksburg-sturgis", "Sturgis's 2nd Division", f"Willcox's IX Corps, {BURNSIDE}", "Brig-Gen Samuel D. Sturgis",
            "Attacked on the left of French and Hancock towards the southern end of the stone wall, where Ferrero's "
            "brigade lay pinned on the slope until dark.",
            [("Nagle's 1st Brigade", "Brig-Gen James Nagle",
              ["2nd Maryland", "6th New Hampshire", "9th New Hampshire", "48th Pennsylvania", "7th Rhode Island", "12th Rhode Island"]),
             ("Ferrero's 2nd Brigade", "Brig-Gen Edward Ferrero",
              ["21st Massachusetts", "35th Massachusetts", "11th New Hampshire", "51st New York", "51st Pennsylvania"])],
            ["Battery L, 2nd New York Light Artillery", "Durell's Pennsylvania Battery"],
            missing=[("Battery D, 1st Rhode Island, and Battery E, 4th US", ONE_BATTERY)]),
        east_us_force(
            "fredericksburg-getty", "Getty's 3rd Division", f"Willcox's IX Corps, {BURNSIDE}", "Brig-Gen George W. Getty",
            "The last to go in on Sumner's front, it attacked in the dusk across the railroad cut towards the foot of "
            "Marye's Heights, and was stopped short of the wall.",
            [("Hawkins's 1st Brigade", "Col Rush C. Hawkins",
              ["10th New Hampshire", "13th New Hampshire", "25th New Jersey", "9th New York (Hawkins's Zouaves)", "89th New York", "103rd New York"]),
             ("Harland's 2nd Brigade", "Col Edward Harland",
              ["8th Connecticut", "11th Connecticut", "15th Connecticut", "16th Connecticut", "21st Connecticut", "4th Rhode Island"])],
            ["Battery E, 2nd US Artillery", "Battery A, 5th US Artillery"]),
        east_us_force(
            "fredericksburg-griffin", "Griffin's 1st Division", f"Butterfield's V Corps, {BURNSIDE}", "Brig-Gen Charles Griffin",
            "Sent up the slope in the afternoon, its brigades went to ground short of the wall like those before them. "
            "The 20th Maine, in its first battle, lay on the field among the dead through the night and the next day.",
            [("Barnes's 1st Brigade", "Col James Barnes",
              ["2nd Maine", "18th Massachusetts", "22nd Massachusetts", "1st Michigan", "13th New York", "118th Pennsylvania"]),
             ("Sweitzer's 2nd Brigade", "Col Jacob B. Sweitzer",
              ["9th Massachusetts", "32nd Massachusetts", "4th Michigan", "14th New York", "62nd Pennsylvania",
               u("ue-inf-bl-s3", "1st US Sharpshooters", options=["sharpshooter"])]),
             ("Stockton's 3rd Brigade", "Col T. B. W. Stockton",
              ["20th Maine", "16th Michigan", "12th New York", "17th New York", "44th New York", "83rd Pennsylvania"])],
            ["3rd Massachusetts Battery", "5th Massachusetts Battery", "Battery C, 1st Rhode Island Light Artillery"],
            notes=["Berdan's 1st US Sharpshooters, attached to the division, go with Sweitzer's brigade as Breech-loading "
                   "Rifle Infantry and Sharpshooters."],
            missing=[("25th New York", "A brigade takes at most six regiments"),
                     ("Battery D, 5th US Artillery", ONE_BATTERY),
                     ("Massachusetts and Michigan sharpshooter companies", "Single companies")]),
        east_us_force(
            "fredericksburg-humphreys", "Humphreys's 3rd Division", f"Butterfield's V Corps, {BURNSIDE}", "Brig-Gen Andrew A. Humphreys",
            "Its new Pennsylvania regiments made the last charge of the day at dusk with the bayonet, ordered not to stop "
            "and fire, Humphreys riding at their head; they came within fifty yards of the wall.",
            [("Tyler's 1st Brigade", "Brig-Gen Erastus B. Tyler", ["91st Pennsylvania", "126th Pennsylvania", "129th Pennsylvania", "134th Pennsylvania"]),
             ("Allabach's 2nd Brigade", "Col Peter H. Allabach", ["123rd Pennsylvania", "131st Pennsylvania", "133rd Pennsylvania", "155th Pennsylvania"])],
            ["Battery C, 1st New York Light Artillery", "Batteries E and G, 1st US Artillery"]),
        east_us_force(
            "fredericksburg-sykes", "Sykes's 2nd Division", f"Butterfield's V Corps, {BURNSIDE}", "Maj-Gen George Sykes",
            "Crossed at dusk to relieve the broken attackers below Marye's Heights. The Regulars lay flat on the slope "
            "through the 14th, pinned by Confederate marksmen, until withdrawn the next night.",
            [bde("ue-union-regulars", "Buchanan's 1st Brigade", "Lt-Col Robert C. Buchanan",
                 [u("ue-union-regulars-inf", r) for r in ["3rd US Infantry", "4th US Infantry", "12th US Infantry (two battalions)",
                                                          "14th US Infantry (two battalions)"]]),
             ("Andrews's 2nd Brigade", "Maj George L. Andrews",
              [u("ue-inf-rm-s3", r) for r in ["1st and 2nd US Infantry", "6th US Infantry", "7th US Infantry", "10th US Infantry",
                                              "11th US Infantry", "17th and 19th US Infantry"]]),
             ("Warren's 3rd Brigade", "Brig-Gen Gouverneur K. Warren", ["5th New York (Duryée's Zouaves)", "140th New York", "146th New York"])],
            [None, "Battery L, 1st Ohio Light Artillery", "Battery I, 5th US Artillery"],
            notes=["Buchanan's brigade is the list's Union Regulars; its six battalions are four regiments here. Andrews's "
                   "Regulars are Rifled Musket Infantry at Stamina 3."]),
    ],
}

FREDERICKSBURG["forces"] += [
    east_cs_force(
        "fredericksburg-ap-hill", "A. P. Hill's Light Division", SECOND_CORPS, "Maj-Gen Ambrose P. Hill",
        "Held Jackson's front line along the railroad below Prospect Hill. Six hundred yards of marshy wood between "
        "Lane's and Archer's brigades were left unguarded, and Meade's men broke through it, overrunning Gregg's brigade, "
        "resting behind with its arms stacked; Gregg was mortally wounded before Early's men sealed the break.",
        [("Brockenbrough's Brigade", "Col John M. Brockenbrough", ["40th Virginia", "47th Virginia", "55th Virginia", "22nd Virginia Battalion"], "Branch Artillery"),
         ("Gregg's Brigade", "Brig-Gen Maxcy Gregg",
          ["1st South Carolina", "1st South Carolina Rifles (Orr's)", "12th South Carolina", "13th South Carolina", "14th South Carolina"], "Crenshaw Battery"),
         ("Thomas's Brigade", "Brig-Gen Edward L. Thomas", ["14th Georgia", "35th Georgia", "45th Georgia", "49th Georgia"], "Fredericksburg Artillery"),
         ("Lane's Brigade", "Brig-Gen James H. Lane",
          ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"], "Letcher Artillery"),
         ("Archer's Brigade", "Brig-Gen James J. Archer",
          ["5th Alabama Battalion", "19th Georgia", "1st Tennessee (Provisional Army)", "7th Tennessee", "14th Tennessee"], "Pee Dee Artillery"),
         ("Pender's Brigade", "Brig-Gen William D. Pender",
          ["13th North Carolina", "16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina"], "Purcell Artillery (Pegram)")],
        notes=["Pender was wounded."],
        missing=[("Johnson's Virginia Battery", ONE_BATTERY)]),
    east_cs_force(
        "fredericksburg-early", "Ewell's Division", SECOND_CORPS, "Brig-Gen Jubal A. Early",
        "In Jackson's second line, it charged into the gap Meade had made. Atkinson's Georgians drove the Pennsylvanians "
        "out of the woods and on across the railroad into the open plain, until Birney's guns and infantry stopped them.",
        [("Lawton's Brigade", "Col Edmund N. Atkinson",
          ["13th Georgia", "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"], "Charlottesville Artillery"),
         ("Trimble's Brigade", "Col Robert F. Hoke",
          ["15th Alabama", "12th Georgia", "21st Georgia", "21st North Carolina", "1st North Carolina Battalion"], "Chesapeake Artillery"),
         ("Early's Brigade", "Col James A. Walker",
          ["13th Virginia", "25th Virginia", "31st Virginia", "44th Virginia", "49th Virginia", "52nd Virginia"], "Courtney Artillery"),
         ("Hays's Louisiana Brigade", "Brig-Gen Harry T. Hays",
          ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana"], "1st Maryland Battery")],
        notes=["Early led Ewell's division while Ewell recovered from the loss of his leg. Atkinson was wounded and taken "
               "in the counter-attack."],
        missing=[("58th Virginia", "A brigade takes at most six regiments"),
                 ("Louisiana Guard and Staunton Artilleries", ONE_BATTERY)]),
    east_cs_force(
        "fredericksburg-taliaferro", "Jackson's Division", SECOND_CORPS, "Brig-Gen William B. Taliaferro",
        "In Jackson's reserve line on Prospect Hill, its brigades moved up behind A. P. Hill's and Early's when Meade broke "
        "through, and held the front through the 14th.",
        [stonewall("Brig-Gen Elisha F. Paxton", ["2nd Virginia", "4th Virginia", "5th Virginia"], ["27th Virginia", "33rd Virginia"],
                   "Alleghany Artillery (Carpenter's)"),
         foot_cavalry("Jones's Brigade", "Brig-Gen John R. Jones", ["21st Virginia", "42nd Virginia", "48th Virginia"], ["1st Virginia Battalion"]),
         ("Taliaferro's Brigade", "Col Edward T. H. Warren",
          ["47th Alabama", "48th Alabama", "10th Virginia", "23rd Virginia", "37th Virginia"], "Danville Artillery"),
         ("Starke's Brigade", "Col Edmund Pendleton",
          ["1st Louisiana", "2nd Louisiana", "10th Louisiana", "14th Louisiana", "15th Louisiana", "Coppens's Louisiana Zouave Battalion"],
          "Hampden Artillery")],
        notes=["Paxton's is the list's Stonewall Brigade, and Jones's Virginians its Foot Cavalry."],
        missing=[("Lee Artillery and 2nd Rockbridge Battery", ONE_BATTERY)]),
    east_cs_force(
        "fredericksburg-dh-hill", "D. H. Hill's Division", SECOND_CORPS, "Maj-Gen Daniel H. Hill",
        "Jackson's last division to come in, it marched up from Port Royal through the night and stood in the third line "
        "by Hamilton's Crossing on the 13th; only its guns, firing on Franklin's left, were much engaged.",
        [("Rodes's Brigade", "Brig-Gen Robert E. Rodes", ["3rd Alabama", "5th Alabama", "6th Alabama", "12th Alabama", "26th Alabama"], "Hardaway's Alabama Battery"),
         ("Doles's Brigade", "Brig-Gen George Doles", ["4th Georgia", "44th Georgia", "1st North Carolina", "3rd North Carolina"], "Jeff Davis Artillery"),
         ("Colquitt's Brigade", "Brig-Gen Alfred H. Colquitt", ["13th Alabama", "6th Georgia", "23rd Georgia", "27th Georgia", "28th Georgia"], "King William Artillery"),
         ("Iverson's Brigade", "Brig-Gen Alfred Iverson Jr", ["5th North Carolina", "12th North Carolina", "20th North Carolina", "23rd North Carolina"], "Morris Artillery"),
         ("Ramseur's Brigade", "Col Bryan Grimes", ["2nd North Carolina", "4th North Carolina", "14th North Carolina", "30th North Carolina"], "Orange Artillery")],
        missing=[("Goochland Artillery", ONE_BATTERY)]),
    east_cs_force(
        "fredericksburg-mclaws", "McLaws's Division", FIRST_CORPS, "Maj-Gen Lafayette McLaws",
        "Barksdale's Mississippians fired on the engineers laying the pontoon bridges from the riverside houses through "
        "most of the 11th. On the 13th Cobb's brigade, behind the stone wall of the sunken road below Marye's Heights, "
        "threw back charge after charge; Cobb was mortally wounded, and Kershaw brought his brigade down to the wall.",
        [("Barksdale's Brigade", "Brig-Gen William Barksdale", ["13th Mississippi", "17th Mississippi", "18th Mississippi", "21st Mississippi"],
          "1st Richmond Howitzers (McCarthy)"),
         ("Cobb's Brigade", "Brig-Gen Thomas R. R. Cobb", ["16th Georgia", "18th Georgia", "24th Georgia", "Cobb's Legion", "Phillips's Legion"],
          "Troup Artillery"),
         ("Kershaw's Brigade", "Brig-Gen Joseph B. Kershaw",
          ["2nd South Carolina", "3rd South Carolina", "7th South Carolina", "8th South Carolina", "15th South Carolina", "3rd South Carolina Battalion"],
          "Manly's North Carolina Battery"),
         ("Semmes's Brigade", "Brig-Gen Paul J. Semmes", ["10th Georgia", "50th Georgia", "51st Georgia", "53rd Georgia"], "Read's Georgia Battery")]),
    east_cs_force(
        "fredericksburg-ransom", "Ransom's Division", FIRST_CORPS, "Brig-Gen Robert Ransom Jr",
        "Its North Carolinians held the crest of Marye's Heights behind Cobb's men, and went down to the stone wall to "
        "thicken the line, firing over the Georgians' heads; Cooke was wounded.",
        [("Ransom's Brigade", "Brig-Gen Robert Ransom Jr", ["24th North Carolina", "25th North Carolina", "35th North Carolina", "49th North Carolina"],
          "Branch's Virginia Battery"),
         ("Cooke's Brigade", "Brig-Gen John R. Cooke", ["15th North Carolina", "27th North Carolina", "46th North Carolina", "48th North Carolina"],
          "Cooper's Virginia Battery")],
        notes=["Ransom led his own brigade as well as the division."]),
    east_cs_force(
        "fredericksburg-rh-anderson", "R. H. Anderson's Division", FIRST_CORPS, "Maj-Gen Richard H. Anderson",
        "On the heights above the town north of Marye's Heights, on the Confederate left, it was hardly engaged on the "
        "13th, though Perry's Floridians had fought the bridge-builders at the upper crossing on the 11th.",
        [("Wilcox's Brigade", "Brig-Gen Cadmus M. Wilcox", ["8th Alabama", "9th Alabama", "10th Alabama", "11th Alabama", "14th Alabama"], "Donaldsonville Artillery"),
         ("Mahone's Brigade", "Brig-Gen William Mahone", ["6th Virginia", "12th Virginia", "16th Virginia", "41st Virginia", "61st Virginia"], "Huger's Virginia Battery"),
         ("Featherston's Brigade", "Brig-Gen Winfield S. Featherston", ["12th Mississippi", "16th Mississippi", "19th Mississippi", "48th Mississippi"], "Lewis's Virginia Battery"),
         ("Wright's Brigade", "Brig-Gen Ambrose R. Wright", ["3rd Georgia", "22nd Georgia", "48th Georgia", "2nd Georgia Battalion"], "Norfolk Light Artillery Blues"),
         ("Perry's Florida Brigade", "Brig-Gen Edward A. Perry", ["2nd Florida", "5th Florida", "8th Florida"], None)]),
    east_cs_force(
        "fredericksburg-hood", "Hood's Division", FIRST_CORPS, "Maj-Gen John B. Hood",
        "Holding the centre by Deep Run between Longstreet's corps and Jackson's, it sent Law's brigade into the "
        "counter-attack against Meade's broken division, driving the Federals back to the railroad.",
        [("Law's Brigade", "Brig-Gen Evander M. Law",
          ["4th Alabama", "44th Alabama", "6th North Carolina", "54th North Carolina", "57th North Carolina"], "Rowan Artillery"),
         bde("ce-texas-brigade", "Robertson's Texas Brigade", "Brig-Gen Jerome B. Robertson",
             [u("ce-texas-brigade-sb", "3rd Arkansas"), u("ce-texas-brigade-rm", "1st Texas"),
              u("ce-texas-brigade-rm", "4th Texas"), u("ce-texas-brigade-rm", "5th Texas")]),
         ("G. T. Anderson's Brigade", "Brig-Gen George T. Anderson",
          ["1st Georgia Regulars", "7th Georgia", "8th Georgia", "9th Georgia", "11th Georgia"], "German Artillery"),
         ("Toombs's Brigade", "Col Henry L. Benning", ["2nd Georgia", "15th Georgia", "17th Georgia", "20th Georgia"], "Palmetto Light Artillery")],
        notes=["Robertson's brigade is the list's Texas Brigade."]),
    acw_force(
        "fredericksburg-artillery", CE, "Longstreet's Artillery", FIRST_CORPS, CS,
        "The Washington Artillery's guns on Marye's Heights and Alexander's battalion beside them swept the open plain "
        "below the town. Before the battle Alexander told Longstreet that once his guns opened not even a chicken could "
        "cross that field alive.",
        [cs_artillery("The Washington Artillery", "Col James B. Walton",
                      ["Washington Artillery, 1st Company", "Washington Artillery, 2nd Company", "Washington Artillery, 3rd Company",
                       "Washington Artillery, 4th Company"],
                      ["ce-art-12pdr", "ce-art-how-32", "ce-art-how-32", "ce-art-6pdr"]),
         cs_artillery("Alexander's Battalion", "Lt-Col E. Porter Alexander",
                      ["Bedford Artillery", "Bath Battery (Eubank)", "Madison Light Artillery", "Parker's Battery", "Brooks Artillery", "Ashland Artillery"])],
        None,
        notes=["Longstreet's two reserve battalions are a force here, its Commanding General unnamed. A force of guns "
               "alone is far over the list's share of batteries, which shows as a historical departure.",
               "The orders of battle don't give the guns: Alexander's battalion is mostly 6 pdrs with two 3\" Rifle "
               "batteries, and the Washington Artillery its Napoleons and howitzers."],
        period="1862",
        missing=[("Pendleton's Reserve Artillery", "Spread along the heights in batteries and sections")]),
    acw_force(
        "fredericksburg-stuart", CE, "Stuart's Cavalry", LEE, CS,
        "Covered Jackson's right towards the Massaponax. Pelham, with two guns, held up the whole of Meade's advance for "
        "nearly an hour from a crossroads on the Federal flank, until ordered back; Lee called him gallant.",
        [stuart_bde("Fitzhugh Lee's Brigade", "Brig-Gen Fitzhugh Lee", ["3rd Virginia Cavalry"],
                    ["1st Virginia Cavalry", "2nd Virginia Cavalry", "4th Virginia Cavalry", "5th Virginia Cavalry"]),
         stuart_bde("W. H. F. Lee's Brigade", "Brig-Gen W. H. F. Lee", ["2nd North Carolina Cavalry", "15th Virginia Cavalry"],
                    ["9th Virginia Cavalry", "10th Virginia Cavalry", "13th Virginia Cavalry"]),
         bde("ce-artillery-brigade", "Pelham's Horse Artillery", "Maj John Pelham",
             [u("ce-art-12pdr", "Henry's Virginia Battery", options=["horse-artillery"]),
              u("ce-art-6pdr", "Breathed's Virginia Battery", options=["horse-artillery"])])],
        "Maj-Gen J. E. B. Stuart",
        notes=["Stuart's brigades are the list's Stuart's Elite Cavalry, which take no battery, so Pelham's batteries are "
               "an artillery battalion beside them. The list allows two horse batteries; Henry's had the Napoleon Pelham "
               "fought with."],
        period="1862",
        missing=[("Hampton's and W. E. Jones's brigades", "Hampton's was raiding towards Dumfries, Jones's in the Shenandoah"),
                 ("Chew's, Hart's and Moorman's horse batteries", "The list allows only two horse batteries")]),
]

FREDERICKSBURG_GREEN = {
    "fredericksburg-meade": {"Col Albert L. Magilton": 7}, "fredericksburg-gibbon": {"Col Peter Lyle": 7},
    "fredericksburg-doubleday": {"Col William F. Rogers": 7}, "fredericksburg-birney": {"Brig-Gen John C. Robinson": 7},
    "fredericksburg-french": {"Col Oliver H. Palmer": 7}, "fredericksburg-hancock": {"Brig-Gen John C. Caldwell": 7},
    "fredericksburg-howard": {"Col Joshua T. Owen": 7}, "fredericksburg-sturgis": {"Brig-Gen James Nagle": 7},
    "fredericksburg-getty": {"Col Rush C. Hawkins": 7}, "fredericksburg-griffin": {"Col Jacob B. Sweitzer": 7},
    "fredericksburg-humphreys": {"Col Peter H. Allabach": 7}, "fredericksburg-sykes": {"Maj George L. Andrews": 7},
}

# ================================================================ Stones River, 31 December 1862 – 2 January 1863

CUMBERLAND = "Rosecrans's Army of the Cumberland"
SR_RIGHT = f"McCook's Right Wing, {CUMBERLAND}"
SR_CENTER = f"Thomas's Centre, {CUMBERLAND}"
SR_LEFT = f"Crittenden's Left Wing, {CUMBERLAND}"
SR_POLK = "Polk's Corps, Bragg's Army of Tennessee"
SR_HARDEE = "Hardee's Corps, Bragg's Army of Tennessee"

STONES_RIVER = {
    "id": "stones-river", "name": "Stones River (Murfreesboro)", "date": "31 December 1862 – 2 January 1863", "campaign": ACW,
    "summary": "Rosecrans marched out of Nashville after Christmas to meet Bragg's army at Murfreesboro. Each general "
               "planned to strike the other's right at dawn on the last day of the year, and Bragg struck first: Hardee's "
               "divisions fell on McCook's wing at breakfast and rolled it back three miles to the Nashville Pike. "
               "Sheridan's division held in the cedars until its ammunition ran out, all three of its brigade commanders "
               "killed, and Hazen's brigade held the Round Forest, Hell's Half Acre, while Rosecrans rode the field "
               "building a new line along the pike. After a quiet New Year's Day, Bragg sent Breckinridge's division "
               "against the hill east of the river on 2 January; it took the hill, then was shattered by fifty-eight guns "
               "massed across the river. Bragg withdrew to Tullahoma, after losses in proportion to the armies' size "
               "among the heaviest of the war.",
    "sources": [wiki("Battle_of_Stones_River_order_of_battle:_Union", "Battle of Stones River order of battle: Union"),
                wiki("Battle_of_Stones_River_order_of_battle:_Confederate", "Battle of Stones River order of battle: Confederate"),
                wiki("Battle_of_Stones_River", "Battle of Stones River")],
    "forces": [],
}

STONES_RIVER_UNION = [
    ("davis", SR_RIGHT, "Davis's 1st Division", "Brig-Gen Jefferson C. Davis",
     "In the centre of McCook's line, it was struck soon after Johnson's division had broken on its right, and its "
     "brigades fell back from one position to the next through the cedars to the Nashville Pike.",
     [B("Post's 1st Brigade", "Col P. Sidney Post", ["59th Illinois", "74th Illinois", "75th Illinois", "22nd Indiana"], ["5th Wisconsin Battery"]),
      B("Carlin's 2nd Brigade", "Col William P. Carlin", ["21st Illinois", "38th Illinois", "101st Ohio", "15th Wisconsin"], ["2nd Minnesota Battery"]),
      B("Woodruff's 3rd Brigade", "Col William E. Woodruff", ["25th Illinois", "35th Illinois", "81st Indiana"], ["8th Wisconsin Battery"])],
     ["The division's batteries are with the brigades they served."],
     [("Escort companies of the 15th Illinois and 2nd Kentucky Cavalry", "Single companies")]),
    ("johnson", SR_RIGHT, "Johnson's 2nd Division", "Brig-Gen Richard W. Johnson",
     "On the far right of the army, its men were cooking breakfast with many of the horses away at water when McCown's "
     "and Cleburne's divisions burst out of the fog. Willich was captured, Kirk mortally wounded, and the division "
     "driven back in rout.",
     [B("Willich's 1st Brigade", "Brig-Gen August Willich", ["89th Illinois", "32nd Indiana", "39th Indiana", "15th Ohio", "49th Ohio"],
        ["Battery A, 1st Ohio Light Artillery"]),
      B("Kirk's 2nd Brigade", "Brig-Gen Edward N. Kirk", ["34th Illinois", "79th Illinois", "29th Indiana", "30th Indiana", "77th Pennsylvania"],
        ["Battery E, 1st Ohio Light Artillery"]),
      B("Baldwin's 3rd Brigade", "Col Philemon P. Baldwin", ["6th Indiana", "5th Kentucky", "1st Ohio", "93rd Ohio"], ["5th Indiana Battery"])],
     ["Willich was taken and Kirk mortally wounded in the first attack."],
     [("3rd Indiana Cavalry (four companies)", "A single cavalry regiment: a cavalry brigade needs two")]),
    ("sheridan", SR_RIGHT, "Sheridan's 3rd Division", "Brig-Gen Philip H. Sheridan",
     "Sheridan had his men up and ready before dawn. They threw back three attacks, then held a salient in the cedars "
     "beside Negley until their cartridges ran out, buying the time Rosecrans needed; Sill, Schaefer and Roberts were "
     "all killed.",
     [B("Sill's 1st Brigade", "Brig-Gen Joshua W. Sill", ["36th Illinois", "88th Illinois", "21st Michigan", "24th Wisconsin"], ["4th Indiana Battery"]),
      B("Schaefer's 2nd Brigade", "Col Frederick Schaefer", ["44th Illinois", "73rd Illinois", "2nd Missouri", "15th Missouri"],
        ["Battery G, 1st Missouri Light Artillery"]),
      B("Roberts's 3rd Brigade", "Col George W. Roberts", ["22nd Illinois", "27th Illinois", "42nd Illinois", "51st Illinois"],
        ["Battery C, 1st Illinois Light Artillery"])],
     ["All three brigade commanders were killed on the 31st; Greusel, Laiboldt and Bradley took over."],
     [("Company L, 2nd Kentucky Cavalry", "A single company")]),
    ("rousseau", SR_CENTER, "Rousseau's 1st Division", "Maj-Gen Lovell H. Rousseau",
     "Sent into the cedars to shore up the broken right, it was driven out with Negley's division; Shepherd's Regulars "
     "covered the withdrawal to the pike, losing a third of their men, and the guns massed on the open ground behind "
     "stopped the pursuit.",
     [B("Scribner's 1st Brigade", "Col Benjamin F. Scribner", ["38th Indiana", "2nd Ohio", "33rd Ohio", "94th Ohio", "10th Wisconsin"]),
      B("Beatty's 2nd Brigade", "Col John Beatty", ["42nd Indiana", "88th Indiana", "15th Kentucky", "3rd Ohio"],
        ["Battery A, 1st Michigan Light Artillery"]),
      B("Starkweather's 3rd Brigade", "Col John C. Starkweather", ["24th Illinois", "79th Pennsylvania", "1st Wisconsin", "21st Wisconsin"],
        ["Battery A, Kentucky Light Artillery"]),
      bde("uw-infantry-brigade", "Shepherd's 4th Brigade", "Lt-Col Oliver L. Shepherd",
          [u("uw-inf-rm-s3", r) for r in ["15th US Infantry", "16th US Infantry", "18th US Infantry (1st Battalion)",
                                          "18th US Infantry (2nd Battalion)", "19th US Infantry"]]
          + [u("uw-art-6pdr", "Battery H, 5th US Artillery")])],
     ["Shepherd's Regulars are Rifled Musket Infantry at Stamina 3; their battalions are regiments here."],
     [("2nd Kentucky Cavalry (six companies)", "A single cavalry regiment: a cavalry brigade needs two")]),
    ("negley", SR_CENTER, "Negley's 2nd Division", "Brig-Gen James S. Negley",
     "Beside Sheridan in the cedars on the 31st, it held until outflanked and had to cut its way back to the pike. On "
     "2 January Miller's brigade led the counter-attack across the river that drove Breckinridge's broken division "
     "from the hill.",
     [B("Spears's 1st Brigade", "Brig-Gen James G. Spears", ["1st Tennessee", "2nd Tennessee", "14th Michigan", "85th Illinois"],
        ["10th Wisconsin Battery"]),
      B("Stanley's 2nd Brigade", "Col Timothy R. Stanley", ["19th Illinois", "11th Michigan", "18th Ohio", "69th Ohio"],
        ["Battery B, Kentucky Light Artillery"]),
      B("Miller's 3rd Brigade", "Col John F. Miller", ["37th Indiana", "21st Ohio", "74th Ohio", "78th Pennsylvania"],
        ["Battery G, 1st Ohio Light Artillery", "Battery M, 1st Ohio Light Artillery"], rifled=["21st Ohio"])],
     ["The division's batteries are shared out among its brigades. The 21st Ohio carried Colt revolving rifles; "
      "it's built as Rifled Musket Infantry."], []),
    ("wood", SR_LEFT, "Wood's 1st Division", "Brig-Gen Thomas J. Wood",
     "Massed on the left ready to cross the river and attack, it was turned about to meet the collapse on the right. "
     "Harker's brigade went to help stem the rout, and Wagner's held by the Round Forest beside Hazen; Wood was wounded.",
     [B("Hascall's 1st Brigade", "Brig-Gen Milo S. Hascall", ["100th Illinois", "58th Indiana", "3rd Kentucky", "26th Ohio"], ["8th Indiana Battery"]),
      B("Wagner's 2nd Brigade", "Col George D. Wagner", ["15th Indiana", "40th Indiana", "57th Indiana", "97th Ohio"], ["10th Indiana Battery"]),
      B("Harker's 3rd Brigade", "Col Charles G. Harker", ["51st Indiana", "73rd Indiana", "13th Michigan", "64th Ohio", "65th Ohio"], ["6th Ohio Battery"])],
     ["Wood was wounded on the 31st, and Hascall took the division."], []),
    ("palmer", SR_LEFT, "Palmer's 2nd Division", "Brig-Gen John M. Palmer",
     "At the hinge of the army's line by the railroad, Hazen's brigade held the Round Forest, Hell's Half Acre, against "
     "attack after attack by Chalmers's and Donelson's brigades through the 31st, the only part of the original line "
     "still held at nightfall.",
     [B("Cruft's 1st Brigade", "Brig-Gen Charles Cruft", ["31st Indiana", "1st Kentucky", "2nd Kentucky", "90th Ohio"], ["Battery B, 1st Ohio Light Artillery"]),
      B("Hazen's 2nd Brigade", "Col William B. Hazen", ["110th Illinois", "9th Indiana", "6th Kentucky", "41st Ohio"], ["Battery F, 1st Ohio Light Artillery"]),
      B("Grose's 3rd Brigade", "Col William Grose", ["84th Illinois", "36th Indiana", "23rd Kentucky", "6th Ohio", "24th Ohio"],
        ["Batteries H and M, 4th US Artillery"])], [], []),
    ("van-cleve", SR_LEFT, "Van Cleve's 3rd Division", "Brig-Gen Horatio P. Van Cleve",
     "Across the river on the 31st, it was called back to meet the rout. On 2 January it held the hill east of the river "
     "when Breckinridge's division attacked; it was driven back to the ford, and the Confederates following it were cut "
     "down by Mendenhall's massed guns.",
     [B("Beatty's 1st Brigade", "Col Samuel Beatty", ["79th Indiana", "9th Kentucky", "11th Kentucky", "19th Ohio"], ["7th Indiana Battery"]),
      B("Fyffe's 2nd Brigade", "Col James P. Fyffe", ["44th Indiana", "86th Indiana", "13th Ohio", "59th Ohio"], ["Battery B, Pennsylvania Light Artillery"]),
      B("Price's 3rd Brigade", "Col Samuel W. Price", ["35th Indiana", "8th Kentucky", "21st Kentucky", "51st Ohio", "99th Ohio"], ["3rd Wisconsin Battery"])],
     ["Van Cleve was wounded on the 31st, and Beatty took the division."], []),
    ("stanley", CUMBERLAND, "Stanley's Cavalry", "Brig-Gen David S. Stanley",
     "Its brigades fought Wharton's and Wheeler's troopers round the army's right and rear on the 31st, protecting the "
     "wagon trains on the Nashville Pike while Wheeler's raid burned others behind the army.",
     [(CAV, "Minty's 1st Brigade", "Col Robert H. G. Minty",
       [u("uw-cav-rc-s2", "3rd Kentucky Cavalry"), u("uw-cav-rc-s2", "4th Michigan Cavalry"), u("uw-cav-rc-s2", "7th Pennsylvania Cavalry")]),
      (CAV, "Zahm's 2nd Brigade", "Col Lewis Zahm",
       [u("uw-cav-sbc-s2", "1st Ohio Cavalry"), u("uw-cav-rc-s2", "3rd Ohio Cavalry"), u("uw-cav-rc-s2", "4th Ohio Cavalry")]),
      (CAV, "The Reserve Cavalry", "Col William B. Stokes",
       [u("uw-cav-rc-s2", "15th Pennsylvania Cavalry"), u("uw-cav-rc-s2", "1st Middle Tennessee Cavalry"),
        u("uw-cav-rc-s2", "2nd Tennessee Cavalry"), u("uw-cav-rc-s2", "4th US Cavalry")])],
     ["The reserve regiments and the 4th US Cavalry reported to Stanley directly; they're a brigade here under Stokes. "
      "The list allows one Smoothbore Carbine regiment; the rest are Rifled Carbine Cavalry."],
     [("Company M, 2nd Indiana Cavalry", "A single company"),
      ("Section of Battery D, 1st Ohio Light Artillery", "Two guns, too few for a battery")]),
    ("pioneers", CUMBERLAND, "The Pioneer Brigade", None,
     "Rosecrans's pioneers, picked men from every regiment, were posted on the knoll behind the Round Forest when the "
     "right collapsed. With the Chicago Board of Trade Battery they held their ground and threw back the Confederates "
     "pursuing the broken divisions.",
     [B("Morton's Pioneer Brigade", "Capt James St. Clair Morton", ["1st Pioneer Battalion", "2nd Pioneer Battalion", "3rd Pioneer Battalion"],
        ["Chicago Board of Trade Battery"])],
     ["The pioneers are built as infantry. Morton, an engineer captain, led the brigade; the force's Commanding General "
      "is left unnamed."], []),
]

STONES_RIVER_CONF = [
    ("cheatham", SR_POLK, "Cheatham's Division", "Maj-Gen Benjamin F. Cheatham",
     "Attacked the Federal centre in the cedars on the 31st after Hardee's divisions had struck the right; Maney's and "
     "Vaughan's brigades drove Sheridan from his salient, and Donelson's charged the Round Forest.",
     [B("Donelson's Brigade", "Brig-Gen Daniel S. Donelson", ["8th Tennessee", "16th Tennessee", "38th Tennessee", "51st Tennessee", "84th Tennessee"],
        ["Carnes's Tennessee Battery"]),
      B("Stewart's Brigade", "Brig-Gen Alexander P. Stewart", ["4th and 5th Tennessee", "19th Tennessee", "24th Tennessee", "31st and 33rd Tennessee"],
        [u("cw-art-3in", "Stanford's Mississippi Battery")]),
      B("Maney's Brigade", "Brig-Gen George E. Maney", ["1st and 27th Tennessee", "4th Tennessee (Provisional Army)", "6th and 9th Tennessee"],
        [u("cw-art-how", "Smith's Mississippi Battery (Turner)")], large="1st and 27th Tennessee"),
      B("Vaughan's Brigade", "Col Alfred J. Vaughan Jr",
        ["12th Tennessee", "13th Tennessee", "29th Tennessee", "47th Tennessee", "154th Tennessee", "9th Texas"], ["Scott's Tennessee Battery"])],
     ["Regiments consolidated after Perryville's losses are one regiment each. Vaughan led Preston Smith's brigade "
      "until Smith returned on 2 January."],
     [("Maney's and Allin's sharpshooter companies", "Single companies")]),
    ("withers", SR_POLK, "Withers's Division", "Maj-Gen Jones M. Withers",
     "In Bragg's front line on the 31st, it attacked Sheridan's and Negley's divisions in the cedars, while Chalmers's "
     "brigade, out of its trenches for the first time in days, was shot to pieces charging the Round Forest.",
     [B("Deas's Brigade", "Col John Q. Loomis",
        ["19th Alabama", "22nd Alabama", "25th Alabama", "26th Alabama", "39th Alabama", "1st Louisiana Regulars"],
        ["Robertson's Florida Battery"], large="1st Louisiana Regulars"),
      B("Chalmers's Brigade", "Brig-Gen James R. Chalmers",
        ["7th Mississippi", "9th Mississippi", "10th Mississippi", "41st Mississippi", "44th Mississippi (Blythe's)", "9th Mississippi Sharpshooter Battalion"],
        ["Garrity's Alabama Battery"]),
      B("Walthall's Brigade", "Brig-Gen J. Patton Anderson",
        ["45th Alabama", "24th Mississippi", "27th Mississippi", "29th Mississippi", "30th Mississippi", "39th North Carolina"], ["Barret's Missouri Battery"]),
      B("Manigault's Brigade", "Col Arthur M. Manigault", ["24th Alabama", "28th Alabama", "34th Alabama", "10th and 19th South Carolina"],
        ["Waters's Alabama Battery"])],
     ["Loomis was wounded and Coltart took Deas's brigade; Chalmers was wounded too. Anderson led Walthall's brigade "
      "while Walthall was sick."],
     [("17th Alabama Sharpshooter Battalion", "A brigade takes at most six regiments")]),
    ("breckinridge", SR_HARDEE, "Breckinridge's Division", "Maj-Gen John C. Breckinridge",
     "East of the river on the 31st, it sent Adams's and Jackson's brigades too late against the Round Forest. On "
     "2 January Bragg ordered it against the hill beyond the river; it drove Van Cleve's men off it, then followed them "
     "to the ford into the fire of fifty-eight guns and lost a third of its men in an hour. Hanson, of the Orphan "
     "Brigade, was mortally wounded.",
     [B("Adams's Brigade", "Brig-Gen Daniel W. Adams", ["32nd Alabama", "13th and 20th Louisiana", "16th and 25th Louisiana", "14th Louisiana Sharpshooter Battalion"],
        ["5th Company, Washington Artillery"]),
      B("Palmer's Brigade", "Col Joseph B. Palmer", ["18th Tennessee", "26th Tennessee", "28th Tennessee", "45th Tennessee"], ["Moses's Georgia Battery"]),
      B("Preston's Brigade", "Brig-Gen William Preston", ["1st and 3rd Florida", "4th Florida", "60th North Carolina", "20th Tennessee"],
        ["Wright's Tennessee Battery"]),
      B("Hanson's Orphan Brigade", "Brig-Gen Roger W. Hanson", ["41st Alabama", "2nd Kentucky", "4th Kentucky", "6th Kentucky", "9th Kentucky"],
        ["Cobb's Kentucky Battery"], large="4th Kentucky"),
      B("Jackson's Brigade", "Brig-Gen John K. Jackson", ["5th Georgia", "2nd Georgia Sharpshooter Battalion", "5th Mississippi", "8th Mississippi"],
        ["Pritchard's Georgia Battery"])],
     ["Pillow took over Palmer's brigade on 2 January. Jackson's brigade, independent, served with the division. "
      "Adams was wounded on the 31st."],
     [("Byrne's Kentucky Battery", "Army artillery, with the division on the 2nd"),
      ("Lumsden's Alabama Battery", ONE_BATTERY)]),
    ("cleburne", SR_HARDEE, "Cleburne's Division", "Maj-Gen Patrick R. Cleburne",
     "In Hardee's second line on the 31st, it came up on McCown's right as the attack swung north, and drove Johnson's "
     "and Davis's divisions back through the cedars almost to the Nashville Pike.",
     [B("Polk's Brigade", "Brig-Gen Lucius E. Polk", ["1st Arkansas", "13th and 15th Arkansas", "5th Confederate", "2nd Tennessee", "35th Tennessee"],
        [u("cw-art-how", "Helena Artillery")], large="2nd Tennessee"),
      B("Liddell's Brigade", "Brig-Gen St. John R. Liddell", ["2nd Arkansas", "5th Arkansas", "6th and 7th Arkansas", "8th Arkansas"],
        ["Swett's Mississippi Battery"]),
      B("Johnson's Brigade", "Brig-Gen Bushrod R. Johnson", ["17th Tennessee", "23rd Tennessee", "25th Tennessee", "37th Tennessee", "44th Tennessee"],
        ["Jefferson Artillery (Darden)"]),
      B("Wood's Brigade", "Brig-Gen Sterling A. M. Wood", ["16th Alabama", "33rd Alabama", "3rd Confederate", "45th Mississippi", "15th Mississippi Sharpshooter Battalion"],
        [u("cw-art-12pdr", "Semple's Alabama Battery")])],
     ["The batteries' guns aren't given here; the Helena Artillery and Semple's battery keep the howitzers and "
      "Napoleons they had at Perryville."], []),
    ("mccown", SR_HARDEE, "McCown's Division", "Maj-Gen John P. McCown",
     "On the far left of Bragg's line, it led the dawn attack out of the fog onto Johnson's camps, Ector's dismounted "
     "Texans and McNair's Arkansans overrunning the Federal batteries before the gunners could harness their teams; "
     "Rains was killed.",
     [B("Ector's Brigade", "Brig-Gen Mathew D. Ector",
        ["10th Texas Cavalry (dismounted)", "11th Texas Cavalry (dismounted)", "14th Texas Cavalry (dismounted)", "15th Texas Cavalry (dismounted)"],
        ["Douglas's Texas Battery"]),
      B("Rains's Brigade", "Brig-Gen James E. Rains", ["3rd Georgia Battalion", "9th Georgia Battalion", "29th North Carolina", "11th Tennessee"],
        ["Eufaula Light Artillery"]),
      B("McNair's Brigade", "Brig-Gen Evander McNair",
        ["1st Arkansas Mounted Rifles (dismounted)", "2nd Arkansas Mounted Rifles (dismounted)", "4th Arkansas", "30th Arkansas", "4th Arkansas Battalion"],
        ["Humphreys's Arkansas Battery"], large="4th Arkansas")],
     [DISMOUNTED, "McCown's division, of Kirby Smith's corps, served with Hardee's. McNair, sick, gave his brigade to Col "
      "Robert W. Harper on the morning of the 31st; Rains was killed and Vance took his."], []),
    ("wheeler", "Bragg's Army of Tennessee", "Wheeler's and Wharton's Cavalry", None,
     "Wheeler's brigade rode right round Rosecrans's army on 30 December, burning wagon trains at La Vergne. On the 31st "
     "Wharton's brigade swept round the Federal right with Hardee's attack and fell on the wagons and hospitals behind "
     "the Nashville Pike.",
     [(CAV, "Wheeler's Brigade", "Brig-Gen Joseph Wheeler",
       [u("cw-cav-sbc-s2", "1st Alabama Cavalry"), u("cw-cav-sbc-s2", "3rd Alabama Cavalry"), u("cw-cav-rc-s2", "51st Alabama Cavalry"),
        u("cw-cav-rc-s2", "8th Confederate Cavalry"), u("cw-cav-sbc-s2", "1st Tennessee Cavalry"), u("cw-cav-sp-s2", "Douglass's Tennessee Battalion"),
        u("cw-art-6pdr", "Wiggins's Arkansas Battery", options=["horse-artillery"])]),
      (CAV, "Wharton's Brigade", "Brig-Gen John A. Wharton",
       [u("cw-cav-rc-s2", "8th Texas Cavalry (Terry's Rangers)"), u("cw-cav-sbc-s2", "1st Confederate Cavalry"),
        u("cw-cav-sbc-s2", "3rd Confederate Cavalry"), u("cw-cav-sbc-s2", "2nd Georgia Cavalry"), u("cw-cav-sbc-s2", "4th Tennessee Cavalry"),
        u("cw-cav-sbc-s2", "14th Alabama Battalion"),
        u("cw-art-6pdr", "White's Tennessee Battery", options=["horse-artillery"])])],
     ["Wheeler, the army's chief of cavalry, led his own brigade; the force's Commanding General is left unnamed. The "
      "list allows one Shotguns and Pistols regiment.",
      "A force of cavalry alone can't field the large infantry regiment the 1862 list needs, which shows as a historical "
      "departure."],
     [("Holman's Tennessee Battalion", "A brigade takes at most six regiments"),
      ("Wharton's other regiments and battalions", "A brigade takes at most six regiments"),
      ("Buford's and Pegram's brigades", "Buford's rode with Wheeler, Pegram's watched the Confederate right; not built")]),
]

west_battle(STONES_RIVER, US, UW, STONES_RIVER_UNION, [DIVISION, ARMS, GUNS])
west_battle(STONES_RIVER, CS, CW, STONES_RIVER_CONF, [DIVISION, WEST_ARMS, GUNS])

STONES_RIVER_GREEN = {
    "stones-river-davis": "Col William E. Woodruff", "stones-river-johnson": "Col Philemon P. Baldwin",
    "stones-river-sheridan": "Col George W. Roberts", "stones-river-rousseau": "Col Benjamin F. Scribner",
    "stones-river-negley": "Col Timothy R. Stanley", "stones-river-wood": "Col George D. Wagner",
    "stones-river-palmer": "Col William Grose", "stones-river-van-cleve": "Col James P. Fyffe",
    "stones-river-stanley": "Col William B. Stokes", "stones-river-pioneers": None,
    "stones-river-cheatham": "Col Alfred J. Vaughan Jr", "stones-river-withers": "Col John Q. Loomis",
    "stones-river-breckinridge": "Col Joseph B. Palmer", "stones-river-cleburne": "Brig-Gen St. John R. Liddell",
    "stones-river-mccown": "Brig-Gen Evander McNair", "stones-river-wheeler": None,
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
    "cross-keys-port-republic-blenker": {"Brig-Gen Julius Stahel": 7},
    "cross-keys-port-republic-fremont": {None: 7}, "cross-keys-port-republic-tyler": {"Col Samuel S. Carroll": 7},
    "gaines-mill-morell": {"Brig-Gen John H. Martindale": 7}, "gaines-mill-sykes": {"Lt-Col William Chapman": 7},
    "gaines-mill-mccall": {"Brig-Gen Truman Seymour": 7}, "gaines-mill-slocum": {"Brig-Gen George W. Taylor": 7},
    "gaines-mill-sumner": {"Brig-Gen Thomas F. Meagher": 7}, "gaines-mill-cooke": {None: 7},
    "malvern-hill-morell": {"Brig-Gen John H. Martindale": 7}, "malvern-hill-sykes": {"Lt-Col William Chapman": 7},
    "malvern-hill-couch": {"Brig-Gen John J. Abercrombie": 7}, "malvern-hill-richardson": {"Brig-Gen John C. Caldwell": 7},
    "malvern-hill-hunt": {"Maj Albert Arndt": 7},
    "cedar-mountain-williams": {"Brig-Gen Samuel W. Crawford": 7}, "cedar-mountain-augur": {"Brig-Gen Henry Prince": 7},
    "cedar-mountain-ricketts": {"Brig-Gen Zealous B. Tower": 7},
    "second-manassas-sigel": {"Brig-Gen Robert H. Milroy": 7}, "second-manassas-king": {"Brig-Gen Marsena R. Patrick": 7},
    "second-manassas-ricketts": {"Col John W. Stiles": 7}, "second-manassas-reynolds": {"Brig-Gen Conrad F. Jackson": 7},
    "second-manassas-kearny": {"Col Orlando M. Poe": 7}, "second-manassas-hooker": {"Col Nelson Taylor": 7},
    "second-manassas-morell": {"Col Henry A. Weeks": 7}, "second-manassas-sykes": {"Lt-Col William Chapman": 7},
    "second-manassas-reno": {"Col Addison Farnsworth": 7}, "second-manassas-cavalry": {None: 7},
    "antietam-doubleday": {"Lt-Col William Hofmann": 7}, "antietam-ricketts": {"Col William H. Christian": 7},
    "antietam-meade": {"Col Albert L. Magilton": 7}, "antietam-richardson": {"Col John R. Brooke": 7},
    "antietam-sedgwick": {None: 7}, "antietam-french": {"Col Dwight Morris": 7}, "antietam-sykes": {"Maj Charles S. Lovell": 7},
    "antietam-smith": {"Col William H. Irwin": 7}, "antietam-willcox": {"Col Thomas Welsh": 7},
    "antietam-sturgis": {"Brig-Gen James Nagle": 7}, "antietam-rodman": {"Col Edward Harland": 7},
    "antietam-kanawha": {"Col Hugh B. Ewing": 7}, "antietam-williams": {"Brig-Gen Samuel W. Crawford": 7},
    "antietam-greene": {"Col William B. Goodrich": 7}, "antietam-pleasonton": {"Col Andrew T. McReynolds": 7},
    "seven-pines-sedgwick": {"Brig-Gen William W. Burns": 7}, "seven-pines-richardson": {"Brig-Gen William H. French": 7},
    **FREDERICKSBURG_GREEN,
    **{f: {who: 6} for f, who in {**SHILOH_GREEN, **CORINTH_GREEN, **PERRYVILLE_GREEN, **STONES_RIVER_GREEN}.items()},
    "mill-springs-thomas": {"Col Samuel P. Carter": 6},
    "mill-springs-crittenden": {"Brig-Gen William H. Carroll": 6},
}


BATTLES = (MILL_SPRINGS, FORT_DONELSON, PEA_RIDGE, KERNSTOWN, SHILOH, FIRST_WINCHESTER, SEVEN_PINES, CROSS_KEYS_PORT_REPUBLIC, GAINES_MILL, MALVERN_HILL, CEDAR_MOUNTAIN, SECOND_MANASSAS, ANTIETAM, CORINTH, PERRYVILLE, FREDERICKSBURG, STONES_RIVER)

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
