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

GREEN = {
    "chancellorsville-devens": {"Col Leopold von Gilsa": 7}, "chancellorsville-steinwehr": {"Col Adolphus Buschbeck": 7},
    "chancellorsville-schurz": {"Col Wladimir Krzyzanowski": 7}, "chancellorsville-birney": {"Col Samuel B. Hayman": 7},
    "chancellorsville-berry": {"Brig-Gen Joseph W. Revere": 7}, "chancellorsville-whipple": {"Col Samuel M. Bowman": 7},
    "chancellorsville-williams": {"Col Samuel Ross": 7}, "chancellorsville-geary": {"Col Charles Candy": 7},
    "chancellorsville-hancock": {"Col John R. Brooke": 7}, "chancellorsville-sykes": {"Col Sidney Burbank": 7},
    "chancellorsville-newton": {"Col William H. Browne": 7}, "chancellorsville-howe": {"Brig-Gen Thomas H. Neill": 7},
    "chancellorsville-brooks": {"Col Henry W. Brown": 7},
}

BATTLES = (CHANCELLORSVILLE,)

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
