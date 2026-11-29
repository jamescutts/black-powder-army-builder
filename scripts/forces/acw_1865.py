"""
Writes the American Civil War's historical forces of 1865, battle by battle in the order they were fought
(src/data/battles/<battle-id>.json), built from Glory Hallelujah!'s 1865 lists; the builders are acw_1861.py's to
acw_1864.py's.

    python3 scripts/forces/acw_1865.py && npm run check:forces

Sources (see each battle's sources): Wikipedia's Union and Confederate orders of battle for each battle. Summaries
are our own words; ratings.py sets Staff Ratings.
"""

import copy
import json

import commanders
import ratings
from acw_1861 import ACW, ART, CS, US, OUT, acw_force, green, wiki
from acw_1862 import CE, DIVISION, UE, named
from acw_1863 import horse
from hundred_days import bde, u

PERIOD = "1865"

ARMS_US = ("No order of battle gives each regiment's arms. By 1865 the Army of the Potomac's veteran regiments were "
           "small, so they're Rifled Musket Infantry at Stamina 2; the big heavy artillery regiments serving as "
           "infantry are at Stamina 3.")
ARMS_CS = ("No order of battle gives each regiment's arms. The 1865 list allows no more than half of Lee's regiments "
           "at Stamina 2, so each brigade's are built alternately at Stamina 3 and 2, in the order listed.")
CAV_US = ("Sheridan's troopers carried Spencer and other breech-loading carbines; they're Breech-loading Carbine "
          "Cavalry at Stamina 2.")
CAV_CS = ("Lee's cavalry of 1865 fought mostly dismounted with rifles; the list allows no more than half its regiments "
          "at Stamina 2, so each brigade's are built alternately at Stamina 3 and 2.")
SIX = "A brigade takes at most six regiments"


def us_bde(name, commander, regiments, large=(), batteries=()):
    units = [r if isinstance(r, dict) else u("ue-inf-rm-s3" if r in large else "ue-inf-rm-s2", r) for r in regiments]
    return bde("ue-infantry-brigade", name, commander, units + list(batteries))


def us_cav(name, commander, regiments, battery=None):
    return bde("ue-cavalry-brigade", name, commander,
               [u("ue-cav-blc-s2", r) for r in regiments] + ([horse(battery)] if battery else []))


def wolverines(commander, spencer_rifles, carbines):
    return bde("ue-wolverines", "Stagg's Michigan Brigade", commander,
               [u("ue-wolverines-rep", r) for r in spencer_rifles] + [u("ue-wolverines-blc", r) for r in carbines])


def cs_bde(name, commander, regiments):
    kinds = ["ce-inf-rm-s3", "ce-inf-rm-s2"]
    return bde("ce-infantry-brigade", name, commander, [u(kinds[i % 2], r) for i, r in enumerate(regiments)])


def cs_cav(name, commander, regiments):
    kinds = ["ce-cav-rm-s3-41", "ce-cav-rm-s2-35"]
    return bde("ce-cavalry-brigade", name, commander, [u(kinds[i % 2], r) for i, r in enumerate(regiments)])


def again(force, new_id, summary, **changes):
    """A force that fought an earlier battle of the campaign, as it stood again here"""
    f = copy.deepcopy(force)
    f["id"] = new_id
    f["summary"] = summary
    f.update(changes)
    return f


SHERIDAN = "Sheridan's Cavalry Corps"
MERRITT = f"Merritt's Cavalry, {SHERIDAN}"
V = "Warren's V Corps, Army of the Potomac"
LEE = "Lee's Army of Northern Virginia"

# ---------------------------------------------------------------- Forces that fought more than once

DEVIN = acw_force(
    "five-forks-devin", UE, "Devin's 1st Division", MERRITT, US,
    "Dismounted, its brigades pinned the front of Pickett's line along the White Oak Road while the V Corps marched "
    "round its flank, then charged the works when Ayres's and Griffin's men struck.",
    [wolverines("Col Peter Stagg", ["5th Michigan Cavalry", "6th Michigan Cavalry"], ["1st Michigan Cavalry", "7th Michigan Cavalry"]),
     us_cav("Fitzhugh's 2nd Brigade", "Col Charles L. Fitzhugh",
            ["6th New York Cavalry", "9th New York Cavalry", "19th New York Cavalry", "17th Pennsylvania Cavalry", "20th Pennsylvania Cavalry"]),
     us_cav("Gibbs's Reserve Brigade", "Brig-Gen Alfred Gibbs",
            ["2nd Massachusetts Cavalry", "6th Pennsylvania Cavalry", "1st US Cavalry", "5th US Cavalry", "6th US Cavalry"])],
    "Brig-Gen Thomas C. Devin",
    notes=[DIVISION, CAV_US, "Stagg's brigade is the list's Custer's Wolverines; two of its regiments carry Spencer "
           "repeating rifles, the most the list allows."],
    period=PERIOD)

