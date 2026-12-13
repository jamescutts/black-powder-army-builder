"""
Writes the forces of Zulu!'s six scenarios (src/data/battles/<id>.json) on its points-free lists
(scripts/lists/zulu.py), from each scenario's Black Powder forces: Isandlwana, Rorke's Drift, Nyezane, Hlobane,
Khambula and Gingindlovu.

    python3 scripts/forces/zulu.py && npm run check:forces

Zulu! rates its troops afresh for each battle, so each unit is the list's nearest troop type, with the scenario's
ratings where the list offers them as upgrades. Summaries are our own words. The paintings are those planned.ts
gave these battles before their forces were written.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/battles"

BOOK = "Black Powder: Zulu! (Warlord Games)"
CAMPAIGN = "anglo-zulu-war"
BRITISH, ZULU = "British", "Zulu"

RATED = {9: "Excellent Commander (Staff Rating 9)", 8: "Average Commander (Staff Rating 8)", 7: "Poor Commander (Staff Rating 7)",
         6: "Idiot Commander (Staff Rating 6)"}

NOTES = [
    "Zulu! rates its troops afresh for each battle: each unit is the list's nearest troop type, with the "
    "scenario's ratings where the list offers them. The scenario's stat table gives the exact values.",
    "Staff Ratings are the scenario's; where it gives none, 8.",
]

# The commanders the book rates, as the lists name them
WOOD = "Colonel Evelyn Wood (Staff Rating 10)"
BULLER = "Brevet-Colonel Redvers Buller (Staff Rating 10)"
PEARSON = "Colonel Charles Pearson (Staff Rating 8)"
CHARD = "Lieutenant John Chard, Royal Engineers (Staff Rating 10)"
BROMHEAD = "Lieutenant Gonville Bromhead, 24th Regiment (Staff Rating 10)"
RUSSELL = "Lieutenant-Colonel Cecil Russell (Staff Rating 8)"
UYS = "Piet Uys (Staff Rating 8)"
HAMU = "Prince Hamu kaNzibe (Staff Rating 8)"
LAW = "Lieutenant-Colonel Francis Law (Staff Rating 7)"
PEMBERTON = "Lieutenant-Colonel Wykeham Pemberton, 60th Rifles (Staff Rating 7)"
BARROW = "Major Percy Barrow, 19th Hussars (Staff Rating 7)"
GODIDE = "Godide kaNdlela (Staff Rating 8)"
DABULAMANZI = "Prince Dabulamanzi kaMpande (Staff Rating 7)"
MEHLOKAZULU = "Mehlokazulu kaSihayo (Staff Rating 8)"
MNYAMANA = "Mnyamana Buthelezi (Staff Rating 8)"
ZIBHEBHU = "Zibhebhu kaMaphitha (Staff Rating 7)"
SITHOLE = "Sithole (Staff Rating 7)"
MBETE = "Mbete (Staff Rating 7)"
MBILWANE = "Chief Mbilwane kaMahlanganisa (Staff Rating 7)"
MASEGWANE = "Chief Masegwane kaSopigwasi (Staff Rating 7)"
SIGCWELEGCWELE = "Chief Sigcwelegcwele kaMhlekehleke (Staff Rating 7)"


class B:
    """The British and Colonial Forces (zulu-british)"""
    nation, brigade, cinc = "zulu-british", "zub-brigade", "zub-cinc"
    line, rorkes, naval, engineers, mi = "zub-line", "zub-rorkes-drift", "zub-naval-brigade", "zub-engineers", \
        "zub-mounted-infantry"
    horse, woods, nnc, pioneers, nnh = "zub-volunteer-horse", "zub-woods-irregulars", "zub-nnc", "zub-pioneers", \
        "zub-native-horse"
    renegades, seven, nine, gatling, rockets = "zub-renegade-zulus", "zub-seven-pounder", "zub-nine-pounder", \
        "zub-gatling", "zub-rockets"


class Z:
    """The Zulu Kingdom (zulu-kingdom)"""
    nation, brigade, cinc = "zulu-kingdom", "zuz-brigade", "zuz-cinc"
    warband, abaqulusi = "zuz-warband", "zuz-abaqulusi"


FIREARMS = "firearms-warband"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


def regiment(name, n, *options, armed=None):
    """A Zulu regiment's n units; `armed` of them with firearms (all when left out)"""
    armed = n if armed is None else armed
    return [u(Z.warband, f"{name} ({i + 1})" if n > 1 else name, *([FIREARMS] if i < armed else []), *options)
            for i in range(n)]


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


