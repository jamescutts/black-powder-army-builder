"""
Writes the American Civil War's historical forces of 1863, battle by battle in the order they were fought
(src/data/battles/<battle-id>.json), built from Glory Hallelujah!'s 1863 lists; the builders and the green
generals' ratings are acw_1861.py's and acw_1862.py's.

    python3 scripts/forces/acw_1863.py && npm run check:forces

Sources (see each battle's sources): Wikipedia's Union and Confederate orders of battle for each battle. Summaries
are our own words; ratings.py sets Staff Ratings.
"""

import json

import commanders
import ratings
from acw_1861 import ACW, ART, CS, US, OUT, acw_force, green, wiki
from acw_1862 import CE, DIVISION, UE, artillery, named
from hundred_days import bde, u

PERIOD = "1863"

ARMS_US = ("No order of battle gives each regiment's arms. By 1863 nearly all the Army of the Potomac carried rifled "
           "muskets, and the 1863 list allows only a third of its regiments at Stamina 2, so they're Rifled Musket "
           "Infantry at Stamina 3.")
ARMS_CS = ("No order of battle gives each regiment's arms. By 1863 most of Lee's infantry carried rifled muskets, many "
           "picked up on the battlefields of 1862, so they're Rifled Musket Infantry at Stamina 2.")
GUNS_US = ("The orders of battle don't give the batteries' guns; they're six-gun 3\" Rifle and 12 pdr batteries in equal "
           "numbers, as the 1863 list requires, one to a brigade, with a four-gun 3\" Rifle battery where there's one over.")
GUNS_CS = ("Over the winter Lee's batteries were gathered into battalions of four, one to each division. The orders of "
           "battle don't give their guns, so they're mostly 12 pdr Napoleons, with 3\" Rifles up to the third the list "
           "allows.")
ONE_BATTERY = "A brigade takes only one battery"


def us_bde(name, commander, regiments, battery=None):
    units = [r if isinstance(r, dict) else u("ue-inf-rm-s3", r) for r in regiments] + ([battery] if battery else [])
    return bde("ue-infantry-brigade", name, commander, units)


def cs_bde(name, commander, regiments):
    return bde("ce-infantry-brigade", name, commander, [r if isinstance(r, dict) else u("ce-inf-rm-s2", r) for r in regiments])


def guns_us(names):
    """Union batteries of 1863: the six-gun 3" Rifle and 12 pdr batteries may each be no more than half, so they
    alternate, and an odd one over is a four-gun 3" Rifle battery"""
    real = [n for n in names if n]
    kinds = ["ue-art-3in6", "ue-art-12pdr6-37"] * len(real)
    if len(real) % 2:
        kinds[len(real) - 1] = "ue-art-3in"
    out, i = [], 0
    for n in names:
        if n:
            out.append(u(kinds[i], n))
            i += 1
        else:
            out.append(None)
    return out


def us_force(id_, name, formation, commander, summary, brigades, batteries, notes=(), missing=()):
    """A Union Eastern force of 1863: brigades as (name, commander, regiments) or built brigades, with a battery each"""
    built = []
    for spec, bty in zip(brigades, guns_us(batteries) + [None] * (len(brigades) - len(batteries))):
        built.append(us_bde(*spec, bty) if isinstance(spec, tuple) else spec)
    return acw_force(id_, UE, name, formation, US, summary, built, commander,
                     notes=[DIVISION, ARMS_US, GUNS_US] + list(notes), missing=missing, period=PERIOD)


CS_GUNS = ["ce-art-12pdr", "ce-art-3in-31", "ce-art-12pdr", "ce-art-12pdr", "ce-art-3in-31", "ce-art-12pdr"]


def battalion(name, commander, batteries, kinds=None):
    kinds = kinds or CS_GUNS
    return bde("ce-artillery-brigade", name, commander, [u(kinds[i], b) for i, b in enumerate(batteries)])


def cs_force(id_, name, formation, commander, summary, brigades, guns=None, notes=(), missing=(), general=None):
    """A Confederate Eastern force of 1863: brigades as (name, commander, regiments) or built brigades, and its
    division's artillery battalion as (name, commander, batteries)"""
    built = [cs_bde(*s) if isinstance(s, tuple) else s for s in brigades] + ([battalion(*guns)] if guns else [])
    return acw_force(id_, CE, name, formation, CS, summary, built, commander,
                     notes=[DIVISION, ARMS_CS, GUNS_CS] + list(notes), missing=missing, period=PERIOD, general=general)


def xi_bde(name, commander, regiments):
    return bde("ue-xi-corps", name, commander, [u("ue-xi-corps-s2", r) for r in regiments])


def elite(name, commander, regiments):
    return bde("ce-elite-anv", name, commander, [u("ce-elite-anv-rm", r) for r in regiments])


def stuart_bde(name, commander, carbines, rifles):
    return bde("ce-stuart-cavalry", name, commander,
               [u("ce-stuart-cavalry-sbc", r) for r in carbines] + [u("ce-stuart-cavalry-rc", r) for r in rifles])


# ================================================================ Chancellorsville, 30 April – 6 May 1863

HOOKER = "Hooker's Army of the Potomac"
LEE = "Lee's Army of Northern Virginia"
XI = f"Howard's XI Corps, {HOOKER}"
III = f"Sickles's III Corps, {HOOKER}"
XII = f"Slocum's XII Corps, {HOOKER}"
VI = f"Sedgwick's VI Corps, {HOOKER}"
FIRST = f"Longstreet's First Corps, {LEE}"
SECOND = f"Jackson's Second Corps, {LEE}"
XI_NOTE = ("The XI Corps' brigades are the list's Flying Dutchmen. They took no batteries; the division's battery and "
           "one of the corps' reserve batteries are an artillery brigade beside them.")