CUSTER = acw_force(
    "five-forks-custer", UE, "Custer's 3rd Division", MERRITT, US,
    "On Sheridan's left, its troopers attacked the Confederate right towards Hatcher's Run, and in the evening rode "
    "down the fugitives as Pickett's line collapsed, though Rosser's and W. H. F. Lee's cavalry held them off for a "
    "while.",
    [us_cav("Pennington's 1st Brigade", "Col Alexander C. M. Pennington Jr",
            ["1st Connecticut Cavalry", "3rd New Jersey Cavalry", "2nd New York Cavalry", "2nd Ohio Cavalry"]),
     us_cav("Wells's 2nd Brigade", "Col William Wells", ["3rd Indiana Cavalry", "8th New York Cavalry", "15th New York Cavalry", "1st Vermont Cavalry"]),
     us_cav("Capehart's 3rd Brigade", "Col Henry Capehart",
            ["1st New York Cavalry", "1st West Virginia Cavalry", "2nd West Virginia Cavalry", "3rd West Virginia Cavalry"])],
    "Brig-Gen George A. Custer",
    notes=[DIVISION, CAV_US], period=PERIOD)

CROOK = acw_force(
    "sailors-creek-crook", UE, "Crook's 2nd Division", f"{SHERIDAN}", US,
    "Rode with Custer's and Devin's divisions to cut across the Confederate column at Marshall's Crossroads, where its "
    "dismounted troopers attacked Anderson's corps from the south while Custer's charged its flank, and the corps "
    "broke.",
    [us_cav("Davies's 1st Brigade", "Brig-Gen Henry E. Davies Jr", ["1st New Jersey Cavalry", "10th New York Cavalry", "24th New York Cavalry", "1st Pennsylvania Cavalry"],
            u("ue-art-3in", "Battery A, 2nd US Artillery")),
     us_cav("J. I. Gregg's 2nd Brigade", "Brig-Gen J. Irvin Gregg",
            ["4th Pennsylvania Cavalry", "8th Pennsylvania Cavalry", "16th Pennsylvania Cavalry", "21st Pennsylvania Cavalry"],
            u("ue-art-3in", "Batteries H and I, 1st US Artillery")),
     us_cav("Smith's 3rd Brigade", "Col Charles H. Smith", ["1st Maine Cavalry", "2nd New York Mounted Rifles", "6th Ohio Cavalry", "13th Ohio Cavalry"])],
    "Maj-Gen George Crook",
    notes=[DIVISION, CAV_US, "The horse batteries are 3\" Rifle batteries."], period=PERIOD)

V_ARTILLERY = "The V Corps' batteries aren't given in the orders of battle and aren't built."

GRIFFIN = acw_force(
    "five-forks-griffin", UE, "Griffin's 1st Division", V, US,
    "Following Ayres in the attack on the Confederate left, it swung too far north, then came in behind the angle of "
    "Pickett's works, Chamberlain's and Bartlett's brigades rolling up the line from the rear.",
    [us_bde("Chamberlain's 1st Brigade", "Brig-Gen Joshua L. Chamberlain", ["185th New York", "198th Pennsylvania"]),
     us_bde("Gregory's 2nd Brigade", "Brig-Gen Edgar M. Gregory", ["187th New York", "188th New York", "189th New York"]),
     us_bde("Bartlett's 3rd Brigade", "Brig-Gen Joseph J. Bartlett",
            ["20th Maine", "32nd Massachusetts", "1st Michigan", "16th Michigan", "83rd Pennsylvania", "118th Pennsylvania"])],
    "Brig-Gen Charles Griffin",
    notes=[DIVISION, ARMS_US, V_ARTILLERY],
    period=PERIOD, missing=[("1st Maine Sharpshooters and the 91st and 155th Pennsylvania", SIX)])

AYRES = acw_force(
    "five-forks-ayres", UE, "Ayres's 2nd Division", V, US,
    "The first of the V Corps to reach the Confederate line, it found the angle of Pickett's works by the White Oak "
    "Road and stormed it, Ayres leading, wheeling to take Ransom's and Wallace's brigades in flank; Winthrop was "
    "mortally wounded.",
    [us_bde("Winthrop's 1st Brigade", "Brig-Gen Frederick Winthrop",
            ["5th New York", "15th New York Heavy Artillery", "140th New York", "146th New York"], large=["15th New York Heavy Artillery"]),
     us_bde("Bowerman's Maryland Brigade", "Col Richard N. Bowerman", ["1st Maryland", "4th Maryland", "7th Maryland", "8th Maryland"]),
     us_bde("Gwyn's 3rd Brigade", "Brig-Gen James Gwyn",
            ["3rd Delaware", "4th Delaware", "157th Pennsylvania", "190th Pennsylvania", "191st Pennsylvania", "210th Pennsylvania"])],
    "Brig-Gen Romeyn B. Ayres",
    notes=[DIVISION, ARMS_US, V_ARTILLERY, "Bowerman was wounded."],
    period=PERIOD, missing=[("8th Delaware", SIX)])