def force(fid, L, name, side, summary, command, brigades, notes=()):
    return {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
            "notes": [*NOTES, *notes], "command": command, "brigades": brigades}


def battle(bid, name, date, summary, scenario, wiki, forces, sides, art):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": art,
            "sides": {k: {"commander": v} for k, v in sides.items()}, "summary": summary,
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


# ─── Isandlwana, 22 January 1879 (pp. 14-25) ──────────────────────────────────────────────────────────────────

def isandlwana():
    companies = [("C Company", "Captain Reginald Younghusband"), ("F Company", "Captain William Mostyn"),
                 ("E Company", "Lieutenant Charles Cavaye"), ("A Company", "Captain William Degacher"),
                 ("H Company", "Captain George Wardell"), ("G Company", "Lieutenant Charles Pope")]
    british = force(
        "isandlwana-british", B, "The 24th's Firing Line", BRITISH,
        "The companies of the 1st and 2nd Battalions, 24th Foot, strung out in a long line before the camp, in the "
        "moments before it collapsed and they tried to fall back on the tents.",
        general(B, "Lieutenant-Colonel Henry Pulleine", 8),
        [bde(B, name, captain, 8, [u(B.line, f"{name}, {'2nd' if name == 'G Company' else '1st'} Battalion, 24th Foot")])
         for name, captain in companies],
        notes=["The scenario gives each player a company to bring back to the camp, with no one in overall "
               "command: each company is its own brigade here, its captain its commander, and Pulleine stands in "
               "as commander-in-chief.",
               "The book plays with four to six companies, from left to right C, F, E, A, H and G; with four "
               "players it left out E and G.",
               "A company scores a victory point for reaching the camp under orders, not in rout, and one for each "
               "turn it spends on the table."])
    zulus = force(
        "isandlwana-zulu", Z, "The Chest of the Impi", ZULU,
        "The uMbonambi, uMcijo and uNokhenke regiments of the Zulu chest, who closed on the 24th's line as its "
        "fire slackened and broke into the camp.",
        general(Z, "Ntshingwayo kaMahole", 8),
        [bde(Z, "uMbonambi", None, 8, regiment("uMbonambi", 2, armed=1)),
         bde(Z, "uMcijo", None, 8, regiment("uMcijo", 3, armed=1)),
         bde(Z, "uNokhenke", None, 8, regiment("uNokhenke", 2, armed=1))],
        notes=["The umpire plays the Zulus, with as many regiments as he likes: a regiment driven off the table "
               "comes back on.",
               "Up to half the Zulu units may have firearms (range 18\"); the rest have assegais (range 6\")."])
    return battle(
        "isandlwana", "Isandlwana", "22 January 1879",
        "While Chelmsford was away with half his column, some 20,000 Zulus fell on the camp below Isandlwana hill. "
        "The 24th Foot and its supports held a long firing line out in front of the tents until their fire "
        "slackened and the horns of the impi closed round them; the line fell back, broke, and was overrun, and "
        "almost all of the 24th's men in the camp were killed: one of the worst defeats of Britain's colonial "
        "wars.",
        "\"Eat 'em up!\": The Stunning Victory at Isandlwana", "Battle of Isandlwana", [british, zulus],
        {BRITISH: "Henry Pulleine", ZULU: "Ntshingwayo kaMahole"},
        art("/art/charles-edwin-fripp-1854-1906-the-battle-of-isandlwana-22-january-1879-nam-1960-11-182-national-"
            "army-museum-960.jpg", "The Battle of Isandlwana", "Charles Edwin Fripp", "1885",
            "https://commons.wikimedia.org/wiki/File:Charles_Edwin_Fripp_(1854-1906)_-_The_Battle_of_Isandlwana,"
            "_22_January_1879_-_NAM._1960-11-182_-_National_Army_Museum.jpg"))


