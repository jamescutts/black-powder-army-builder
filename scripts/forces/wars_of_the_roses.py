"""
Writes the Wars of the Roses' battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
and the armies that fought them on the one list in Hail Caesar's The Wars of the Roses, as Yorkists, Lancastrians or
Tudors (its sides).

The chronicles give each army's battles (its divisions) and who led them, rarely what was in them, so the units are
ours: about one to every few hundred men, as each battle's notes say, mostly longbowmen and billmen in the
proportions the list asks for. Dates, commanders, strengths and results are from each battle's Wikipedia article
(strengths.ts and results.ts); summaries are our own words. Battles without forces yet are in planned.ts.

    python3 scripts/forces/wars_of_the_roses.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "wars-of-the-roses"
C = "https://commons.wikimedia.org/wiki/File:"
NATION = "wars-of-the-roses"
YORK, LANCASTER, TUDOR = "yorkist", "lancastrian", "tudor"
# Each side's rose, shown on its forces' cards (the Stanleys, who joined Henry at Bosworth, under his)
ROSE = {YORK: "/flags/rose-york.svg", LANCASTER: "/flags/rose-lancaster.svg", TUDOR: "/flags/rose-tudor.svg"}

# ─── The list, and how a force is put together ───────────────────────────────────────────────────────────────

HOUSEHOLD, BILLS, BOWS = "wr-household", "wr-billmen", "wr-longbowmen"
LIGHT_HORSE, MEN_AT_ARMS = "wr-light-horse", "wr-men-at-arms"
HANDGUNS, CROSSBOWS = "wr-handgunners", "wr-crossbowmen"
PIKES, HALBERDS, SPEARS, KERNS = "wr-pikemen", "wr-halberdiers", "wr-spearmen", "wr-kerns"
GUN, JOINT = "wr-gun", "wr-joint"

# Options (the division's upgrades)
DISMOUNTED = {HOUSEHOLD: "men-at-arms-household", BILLS: "men-at-arms-billmen"}
GARRISON = "garrison-household"
LEVY = {HOUSEHOLD: "levies-household", BILLS: "levies-billmen", BOWS: "levies-longbowmen"}
VETERANS = {PIKES: "veterans-pikemen", HALBERDS: "veterans-halberdiers"}

ROLLED = "Rolled Leadership: 7 on 1, 8 on 2-5, 9 on 6"
# The book's own nobles, by the names used here
FAMOUS = {
    "Lord Fauconberg": "William Neville, Lord Fauconberg (Yorkist, Leadership 9)",
    "Edward IV": "Edward IV, Towton onwards (Yorkist, Leadership 9)",
    "Duke of Gloucester": "Richard III, at Barnet and Tewkesbury (Yorkist, Leadership 8)",
    "Lord Hastings": "William Hastings, Lord Hastings (Yorkist, Leadership 8)",
    "Duke of Norfolk": "John Howard, Duke of Norfolk (Yorkist, Leadership 8)",
    "Earl of Warwick": "Richard Neville, Earl of Warwick (Warwick's own, Leadership 8)",
    "Marquess Montagu": "John Neville, Marquess Montagu (Yorkist, then a Neville rebel, Leadership 8)",
    "Duke of Somerset": "Henry Beaufort, Duke of Somerset (Lancastrian, Leadership 9)",
    "Earl of Northumberland": "Henry Percy, Earl of Northumberland (Lancastrian, Leadership 8)",
    "Duke of Exeter": "Henry Holland, Duke of Exeter (Lancastrian, Leadership 8)",
    "Earl of Oxford": "John de Vere, Earl of Oxford (Lancastrian, Leadership 9)",
    "Henry Tudor": "Henry VII, King of England (Tudor, Leadership 7)",
    "Lord Stanley": "Thomas Stanley, Lord Stanley (His own side, Leadership 8)",
    "Duke of York": "Richard Plantagenet, Duke of York (Yorkist, Leadership 9)",
    "Earl of Salisbury": "Richard Neville, Earl of Salisbury (Yorkist, Leadership 8)",
    "Duke of Buckingham": "Humphrey Stafford, Duke of Buckingham (Lancastrian, Leadership 8)",
    "Earl of Wiltshire": "James Butler, Earl of Ormond and Wiltshire (Lancastrian, Leadership 8)",
    "Jasper Tudor": "Jasper Tudor, Earl of Pembroke (Lancastrian, Leadership 8)",
    "William Herbert": "William Herbert, Earl of Pembroke (Yorkist, Leadership 8)",
    "Earl of March": "Edward IV, before Towton (Yorkist, Leadership 8)",
    "Duke of Norfolk (Mowbray)": "John de Mowbray, 3rd Duke of Norfolk (Yorkist, Leadership 8)",
}


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


def bows(n, name, *options):
    return many(n, BOWS, name, *options)


def bills(n, name, *options):
    return many(n, BILLS, name, *options)


def division(name, commander, units, title=None):
    """A battle (division) under a commander: one of the book's nobles by his name, or anyone else, who rolls"""
    if commander in FAMOUS:
        c = {"variant": FAMOUS[commander], "name": title or commander}
    else:
        c = {"variant": ROLLED, "name": title or commander}
    return {"type": "wr-division", "name": name, "commander": c, "units": units}


NOTES = [
    "Built on The Wars of the Roses' one list, which serves every side. The chronicles name each army's battles "
    "(divisions) and who led them, but rarely what was in them, so the units are ours: the lords' retinues as "
    "Households, their men-at-arms on foot as the With men-at-arms upgrade, and the rest longbowmen and billmen, "
    "at least half of the foot archers as the list asks.",
    "Commanders the book names have its profiles for them; the rest roll their Leadership before the battle, as the "
    "list has it.",
]


def force(fid, period, name, side, summary, scale, divisions, general=0, notes=(), missing=()):
    d = {"id": fid, "nationId": NATION, "name": name, "side": side, "period": period, "flag": ROSE[period],
         "summary": summary,
         "notes": [NOTES[0] + f" One unit stands for about {scale} men.", NOTES[1], *notes]}
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["brigades"] = divisions
    if general:
        d["generalBrigade"] = general
    return d


def art(src, title, artist, date, page, **kw):
    return {k: v for k, v in {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}.items()
            if v is not None}


def wiki(title):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")}


def battle(bid, name, date, wiki_title, picture, sides, summary, forces, alliances=None):
    d = {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": picture} if picture else {}),
         "sides": {k: {"commander": v} for k, v in sides.items()},
         "summary": summary, "sources": [wiki(wiki_title)], "forces": forces}
    if alliances:
        d["alliances"] = alliances
    return d


Y, L, T, S = "Yorkist", "Lancastrian", "Tudor", "Stanley"


# ─── Towton, 29 March 1461 ────────────────────────────────────────────────────────────────────────────────────