CRAWFORD = acw_force(
    "five-forks-crawford", UE, "Crawford's 3rd Division", V, US,
    "Missed the angle of the works and marched on north, until Warren himself brought it round behind the Confederates; "
    "it cut the Ford road, Pickett's line of retreat, and Kellogg's brigade, all that was left of the Iron Brigade, "
    "closed in from the rear.",
    [us_bde("Kellogg's 1st Brigade", "Col John A. Kellogg", ["91st New York", "6th Wisconsin", "7th Wisconsin", "1st New York Sharpshooter Battalion"],
            large=["91st New York"]),
     us_bde("Baxter's 2nd Brigade", "Brig-Gen Henry Baxter", ["16th Maine", "39th Massachusetts", "97th New York", "11th Pennsylvania", "107th Pennsylvania"]),
     us_bde("Coulter's 3rd Brigade", "Brig-Gen Richard Coulter",
            ["94th New York", "95th New York", "147th New York", "56th Pennsylvania", "88th Pennsylvania", "121st Pennsylvania"])],
    "Brig-Gen Samuel W. Crawford",
    notes=[DIVISION, ARMS_US, V_ARTILLERY,
           "The 6th and 7th Wisconsin were what was left of the Iron Brigade; the list's Iron Brigade ends in 1863, so they're "
           "built from the main list. The 91st New York, a big heavy artillery regiment serving as infantry, is at Stamina 3."],
    period=PERIOD, missing=[("142nd Pennsylvania", SIX)])

PICKETT = acw_force(
    "five-forks-pickett", CE, "Pickett's Command", f"{LEE}", CS,
    "Sent to hold Five Forks \"at all hazards\", Pickett entrenched a line along the White Oak Road and rode off to a "
    "shad bake behind Hatcher's Run, out of hearing of the fight. Ayres's division struck the angle at the left of the "
    "line, the V Corps rolled it up from the flank and rear, and Pegram was mortally wounded at his guns; half the "
    "command was taken.",
    [cs_bde("Ransom's Brigade", "Brig-Gen Matt W. Ransom",
            ["24th North Carolina", "25th North Carolina", "35th North Carolina", "49th North Carolina", "56th North Carolina"]),
     cs_bde("Wallace's Brigade", "Brig-Gen William H. Wallace",
            ["17th South Carolina", "18th South Carolina", "22nd South Carolina", "23rd South Carolina", "26th South Carolina", "Holcombe Legion"]),
     cs_bde("Steuart's Brigade", "Brig-Gen George H. Steuart", ["9th Virginia", "14th Virginia", "38th Virginia", "53rd Virginia", "57th Virginia"]),
     cs_bde("Terry's Brigade", "Col Joseph Mayo Jr", ["1st Virginia", "3rd Virginia", "7th Virginia", "11th Virginia", "24th Virginia"]),
     cs_bde("Corse's Brigade", "Brig-Gen Montgomery D. Corse", ["15th Virginia", "17th Virginia", "29th Virginia", "30th Virginia", "32nd Virginia"]),
     bde("ce-artillery-brigade", "Pegram's Battalion", "Col William J. Pegram",
         [u("ce-art-12pdr", "Braxton's Battery"), u("ce-art-3in-31", "Crenshaw Battery"), u("ce-art-12pdr", "Carpenter's Battery")])],
    "Maj-Gen George E. Pickett",
    notes=["Pickett's division and two brigades of Johnson's, sent to him for the march, are one force here under Pickett.",
           ARMS_CS, "The list's special Pickett's Division brigades end in 1863, so they're built from the main list. "
           "The batteries' guns aren't given; they're built as Napoleons and a 3\" Rifle battery."],
    period=PERIOD, missing=[("Hunton's Brigade", "Left on the White Oak Road line after the fight of 31 March")])

GORDON = "Gordon's Second Corps, Army of Northern Virginia"

GRIMES = acw_force(
    "sailors-creek-grimes", CE, "Grimes's Division", GORDON, CS,
    "The rearguard of Lee's retreat, it fought off Humphreys's II Corps all day on the 6th, from ridge to ridge, until "
    "the wagon train jammed at the crossing of Sailor's Creek by the Lockett farm and the Federals broke in, taking "
    "much of the train.",
    [cs_bde("Battle's Brigade", "Col Edwin L. Hobson", ["3rd Alabama", "5th Alabama", "6th Alabama", "12th Alabama", "61st Alabama"]),
     cs_bde("Grimes's Brigade", "Col David G. Cowand",
            ["32nd North Carolina", "43rd North Carolina", "45th North Carolina", "53rd North Carolina", "2nd North Carolina Battalion"]),
     cs_bde("Cox's Brigade", "Brig-Gen William R. Cox",
            ["1st North Carolina", "2nd North Carolina", "3rd North Carolina", "4th North Carolina", "14th North Carolina", "30th North Carolina"]),
     cs_bde("Cook's Brigade", "Lt-Col Edwin A. Nash", ["4th Georgia", "12th Georgia", "21st Georgia", "44th Georgia"]),
     cs_bde("Archer's Battalions", "Lt-Col Fletcher H. Archer", ["3rd Virginia Reserves Battalion", "44th Virginia Battalion"])],
    "Maj-Gen Bryan Grimes",
    notes=[DIVISION, ARMS_CS, "Ramseur's old division, led by Grimes since Ramseur fell at Cedar Creek. Long's artillery "
           "isn't built."],
    period=PERIOD, missing=[("Company B, Sumter Artillery", "Single battery, with Long's artillery")])