# ─── Rorke's Drift, 22-23 January 1879 (pp. 26-43) ────────────────────────────────────────────────────────────

def rorkes_drift():
    squads = ["Allan", "Fagan", "Harrigan", "Hayden", "Hunter", "Hitch", "Hook", "Robert Jones", "William Jones",
              "Maxfield", "Schliess", "Williams"]
    british = force(
        "rorkes-drift-british", B, "The Garrison of Rorke's Drift", BRITISH,
        "B Company, 2nd Battalion, 24th Foot and the few others at the mission station, behind their walls of "
        "mealie bags and biscuit boxes, who held the hospital and the storehouse through the night.",
        general(B, None, CHARD),
        [bde(B, "The Garrison", None, BROMHEAD, [u(B.rorkes, f"{name}'s squad") for name in squads])],
        notes=["The book represents about three defenders to a model, in twelve squads of four, each named for "
               "one of the garrison.",
               "Chard and Bromhead command as equals, with no brigades: either may order any squad, though a squad "
               "takes orders from only one of them a turn.",
               "Every unit in the compound counts as a Marauder, and squads in the buildings fight as defending "
               "buildings: +3 in combat as standard units, and a 2+ save in most cases."])
    zulus = force(
        "rorkes-drift-zulu", Z, "The Undi Reserve", ZULU,
        "The uThulwana, uDloko, iNdlondlo and iNdluyengwe, the regiments of the reserve that crossed the Buffalo "
        "after Isandlwana and attacked the mission station through the night.",
        general(Z, None, DABULAMANZI),
        [bde(Z, "uThulwana", None, ZIBHEBHU, regiment("uThulwana", 3)),
         bde(Z, "uDloko", "Mehlokazulu kaSihayo", 7, regiment("uDloko", 3)),
         bde(Z, "iNdlondlo", None, SITHOLE, regiment("iNdlondlo", 3)),
         bde(Z, "iNdluyengwe", None, MBETE, regiment("iNdluyengwe", 3))],
        notes=["Every Zulu unit has some firearms here, counted as smoothbore muskets (range 18\", 1 shot).",
               "Zulu morale is 3+ for the first two turns and 4+ after that: take Battle-fury for those turns.",
               "The book rates Mehlokazulu 7 here, below the list's 8 for him."])
    return battle(
        "rorkes-drift", "Rorke's Drift", "22–23 January 1879",
        "Barely 150 men, most of them B Company, 2/24th, walled the mission station at Rorke's Drift with mealie "
        "bags and biscuit boxes when they heard of Isandlwana. Some 4,000 Zulus of the reserve attacked them from "
        "late afternoon through the night, set the hospital alight and fought room to room, but the garrison "
        "held its last ring of boxes until the Zulus drew off at dawn. Eleven Victoria Crosses were awarded.",
        "\"Like Rats in a Trap\": The Defence of Rorke's Drift", "Battle of Rorke's Drift", [british, zulus],
        {BRITISH: "John Chard", ZULU: "Prince Dabulamanzi kaMpande"},
        art("/art/elizabeth-southerden-butler-lady-butler-1846-1933-the-defence-of-rorke-s-drift-rcin-405897-"
            "royal-collection-960.jpg", "The Defence of Rorke's Drift", "Elizabeth Thompson", "1880",
            "https://commons.wikimedia.org/wiki/File:Elizabeth_Southerden_Butler,_Lady_Butler_(1846-1933)_-_The_"
            "Defence_of_Rorke%27s_Drift_-_RCIN_405897_-_Royal_Collection.jpg"))


# ─── Nyezane, 22 January 1879 (pp. 44-55) ─────────────────────────────────────────────────────────────────────

