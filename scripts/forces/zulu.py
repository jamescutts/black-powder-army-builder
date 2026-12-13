"""
Writes the forces of the Anglo-Zulu War's battles (src/data/battles/<id>.json) on Zulu!'s points-free lists
(scripts/lists/zulu.py):

- the book's six scenarios (Isandlwana, Rorke's Drift, Nyezane, Hlobane, Khambula and Gingindlovu), from each
  scenario's Black Powder forces;
- the rest of the war's engagements in Wikipedia's campaignbox (Sihayo's Kraal, Zungwini Mountain, the siege of
  Eshowe, Intombe, Zungeni Mountain and Ulundi), from their Wikipedia articles, rated as the book rates the same
  troops in its battles.

    python3 scripts/forces/zulu.py && npm run check:forces

Zulu! rates its troops afresh for each battle, so each unit is the list's nearest troop type, with the scenario's
ratings where the list offers them as upgrades. Summaries are our own words. The paintings are those planned.ts
gave these battles before their forces were written.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lists"))
from zulu_portraits import PORTRAITS, key_for  # noqa: E402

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
OURS = [
    "Zulu! has no scenario for this battle. The force is built from Wikipedia's account of it, one unit to each "
    "battalion's companies or each regiment, the smallest fielded as Small units, rated as the book rates the "
    "same troops in its battles.",
    "Staff Ratings are ours: 8 unless the list has the commander as a famous general.",
]
NO_CAVALRY = "Zulu! rates no regular British cavalry, so the list has none"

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


def force(fid, L, name, side, summary, command, brigades, notes=(), base=NOTES, missing=()):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*base, *notes]}
    # The general's portrait, where we have one of the man the force's command names
    portrait = key_for(command[0].get("name") if command else None)
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def side(commander):
    d = {"commander": commander}
    if portrait := key_for(commander):
        d["portrait"] = PORTRAITS[portrait]
    return d


def battle(bid, name, date, summary, scenario, wiki, forces, sides, art):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": art} if art else {}),
            "sides": {k: side(v) for k, v in sides.items() if v}, "summary": summary,
            "sources": [*([{"label": f"{BOOK}, {scenario}"}] if scenario else []),
                        *({"label": f"{w} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + w.replace(" ", "_")}
                          for w in ([wiki] if isinstance(wiki, str) else wiki))],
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
         bde(B, "Woodforce", "Major William Knox Leet", 8, [u(B.woods, "2nd Battalion, Wood's Irregulars")]),
         bde(B, "Renegade Zulus", None, HAMU, [u(B.renegades, "Hamu's warriors")])],
        notes=["The scenario is for four players, with no overall commander: Wood leads Woodforce himself. Here "
               "he is the commander-in-chief, and Knox Leet, who led the 2nd Battalion, commands Woodforce.",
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


# ─── The rest of the war, from Wikipedia ─────────────────────────────────────────────────────────────────────

HOMESTEAD = ("Zulu! fields no Zulu skirmishers but the abaQulusi: these warriors, who fought from cover among "
             "the homesteads, are Zulu regiments here.")


def sihayos_kraal():
    british = force(
        "sihayos-kraal-british", B, "Glyn's Column", BRITISH,
        "Companies of the 1/24th, the 3rd Natal Native Contingent and Russell's mounted infantry, sent the day "
        "after the Centre Column crossed the Buffalo to clear Sihayo's stronghold in its gorge.",
        general(B, "Colonel Richard Glyn", 8),
        [bde(B, "The 24th Foot", "Captain William Degacher", 8,
             many(3, B.line, "Company, 1st Battalion, 24th Foot")),
         bde(B, "1st Battalion, 3rd NNC", "Commandant George Hamilton-Browne", 8,
             [u(B.nnc, "1st Battalion, 3rd Regiment NNC")]),
         bde(B, "2nd Battalion, 3rd NNC", "Commandant Edward Cooper", 8,
             [u(B.nnc, "2nd Battalion, 3rd Regiment NNC")]),
         bde(B, "Mounted Infantry", "Lieutenant-Colonel Cecil Russell", RUSSELL, [
             u(B.mi, "Mounted Infantry"),
             u(B.horse, "Natal Mounted Police"),
             u(B.horse, "Natal Carbineers"),
         ])],
        notes=["Chelmsford rode with the column, but Glyn commanded it.",
               "The 1st Battalion of the NNC made the frontal assault up the gorge, with the 24th behind it; the "
               "2nd Battalion and more of the 24th were held in reserve."],
        base=OURS)
    zulus = force(
        "sihayos-kraal-zulu", Z, "Sihayo's Qungebe", ZULU,
        "The few hundred men Sihayo had left to guard his homestead, under his son, who held the rocks of the "
        "gorge and the heights above it.",
        general(Z, "Mkumbikazulu kaSihayo", 8),
        [bde(Z, "The Qungebe", None, 8, [
            u(Z.warband, "Qungebe in the gorge", "small-warband", FIREARMS),
            u(Z.warband, "Qungebe on the heights", "small-warband"),
        ])],
        notes=["Some 200 to 300 warriors: two Small units here, those in the gorge and the 60 or so on the high "
               "ground. Sihayo and most of his men were away at oNdini.",
               HOMESTEAD],
        base=OURS)
    return battle(
        "sihayos-kraal", "Sihayo's Kraal", "12 January 1879",
        "The day after the Centre Column crossed the Buffalo at Rorke's Drift, Chelmsford sent a reconnaissance in "
        "force against the stronghold of Sihayo, whose sons' raid into Natal had been a pretext for the war. His "
        "Qungebe held a horseshoe gorge below the homestead; the Natal Native Contingent and the 24th cleared it "
        "and the mounted men drove off those on the heights. Mkumbikazulu was killed and the empty homestead "
        "burned: the war's first action.",
        None, "Action at Sihayo's kraal", [british, zulus],
        {BRITISH: "Richard Glyn", ZULU: "Mkumbikazulu kaSihayo"},
        ART.get("sihayos-kraal"))


def zungwini_mountain():
    british = force(
        "zungwini-mountain-british", B, "Wood's Column", BRITISH,
        "Wood's left column on its first push into Zululand: the 13th and 90th Light Infantry, a battery of "
        "7-pounders, Wood's Irregulars, and Buller's Frontier Light Horse with Piet Uys's burghers.",
        general(B, None, WOOD),
        [bde(B, "The Infantry", None, 8, [
            u(B.line, "1st Battalion, 13th Light Infantry"),
            u(B.line, "90th Light Infantry"),
            u(B.woods, "Wood's Irregulars"),
        ]),
         bde(B, "The Guns", "Brevet Lieutenant-Colonel Edmund Tremlett", 8,
             many(2, B.seven, "No. 11 Battery, 7th Brigade RA, 7-pounders")),
         bde(B, "Buller's Horse", None, BULLER, [u(B.horse, "Frontier Light Horse")]),
         bde(B, "The Burghers", None, UYS, [u(B.horse, "Piet Uys's burghers")])],
        notes=["The fighting of 20, 22 and 24 January is one battle here, with the force of the 24th, when the "
               "infantry and guns drove the abaQulusi off the mountain; on the 20th Buller's 104 horse fought "
               "alone.",
               "Eight companies of the 13th and 90th marched: one unit to each battalion's companies here, and "
               "one to each section of two guns. Four of the battery's six 7-pounders fought on the 24th."],
        base=OURS)
    zulus = force(
        "zungwini-mountain-zulu", Z, "The abaQulusi and Mbilini's Men", ZULU,
        "The abaQulusi of the royal homestead near Hlobane and the followers of the Swazi exile Mbilini, some "
        "4,000 men, who held Zungwini mountain against Wood's column.",
        general(Z, "Msebe kaMadaka", 8),
        [bde(Z, "The abaQulusi", None, 8, [
            *[u(Z.abaqulusi, f"abaQulusi ({i + 1})", "firearms-abaqulusi", "skirmish-abaqulusi") for i in range(2)],
            *[u(Z.abaqulusi, f"abaQulusi ({i + 3})") for i in range(2)]]),
         bde(Z, "Mbilini's Men", "Mbilini waMswati", 8, regiment("Mbilini's men", 2, armed=1))],
        notes=["About 1,000 men met Buller on the 20th and about 4,000 Wood on the 22nd and 24th: some 4,000 "
               "here, a unit to each 500 or so.",
               "Each abaQulusi unit is a Warband or Skirmishers: two of each here, as at Hlobane."],
        base=OURS)
    return battle(
        "zungwini-mountain", "Zungwini Mountain", "20–24 January 1879",
        "Wood's column, the left of Chelmsford's three, pushed into northern Zululand against the abaQulusi. "
        "Buller's horse raided their homesteads on Zungwini mountain on the 20th and fought their way back from "
        "a thousand warriors; on the 22nd Wood took the summit and its cattle, and on the 24th his infantry and "
        "guns drove 4,000 abaQulusi and Mbilini's men back off the mountain. That afternoon came the news of "
        "Isandlwana, and Wood fell back to a fortified camp.",
        None, "Zungwini Mountain skirmishes", [british, zulus],
        {BRITISH: "Evelyn Wood", ZULU: "Msebe kaMadaka"},
        ART.get("zungwini-mountain"))


def eshowe():
    british = force(
        "eshowe-british", B, "The Eshowe Garrison", BRITISH,
        "Pearson's No. 1 Column, dug in around the Norwegian mission at Eshowe after Nyezane: the Buffs and the "
        "99th, the Naval Brigade from HMS Active with its guns, Gatling and rockets, sappers and pioneers.",
        general(B, None, PEARSON),
        [bde(B, "The Infantry", None, 8, [
            *many(2, B.line, "2nd Battalion, 3rd Regiment (the Buffs)"),
            *many(2, B.line, "99th Regiment"),
            u(B.engineers, "No. 2 Company, Royal Engineers"),
            u(B.pioneers, "No. 2 Company, Natal Native Pioneers"),
        ]),
         bde(B, "Naval Brigade", None, 8, [
             u(B.naval, "Naval Brigade, HMS Active"),
             u(B.seven, "Naval Brigade 7-pounders"),
             u(B.gatling, "Naval Brigade Gatling"),
             u(B.rockets, "Naval Brigade rocket tube"),
             u(B.seven, "Royal Artillery 7-pounders"),
         ])],
        notes=["Some 1,300 European and 65 African troops held the fort at the start of the siege. Pearson sent "
               "his mounted men and the Natal Native Contingent back to Natal, so the garrison is his column at "
               "Nyezane without them, with the five companies that came up from the Lower Drift.",
               "Wikipedia gives no unit-by-unit return: one unit to each battalion's five or so companies here.",
               "The Zulus never stormed the fort. Its fighting was the garrison's raids, as on a homestead seven "
               "miles off in March, and the guns driving off the Zulus on the hills."],
        base=OURS)
    zulus = force(
        "eshowe-zulu", Z, "The Blockading Impi", ZULU,
        "The Zulus who watched Eshowe from the surrounding hills, cutting it off from Natal for ten weeks, until "
        "they gathered to stop the relief column at Gingindlovu.",
        general(Z, None, DABULAMANZI),
        [bde(Z, "On the Hills", None, 8, regiment("Regiment on the hills", 3, armed=1)),
         bde(Z, "On the Road to the Tugela", None, 8, regiment("Regiment on the Tugela road", 3, armed=1))],
        notes=["Wikipedia names none of the blockading regiments: six unnamed regiments here.",
               "The 12,000 Zulus Wikipedia gives are the impi that fought at Gingindlovu; far fewer watched the "
               "fort through most of the siege."],
        base=OURS)
    return battle(
        "eshowe", "Siege of Eshowe", "23 January – 3 April 1879",
        "After Nyezane, Pearson's column dug in around the mission at Eshowe. When news came of Isandlwana he "
        "chose to hold it, and the Zulus cut him off from Natal. For ten weeks the garrison lived on short "
        "rations, wasting with fever and signalling to the Tugela with heliographs, until Chelmsford's relief "
        "column fought its way through at Gingindlovu and marched in on 3 April.",
        None, "Siege of Eshowe", [british, zulus],
        {BRITISH: "Charles Pearson", ZULU: "Prince Dabulamanzi kaMpande"},
        art("/art/zuku-war-the-etshowe-relief-force-crossing-a-stream-960.jpg",
            "The Eshowe Relief Force Crossing a Stream", "William Heysham Overend", "1879",
            "https://commons.wikimedia.org/wiki/File:Zuku_War,_the_Etshowe_relief_force_crossing_a_stream.jpg"))


def intombe():
    british = force(
        "intombe-british", B, "Moriarty's Company", BRITISH,
        "Some 104 men of the 80th Foot sent to bring a wagon convoy into Lüneburg, laagered on both banks of the "
        "flooded Ntombe river.",
        general(B, "Captain David Moriarty", 8),
        [bde(B, "The North Bank", None, 8, [u(B.line, "80th Foot, in the laager", "small-line")]),
         bde(B, "The South Bank", "Lieutenant Henry Harward", 8, [u(B.line, "80th Foot, on the Lüneburg bank",
                                                                         "small-line")])],
        notes=["Most of the company was laagered with the wagons on the north bank, some thirty to forty men on "
               "the south: two Small units here.",
               "Harward rode off for help; Sergeant Anthony Booth took command of the forty or so on the south "
               "bank, formed them up and fought his way back to Lüneburg, and won the Victoria Cross."],
        base=OURS)
    zulus = force(
        "intombe-zulu", Z, "Mbilini's Raiders", ZULU,
        "Some 800 men gathered on the Tafelberg by Mbilini, the Swazi exile, and the local chief Manyonyoba, who "
        "crossed the river in the morning mist and rushed the laager.",
        general(Z, "Mbilini waMswati", 8),
        [bde(Z, "Mbilini's Men", None, 8, regiment("Mbilini's men", 2, armed=1)),
         bde(Z, "Manyonyoba's Men", "Manyonyoba kaMaqondo", 8,
             [u(Z.warband, "Manyonyoba's men", "small-warband", FIREARMS)])],
        notes=["500 to 800 warriors: about a unit to each 300 here."],
        base=OURS)
    return battle(
        "intombe", "Intombe", "12 March 1879",
        "A company of the 80th guarding a wagon convoy bound for Lüneburg was strung across the flooded Ntombe "
        "river when Mbilini's Zulus came out of the mist at dawn. They overran the laager on the north bank "
        "before most of the men were out of their tents, and Moriarty died with them; on the south bank Sergeant "
        "Booth rallied the survivors and brought them home.",
        None, "Battle of Intombe", [british, zulus],
        {BRITISH: "David Moriarty", ZULU: "Mbilini waMswati"},
        art("/art/ntombe-960.jpg", "The Disaster on the Intombe River", "The Illustrated London News", "1879",
            "https://commons.wikimedia.org/wiki/File:Ntombe.jpg"))


def zungeni_mountain():
    british = force(
        "zungeni-mountain-british", B, "Marshall's and Buller's Horse", BRITISH,
        "The mounted men of Chelmsford's second invasion: Buller's colonial horse, and Marshall's regular cavalry "
        "with Shepstone's Native Horse, scouting ahead of the advance on oNdini.",
        general(B, "Major-General Frederick Marshall", 8),
        [bde(B, "Buller's Horse", None, BULLER, [
            u(B.horse, "Baker's Horse"),
            u(B.horse, "Frontier Light Horse"),
            u(B.horse, "Natal Light Horse"),
        ]),
         bde(B, "Marshall's Brigade", "Colonel Drury Drury-Lowe", 8, [
             u(B.nnh, "Shepstone's Native Horse"),
         ])],
        notes=["Seven men of Bettington's Horse rode with Marshall: too few for a unit."],
        base=OURS,
        missing=[("17th Lancers (two squadrons)", NO_CAVALRY),
                 ("1st King's Dragoon Guards (a squadron)", NO_CAVALRY)])
    zulus = force(
        "zungeni-mountain-zulu", Z, "The eZulaneni Warriors", ZULU,
        "Some 300 warriors in the homesteads at eZulaneni under Zungeni mountain, who fired on the horsemen from "
        "the long grass and the slopes.",
        general(Z, None, 8),
        [bde(Z, "The Homesteads", None, 8, [
            u(Z.warband, "Warriors among the homesteads", "small-warband", FIREARMS),
            u(Z.warband, "Warriors on the slopes", "small-warband", FIREARMS),
        ])],
        notes=["Wikipedia names no commander and no regiment.", HOMESTEAD],
        base=OURS)
    return battle(
        "zungeni-mountain", "Zungeni Mountain", "5 June 1879",
        "As Chelmsford's second invasion crept towards oNdini, Buller's irregulars found some 300 Zulus in the "
        "homesteads at eZulaneni, burned them and fell back under fire. Marshall's lancers, new to the war, "
        "charged into the broken ground below the mountain and were driven off by the Zulus' fire; Lieutenant "
        "Frith of the 17th Lancers was shot dead, and the British withdrew.",
        None, "Zungeni Mountain skirmish", [british, zulus],
        {BRITISH: "Frederick Marshall", ZULU: None},
        ART.get("zungeni-mountain"))


def ulundi():
    british = force(
        "ulundi-british", B, "Chelmsford's Square", BRITISH,
        "The 2nd Division and Wood's Flying Column, formed in one great hollow square on the plain before oNdini: "
        "six battalions of foot, guns and Gatlings at the corners, the Natal Native Contingent and the sappers "
        "inside, and Buller's horse out in front.",
        general(B, "Lord Chelmsford", 8),
        [bde(B, "The Flying Column", None, WOOD, [
            u(B.line, "80th Foot (front face)"),
            u(B.line, "90th Light Infantry (left face)"),
            u(B.line, "1st Battalion, 13th Light Infantry (right face)"),
        ]),
         bde(B, "1st Brigade, 2nd Division", "Colonel Richard Glyn", 8, [
             u(B.line, "58th Foot (right face)"),
             u(B.line, "2nd Battalion, 21st Royal Scots Fusiliers (rear face)", "small-line"),
         ]),
         bde(B, "2nd Brigade, 2nd Division", "Colonel William Collingwood", 8, [
             u(B.line, "94th Foot (left face)"),
             u(B.line, "94th Foot (rear face)", "small-line"),
             u(B.engineers, "No. 5 Company, Royal Engineers"),
             u(B.nnc, "2nd Battalion, Natal Native Contingent"),
         ]),
         bde(B, "The Guns", None, 8, [
             u(B.gatling, "Gatlings (front face)"),
             u(B.nine, "9-pounders (front face)"),
             u(B.seven, "7-pounders (front face)"),
             u(B.seven, "7-pounders (left face)"),
             u(B.seven, "7-pounders (right face)"),
             u(B.nine, "9-pounders (right face)"),
         ]),
         bde(B, "Buller's Horse", None, BULLER, [
             u(B.horse, "Frontier Light Horse"),
             u(B.horse, "Baker's Horse"),
             u(B.horse, "Transvaal Rangers"),
             u(B.nnh, "Natal Native Horse"),
         ])],
        notes=["The square held some 5,300 men: one unit to each battalion's companies in a face here, those of "
               "two companies Small, and one to each section of two guns or Gatlings.",
               "The 1/24th stayed behind to guard the camp.",
               "Marshall's lancers and dragoons waited inside the square and charged the Zulus when they broke."],
        base=OURS,
        missing=[("17th Lancers", NO_CAVALRY), ("1st King's Dragoon Guards", NO_CAVALRY)])
    zulus = force(
        "ulundi-zulu", Z, "The Army of oNdini", ZULU,
        "Cetshwayo's army, gathered for a last battle by the royal homesteads, which came at the square from "
        "three sides in a great horseshoe, with a reserve behind.",
        general(Z, "Ziwedu kaMpande", 8),
        [bde(Z, "The Left Horn", None, 8, regiment("Left horn regiment", 3, armed=1)),
         bde(Z, "The Chest", None, 8, [*regiment("iNgobamakhosi", 2, armed=1),
                                       *regiment("Chest regiment", 2, armed=1)]),
         bde(Z, "The Right Horn", None, 8, regiment("Right horn regiment", 3, armed=1)),
         bde(Z, "The Reserve", None, 8, regiment("Reserve regiment", 3, armed=1))],
        notes=["12,000 to 15,000 warriors: a unit to each thousand or so here.",
               "Wikipedia names only the iNgobamakhosi, who rose first in front of the Frontier Light Horse: the "
               "other regiments are unnamed."],
        base=OURS)
    return battle(
        "ulundi", "Ulundi", "4 July 1879",
        "Chelmsford's second invasion marched on Cetshwayo's royal homestead at oNdini and formed one great "
        "square on the open plain. Buller's horse drew the Zulu army on, and for half an hour its regiments "
        "charged the square from every side and were cut down by volleys, Gatlings and canister, none of them "
        "getting closer than thirty yards. When they wavered, the 17th Lancers and the cavalry rode out and "
        "pursued them across the plain, and the royal homesteads were burned. The war was over.",
        None, "Battle of Ulundi", [british, zulus],
        {BRITISH: "Lord Chelmsford", ZULU: "Ziwedu kaMpande"},
        art("/art/adolphe-yvon-1817-1893-the-battle-of-ulundi-zulu-war-4-july-1879-nam-1965-09-46-national-army-"
            "museum-960.jpg", "The Battle of Ulundi", "Adolphe Yvon", "1880",
            "https://commons.wikimedia.org/wiki/File:Adolphe_Yvon_(1817-1893)_-_The_Battle_of_Ulundi,_Zulu_War,"
            "_4_July_1879_-_NAM._1965-09-46_-_National_Army_Museum.jpg", crop=[6, 0, 6, 0]))


# Paintings for the battles that had none, copied into public/art by npm run localise:images. The two Illustrated
# London News pages are cut to the engraving of the column, as the page holds other pictures and text
ART = {
    "sihayos-kraal": art(
        "/art/the-zulu-war-departure-of-the-17th-lancers-c-colonel-glyn-s-force-c-960.jpg",
        "Colonel Glyn's Force Crossing the Buffalo River Valley, near Rorke's Drift, 9 January 1879",
        "after Major Francis White, 24th Regiment", "1879",
        "https://commons.wikimedia.org/wiki/File:The_Zulu_War;_Departure_of_the_17th_Lancers,_%26c.,_Colonel_Glyn%27s_Force,_%26c.jpg",
        crop=[12.8, 52.6, 18.3, 20.2]),
    "zungwini-mountain": art(
        "/art/the-zulu-war-camp-of-the-13th-and-90th-regiments-at-eland-s-neck-c-960.jpg",
        "The Camp of the 13th and 90th Regiments at Eland's Neck, on the Transvaal Border of Zululand",
        "The Illustrated London News", "1879",
        "https://commons.wikimedia.org/wiki/File:The_Zulu_War;_Camp_of_the_13th_and_90th_Regiments_at_Eland%27s_Neck,_%26c.jpg",
        crop=[14, 61, 13.5, 11.8]),
    "zungeni-mountain": art(
        "/art/death-of-lt-frith-at-zungeni-mountain-the-illustrated-london-news-1879-960.jpg",
        "The Death of Lieutenant Frith at Zungeni Mountain", "Johann Nepomuk Schönberg", "1879",
        "https://commons.wikimedia.org/wiki/File:Death_of_Lt_Frith_at_Zungeni_Mountain_(The_Illustrated_London_News,_1879).jpeg",
        focus="50% 30%"),
}

if __name__ == "__main__":
    for b in (sihayos_kraal(), zungwini_mountain(), nyezane(), isandlwana(), rorkes_drift(), eshowe(), intombe(),
              hlobane(), khambula(), gingindlovu(), zungeni_mountain(), ulundi()):
        write(b)