WALKER = acw_force(
    "sailors-creek-walker", CE, "Walker's Division", GORDON, CS,
    "Beside Grimes's division in the rearguard, it was overwhelmed with it at the Lockett farm crossing as Humphreys's "
    "corps closed in on the wagon train.",
    [cs_bde("Johnston's Brigade", "Col John W. Lea",
            ["5th North Carolina", "12th North Carolina", "20th North Carolina", "23rd North Carolina", "1st North Carolina Sharpshooter Battalion"]),
     cs_bde("Lewis's Brigade", "Brig-Gen William G. Lewis", ["6th North Carolina", "21st North Carolina", "54th North Carolina", "57th North Carolina"]),
     cs_bde("Walker's Brigade", "Maj Henry Kyd Douglas", ["13th Virginia", "31st Virginia", "49th Virginia", "52nd Virginia", "58th Virginia"])],
    "Brig-Gen James A. Walker",
    notes=[DIVISION, ARMS_CS, "Pegram's old division, led by Walker since Pegram fell at Hatcher's Run."],
    period=PERIOD)

# ================================================================ Five Forks, 1 April 1865

FIVE_FORKS = {
    "id": "five-forks", "name": "Five Forks", "date": "1 April 1865", "campaign": ACW,
    "summary": "After nine months of siege at Petersburg, Grant sent Sheridan's cavalry and Warren's V Corps round Lee's "
               "right to cut the South Side Railroad, the last line feeding his army. Lee sent Pickett with five brigades "
               "and the cavalry to hold the crossroads at Five Forks. While Pickett and Fitz Lee were at a shad bake "
               "behind the lines, out of earshot, Sheridan's dismounted troopers pinned the front of the Confederate line "
               "and the V Corps fell on its left flank; the line was rolled up from the end and half Pickett's men were "
               "captured. Sheridan, furious at the V Corps' slow march, relieved Warren on the field. The next day Grant "
               "broke through at Petersburg, and Lee abandoned Petersburg and Richmond.",
    "sources": [wiki("Battle_of_Five_Forks_order_of_battle:_Union", "Battle of Five Forks order of battle: Union"),
                wiki("Battle_of_Five_Forks_order_of_battle:_Confederate", "Battle of Five Forks order of battle: Confederate"),
                wiki("Battle_of_Five_Forks", "Battle of Five Forks")],
    "forces": [
        DEVIN, CUSTER, AYRES, GRIFFIN, CRAWFORD, PICKETT,
        acw_force(
            "five-forks-fitz-lee", CE, "Fitz Lee's Cavalry", f"Fitzhugh Lee's Cavalry Corps, {LEE}", CS,
            "Munford's division held the gap between Pickett's left and the rest of Lee's army, and was brushed aside "
            "when the V Corps came on; Rosser's division guarded the wagons behind Hatcher's Run, where its commander "
            "hosted the shad bake.",
            [cs_cav("Munford's Brigade", "Col Thomas T. Munford", ["1st Virginia Cavalry", "2nd Virginia Cavalry", "3rd Virginia Cavalry", "4th Virginia Cavalry"]),
             cs_cav("Payne's Brigade", "Brig-Gen William H. F. Payne",
                    ["5th Virginia Cavalry", "6th Virginia Cavalry", "8th Virginia Cavalry", "36th Virginia Cavalry Battalion"]),
             cs_cav("Dearing's Brigade", "Brig-Gen James Dearing",
                    ["7th Virginia Cavalry", "11th Virginia Cavalry", "12th Virginia Cavalry", "35th Virginia Cavalry Battalion"]),
             cs_cav("McCausland's Brigade", "Brig-Gen John McCausland",
                    ["16th Virginia Cavalry", "17th Virginia Cavalry", "21st Virginia Cavalry", "22nd Virginia Cavalry"]),
             bde("ce-artillery-brigade", "Horse Artillery", "Maj William M. McGregor",
                 [horse(u("ce-art-12pdr", "McGregor's Virginia Battery")), horse(u("ce-art-3in-31", "Johnston's Virginia Battery"))])],
            "Maj-Gen Fitzhugh Lee",
            notes=["Fitz Lee's own division, under Munford, and Rosser's are one force here.", CAV_CS,
                   "Payne had been wounded on 31 March. Johnston's battery, of the corps' horse artillery, is added beside "
                   "McGregor's, as an artillery battalion needs two batteries."],
            period=PERIOD),
        acw_force(
            "five-forks-whf-lee", CE, "W. H. F. Lee's Cavalry Division", f"Fitzhugh Lee's Cavalry Corps, {LEE}", CS,
            "On Pickett's right, it held off Custer's division along the Gilliam field and the road to Hatcher's Run, "
            "and kept the escape route open for the survivors as the line collapsed.",
            [cs_cav("Barringer's Brigade", "Brig-Gen Rufus Barringer",
                    ["1st North Carolina Cavalry", "2nd North Carolina Cavalry", "3rd North Carolina Cavalry", "5th North Carolina Cavalry"]),
             cs_cav("Beale's Brigade", "Brig-Gen Richard L. T. Beale",
                    ["9th Virginia Cavalry", "10th Virginia Cavalry", "13th Virginia Cavalry", "14th Virginia Cavalry"]),
             cs_cav("Roberts's Brigade", "Brig-Gen William P. Roberts", ["4th North Carolina Cavalry", "16th North Carolina Cavalry Battalion"])],
            "Maj-Gen W. H. F. Lee",
            notes=[DIVISION, CAV_CS], period=PERIOD),
    ],
}