def nyezane():
    british = force(
        "nyezane-british", B, "Pearson's Column", BRITISH,
        "No. 1 Column on the march to Eshowe: the Buffs and the 99th, the Naval Brigade with its guns and Gatling, "
        "mounted infantry and volunteers, and two battalions of the Natal Native Contingent.",
        general(B, None, PEARSON),
        [bde(B, "Pearson's Command", None, 8, [
            u(B.seven, "Royal Artillery 7-pounder"),
            u(B.engineers, "No. 2 Company, Royal Engineers"),
            u(B.line, "2nd Battalion, 3rd Regiment (the Buffs)"),
            u(B.line, "99th Regiment"),
        ]),
         bde(B, "Naval Brigade", None, 8, [
             u(B.seven, "Naval Brigade 7-pounder"),
             u(B.gatling, "Naval Brigade Gatling"),
             u(B.mi, "No. 2 Squadron, Mounted Infantry"),
             u(B.mi, "Stanger and Victoria Mounted Rifles"),
         ]),
         bde(B, "Natal Native Contingent Brigade", None, 7, [
             u(B.horse, "Natal Hussars", "natal-hussars-volunteer-horse"),
             u(B.nnc, "1st Battalion, 2nd Regiment NNC", "rifles-nnc"),
             u(B.nnc, "2nd Battalion, 2nd Regiment NNC", "rifles-nnc"),
             u(B.pioneers, "No. 2 Company, Natal Native Pioneers"),
         ])],
        notes=["The book fields the mounted infantry and mounted rifles dismounted here, as Small infantry "
               "3/2/4+/2, Stubborn.",
               "The 7-pounders are Steady, Morale 4+; the Gatling shoots as Special.",
               "No more than a third of the column may start across the river."])
    zulus = force(
        "nyezane-zulu", Z, "Godide's Impi", ZULU,
        "Some 6,000 warriors of the coastal regiments, who lay in wait on the spurs above the Nyezane to catch "
        "the column as it crossed.",
        general(Z, None, GODIDE),
        [bde(Z, "The Left Horn", None, 8, regiment("izinGulube", 2, armed=1)),
         bde(Z, "The Chest and Right Horn", None, 8, [
             *regiment("iQhwa", 2, armed=1), *regiment("Mxhapho", 2, armed=1),
             *regiment("iNgwegwe", 2, armed=1), *regiment("inSukamgeni", 2, armed=1)])],
        notes=["The scenario gives commanders (8) to the izinGulube and the iQhwa only: the iQhwa's leads the "
               "rest here.",
               "Up to half the Zulu units may have firearms (range 18\"); the rest have assegais (range 6\").",
               "The chest and horns each enter on an odd roll."])
    return battle(
        "nyezane", "Nyezane", "22 January 1879",
        "Pearson's coastal column, marching on Eshowe, was crossing the Nyezane when its scouts flushed the Zulus "
        "waiting on the hills above. The column deployed in haste; its guns, rockets and Gatling and the "
        "volleys of the Buffs and the 99th stopped the chest, and the horns never closed. The Zulus were driven "
        "off the hills on the same morning that the main impi destroyed the camp at Isandlwana.",
        "\"Battle in Earnest\": the Missed Opportunity at Nyezane", "Battle of Inyezane", [british, zulus],
        {BRITISH: "Charles Pearson", ZULU: "Godide kaNdlela"},
        art("/art/the-zulu-war-the-naval-brigade-landed-from-hms-active-a-sketch-at-the-lower-tugela-drift-the-"
            "graphic-1879-960.jpg",
            "The Naval Brigade from HMS Active at the Lower Tugela Drift, before it marched with Pearson's column",
            "The Graphic", "1879",
            "https://commons.wikimedia.org/wiki/File:The_Zulu_War,_the_Naval_Brigade_landed_from_HMS_%27Active%27,"
            "_a_Sketch_at_the_Lower_Tugela_Drift_-_The_Graphic_1879.jpg", crop=[2, 3, 2, 10]))


# ─── Hlobane, 28 March 1879 (pp. 56-67) ───────────────────────────────────────────────────────────────────────