def towton():
    yorkist = force(
        "towton-yorkist", YORK, "Edward IV's Army", Y,
        "The new king's army, outnumbered until Norfolk's men came up. Fauconberg's archers opened the battle, "
        "shooting with the snow and wind at their backs and gathering up the Lancastrians' spent arrows to shoot "
        "back; Edward rode to his left when the horsemen from Castle Hill Wood broke it, and the line held for "
        "hours, giving ground, until Norfolk's men came in on the right.",
        "1,500",
        [division("The Vaward", "Lord Fauconberg", [
            u(HOUSEHOLD, "Fauconberg's retinue, from Calais", GARRISON),
            *bows(4, "Fauconberg's archers"),
            *bills(1, "Fauconberg's billmen"),
        ]),
         division("The Main Battle", "Edward IV", [
             u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "The Marcher retinues", DISMOUNTED[HOUSEHOLD]),
             *bills(2, "The king's billmen", DISMOUNTED[BILLS]),
             *bows(3, "The king's archers"),
         ]),
         division("The Rearward", "Sir John Wenlock", [
             u(JOINT, "Sir John Dinham"),
             *bills(2, "Wenlock's billmen"),
             *bows(3, "Wenlock's archers"),
         ]),
         division("Norfolk's men", "Sir Walter Blount", [
             u(JOINT, "Robert Horne"),
             *bills(2, "The East Anglian levies", LEVY[BILLS]),
             *bows(2, "The East Anglian archers", LEVY[BOWS]),
         ])],
        general=1,
        notes=["Hall names Wenlock and Dinham as leaders of the rearward. Norfolk himself was ill; his men were led by "
               "Sir Walter Blount and Robert Horne, and came onto the field in the afternoon, on the Yorkist right: "
               "keep their division off the table until then.",
               "Warwick, wounded at Ferrybridge the day before, is left out."],
        missing=[("The Earl of Warwick", "wounded at Ferrybridge the day before, and not in the fight")])
    lancastrian = force(
        "towton-lancastrian", LANCASTER, "Henry VI's Army", L,
        "The larger army, drawn up by Somerset on the plateau north of the dale with the Cock Beck on its right. "
        "Blinded by the snow, its archers shot short; stung by the Yorkist arrows, it came down to fight hand to "
        "hand, its spearmen hidden in Castle Hill Wood falling on the Yorkist left. It pushed the Yorkists back "
        "for hours, then broke when Norfolk's fresh men came up, and was cut down in thousands at the beck.",
        "1,500",
        [division("The right", "Earl of Northumberland", [
            u(JOINT, "Sir Andrew Trollope"),
            u(HOUSEHOLD, "The Percy retinue"),
            *bows(3, "The Northumberland archers"),
            *bills(2, "The Northumberland billmen"),
            *many(2, LIGHT_HORSE, "Mounted spearmen in Castle Hill Wood"),
        ]),
         division("The Main Battle", "Duke of Somerset", [
             u(HOUSEHOLD, "Somerset's household", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "The lords' retinues", DISMOUNTED[HOUSEHOLD]),
             *bows(4, "The archers of the main battle"),
             *bills(2, "The billmen of the main battle"),
         ]),
         division("The left", "Duke of Exeter", [
             u(HOUSEHOLD, "Exeter's retinue"),
             *bows(3, "Exeter's archers"),
             *bills(2, "Exeter's billmen"),
         ])],
        general=1,
        notes=["The sources agree that Somerset, Northumberland, Trollope and Exeter led the Lancastrians but not "
               "which led where: Somerset is in the centre as the general, Northumberland and Trollope on the right "
               "by the wood, as Gravett has it, and Exeter on the left.",
               "Waurin's mounted spearmen in Castle Hill Wood are Light horse, as many as the list allows."])
    return battle(
        "towton", "Towton", "29 March 1461", "Battle of Towton",
        art("/art/woodville-battle-of-towton-960.jpg", "The Battle of Towton", "Richard Caton Woodville Jr.", "1922",
            C + "Richard_Caton_Woodville%27s_The_Battle_of_Towton.jpg"),
        {Y: "Edward IV", L: "Duke of Somerset"},
        "Three weeks after he was proclaimed king in London, Edward IV marched north to settle with the Lancastrian "
        "army that had killed his father at Wakefield. Lord Clifford was killed holding the Aire at Ferrybridge, and "
        "on Palm Sunday the armies met on the plateau between Towton and Saxton, the largest ever to fight on "
        "English soil. Snow blew in the Lancastrians' faces; Fauconberg's archers outranged theirs and goaded them "
        "into attacking. For hours the lines fought hand to hand, the Yorkists slowly pushed back, until the Duke of "
        "Norfolk's men arrived on their right. The Lancastrian line broke towards the Cock Beck, and thousands were "
        "killed in the rout or drowned. Henry VI fled to Scotland, and the crown was Edward's.",
        [yorkist, lancastrian])


# ─── Barnet, 14 April 1471 ────────────────────────────────────────────────────────────────────────────────────

