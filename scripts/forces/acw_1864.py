"""
Writes the American Civil War's historical forces of 1864, battle by battle in the order they were fought
(src/data/battles/<battle-id>.json), built from Glory Hallelujah!'s 1864 lists; the builders are acw_1861.py's to
acw_1863.py's.

    python3 scripts/forces/acw_1864.py && npm run check:forces

Sources (see each battle's sources): Wikipedia's Union and Confederate orders of battle for each battle. Summaries
are our own words; ratings.py sets Staff Ratings.
"""

import json

import commanders
import ratings
from acw_1861 import ACW, ART, CS, US, OUT, acw_force, green, wiki
from acw_1862 import CE, DIVISION, UE, named
from acw_1863 import horse
from hundred_days import bde, u

PERIOD = "1864"

ARMS_US = ("No order of battle gives each regiment's arms; by 1864 they're Rifled Musket Infantry, at Stamina 2 unless "
           "noted as the larger regiments at Stamina 3.")
ARMS_CS = ("No order of battle gives each regiment's arms; by 1864 Lee's regiments were small and carried rifled "
           "muskets, so they're Rifled Musket Infantry at Stamina 2 unless noted as one of the larger ones.")


def us_bde(name, commander, regiments, battery=None, large=()):
    units = [r if isinstance(r, dict) else u("ue-inf-rm-s3" if r in large else "ue-inf-rm-s2", r) for r in regiments]
    return bde("ue-infantry-brigade", name, commander, units + ([battery] if battery else []))


def us_cav(name, commander, regiments, battery=None):
    return bde("ue-cavalry-brigade", name, commander,
               [u("ue-cav-blc-s2", r) for r in regiments] + ([horse(battery)] if battery else []))


def cs_bde(name, commander, regiments, large=()):
    return bde("ce-infantry-brigade", name, commander,
               [r if isinstance(r, dict) else u("ce-inf-rm-s3-36" if r in large else "ce-inf-rm-s2", r) for r in regiments])


def cs_cav(name, commander, regiments, small=()):
    return bde("ce-cavalry-brigade", name, commander,
               [u("ce-cav-rm-s2" if r in small else "ce-cav-rm-s3", r) for r in regiments])


def battalion(name, commander, batteries, kinds):
    return bde("ce-artillery-brigade", name, commander, [u(k, b) for k, b in zip(kinds, batteries)])


VALLEY_GUNS = ("The orders of battle don't give the batteries' guns; they're built as a mix of Napoleons and 3\" Rifles "
               "within the 1864 list's limits.")

# ================================================================ New Market, 15 May 1864