def hlobane():
    hlobane_mi = ("skirmish-mounted-infantry", "marauders-mounted-infantry")
    british = force(
        "hlobane-british", B, "Wood's Mounted Force", BRITISH,
        "Wood's mounted volunteers, burghers and irregulars, caught on top of the Hlobane plateau by the arrival "
        "of the main Zulu army and racing to get off it.",
        general(B, None, WOOD),
        [bde(B, "Bullerforce", None, BULLER, [
            u(B.rockets, "Royal Artillery Rocket Battery (mule-mounted)"),
            u(B.horse, "Frontier Light Horse"),
            u(B.horse, "Transvaal Rangers"),
            u(B.horse, "Border Lancers"),
            u(B.horse, "Baker's Horse"),
        ]),
         bde(B, "Burgher Force", None, UYS, [u(B.horse, "The Burgher Force")]),
         bde(B, "Russellforce", None, RUSSELL, [
             u(B.rockets, "Royal Artillery Rocket Battery (mule-mounted)"),
             u(B.mi, "1st Squadron, Mounted Infantry", *hlobane_mi),
             u(B.nnh, "Natal Native Horse (Edendale Troop)", "hlobane-native-horse"),
             u(B.horse, "Kaffrarian Vanguard"),
             u(B.woods, "1st Battalion, Wood's Irregulars"),
         ]),
         bde(B, "Woodforce", "Major Charles Knox-Leet", 8, [u(B.woods, "2nd Battalion, Wood's Irregulars")]),
         bde(B, "Renegade Zulus", None, HAMU, [u(B.renegades, "Hamu's warriors")])],
        notes=["The scenario is for four players, with no overall commander: Wood leads Woodforce himself. Here "
               "he is the commander-in-chief, and Knox-Leet, who led the 2nd Battalion, commands Woodforce.",
               "The book doesn't say how many units Hamu's renegade Zulus make: one here.",
               "Each side has its own mission: Hamu's is to survive, whatever becomes of the British."])
    zulus = force(
        "hlobane-zulu", Z, "The Main Impi and the abaQulusi", ZULU,
        "The abaQulusi defending their cattle on Hlobane, and the main Zulu army on its way to Khambula, whose "
        "regiments arrived to cut the British off the mountain.",
        general(Z, "Ntshingwayo kaMahole", 8),
        [bde(Z, "iNgobamakhosi", None, MEHLOKAZULU, regiment("iNgobamakhosi", 4, armed=2)),
         bde(Z, "abaQulusi", None, MNYAMANA, [
             *[u(Z.abaqulusi, f"abaQulusi ({i + 1})", "firearms-abaqulusi", "skirmish-abaqulusi") for i in range(2)],
             *[u(Z.abaqulusi, f"abaQulusi ({i + 3})") for i in range(2)]])],
        notes=["The main impi arrives a regiment a turn, on a 6 from turn 2, then a 5 and so on, and the turn "
               "after the British cross the middle of the table; more regiments may follow if they're needed.",
               "Up to half the Zulu units may have firearms (range 18\"); the rest have assegais (range 6\"). "
               "Each abaQulusi unit is a Warband or Skirmishers, chosen at the start: two of each here.",
               "The scenario leaves the impi's commander-in-chief off the table: Ntshingwayo, who led it, stands "
               "in here."])
    return battle(
        "hlobane", "Hlobane", "28 March 1879",
        "Wood sent his mounted men up the flat-topped mountain of Hlobane to drive off the abaQulusi's cattle. "
        "They had taken the plateau when they saw the main Zulu army, marching on Khambula, arriving below. The "
        "abaQulusi turned on them, and the British and their allies fled down the steep Devil's Pass in a costly "
        "rout; Piet Uys was among the dead.",
        "\"Mountain Trap\": The Battle of Hlobane", "Battle of Hlobane", [british, zulus],
        {BRITISH: "Evelyn Wood", ZULU: "Ntshingwayo kaMahole"},
        art("/art/battle-of-hlobane01-960.jpg", "Captain Campbell's Rush on the Cave at Hlobane", "unknown artist",
            "c. 1879", "https://commons.wikimedia.org/wiki/File:Battle_of_Hlobane01.jpg", crop=[1, 1, 1, 4.5],
            focus="50% 12%"))