# ================================================================ Sailor's Creek, 6 April 1865

SAILORS_CREEK = {
    "id": "sailors-creek", "name": "Sailor's Creek", "date": "6 April 1865", "campaign": ACW,
    "summary": "On the retreat west from Richmond, a gap opened in Lee's column near Sailor's Creek, and the Federals "
               "poured into it. Sheridan's cavalry cut across the road at Marshall's Crossroads and broke Anderson's "
               "corps; the VI Corps caught Ewell's men, many of them clerks, heavy gunners and sailors from Richmond, "
               "along the creek by the Hillsman farm, and after a fierce counter-charge Ewell's whole command "
               "surrendered; and the II Corps overran Gordon's rearguard and the wagon train at the Lockett farm. "
               "Seeing the stragglers from a ridge, Lee cried out to ask whether his army had been dissolved. Some 7,700 "
               "Confederates were captured, among them Ewell, Kershaw and Custis Lee, a fifth of Lee's army in a day.",
    "sources": [wiki("Appomattox_campaign_order_of_battle:_Union", "Appomattox campaign order of battle: Union"),
                wiki("Appomattox_campaign_order_of_battle:_Confederate", "Appomattox campaign order of battle: Confederate"),
                wiki("Battle_of_Sailor%27s_Creek", "Battle of Sailor's Creek")],
    "forces": [
        acw_force(
            "sailors-creek-wheaton", UE, "Wheaton's 1st Division", f"Wright's VI Corps, Army of the Potomac", US,
            "Crossed the flooded creek below the Hillsman farm under the cover of the corps' guns and attacked Ewell's "
            "line on the ridge beyond. Edwards's brigade, in the centre, was thrown back down the slope by a desperate "
            "Confederate counter-charge before the flanks closed in and Ewell's men surrendered.",
            [us_bde("Penrose's 1st Brigade", "Brig-Gen William H. Penrose",
                    ["1st and 4th New Jersey", "10th New Jersey", "15th New Jersey", "40th New Jersey"]),
             us_bde("Hamblin's 2nd Brigade", "Brig-Gen Joseph E. Hamblin",
                    ["2nd Connecticut Heavy Artillery", "65th New York", "121st New York", "95th Pennsylvania"], large=["2nd Connecticut Heavy Artillery"]),
             us_bde("Edwards's 3rd Brigade", "Col Oliver Edwards",
                    ["37th Massachusetts", "49th Pennsylvania", "82nd Pennsylvania", "119th Pennsylvania", "2nd Rhode Island", "5th Wisconsin"])],
            "Brig-Gen Frank Wheaton",
            notes=[DIVISION, ARMS_US, "The VI Corps' twenty guns, firing from the Hillsman farm, aren't built."],
            period=PERIOD),
        acw_force(
            "sailors-creek-seymour", UE, "Seymour's 3rd Division", f"Wright's VI Corps, Army of the Potomac", US,
            "On Wheaton's right, it waded the creek and attacked Kershaw's division, Keifer's brigade working round the "
            "Confederate flank until Kershaw's men were surrounded.",
            [us_bde("Truex's 1st Brigade", "Col William S. Truex", ["14th New Jersey", "106th New York", "151st New York", "87th Pennsylvania", "10th Vermont"]),
             us_bde("Keifer's 2nd Brigade", "Brig-Gen J. Warren Keifer",
                    ["6th Maryland", "9th New York Heavy Artillery", "110th Ohio", "122nd Ohio", "126th Ohio", "138th Pennsylvania"],
                    large=["9th New York Heavy Artillery"])],
            "Brig-Gen Truman Seymour",
            notes=[DIVISION, ARMS_US],
            period=PERIOD, missing=[("67th Pennsylvania", SIX)]),
        again(CUSTER, "sailors-creek-custer",
              "Led the cavalry across the road at Marshall's Crossroads, and in the afternoon Capehart's brigade charged "
              "Anderson's line from the flank; it broke, and Custer's troopers took hundreds of prisoners and a train of "
              "wagons."),
        CROOK,
        again(DEVIN, "sailors-creek-devin",
              "Between Custer's and Crook's divisions at Marshall's Crossroads, its dismounted troopers attacked "
              "Anderson's breastworks from the front while Custer charged the flank."),
        acw_force(
            "sailors-creek-miles", UE, "Miles's 1st Division", f"Humphreys's II Corps, Army of the Potomac", US,
            "Pressed Gordon's rearguard from ridge to ridge all day, and at dusk broke in on the wagon train jammed at the "
            "creek crossing by the Lockett farm, taking guns, wagons and some 1,700 prisoners.",
            [us_bde("Macy's 1st Brigade", "Col George N. Macy",
                    ["26th Michigan", "5th New Hampshire", "2nd New York Heavy Artillery", "61st New York", "81st Pennsylvania", "140th Pennsylvania"],
                    large=["2nd New York Heavy Artillery"]),
             bde("ue-irish-brigade", "Nugent's Irish Brigade", "Col Robert Nugent",
                 [u("ue-irish-brigade-rm", "28th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York"),
                  u("ue-irish-brigade-sb", "4th New York Heavy Artillery")]),
             us_bde("MacDougall's 3rd Brigade", "Brig-Gen Clinton D. MacDougall",
                    ["7th New York", "39th New York", "52nd New York", "111th New York", "125th New York", "126th New York"])],
            "Brig-Gen Nelson A. Miles",
            notes=[DIVISION, ARMS_US, "Nugent's brigade is the list's Irish Brigade."],
            period=PERIOD),
        acw_force(
            "sailors-creek-de-trobriand", UE, "Mott's 3rd Division", f"Humphreys's II Corps, Army of the Potomac", US,
            "Beside Miles's division in the pursuit of Gordon. Mott was wounded early in the day and de Trobriand led it "
            "on to the Lockett farm, where the 17th Maine charged the Confederate line covering the crossing.",
            [us_bde("De Trobriand's 1st Brigade", "Col Russell B. Shepherd",
                    ["20th Indiana", "1st Maine Heavy Artillery", "40th New York", "73rd New York", "86th New York", "124th New York"],
                    large=["1st Maine Heavy Artillery"]),
             us_bde("Pierce's 2nd Brigade", "Brig-Gen Byron R. Pierce",
                    ["17th Maine", "1st Massachusetts Heavy Artillery", "5th Michigan", "93rd New York", "57th Pennsylvania", "105th Pennsylvania"],
                    large=["1st Massachusetts Heavy Artillery"]),
             us_bde("McAllister's 3rd Brigade", "Brig-Gen Robert McAllister", ["11th Massachusetts", "7th New Jersey", "8th New Jersey", "11th New Jersey", "120th New York"])],
            "Brig-Gen Régis de Trobriand",
            notes=[DIVISION, ARMS_US, "Mott was wounded, and de Trobriand took the division."],
            period=PERIOD,
            missing=[("99th and 110th Pennsylvania", SIX), ("141st Pennsylvania", SIX)]),

        acw_force(
            "sailors-creek-kershaw", CE, "Kershaw's Division", f"Ewell's command, {LEE}", CS,
            "On the right of Ewell's line on the ridge above the creek, it fought the VI Corps until surrounded; Kershaw, "
            "DuBose and Simms were all captured with their men.",
            [cs_bde("DuBose's Brigade", "Brig-Gen Dudley M. DuBose",
                    ["16th Georgia", "18th Georgia", "24th Georgia", "3rd Georgia Sharpshooter Battalion", "Cobb's Legion", "Phillips's Legion"]),
             cs_bde("Humphreys's Brigade", "Col William H. Fitzgerald", ["13th Mississippi", "17th Mississippi", "18th Mississippi", "21st Mississippi"]),
             cs_bde("Simms's Brigade", "Brig-Gen James P. Simms", ["10th Georgia", "50th Georgia", "51st Georgia", "53rd Georgia"])],
            "Maj-Gen Joseph B. Kershaw",
            notes=[DIVISION, ARMS_CS, "Barksdale's old Mississippians, under Fitzgerald, are built from the main list, as "
                   "the list's special brigade ends in 1863."],
            period=PERIOD),
        acw_force(
            "sailors-creek-gwc-lee", CE, "Custis Lee's Division", f"Ewell's command, {LEE}", CS,
            "The garrison of Richmond, heavy gunners, local defence troops and Tucker's sailors and marines from the "
            "James River squadron, fighting as infantry for the first time. When Edwards's brigade came up the slope, "
            "they charged it with the bayonet and drove it back across the creek, but were surrounded and taken; "
            "Crutchfield was killed.",
            [cs_bde("Barton's Brigade", "Brig-Gen Seth M. Barton",
                    ["40th Virginia", "47th and 50th Virginia", "22nd Virginia Battalion", "25th Virginia Battalion"]),
             cs_bde("Crutchfield's Artillery Brigade", "Col Stapleton Crutchfield",
                    ["10th Virginia Heavy Artillery Battalion", "18th Virginia Heavy Artillery Battalion", "19th Virginia Heavy Artillery Battalion",
                     "20th Virginia Heavy Artillery Battalion", "18th Georgia Heavy Artillery Battalion"]),
             cs_bde("Moore's Brigade", "Brig-Gen Patrick T. Moore",
                    ["2nd Virginia Local Defense Troops", "3rd Virginia Local Defense Troops", "1st Virginia Reserves Battalion", "2nd Virginia Reserves Battalion"]),
             cs_bde("Tucker's Naval Battalion", "Commodore John R. Tucker", ["Sailors of the James River Squadron", "Confederate States Marines"])],
            "Maj-Gen G. W. Custis Lee",
            notes=[DIVISION, ARMS_CS,
                   "The heavy artillery battalions, local defence troops, sailors and marines fought as infantry and are "
                   "built as infantry regiments; the 1865 list has no sailors of its own for the Confederates."],
            period=PERIOD),
        again(PICKETT, "sailors-creek-pickett",
              "Building breastworks across the road at Marshall's Crossroads with Johnson's division, it was struck by "
              "Merritt's cavalry from front and flank and broke; Corse and Hunton were captured, and Pickett escaped.",
              name="Pickett's Division",
              brigades=[b for b in copy.deepcopy(PICKETT["brigades"]) if b["name"] in ("Steuart's Brigade", "Terry's Brigade", "Corse's Brigade")]
              + [cs_bde("Hunton's Brigade", "Brig-Gen Eppa Hunton", ["8th Virginia", "18th Virginia", "19th Virginia", "28th Virginia", "56th Virginia"])],
              notes=[DIVISION, ARMS_CS, "The list's special Pickett's Division brigades end in 1863, so they're built from the "
                     "main list. Pegram's battalion had been lost at Five Forks."],
              missing=[]),
        acw_force(
            "sailors-creek-johnson", CE, "Johnson's Division", f"Anderson's corps, {LEE}", CS,
            "Beside Pickett's at Marshall's Crossroads, Wallace's brigade had scattered a Federal cavalry patrol earlier "
            "in the day; when Merritt's divisions attacked, the division broke and most of it was taken.",
            [cs_bde("Wallace's Brigade", "Brig-Gen William H. Wallace",
                    ["17th South Carolina", "18th South Carolina", "22nd South Carolina", "23rd South Carolina", "26th South Carolina", "Holcombe Legion"]),
             cs_bde("Moody's Brigade", "Brig-Gen Young M. Moody",
                    ["41st Alabama", "43rd Alabama", "59th Alabama", "60th Alabama", "23rd Alabama Battalion"]),
             cs_bde("Wise's Brigade", "Brig-Gen Henry A. Wise", ["26th Virginia", "34th Virginia", "46th Virginia", "59th Virginia"])],
            "Maj-Gen Bushrod R. Johnson",
            notes=[DIVISION, ARMS_CS],
            period=PERIOD, missing=[("Ransom's Brigade", "Broken at Five Forks")]),
        GRIMES, WALKER,
    ],
}