NEW_MARKET = {
    "id": "new-market", "name": "New Market", "date": "15 May 1864", "campaign": ACW,
    "summary": "While Grant fought Lee in the Wilderness, Sigel marched up the Shenandoah Valley to cut the railroad that "
               "fed Lee's army. Breckinridge gathered every man he could find, among them the cadets of the Virginia "
               "Military Institute, and met him at New Market. In a pouring rain the Confederates drove Sigel's forward "
               "line back to Bushong's Hill, where the Federal guns tore a gap in Breckinridge's line; he put the cadets "
               "into it, saying he would not have them hurt if it could be helped. Sigel's counter-attack failed, and the "
               "Confederate line, the cadets with it, charged across the muddy wheat field and took the guns. Sigel "
               "retreated down the Valley and was soon relieved of his command; ten cadets were killed or died of their "
               "wounds.",
    "sources": [wiki("Battle_of_New_Market_order_of_battle:_Union", "Battle of New Market order of battle: Union"),
                wiki("Battle_of_New_Market_order_of_battle:_Confederate", "Battle of New Market order of battle: Confederate"),
                wiki("Battle_of_New_Market", "Battle of New Market")],
    "forces": [
        acw_force(
            "new-market-sigel", UE, "Sigel's Army", "Sigel's Department of West Virginia", US,
            "Moor's brigade, pushed forward through New Market, was driven back to Bushong's Hill, where Sigel's guns and "
            "Thoburn's brigade made their stand. Thoburn's counter-attack was shot to pieces, Stahel's cavalry charge along "
            "the pike was broken by the Confederate guns, and the line gave way to Breckinridge's final charge; du Pont's "
            "battery covered the retreat.",
            [us_bde("Moor's 1st Brigade", "Col Augustus Moor", ["18th Connecticut", "28th Ohio", "116th Ohio", "123rd Ohio"],
                    u("ue-art-3in", "Battery B, Maryland Light Artillery (Snow)"),
                    large=["18th Connecticut", "28th Ohio", "116th Ohio", "123rd Ohio"]),
             us_bde("Thoburn's 2nd Brigade", "Col Joseph Thoburn", ["34th Massachusetts", "54th Pennsylvania", "1st West Virginia", "12th West Virginia"],
                    u("ue-art-3in", "Battery G, 1st West Virginia Light Artillery (Ewing)"), large=["54th Pennsylvania", "12th West Virginia"]),
             us_cav("Tibbits's 1st Cavalry Brigade", "Col William B. Tibbits",
                    ["1st New York (Veteran) Cavalry", "1st New York (Lincoln) Cavalry", "21st New York Cavalry",
                     "1st Maryland Cavalry, Potomac Home Brigade", "14th Pennsylvania Cavalry"]),
             us_cav("Wynkoop's 2nd Cavalry Brigade", "Col John E. Wynkoop", ["15th New York Cavalry", "20th Pennsylvania Cavalry", "22nd Pennsylvania Cavalry"]),
             bde("ue-artillery-brigade", "The Artillery", "Capt Henry A. du Pont",
                 [u("ue-art-3in6", "Battery B, 5th US Artillery (du Pont)"), u("ue-art-12pdr6-37", "30th New York Battery"),
                  u("ue-art-3in", "Battery D, 1st West Virginia Light Artillery (Carlin)")])],
            "Maj-Gen Franz Sigel",
            notes=["Sigel's infantry division, under Sullivan, and his cavalry division, under Stahel, are one force here "
                   "under Sigel.", ARMS_US, "The regiments over 550 strong are at Stamina 3.",
                   "The cavalry are Breech-loading Carbine Cavalry at Stamina 2.", VALLEY_GUNS],
            period=PERIOD),
        acw_force(
            "new-market-breckinridge", CE, "Breckinridge's Army", "Breckinridge's Department of Western Virginia", CS,
            "Drove Sigel's forward line out of New Market in the rain, then charged Bushong's Hill. When the Federal guns "
            "broke a gap in the line, the VMI cadets were sent into it; they held, and in the final charge across the "
            "Bushong wheat field, the Field of Lost Shoes, they took a Federal gun.",
            [cs_bde("Echols's Brigade", "Col George S. Patton", ["22nd Virginia", "23rd Virginia Battalion", "26th Virginia Battalion"],
                    large=["22nd Virginia"]),
             cs_bde("Wharton's Brigade", "Brig-Gen Gabriel C. Wharton",
                    ["51st Virginia", "62nd Virginia Mounted Infantry (dismounted)", "30th Virginia Sharpshooter Battalion"], large=["51st Virginia"]),
             cs_bde("The Reserves", "Lt-Col Scott Shipp", ["Corps of Cadets, Virginia Military Institute", "Augusta and Rockingham Reserves"]),
             cs_cav("Imboden's Cavalry", "Brig-Gen John D. Imboden", ["18th Virginia Cavalry", "23rd Virginia Cavalry"], small=["23rd Virginia Cavalry"]),
             battalion("McLaughlin's Artillery", "Maj William McLaughlin",
                       ["Chapman's Virginia Battery", "McClanahan's Virginia Battery", "Jackson's Virginia Battery"],
                       ["ce-art-12pdr6", "ce-art-3in6", "ce-art-12pdr"])],
            "Maj-Gen John C. Breckinridge",
            notes=["Breckinridge's two infantry brigades and the troops he gathered are one force here.", ARMS_CS,
                   "The 22nd and 51st Virginia, each over 500 strong, are at Stamina 3. Echols was ill, and Patton of the "
                   "22nd led his brigade.",
                   "The VMI cadets and the Augusta and Rockingham reserves are a brigade here under Shipp, the cadets' "
                   "commandant, who was wounded in the charge.", VALLEY_GUNS],
            period=PERIOD,
            missing=[("The VMI artillery section", "Two guns, too few for a battery"),
                     ("Hart's engineer company and Davis's Maryland cavalry company", "Single companies, fighting as infantry"),
                     ("Imboden's smaller battalions and partisan companies", "Too few for regiments")]),
    ],
}

# ================================================================ Monocacy, 9 July 1864

EARLY = "Early's Army of the Valley"
CONSOLIDATED = ("By 1864 Gordon's brigades were the remnants of many, consolidated under one commander; each old brigade "
                "is a brigade here, as a brigade takes at most six regiments.")