# ─── Khambula, 29 March 1879 (pp. 68-75) ──────────────────────────────────────────────────────────────────────

def khambula():
    british = force(
        "khambula-british", B, "The Defenders of the Cattle Kraal", BRITISH,
        "The companies of the 13th and 90th Light Infantry who held the cattle kraal below Wood's laager and "
        "redoubt, and the guns that fired in support.",
        general(B, None, WOOD),
        [bde(B, "Captain Cox", "Captain Cox", 8, [u(B.line, "Company, 13th Light Infantry")]),
         bde(B, "Captain Paterson", "Captain Paterson", 8, many(2, B.line, "Company, 90th Light Infantry")),
         bde(B, "Captain Wilkins", "Captain Wilkins", 8, [u(B.line, "Company, 13th Light Infantry")]),
         bde(B, "The Guns", None, 8, many(4, B.seven, "Royal Artillery 7-pounder", "morale-3-seven-pounder"))],
        notes=["The battle is fought for the cattle kraal in four stages: Cox's company holds it from the start, "
               "Paterson's come on in stage 2 and Wilkins's in stage 4.",
               "The guns are off the table to the north-west and fire only in a stage that starts with a 5 or 6, "
               "never indirectly.",
               "The scenario rates neither Wood nor the captains."])
    zulus = force(
        "khambula-zulu", Z, "The Right Horn", ZULU,
        "The iNgobamakhosi and uVe of the Zulu right horn, who attacked ahead of the rest of the impi and fought "
        "for the cattle kraal and the dunghill below the laager.",
        general(Z, None, MNYAMANA),
        [bde(Z, "iNgobamakhosi", "Somopho", 8, [*regiment("iNgobamakhosi", 3, "khambula-warband", armed=0),
                                                 u(Z.warband, "iNgobamakhosi on the dunghill", "khambula-warband")]),
         bde(Z, "uVe", "Mbilini waMswati", 8, regiment("uVe", 2, "khambula-warband", armed=0))],
        notes=["The book rates the Zulus 6/2/4+/2 here, all with firearms: Morale 3+ in stage 1 (Battle-fury) and "
               "5+ in stage 4 (Flagging).",
               "The iNgobamakhosi's three units come on in stage 1, the uVe in stage 3; the unit on the dunghill "
               "is there all game and can't leave it. Zulu units must try to reach the enemy.",
               "Mnyamana led the impi with Ntshingwayo; the scenario rates neither, nor Somopho and Mbilini."])
    return battle(
        "khambula", "Khambula", "29 March 1879",
        "The day after Hlobane the main Zulu army attacked Wood's camp at Khambula: a laager of wagons, a cattle "
        "kraal and a redoubt on a ridge. Wood's mounted men rode out to provoke the right horn into attacking "
        "before the rest of the impi was ready, and the regiments came on piecemeal against the British fire. "
        "After four hours the Zulus broke and were pursued from the field. It was the turning point of the war.",
        "\"On the Horns of a Dilemma\": The Battle of Khambula", "Battle of Kambula", [british, zulus],
        {BRITISH: "Evelyn Wood", ZULU: "Mnyamana Buthelezi"},
        art("/art/kambula-1-960.jpg", "The Battle of Khambula", "Charles Robinson, after Melton Prior", "1879",
            "https://commons.wikimedia.org/wiki/File:Kambula_1.jpg"))


# ─── Gingindlovu, 2 April 1879 (pp. 76-85) ────────────────────────────────────────────────────────────────────