# ================================================================ Appomattox Court House, 9 April 1865

APPOMATTOX = {
    "id": "appomattox", "name": "Appomattox Court House", "date": "9 April 1865", "campaign": ACW,
    "summary": "Sheridan's cavalry had raced ahead of Lee's army and taken the supply trains waiting at Appomattox "
               "Station, standing across the road west. At dawn on the 9th Gordon's corps and Fitz Lee's cavalry "
               "attacked to break through, and at first drove the Federal troopers back; then the infantry of Ord's "
               "Army of the James, marched all night, came up behind them with the V Corps, and the way was closed. Gordon "
               "sent word that he had fought his corps to a frazzle. Lee, saying there was nothing left but to go and see "
               "General Grant, asked for a truce, and that afternoon surrendered the Army of Northern Virginia in Wilmer "
               "McLean's parlour. Three days later its men laid down their arms before Chamberlain's brigade, which "
               "saluted them as they passed.",
    "sources": [wiki("Appomattox_campaign_order_of_battle:_Union", "Appomattox campaign order of battle: Union"),
                wiki("Appomattox_campaign_order_of_battle:_Confederate", "Appomattox campaign order of battle: Confederate"),
                wiki("Battle_of_Appomattox_Court_House", "Battle of Appomattox Court House")],
    "forces": [
        again(CROOK, "appomattox-crook",
              "Across the Lynchburg road west of the village at dawn, Smith's brigade held the first line against "
              "Gordon's attack, then fell back to Mackenzie's and Crook's other brigades as the Confederates pressed on."),
        again(CUSTER, "appomattox-custer",
              "Having taken the supply trains at Appomattox Station the evening before, it stood south of the village; a "
              "flag of truce was carried to Custer as the fighting ended."),
        again(DEVIN, "appomattox-devin",
              "Beside Custer's division south of the village, it was drawing up to charge Gordon's flank when the truce "
              "came."),
        acw_force(
            "appomattox-foster", UE, "Foster's 1st Division", f"Gibbon's XXIV Corps, Ord's Army of the James", US,
            "Marched through the night to reach the Lynchburg road behind the cavalry, and came out of the woods into "
            "Gordon's path as the troopers fell back; its line stopped the Confederate advance and closed the road.",
            [us_bde("Osborn's 1st Brigade", "Col Thomas O. Osborn", ["39th Illinois", "62nd Ohio", "67th Ohio", "85th Pennsylvania", "199th Pennsylvania"]),
             us_bde("Dandy's 3rd Brigade", "Col George B. Dandy", ["10th Connecticut", "11th Maine", "24th Massachusetts", "100th New York", "206th Pennsylvania"]),
             us_bde("Fairchild's 4th Brigade", "Col Harrison S. Fairchild", ["8th Maine", "89th New York", "148th New York", "158th New York", "55th Pennsylvania"])],
            "Brig-Gen Robert S. Foster",
            notes=[DIVISION, ARMS_US, "The corps' batteries aren't built."],
            period=PERIOD),
        acw_force(
            "appomattox-turner", UE, "Turner's Independent Division", f"Gibbon's XXIV Corps, Ord's Army of the James", US,
            "Came up beside Foster's division on the Lynchburg road, its West Virginians and Ohioans forming the line "
            "that faced Gordon's last advance.",
            [us_bde("Potter's 1st Brigade", "Lt-Col Andrew Potter", ["34th Massachusetts", "116th Ohio", "123rd Ohio"]),
             us_bde("Curtis's 2nd Brigade", "Col William B. Curtis", ["23rd Illinois", "54th Pennsylvania", "12th West Virginia"]),
             us_bde("Harris's 3rd Brigade", "Brig-Gen Thomas M. Harris", ["10th West Virginia", "11th West Virginia", "15th West Virginia"])],
            "Brig-Gen John W. Turner",
            notes=[DIVISION, ARMS_US],
            period=PERIOD, missing=[("Birney's division of the XXV Corps", "Its US Coloured Troops came up on the left; their regiments aren't given here")]),
        again(GRIFFIN, "appomattox-griffin",
              "Came up on the right of the XXIV Corps as Gordon's attack was stopped. Three days later Chamberlain's "
              "brigade was drawn up to receive the surrender of the Confederate infantry, and saluted them as they "
              "passed.", notes=GRIFFIN["notes"] + ["Griffin led the V Corps after Warren was relieved, and Bartlett the division."]),
        again(AYRES, "appomattox-ayres", "Followed Griffin's division into line on the right of the Army of the James."),
        again(CRAWFORD, "appomattox-crawford", "The V Corps' rear division, it came up as the truce was called."),

        again(GRIMES, "appomattox-grimes",
              "Led Gordon's dawn attack on the Lynchburg road, drove Smith's cavalry brigade back and took two guns, then "
              "saw the Federal infantry filing out of the woods across its path. Grimes's men fired some of the last "
              "shots of the army."),
        again(WALKER, "appomattox-walker", "Beside Grimes's division in Gordon's last attack, it was halted by the truce."),
        acw_force(
            "appomattox-evans", CE, "Evans's Division", GORDON, CS,
            "Gordon's old division, Georgians, Louisianans and the remnants of Jackson's Virginians, it was on the left of "
            "the last attack, and was still fighting Federal cavalry north of the village when the truce reached it.",
            [cs_bde("Evans's Brigade", "Col John H. Lowe",
                    ["13th Georgia", "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"]),
             cs_bde("Terry's Brigade (the Stonewall regiments)", "Col Titus V. Williams",
                    ["2nd Virginia", "4th Virginia", "5th Virginia", "27th Virginia", "33rd Virginia"]),
             cs_bde("Terry's Brigade (Jones's and Taliaferro's)", "Col Titus V. Williams",
                    ["10th Virginia", "21st Virginia", "23rd Virginia", "25th Virginia", "37th Virginia", "42nd Virginia"]),
             cs_bde("York's Brigade (Hays's)", "Col Eugene Waggaman", ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana"]),
             cs_bde("York's Brigade (Stafford's)", "Col Eugene Waggaman", ["1st Louisiana", "2nd Louisiana", "10th Louisiana", "14th Louisiana", "15th Louisiana"])],
            "Brig-Gen Clement A. Evans",
            notes=[DIVISION, ARMS_CS,
                   "Terry's and York's consolidated brigades were the remnants of five old ones; each is two brigades here, as "
                   "a brigade takes at most six regiments. The Stonewall Brigade surrendered some 210 men."],
            period=PERIOD,
            missing=[("9th, 12th and 18th Georgia Battalions", SIX), ("44th and 48th Virginia", SIX)]),
        acw_force(
            "appomattox-fitz-lee", CE, "Fitz Lee's Cavalry", f"Fitzhugh Lee's Cavalry Corps, {LEE}", CS,
            "Attacked beside Gordon's infantry at dawn and turned the Federal cavalry's flank; when the Federal infantry "
            "appeared, Fitz Lee led most of his troopers away towards Lynchburg rather than surrender.",
            [cs_cav("Munford's Brigade", "Col Thomas T. Munford", ["1st Virginia Cavalry", "2nd Virginia Cavalry", "3rd Virginia Cavalry", "4th Virginia Cavalry"]),
             cs_cav("Payne's Brigade", "Col Reuben B. Boston",
                    ["5th Virginia Cavalry", "6th Virginia Cavalry", "8th Virginia Cavalry", "36th Virginia Cavalry Battalion"]),
             cs_cav("Gary's Brigade", "Brig-Gen Martin W. Gary", ["7th Georgia Cavalry", "7th South Carolina Cavalry", "Hampton Legion", "24th Virginia Cavalry"]),
             cs_cav("Barringer's Brigade", "Col William H. Cheek", ["1st North Carolina Cavalry", "2nd North Carolina Cavalry", "3rd North Carolina Cavalry", "5th North Carolina Cavalry"]),
             cs_cav("Beale's Brigade", "Capt Samuel H. Burt", ["9th Virginia Cavalry", "10th Virginia Cavalry", "13th Virginia Cavalry", "14th Virginia Cavalry"])],
            "Maj-Gen Fitzhugh Lee",
            notes=["Fitz Lee's division and W. H. F. Lee's are one force here under Fitz Lee.", CAV_CS,
                   "Boston, at the head of Payne's brigade, had been killed on the 6th; the brigade is shown under him as the "
                   "order of battle gives it. Barringer had been captured on the 3rd."],
            period=PERIOD,
            missing=[("Rosser's division", "Rode away towards Lynchburg before the surrender"), ("Roberts's brigade", "Too small to build")]),
    ],
}

GREEN = {}

BATTLES = (FIVE_FORKS, SAILORS_CREEK, APPOMATTOX)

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