MONOCACY = {
    "id": "monocacy", "name": "Monocacy", "date": "9 July 1864", "campaign": ACW,
    "summary": "With Grant's armies locked round Petersburg, Lee sent Early down the Shenandoah Valley and across the "
               "Potomac to threaten Washington, whose forts had been stripped of their gunners. Lew Wallace gathered the "
               "few troops he had, joined by Ricketts's veteran division just landed from the James, and stood across the "
               "Monocacy River south of Frederick. Ramseur's division was held at the bridges; McCausland's dismounted "
               "troopers forded the river and were twice thrown back by Ricketts's men, until Gordon's division crossed "
               "and broke the Federal line in a hard afternoon's fight. Wallace was beaten, but he had cost Early a day: "
               "when the Confederates reached the edge of Washington on the 11th, veterans of the VI Corps were filing "
               "into its forts.",
    "sources": [wiki("Battle_of_Monocacy_order_of_battle:_Union", "Battle of Monocacy order of battle: Union"),
                wiki("Battle_of_Monocacy_order_of_battle:_Confederate", "Battle of Monocacy order of battle: Confederate"),
                wiki("Battle_of_Monocacy", "Battle of Monocacy")],
    "forces": [
        acw_force(
            "monocacy-ricketts", UE, "Ricketts's 3rd Division", "Wright's VI Corps, detached to Wallace's VIII Corps", US,
            "Its two brigades held the Federal left on the Thomas and Worthington farms, lying behind the fences and the "
            "rising ground, and threw back McCausland's two dismounted attacks. Gordon's division broke them in the "
            "afternoon, and they fell back towards Baltimore.",
            [us_bde("Truex's 1st Brigade", "Col William S. Truex",
                    ["14th New Jersey", "106th New York", "151st New York", "87th Pennsylvania", "10th Vermont"]),
             us_bde("McClennan's 2nd Brigade", "Col Matthew R. McClennan",
                    ["9th New York Heavy Artillery", "110th Ohio", "122nd Ohio", "126th Ohio", "138th Pennsylvania"],
                    large=["9th New York Heavy Artillery"])],
            "Brig-Gen James B. Ricketts",
            notes=[DIVISION, ARMS_US, "The 9th New York Heavy Artillery, fighting as infantry, is at Stamina 3.",
                   "Truex was wounded. The division's batteries had been left behind at Baltimore."],
            period=PERIOD),
        acw_force(
            "monocacy-wallace", UE, "Tyler's Brigade and Clendenin's Cavalry", "Wallace's VIII Corps", US,
            "Tyler's raw regiments held the stone bridge on the Baltimore pike and the fords upstream against Rodes's "
            "skirmishers, and covered the retreat at the end of the day. Clendenin's troopers watched the lower fords and "
            "were the first to meet McCausland.",
            [us_bde("Tyler's 1st Brigade", "Brig-Gen Erastus B. Tyler",
                    ["1st Maryland, Potomac Home Brigade", "3rd Maryland, Potomac Home Brigade",
                     u("ue-inf-sb-s2", "11th Maryland"), u("ue-inf-sb-s2", "144th Ohio"), u("ue-inf-sb-s2", "149th Ohio")],
                    u("ue-art-3in6", "Baltimore Battery (Alexander)")),
             us_cav("Clendenin's Cavalry", "Lt-Col David R. Clendenin", ["8th Illinois Cavalry", "Mixed cavalry detachment (Wells)"])],
            "Maj-Gen Lew Wallace",
            notes=[ARMS_US, "The 11th Maryland and the 144th and 149th Ohio were hundred-days' men, raised that spring, and "
                   "are Smoothbore Musket Infantry at Stamina 2.",
                   "The cavalry are Breech-loading Carbine Cavalry at Stamina 2; the 159th Ohio's mounted men are with the "
                   "mixed detachment."],
            period=PERIOD,
            missing=[("Loudoun Rangers", "Too few for a regiment"), ("The blockhouse howitzer", "A single gun")]),
        acw_force(
            "monocacy-gordon", CE, "Gordon's Division", f"Breckinridge's command, {EARLY}", CS,
            "Crossed the Monocacy below McCausland's ford in the afternoon and attacked Ricketts's line across the "
            "Thomas farm, brigade after brigade, in some of the hardest fighting of Gordon's career; Evans was wounded. "
            "The third attack broke the Federal left.",
            [cs_bde("Evans's Brigade", "Brig-Gen Clement A. Evans",
                    ["13th Georgia", "26th Georgia", "31st Georgia", "38th Georgia", "60th Georgia", "61st Georgia"]),
             cs_bde("Hays's Louisiana Brigade", "Col William R. Peck",
                    ["5th Louisiana", "6th Louisiana", "7th Louisiana", "8th Louisiana", "9th Louisiana"]),
             cs_bde("Stafford's Louisiana Brigade", "Col Eugene Waggaman",
                    ["1st Louisiana", "2nd Louisiana", "10th Louisiana", "14th Louisiana", "15th Louisiana"]),
             cs_bde("The Stonewall Brigade", "Col John H. S. Funk",
                    ["2nd Virginia", "4th Virginia", "5th Virginia", "27th Virginia", "33rd Virginia"]),
             cs_bde("Jones's Old Brigade", "Col Robert H. Dungan",
                    ["21st Virginia", "25th Virginia", "42nd Virginia", "44th Virginia", "48th Virginia", "50th Virginia"]),
             cs_bde("Taliaferro's Old Brigade", "Capt William B. Yancey", ["10th Virginia", "23rd Virginia", "37th Virginia"]),
             battalion("Nelson's Battalion", "Lt-Col William Nelson",
                       ["Milledge's Georgia Battery", "Amherst Artillery", "Fluvanna Artillery"],
                       ["ce-art-12pdr", "ce-art-3in-31", "ce-art-12pdr"])],
            "Maj-Gen John B. Gordon",
            notes=[DIVISION, ARMS_CS, CONSOLIDATED,
                   "York led the two Louisiana brigades and Terry the three Virginian ones. Nelson's battalion, of the "
                   "army's reserve artillery, supported the attack and goes with the division.", VALLEY_GUNS],
            period=PERIOD, missing=[("12th Georgia Battalion", "A brigade takes at most six regiments")]),
        acw_force(
            "monocacy-ramseur", CE, "Ramseur's Division", f"Early's Army of the Valley", CS,
            "Came up the Georgetown pike to the river and was held at the railroad and road bridges through the morning by "
            "a few Federal companies and a blockhouse, its guns duelling with Ricketts's line across the river.",
            [cs_bde("Lilley's Brigade", "Brig-Gen Robert D. Lilley", ["13th Virginia", "31st Virginia", "49th Virginia", "52nd Virginia", "58th Virginia"]),
             cs_bde("Johnston's Brigade", "Brig-Gen Robert D. Johnston",
                    ["5th North Carolina", "12th North Carolina", "20th North Carolina", "23rd North Carolina"]),
             cs_bde("Lewis's Brigade", "Brig-Gen William G. Lewis",
                    ["6th North Carolina", "21st North Carolina", "54th North Carolina", "57th North Carolina"]),
             battalion("Braxton's Battalion", "Lt-Col Carter M. Braxton",
                       ["Alleghany Artillery", "Stafford Artillery", "Lee Artillery"], ["ce-art-12pdr", "ce-art-3in-31", "ce-art-12pdr"])],
            "Maj-Gen Stephen D. Ramseur",
            notes=[DIVISION, ARMS_CS, "Braxton's battalion, of the army's reserve artillery, goes with the division.", VALLEY_GUNS],
            period=PERIOD),
        acw_force(
            "monocacy-mccausland", CE, "McCausland's Cavalry Brigade", f"Ransom's Cavalry, {EARLY}", CS,
            "Found a ford below the Federal left and, dismounting, charged across the Worthington farm towards the Thomas "
            "house, expecting militia; Ricketts's veterans rose from behind a fence and cut the first line down. A second "
            "attack got further before it too was thrown back.",
            [cs_cav("McCausland's Brigade", "Brig-Gen John McCausland",
                    ["14th Virginia Cavalry", "16th Virginia Cavalry", "17th Virginia Cavalry", "22nd Virginia Cavalry"],
                    small=["16th Virginia Cavalry"])],
            None,
            notes=["McCausland led his own brigade; the force's Commanding General is left unnamed. Its regiments are "
                   "Rifled Musket Cavalry, the 1864 list's mounted infantry; one is at Stamina 2, the most the list allows."],
            period=PERIOD,
            missing=[("Johnson's and Imboden's brigades", "Raiding towards Baltimore and guarding the army's flank")]),
    ],
}

GREEN = {}

BATTLES = (NEW_MARKET, MONOCACY)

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