CHANCELLORSVILLE = {
    "id": "chancellorsville", "name": "Chancellorsville", "date": "30 April – 6 May 1863", "campaign": ACW,
    "summary": "Hooker took the Army of the Potomac across the upper Rappahannock in a march that put three corps behind "
               "Lee's left at Chancellorsville, while Sedgwick's corps threatened Fredericksburg. Lee, outnumbered more "
               "than two to one, left Early to hold Fredericksburg and turned on Hooker, who drew back into the "
               "Wilderness at the first clash on 1 May. On the 2nd Jackson marched three divisions round the Federal army "
               "and fell on the XI Corps' open flank at dusk, routing it; that night Jackson was shot by his own men. On "
               "the 3rd Stuart, leading Jackson's corps, joined Lee's two wings and drove Hooker from the Chancellorsville "
               "clearing, while Sedgwick stormed Marye's Heights only to be stopped at Salem Church and pushed back over "
               "the river. Hooker withdrew on the night of the 5th. It was Lee's greatest victory, and it cost him "
               "Jackson, who died on 10 May.",
    "sources": [wiki("Battle_of_Chancellorsville_order_of_battle:_Union", "Battle of Chancellorsville order of battle: Union"),
                wiki("Battle_of_Chancellorsville_order_of_battle:_Confederate", "Battle of Chancellorsville order of battle: Confederate"),
                wiki("Battle_of_Chancellorsville", "Battle of Chancellorsville")],
    "forces": [
        acw_force(
            "chancellorsville-devens", UE, "Devens's 1st Division", XI, US,
            "On the far right of the army, facing south along the Orange Turnpike with its flank in the air, it was "
            "cooking supper when Jackson's divisions burst out of the woods behind it at about half past five on 2 May. "
            "Von Gilsa's brigade broke at once, and McLean's soon after; Devens was wounded.",
            [xi_bde("Von Gilsa's 1st Brigade", "Col Leopold von Gilsa", ["41st New York", "45th New York", "54th New York", "153rd Pennsylvania"]),
             xi_bde("McLean's 2nd Brigade", "Brig-Gen Nathaniel C. McLean", ["17th Connecticut", "25th Ohio", "55th Ohio", "75th Ohio", "107th Ohio"]),
             artillery("Divisional Artillery", "Capt Julius Dieckmann", ["13th New York Battery", "Battery K, 1st Ohio Light Artillery"])],
            "Brig-Gen Charles Devens Jr",
            notes=[DIVISION, ARMS_US, XI_NOTE, "Devens was wounded, and McLean took the division."],
            period=PERIOD, missing=[("Company of the 8th New York", "A single company")]),
        acw_force(
            "chancellorsville-steinwehr", UE, "Von Steinwehr's 2nd Division", XI, US,
            "Buschbeck's brigade, in rifle pits facing the wrong way by Dowdall's Tavern, turned about and held for some "
            "twenty minutes on the line Howard rallied there, with Wiedrich's guns, before it too was swept away.",
            [xi_bde("Buschbeck's 1st Brigade", "Col Adolphus Buschbeck", ["29th New York", "154th New York", "27th Pennsylvania", "73rd Pennsylvania"]),
             artillery("Divisional Artillery", "Capt Michael Wiedrich", ["Battery I, 1st New York Light Artillery", "2nd New York Battery"])],
            "Brig-Gen Adolph von Steinwehr",
            notes=[DIVISION, ARMS_US, XI_NOTE],
            period=PERIOD, missing=[("Barlow's 2nd Brigade", "Sent off to support Sickles's advance, it was away when Jackson struck")]),
        acw_force(
            "chancellorsville-schurz", UE, "Schurz's 3rd Division", XI, US,
            "In the centre of the corps, Schurz had turned some of his regiments to face west, and they fought for a while "
            "in the open fields by the Wilderness Church before the flood of Jackson's men carried them away. Dilger's "
            "battery fell back down the turnpike firing, one gun at a time.",
            [xi_bde("Schimmelfennig's 1st Brigade", "Brig-Gen Alexander Schimmelfennig",
                    ["82nd Illinois", "68th New York", "157th New York", "61st Ohio", "74th Pennsylvania"]),
             xi_bde("Krzyzanowski's 2nd Brigade", "Col Wladimir Krzyzanowski",
                    ["58th New York", "119th New York", "75th Pennsylvania", "26th Wisconsin", "82nd Ohio"]),
             artillery("Divisional Artillery", "Capt Hubert Dilger", ["Battery I, 1st Ohio Light Artillery", "Battery C, 1st West Virginia Light Artillery"])],
            "Maj-Gen Carl Schurz",
            notes=[DIVISION, ARMS_US, XI_NOTE, "The 82nd Ohio, unattached, goes with Krzyzanowski's brigade."],
            period=PERIOD),
        us_force(
            "chancellorsville-birney", "Birney's 1st Division", III, "Brig-Gen David B. Birney",
            "On 2 May Sickles pushed it south past Hazel Grove to Catharine Furnace, attacking what he took for Lee's "
            "army in retreat; it was Jackson's column marching round the Federal flank. Cut off by the rout, it fought "
            "its way back at night, and on the 3rd was ordered off Hazel Grove, which the Confederate guns took at once.",
            [("Graham's 1st Brigade", "Brig-Gen Charles K. Graham",
              ["57th Pennsylvania", "63rd Pennsylvania", "68th Pennsylvania", "105th Pennsylvania", "114th Pennsylvania", "141st Pennsylvania"]),
             ("Ward's 2nd Brigade", "Brig-Gen J. H. Hobart Ward", ["20th Indiana", "3rd Maine", "4th Maine", "38th New York", "40th New York", "99th Pennsylvania"]),
             ("Hayman's 3rd Brigade", "Col Samuel B. Hayman", ["17th Maine", "3rd Michigan", "5th Michigan", "1st New York", "37th New York"])],
            ["Battery B, New Jersey Light Artillery", "Battery E, 1st Rhode Island Light Artillery", "Batteries F and K, 3rd US Artillery"]),
        us_force(
            "chancellorsville-berry", "Berry's 2nd Division", III, "Maj-Gen Hiram G. Berry",
            "Sent west from Chancellorsville into the night to stop Jackson's men, it held the log breastworks at "
            "Fairview through the morning of the 3rd against attack after attack, until its ammunition gave out. Berry "
            "was killed by a sharpshooter, and Revere led the Excelsior Brigade off the field without orders.",
            [("Carr's 1st Brigade", "Brig-Gen Joseph B. Carr", ["1st Massachusetts", "11th Massachusetts", "16th Massachusetts", "11th New Jersey", "26th Pennsylvania"]),
             ("Revere's Excelsior Brigade", "Brig-Gen Joseph W. Revere",
              ["70th New York", "71st New York", "72nd New York", "73rd New York", "74th New York", "120th New York"]),
             ("Mott's 3rd Brigade", "Brig-Gen Gershom Mott",
              ["5th New Jersey", "6th New Jersey", "7th New Jersey", "8th New Jersey", "2nd New York", "115th Pennsylvania"])],
            ["Battery D, 1st New York Light Artillery", "4th New York Battery", "Battery H, 1st US Artillery"],
            notes=["Berry was killed and Carr took the division; Mott was wounded, and Revere was relieved and later "
                   "court-martialled."],
            missing=[("Battery K, 4th US Artillery", ONE_BATTERY)]),
        us_force(
            "chancellorsville-whipple", "Whipple's 3rd Division", III, "Brig-Gen Amiel W. Whipple",
            "It followed Birney south on the 2nd, with Berdan's Sharpshooters leading the attack on the Confederate "
            "wagon train at Catharine Furnace, and held the line by Fairview on the 3rd. Whipple was mortally wounded by "
            "a sharpshooter on the 4th.",
            [("Franklin's 1st Brigade", "Col Emlen Franklin", ["86th New York", "124th New York", "122nd Pennsylvania"]),
             ("Bowman's 2nd Brigade", "Col Samuel M. Bowman", ["12th New Hampshire", "84th Pennsylvania", "110th Pennsylvania"]),
             ("Berdan's Sharpshooters", "Col Hiram Berdan",
              [u("ue-inf-bl-s3", "1st US Sharpshooters"), u("ue-inf-bl-s3", "2nd US Sharpshooters")])],
            ["10th New York Battery", "Battery H, 1st Ohio Light Artillery"],
            notes=["Berdan's two regiments are Breech-loading Rifle Infantry, the most the list allows; the 1863 list has no Sharpshooter option for them."],
            missing=[("11th New York Battery", ONE_BATTERY)]),
        us_force(
            "chancellorsville-williams", "Williams's 1st Division", XII, "Brig-Gen Alpheus S. Williams",
            "Its men had been pulled out of their breastworks to follow Sickles south when Jackson struck; they ran back "
            "in the dark to find Confederates in them. On the 3rd they held the line by Fairview beside Berry's division "
            "through the morning, Ruger's brigade losing more men than any other in the corps.",
            [("Knipe's 1st Brigade", "Brig-Gen Joseph F. Knipe", ["5th Connecticut", "28th New York", "46th Pennsylvania", "128th Pennsylvania"]),
             ("Ross's 2nd Brigade", "Col Samuel Ross", ["20th Connecticut", "3rd Maryland", "123rd New York", "145th New York"]),
             ("Ruger's 3rd Brigade", "Brig-Gen Thomas H. Ruger", ["27th Indiana", "2nd Massachusetts", "13th New Jersey", "107th New York", "3rd Wisconsin"])],
            ["Battery K, 1st New York Light Artillery", "Battery M, 1st New York Light Artillery", "Battery F, 4th US Artillery"],
            notes=["Ross was wounded, and Knipe took his brigade as well."]),
        us_force(
            "chancellorsville-geary", "Geary's 2nd Division", XII, "Brig-Gen John W. Geary",
            "It held the breastworks south of the Chancellor house facing Anderson's division, and on the morning of the "
            "3rd, attacked from front and flank as the Federal line around the clearing gave way, was the last to leave "
            "it.",
            [("Candy's 1st Brigade", "Col Charles Candy", ["5th Ohio", "7th Ohio", "29th Ohio", "66th Ohio", "28th Pennsylvania", "147th Pennsylvania"]),
             ("Kane's 2nd Brigade", "Brig-Gen Thomas L. Kane",
              ["29th Pennsylvania", "109th Pennsylvania", "111th Pennsylvania", "124th Pennsylvania", "125th Pennsylvania"]),
             ("Greene's 3rd Brigade", "Brig-Gen George S. Greene", ["60th New York", "78th New York", "102nd New York", "137th New York", "149th New York"])],
            ["Battery E, Pennsylvania Light Artillery", "Battery F, Pennsylvania Light Artillery"]),
        us_force(
            "chancellorsville-hancock", "Hancock's 1st Division", f"Couch's II Corps, {HOOKER}", "Maj-Gen Winfield S. Hancock",
            "It held the eastern face of the Chancellorsville clearing on the 3rd, Miles's skirmish line keeping off "
            "McLaws's division for hours, and was the army's rearguard as it fell back past the burning Chancellor house. "
            "Miles was wounded and won the Medal of Honor.",
            [("Caldwell's 1st Brigade", "Brig-Gen John C. Caldwell", ["5th New Hampshire", "61st New York", "81st Pennsylvania", "148th Pennsylvania"]),
             bde("ue-irish-brigade", "Meagher's Irish Brigade", "Brig-Gen Thomas F. Meagher",
                 [u("ue-irish-brigade-rm", "28th Massachusetts"), u("ue-irish-brigade-sb", "63rd New York"),
                  u("ue-irish-brigade-sb", "69th New York"), u("ue-irish-brigade-sb", "88th New York"),
                  u("ue-irish-brigade-sb", "116th Pennsylvania")]),
             ("Zook's 3rd Brigade", "Brig-Gen Samuel K. Zook", ["52nd New York", "57th New York", "66th New York", "140th Pennsylvania"]),
             ("Brooke's 4th Brigade", "Col John R. Brooke",
              ["27th Connecticut", "2nd Delaware", "64th New York", "53rd Pennsylvania", "145th Pennsylvania"])],
            ["Battery B, 1st New York Light Artillery", None, "Battery C, 4th US Artillery"],
            notes=["Meagher's brigade is the list's Irish Brigade; this was Meagher's last battle with it."]),
        us_force(
            "chancellorsville-sykes", "Sykes's 2nd Division", f"Meade's V Corps, {HOOKER}", "Maj-Gen George Sykes",
            "Led the advance east along the turnpike on 1 May and met McLaws's division coming the other way. It was "
            "holding its own when Hooker ordered it back to Chancellorsville, giving up the open ground and the initiative.",
            [bde("ue-union-regulars", "Ayres's 1st Brigade", "Brig-Gen Romeyn B. Ayres",
                 [u("ue-union-regulars-inf", r) for r in ["3rd US Infantry", "4th US Infantry", "12th US Infantry", "14th US Infantry"]]),
             ("Burbank's 2nd Brigade", "Col Sidney Burbank",
              ["2nd US Infantry", "6th US Infantry", "7th US Infantry", "10th US Infantry", "11th US Infantry", "17th US Infantry"]),
             ("O'Rorke's 3rd Brigade", "Col Patrick H. O'Rorke", ["5th New York", "140th New York", "146th New York"])],
            [None, "Battery L, 1st Ohio Light Artillery", "Battery I, 5th US Artillery"],
            notes=["Ayres's brigade is the list's Union Regulars."]),
        us_force(
            "chancellorsville-newton", "Newton's 3rd Division", VI, "Maj-Gen John Newton",
            "On the morning of 3 May its columns and Burnham's Light Division stormed Marye's Heights at the second "
            "attempt, where the army had failed in December, and broke Barksdale's thin line behind the stone wall.",
            [("Shaler's 1st Brigade", "Col Alexander Shaler", ["65th New York", "67th New York", "122nd New York", "23rd Pennsylvania", "82nd Pennsylvania"]),
             ("Browne's 2nd Brigade", "Col William H. Browne", ["7th Massachusetts", "10th Massachusetts", "37th Massachusetts", "36th New York", "2nd Rhode Island"]),
             ("Wheaton's 3rd Brigade", "Brig-Gen Frank Wheaton",
              ["62nd New York", "93rd Pennsylvania", "98th Pennsylvania", "102nd Pennsylvania", "139th Pennsylvania"]),
             ("Burnham's Light Division", "Col Hiram Burnham", ["6th Maine", "31st New York", "43rd New York", "61st Pennsylvania", "5th Wisconsin"])],
            ["Batteries C and D, 1st New York Light Artillery", None, "Battery G, 2nd US Artillery", "3rd New York Battery"],
            notes=["Burnham's Light Division, a brigade of picked regiments, stormed the heights beside Newton's and "
                   "goes with it here. Browne was wounded."]),
        us_force(
            "chancellorsville-howe", "Howe's 2nd Division", VI, "Brig-Gen Albion P. Howe",
            "Took the heights south of Marye's on the 3rd beside Newton. On the 4th, with Sedgwick's corps cut off at "
            "Salem Church, it faced Early's attack from Fredericksburg and held long enough for the corps to recross "
            "the river at Banks's Ford that night.",
            [("Grant's Vermont Brigade", "Col Lewis A. Grant",
              ["26th New Jersey", "2nd Vermont", "3rd Vermont", "4th Vermont", "5th Vermont", "6th Vermont"]),
             ("Neill's 3rd Brigade", "Brig-Gen Thomas H. Neill", ["7th Maine", "21st New Jersey", "20th New York", "33rd New York", "49th New York", "77th New York"])],
            ["1st New York Battery", "Battery F, 5th US Artillery"]),
        us_force(
            "chancellorsville-brooks", "Brooks's 1st Division", VI, "Brig-Gen William T. H. Brooks",
            "Led Sedgwick's march west from Fredericksburg on the 3rd and ran into Wilcox's brigade at Salem Church late "
            "in the afternoon; Bartlett's men broke into the churchyard before the Confederate reserves threw them out.",
            [("Brown's New Jersey Brigade", "Col Henry W. Brown", ["1st New Jersey", "2nd New Jersey", "3rd New Jersey", "15th New Jersey", "23rd New Jersey"]),
             ("Bartlett's 2nd Brigade", "Brig-Gen Joseph J. Bartlett", ["5th Maine", "16th New York", "27th New York", "121st New York", "96th Pennsylvania"]),
             ("Russell's 3rd Brigade", "Brig-Gen David A. Russell",
              ["18th New York", "32nd New York", "49th Pennsylvania", "95th Pennsylvania", "119th Pennsylvania"])],
            ["Battery A, Massachusetts Light Artillery", "Battery A, New Jersey Light Artillery", "Battery D, 2nd US Artillery"],
            notes=["Brown was wounded."],
            missing=[("Battery A, Maryland Light Artillery", ONE_BATTERY)]),

        cs_force(
            "chancellorsville-rodes", "Rodes's Division", SECOND, "Brig-Gen Robert E. Rodes",
            "Led Jackson's twelve-mile march round the Federal army on 2 May, and at about half past five burst out of "
            "the woods on the XI Corps' open flank, Doles's and Colquitt's brigades in front; Howard's corps broke and "
            "fled. When Jackson and Hill fell that night, Rodes took the corps until Stuart came up.",
            [("Rodes's Brigade", "Col Edward A. O'Neal", ["3rd Alabama", "5th Alabama", "6th Alabama", "12th Alabama", "26th Alabama"]),
             ("Colquitt's Brigade", "Brig-Gen Alfred H. Colquitt", ["6th Georgia", "19th Georgia", "23rd Georgia", "27th Georgia", "28th Georgia"]),
             ("Ramseur's Brigade", "Brig-Gen Stephen D. Ramseur", ["2nd North Carolina", "4th North Carolina", "14th North Carolina", "30th North Carolina"]),
             ("Doles's Brigade", "Brig-Gen George P. Doles", ["4th Georgia", "12th Georgia", "21st Georgia", "44th Georgia"]),
             ("Iverson's Brigade", "Brig-Gen Alfred Iverson Jr", ["5th North Carolina", "12th North Carolina", "20th North Carolina", "23rd North Carolina"])],
            ("Carter's Battalion", "Lt-Col Thomas H. Carter", ["Reese's Alabama Battery", "King William Artillery", "Orange Artillery", "Morris Artillery"]),
            notes=["D. H. Hill's old division; Rodes led it for the first time. O'Neal, Ramseur and Iverson were wounded."]),
        cs_force(
            "chancellorsville-colston", "Trimble's Division", SECOND, "Brig-Gen Raleigh E. Colston",
            "The second line of Jackson's attack, its men caught up with Rodes's in the confusion of the woods. On the 3rd "
            "it fought at Fairview, where Paxton was killed leading the Stonewall Brigade.",
            [("Paxton's Stonewall Brigade", "Brig-Gen Elisha F. Paxton", ["2nd Virginia", "4th Virginia", "5th Virginia", "27th Virginia", "33rd Virginia"]),
             ("Jones's Brigade", "Brig-Gen John R. Jones", ["21st Virginia", "42nd Virginia", "44th Virginia", "48th Virginia", "50th Virginia"]),
             ("Colston's Brigade", "Col Edward T. H. Warren", ["1st North Carolina", "3rd North Carolina", "10th Virginia", "23rd Virginia", "37th Virginia"]),
             ("Nicholls's Brigade", "Brig-Gen Francis T. Nicholls", ["1st Louisiana", "2nd Louisiana", "10th Louisiana", "14th Louisiana", "15th Louisiana"])],
            ("Jones's Battalion", "Lt-Col Hilary P. Jones", ["Charlottesville Artillery", "Staunton Artillery", "Courtney Artillery", "Louisiana Guard Artillery"]),
            notes=["Jackson's old division, led by Colston while Trimble recovered from his wound. The list's Stonewall "
                   "Brigade ends in April 1863, so Paxton's Virginians are built from the main list.",
                   "Jones left the field sick, and Garnett, who took his brigade, was mortally wounded; Warren and Nicholls "
                   "were wounded too."]),
        cs_force(
            "chancellorsville-ap-hill", "A. P. Hill's Light Division", SECOND, "Maj-Gen Ambrose P. Hill",
            "Last in Jackson's column, it came up after dark to take the lead. As Jackson rode back from scouting ahead, "
            "men of Lane's 18th North Carolina fired on his party in the dark and wounded him three times; Hill was "
            "wounded soon after. On the 3rd its brigades, under Heth, attacked the Federal works at Fairview.",
            [("Heth's Brigade", "Brig-Gen Henry Heth", ["40th Virginia", "47th Virginia", "55th Virginia", "22nd Virginia Battalion"]),
             ("Thomas's Brigade", "Brig-Gen Edward L. Thomas", ["14th Georgia", "35th Georgia", "45th Georgia", "49th Georgia"]),
             ("Lane's Brigade", "Brig-Gen James H. Lane",
              ["7th North Carolina", "18th North Carolina", "28th North Carolina", "33rd North Carolina", "37th North Carolina"]),
             ("McGowan's Brigade", "Brig-Gen Samuel McGowan",
              ["1st South Carolina", "1st South Carolina Rifles", "12th South Carolina", "13th South Carolina", "14th South Carolina"]),
             ("Archer's Brigade", "Brig-Gen James J. Archer", ["13th Alabama", "5th Alabama Battalion", "1st Tennessee", "7th Tennessee", "14th Tennessee"]),
             ("Pender's Brigade", "Brig-Gen William D. Pender",
              ["13th North Carolina", "16th North Carolina", "22nd North Carolina", "34th North Carolina", "38th North Carolina"])],
            ("Walker's Battalion", "Col R. Lindsay Walker",
             ["Pee Dee Artillery", "Crenshaw Battery", "Letcher Artillery", "Purcell Artillery"]),
            missing=[("Fredericksburg Artillery", "An 1863 battalion takes at most four batteries")],
            notes=["Hill was wounded, then Heth and Pender; McGowan was wounded too. Archer's brigade took Hazel Grove "
                   "when Sickles gave it up on the 3rd."]),
        cs_force(
            "chancellorsville-mclaws", "McLaws's Division", FIRST, "Maj-Gen Lafayette McLaws",
            "Met Sykes's advance on the turnpike on 1 May, and pressed the Chancellorsville clearing from the east on the "
            "3rd. Then it marched back towards Fredericksburg, where its brigades helped stop Sedgwick at Salem Church and "
            "drive him over the river.",
            [elite("Wofford's Brigade", "Brig-Gen William T. Wofford", ["16th Georgia", "18th Georgia", "24th Georgia", "Cobb's Legion", "Phillips's Legion"]),
             ("Semmes's Brigade", "Brig-Gen Paul J. Semmes", ["10th Georgia", "50th Georgia", "51st Georgia", "53rd Georgia"]),
             elite("Kershaw's Brigade", "Brig-Gen Joseph B. Kershaw",
                   ["2nd South Carolina", "3rd South Carolina", "7th South Carolina", "8th South Carolina", "15th South Carolina", "3rd South Carolina Battalion"]),
             bde("ce-barksdale", "Barksdale's Mississippians", "Brig-Gen William Barksdale",
                 [u("ce-barksdale-rm", r) for r in ["13th Mississippi", "17th Mississippi", "18th Mississippi", "21st Mississippi"]])],
            ("Cabell's Battalion", "Col Henry C. Cabell", ["Troup Artillery", "Pulaski Artillery", "1st Richmond Howitzers", "Manly's Battery"]),
            notes=["Wofford's and Kershaw's are Elite Brigades of the ANV, and Barksdale's its Mississippians.",
                   "Barksdale's brigade stayed at Fredericksburg with Early and held the stone wall on Marye's Heights "
                   "until Sedgwick's storm broke it on the 3rd."]),
        cs_force(
            "chancellorsville-rh-anderson", "R. H. Anderson's Division", FIRST, "Maj-Gen Richard H. Anderson",
            "Its brigades dug in at Zoan Church to meet Hooker's advance, then pressed the Federal line from the south "
            "and east on the 3rd, linking with Jackson's corps at Hazel Grove. Wilcox's brigade, watching Banks's Ford, "
            "fell back before Sedgwick and stopped him at Salem Church that afternoon.",
            [("Wilcox's Brigade", "Brig-Gen Cadmus M. Wilcox", ["8th Alabama", "9th Alabama", "10th Alabama", "11th Alabama", "14th Alabama"]),
             ("Wright's Brigade", "Brig-Gen Ambrose R. Wright", ["3rd Georgia", "22nd Georgia", "48th Georgia", "2nd Georgia Battalion"]),
             ("Mahone's Brigade", "Brig-Gen William Mahone", ["6th Virginia", "12th Virginia", "16th Virginia", "41st Virginia", "61st Virginia"]),
             ("Posey's Brigade", "Brig-Gen Carnot Posey", ["12th Mississippi", "16th Mississippi", "19th Mississippi", "48th Mississippi"]),
             ("Perry's Florida Brigade", "Brig-Gen Edward A. Perry", ["2nd Florida", "5th Florida", "8th Florida"])],
            ("Garnett's Battalion", "Lt-Col John J. Garnett",
             ["Grandy's Norfolk Battery", "Lewis's Virginia Battery", "Donaldsonville Artillery", "Moore's Virginia Battery"])),
        cs_force(
            "chancellorsville-early", "Early's Division", SECOND, "Maj-Gen Jubal A. Early",
            "Left with Barksdale's brigade to hold the heights at Fredericksburg against Sedgwick's whole corps, it was "
            "driven off Marye's Heights on the 3rd. On the 4th it retook them, and attacked Sedgwick's flank at Salem "
            "Church beside McLaws and Anderson.",
            [("Gordon's Brigade", "Brig-Gen John B. Gordon", ["13th Georgia", "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"]),
             ("Hoke's Brigade", "Brig-Gen Robert F. Hoke",
              ["6th North Carolina", "21st North Carolina", "54th North Carolina", "57th North Carolina", "1st North Carolina Sharpshooter Battalion"]),
             ("Smith's Brigade", "Brig-Gen William Smith", ["13th Virginia", "49th Virginia", "52nd Virginia", "58th Virginia"]),
             ("Hays's Louisiana Brigade", "Brig-Gen Harry T. Hays", ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana"])],
            ("Andrews's Battalion", "Lt-Col R. Snowden Andrews", ["Chesapeake Artillery", "Alleghany Artillery", "1st Maryland Battery", "Lee Artillery"]),
            notes=["Hoke was wounded at Salem Church."]),
        acw_force(
            "chancellorsville-artillery", CE, "First Corps Artillery", FIRST, CS,
            "Alexander's battalion rolled its guns onto Hazel Grove as soon as Sickles gave it up on the 3rd, and with "
            "the Second Corps' batteries swept the Chancellorsville clearing until the Federal line broke. The "
            "Washington Artillery stayed on Marye's Heights with Early and lost guns there when Sedgwick stormed them.",
            [battalion("Alexander's Battalion", "Col E. Porter Alexander", ["Bath Artillery", "Bedford Artillery", "Madison Light Artillery"]),
             battalion("Alexander's Battalion (Huger)", "Maj Frank Huger", ["Parker's Battery", "Brooks Artillery", "Ashland Artillery"]),
             battalion("The Washington Artillery", "Col James B. Walton",
                       ["Washington Artillery, 1st Company", "Washington Artillery, 2nd Company", "Washington Artillery, 3rd Company",
                        "Washington Artillery, 4th Company"], ["ce-art-12pdr", "ce-art-how-32", "ce-art-how-32", "ce-art-3in-31"])],
            None,
            notes=["The First Corps' two reserve battalions are a force here, its Commanding General unnamed. A force of "
                   "guns alone is far over the list's share of batteries, which shows as a historical departure. Alexander's six "
                   "batteries are more than an 1863 battalion takes, so they're two here, the second under his major, Huger.", GUNS_CS],
            period=PERIOD),
        acw_force(
            "chancellorsville-stuart", CE, "Stuart's Cavalry", LEE, CS,
            "Fitz Lee's troopers found that the Federal right lay open and guided Jackson's column round it, and "
            "Breathed's horse guns went forward down the turnpike with the leading infantry. When Jackson and Hill fell, "
            "Stuart took the Second Corps and led its attack on the 3rd.",
            [stuart_bde("Fitzhugh Lee's Brigade", "Brig-Gen Fitzhugh Lee", ["3rd Virginia Cavalry"],
                        ["1st Virginia Cavalry", "2nd Virginia Cavalry", "4th Virginia Cavalry"]),
             bde("ce-artillery-brigade", "Beckham's Horse Artillery", "Maj Robert F. Beckham",
                 [u("ce-art-12pdr", "Breathed's Virginia Battery", options=["horse-artillery"]),
                  u("ce-art-12pdr", "Moorman's Virginia Battery", options=["horse-artillery"])])],
            "Maj-Gen J. E. B. Stuart",
            notes=["Fitz Lee's brigade is the list's Stuart's Elite Cavalry, which takes no battery, so the horse "
                   "batteries are an artillery battalion beside it; the list allows two horse batteries."],
            period=PERIOD,
            missing=[("W. H. F. Lee's brigade", "Away to the south, harrying Stoneman's raid"),
                     ("Hampton's and W. E. Jones's brigades", "Detached"),
                     ("McGregor's and Hart's horse batteries", "The list allows only two horse batteries")]),
    ],
}

# ================================================================ The West in 1863: builders

UW = "union-west"
CW = "confederate-west"
WEST_ARMS_US = ("No order of battle gives each regiment's arms. The 1863 list allows no more than two in three of the "
                "Union's western regiments as Rifled Musket Infantry at Stamina 3 and one in three at Stamina 2, so "
                "they're built in that proportion in the order listed, with any left over as Smoothbore Musket Infantry "
                "at Stamina 3.")
WEST_ARMS_CS = ("No order of battle gives each regiment's arms. The 1863 list allows two in three Confederate regiments "
                "with rifled muskets, so they're built in that proportion in the order listed, the rest Smoothbore Musket "
                "Infantry, with the one regiment at Stamina 3 the list requires.")
WEST_GUNS = ("The orders of battle don't give the batteries' guns, so they're a mix of 12 pdr Napoleons, 3\" Rifles and "
             "6 pdrs within the list's limits; batteries listed with the division are shared out among its brigades.")
DISMOUNTED = "Dismounted cavalry fought as infantry, and are built as infantry regiments."
SIX = "A brigade takes at most six regiments"
TWO_BATTERIES = "A brigade takes at most two batteries"


def W(name, commander, regiments, batteries=(), large=None):
    return name, commander, regiments, batteries, large


def _arms(side, n):
    """The 1863 western lists' proportions of arms, in order down a force's regiments"""
    if side == US:
        kinds = ["uw-inf-rm-s3", "uw-inf-rm-s3", "uw-inf-rm-s2"] * (n // 3)
        kinds += [[], ["uw-inf-sb-s3"], ["uw-inf-rm-s3", "uw-inf-sb-s3"]][n % 3]
    else:
        kinds = ["cw-inf-rm-s2", "cw-inf-rm-s2", "cw-inf-sb-s2"] * (n // 3)
        kinds += [[], ["cw-inf-sb-s2"], ["cw-inf-rm-s2", "cw-inf-sb-s2"]][n % 3]
    return kinds


US_GUNS = ["uw-art-12pdr", "uw-art-3in", "uw-art-6pdr", "uw-art-12pdr", "uw-art-3in"]
CS_WEST_GUNS = ["cw-art-6pdr", "cw-art-12pdr", "cw-art-6pdr", "cw-art-3in", "cw-art-6pdr", "cw-art-how"]


def west_force(id_, nation, name, formation, side, commander, summary, specs, notes=(), missing=(), general=None):
    """A western force of 1863 from W() specs (or built brigades), its arms and guns assigned across the force"""
    regiments = [r for s in specs if isinstance(s, tuple) for r in s[2]]
    kinds = iter(_arms(side, len(regiments)))
    guns = iter((US_GUNS if side == US else CS_WEST_GUNS) + ["uw-art-6pdr" if side == US else "cw-art-6pdr"] * 20)
    p = "uw" if side == US else "cw"
    brigades = []
    for s in specs:
        if isinstance(s, dict):
            brigades.append(s)
            continue
        bname, bcmd, regs, batteries, large = s
        units = []
        for r in regs:
            kind = next(kinds)
            units.append(u("cw-inf-sb-s3" if r == large else kind, r))
        units += [b if isinstance(b, dict) else u(next(guns), b) for b in batteries]
        brigades.append(bde(f"{p}-infantry-brigade", bname, bcmd, units))
    arms = WEST_ARMS_US if side == US else WEST_ARMS_CS
    return acw_force(id_, nation, name, formation, side, summary, brigades, commander,
                     notes=[DIVISION, arms, WEST_GUNS] + list(notes), missing=missing, period=PERIOD, general=general)


def us_west(id_, name, formation, commander, summary, specs, notes=(), missing=()):
    return west_force(id_, UW, name, formation, US, commander, summary, specs, notes, missing)


def cs_west(id_, name, formation, commander, summary, specs, notes=(), missing=()):
    return west_force(id_, CW, name, formation, CS, commander, summary, specs, notes, missing)


GRANT = "Grant's Army of the Tennessee"
XIII = f"McClernand's XIII Corps, {GRANT}"
XV = f"Sherman's XV Corps, {GRANT}"
XVII = f"McPherson's XVII Corps, {GRANT}"
PEMBERTON = "Pemberton's Army of Mississippi"

# ================================================================ Champion Hill, 16 May 1863

CHAMPION_HILL = {
    "id": "champion-hill", "name": "Champion Hill", "date": "16 May 1863", "campaign": ACW,
    "summary": "Having crossed the Mississippi below Vicksburg and taken Jackson, Grant turned west towards the "
               "fortress, and Pemberton came out to meet him. They met on Champion Hill, a ridge across the roads east "
               "of Edwards Station. In the late morning Hovey's division stormed the hill and took its crest and guns, "
               "while Logan's swung round its northern end towards the Confederates' only road of retreat. Bowen's "
               "division counter-attacked and drove Hovey off the hill, but ran out of ammunition against Crocker's "
               "brigades and the massed Federal guns; the hill changed hands three times. Loring, on the right, never "
               "came in, and when Pemberton's line broke his division was cut off and marched away. Pemberton fell back "
               "into Vicksburg, and the siege began three days later.",
    "sources": [wiki("Battle_of_Champion_Hill_order_of_battle:_Union", "Battle of Champion Hill order of battle: Union"),
                wiki("Battle_of_Champion_Hill_order_of_battle:_Confederate", "Battle of Champion Hill order of battle: Confederate"),
                wiki("Battle_of_Champion_Hill", "Battle of Champion Hill")],
    "forces": [
        us_west("champion-hill-hovey", "Hovey's 12th Division", XIII, "Brig-Gen Alvin P. Hovey",
                "Hovey's men stormed up the wooded slopes at midday, took the crest by the crossroads and the batteries on "
                "it, then were driven back down the hill by Bowen's counter-attack. They lost a third of their number, "
                "and Hovey called the hill a hill of death.",
                [W("McGinnis's 1st Brigade", "Brig-Gen George F. McGinnis",
                   ["11th Indiana", "24th Indiana", "34th Indiana", "46th Indiana", "29th Wisconsin"], ["2nd Ohio Battery", "16th Ohio Battery"]),
                 W("Slack's 2nd Brigade", "Col James R. Slack", ["47th Indiana", "24th Iowa", "28th Iowa", "56th Ohio"],
                   ["Battery A, 1st Missouri Light Artillery"])],
                missing=[("Company C, 1st Indiana Cavalry", "A single company")]),
        us_west("champion-hill-logan", "Logan's 3rd Division", XVII, "Maj-Gen John A. Logan",
                "On Hovey's right, it swung round the northern end of the hill, and Stevenson's brigade crossed the "
                "Jackson road behind the Confederate flank, cutting the army's road of retreat until it was called back.",
                [W("Smith's 1st Brigade", "Brig-Gen John E. Smith", ["20th Illinois", "31st Illinois", "45th Illinois", "124th Illinois", "23rd Indiana"],
                   ["Battery D, 1st Illinois Light Artillery"]),
                 W("Leggett's 2nd Brigade", "Brig-Gen Mortimer D. Leggett", ["30th Illinois", "20th Ohio", "68th Ohio", "78th Ohio"],
                   ["Battery L, 2nd Illinois Light Artillery"]),
                 W("Stevenson's 3rd Brigade", "Brig-Gen John D. Stevenson", ["8th Illinois", "81st Illinois", "7th Missouri", "32nd Ohio"],
                   ["Battery H, 1st Michigan Light Artillery", "3rd Ohio Battery"])]),
        us_west("champion-hill-crocker", "Crocker's 7th Division", XVII, "Brig-Gen Marcellus M. Crocker",
                "Sent in to save Hovey's broken division, Boomer's and Holmes's brigades met Bowen's men near the crest "
                "and stopped them; Sanborn's went in beside Logan's.",
                [W("Sanborn's 1st Brigade", "Col John B. Sanborn", ["48th Indiana", "59th Indiana", "4th Minnesota", "18th Wisconsin"],
                   ["Battery M, 1st Missouri Light Artillery", "11th Ohio Battery"]),
                 W("Holmes's 2nd Brigade", "Col Samuel A. Holmes", ["17th Iowa", "10th Missouri"], ["6th Wisconsin Battery"]),
                 W("Boomer's 3rd Brigade", "Col George B. Boomer", ["93rd Illinois", "5th Iowa", "10th Iowa", "26th Missouri"],
                   ["12th Wisconsin Battery"])],
                ["Quinby had returned to the division that morning, but left Crocker in command as he was already deploying it."],
                [("Company E, 24th Missouri", "A single company")]),
        us_west("champion-hill-osterhaus", "Osterhaus's 9th Division", XIII, "Brig-Gen Peter J. Osterhaus",
                "On the middle road, it skirmished with Loring's division through the day and pushed on only as the "
                "Confederates gave way.",
                [W("Garrard's 1st Brigade", "Brig-Gen Theophilus T. Garrard", ["118th Illinois", "49th Indiana", "69th Indiana", "7th Kentucky"],
                   ["Battery G, 1st Michigan Light Artillery"]),
                 W("Lindsey's 2nd Brigade", "Col Daniel W. Lindsey", ["22nd Kentucky", "16th Ohio", "42nd Ohio", "114th Ohio"], ["1st Wisconsin Battery"])],
                missing=[("3rd Illinois Cavalry (three companies)", "Too few for a cavalry brigade")]),
        us_west("champion-hill-carr", "Carr's 14th Division", XIII, "Brig-Gen Eugene A. Carr",
                "Behind Hovey on the Jackson road, it came up too late to fight for the hill and led the pursuit. The "
                "next morning Lawler's brigade charged the Confederate bridgehead at the Big Black River and broke it in "
                "minutes.",
                [W("Benton's 1st Brigade", "Brig-Gen William P. Benton", ["33rd Illinois", "99th Illinois", "8th Indiana", "18th Indiana"],
                   ["Battery A, 2nd Illinois Light Artillery"]),
                 W("Lawler's 2nd Brigade", "Brig-Gen Michael K. Lawler", ["21st Iowa", "22nd Iowa", "23rd Iowa", "11th Wisconsin"], ["1st Indiana Battery"])],
                missing=[("2nd Illinois and 6th Missouri Cavalry", "Unattached; scouting the roads")]),
        us_west("champion-hill-smith", "A. J. Smith's 10th Division", XIII, "Brig-Gen Andrew J. Smith",
                "On the Raymond road in the south, facing Loring, it held back under McClernand's cautious orders, then "
                "pressed Loring's rearguard as the Confederates retreated; Tilghman was killed by one of its batteries.",
                [W("Burbridge's 1st Brigade", "Brig-Gen Stephen G. Burbridge", ["16th Indiana", "67th Indiana", "83rd Ohio", "23rd Wisconsin"],
                   ["Chicago Mercantile Battery"]),
                 W("Landram's 2nd Brigade", "Col William J. Landram",
                   ["77th Illinois", "97th Illinois", "108th Illinois", "130th Illinois", "19th Kentucky", "48th Ohio"], ["17th Ohio Battery"])],
                missing=[("Company C, 4th Indiana Cavalry", "A single company")]),
        us_west("champion-hill-blair", "Blair's 2nd Division", f"Sherman's XV Corps, attached to McClernand's XIII Corps, {GRANT}",
                "Maj-Gen Francis P. Blair Jr",
                "Following A. J. Smith's division on the Raymond road, it was hardly engaged.",
                [W("Giles Smith's 1st Brigade", "Col Giles A. Smith",
                   ["113th Illinois", "116th Illinois", "6th Missouri", "8th Missouri", "13th US Infantry (1st Battalion)"],
                   ["Battery A, 1st Illinois Light Artillery"]),
                 W("Kilby Smith's 2nd Brigade", "Col Thomas Kilby Smith", ["55th Illinois", "127th Illinois", "83rd Indiana", "54th Ohio", "57th Ohio"],
                   ["Battery B, 1st Illinois Light Artillery"])]),

        cs_west("champion-hill-stevenson", "Stevenson's Division", PEMBERTON, "Maj-Gen Carter L. Stevenson",
                "Held the crest of Champion Hill and the road north of it against Hovey and Logan. Cumming's brigade at the "
                "crossroads was overrun and Lee's and Barton's driven off the hill, losing guns and hundreds taken; "
                "Reynolds's brigade guarded the wagon train.",
                [W("Barton's Brigade", "Brig-Gen Seth M. Barton", ["40th Georgia", "41st Georgia", "42nd Georgia", "43rd Georgia", "52nd Georgia"],
                   ["Cherokee Artillery"]),
                 W("Lee's Brigade", "Brig-Gen Stephen D. Lee", ["20th Alabama", "23rd Alabama", "30th Alabama", "31st Alabama", "46th Alabama"],
                   ["Waddell's Alabama Battery"], large="20th Alabama"),
                 W("Cumming's Brigade", "Brig-Gen Alfred Cumming", ["34th Georgia", "36th Georgia", "39th Georgia", "56th Georgia", "57th Georgia"],
                   ["Botetourt Artillery", "Company A, 1st Mississippi Light Artillery"]),
                 W("Reynolds's Brigade", "Col Alexander W. Reynolds", ["3rd Tennessee", "31st Tennessee", "43rd Tennessee", "59th Tennessee"],
                   ["3rd Maryland Battery"])],
                ["The division's two batteries go with Cumming's brigade, which they served at the crossroads; their "
                 "commander, Major Anderson, was killed."]),
        cs_west("champion-hill-bowen", "Bowen's Division", PEMBERTON, "Brig-Gen John S. Bowen",
                "In the early afternoon Cockrell's Missourians and Green's Arkansans counter-attacked up the hill, drove "
                "Hovey's men off the crest and back nearly a mile and retook the guns, until, out of ammunition and "
                "unsupported, they were driven back in turn.",
                [W("Cockrell's 1st Missouri Brigade", "Brig-Gen Francis M. Cockrell",
                   ["1st Missouri", "2nd Missouri", "3rd Missouri", "5th Missouri", "6th Missouri"],
                   ["Guibor's Missouri Battery", "Landis's Missouri Battery"], large="1st Missouri"),
                 W("Green's Brigade", "Brig-Gen Martin E. Green",
                   ["15th Arkansas", "19th Arkansas", "20th Arkansas", "21st Arkansas", "1st Missouri Cavalry (dismounted)", "3rd Missouri Cavalry (dismounted)"],
                   ["Dawson's Missouri Battery", "Lowe's Missouri Battery"])],
                [DISMOUNTED],
                [("Wade's Missouri Battery", TWO_BATTERIES),
                 ("12th Arkansas Sharpshooter Battalion and 1st Arkansas Cavalry Battalion", SIX),
                 ("Wirt Adams's Cavalry and the 20th Mississippi Mounted Infantry", "Scouting the army's flanks")]),
        cs_west("champion-hill-loring", "Loring's Division", PEMBERTON, "Maj-Gen William W. Loring",
                "On the Confederate right on the Raymond road, Loring was slow to answer Pemberton's calls for help and came "
                "too late. Cut off when the line broke, it lost Tilghman, killed holding the rear, abandoned its guns and "
                "marched away to join Johnston, never reaching Vicksburg.",
                [W("Tilghman's Brigade", "Brig-Gen Lloyd Tilghman", ["1st Confederate Battalion", "6th Mississippi", "23rd Mississippi", "26th Mississippi"],
                   ["Company C, 14th Mississippi Artillery Battalion", "Company D, 1st Mississippi Light Artillery"], large="6th Mississippi"),
                 W("Buford's Brigade", "Brig-Gen Abraham Buford",
                   ["27th Alabama", "35th Alabama", "54th Alabama", "55th Alabama", "9th Arkansas", "12th Louisiana"], ["Pointe Coupee Artillery"]),
                 W("Featherston's Brigade", "Brig-Gen Winfield S. Featherston",
                   ["3rd Mississippi", "22nd Mississippi", "31st Mississippi", "33rd Mississippi", "1st Mississippi Sharpshooter Battalion"],
                   ["Company G, 1st Mississippi Light Artillery"])],
                ["Company G, 1st Mississippi, listed with Tilghman's brigade, goes with Featherston's here."],
                [("3rd and 7th Kentucky", SIX)]),
    ],
}

# ================================================================ Vicksburg, 18 May – 4 July 1863

VICKSBURG = {
    "id": "vicksburg", "name": "Vicksburg", "date": "18 May – 4 July 1863", "campaign": ACW,
    "summary": "After Champion Hill and the Big Black, Pemberton's army fell back into the ring of forts round "
               "Vicksburg. Grant, hoping to take the city before its defenders recovered, assaulted on 19 May and again "
               "along the whole front on the 22nd, against the Stockade Redan, the Great Redoubt, the 2nd Texas Lunette "
               "and the Railroad Redoubt; each attack was thrown back, with more than three thousand Federal losses. Grant "
               "settled down to a siege, his trenches creeping up to the Confederate works and his mines blowing a crater "
               "under the 3rd Louisiana Redan, while the gunboats shelled the town and its people sheltered in caves. "
               "Starving and with no hope of relief from Johnston, Pemberton surrendered on 4 July, the day after "
               "Gettysburg, and the Mississippi was opened to the Union.",
    "sources": [wiki("Siege_of_Vicksburg_order_of_battle:_Union", "Siege of Vicksburg order of battle: Union"),
                wiki("Siege_of_Vicksburg_order_of_battle:_Confederate", "Siege of Vicksburg order of battle: Confederate"),
                wiki("Siege_of_Vicksburg", "Siege of Vicksburg")],
    "forces": [
        us_west("vicksburg-blair", "Blair's 2nd Division", XV, "Maj-Gen Francis P. Blair Jr",
                "Led the attacks on the Stockade Redan on 19 and 22 May. On the 22nd a forlorn hope of volunteers carrying "
                "planks and ladders ran ahead of the column; few reached the ditch, and the brigades behind them were "
                "stopped on the slope.",
                [W("Giles Smith's 1st Brigade", "Col Giles A. Smith",
                   ["113th Illinois", "116th Illinois", "6th Missouri", "8th Missouri", "13th US Infantry (1st Battalion)"],
                   ["Battery A, 1st Illinois Light Artillery"]),
                 W("Kilby Smith's 2nd Brigade", "Col Thomas Kilby Smith", ["55th Illinois", "127th Illinois", "83rd Indiana", "54th Ohio", "57th Ohio"],
                   ["Battery B, 1st Illinois Light Artillery"]),
                 W("Ewing's 3rd Brigade", "Brig-Gen Hugh B. Ewing", ["30th Ohio", "37th Ohio", "47th Ohio", "4th West Virginia"],
                   ["Battery H, 1st Illinois Light Artillery", "8th Ohio Battery"])],
                ["The 13th US Infantry planted its colours on the Stockade Redan on the 19th, the only regiment to reach it; "
                 "its commander was killed."]),
        us_west("vicksburg-steele", "Steele's 1st Division", XV, "Maj-Gen Frederick Steele",
                "On the far right of the line by the river, it attacked the Confederate works north of the Stockade Redan "
                "on the 22nd and was stopped in the ravines below them.",
                [W("Manter's 1st Brigade", "Col Francis H. Manter",
                   ["13th Illinois", "27th Missouri", "29th Missouri", "30th Missouri", "31st Missouri", "32nd Missouri"], ["1st Iowa Battery"]),
                 W("Woods's 2nd Brigade", "Col Charles R. Woods",
                   ["25th Iowa", "31st Iowa", "3rd Missouri", "12th Missouri", "17th Missouri", "76th Ohio"], ["Battery F, 2nd Missouri Light Artillery"]),
                 W("Thayer's 3rd Brigade", "Brig-Gen John M. Thayer", ["4th Iowa", "9th Iowa", "26th Iowa", "30th Iowa"], ["4th Ohio Battery"])],
                missing=[("Kane County Independent Company and a company of the 3rd Illinois Cavalry", "Single companies")]),
        us_west("vicksburg-tuttle", "Tuttle's 3rd Division", XV, "Brig-Gen James M. Tuttle",
                "Sherman's reserve on the Graveyard road. On the 22nd Mower's brigade followed Blair's columns towards the "
                "Stockade Redan, and some of its men reached the ditch before being pinned there until dark.",
                [W("Buckland's 1st Brigade", "Brig-Gen Ralph P. Buckland", ["114th Illinois", "93rd Indiana", "72nd Ohio", "95th Ohio"],
                   ["Battery E, 1st Illinois Light Artillery"]),
                 W("Mower's 2nd Brigade", "Brig-Gen Joseph A. Mower", ["47th Illinois", "5th Minnesota", "11th Missouri", "8th Wisconsin"],
                   ["2nd Iowa Battery"]),
                 W("Matthies's 3rd Brigade", "Brig-Gen Charles L. Matthies", ["8th Iowa", "12th Iowa", "35th Iowa"])],
                ["The 8th Wisconsin carried its eagle, Old Abe, into the assault."],
                [("4th Iowa Cavalry", "A single cavalry regiment: a cavalry brigade needs two")]),
        us_west("vicksburg-logan", "Logan's 3rd Division", XVII, "Maj-Gen John A. Logan",
                "Faced the Great Redoubt and the 3rd Louisiana Redan on the Jackson road. Its assaults of the 22nd failed; "
                "on 25 June, after a month of digging, its mine blew a crater under the redan and the 45th Illinois fought "
                "in it for a day without breaking through.",
                [W("Smith's 1st Brigade", "Brig-Gen John E. Smith", ["20th Illinois", "31st Illinois", "45th Illinois", "124th Illinois", "23rd Indiana"],
                   ["Battery D, 1st Illinois Light Artillery", "Battery G, 2nd Illinois Light Artillery"]),
                 W("Leggett's 2nd Brigade", "Brig-Gen Mortimer D. Leggett", ["30th Illinois", "20th Ohio", "68th Ohio", "78th Ohio"],
                   ["Battery L, 2nd Illinois Light Artillery", "3rd Ohio Battery"]),
                 W("Stevenson's 3rd Brigade", "Brig-Gen John D. Stevenson", ["8th Illinois", "17th Illinois", "81st Illinois", "7th Missouri", "32nd Ohio"],
                   ["Battery H, 1st Michigan Light Artillery"])],
                ["The division's five batteries are shared out among its brigades."]),
        us_west("vicksburg-quinby", "Quinby's 7th Division", XVII, "Brig-Gen Isaac F. Quinby",
                "Attacked between the Great Redoubt and the 2nd Texas Lunette on the 22nd; Boomer was killed leading his "
                "brigade in a second attack sent in to support McClernand.",
                [W("Sanborn's 1st Brigade", "Col John B. Sanborn", ["48th Indiana", "59th Indiana", "4th Minnesota", "18th Wisconsin"],
                   ["Battery M, 1st Missouri Light Artillery", "11th Ohio Battery"]),
                 W("Holmes's 2nd Brigade", "Col Samuel A. Holmes", ["56th Illinois", "17th Iowa", "10th Missouri", "80th Ohio"], ["6th Wisconsin Battery"]),
                 W("Boomer's 3rd Brigade", "Col George B. Boomer", ["93rd Illinois", "5th Iowa", "10th Iowa", "26th Missouri"], ["12th Wisconsin Battery"])],
                ["John E. Smith took the division from Quinby on 3 June."],
                [("Company E, 24th Missouri", "A single company")]),
        us_west("vicksburg-mcarthur", "McArthur's 6th Division", XVII, "Brig-Gen John McArthur",
                "Its two brigades at Vicksburg went in on the 22nd, Ransom's against the works south of the Great Redoubt, "
                "where it held on below the parapet before withdrawing in the dark.",
                [W("Ransom's 2nd Brigade", "Brig-Gen Thomas E. G. Ransom",
                   ["11th Illinois", "72nd Illinois", "95th Illinois", "14th Wisconsin", "17th Wisconsin"],
                   ["Battery F, 2nd Illinois Light Artillery", "1st Minnesota Battery"]),
                 W("Hall's 3rd Brigade", "Col William Hall", ["11th Iowa", "13th Iowa", "15th Iowa", "16th Iowa"],
                   ["Battery C, 1st Missouri Light Artillery", "10th Ohio Battery"])],
                ["Battery F, 2nd Illinois, was John Wesley Powell's, who had lost an arm at Shiloh."],
                [("Reid's 1st Brigade", "Holding the post of Lake Providence")]),
        us_west("vicksburg-osterhaus", "Osterhaus's 9th Division", XIII, "Brig-Gen Peter J. Osterhaus",
                "On McClernand's left, it attacked the 2nd Texas Lunette's flank works on the 22nd and was stopped in the "
                "broken ground below them.",
                [W("Lee's 1st Brigade", "Brig-Gen Albert L. Lee", ["118th Illinois", "49th Indiana", "69th Indiana", "7th Kentucky", "120th Ohio"],
                   ["Battery F, 1st Michigan Light Artillery"]),
                 W("Lindsey's 2nd Brigade", "Col Daniel W. Lindsey", ["54th Indiana", "22nd Kentucky", "16th Ohio", "42nd Ohio", "114th Ohio"],
                   ["1st Wisconsin Battery"])],
                ["Lee was wounded on the 19th, and Keigwin took his brigade."],
                [("Companies of the 2nd and 3rd Illinois and 6th Missouri Cavalry", "Scouting the army's rear")]),
        us_west("vicksburg-smith", "A. J. Smith's 10th Division", XIII, "Brig-Gen Andrew J. Smith",
                "Attacked the 2nd Texas Lunette on the 22nd; Burbridge's men planted their flags on its slope and clung "
                "there under fire for hours before falling back at dark.",
                [W("Burbridge's 1st Brigade", "Brig-Gen Stephen G. Burbridge",
                   ["16th Indiana", "60th Indiana", "67th Indiana", "83rd Ohio", "96th Ohio", "23rd Wisconsin"], ["Chicago Mercantile Battery"]),
                 W("Landram's 2nd Brigade", "Col William J. Landram", ["77th Illinois", "97th Illinois", "130th Illinois", "19th Kentucky", "48th Ohio"],
                   ["17th Ohio Battery"])]),
        us_west("vicksburg-carr", "Carr's 14th Division", XIII, "Brig-Gen Eugene A. Carr",
                "On the 22nd Lawler's Iowans and Wisconsin men stormed the Railroad Redoubt and broke into it, the only "
                "Federal lodgement of the day; Waul's Texas Legion drove them out that evening. McClernand's claims of "
                "success led Grant to renew the attacks elsewhere at heavy cost.",
                [W("Benton's 1st Brigade", "Brig-Gen William P. Benton", ["33rd Illinois", "99th Illinois", "8th Indiana", "18th Indiana"],
                   ["Battery A, 2nd Illinois Light Artillery", u("uw-art-3in", "1st US Infantry (siege guns)")]),
                 W("Lawler's 2nd Brigade", "Brig-Gen Michael K. Lawler", ["21st Iowa", "22nd Iowa", "23rd Iowa", "11th Wisconsin"], ["1st Indiana Battery"])],
                ["The siege guns served by the 1st US Infantry are a 3\" Rifle battery."]),
        us_west("vicksburg-hovey", "Hovey's 12th Division", XIII, "Brig-Gen Alvin P. Hovey",
                "Held McClernand's line south of the railroad, facing Lee's brigade, through the assaults and the siege.",
                [W("McGinnis's 1st Brigade", "Brig-Gen George F. McGinnis",
                   ["11th Indiana", "24th Indiana", "34th Indiana", "46th Indiana", "29th Wisconsin"], ["2nd Ohio Battery", "16th Ohio Battery"]),
                 W("Slack's 2nd Brigade", "Col James R. Slack", ["87th Illinois", "47th Indiana", "24th Iowa", "28th Iowa", "56th Ohio"],
                   ["Battery A, 1st Missouri Light Artillery"])]),

        cs_west("vicksburg-stevenson", "Stevenson's Division", PEMBERTON, "Maj-Gen Carter L. Stevenson",
                "Held the southern half of the lines, from the railroad to the river. On the 22nd Lee's brigade lost the "
                "Railroad Redoubt to Lawler's men, and Waul's Texas Legion retook it that evening.",
                [W("Barton's Brigade", "Brig-Gen Seth M. Barton", ["40th Georgia", "41st Georgia", "42nd Georgia", "43rd Georgia", "52nd Georgia"],
                   ["Pettus Flying Artillery", "Pointe Coupee Artillery (Companies A and C)"]),
                 W("Cumming's Brigade", "Brig-Gen Alfred Cumming", ["34th Georgia", "36th Georgia", "39th Georgia", "56th Georgia", "57th Georgia"],
                   ["Cherokee Artillery"]),
                 W("Lee's Brigade", "Brig-Gen Stephen D. Lee", ["20th Alabama", "23rd Alabama", "30th Alabama", "31st Alabama", "46th Alabama"],
                   ["Waddell's Alabama Battery"], large="20th Alabama"),
                 W("Reynolds's Brigade", "Col Alexander W. Reynolds", ["3rd Tennessee", "39th Tennessee", "43rd Tennessee", "59th Tennessee"],
                   ["3rd Maryland Battery"]),
                 W("Waul's Texas Legion", "Col Thomas N. Waul", ["1st Battalion, Waul's Legion", "2nd Battalion, Waul's Legion"],
                   ["Wall's Artillery Company"])],
                ["Waul's Legion, unattached, held the line behind the Railroad Redoubt and goes with the division. Garrott of "
                 "the 20th Alabama was killed by a sharpshooter in June."],
                [("Waul's cavalry battalion", "A single battalion")]),
        cs_west("vicksburg-forney", "Forney's Division", PEMBERTON, "Maj-Gen John H. Forney",
                "Held the centre of the lines, from the Great Redoubt and the 3rd Louisiana Redan to the 2nd Texas "
                "Lunette, against the XVII Corps and McClernand's right; it threw back every attack of the 22nd, and Hébert's "
                "Louisianans held the crater after the mine of 25 June.",
                [W("Hébert's Brigade", "Brig-Gen Louis Hébert",
                   ["3rd Louisiana", "21st Louisiana", "36th Mississippi", "37th Mississippi", "38th Mississippi", "43rd Mississippi"],
                   ["Company C, 2nd Alabama Artillery Battalion", "Appeal Battery"]),
                 W("Moore's Brigade", "Brig-Gen John C. Moore",
                   ["37th Alabama", "40th Alabama", "42nd Alabama", "35th Mississippi", "40th Mississippi", "2nd Texas"],
                   ["Sengstak's Alabama Battery", "Pointe Coupee Artillery (Company B)"], large="2nd Texas")],
                ["The 2nd Texas held the lunette that bears its name."],
                [("7th Mississippi Battalion", SIX), ("1st Mississippi Light Artillery (six companies)", "Serving heavy guns in the lines")]),
        cs_west("vicksburg-ml-smith", "Smith's Division", PEMBERTON, "Maj-Gen Martin L. Smith",
                "Held the northern end of the lines from the Stockade Redan to the river, where Baldwin's and Shoup's "
                "Louisianans and Mississippians stopped Sherman's assaults on 19 and 22 May.",
                [W("Baldwin's Brigade", "Brig-Gen William E. Baldwin", ["17th Louisiana", "31st Louisiana", "4th Mississippi", "46th Mississippi"],
                   ["Memphis Light Artillery"], large="46th Mississippi"),
                 W("Vaughn's Brigade", "Brig-Gen John C. Vaughn", ["60th Tennessee", "61st Tennessee", "62nd Tennessee"]),
                 W("Shoup's Brigade", "Brig-Gen Francis A. Shoup", ["26th Louisiana", "27th Louisiana", "29th Louisiana"], ["McNally's Arkansas Battery"]),
                 W("Mississippi State Troops", "Brig-Gen Jeptha V. Harris", ["5th Mississippi State Troops", "3rd Mississippi State Battalion"])],
                [], [("14th Mississippi Light Artillery Battalion", "Serving guns in the lines")]),
        cs_west("vicksburg-bowen", "Bowen's Division", PEMBERTON, "Maj-Gen John S. Bowen",
                "Pemberton's reserve behind the lines, its Missouri and Arkansas brigades were sent wherever the line was "
                "pressed, and counter-attacked at the Stockade Redan and the crater. Green was killed in June; Bowen, sick "
                "with dysentery, helped arrange the surrender and died a week later.",
                [W("Cockrell's 1st Missouri Brigade", "Col Francis M. Cockrell",
                   ["1st and 4th Missouri", "2nd Missouri", "3rd Missouri", "5th Missouri", "6th Missouri"],
                   ["Guibor's Missouri Battery", "Landis's Missouri Battery"], large="1st and 4th Missouri"),
                 W("Green's Brigade", "Brig-Gen Martin E. Green",
                   ["15th Arkansas", "19th Arkansas", "20th Arkansas", "21st Arkansas", "1st Missouri Cavalry (dismounted)", "3rd Missouri Cavalry (dismounted)"],
                   ["Dawson's Missouri Battery", "Lowe's Missouri Battery"])],
                [DISMOUNTED],
                [("Wade's Missouri Battery", TWO_BATTERIES),
                 ("12th Arkansas Sharpshooter Battalion and 1st Arkansas Cavalry Battalion", SIX),
                 ("The river batteries", "Heavy guns facing the river, not built")]),
    ],
}

GREEN = {
    "chancellorsville-devens": {"Col Leopold von Gilsa": 7}, "chancellorsville-steinwehr": {"Col Adolphus Buschbeck": 7},
    "chancellorsville-schurz": {"Col Wladimir Krzyzanowski": 7}, "chancellorsville-birney": {"Col Samuel B. Hayman": 7},
    "chancellorsville-berry": {"Brig-Gen Joseph W. Revere": 7}, "chancellorsville-whipple": {"Col Samuel M. Bowman": 7},
    "chancellorsville-williams": {"Col Samuel Ross": 7}, "chancellorsville-geary": {"Col Charles Candy": 7},
    "chancellorsville-hancock": {"Col John R. Brooke": 7}, "chancellorsville-sykes": {"Col Sidney Burbank": 7},
    "chancellorsville-newton": {"Col William H. Browne": 7}, "chancellorsville-howe": {"Brig-Gen Thomas H. Neill": 7},
    "chancellorsville-brooks": {"Col Henry W. Brown": 7},
}

# ================================================================ Brandy Station, 9 June 1863

def horse(unit):
    unit["options"] = ["horse-artillery"]
    return unit


def us_cav(name, commander, regiments, battery=None):
    return bde("ue-cavalry-brigade", name, commander,
               [u("ue-cav-blc-s2", r) for r in regiments] + ([horse(battery)] if battery else []))


def cs_cav(name, commander, regiments):
    return bde("ce-cavalry-brigade", name, commander, [u("ce-cav-rc-s2-41", r) for r in regiments])


PLEASONTON = "Pleasonton's Cavalry Corps, Hooker's Army of the Potomac"
STUART = f"Stuart's Cavalry Division, {LEE}"
CAV_US = ("The Union cavalry carried breech-loading carbines by 1863, so its regiments are Breech-loading Carbine "
          "Cavalry at Stamina 2; the horse batteries ride with the cavalry brigades.")
CAV_CS = ("Stuart's own brigades are the list's Stuart's Elite Cavalry; the rest are Rifled Carbine Cavalry. The list "
          "allows two horse batteries in a force, so the others are built as field batteries.")
_hb = guns_us(["Battery K, 1st US Artillery", "Batteries B and L, 2nd US Artillery", "Battery E, 4th US Artillery"])
_gb = guns_us(["6th New York Battery", "Battery C, 3rd US Artillery"])

BRANDY_STATION = {
    "id": "brandy-station", "name": "Brandy Station", "date": "9 June 1863", "campaign": ACW,
    "summary": "As Lee's army gathered round Culpeper to march north, Pleasonton led the Federal cavalry corps, with two "
               "picked brigades of infantry, across the Rappahannock at dawn to break up Stuart's cavalry. Buford's "
               "column surprised Stuart's camps at Beverly's Ford and fought all morning round St. James Church, while "
               "Gregg's crossed lower down and swung round to Fleetwood Hill, Stuart's headquarters, behind the "
               "Confederate line. The hill changed hands again and again in charge and countercharge until the "
               "Confederates held it, and Pleasonton withdrew across the river in the evening. It was the largest "
               "cavalry battle of the war; Stuart kept the field, but the Federal troopers had shown they could now "
               "fight his men on equal terms.",
    "sources": [wiki("Battle_of_Brandy_Station_order_of_battle:_Union", "Battle of Brandy Station order of battle: Union"),
                wiki("Battle_of_Brandy_Station_order_of_battle:_Confederate", "Battle of Brandy Station order of battle: Confederate"),
                wiki("Battle_of_Brandy_Station", "Battle of Brandy Station")],
    "forces": [
        acw_force(
            "brandy-station-buford", UE, "Buford's Wing", PLEASONTON, US,
            "Crossed at Beverly's Ford in the dawn mist and surprised Jones's camps; Davis was killed leading the first "
            "charge. Buford's troopers and Ames's infantry fought W. H. F. Lee's and Jones's brigades round St. James "
            "Church and Yew Ridge until the afternoon, the 6th Pennsylvania charging the Confederate guns.",
            [us_cav("Davis's 1st Brigade", "Col Benjamin F. Davis", ["8th New York Cavalry", "8th Illinois Cavalry", "3rd Indiana Cavalry", "9th New York Cavalry"], _hb[0]),
             us_cav("Devin's 2nd Brigade", "Col Thomas C. Devin", ["6th New York Cavalry", "17th Pennsylvania Cavalry"], _hb[1]),
             us_cav("Whiting's Reserve Brigade", "Maj Charles J. Whiting",
                    ["1st US Cavalry", "2nd US Cavalry", "5th US Cavalry", "6th US Cavalry", "6th Pennsylvania Cavalry"], _hb[2]),
             us_bde("Ames's Infantry Brigade", "Brig-Gen Adelbert Ames",
                    ["86th New York", "124th New York", "2nd Massachusetts", "33rd Massachusetts", "3rd Wisconsin"])],
            "Brig-Gen John Buford",
            notes=[ARMS_US, CAV_US, GUNS_US,
                   "Ames's brigade was made up of picked regiments from three corps."],
            period=PERIOD, missing=[("Two companies of the 3rd West Virginia Cavalry", "Too few for a regiment")]),
        acw_force(
            "brandy-station-gregg", UE, "Gregg's Division", PLEASONTON, US,
            "Crossed at Kelly's Ford and rode round to Fleetwood Hill, finding it held only by a single gun. Wyndham's and "
            "Kilpatrick's brigades charged up it again and again against Jones's and Hampton's regiments, hurrying back "
            "from St. James Church, until they were driven off; Wyndham was wounded.",
            [us_cav("Kilpatrick's 1st Brigade", "Col H. Judson Kilpatrick", ["2nd New York Cavalry", "10th New York Cavalry", "1st Maine Cavalry"]),
             us_cav("Wyndham's 2nd Brigade", "Col Percy Wyndham", ["1st New Jersey Cavalry", "1st Pennsylvania Cavalry", "1st Maryland Cavalry"], _gb[0]),
             us_bde("Russell's Infantry Brigade", "Brig-Gen David A. Russell",
                    ["7th Wisconsin", "56th Pennsylvania", "119th Pennsylvania", "5th New Hampshire", "6th Maine"], _gb[1])],
            "Brig-Gen David McM. Gregg",
            notes=[DIVISION, ARMS_US, CAV_US, GUNS_US,
                   "Russell's brigade, of picked regiments, crossed with Gregg but stayed by the ford; two companies of the "
                   "2nd Wisconsin and the 81st Pennsylvania served with the 7th Wisconsin and the 5th New Hampshire."],
            period=PERIOD, missing=[("Orton's District of Columbia company", "A single company")]),
        acw_force(
            "brandy-station-duffie", UE, "Duffié's Division", PLEASONTON, US,
            "Sent on through Stevensburg to cover Gregg's left, it was held up there by Butler's and Wickham's regiments, "
            "and reached Fleetwood Hill too late to tip the fight.",
            [us_cav("Di Cesnola's 1st Brigade", "Col Luigi P. di Cesnola", ["1st Massachusetts Cavalry", "6th Ohio Cavalry", "1st Rhode Island Cavalry"]),
             us_cav("J. I. Gregg's 2nd Brigade", "Col J. Irvin Gregg", ["3rd Pennsylvania Cavalry", "4th Pennsylvania Cavalry", "16th Pennsylvania Cavalry"],
                    guns_us(["Battery M, 2nd US Artillery"])[0])],
            "Col Alfred N. Duffié",
            notes=[DIVISION, CAV_US, GUNS_US], period=PERIOD),
        acw_force(
            "brandy-station-stuart", CE, "Jones's and Hampton's Brigades", STUART, CS,
            "Jones's brigade, surprised in its camps at Beverly's Ford, held Buford at St. James Church with Hampton's. When "
            "Gregg appeared behind them on Fleetwood Hill, Jones and Hampton turned their regiments about and fought for "
            "the hill in charge after charge until it was theirs.",
            [cs_cav("Jones's Brigade", "Brig-Gen William E. Jones",
                    ["6th Virginia Cavalry", "7th Virginia Cavalry", "11th Virginia Cavalry", "12th Virginia Cavalry", "35th Virginia Cavalry Battalion"]),
             stuart_bde("Hampton's Brigade", "Brig-Gen Wade Hampton", ["Cobb's Legion (cavalry)", "Jeff Davis Legion"],
                        ["1st North Carolina Cavalry", "1st South Carolina Cavalry", "2nd South Carolina Cavalry"]),
             bde("ce-artillery-brigade", "Beckham's Horse Artillery", "Maj Robert F. Beckham",
                 [horse(u("ce-art-12pdr", "Hart's South Carolina Battery")), horse(u("ce-art-3in-31", "Breathed's Virginia Battery")),
                  u("ce-art-12pdr", "Chew's Virginia Battery")])],
            "Maj-Gen J. E. B. Stuart",
            notes=[CAV_CS, GUNS_CS,
                   "Butler's 2nd South Carolina was detached to Stevensburg, where it held Duffié's division; Butler lost a "
                   "foot there and Frank Hampton was killed."],
            period=PERIOD, missing=[("Phillips's Legion", "On picket")]),
        acw_force(
            "brandy-station-lee", CE, "W. H. F. Lee's and Munford's Brigades", STUART, CS,
            "W. H. F. Lee's brigade held Yew Ridge on Buford's flank through the morning; Lee was badly wounded. Munford, "
            "with Fitz Lee's brigade, came up late from the north, and Robertson's North Carolinians, watching Kelly's "
            "Ford, let Gregg's column pass.",
            [stuart_bde("W. H. F. Lee's Brigade", "Brig-Gen W. H. F. Lee", ["2nd North Carolina Cavalry"],
                        ["9th Virginia Cavalry", "10th Virginia Cavalry", "13th Virginia Cavalry"]),
             stuart_bde("Fitzhugh Lee's Brigade", "Col Thomas T. Munford", ["3rd Virginia Cavalry"],
                        ["1st Virginia Cavalry", "2nd Virginia Cavalry", "4th Virginia Cavalry"]),
             cs_cav("Robertson's Brigade", "Brig-Gen Beverly H. Robertson", ["4th North Carolina Cavalry", "5th North Carolina Cavalry"]),
             bde("ce-artillery-brigade", "Beckham's Horse Artillery", "Capt Marcellus N. Moorman",
                 [horse(u("ce-art-12pdr", "Moorman's Virginia Battery")), horse(u("ce-art-3in-31", "McGregor's Virginia Battery"))])],
            "Brig-Gen W. H. F. Lee",
            notes=[CAV_CS, GUNS_CS,
                   "Fitz Lee was ill, and Munford led his brigade. Wickham's 4th Virginia was detached to Stevensburg. Two of "
                   "Beckham's batteries go with this force, under Moorman."],
            period=PERIOD, missing=[("15th and 5th Virginia Cavalry", "On picket")]),
    ],
}

# ================================================================ Second Fort Wagner, 18 July 1863

GILLMORE = "Gillmore's Department of the South"

FORT_WAGNER = {
    "id": "fort-wagner", "name": "Second Fort Wagner", "date": "18 July 1863", "campaign": ACW,
    "summary": "Battery Wagner, a great sand fort across the neck of Morris Island, guarded the southern approach to "
               "Charleston harbour. After a failed attack on the 11th, Gillmore's guns and the monitors offshore shelled "
               "it through the day of the 18th, while its garrison sheltered in a bombproof. At dusk Seymour sent his "
               "column up the narrow beach, the 54th Massachusetts, a regiment of Black soldiers under Colonel Robert Gould "
               "Shaw, in the lead. The garrison came out to its parapets and shot the column down at close range; the "
               "54th and the regiments behind it fought their way into the fort's south-east bastion and held it for an "
               "hour before being driven out. Shaw, Strong and Putnam were killed, and the Federals lost some 1,500 men to "
               "the defenders' 174. Wagner fell to a siege in September; the 54th's charge did much to win the case for "
               "Black soldiers in the Union army.",
    "sources": [wiki("Second_Battle_of_Charleston_Harbor_order_of_battle:_Union", "Second Battle of Charleston Harbor order of battle: Union"),
                wiki("Second_Battle_of_Charleston_Harbor_order_of_battle:_Confederate", "Second Battle of Charleston Harbor order of battle: Confederate"),
                wiki("Second_Battle_of_Fort_Wagner", "Second Battle of Fort Wagner")],
    "forces": [
        acw_force(
            "fort-wagner-seymour", UE, "Seymour's Assault Column", GILLMORE, US,
            "Strong's brigade, the 54th Massachusetts in front, charged up the beach at dusk into the fire of the whole "
            "garrison and broke into the south-east bastion. Putnam's brigade followed and held it for an hour; Stevenson's "
            "was never sent in, and the survivors fell back in the dark.",
            [bde("ue-usct", "The 54th Massachusetts", "Col Robert Gould Shaw", [u("ue-usct-inf", "54th Massachusetts")]),
             us_bde("Strong's Brigade", "Brig-Gen George C. Strong",
                    ["3rd New Hampshire", "6th Connecticut", "9th Maine", "48th New York", "76th Pennsylvania"]),
             us_bde("Putnam's Brigade", "Col Haldimand S. Putnam", ["7th New Hampshire", "62nd Ohio", "67th Ohio", "100th New York"]),
             us_bde("Stevenson's Brigade", "Brig-Gen Thomas G. Stevenson", ["10th Connecticut", "24th Massachusetts", "97th Pennsylvania"])],
            "Brig-Gen Truman Seymour",
            notes=["The column's commander, Seymour, leads it as the force's Commanding General.", ARMS_US,
                   "The 54th Massachusetts, led by Shaw, is built as a brigade of the list's US Coloured Troops. It had "
                   "already been in action on James Island two days before, so it isn't Untested. The list's USCT brigade "
                   "needs two regiments; the 54th fought alone, which shows as a historical departure.",
                   "Gillmore's guns were the siege batteries and the monitors offshore, which aren't built; the "
                   "column had no field artillery.",
                   "Seymour was wounded; Shaw and Putnam were killed, and Strong mortally wounded."],
            period=PERIOD, missing=[("2nd South Carolina Volunteers", "In reserve with Stevenson's brigade; not engaged")]),
        acw_force(
            "fort-wagner-taliaferro", CE, "The Garrison of Battery Wagner", "Beauregard's Department of South Carolina, Georgia and Florida", CS,
            "Sheltered in the fort's great bombproof through the day's bombardment, the garrison manned the parapets as the "
            "column came up the beach and cut it down. When the attackers broke into the south-east bastion, Taliaferro "
            "gathered men to hem them in, and the 32nd Georgia, landed that evening, helped drive them out.",
            [cs_bde("Graham's Command", "Col Robert F. Graham",
                    ["21st South Carolina", "1st South Carolina (two companies)", "31st North Carolina", "63rd Georgia (detachment)"]),
             cs_bde("Gaillard's Command", "Lt-Col Peter C. Gaillard", ["Charleston Battalion", "51st North Carolina", "22nd Georgia Battalion", "32nd Georgia"]),
             battalion("The Fort's Gunners", "Capt Charles E. Chichester",
                       ["Gist Guard Artillery", "Mathewes's Artillery", "Company A, 1st South Carolina Artillery"],
                       ["ce-art-how-32", "ce-art-12pdr", "ce-art-how-32"])],
            "Brig-Gen William B. Taliaferro",
            notes=["The garrison's two commands are built as brigades; the orders of battle don't name their commanders, "
                   "so they're led by the 21st South Carolina's Graham and the Charleston Battalion's Gaillard.", ARMS_CS,
                   "The fort's heavy guns, its columbiad, 32 pdrs and howitzers, are built as the list's field batteries: "
                   "howitzer and 12 pdr batteries.",
                   "The 31st North Carolina stayed in the bombproof when the attack came and didn't take its place on the "
                   "parapet."],
            period=PERIOD),
    ],
}

GREEN.update({
    "brandy-station-buford": {"Col Thomas C. Devin": 7}, "brandy-station-gregg": {"Col Percy Wyndham": 7},
    "brandy-station-duffie": {"Col Luigi P. di Cesnola": 7}, "fort-wagner-seymour": {"Col Haldimand S. Putnam": 7},
})

BATTLES = (CHANCELLORSVILLE, CHAMPION_HILL, VICKSBURG, BRANDY_STATION, FORT_WAGNER)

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
