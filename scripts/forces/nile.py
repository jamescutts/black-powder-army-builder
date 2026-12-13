"""
Writes the forces of Blood on the Nile's seven scenarios (src/data/battles/<id>.json) on its points-free lists
(scripts/lists/nile.py), from each scenario's Black Powder forces: Tel-el-Kebir, Shaikan, Khartoum, First and Second
El Teb, Abu Klea and Omdurman.

    python3 scripts/forces/nile.py && npm run check:forces

Blood on the Nile rates its troops afresh for each battle, so each unit is the list's nearest troop type, with the
scenario's ratings where the list offers them as upgrades. Summaries are our own words. The paintings are those
planned.ts gave these battles before their forces were written; the portraits are in scripts/lists/nile_portraits.py.

Some of the book's commanders' names are borrowed from modern or famous figures, not the men who fought (Mohamed
Morsy at Tel-el-Kebir, the caliphs Ali and Uthman at First El Teb): those commanders are left unnamed, with a note.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lists"))
from nile_portraits import PORTRAITS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/battles"

BOOK = "Black Powder: Blood on the Nile (Warlord Games)"
CAMPAIGN = "egypt-sudan"
BRITISH, EGYPTIAN, MAHDIST = "British", "Egyptian", "Mahdist"

RATED = {9: "Excellent Commander (Staff Rating 9)", 8: "Average Commander (Staff Rating 8)",
         7: "Poor Commander (Staff Rating 7)", 6: "Idiot Commander (Staff Rating 6)"}

NOTES = [
    "Blood on the Nile rates its troops afresh for each battle: each unit is the list's nearest troop type, with "
    "the scenario's ratings where the list offers them. The scenario's stat table gives the exact values.",
    "Staff Ratings are the scenario's; where it gives none, 8.",
]
UNNAMED = ("The book's names for {who} are borrowed from modern or famous figures, not the men who fought here, so "
           "they're left unnamed.")

# The commanders the book rates by name, as the lists name them
WOLSELEY = "General Sir Garnet Wolseley (Staff Rating 10)"
GRAHAM = "Major-General Gerald Graham, VC (Staff Rating 9)"
STEWART = "Brigadier-General Sir Herbert Stewart (Staff Rating 9)"
MACDONALD = "Brigadier-General Hector Macdonald (Staff Rating 10)"
WAUCHOPE = "Major-General Andrew Wauchope (Staff Rating 8)"
URABI = "Ahmed Urabi Pasha (Staff Rating 9)"
HICKS = "Lieutenant-General William Hicks Pasha (Staff Rating 9)"
BAKER = "Lieutenant-General Valentine Baker Pasha (Staff Rating 9)"
GILES = "Major G. D. Giles (Staff Rating 8)"
MAHDI = "Muhammad Ahmad, the Mahdi (Staff Rating 10)"
ABDULLAH = "Abdullah ibn Ahmed (Staff Rating 9)"
MUSA = "Amir Musa wad Hilu (Staff Rating 8)"


class B:
    """The British Army in Egypt and the Sudan (nile-british)"""
    nation, brigade, cinc = "nile-british", "nlb-brigade", "nlb-cinc"
    line, highlanders, guards, light, mi, egyptians = "nlb-line", "nlb-highlanders", "nlb-guards", \
        "nlb-light-infantry", "nlb-mounted-infantry", "nlb-egyptian-foot"
    hussars, lancers, mg, gun = "nlb-hussars", "nlb-lancers", "nlb-machine-gun", "nlb-field-gun"


class E:
    """The Egyptian Army (nile-egyptian)"""
    nation, brigade, cinc = "nile-egyptian", "nle-brigade", "nle-cinc"
    infantry, sudanese, turkish, bazingers, gendarmerie = "nle-infantry", "nle-sudanese", "nle-turkish", \
        "nle-bazingers", "nle-gendarmerie"
    irregulars, bashi_bazouks, levy, handlers = "nle-irregulars", "nle-bashi-bazouks", "nle-levy", "nle-handlers"
    circassians, cavalry, bb_horse, arab_horse = "nle-circassians", "nle-cavalry", "nle-bashi-bazouk-horse", \
        "nle-arab-horse"
    mtd_gendarmerie, police, gun, mg = "nle-mounted-gendarmerie", "nle-mounted-police", "nle-field-gun", \
        "nle-machine-gun"


class M:
    """The Mahdist Army (nile-mahdist)"""
    nation, brigade, cinc = "nile-mahdist", "nlm-brigade", "nlm-cinc"
    spearmen, riflemen, skirmishers, camelry, horse = "nlm-spearmen", "nlm-riflemen", "nlm-skirmishers", \
        "nlm-camelry", "nlm-horse"
    gun, gatling = "nlm-field-gun", "nlm-gatling"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


def battalions(n, unit, regiment, *options):
    """A regiment's battalions, 1st to nth"""
    return [u(unit, f"{ORDINAL[i]} Battalion, {regiment}", *options) for i in range(n)]