def gingindlovu():
    british = force(
        "gingindlovu-british", B, "The Eshowe Relief Column", BRITISH,
        "Chelmsford's relief column in its square laager by the Nyezane: the Naval Brigade, the 57th, 60th, 91st "
        "and 99th, two battalions of the Natal Native Contingent, with Gatlings and rockets at the corners.",
        general(B, "Lord Chelmsford", 8),
        [bde(B, "Advance Division", None, LAW, [
            u(B.naval, "Naval Brigade"),
            u(B.naval, "57th Regiment, advance company"),
            u(B.line, "99th Regiment"),
            u(B.line, "91st Highlanders"),
            u(B.nnc, "4th Battalion, Natal Native Contingent"),
            *many(2, B.rockets, "Rocket tube", "stubborn-rockets"),
        ]),
         bde(B, "Rear Division", None, PEMBERTON, [
             u(B.line, "3rd Battalion, 60th Rifles"),
             u(B.naval, "Naval Brigade and Royal Marines"),
             u(B.line, "57th Regiment"),
             u(B.nnc, "5th Battalion, Natal Native Contingent"),
             u(B.gatling, "Gatling gun"),
             u(B.nine, "Royal Artillery 9-pounder"),
         ]),
         bde(B, "Mounted Brigade", None, BARROW, [
             u(B.mi, "Mounted Infantry"),
             u(B.nnh, "Natal Native Horse"),
             u(B.nnh, "Native Foot Scouts"),
         ])],
        notes=["The umpire plays the British, who begin formed in their square: the 60th on the north face, the "
               "91st on the east, the 57th on the south and the 99th on the west. The 3rd's two companies, beside "
               "the 99th in the battle report, aren't in the scenario's forces.",
               "No one plays Chelmsford, so the book gives him no Staff Rating."])
    zulus = force(
        "gingindlovu-zulu", Z, "Somopho's Impi", ZULU,
        "The regiments sent to stop the relief of Eshowe, full of confidence after Isandlwana, who attacked the "
        "square from three sides and were cut down by its fire.",
        general(Z, "Chief Somopho kaZikhali", 8),
        [bde(Z, "uMcijo", None, MBILWANE, regiment("uMcijo", 3, "stubborn-warband")),
         bde(Z, "uMbonambi", None, DABULAMANZI, regiment("uMbonambi", 3, "stubborn-warband")),
         bde(Z, "uMhlanga", None, MASEGWANE, regiment("uMhlanga", 3, "stubborn-warband")),
         bde(Z, "uThulwana and iNgobamakhosi", None, SIGCWELEGCWELE,
             [*regiment("uThulwana", 1, "stubborn-warband"), *regiment("iNgobamakhosi", 2, "stubborn-warband")])],
        notes=["Zulu morale ran high: every unit is Stubborn, and every one has some firearms, counted as "
               "smoothbore muskets (range 18\").",
               "Each regiment scores its own victory points, for the first to hit the British, the first into "
               "mêlée, breaking the square, capturing a Gatling or rocket tube, or killing Chelmsford.",
               "The scenario doesn't rate Somopho, the commander-in-chief."])
    return battle(
        "gingindlovu", "Gingindlovu", "2 April 1879",
        "Chelmsford's column marching to relieve Eshowe formed a square laager near the ruins of Gingindlovu. At "
        "dawn the Zulus attacked it from three sides, confident after Isandlwana, but the volleys of the Martini-"
        "Henrys, the Gatlings and the rockets stopped them short of the wagons, and the mounted men pursued them "
        "from the field. The column relieved Eshowe the next day.",
        "\"Ginginiloveyou!\": The Battle of Gingindlovu", "Battle of Gingindlovu", [british, zulus],
        {BRITISH: "Lord Chelmsford", ZULU: "Somopho kaZikhali"},
        art("/art/the-final-repulse-of-the-zulus-at-ginghilovo-iln-1879-960.jpg",
            "The Final Repulse of the Zulus at Gingindlovu", "The Illustrated London News", "1879",
            "https://commons.wikimedia.org/wiki/File:The_final_repulse_of_the_Zulus_at_Ginghilovo_-_ILN_1879.jpg"))


if __name__ == "__main__":
    for b in (nyezane(), isandlwana(), rorkes_drift(), hlobane(), khambula(), gingindlovu()):
        write(b)