def barnet():
    yorkist = force(
        "barnet-yorkist", YORK, "Edward IV's Army", Y,
        "The army Edward brought back from exile in Burgundy, grown on the march south. It closed up on Warwick in "
        "the dark, too close and too far to the west, so that each army's right overlapped the other's left. In the "
        "fog Hastings's wing was routed by Oxford, but Gloucester turned Exeter's flank on the right, and Edward's "
        "battle broke the Lancastrian centre when it turned on its own men.",
        "700",
        [division("The Vaward, on the right", "Duke of Gloucester", [
            u(HOUSEHOLD, "Gloucester's household", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "Gloucester's archers"),
            *bills(1, "Gloucester's billmen"),
            u(HANDGUNS, "Burgundian handgunners"),
        ]),
         division("The Main Battle", "Edward IV", [
             u(JOINT, "George, Duke of Clarence"),
             u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "Clarence's retinue"),
             *bows(3, "The king's archers"),
             *bills(1, "The king's billmen"),
             u(GUN, "The king's guns"),
         ]),
         division("The Rearward, on the left", "Lord Hastings", [
             *bows(2, "Hastings's archers"),
             *bills(2, "Hastings's billmen"),
         ])],
        general=1,
        notes=["Edward landed with some 300 Flemish handgunners, here a unit of Handgunners with Gloucester."])
    lancastrian = force(
        "barnet-lancastrian", LANCASTER, "Warwick's Army", L,
        "Warwick's army, for the restored Henry VI, drawn up across the London road on the ridge north of Barnet. "
        "Its guns fired all night over the Yorkists' heads. Oxford's right routed Hastings, but coming back through "
        "the fog his men were shot at by Montagu's, who took his badge of a star with streams for Edward's sun; "
        "crying treason, the line broke, and Warwick was killed making for the horses.",
        "700",
        [division("The right", "Earl of Oxford", [
            u(HOUSEHOLD, "Oxford's retinue"),
            *bows(3, "Oxford's archers"),
            *bills(1, "Oxford's billmen"),
        ]),
         division("The centre", "Marquess Montagu", [
             u(HOUSEHOLD, "Montagu's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "Montagu's archers"),
             *bills(2, "Montagu's billmen"),
         ]),
         division("The left", "Duke of Exeter", [
             *bows(2, "Exeter's archers"),
             *bills(2, "Exeter's billmen"),
         ]),
         division("The reserve", "Earl of Warwick", [
             u(HOUSEHOLD, "Warwick's household", DISMOUNTED[HOUSEHOLD]),
             *bows(1, "Warwick's archers"),
             *bills(1, "Warwick's billmen"),
             u(MEN_AT_ARMS, "Warwick's mounted men-at-arms"),
             u(GUN, "Warwick's guns"),
         ])],
        general=3,
        notes=["Warwick, who commanded, held the reserve behind the centre; he is here on the Lancastrian side, as the "
               "book lets him be."])
    return battle(
        "barnet", "Barnet", "14 April 1471", "Battle of Barnet",
        art("/art/ms-ghent-battle-of-barnet-960.jpg", "The Battle of Barnet",
            "unknown, from the Ghent manuscript of the Arrivall", "late 15th century",
            C + "MS_Ghent_-_Battle_of_Barnet.jpg", focus="center 60%"),
        {Y: "Edward IV", L: "Earl of Warwick"},
        "Warwick, the Kingmaker, had fallen out with Edward IV, driven him into exile and put Henry VI back on the "
        "throne. Edward came back with Burgundian money, landed in Yorkshire, won over his brother Clarence and took "
        "London, then marched out to meet Warwick north of Barnet. He drew up close in the dark, and on Easter "
        "morning the armies fought in a thick fog, each overlapping the other's left. Oxford routed Hastings's wing "
        "and chased it into Barnet, but when his men came back they were shot at by Montagu's in the fog, and cries "
        "of treason ran through the Lancastrian line. It broke; Montagu was killed, and Warwick cut down as he made "
        "for his horse.",
        [yorkist, lancastrian])


# ─── Tewkesbury, 4 May 1471 ───────────────────────────────────────────────────────────────────────────────────

def tewkesbury():
    yorkist = force(
        "tewkesbury-yorkist", YORK, "Edward IV's Army", Y,
        "The army that had won at Barnet three weeks before, marched hard across the Cotswolds to catch the "
        "Lancastrians short of the Severn. Its guns and archers drove Somerset's men out of their position into an "
        "attack on Edward's battle, which threw them back, and the spearmen Edward had hidden in the park took "
        "them in the flank.",
        "400",
        [division("The Vaward, on the left", "Duke of Gloucester", [
            u(HOUSEHOLD, "Gloucester's household", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "Gloucester's archers"),
            *bills(1, "Gloucester's billmen"),
            u(GUN, "Gloucester's guns"),
            u(LIGHT_HORSE, "The 200 spears in Tewkesbury Park"),
        ]),
         division("The Main Battle", "Edward IV", [
             u(JOINT, "George, Duke of Clarence"),
             u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The king's archers"),
             *bills(1, "The king's billmen"),
             u(GUN, "The king's guns"),
         ]),
         division("The Rearward, on the right", "Lord Hastings", [
             *bows(2, "Hastings's archers"),
             *bills(2, "Hastings's billmen"),
         ])],
        general=1,
        notes=["The Arrivall has Edward post 200 mounted spears in the wooded park on his left, which charged "
               "Somerset's flank: a unit of Light horse."])
    lancastrian = force(
        "tewkesbury-lancastrian", LANCASTER, "Queen Margaret's Army", L,
        "Margaret of Anjou's army, with her son Edward, Prince of Wales, raised in the West Country and cut off from "
        "Wales at Tewkesbury. It stood behind lanes, hedges and dykes south of the town; Somerset led his battle "
        "round to strike the Yorkist flank, was driven back, and the line broke when the centre under Wenlock "
        "failed to come to his aid.",
        "400",
        [division("The Vaward, on the right", "Duke of Somerset", [
            u(HOUSEHOLD, "Somerset's household", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "Somerset's archers"),
            *bills(2, "Somerset's billmen"),
        ], title="Edmund Beaufort, Duke of Somerset"),
         division("The Main Battle", "Lord Wenlock", [
             u(JOINT, "Edward, Prince of Wales"),
             u(HOUSEHOLD, "The prince's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The prince's archers"),
             *bills(1, "The prince's billmen"),
         ]),
         division("The Rearward, on the left", "Earl of Devon", [
             *bows(2, "The West Country archers"),
             *bills(2, "The West Country billmen"),
         ], title="John Courtenay, Earl of Devon")],
        notes=["Somerset here is Edmund Beaufort, the fourth duke, Henry Beaufort's younger brother, not the duke the "
               "book names, so he rolls his Leadership; he commanded the army, and leads it as general.",
               "Wenlock, who led the centre, is its commander, with the seventeen-year-old prince as joint "
               "commander."])
    return battle(
        "tewkesbury", "Tewkesbury", "4 May 1471", "Battle of Tewkesbury",
        art("/art/ms-ghent-battle-of-tewkesbury-960.jpg", "The Battle of Tewkesbury",
            "unknown, from the Ghent manuscript of the Arrivall", "late 15th century",
            C + "MS_Ghent_-_Battle_of_Tewkesbury.jpg", focus="center 55%"),
        {Y: "Edward IV", L: "Duke of Somerset"},
        "Queen Margaret landed at Weymouth on the day of Barnet and, too late to join Warwick, marched for Wales to "
        "raise Jasper Tudor's Welshmen. Gloucester shut the gates of Gloucester and its bridge against her, and "
        "Edward caught her army after a forced march at Tewkesbury. Somerset led his men round by hidden lanes to "
        "strike Edward's flank, but was thrown back, and the spears Edward had hidden in the park fell on him. Lord "
        "Wenlock in the centre had not moved, and Somerset is said to have killed him for it. The Lancastrian line "
        "collapsed, the Prince of Wales was killed, and Somerset was taken from the abbey and beheaded. Henry VI "
        "died in the Tower within the month.",
        [yorkist, lancastrian])


# ─── Bosworth, 22 August 1485 ─────────────────────────────────────────────────────────────────────────────────

def bosworth():
    yorkist = force(
        "bosworth-yorkist", YORK, "Richard III's Army", Y,
        "The king's army, on and around Ambion Hill: Norfolk's vanguard of archers and spearmen with the guns, the "
        "king's own battle, and Northumberland's rearguard, which never moved. When Norfolk fell, Richard saw Henry "
        "Tudor apart from his army and charged him with his household knights; Sir William Stanley's men rode in "
        "and he was killed.",
        "700",
        [division("The Vanguard", "Duke of Norfolk", [
            u(HOUSEHOLD, "Norfolk's household", DISMOUNTED[HOUSEHOLD]),
            *bows(3, "Norfolk's archers"),
            *bills(2, "Norfolk's spearmen and billmen"),
            *many(2, GUN, "The king's guns"),
        ]),
         division("The Main Battle", "Richard III", [
             u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "The Ricardian lords", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The king's archers"),
             *bills(1, "The king's billmen"),
             u(MEN_AT_ARMS, "The king's household knights"),
         ], title="King Richard III"),
         division("The Rearguard", "Earl of Northumberland (Yorkist)", [
             *bows(2, "The Northumberland archers"),
             *bills(1, "The Northumberland billmen"),
             u(LIGHT_HORSE, "The Northumberland horse"),
         ], title="Henry Percy, Earl of Northumberland")],
        general=1,
        notes=["The book's Richard III is the young Duke of Gloucester of Barnet and Tewkesbury; as king at Bosworth "
               "he rolls his Leadership. Northumberland here is Henry Percy, the fourth earl, who fought for Richard, "
               "not the Lancastrian third earl the book names.",
               "Northumberland's men, many of them mounted, stood off and took no part: keep his division out of the "
               "fight. With them and Richard's knights the army has two cavalry units, one more than the list allows "
               "an army of its size."])
    tudor = force(
        "bosworth-tudor", TUDOR, "Henry Tudor's Army", T,
        "Henry Tudor's army of exiles, French and Scots soldiers and the Welshmen who joined on the march, nearly all "
        "of it in Oxford's vanguard. Oxford kept his men close about their standards and beat Norfolk's attack, "
        "while Henry waited behind with a small guard; his French pikemen closed round him when Richard charged.",
        "700",
        [division("The Vanguard", "Earl of Oxford", [
            u(HOUSEHOLD, "Oxford's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(3, "The English exiles' archers"),
            *bills(1, "Sir Gilbert Talbot's billmen"),
            *many(2, PIKES, "Philibert de Chandée's French pikemen", VETERANS[PIKES]),
        ]),
         division("Henry Tudor's guard", "Henry Tudor", [
             u(HOUSEHOLD, "Henry's household", DISMOUNTED[HOUSEHOLD]),
             *bows(1, "Henry's archers"),
             *bills(1, "Henry's billmen"),
             u(MEN_AT_ARMS, "Henry's horse, with Sir William Brandon"),
         ]),
         division("Rhys ap Thomas's Welsh", "Rhys ap Thomas", [
             *bows(2, "Rhys ap Thomas's archers"),
             *many(2, SPEARS, "Rhys ap Thomas's spearmen"),
         ])],
        general=1,
        notes=["The French, trained in the Swiss way, are Continental pikemen; some 1,800 of them made up a third of "
               "Henry's army."])
    stanley = force(
        "bosworth-stanley", TUDOR, "The Stanleys", S,
        "Lord Stanley and his brother Sir William, with some 4,000 to 6,000 men, drawn up apart from both armies. "
        "Stanley's son was Richard's hostage and his wife Henry's mother, and he waited to see who would win. When "
        "Richard charged Henry, Sir William's men rode down on him from the side.",
        "700",
        [division("Lord Stanley's men", "Lord Stanley", [
            *bows(2, "Lord Stanley's archers"),
            *bills(2, "Lord Stanley's billmen"),
        ]),
         division("Sir William Stanley's men", "Sir William Stanley", [
             u(HOUSEHOLD, "Sir William's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "Sir William's archers"),
             *bills(1, "Sir William's billmen", DISMOUNTED[BILLS]),
         ])],
        notes=["Lord Stanley's Wait and See rule is the book's: his men won't move until a division breaks. Sir "
               "William's red-coated men who fell on Richard are on foot here; the list's cavalry cap leaves them "
               "no horse."])
    return battle(
        "bosworth", "Bosworth", "22 August 1485", "Battle of Bosworth Field",
        art("/art/james-doyle-battle-of-bosworth-960.jpg", "The Battle of Bosworth, 1485", "James William Edmund Doyle",
            "1864", C + "James_Doyle%27s_Battle_of_Bosworth.jpg"),
        {Y: "Richard III", T: "Henry Tudor", S: "Lord Stanley"},
        "Richard III had taken the throne from his nephews in 1483 and put down Buckingham's rising that autumn, but "
        "Henry Tudor, the last Lancastrian claimant, landed at Milford Haven in August 1485 with French help and "
        "marched through Wales gathering men. Richard met him near Market Bosworth, with the Stanleys and their "
        "thousands waiting on the flank to see who would win. Oxford's vanguard beat off Norfolk's, and Norfolk was "
        "killed. Seeing Henry with only a small guard, Richard charged with his household knights, killed his "
        "standard-bearer and came close to Henry himself, until Sir William Stanley's men fell on him. Richard died "
        "fighting, the last English king killed in battle, and Henry was crowned on the field.",
        [yorkist, tudor, stanley])


# ─── Stoke Field, 16 June 1487 ────────────────────────────────────────────────────────────────────────────────

def stoke_field():
    tudor = force(
        "stoke-field-tudor", TUDOR, "Henry VII's Army", T,
        "Henry VII's army, its vanguard of some 6,000 foot under Oxford with wings of horse, far ahead of the rest. "
        "It took the rebels' charge alone for three hours, and its archers wore down the unarmoured Irish until the "
        "rebel line broke.",
        "800",
        [division("The Vanguard", "Earl of Oxford", [
            u(HOUSEHOLD, "Oxford's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(4, "The vanguard's archers"),
            *bills(2, "The vanguard's billmen"),
            u(MEN_AT_ARMS, "The horse of Lord Scales and Sir John Savage"),
        ]),
         division("The Main Battle", "Henry Tudor", [
             u(JOINT, "Jasper Tudor, Duke of Bedford"),
             u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The king's archers"),
             *bills(1, "The king's billmen"),
         ], title="Henry VII"),
         division("Lord Strange's men", "Lord Strange", [
             *bows(2, "Lord Strange's archers"),
             *bills(2, "Lord Strange's billmen"),
         ], title="George Stanley, Lord Strange")],
        general=1,
        notes=["Only Oxford's vanguard fought; the main battle and Lord Strange's men, come in at Nottingham, were "
               "behind on the road. The wings of horse under Lord Scales and Sir John Savage are one unit of "
               "mounted men-at-arms, all the list allows."])
    yorkist = force(
        "stoke-field-yorkist", YORK, "The Earl of Lincoln's Army", Y,
        "The army that crowned the boy Lambert Simnel as Edward VI in Dublin: Martin Schwartz's German and Swiss "
        "mercenaries, paid by Margaret of Burgundy, Thomas FitzGerald's Irish, and the English rebels of Lincoln and "
        "Lovell. It came down the hill onto Oxford's vanguard and fought for three hours; the Germans stood to the "
        "end, but the Irish, with little armour, were shot down by the archers.",
        "800",
        [division("The English rebels", "Earl of Lincoln", [
            u(JOINT, "Francis, Viscount Lovell"),
            u(HOUSEHOLD, "Lincoln's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "The rebel archers"),
            *bills(1, "The rebel billmen"),
        ], title="John de la Pole, Earl of Lincoln"),
         division("Schwartz's mercenaries", "Martin Schwartz", [
             *many(2, PIKES, "Schwartz's Landsknechts", VETERANS[PIKES]),
             u(HALBERDS, "Schwartz's halberdiers", VETERANS[HALBERDS]),
             u(HANDGUNS, "Schwartz's handgunners"),
         ]),
         division("The Irish", "Sir Thomas FitzGerald", [
             *many(4, KERNS, "FitzGerald's kerns"),
         ])],
        notes=["The list wants at least half the foot to be longbowmen. Lincoln's army was mostly Irish and German, "
               "so it has far fewer: the 2,000 mercenaries are Continental pikemen, halberdiers and handgunners, and "
               "the 4,500 Irish kerns."])
    return battle(
        "stoke-field", "Stoke Field", "16 June 1487", "Battle of Stoke Field",
        art("/art/paget-last-stand-of-schwarz-960.jpg", "The Last Stand of Schwarz and his Germans",
            "Henry Marriott Paget", "c. 1910",
            C + "Henry_Marriott_Paget_-_The_last_stand_of_Schwarz_and_his_Germans_(c._191%CC%A50).jpg"),
        {T: "Henry VII", Y: "Earl of Lincoln"},
        "Two years after Bosworth, the Earl of Lincoln, Richard III's nephew and chosen heir, fled to Margaret of "
        "Burgundy. With her money he hired 2,000 German and Swiss mercenaries under Martin Schwartz and sailed to "
        "Ireland, where the Earl of Kildare's people crowned the boy Lambert Simnel as Edward VI and gave him 4,500 "
        "Irish. They landed in Lancashire and marched for York, then south to the Trent, where Henry VII's army met "
        "them near East Stoke. The rebels charged down onto Oxford's vanguard and held it for three hours, but the "
        "Irish, with little armour, were shot down, and the line broke. Lincoln, Schwartz and FitzGerald were "
        "killed, Lovell vanished, and Simnel was put to work in the royal kitchens: the last battle of the Wars of "
        "the Roses.",
        [tudor, yorkist])


# ─── First St Albans, 22 May 1455 ─────────────────────────────────────────────────────────────────────────────

def st_albans_1455():
    yorkist = force(
        "st-albans-1455-yorkist", YORK, "The Duke of York's Army", Y,
        "The retinues York and the Nevilles brought south from the Marches and the north, professing loyalty to the "
        "king and demanding Somerset. York's and Salisbury's men attacked the barricades at the ends of the town; "
        "Warwick's found a way through the gardens into St Peter's Street, and his archers shot into the king's "
        "household in the market place.",
        "300",
        [division("York's battle", "Duke of York", [
            u(HOUSEHOLD, "York's household", DISMOUNTED[HOUSEHOLD]),
            u(HOUSEHOLD, "The Marcher retinues"),
            *bows(2, "York's archers"),
            *bills(2, "York's billmen"),
        ]),
         division("Salisbury's battle", "Earl of Salisbury", [
             u(HOUSEHOLD, "Salisbury's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "Salisbury's northern archers"),
             *bills(2, "Salisbury's billmen"),
         ]),
         division("Warwick's battle", "Earl of Warwick", [
             u(HOUSEHOLD, "Warwick's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(3, "Warwick's archers"),
             *bills(1, "Warwick's billmen"),
         ])],
        notes=["The book's Warwick is on the Yorkist side here, as he was until 1470."])
    lancastrian = force(
        "st-albans-1455-lancastrian", LANCASTER, "Henry VI's Household", L,
        "The king's household and the lords about him, marching to a council at Leicester, caught in St Albans with "
        "barely time to barricade its streets. It held the barricades until Warwick's men came into the market place "
        "behind it; Somerset, Northumberland and Clifford were killed, and the king, wounded, was found in a "
        "tanner's cottage.",
        "300",
        [division("The king's battle", "Duke of Buckingham", [
            u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "The household archers"),
            *bills(1, "The household billmen"),
        ]),
         division("The lords' retinues", "Duke of Somerset (Edmund Beaufort)", [
             u(JOINT, "Henry Percy, Earl of Northumberland"),
             u(HOUSEHOLD, "Somerset's retinue", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "Northumberland's and Clifford's men"),
             *bows(1, "The lords' archers"),
             *bills(1, "The lords' billmen"),
         ], title="Edmund Beaufort, Duke of Somerset")],
        notes=["Henry VI gave Buckingham command in place of Somerset that morning, so he leads as general. Somerset "
               "here is Edmund Beaufort, the second duke, and Northumberland the second earl, not the men the book "
               "names: Somerset rolls his Leadership, and Northumberland is his joint commander."])
    return battle(
        "st-albans-1455", "First St Albans", "22 May 1455", "First Battle of St Albans", None,
        {Y: "Duke of York", L: "Duke of Buckingham"},
        "Shut out of the king's council and fearing for their lives, Richard of York and his Neville allies, "
        "Salisbury and his son Warwick, raised their retinues and marched to meet Henry VI on his way to Leicester. "
        "The king's party barricaded St Albans and talks went on for hours, Henry refusing to give up the Duke of "
        "Somerset. York attacked the barricades, and was held, until Warwick led his men through the back gardens "
        "into the market place. The fight lasted perhaps half an hour; Somerset, Northumberland and Clifford were "
        "killed, the king was wounded in the neck by an arrow, and York led him back to London, the first battle of "
        "the wars.",
        [yorkist, lancastrian])


# ─── Blore Heath, 23 September 1459 ───────────────────────────────────────────────────────────────────────────

def blore_heath():
    yorkist = force(
        "blore-heath-yorkist", YORK, "Salisbury's Army", Y,
        "Salisbury's northern retinue, marching from Middleham to join York at Ludlow, found its way barred on the "
        "heath. He drew up out of bowshot behind the brook, his wagons in a laager on his right, then pulled back "
        "his centre as if to retreat; the Lancastrian horse charged across the brook and were shot down and cut up "
        "as they climbed out of it.",
        "500",
        [division("Salisbury's battle", "Earl of Salisbury", [
            u(HOUSEHOLD, "Salisbury's household", DISMOUNTED[HOUSEHOLD]),
            *bows(3, "Salisbury's archers"),
            *bills(2, "Salisbury's billmen"),
        ]),
         division("The Neville brothers' battle", "Sir Thomas Neville", [
             u(JOINT, "Sir John Neville"),
             *bows(2, "The Nevilles' archers"),
             *bills(2, "The Nevilles' billmen"),
         ])],
        notes=["Salisbury's sons Thomas and John fought with him; they lead his second division here."])
    lancastrian = force(
        "blore-heath-lancastrian", LANCASTER, "Lord Audley's Army", L,
        "The army raised for the queen in Cheshire and Shropshire, twice the size of Salisbury's, waiting behind a "
        "hedge on the far side of the brook. Its mounted knights charged twice across the stream and were cut up; "
        "then Audley led the foot across, was killed, and the rest broke, some 500 going over to Salisbury.",
        "500",
        [division("Audley's battle", "Lord Audley", [
            u(HOUSEHOLD, "Audley's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(3, "The Cheshire archers"),
            *bills(2, "The Cheshire billmen"),
            *many(2, MEN_AT_ARMS, "The queen's knights and squires"),
        ], title="James Tuchet, Lord Audley"),
         division("Dudley's battle", "Lord Dudley", [
             u(HOUSEHOLD, "Dudley's retinue"),
             *bows(3, "The Shropshire archers", LEVY[BOWS]),
             *bills(3, "The Shropshire billmen", LEVY[BILLS]),
         ], title="John Sutton, Lord Dudley")],
        notes=["The mounted men-at-arms who charged twice across the brook are two units of Mounted men-at-arms, one "
               "more than the list allows an army of this size."])
    return battle(
        "blore-heath", "Blore Heath", "23 September 1459", "Battle of Blore Heath", None,
        {Y: "Earl of Salisbury", L: "Lord Audley"},
        "When war broke out again in 1459, the Earl of Salisbury marched from Yorkshire to join York at Ludlow. "
        "Queen Margaret sent Lord Audley with an army raised in Cheshire to stop him, and it waited for him on Blore "
        "Heath, behind a steep-sided brook. Salisbury, outnumbered two to one, formed up with his wagons on his "
        "flank. After an exchange of arrows he drew back his centre as though retreating, and the Lancastrian horse "
        "charged across the brook, to be caught as they scrambled up the bank. A second charge did no better; "
        "Audley led his foot across and was killed, and his army broke. Salisbury marched on to Ludlow, where the "
        "Yorkists' army fell apart a month later at Ludford Bridge.",
        [yorkist, lancastrian])


# ─── Northampton, 10 July 1460 ────────────────────────────────────────────────────────────────────────────────

def northampton():
    yorkist = force(
        "northampton-yorkist", YORK, "The Earls' Army", Y,
        "The Yorkist earls back from Calais, with the Kentishmen and Londoners who joined them: Fauconberg's "
        "vanguard, Warwick's battle and the young Earl of March's. They came on through the rain in three "
        "columns, and Warwick's men were let over the ramparts by Lord Grey's.",
        "500",
        [division("The Vaward", "Lord Fauconberg", [
            u(HOUSEHOLD, "Fauconberg's Calais men", GARRISON),
            *bows(3, "Fauconberg's archers"),
            *bills(2, "The Kentish billmen"),
        ]),
         division("The Main Battle", "Earl of Warwick", [
             u(HOUSEHOLD, "Warwick's Calais garrison", GARRISON),
             u(HOUSEHOLD, "Warwick's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(3, "Warwick's archers"),
             *bills(2, "The London billmen"),
         ]),
         division("The Rearward", "Earl of March", [
             u(HOUSEHOLD, "March's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "March's archers"),
             *bills(2, "March's billmen"),
         ], title="Edward, Earl of March")],
        general=1,
        notes=["Edward, Earl of March, eighteen years old and not yet king, is the book's Edward IV before Towton.",
               "Wikipedia doesn't say which of the three earls led which column: Fauconberg had the vanguard, as "
               "he did again at Towton, and Warwick the main battle as the army's commander."])
    lancastrian = force(
        "northampton-lancastrian", LANCASTER, "Henry VI's Army", L,
        "The king's army, mostly men-at-arms, about 5,000, entrenched in the meadows by Delapré Abbey with the Nene "
        "behind it and guns along its rampart. The rain drowned the guns; when Lord Grey's men on the left let the "
        "Yorkists in, the defenders could not turn in their works and were rolled up in half an hour.",
        "500",
        [division("The king's battle", "Duke of Buckingham", [
            u(HOUSEHOLD, "The king's household", DISMOUNTED[HOUSEHOLD]),
            u(HOUSEHOLD, "Buckingham's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "The king's archers"),
            u(GUN, "The guns on the rampart"),
        ]),
         division("The right", "Earl of Shrewsbury", [
             u(JOINT, "Viscount Beaumont"),
             u(HOUSEHOLD, "Shrewsbury's and Egremont's retinues", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The right's archers"),
             *bills(1, "The right's billmen"),
             u(GUN, "The guns on the right"),
         ], title="John Talbot, Earl of Shrewsbury"),
         division("The left", "Lord Grey of Ruthin", [
             u(HOUSEHOLD, "Grey's retinue"),
             *bows(2, "Grey's archers"),
             *bills(1, "Grey's billmen"),
         ], title="Edmund Grey, Lord Grey of Ruthin")],
        notes=["Lord Grey had promised Warwick and March to change sides. Play his division as the Lancastrians' but "
               "let it go over to the Yorkists when they reach it, or test its loyalty with the book's Treachery "
               "rules.",
               "The army fought behind a palisade and ditch, with the Nene at its back: give it the defences."])
    return battle(
        "northampton", "Northampton", "10 July 1460", "Battle of Northampton (1460)", None,
        {Y: "Earl of Warwick", L: "Duke of Buckingham"},
        "After the rout at Ludford Bridge, Warwick, Salisbury and York's son Edward, Earl of March, fled to Calais. "
        "In June 1460 they landed in Kent and were let into London, then marched north to find the king, who had "
        "entrenched his army in the meadows south of Northampton with the river behind him and guns along the "
        "ramparts. Talks failed, and in the afternoon the Yorkists attacked through driving rain that soaked the "
        "Lancastrian powder. On the Lancastrian left Lord Grey of Ruthin's men helped them over the rampart; the "
        "defenders, unable to turn in their works, were rolled up in half an hour. Buckingham, Shrewsbury, Beaumont "
        "and Egremont were killed defending the king's tent, and Henry was taken back to London.",
        [yorkist, lancastrian])


# ─── Mortimer's Cross, 2 February 1461 ────────────────────────────────────────────────────────────────────────

def mortimers_cross():
    yorkist = force(
        "mortimers-cross-yorkist", YORK, "Edward, Earl of March's Army", Y,
        "The army of the Welsh Marches the young Edward raised after his father's death, drawn up across the Lugg "
        "valley by the crossroads with archers posted there on Sir Richard Croft's advice. Its right gave way to "
        "Wiltshire's attack, but the centre held, and Owen Tudor's attempt to turn its left was beaten and became a "
        "rout.",
        "400",
        [division("The right", "William Herbert", [
            u(HOUSEHOLD, "Herbert's Welsh retinue"),
            *bows(2, "Herbert's archers"),
            *bills(1, "Herbert's billmen"),
        ], title="Sir William Herbert"),
         division("The centre", "Earl of March", [
             u(HOUSEHOLD, "Edward's household", DISMOUNTED[HOUSEHOLD]),
             u(HOUSEHOLD, "The Marcher lords' retinues"),
             *bows(2, "The Marcher archers"),
             *bills(1, "The Marcher billmen"),
         ], title="Edward, Earl of March"),
         division("The left", "Lord Ferrers", [
             u(JOINT, "Sir Richard Croft"),
             *bows(2, "Croft's archers at the crossroads"),
             *bills(2, "Ferrers's billmen"),
         ], title="Walter Devereux, Lord Ferrers")],
        general=1,
        notes=["Herbert and Ferrers were Edward's chief captains, but Wikipedia doesn't say which wing each led: the "
               "placing is ours. Herbert is the book's William Herbert, made Earl of Pembroke in 1468.",
               "Edward is the book's Edward IV before Towton."])
    lancastrian = force(
        "mortimers-cross-lancastrian", LANCASTER, "Jasper Tudor's Army", L,
        "The Lancastrian army from Wales, marching to join the queen: Welshmen of the Tudor lands, French and Breton "
        "mercenaries, and the Earl of Wiltshire's Irish, untried in battle. Wiltshire's battle drove in the Yorkist "
        "right, Pembroke's was held in the centre, and Owen Tudor's, trying to go round the Yorkist left, was "
        "broken and chased as far as Hereford.",
        "400",
        [division("Wiltshire's battle", "Earl of Wiltshire", [
            *bows(1, "Wiltshire's archers"),
            *many(2, KERNS, "Wiltshire's Irish"),
            u(CROSSBOWS, "The Breton crossbowmen", "continental-crossbowmen"),
        ]),
         division("Pembroke's battle", "Jasper Tudor", [
             u(HOUSEHOLD, "Jasper Tudor's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "The Pembrokeshire archers"),
             u(SPEARS, "The Carmarthenshire spearmen"),
         ]),
         division("Owen Tudor's battle", "Owen Tudor", [
             *bows(2, "Owen Tudor's Welsh archers"),
             *many(2, SPEARS, "Owen Tudor's Welsh spearmen"),
         ])],
        general=1,
        notes=["Jasper Tudor commanded the army, and leads it as general.",
               "Wiltshire's Irish are Kerns, the French and Bretons Continental crossbowmen, and the Welsh of the "
               "Tudor lands archers and spearmen."])
    return battle(
        "mortimers-cross", "Mortimer's Cross", "2 February 1461", "Battle of Mortimer's Cross", None,
        {Y: "Edward, Earl of March", L: "Jasper Tudor"},
        "A month after his father and brother were killed at Wakefield, Edward, Earl of March, eighteen years old and "
        "now Duke of York, was in the Welsh Marches when a Lancastrian army came out of Wales under Jasper Tudor, "
        "Earl of Pembroke, his father Owen Tudor and the Earl of Wiltshire, marching to join the queen. Edward barred "
        "its way where the roads cross by the River Lugg. That morning three suns rose in the sky, a parhelion, which "
        "he told his frightened men stood for the Holy Trinity. Wiltshire's attack broke Edward's right, but his "
        "centre held, and Owen Tudor's men, trying to go round his left, were beaten and fled. Jasper and Wiltshire "
        "escaped; Owen Tudor was beheaded in Hereford market place.",
        [yorkist, lancastrian])


# ─── Second St Albans, 17 February 1461 ───────────────────────────────────────────────────────────────────────

def st_albans_1461():
    lancastrian = force(
        "st-albans-1461-lancastrian", LANCASTER, "Queen Margaret's Army", L,
        "The army that had won at Wakefield, with Scots and Borderers who came south with the queen, plundering as "
        "it marched. It came at St Albans from the west in the dark, was beaten back by archers in the town, found "
        "another way in, then turned north up the road and took Warwick's battles one by one as they tried to turn "
        "about in their works.",
        "600",
        [division("The Main Battle", "Duke of Somerset", [
            u(JOINT, "Sir Andrew Trollope"),
            u(HOUSEHOLD, "Somerset's household", DISMOUNTED[HOUSEHOLD]),
            u(HOUSEHOLD, "Trollope's Calais veterans", GARRISON),
            *bows(3, "The main battle's archers"),
            *bills(2, "The main battle's billmen"),
        ]),
         division("Northumberland's battle", "Earl of Northumberland", [
             u(HOUSEHOLD, "The Percy retinue"),
             *bows(3, "The northern archers"),
             *bills(2, "The northern billmen"),
         ]),
         division("Clifford's battle", "Lord Clifford", [
             u(HOUSEHOLD, "Clifford's retinue"),
             *bows(2, "Clifford's archers"),
             *bills(2, "Clifford's billmen"),
             *many(2, LIGHT_HORSE, "The Scots and Borderers"),
         ], title="John, Lord Clifford")],
        notes=["Trollope, who is said to have planned the victories at Wakefield and St Albans, is Somerset's joint "
               "commander.",
               "The Scots and Border horse are two units of Light horse, as many as the list allows."])
    yorkist = force(
        "st-albans-1461-yorkist", YORK, "Warwick's Army", Y,
        "Warwick's army, with the captive Henry VI, dug in facing north across the London road with guns, "
        "handguns, nets and caltrops. Attacked from the flank through the town, the battles came into action one "
        "at a time: Montagu's on Bernards Heath was broken first, and as darkness fell Warwick drew off what was "
        "left, some 4,000 men, leaving the king behind.",
        "600",
        [division("The Rear Battle, on Bernards Heath", "Marquess Montagu", [
            u(HOUSEHOLD, "Montagu's retinue", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "The archers in the town"),
            *bills(1, "Montagu's billmen"),
            u(GUN, "Montagu's guns"),
        ], title="John Neville, Lord Montagu"),
         division("The Main Battle", "Earl of Warwick", [
             u(HOUSEHOLD, "Warwick's retinue", DISMOUNTED[HOUSEHOLD]),
             *bows(3, "Warwick's archers"),
             *bills(1, "The Kentish billmen, under the Lovelaces"),
             u(HANDGUNS, "Warwick's Burgundian handgunners"),
             u(GUN, "Warwick's guns"),
         ]),
         division("The Vaward", "Duke of Norfolk (Mowbray)", [
             u(HOUSEHOLD, "Norfolk's retinue"),
             *bows(2, "The East Anglian archers"),
             *bills(2, "The East Anglian billmen"),
             u(GUN, "Norfolk's guns"),
         ], title="John de Mowbray, Duke of Norfolk")],
        general=1,
        notes=["Montagu, Warwick's brother, was only Lord Montagu in 1461; he is the book's Marquess Montagu.",
               "Warwick had Burgundian handgunners with him, a unit of Handgunners here; much of their powder, and "
               "the guns', was too damp to fire.",
               "The army had laid out its defences facing north: set them up so, with the Lancastrians coming from "
               "the town to the south."])
    return battle(
        "st-albans-1461", "Second St Albans", "17 February 1461", "Second Battle of St Albans", None,
        {L: "Duke of Somerset", Y: "Earl of Warwick"},
        "After Wakefield, Queen Margaret's northern army marched south on London, plundering as it went. Warwick, "
        "with Henry VI in his keeping, blocked the road north of St Albans, his army dug in facing north with guns, "
        "nets and caltrops. But the Lancastrians marched through the night by way of Dunstable and came at the town "
        "from the west. Beaten back once by archers in the streets, they found another way in, then turned north on "
        "Montagu's battle on Bernards Heath and broke it before Warwick could swing his others round to help. As "
        "dusk fell Warwick withdrew, leaving the king to be found sitting under a tree. London shut its gates on the "
        "queen, and a fortnight later it proclaimed Edward king.",
        [lancastrian, yorkist])


# ─── Hedgeley Moor, 25 April 1464 ─────────────────────────────────────────────────────────────────────────────

def hedgeley_moor():
    yorkist = force(
        "hedgeley-moor-yorkist", YORK, "Lord Montagu's Army", Y,
        "The force Montagu gathered on his way north to escort the Scottish envoys, five or six thousand by the "
        "time he reached the moor. It advanced across 1,500 yards of moorland, stopped to re-form when the "
        "Lancastrian left ran, and closed round Sir Ralph Percy's men.",
        "500",
        [division("Montagu's battle", "Marquess Montagu", [
            u(HOUSEHOLD, "Montagu's retinue", DISMOUNTED[HOUSEHOLD]),
            u(HOUSEHOLD, "The East March garrison", GARRISON),
            *bows(4, "Montagu's archers"),
            *bills(3, "Montagu's billmen"),
            *bows(2, "The levies raised on the march", LEVY[BOWS]),
        ], title="John Neville, Lord Montagu")],
        notes=["Wikipedia names no other Yorkist commander, so the army is one division under Montagu, whom the "
               "book names as the later Marquess Montagu."])
    lancastrian = force(
        "hedgeley-moor-lancastrian", LANCASTER, "The Duke of Somerset's Army", L,
        "The Lancastrian army of the north, 5,000 men under Somerset, who had gone back to Henry VI after making his "
        "peace with Edward. Its left under Ros and Hungerford broke and fled before the fighting began; Somerset "
        "drew off, and Sir Ralph Percy, left with his household, was killed.",
        "500",
        [division("The centre", "Duke of Somerset", [
            u(HOUSEHOLD, "Somerset's household", DISMOUNTED[HOUSEHOLD]),
            *bows(2, "Somerset's archers"),
            *bills(1, "Somerset's billmen"),
        ]),
         division("The left", "Lord Ros", [
             u(JOINT, "Lord Hungerford"),
             *bows(2, "The left's archers", LEVY[BOWS]),
             *bills(2, "The left's billmen", LEVY[BILLS]),
         ], title="Thomas, Lord Ros"),
         division("Percy's men", "Sir Ralph Percy", [
             u(HOUSEHOLD, "Sir Ralph Percy's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "Percy's archers"),
             *bills(1, "Percy's billmen"),
         ])],
        notes=["Ros's and Hungerford's 2,000 men on the left ran before they were attacked: they are Shire levies "
               "here."])
    return battle(
        "hedgeley-moor", "Hedgeley Moor", "25 April 1464", "Battle of Hedgeley Moor", None,
        {Y: "Lord Montagu", L: "Duke of Somerset"},
        "In 1464 the last Lancastrians held out in the castles of Northumberland, and Edward IV was making peace "
        "with the Scots, who had sheltered them. Lord Montagu, Warwick's brother, was sent north to bring the "
        "Scottish envoys safely to York. Somerset, who had made his peace with Edward and then gone back to Henry, "
        "tried to ambush him near Newcastle and missed, then met him on Hedgeley Moor. As Montagu advanced, the "
        "Lancastrian left under Lords Ros and Hungerford broke and fled; Somerset withdrew, and Sir Ralph Percy "
        "fought on with his household until he was killed, at a place still marked by Percy's Cross.",
        [yorkist, lancastrian])


# ─── Hexham, 15 May 1464 ──────────────────────────────────────────────────────────────────────────────────────

def hexham():
    yorkist = force(
        "hexham-yorkist", YORK, "Lord Montagu's Army", Y,
        "Montagu's 3,000 or 4,000 men, who marched out of Newcastle to find the Lancastrians camped by the Devil's "
        "Water and charged down on them from the high ground before they had finished forming.",
        "300",
        [division("Montagu's battle", "Marquess Montagu", [
            u(HOUSEHOLD, "Montagu's retinue", DISMOUNTED[HOUSEHOLD]),
            u(HOUSEHOLD, "The East March garrison", GARRISON),
            *bows(5, "Montagu's archers"),
            *bills(4, "Montagu's billmen"),
        ], title="John Neville, Lord Montagu")],
        notes=["Wikipedia names no other Yorkist commander, so the army is one division under Montagu."])
    lancastrian = force(
        "hexham-lancastrian", LANCASTER, "The Duke of Somerset's Army", L,
        "What Somerset had left after Hedgeley Moor, unpaid and disheartened, drawn up in three bodies in a meadow "
        "by the Devil's Water. Lord Ros's men on the right fled before a blow was struck; the rest were pushed into "
        "the river or trapped in the woods, and Somerset, Ros and Hungerford were beheaded.",
        "300",
        [division("The right", "Lord Ros", [
            *bows(2, "Ros's archers", LEVY[BOWS]),
            *bills(2, "Ros's billmen", LEVY[BILLS]),
        ], title="Thomas, Lord Ros"),
         division("The centre", "Duke of Somerset", [
             u(HOUSEHOLD, "Somerset's household", DISMOUNTED[HOUSEHOLD]),
             *bows(2, "Somerset's archers"),
             *bills(1, "Somerset's billmen"),
         ]),
         division("The left", "Lord Hungerford", [
             *bows(2, "Hungerford's archers"),
             *bills(2, "Hungerford's billmen"),
         ], title="Robert, Lord Hungerford")],
        general=1,
        notes=["Wikipedia gives no strength for the Lancastrians; they are shown at about Montagu's size, in the "
               "three bodies they drew up in. Ros's men, who ran at once, are Shire levies."])
    return battle(
        "hexham", "Hexham", "15 May 1464", "Battle of Hexham", None,
        {Y: "Lord Montagu", L: "Duke of Somerset"},
        "Three weeks after Hedgeley Moor, Montagu marched from Newcastle against Somerset, who had camped by the "
        "Devil's Water south of Hexham with Henry VI nearby. Somerset hurried his men into three bodies in a meadow "
        "by the river, but the Yorkists charged down from the high ground before they were ready. Lord Ros's men on "
        "the right fled across the stream without striking a blow; the rest, hemmed in, were driven into the river "
        "or trapped in the woods. Montagu had Somerset beheaded that evening, and Ros, Hungerford and some thirty "
        "others in the days that followed. Henry VI escaped into hiding, and Lancastrian resistance in the north was "
        "over.",
        [yorkist, lancastrian])


# ─── Edgcote, 24 July 1469 ────────────────────────────────────────────────────────────────────────────────────

RO, RE = "Royal", "Rebel"


def edgcote():
    royal = force(
        "edgcote-royal", YORK, "The Earl of Pembroke's Army", RO,
        "The Welsh army Pembroke brought from Raglan at Edward IV's call, knights and spearmen with few archers, "
        "camped on the high ground by Edgcote. Under the rebels' arrows it came down to fight at close quarters and "
        "won the river crossing, but broke when Warwick's vanguard came up, taking it for Warwick's whole army.",
        "500",
        [division("Pembroke's battle", "William Herbert", [
            u(HOUSEHOLD, "Pembroke's household", DISMOUNTED[HOUSEHOLD]),
            *many(3, SPEARS, "Pembroke's Welsh spearmen"),
            *bows(1, "Pembroke's archers"),
        ], title="William Herbert, Earl of Pembroke"),
         division("Sir Richard Herbert's battle", "Sir Richard Herbert", [
             u(JOINT, "Sir Richard Vaughan"),
             *many(3, SPEARS, "The Herberts' Welsh spearmen"),
             *bows(1, "The Herberts' archers"),
         ])],
        notes=["Pembroke's Welsh were nearly all spearmen, so the army has far fewer longbowmen than the list asks: "
               "most of the archers were with the Earl of Devon.",
               "Sir Richard Herbert, Pembroke's brother, who was said to have cut his way twice through the rebel "
               "army, leads the second division."],
        missing=[("The Earl of Devon's archers", "800 to 1,500 men, most of the army's archers, who were not in the "
                  "fight: Devon had quarrelled with Pembroke over lodgings, and in one account fled as Warwick's "
                  "men arrived")])
    rebel = force(
        "edgcote-rebel", YORK, "Robin of Redesdale's Army", RE,
        "The northern rising stirred up by Warwick under the name of Robin of Redesdale, rich in archers, which "
        "was being pushed back from the crossing when Warwick's vanguard under Gates and Parr came up, and then "
        "John Clapham's men, and the royal army broke.",
        "500",
        [division("The northern rebels", "Robin of Redesdale", [
            u(JOINT, "Sir William Conyers"),
            u(HOUSEHOLD, "The Conyers retinue"),
            *bows(4, "The northern archers"),
            *bills(2, "The northern billmen"),
        ]),
         division("Warwick's vanguard", "Sir Geoffrey Gates", [
             u(JOINT, "Sir William Parr"),
             u(HOUSEHOLD, "Warwick's Calais men", GARRISON),
             *bows(2, "Gates's archers"),
             *bills(1, "Gates's billmen"),
         ]),
         division("Clapham's men", "John Clapham", [
             *bows(2, "Clapham's archers"),
             *bills(2, "Clapham's billmen"),
         ])],
        notes=["Warwick's vanguard and Clapham's men came onto the field in the early afternoon: keep their divisions "
               "off the table until then.",
               "Who Robin of Redesdale was is not certain; Sir William Conyers is his joint commander."])
    return battle(
        "edgcote", "Edgcote", "24 July 1469", "Battle of Edgcote", None,
        {RO: "Earl of Pembroke", RE: "Robin of Redesdale"},
        "By 1469 Warwick had fallen out with Edward IV over his marriage to Elizabeth Woodville and the favour shown "
        "her family. While he and the king's brother Clarence gathered men in the south, a rising broke out in "
        "Yorkshire under the name of Robin of Redesdale and marched south. Edward called on the Earl of Pembroke "
        "and the Earl of Devon to join him; they quarrelled, and Pembroke's Welshmen met the rebels at Edgcote "
        "without most of their archers. After a morning's hard fighting they had taken the river crossing, when "
        "Warwick's vanguard arrived, and then more rebels under John Clapham. Thinking Warwick's whole army was upon "
        "them, Pembroke's men broke. He and his brother were beheaded at Northampton, Devon soon after, and Edward "
        "was for a time Warwick's prisoner.",
        [royal, rebel])


BATTLES = [st_albans_1455, blore_heath, northampton, mortimers_cross, st_albans_1461, towton, hedgeley_moor, hexham,
           edgcote, barnet, tewkesbury, bosworth, stoke_field]


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    for make in BATTLES:
        write(make())