ORDINAL = ["1st", "2nd", "3rd", "4th", "5th", "6th"]


def rating(r):
    return r if isinstance(r, str) else RATED[r]


def bde(L, name, commander, r, units):
    c = {"variant": rating(r)}
    if commander:
        c["name"] = commander
    return {"type": L.brigade, "name": name, "commander": c, "units": units}


def general(L, name, r):
    d = {"unit": L.cinc, "variant": rating(r)}
    if name:
        d["name"] = name
    return [d]


def force(fid, L, name, side, summary, command, brigades, notes=(), portrait=None):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*NOTES, *notes]}
    # The general's portrait, where we have one of the man who commands the force
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    d["command"] = command
    d["brigades"] = brigades
    return d


def side(commander, portrait=None):
    d = {"commander": commander}
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    return d


def battle(bid, name, date, summary, scenario, wiki, forces, sides, art):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": art, "sides": sides,
            "summary": summary,
            "sources": [{"label": f"{BOOK}, {scenario}"},
                        {"label": f"{wiki} (Wikipedia)",
                         "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")}],
            "forces": forces}


def art(src, title, artist, date, page, **kw):
    return {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


# ─── Tel-el-Kebir, 13 September 1882 (pp. 4-15) ───────────────────────────────────────────────────────────────

def tel_el_kebir():
    british = force(
        "tel-el-kebir-british", B, "Wolseley's Army", BRITISH,
        "The four infantry brigades that marched through the desert by night and stormed Urabi's lines at dawn: "
        "Graham's, Alison's Highland Brigade, Ashburnham's light infantry and riflemen, and the Duke of Connaught's "
        "Guards.",
        general(B, None, WOLSELEY),
        [bde(B, "Graham's Brigade", None, GRAHAM, [
            u(B.line, "Royal Marine Light Infantry"),
            u(B.line, "1st Royal Irish Fusiliers"),
            u(B.line, "2nd York and Lancaster Regiment"),
            u(B.line, "1st Royal Irish Regiment"),
        ]),
         bde(B, "Alison's Highland Brigade", "Major-General Archibald Alison", 9, [
             u(B.highlanders, "2nd Highland Light Infantry"),
             u(B.highlanders, "1st Cameron Highlanders"),
             u(B.highlanders, "1st Gordon Highlanders"),
             u(B.highlanders, "1st Black Watch"),
         ]),
         bde(B, "Ashburnham's Brigade", "Major-General Cromer Ashburnham", 9, [
             u(B.light, "2nd Duke of Cornwall's Light Infantry"),
             u(B.light, "3rd King's Royal Rifle Corps"),
         ]),
         bde(B, "The Duke of Connaught's Brigade", "Prince Arthur, Duke of Connaught", 9, [
             u(B.guards, "2nd Coldstream Guards"),
             u(B.guards, "1st Scots Guards"),
             u(B.guards, "2nd Grenadier Guards"),
         ])],
        notes=["The British artillery isn't on the table, and the cavalry, the Indian lancers among them, is off "
               "it to the right: the book gives neither any stats.",
               "Each brigade marches by night on a bearing: on a 1 or 2 it veers 22½ degrees left or right, and the "
               "umpire rolls for its speed. The Guards begin in reserve.",
               "The book rates Wolseley 10 and every other British commander 9."],
        portrait="wolseley")
    gun = ("turkish-field-gun",)
    egyptians = force(
        "tel-el-kebir-egyptian", E, "Urabi's Lines", EGYPTIAN,
        "Urabi Pasha's army in its earthworks along the ridge: Sudanese regiments in the outposts and on the right, "
        "the fellahin battalions in the centre and the support trenches, Bedouin on the left, and Krupp guns with "
        "Turkish officers in the main line.",
        general(E, None, URABI),
        [bde(E, "1st Sudanese Regiment", None, 8, [*battalions(3, E.sudanese, "1st Sudanese Regiment"),
                                                  *many(4, E.gun, "Krupp 80mm field gun", *gun)]),
         bde(E, "2nd Sudanese Regiment", None, 8, battalions(3, E.sudanese, "2nd Sudanese Regiment")),
         bde(E, "3rd Sudanese Regiment", None, 8, battalions(3, E.sudanese, "3rd Sudanese Regiment")),
         bde(E, "1st Egyptian Regiment", None, 8, [*battalions(3, E.infantry, "1st Egyptian Regiment"),
                                                  *many(4, E.gun, "Krupp 80mm field gun", *gun)]),
         bde(E, "2nd Egyptian Regiment", None, 8, battalions(3, E.infantry, "2nd Egyptian Regiment")),
         bde(E, "3rd Egyptian Regiment", None, 8, battalions(3, E.infantry, "3rd Egyptian Regiment")),
         bde(E, "The Bedouin", None, 8, [*[u(E.irregulars, f"Bedouin Battalion ({i + 1})") for i in range(4)],
                                        *many(2, E.gun, "Krupp 80mm field gun", *gun)])],
        notes=[UNNAMED.format(who="Urabi's brigade commanders (Mohamed Morsy and others)"),
               "The guns are Steady for their Turkish officers, but their gunners panic as the British close: "
               "1-2-1, 3+. The book gives them Stamina 2 here.",
               "The Arabs' poor morale (5+) is their unwillingness to fight. The Egyptians may dig a second line up "
               "to 24\" behind the first, with no more men to hold it."])
    return battle(
        "tel-el-kebir", "Tel-el-Kebir", "13 September 1882",
        "Urabi Pasha's nationalist army held a long line of earthworks at Tel-el-Kebir, across Wolseley's road from "
        "the Suez Canal to Cairo. Wolseley marched his army through the desert by night and attacked at dawn; the "
        "Highland Brigade went over the parapet with the bayonet, Graham's brigade broke in to its right, and in "
        "little more than an hour the Egyptian army was in flight. The cavalry rode on to Cairo, and Britain took "
        "Egypt in hand.",
        "Through the Back Door: Garnet Wolseley and the Battle of Tel-el-Kebir", "Battle of Tell El Kebir",
        [british, egyptians],
        {BRITISH: side("Garnet Wolseley", "wolseley"), EGYPTIAN: side("Ahmed Urabi", "urabi")},
        # The Royal Collection's photograph has white margins round the canvas: the saved copy is cut to the painting
        # (from Commons' 1920px thumbnail, 1838x1224+28+42, then 960px across)
        art("/art/richard-caton-woodville-1856-1927-the-guards-at-tel-el-kebir-13-september-1882-rcin-407434-royal-"
            "collection-960.jpg", "The Guards at Tel-el-Kebir", "Richard Caton Woodville", "1884",
            "https://commons.wikimedia.org/wiki/File:Richard_Caton_Woodville_(1856-1927)_-_The_Guards_at_"
            "Tel-el-Kebir,_13_September_1882_-_RCIN_407434_-_Royal_Collection.jpg"))


# ─── Shaikan, 5 November 1883 (pp. 16-27) ─────────────────────────────────────────────────────────────────────

def shaikan():
    egyptians = force(
        "shaikan-egyptian", E, "Hicks Pasha's Expeditionary Force", EGYPTIAN,
        "The Khedive's army sent to destroy the Mahdi in Kordofan: three regiments of Egyptian infantry and the "
        "Shaiqia, a Krupp gun and a Nordenfelt, and a screen of Circassian, bashi-bazouk and Egyptian horse, lost "
        "and thirsting in the thorn forest.",
        general(E, None, HICKS),
        [bde(E, "Cavalry Brigade", "Major Baron Götz von Seckendorff", 8, [
            u(E.circassians, "Turco-Circassian Heavy Cavalry"),
            u(E.bb_horse, "Bashi-bazouk Horse"),
            u(E.cavalry, "Egyptian Regular Cavalry"),
            u(E.arab_horse, "Arab Horse"),
        ]),
         bde(E, "1st Egyptian Infantry Regiment", None, 8, battalions(3, E.infantry, "1st Egyptian Infantry")),
         bde(E, "2nd Egyptian Infantry Regiment", None, 8, battalions(3, E.infantry, "2nd Egyptian Infantry")),
         bde(E, "4th Egyptian Infantry Regiment", None, 8, battalions(3, E.infantry, "4th Egyptian Infantry")),
         bde(E, "The Shaiqia and the Guns", None, 8, [
             u(E.irregulars, "Shaiqia Infantry"),
             u(E.gun, "Krupp 80mm field gun"),
             u(E.handlers, "Field gun handlers"),
             u(E.mg, "Nordenfelt machine-gun"),
             u(E.handlers, "Machine-gun handlers"),
         ])],
        notes=["The book's infantry brigade, under the colonels it names, is here a brigade for each regiment and "
               "one for the Shaiqia and the guns. Its battle report says it made up the brigade's commander, "
               "Colonel Forsythe, and we can't find the regiments' colonels in accounts of the campaign: all are "
               "left unnamed. Seckendorff was Hicks's cavalry commander.",
               "The column marches on from the east: the infantry must follow the cavalry onto the table within "
               "three turns, and any troops not on it within three moves of the cavalry are lost to the Mahdist "
               "trailing brigade.",
               "The guns move as horse artillery, at 12\" a move; the crew not pulling them form a Tiny unit of "
               "handlers that must keep within 3\" of the gun. The infantry may form square against the spearmen, "
               "each square moving as a command of its own."],
        portrait="hicks")
    mahdists = force(
        "shaikan-mahdist", M, "The Mahdi's Ansar", MAHDIST,
        "The ansar who shadowed Hicks's column through the forest, then rose round it under the black, green and "
        "red flags while a trailing brigade fell on its rear.",
        general(M, None, MAHDI),
        [bde(M, "Trailing Brigade", None, 8, many(3, M.spearmen, "Mahdist Spearmen")),
         bde(M, "Black Flag", None, 8, many(5, M.spearmen, "Black Flag Spearmen")),
         bde(M, "Green Flag", None, 8, many(5, M.spearmen, "Green Flag Spearmen")),
         bde(M, "Red Flag", None, 8, many(5, M.spearmen, "Red Flag Spearmen"))],
        notes=[UNNAMED.format(who="the Mahdi's flag commanders"),
               "The main force waits off the table, ready to come on from the north, west or south. The trailing "
               "brigade, off to the east, comes on two turns after the Egyptian column is all on the table.",
               "Every unit is 30 spearmen, armed with spear and sword."],
        portrait="mahdi")
    return battle(
        "shaikan", "Shaikan", "5 November 1883",
        "Hicks Pasha marched some 8,000 of the Khedive's soldiers into Kordofan to crush the Mahdi. Misled by his "
        "guides, short of water and harried all the way, the column was drawn into the thorn forest of Shaikan, "
        "south of El Obeid, where the ansar rose round it. For three days its squares fought on, then they were "
        "overrun and the army destroyed almost to a man, Hicks and his European officers with it. The Mahdi was "
        "master of the western Sudan.",
        "Anatomy of a Disaster: William Hicks and the Battle of Shaikan", "Battle of Shaykan",
        [egyptians, mahdists],
        {EGYPTIAN: side("William Hicks", "hicks"), MAHDIST: side("Muhammad Ahmad", "mahdi")},
        art("/art/death-of-hicks-pasha-960.jpg", "The Death of Hicks Pasha", "Robert Talbot Kelly", "1896",
            "https://commons.wikimedia.org/wiki/File:Death_of_Hicks_Pasha.jpg"))


# ─── Khartoum, 26 January 1885 (pp. 28-37) ────────────────────────────────────────────────────────────────────

def khartoum():
    egyptians_ = ("steady-infantry", "morale-5-infantry")
    sudanese_ = ("steady-sudanese", "shooting-1-sudanese")
    gun = ("turkish-field-gun",)

    def companies(n, unit, regiment, *options):
        return [u(unit, f"{regiment}, {ORDINAL[i]} Company", *options) for i in range(n)]

    defenders = force(
        "khartoum-egyptian", E, "Gordon's Defenders", EGYPTIAN,
        "What was left of Gordon's starving garrison, stretched thin round the city's walls and ditches as the Nile "
        "fell: Egyptian and Sudanese regulars, bashi-bazouks and a citizen levy, with a handful of guns and a "
        "Gardner.",
        general(E, None, 8),
        [bde(E, "1st Egyptian Infantry", None, 8, companies(4, E.infantry, "1st Egyptian Infantry", *egyptians_)),
         bde(E, "5th Egyptian Infantry", None, 8, companies(4, E.infantry, "5th Egyptian Infantry", *egyptians_)),
         bde(E, "1st Sudanese Infantry", None, 8, companies(4, E.sudanese, "1st Sudanese Infantry", *sudanese_)),
         bde(E, "2nd Sudanese Infantry", None, 8, companies(4, E.sudanese, "2nd Sudanese Infantry", *sudanese_)),
         bde(E, "Bashi-bazouks", None, 8, companies(6, E.bashi_bazouks, "Bashi-bazouks")),
         bde(E, "Citizen Levy and the Guns", None, 8, [
             *companies(2, E.levy, "Citizen Levy"),
             u(E.gun, "20-pounder gun", *gun),
             u(E.gun, "Mountain gun", *gun),
             *many(3, E.gun, "Field gun", *gun),
             u(E.mg, "Gardner machine-gun"),
         ])],
        notes=["The book divides the garrison into companies of four models, each rated as a full unit for the "
               "desperate fight. A company of the 1st Egyptian holds the fort across the Blue Nile, and each "
               "regiment keeps one company back as a local reserve.",
               UNNAMED.format(who="the garrison's commanders and those of the Mahdist banners") + " Gordon "
               "stays in his palace, unrated: a prize for the Mahdists, not a commander.",
               "Every player commands Mahdists, competing for victory points: the defenders in a sector are moved "
               "by the players not attacking it, and their reserves counter-attack when it suits those players. "
               "The guns' gunners soon abandon them: 1 at close range, and a captured gun is abandoned."])
    mahdists = force(
        "khartoum-mahdist", M, "The Mahdi's Besiegers", MAHDIST,
        "The banners of the Mahdi's army that crossed the falling White Nile in the dark and stormed the city at "
        "dawn, racing one another for Gordon's palace.",
        general(M, None, MAHDI),
        [bde(M, "Green Banner", None, 8, [u(M.spearmen, "Green Banner (120 figures)")]),
         bde(M, "Red Banner", None, 8, [u(M.spearmen, "Red Banner (60 figures)")]),
         bde(M, "Blue Banner", None, 8, [u(M.spearmen, "Blue Banner (60 figures)")]),
         bde(M, "Black Banner", None, 8, [u(M.spearmen, "Black Banner (60 figures)")])],
        notes=["Each banner is a player's faction, one great mass of spearmen. Units that fall are raised again "
               "12\" behind their banner's front line, at a cost of a victory point a figure.",
               "Victory points: 50 for capturing Gordon, 30 for killing him, 10 for the fort and 10 for each gun "
               "or machine-gun taken, and -10 for a commander not leading his faction from the front.",
               "The river is rough going, crossed at half speed."],
        portrait="mahdi")
    return battle(
        "khartoum", "Khartoum", "26 January 1885",
        "Gordon had held Khartoum against the Mahdi for ten months, the garrison and townspeople starving behind "
        "walls and ditches between the two Niles. As the river fell it left a gap in the defences, and before dawn "
        "on 26 January the ansar crossed and stormed the city. The garrison was overwhelmed and Gordon killed at "
        "his palace; two days later the relief steamers came in sight of the fallen city and turned back.",
        "The Victorian Lion: Charles Gordon and the Battle for Khartoum", "Siege of Khartoum",
        [defenders, mahdists],
        {EGYPTIAN: side("Charles Gordon", "gordon"), MAHDIST: side("Muhammad Ahmad", "mahdi")},
        art("/art/george-william-joy-1844-1925-general-gordon-s-last-stand-leeag-pa-1920-0274-leeds-art-gallery-"
            "960.jpg", "General Gordon's Last Stand", "George William Joy", "1893",
            "https://commons.wikimedia.org/wiki/File:George_William_Joy_(1844-1925)_-_General_Gordon%27s_Last_"
            "Stand_-_LEEAG.PA.1920.0274_-_Leeds_Art_Gallery.jpg", focus="40% 30%"))


# ─── First El Teb, 4 February 1884 (pp. 38-49) ────────────────────────────────────────────────────────────────

def first_el_teb():
    black_sudanese = ("h2h-4-sudanese", "steady-sudanese")
    egyptians = force(
        "first-el-teb-egyptian", E, "Baker Pasha's Expeditionary Force", EGYPTIAN,
        "The force Baker Pasha led out of Trinkitat to relieve Tokar: the Egyptian gendarmerie, black Sudanese, a "
        "Turkish battalion and Zubair's bazingers, with a screen of mounted gendarmes, police and bashi-bazouks.",
        general(E, None, BAKER),
        [bde(E, "1st Brigade (Cavalry)", None, GILES, [
            *many(2, E.mtd_gendarmerie, "Egyptian Mounted Gendarmerie"),
            u(E.bb_horse, "Bashi-bazouk Horse", "small-bashi-bazouk-horse"),
            u(E.police, "European Mounted Police"),
        ]),
         bde(E, "2nd Brigade (Infantry)", None, 7, [
             u(E.gendarmerie, "Alexandria Gendarmerie"),
             u(E.gendarmerie, "Cairo Gendarmerie"),
             u(E.bazingers, "Zubair's Bazingers"),
         ]),
         bde(E, "3rd Brigade (Infantry)", None, 7, [
             u(E.sudanese, "Massowah Black Sudanese", *black_sudanese),
             u(E.sudanese, "Senhit Black Sudanese", *black_sudanese),
             u(E.turkish, "Turkish Battalion"),
             u(E.gun, "Krupp field gun", "untested-field-gun"),
             u(E.handlers, "Field gun handlers"),
         ])],
        notes=["The book rates Baker 9, Giles 8 and the Egyptian commanders 7. We can't find its two infantry "
               "brigadiers, Lieutenants Ahmad Kamal Bey and Mahmoud Boussa, in accounts of the battle: they're "
               "left unnamed.",
               "The force comes on from the east in two columns, the cavalry screen no more than three moves ahead "
               "of the infantry. No unit may try to form square until the Mahdist infantry appear, and each must "
               "try separately.",
               "The gendarmerie and the gun are Untested: roll their Stamina at the first casualty."],
        portrait="baker")
    mahdists = force(
        "first-el-teb-mahdist", M, "Osman Digna's Hadendowa", MAHDIST,
        "The Hadendowa spearmen and Arab camelry who lay hidden in the scrub on the road to Tokar and fell on "
        "Baker's column before it could form square.",
        general(M, None, ABDULLAH),
        [bde(M, "1st Brigade (Infantry)", None, 8, many(3, M.spearmen, "Hadendowa Spearmen")),
         bde(M, "2nd Brigade (Infantry)", None, 8, many(2, M.spearmen, "Hadendowa Spearmen")),
         bde(M, "3rd Brigade (Camelry)", None, 8, many(3, M.camelry, "Arab Camelry"))],
        notes=[UNNAMED.format(who="Abdullah's brigade commanders (Ali bin Abi Tarib and Umad Affan, the caliphs "
                                   "Ali and Uthman)"),
               "The spearmen may hide on the table where there is cover enough, or come on after the second turn "
               "anywhere in its western half; the camelry begin on it, at least 18\" from the eastern edge.",
               "Ill-disciplined: from the first turn the Mahdists see the enemy, they charge uncontrollably on a "
               "1 (a 1 or 2 after that) until they're ordered forward."],
        portrait=None)
    return battle(
        "first-el-teb", "First El Teb", "4 February 1884",
        "Valentine Baker, disgraced in England and now commanding the Egyptian gendarmerie, marched some 3,500 "
        "men from Trinkitat to relieve the besieged garrison of Tokar. Near the wells of El Teb, Osman Digna's "
        "Hadendowa rushed out of the scrub; the cavalry screen fled back onto the infantry, the square was never "
        "formed, and the column broke and was cut down as it ran. Baker escaped with a few hundred men.",
        "Sundown at Suakin: Valentine Baker and the First Battle of El-Teb", "First and second battles of El Teb",
        [egyptians, mahdists],
        {EGYPTIAN: side("Valentine Baker", "baker"), MAHDIST: side("Osman Digna")},
        art("/art/defaite-de-tokar-fevrier-1884-960.jpg", "The defeat at Tokar", "after M. C. Mary", "1884",
            "https://commons.wikimedia.org/wiki/File:Defaite_de_Tokar-f%C3%A9vrier_1884.jpg", crop=[3, 3, 3, 7]))


# ─── Second El Teb, 29 February 1884 (pp. 50-61) ──────────────────────────────────────────────────────────────

def second_el_teb():
    line = ("shooting-4-line",)
    highland = ("el-teb-highlanders",)
    british = force(
        "second-el-teb-british", B, "Graham's Expeditionary Force", BRITISH,
        "The British brigades landed at Trinkitat to avenge Baker: two infantry brigades in square, Highlanders, "
        "riflemen, Marines and the line with their machine-guns, and Stewart's hussars and mounted infantry "
        "riding behind.",
        general(B, None, GRAHAM),
        [bde(B, "Cavalry Brigade", "Brigadier-General Herbert Stewart", 8, [
            u(B.hussars, "10th (Prince of Wales's Own Royal) Hussars"),
            u(B.hussars, "19th Hussars"),
            u(B.mi, "Mounted Infantry Company"),
        ]),
         bde(B, "1st Infantry Brigade", "Brigadier-General Sir Redvers Buller, VC", 8, [
             u(B.line, "3rd Battalion, King's Royal Rifle Corps", *line),
             u(B.highlanders, "1st Battalion, Gordon Highlanders", *highland),
             u(B.line, "2nd Battalion, Royal Irish Fusiliers", *line),
         ]),
         bde(B, "2nd Infantry Brigade", "Major-General John Davis", 8, [
             u(B.line, "Royal Marines", *line),
             u(B.highlanders, "1st Battalion, Black Watch", *highland),
             u(B.line, "1st Battalion, York and Lancaster Regiment", *line),
             u(B.mg, "Gatling or Gardner machine-gun", "el-teb-machine-gun"),
         ])],
        notes=["The book rates Graham 9 and his other commanders 8: Stewart, who has 9 on the list, is 8 here.",
               "Rear-Admiral Sir William Hewett, Valentine Baker Pasha (rated 10) and Colonel Fred Burnaby ride "
               "with the force as independent officers, with no brigade. Once in the game one of them may join a "
               "unit and lead it with a Follow Me order, rolling in the first turn of each mêlée to be killed or "
               "inspire it.",
               "The book rates the 60th Rifles as line here, 6/4/4+/3. The force begins in square, the Gordons on "
               "the front face, with the hussars to its right rear."],
        portrait="graham")
    tribes = ["Hassanab", "Arteiga", "Gemilab", "Hadendowa", "Demilab"]
    mahdists = force(
        "second-el-teb-mahdist", M, "The Tribes at El Teb", MAHDIST,
        "The Beja tribes dug in round the low hill at El Teb, with the Krupps and Gatling taken from Baker manned "
        "by gunners from the Tokar garrison, who charged out of their rifle pits at the British square in small, "
        "fearless bands.",
        general(M, "Amir Madani ibn Ali", 8),
        [*[bde(M, name, None, 8, [u(M.spearmen, f"{name} Spearmen"), u(M.skirmishers, f"{name} Riflemen")])
           for name in tribes],
         bde(M, "Artillery Brigade", None, 8, [
             *many(2, M.gun, "Captured Krupp 80mm field gun"),
             u(M.gatling, "Captured Gatling gun"),
         ])],
        notes=["The book gives the army two commanders, the Amirs Madani ibn Ali and Abd Allah ibn Hamid; Madani "
               "is the commander-in-chief here.",
               "Each tribe is an independent brigade of two units of 24. The book rates spearmen and riflemen in "
               "skirmish order but doesn't say which are which: each tribe has one of each here.",
               "The Mahdists fought as small bands, not tribes: they take their control rolls stand by stand. Their "
               "guns fire canister, 0 at long range."],
        portrait=None)
    return battle(
        "second-el-teb", "Second El Teb", "29 February 1884",
        "Three weeks after Baker's rout, Graham landed a British force at Trinkitat and marched on the same field "
        "in square. The Mahdists held entrenchments and rifle pits round a low hill, with the Krupp guns they had "
        "taken from Baker; the square closed on them under fire, and the Highlanders, riflemen and Marines took "
        "the works with the bayonet against fierce rushes. Stewart's hussars charged the fugitives through the "
        "scrub, and Tokar was relieved.",
        "Guts and Glory: Gerald Graham and the Second Battle of El-Teb", "First and second battles of El Teb",
        [british, mahdists],
        {BRITISH: side("Gerald Graham", "graham"), MAHDIST: side("Osman Digna")},
        art("/art/bataille-d-el-teb-960.jpg", "The Battle of El Teb", "Godfrey Douglas Giles", "1884",
            "https://commons.wikimedia.org/wiki/File:Bataille_d%27El_Teb.jpg"))


# ─── Abu Klea, 17 January 1885 (pp. 62-73) ────────────────────────────────────────────────────────────────────

def abu_klea():
    british = force(
        "abu-klea-british", B, "The Desert Column", BRITISH,
        "Stewart's column on its way to Gordon, in square with its baggage camels in the middle: the Guards, Heavy "
        "and Mounted Infantry Camel Regiments fighting on foot, the Royal Sussex, a screw gun and the Naval "
        "Brigade's Gardner, and two squadrons of the 19th Hussars.",
        general(B, None, STEWART),
        [bde(B, "Guards Brigade", "Colonel the Hon. C. P. Bigham", 8, [
            u(B.guards, "Guards Camel Regiment (dismounted)", "abu-klea-guards"),
            u(B.line, "Heavy Camel Regiment (dismounted)"),
            u(B.line, "1st Battalion, Royal Sussex Regiment"),
            u(B.gun, "Royal Artillery gun"),
        ]),
         bde(B, "Mounted Brigade", "Colonel D. H. Haslet", 8, [
             u(B.line, "Mounted Infantry Camel Regiment (dismounted)"),
             u(B.hussars, "19th Hussars (2 squadrons)", "steady-hussars"),
             u(B.mg, "Naval Brigade Gardner gun"),
         ])],
        notes=["The baggage camels, with their handlers and staff, go in the square, covering the ground of two foot "
               "units: each turn they stay put on a 1 and double-move on a 6, and slow and blind anyone moving or "
               "shooting through them.",
               "The ground is uneven: each turn the British roll 2D6 for each unit for how far it can see. The "
               "Gardner moves as horse artillery, at 12\" a move.",
               "The Burnaby effect: once in the game the British may re-roll any die after a combat begins."],
        portrait="stewart")
    mahdists = force(
        "abu-klea-mahdist", M, "Musa wad Hilu's Army", MAHDIST,
        "The ansar who gathered at the wells of Abu Klea to stop the Desert Column: Berber horse and tribesmen, "
        "the Mettemeh, matchlockmen sniping from the folds of the ground, and the main force that charged the "
        "square's rear corner.",
        general(M, None, MUSA),
        [bde(M, "Berber Contingent", None, 8, [u(M.horse, "Berber Horse"), *many(2, M.spearmen, "Berber Tribesmen")]),
         bde(M, "Mettemeh Contingent", None, 8, many(3, M.spearmen, "Mettemeh Tribesmen")),
         bde(M, "Matchlockmen", None, 8, many(6, M.riflemen, "Matchlockmen")),
         bde(M, "Main Force, 1st Brigade", None, 8, many(3, M.spearmen, "Mahdist Tribesmen")),
         bde(M, "Main Force, 2nd Brigade", None, 8, many(2, M.spearmen, "Mahdist Tribesmen"))],
        notes=[UNNAMED.format(who="Musa's brigade commanders (Ali ibn Musa, Abdallah Banda and others)"),
               "Each unit of matchlockmen is six riflemen and twelve spearmen; the tribesmen are in units of 30 to "
               "40.",
               "The main force begins off the table to the east, the rest hidden in the folds of the ground."],
        portrait=None)
    return battle(
        "abu-klea", "Abu Klea", "17 January 1885",
        "Stewart's Desert Column, some 1,400 men on camels, was hurrying across the Bayuda desert to reach Gordon "
        "when it found the Mahdists holding the wells of Abu Klea. Stewart advanced in square on foot; a mass of "
        "ansar charged its rear left corner, where the Gardner gun jammed and the Heavy Camel Regiment was out of "
        "place, and broke into the square. Burnaby was killed, but the square closed round the baggage camels, its "
        "fire drove the Mahdists off, and the column won the wells.",
        "Dromedaries at Dawn: Sir Herbert Stewart and the Battle of Abu Klea", "Battle of Abu Klea",
        [british, mahdists],
        {BRITISH: side("Herbert Stewart", "stewart"), MAHDIST: side("Musa wad Hilu")},
        art("/art/battle-of-abu-klea-william-barnes-wollen-960.jpg", "The Battle of Abu Klea",
            "William Barnes Wollen", "1896",
            "https://commons.wikimedia.org/wiki/File:Battle_of_Abu_Klea,_William_Barnes_Wollen.jpg"))


# ─── Omdurman, 2 September 1898 (pp. 74-83) ───────────────────────────────────────────────────────────────────

def omdurman():
    stubborn = ("stubborn-line",)
    british = force(
        "omdurman-british", B, "Macdonald's Stand", BRITISH,
        "Macdonald's brigade of Egyptian and Sudanese battalions, left alone on the plain as Kitchener wheeled "
        "towards Omdurman, Wauchope's British brigade marching to its aid, and the 21st Lancers on the far flank.",
        general(B, None, MACDONALD),
        [bde(B, "Macdonald's Brigade", None, 8, [
            u(B.egyptians, "8th Egyptian Infantry"),
            u(B.egyptians, "12th Sudanese Infantry"),
            u(B.egyptians, "13th Sudanese Infantry"),
            u(B.egyptians, "14th Sudanese Infantry"),
            u(B.mg, "Maxim machine-gun"),
        ]),
         bde(B, "Wauchope's 1st Brigade", None, WAUCHOPE, [
             u(B.line, "1st Royal Warwickshire Regiment", *stubborn),
             u(B.line, "1st Lincolnshire Regiment", *stubborn),
             u(B.line, "1st Seaforth Highlanders", *stubborn),
             u(B.line, "1st Cameron Highlanders", *stubborn),
             u(B.mg, "Maxim machine-gun"),
         ]),
         bde(B, "21st Lancers", "Colonel Rowland Hill Martin", 8,
             [u(B.lancers, f"21st Lancers, {s} Squadron") for s in "ABCD"])],
        notes=["Macdonald is the commander-in-chief here, rated 10, and leads his brigade himself: it has a rated "
               "8 commander in his place.",
               "From turn two, Wauchope's brigade comes on one unit a turn, in march column, once the British roll "
               "9 or more on 2D6.",
               "The 21st Lancers' charge is a sideshow beside the main game, against the Mahdists hidden in the "
               "wadi."],
        portrait="macdonald")
    mahdists = force(
        "omdurman-mahdist", M, "The Green Flag", MAHDIST,
        "The Khalifa's Green Flag, fresh from behind the Kerreri hills, that fell on Macdonald's brigade as the rest "
        "of Kitchener's army marched away, and the warriors hidden in the wadi who met the 21st Lancers.",
        general(M, "Uthman al-Din", 8),
        [bde(M, "Green Banner", "Yagoub Baasi", 8, [*many(3, M.spearmen, "Green Banner Tribesmen"),
                                                   u(M.riflemen, "Green Banner Riflemen", "warband-riflemen")]),
         bde(M, "Green Banner Reserve", None, 8, [*many(3, M.spearmen, "Green Banner Reserve Tribesmen"),
                                                 u(M.riflemen, "Green Banner Reserve Riflemen",
                                                   "warband-riflemen")]),
         bde(M, "Wadi Mahdists", "Al Haj Younis Abakar", 8, many(4, M.spearmen, "Wadi Mahdists"))],
        notes=[UNNAMED.format(who="the reserve's commander (Abdelwahid al-Nur)"),
               "Each brigade is four units of 36 (24 in the wadi). The book rates tribesmen and riflemen, both "
               "Warbands, but doesn't say which units are which: each banner has one of riflemen here.",
               "Four units start behind the hills; from turn two each 5 or 6 the Mahdists roll on 2D6 brings on "
               "two more."],
        portrait=None)
    return battle(
        "omdurman", "Omdurman", "2 September 1898",
        "Kitchener's Anglo-Egyptian army, camped with its back to the Nile at Egeiga, shot down the Khalifa's "
        "dawn attack with rifles, Maxims and the gunboats' guns. As it marched on Omdurman the 21st Lancers "
        "charged into a hidden khor full of warriors, and the Black and Green Flags fell on Macdonald's brigade, "
        "left alone on the plain. Macdonald wheeled his battalions to meet each attack in turn until help came, "
        "and the Khalifa's army was destroyed, and with it the Mahdist state.",
        "Victorian Exorcism: Herbert Kitchener and the Battle of Omdurman", "Battle of Omdurman",
        [british, mahdists],
        {BRITISH: side("Herbert Kitchener", "kitchener"), MAHDIST: side("Abdallahi ibn Muhammad", "khalifa")},
        art("/art/richard-caton-woodville-1856-1927-the-charge-of-the-21st-lancers-at-the-battle-of-omdurman-2-"
            "september-1898-wag-152-walker-art-gallery-960.jpg", "The Charge of the 21st Lancers at Omdurman",
            "Richard Caton Woodville", "1898",
            "https://commons.wikimedia.org/wiki/File:Richard_Caton_Woodville_(1856-1927)_-_The_Charge_of_the_21st_"
            "Lancers_at_the_Battle_of_Omdurman,_2_September_1898_-_WAG_152_-_Walker_Art_Gallery.jpg"))


if __name__ == "__main__":
    for b in (tel_el_kebir(), shaikan(), khartoum(), first_el_teb(), second_el_teb(), abu_klea(), omdurman()):
        write(b)
