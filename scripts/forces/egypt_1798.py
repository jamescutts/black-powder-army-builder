"""
Writes the forces of Napoleon's campaign in Egypt and Syria (src/data/battles/{pyramids,mount-tabor,abukir-1799,
canopus}.json) from the orders of battle in Blood in the Sands' scenarios (pp. 94-118), built from that book's
army lists.

    python3 scripts/forces/egypt_1798.py && npm run check:forces

The scenarios give each brigade's units and its commander's Staff Rating, so the ratings are the book's, not ours.
Summaries are our own words. The lists are community lists, so these forces only show when community lists do.
"""

import json
from pathlib import Path

import commanders

OUT = Path(__file__).resolve().parents[2] / "src" / "data" / "battles"
BOOK = "Tim Richardson, Blood in the Sands: Napoleon's Campaign in Egypt (unofficial Black Powder supplement)"
RATINGS = "Staff Ratings are the scenario's."


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name=None, *options):
    return [u(unit, f"{name} ({i + 1})" if name and n > 1 else name, *options) for i in range(n)]


def reg(name, units, *options):
    d = {"name": name, "units": units}
    if options:
        d["options"] = list(options)
    return d


def bde(kind, name, commander=None, rating=None, units=None, regiments=None):
    d = {"type": kind, "name": name}
    if commander or rating:
        c = {}
        if commander:
            c["name"] = commander
        if rating:
            c["variant"] = rating if isinstance(rating, str) else f"Staff rating {rating}"
        d["commander"] = c
    if units:
        d["units"] = units
    if regiments:
        d["regiments"] = regiments
    return d


def cmd(unit, name=None, rating=None):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if rating:
        d["variant"] = f"Staff rating {rating}"
    return d


def force(fid, nation, name, side, summary, command, brigades, formation=None, notes=(), missing=()):
    d = {"id": fid, "nationId": nation, "name": name}
    if formation:
        d["formation"] = formation
    d["side"] = side
    d["summary"] = summary
    d["notes"] = [*notes, RATINGS]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def art(src, title, artist, date, page, **kw):
    return {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}


def write(battle):
    commanders.apply(battle)
    path = OUT / f"{battle['id']}.json"
    path.write_text(json.dumps(battle, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(OUT.parents[2])}")


# ─── The French (Army of the Orient) ───────────────────────────────────────────────────────────

F = "army-of-the-orient"
LIGNE, LEGERE, MALTESE = "bsf-ligne", "bsf-legere", "bsf-maltese"
FOOT, HORSE = "bsf-foot-arty", "bsf-horse-arty"
INF, LCAV, MCAV = "bsf-infantry-brigade", "bsf-light-cavalry-brigade", "bsf-medium-cavalry-brigade"
LARGE_FRENCH = (
    "The scenario fields each demi-brigade as one Large unit; the French list has no Large upgrade, so each is a "
    "standard battalion here."
)


def demi(number, kind="ligne", *options, battalions=1):
    unit = LEGERE if kind == "legere" else LIGNE
    name = f"{number} Demi-Brigade {'Légère' if kind == 'legere' else 'de Ligne'}"
    if battalions == 1:
        return reg(name, [u(unit, name, *options)])
    return reg(name, [u(unit, f"{['I', 'II', 'III'][i]}/{number} {'Légère' if kind == 'legere' else 'de Ligne'}", *options)
                      for i in range(battalions)])


# ─── 1. The Pyramids, 21 July 1798 ───────────────────────────────────────────────────────────

def pyramids():
    m = "army-of-the-beys"
    french = [
        force("pyramids-desaix", F, "Desaix's Division", "French",
              "The advanced guard on the right of the French line, formed in a great square that the Mameluke charges "
              "broke upon; Bonaparte rode inside it.",
              [cmd("bsf-cmd-desaix")],
              [bde(INF, "Belliard's and Friant's Brigade", "Général de brigade Augustin Belliard", 8,
                   units=[u(FOOT, "Divisional artillery")],
                   regiments=[demi("21e", "legere"), demi("61e"), demi("88e")])],
              formation="Advanced Guard",
              notes=[LARGE_FRENCH,
                     "Bonaparte, the army's commander, rode in Desaix's square: open the force with Napoleon Bonaparte "
                     "in command instead to field him."]),
        force("pyramids-reynier", F, "Reynier's Division", "French",
              "Formed square beside Desaix's and took the weight of Murad Bey's first great charge, its volleys and "
              "guns emptying the saddles of the Mamelukes who rode round it.",
              [cmd("bsf-div-cmd", "Général de division Jean Reynier", 8)],
              [bde(INF, "Damas's and Verdier's Brigade", "Général de brigade François Damas", 8,
                   units=[u(FOOT, "Divisional artillery")],
                   regiments=[demi("9e"), demi("85e"), reg("Maltese Legion", [u(MALTESE, "Maltese Legion")])])],
              formation="Right",
              notes=[LARGE_FRENCH]),
        force("pyramids-kleber", F, "Kléber's Division", "French",
              "In the centre of the advance; its squares beat off the Mamelukes and then turned on the entrenched "
              "camp at Embabeh.",
              [cmd("bsf-cmd-kleber")],
              [bde(INF, "Lannes's and Lanusse's Brigade", "Général de brigade Jean Lannes", 9,
                   units=[u(FOOT, "Divisional artillery")],
                   regiments=[demi("2e", "legere"), demi("25e"), demi("75e")])],
              formation="Centre",
              notes=[LARGE_FRENCH,
                     "Kléber was still recovering from his wound at Alexandria, and General Dugua led his division on "
                     "the day; the scenario gives it to Kléber."]),
        force("pyramids-menou", F, "Menou's Division", "French",
              "On the left by the Nile, it stormed the earthworks of Embabeh with Bon's division and drove the "
              "garrison into the river.",
              [cmd("bsf-div-cmd", "Général de division Jacques-François Menou", 8)],
              [bde(INF, "Vial's and Mireur's Brigade", "Général de brigade Honoré Vial", 7,
                   regiments=[demi("22e", "legere"), demi("13e"), demi("69e")])],
              formation="Left",
              notes=[LARGE_FRENCH,
                     "Menou had also been wounded at Alexandria, and Vial led his division; the scenario gives it to Menou."]),
        force("pyramids-bon", F, "Bon's Division", "French",
              "The reserve, which with Menou's division assaulted the fortified village of Embabeh, its columns "
              "carrying the trenches with the bayonet.",
              [cmd("bsf-div-cmd", "Général de division Louis André Bon", 8)],
              [bde(INF, "Rampon's and Murat's Brigade", "Général de brigade Antoine-Guillaume Rampon", 8,
                   units=[u(FOOT, "Divisional artillery")],
                   regiments=[demi("4e", "legere"), demi("18e"), demi("32e")])],
              formation="Reserve",
              notes=[LARGE_FRENCH, "The scenario has the 4e Légère as a standard unit, the others Large."]),
        force("pyramids-dumas", F, "The Cavalry Reserve", "French",
              "Bonaparte's few horsemen, kept within the squares' shelter until the Mamelukes were broken, then sent "
              "after them.",
              [cmd("bsf-cmd-dumas")],
              [bde(LCAV, "Leclerc's Brigade", "Général de brigade Charles Leclerc", 7,
                   units=[u("bsf-hussar", "7e Hussards"), u("bsf-chasseur", "22e Chasseurs à Cheval"),
                          u(HORSE, "Horse artillery")]),
               bde(MCAV, "Zajączek's Brigade", "Général de brigade Józef Zajączek", 7,
                   units=[u("bsf-dragoon", "3e Dragons"), u("bsf-dragoon", "14e Dragons"), u("bsf-dragoon", "15e Dragons"),
                          u("bsf-dragoon", "18e Dragons"), u("bsf-dragoon", "20e Dragons")])],
              formation="General Dumas",
              notes=["The 7e Hussards and 18e Dragons are Large in the scenario; the French list's cavalry have no Large "
                     "upgrade, so they're standard here.",
                     "Zajączek's five dragoon regiments are more than the Medium Cavalry Brigade's two, and the cavalry "
                     "brigades come without the three infantry brigades the list asks for; these show as historical departures."]),
    ]
    mamelukes = [
        force("pyramids-murad", m, "Murad Bey's Horse", "Mameluke",
              "The Mameluke cavalry, the finest horsemen of the East, who charged the French squares again and again "
              "and were shot down in heaps before Murad led the survivors away south.",
              [cmd("bsm-cmd-murad")],
              [bde("bsm-light-cavalry-brigade", "Ibrahim Bey's Mamelukes", "Ibrahim Bey", "Staff rating 8 (max 1 in the army)",
                   units=[*many(2, "bsm-mameluke", "Mamelukes"), u("bsm-light-guns", "Horse battery")]),
               bde("bsm-medium-cavalry-brigade", "Ibrahim Bey's Bodyguard", "Ibrahim Bey's household", 6,
                   units=many(2, "bsm-armoured-mameluke", "Armoured Mamelukes")),
               bde("bsm-light-cavalry-brigade", "Ayyub Bey's Mamelukes", "Ayyub Bey", 7,
                   units=[*many(6, "bsm-mameluke", "Mamelukes"), u("bsm-light-guns", "Horse battery")]),
               bde("bsm-light-cavalry-brigade", "Ismail Bey's Mamelukes", "Ismail Bey", 7,
                   units=[*many(6, "bsm-mameluke", "Mamelukes"), u("bsm-light-guns", "Horse battery")]),
               bde("bsm-light-cavalry-brigade", "Daib Bey's Arabs", "Daib Bey", 7,
                   units=[*many(4, "bsm-azab-horse", "Arab cavalry"), *many(4, "bsm-azab-horse", "Arab camelry", "camels")])],
              notes=["Ibrahim Bey's bodyguard of Armoured Mamelukes is a brigade of its own here, as the Light Cavalry "
                     "Brigade can't take them; it fought with his Mamelukes.",
                     "Daib Bey's eight Arab units are more than the Light Cavalry Brigade's four Azabs, and the army has "
                     "more cavalry brigades than the list's four; these show as historical departures.",
                     "In the scenario, Daib Bey's brigade can't make the Great Charge, and its Arabs may charge formed "
                     "enemy."]),
        force("pyramids-embabeh", m, "The Camp at Embabeh", "Mameluke",
              "The entrenched village on the Nile, held by Cairo's janissaries and thousands of fellaheen behind its "
              "earthworks and heavy guns, which fell to Bon's and Menou's assault.",
              [cmd("bsm-div-cmd", "Mohammed Bey", 7)],
              [bde("bsm-janissary-brigade", "Cairo Janissaries", "Mohammed Bey", 7,
                   regiments=[reg("Orta of Cairo Janissaries", many(2, "bsm-cairo-janissary", "Cairo Janissaries"))]),
               bde("bsm-fellaheen-brigade", "Fellaheen", rating=6, units=many(4, "bsm-fellaheen", "Fellaheen")),
               bde("bsm-artillery-brigade", "The Embabeh Batteries", rating=6,
                   units=[*many(2, "bsm-field-full", "Positional battery"), u("bsm-field-full", "Field battery")])],
              notes=["The scenario's two Large Positional batteries are Full Field batteries here, the Beys' list having "
                     "no positional guns; with the Large Field battery that's three, one more than the brigade's two.",
                     "The fellaheen and guns had no commanders of their own named; Mohammed Bey commanded the camp.",
                     "The brigade must deploy in the camp.",
                     "Murad's Mamelukes fought outside the camp, so it has none of the half of the army the Beys' list "
                     "asks to be Mamelukes; this shows as a historical departure."]),
    ]
    return {
        "id": "pyramids",
        "name": "The Pyramids",
        "date": "21 July 1798",
        "campaign": "egypt-1798",
        "art": art("https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0b/Battle_of_the_Pyramids_%28by_Louis-Fran%C3%A7ois_Lejeune%29.jpg/960px-Battle_of_the_Pyramids_%28by_Louis-Fran%C3%A7ois_Lejeune%29.jpg",
                   "The Battle of the Pyramids", "Louis-François Lejeune", "1808",
                   "https://commons.wikimedia.org/wiki/File:Battle_of_the_Pyramids_(by_Louis-Fran%C3%A7ois_Lejeune).jpg"),
        "sides": {"French": {"commander": "Napoleon Bonaparte"}, "Mameluke": {"commander": "Murad Bey"}},
        "summary": "Bonaparte's divisions advanced on Murad Bey's army near Embabeh, on the Nile across from Cairo, each "
                   "formed in a great square. The Mameluke horse charged them again and again and were shot down, and "
                   "Bon's and Menou's divisions stormed the entrenched camp, driving its defenders into the river. "
                   "Murad withdrew into Upper Egypt, and Cairo opened its gates.",
        "sources": [
            {"label": f"{BOOK}, Scenario 1: The Battle of the Pyramids"},
            {"label": "Battle of the Pyramids (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Pyramids"},
        ],
        "forces": french + mamelukes,
    }


# ─── 2. Mount Tabor, 16 April 1799 ─────────────────────────────────────────────────────────────

def mount_tabor():
    o = "army-of-the-sublime-porte"
    french = [
        force("mount-tabor-kleber", F, "Kléber's Division", "French",
              "Sent from the siege of Acre to meet the army coming from Damascus, Kléber's few thousand were caught on "
              "the plain below Mount Tabor and formed two squares, holding off a host of horsemen from dawn to the "
              "afternoon.",
              [cmd("bsf-cmd-kleber")],
              [bde(INF, "Lannes's Brigade", "Général de brigade Jean Lannes", 8,
                   regiments=[demi("2e", "legere", battalions=3), demi("25e", battalions=3)]),
               bde(INF, "Lanusse's Brigade", "Général de brigade François Lanusse", 8,
                   regiments=[demi("75e", battalions=3)])],
              notes=["The scenario gives Kléber two brigade commanders over his three demi-brigades; they're split "
                     "between them here."]),
        force("mount-tabor-bonaparte", F, "Bonaparte's Relief Force", "French",
              "Bonaparte marched to the sound of Kléber's guns with Bon's division and Murat's horse, and their fire "
              "from the flank and rear broke the Ottoman army, which fled for the Jordan.",
              [cmd("bsf-cmd-napoleon")],
              [bde(INF, "Bon's Division", "Général de division Louis André Bon", 8,
                   units=many(2, FOOT, "Divisional artillery"),
                   regiments=[demi("4e", "legere", battalions=3), demi("18e", battalions=3), demi("32e", battalions=3)]),
               bde(MCAV, "Murat's Brigade", "Général de brigade Joachim Murat", 8,
                   units=[u("bsf-dragoon", "3e Dragons"), u("bsf-dragoon", "14e Dragons", "small"),
                          u(HORSE, "Horse artillery")]),
               bde(LCAV, "22e Chasseurs à Cheval", "Général de brigade Joachim Murat", 8,
                   units=[u("bsf-chasseur", "22e Chasseurs à Cheval")])],
              notes=["Murat's chasseurs are a Light Cavalry Brigade of their own, as the Medium brigade can't take them; "
                     "the scenario has them Small, which the Light brigade can't do, so they're standard here.",
                     "Bon's two batteries are one more than an infantry brigade takes, and the cavalry come without the "
                     "three infantry brigades the list asks for; these show as historical departures.",
                     "In the scenario, the relief force arrives once five counters have been rolled from turn 5, and "
                     "Bonaparte takes command when he does."]),
    ]
    ottomans = [
        force("mount-tabor-cavalry", o, "The Damascus Cavalry", "Ottoman",
              "The horsemen of the Pasha of Damascus, Mamelukes, Sipahi, Deli, Arabs and Turcomans, who swirled round "
              "Kléber's squares all morning without breaking them.",
              [cmd("bso-div-cmd", "Abdullah Pasha al-Azm", 7)],
              [bde("bso-deli-brigade", "Kazim Bey's Mamelukes", "Kazim Bey", 7,
                   units=[*many(2, "bso-mameluke", "Mamelukes"), *many(2, "bso-armoured-mameluke", "Armoured Mamelukes")]),
               bde("bso-sipahi-brigade", "Haşmet Bey's Sipahi", "Haşmet Bey", 7,
                   regiments=[reg("Sipahi", many(2, "bso-sipahi", "Sipahi")), reg("Sipahi", many(2, "bso-sipahi", "Sipahi")),
                              reg("Istanbul Sipahi", many(2, "bso-istanbul-sipahi", "Istanbul Sipahi", "large"))]),
               bde("bso-deli-brigade", "Haşmet Bey's Arabs", "Haşmet Bey", 7, units=many(2, "bso-arab-horse", "Arab cavalry")),
               bde("bso-deli-brigade", "Ahmet Bey's Deli", "Ahmet Bey", 7,
                   units=[*many(4, "bso-deli", "Deli"), *many(2, "bso-arab-horse", "Arab cavalry")]),
               bde("bso-deli-brigade", "Oglan Bey's Deli", "Oglan Bey", 7,
                   units=[*many(2, "bso-deli", "Deli"), *many(2, "bso-yorouk", "Yorouks")]),
               bde("bso-artillery-brigade", "Horse Artillery", rating=6,
                   units=many(2, "bso-div-light-guns", "Horse battery"))],
              notes=["Haşmet Bey's Arabs and the horse batteries of his and Oglan Bey's brigades are in brigades of their "
                     "own here, as the Sipahi and Deli brigades can't take them.",
                     "Ahmet Bey's and Oglan Bey's brigades are all Freshly Raised in the scenario; the Deli brigade has no "
                     "such downgrade, so apply it yourself.",
                     "Every commander is Staff Rating 7 in the scenario, so By the Sultan's Command's half at 6 is broken, "
                     "and the artillery has no three other brigades of its own force behind it; these show as historical departures.",
                     "The cavalry fought apart from the infantry, so it lacks the Janissary or Nizâm-ı Cedîd brigade the "
                     "list requires; this shows as a historical departure."]),
        force("mount-tabor-camp", o, "The Ottoman Camp", "Ottoman",
              "The infantry and guns holding the Ottoman camp, which Bonaparte's arrival left open to the French; it "
              "was taken and burned.",
              [cmd("bso-div-cmd", "Ozan Bey", 7)],
              [bde("bso-janissary-brigade", "Ozan Bey's Janissaries", "Ozan Bey", 7,
                   units=[u("bso-kazan", "Kazan"), *many(2, "bso-bashi-bazouk-jan", "Albanians")],
                   regiments=[reg("Orta of Djemaats", many(2, "bso-djemaat", "Djemaats")),
                              reg("Orta of Djemaats", many(2, "bso-djemaat", "Djemaats")),
                              reg("Orta of Coroudjis", many(2, "bso-coroudjis", "Coroudjis"))]),
               bde("bso-artillery-brigade", "Ozan Bey's Guns", rating=6, units=many(2, "bso-field-full", "Foot battery")),
               bde("bso-nizam-brigade", "Yusuf Bey's Nizâm-ı Cedîd", "Yusuf Bey", 7,
                   regiments=[reg("Orta of Nizâm-ı Cedîd", many(2, "bso-nizam", "Nizâm-ı Cedîd")),
                              reg("Orta of Nizâm-ı Cedîd", many(2, "bso-nizam", "Nizâm-ı Cedîd"))]),
               bde("bso-sekban-brigade", "Yusuf Bey's Albanians", "Yusuf Bey", 7, units=[u("bso-bashi-bazouk", "Albanians")]),
               bde("bso-militia-brigade", "Özcan Bey's Fellaheen", "Özcan Bey", 6,
                   units=many(8, "bso-fellaheen", "Fellaheen"))],
              notes=["Ozan Bey's brigade has Djemaat and Coroudjis ortas together, where the list takes one kind, and its "
                     "two Large foot batteries are Full Field batteries in an artillery brigade of their own; it must "
                     "deploy in the camp.",
                     "The Ottoman cavalry fought apart from this force, so it lacks the Sipahi and Deli brigades the list requires; this shows as a historical departure.",
                     "Yusuf Bey's Albanians are in a Sekban brigade of their own, as the Nizâm-ı Cedîd brigade can't take them.",
                     "Özcan Bey's eight Fellaheen are two more than the Militia brigade's six; the scenario rates him 7, "
                     "but a Militia brigade's commander is always 6.",
                     "Every commander is Staff Rating 7 in the scenario, so By the Sultan's Command's half at 6 is broken; "
                     "these show as historical departures."]),
    ]
    return {
        "id": "mount-tabor",
        "name": "Mount Tabor",
        "date": "16 April 1799",
        "campaign": "egypt-1798",
        "art": art("https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7b/La_Bataille_du_mont_Tabor%2C_en_Syrie%2C_le_27_germinal_an_VI_by_Louis_Fran%C3%A7ois_Lejeune_Salon_de_1804.jpg/960px-La_Bataille_du_mont_Tabor%2C_en_Syrie%2C_le_27_germinal_an_VI_by_Louis_Fran%C3%A7ois_Lejeune_Salon_de_1804.jpg",
                   "The Battle of Mount Tabor", "Louis-François Lejeune", "1804",
                   "https://commons.wikimedia.org/wiki/File:La_Bataille_du_mont_Tabor,_en_Syrie,_le_27_germinal_an_VI_by_Louis_Fran%C3%A7ois_Lejeune_Salon_de_1804.jpg"),
        "sides": {"French": {"commander": "Napoleon Bonaparte"}, "Ottoman": {"commander": "Abdullah Pasha al-Azm"}},
        "summary": "While Bonaparte besieged Acre, the Pasha of Damascus sent an army to relieve it. Kléber, marching to "
                   "meet it with a single division, was caught on the plain below Mount Tabor and held out in squares "
                   "for hours against its cavalry, until Bonaparte came up with Bon's division and Murat's horse. "
                   "Taken in flank and rear, the Ottomans fled for the Jordan and lost their camp.",
        "sources": [
            {"label": f"{BOOK}, Scenario 3: The Battle of Mount Tabor"},
            {"label": "Battle of Mount Tabor (1799) (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Battle_of_Mount_Tabor_(1799)"},
        ],
        "forces": french + ottomans,
    }


# ─── The Nile, 1-3 August 1798: a sea battle, linked to on Fleet Ledger ──────────────────────────────

FLEET_LEDGER_NILE = "https://fleet-ledger.shakosandsprues.com/wars/french-revolutionary-wars/battles/nile"


def nile():
    return {
        "id": "nile",
        "name": "The Nile",
        "date": "1–3 August 1798",
        "campaign": "egypt-1798",
        "art": art("https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0a/The_Battle_of_the_Nile.jpg/960px-The_Battle_of_the_Nile.jpg",
                   "The Destruction of L'Orient at the Battle of the Nile", "George Arnald", "c. 1825",
                   "https://commons.wikimedia.org/wiki/File:The_Battle_of_the_Nile.jpg"),
        "summary": "Nelson found Brueys's fleet anchored in line in Aboukir Bay late in the day. His leading ships "
                   "rounded the head of the French line and engaged it from the shoreward side while the rest came "
                   "down on it from the sea, and through the night the French ships were taken one by one; Brueys's "
                   "flagship L'Orient blew up. Two ships of the line escaped, and Bonaparte's army was cut off in Egypt.",
        "sources": [
            {"label": f"{BOOK}, Scenario 2: The Battle of the Nile"},
            {"label": "The Battle of the Nile (Fleet Ledger)", "url": FLEET_LEDGER_NILE},
        ],
        "fleet": {"url": FLEET_LEDGER_NILE},
        "forces": [],
    }


# ─── 3. Abukir, 25 July 1799 ─────────────────────────────────────────────────────────────────

def abukir():
    o = "army-of-the-sublime-porte"
    grenadiers = ("Combined Grenadiers", "Formed on the table from the battalions' grenadier companies, not bought from the list")
    french = [
        force("abukir-1799-infantry", F, "Lannes, Lanusse and Destaing", "French",
              "The infantry that stormed the Ottoman lines on the Abukir peninsula: Destaing's vanguard and Lannes's "
              "and Lanusse's brigades carried the first line, then the redoubts behind it.",
              [cmd("bsf-cmd-napoleon")],
              [bde(INF, "Lannes's Brigade", "Jean Lannes", 8, units=[u(FOOT, "Artillery reserve")],
                   regiments=[reg("Line Infantry", many(2, LIGNE, "Ligne")), reg("Line Infantry", many(2, LIGNE, "Ligne")),
                              reg("Light Infantry", many(2, LEGERE, "Légère"))]),
               bde(INF, "Lanusse's Brigade", "François Lanusse", 8, units=[u(FOOT, "Artillery reserve")],
                   regiments=[reg("Line Infantry", many(2, LIGNE, "Ligne")), reg("Line Infantry", many(2, LIGNE, "Ligne")),
                              reg("Light Infantry", many(2, LEGERE, "Légère"))]),
               bde(INF, "Destaing's Vanguard", "Jacques Zacharie Destaing", 7,
                   regiments=[reg("Light Infantry", many(2, LEGERE, "Légère")), reg("Line Infantry", many(2, LIGNE, "Ligne"))])],
              notes=["The scenario rates Napoleon 10; the list's Napoleon is 9.",
                     "The two batteries of the artillery reserve, under Napoleon's own command in the scenario, are with "
                     "Lannes's and Lanusse's brigades here, as the French list has no artillery of its own.",
                     "The scenario doesn't name the demi-brigades."],
              missing=[grenadiers, grenadiers]),
        force("abukir-1799-murat", F, "Murat's Cavalry", "French",
              "Murat's horsemen charged through the Ottoman line and into the redoubt behind it, where Murat himself "
              "took Mustafa Pasha prisoner.",
              [cmd("bsf-div-cmd", "Joachim Murat", 9)],
              [bde(LCAV, "Murat's Light Cavalry", "Joachim Murat", 9,
                   units=[*many(2, "bsf-chasseur", "Chasseurs à Cheval"), *many(2, "bsf-hussar", "Hussars"),
                          u("bsf-guides", "Guides à Cheval")]),
               bde(MCAV, "Murat's Dragoons", rating=7, units=many(2, "bsf-dragoon", "Dragoons"))],
              notes=["The scenario has one brigade of seven regiments under Murat; it's split here between a Light Cavalry "
                     "Brigade of five, more than its two, and a Medium brigade for the dragoons, whose commander isn't named.",
                     "Two Hussar regiments are more than the army's one, and the cavalry come without three infantry "
                     "brigades in this force; these show as historical departures."]),
    ]
    ottomans = [
        force("abukir-1799-first-line", o, "The First Line", "Ottoman",
              "The entrenchments across the neck of the peninsula, held by Albanians, derbents and fellaheen with "
              "janissaries in the centre, which Lannes and Lanusse broke in the first assault.",
              [cmd("bso-div-cmd", "Hassan Bey", 7)],
              [bde("bso-sekban-brigade", "Patrona Bey's Brigade", "Patrona Bey", 7,
                   units=[*many(2, "bso-bashi-bazouk", "Albanians"), *many(2, "bso-fellaheen", "Fellaheen")]),
               bde("bso-sekban-brigade", "Hassan Bey's Brigade", "Hassan Bey", 7,
                   units=many(4, "bso-derbent", "Derbents"),
                   regiments=[reg("Cairo Janissaries", many(2, "bso-cairo-janissary", "Cairo Janissaries"))]),
               bde("bso-sekban-brigade", "Ahmed Bey's Brigade", "Ahmed Bey", 7,
                   units=[*many(2, "bso-bashi-bazouk", "Albanians"), *many(2, "bso-azab", "Azabs")]),
               bde("bso-artillery-brigade", "First Line Batteries", rating=6, units=many(2, "bso-field-full", "Foot battery")),
               bde("bso-artillery-brigade", "First Line Batteries", rating=6, units=[u("bso-field-full", "Foot battery")])],
              notes=["Mustafa Pasha's army at Abukir had almost no cavalry, so it lacks the Sipahi and Deli brigades the list requires; this shows as a historical departure.",
                     "Its infantry are all Sekban brigades, the army's Janissaries being with the Second Line, so it lacks "
                     "the Janissary or Nizâm-ı Cedîd brigade the list requires; this shows as a historical departure.",
                     "The scenario gives each brigade its own foot battery; the Ottoman list keeps its guns in artillery "
                     "brigades, so they're there, as Full Field batteries.",
                     "Hassan Bey's four Derbents are more than a Sekban brigade's two, it has no Bashi-bazouks, and "
                     "Cairo Janissaries serve in more than one brigade of the army; Ahmed Bey's second pair may be "
                     "Azabs or Derbents, and are Azabs here.",
                     "Every commander is Staff Rating 7 in the scenario, so By the Sultan's Command's half at 6 is broken; "
                     "these show as historical departures."]),
        force("abukir-1799-second-line", o, "The Second Line and the Redoubt", "Ottoman",
              "Mustafa Pasha's second line and the redoubt round his headquarters at Abukir village, stormed in the "
              "afternoon; thousands of its defenders drowned trying to reach the boats.",
              [cmd("bso-cmd-seid-mustafa")],
              [bde("bso-janissary-brigade", "Ibrahim Bey's Janissaries", "Ibrahim Bey", 7,
                   regiments=[reg("Orta of Coroudjis", many(2, "bso-coroudjis", "Coroudjis"))]),
               bde("bso-sekban-brigade", "Ibrahim Bey's Brigade", "Ibrahim Bey", 7,
                   units=many(2, "bso-derbent", "Derbents"),
                   regiments=[reg("Cairo Janissaries", many(2, "bso-cairo-janissary", "Cairo Janissaries"))]),
               bde("bso-sekban-brigade", "Mustafa Pasha's Reserve", "Mustafa Pasha's reserve", 7,
                   units=many(2, "bso-derbent", "Derbents"),
                   regiments=[reg("Cairo Janissaries", many(2, "bso-cairo-janissary", "Cairo Janissaries"))]),
               bde("bso-artillery-brigade", "Second Line Batteries", rating=6, units=many(2, "bso-field-full", "Foot battery")),
               bde("bso-artillery-brigade", "The Redoubt's Battery", rating=6, units=[u("bso-field-full", "Large foot battery")])],
              notes=["Mustafa Pasha's army at Abukir had almost no cavalry, so it lacks the Sipahi and Deli brigades the list requires; this shows as a historical departure.",
                     "The scenario rates Mustafa Pasha 7; the book's named Seid Mustafa Bey is 8.",
                     "Ibrahim Bey's Coroudjis are a Janissary brigade of their own, the Sekban brigade being the only one "
                     "that takes Cairo Janissaries.",
                     "The Sekban brigades have no Bashi-bazouks, Cairo Janissaries serve in more than one brigade, and "
                     "the army has more artillery brigades than one per three; these show as historical departures."]),
    ]
    return {
        "id": "abukir-1799",
        "name": "Abukir",
        "date": "25 July 1799",
        "campaign": "egypt-1798",
        "art": art("https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1e/Antoine-Jean_Gros_-_Bataille_d%27Aboukir%2C_25_juillet_1799_-_Google_Art_Project.jpg/960px-Antoine-Jean_Gros_-_Bataille_d%27Aboukir%2C_25_juillet_1799_-_Google_Art_Project.jpg",
                   "The Battle of Abukir, 25 July 1799", "Antoine-Jean Gros", "1806",
                   "https://commons.wikimedia.org/wiki/File:Antoine-Jean_Gros_-_Bataille_d%27Aboukir,_25_juillet_1799_-_Google_Art_Project.jpg"),
        "sides": {"French": {"commander": "Napoleon Bonaparte"}, "Ottoman": {"commander": "Mustafa Pasha"}},
        "summary": "An Ottoman army landed by the British fleet dug in on the Abukir peninsula. Bonaparte attacked before "
                   "it could be reinforced: Lannes and Lanusse carried the first line, Murat's cavalry rode through to "
                   "the redoubt behind it, and the Turks were driven into the sea. Murat took Mustafa Pasha prisoner, "
                   "and within weeks Bonaparte sailed for France.",
        "sources": [
            {"label": f"{BOOK}, Scenario 4: The Battle of Abukir"},
            {"label": "Battle of Abukir (1799) (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Battle_of_Abukir_(1799)"},
        ],
        "forces": french + ottomans,
    }


# ─── 4. Canopus (Alexandria), 21 March 1801 ──────────────────────────────────────────────────

def canopus():
    b = "abercromby-expedition"
    LINE, HIGH, GUARDS = "bsb-line", "bsb-highlanders", "bsb-foot-guards"
    BINF = "bsb-infantry-brigade"
    french = [
        force("canopus-friant", F, "Friant's Attack", "French",
              "The columns that went in before dawn against the ruins on the British right, where Moore's men held "
              "the old Roman camp, and the light infantry skirmishing ahead of them.",
              [cmd("bsf-div-cmd", "General Louis Friant", 8)],
              [bde(INF, "Rampon's Brigade", "General Antoine-Guillaume Rampon", 8,
                   units=[u(FOOT, "Artillerie à pied")],
                   regiments=[demi("21e", "ligne", "veteran"), demi("61e", "ligne", "veteran"), demi("75e"),
                              demi("18e", "legere", "veteran")]),
               bde(INF, "Destaing's Brigade", "General Jacques Zacharie Destaing", 7,
                   units=[u(FOOT, "Artillerie à pied")],
                   regiments=[demi("9e"), demi("14e"), demi("88e", "ligne", "veteran"), demi("79e")]),
               bde(INF, "Light Infantry", "General Soriet", 7,
                   regiments=[demi("9e", "legere"), demi("21e", "legere")])],
              formation="French left and centre",
              notes=["The 21e, 61e and 88e are Veteran and Large in the scenario; the French list has no Large upgrade, "
                     "so they're standard here.",
                     "Rampon's and Destaing's four demi-brigades each are more than an infantry brigade's three, and the "
                     "light brigade's two Légère more than its one; these show as historical departures.",
                     "The light infantry may begin deployed as skirmishers ahead of the line.",
                     "The scenario's artillery is the player's to distribute; it's with the brigades here."]),
        force("canopus-menou", F, "Menou's Reserve", "French",
              "Lagrange's and Reynier's brigades, sent in after the first attacks had failed; they came on against the "
              "British centre and were beaten off with the rest by mid-morning.",
              [cmd("bsf-div-cmd", "General Jacques-François Menou", 7)],
              [bde(INF, "Lagrange's Brigade", "General Joseph Lagrange", 7,
                   units=[u(FOOT, "Artillerie à pied")],
                   regiments=[demi("4e"), demi("22e"), demi("32e"), demi("61e")]),
               bde(INF, "Reynier's Reserve", "General Jean Reynier", 7,
                   units=[u(FOOT, "Heavy artillery")],
                   regiments=[demi("25e", "ligne", "veteran"), demi("75e"), demi("85e")])],
              notes=["The book lists the 61e in both Rampon's and Lagrange's brigades, and the 75e in both Rampon's and "
                     "Reynier's; they're in both here, as printed.",
                     "The Large heavy battery is a foot battery here, the French list having nothing heavier.",
                     "Lagrange's four demi-brigades are more than an infantry brigade's three; this shows as a historical departure."]),
        force("canopus-cavalry", F, "The French Cavalry", "French",
              "Roize's dragoons charged into the ruins and through Moore's lines in the half-light, and were cut "
              "down or taken there; Roize was killed.",
              [cmd("bsf-div-cmd", "General François Roize", 7)],
              [bde(MCAV, "Roize's Brigade", "General François Roize", 7,
                   units=[u("bsf-dragoon", "3e Dragons"), u("bsf-dragoon", "14e Dragons"), u("bsf-dragoon", "18e Dragons")]),
               bde(LCAV, "Bron's Brigade", "General André Bron", 7,
                   units=[u("bsf-hussar", "7e Hussards"), u("bsf-chasseur", "22e Chasseurs à Cheval"),
                          u(HORSE, "Artillerie à cheval")])],
              notes=["Roize's three dragoon regiments are more than the Medium brigade's two, and the cavalry come without "
                     "three infantry brigades in this force; these show as historical departures.",
                     "The 7e Hussards are Small in the scenario; the Light brigade has no Small downgrade, so they're "
                     "standard here."],
              missing=[("Mameluke Cavalry (Large)", "The French list has no Mamelukes")]),
    ]
    british = [
        force("canopus-moore", b, "Moore's Reserve and the Guards", "British",
              "The British right in the ruins of the Roman camp by the sea, where the 28th turned about to fight front "
              "and rear and the 42nd broke the French cavalry, with the Guards beside them.",
              [cmd("bsb-cmd-abercromby")],
              [bde("bsb-guards-brigade", "Ludlow's Guards Brigade", "Major-General George Ludlow", 8,
                   units=[u(GUARDS, "1st Foot Guards (Coldstream)", "large"), u(GUARDS, "3rd Foot Guards", "large")]),
               bde(BINF, "Moore's Brigade", None, "Sir John Moore (Staff rating 9)",
                   units=[u(LINE, "28th Foot (North Gloucestershire)", "veteran", "large"),
                          u(HIGH, "42nd Foot (Royal Highlanders)", "veteran", "large"),
                          u(LINE, "58th Foot (Rutlandshire)", "veteran"),
                          u(LINE, "23rd Foot (Royal Welch Fusiliers)", "veteran")])],
              notes=["Abercromby was mortally wounded in the ruins; he died a week later.",
                     "Moore's Corsican Rangers are with Stuart's foreign brigade here, as a British infantry brigade "
                     "can't take them.",
                     "The Guards brigade comes without three infantry brigades in this force; this shows as a historical departure."]),
        force("canopus-hutchinson", b, "Hutchinson's and Cradock's Brigades", "British",
              "The British left and centre along the ridge towards the lake, which the French attacks in the centre "
              "never broke.",
              [cmd("bsb-div-cmd", "Major-General Sir John Hutchinson", 8)],
              [bde(BINF, "Hutchinson's Brigade", "Major-General Sir John Hutchinson", 8,
                   units=[u(LINE, "40th Foot (2nd Somersetshire)"), u(LINE, "54th Foot (West Norfolk)"),
                          u(HIGH, "92nd Foot (Gordon Highlanders)", "veteran", "large"), u(LINE, "89th Foot")]),
               bde(BINF, "Cradock's Brigade", "Major-General John Cradock", 7,
                   units=[u(LINE, "13th Foot (1st Somersetshire)"), u(LINE, "17th Foot (Leicestershire)"),
                          u(LINE, "27th Foot (Enniskillen)"), u(LINE, "50th Foot (West Kent)")])],
              notes=["Cradock's four Line regiments are more than a brigade's three; this shows as a historical departure."]),
        force("canopus-reserve", b, "Stuart's and Cavan's Reserve", "British",
              "The foreign corps, the Highland reserve, the light dragoons and the guns behind the British line.",
              [cmd("bsb-div-cmd", "Major-General the Earl of Cavan", 7)],
              [bde("bsb-foreign-brigade", "Stuart's Foreign Brigade", "Brigadier-General Sir John Stuart", 7,
                   units=[u("bsb-swiss", "De Roll's Regiment"), u("bsb-dillon", "Dillon's Regiment"),
                          u("bsb-minorca", "Minorca Regiment"), u("bsb-corsican-rangers", "Corsican Rangers")]),
               bde(BINF, "Cavan's Reserve", "Major-General the Earl of Cavan", 7,
                   units=[u(HIGH, "79th Foot (Cameron Highlanders)", "veteran", "large"),
                          u(LINE, "90th Foot (Perthshire Volunteers)"),
                          u(HIGH, "92nd Foot (Gordon Highlanders)", "veteran", "large")]),
               bde("bsb-light-cavalry-brigade", "Cavan's Cavalry", "Brigadier-General Lord Cavan", 7,
                   units=[u("bsb-light-dragoons", "12th Light Dragoons"), u("bsb-light-dragoons", "26th Light Dragoons"),
                          u("bsb-horse-arty", "Royal Horse Artillery")]),
               bde("bsb-artillery-brigade", "Royal Artillery", rating=7, units=many(2, "bsb-foot-arty", "Royal Artillery"))],
              notes=["The Corsican Rangers fought in Moore's brigade; they're with Stuart's here, as only the foreign "
                     "brigade takes them.",
                     "The book lists the 92nd in both Hutchinson's brigade and the reserve; it's in both here, as printed. "
                     "Two Highland regiments are more than a brigade's one.",
                     "The scenario's artillery is the player's to distribute; it's in an artillery brigade here.",
                     "The foreign, cavalry and artillery brigades come without the British infantry brigades the list "
                     "asks for in this force; these show as historical departures."]),
    ]
    return {
        "id": "canopus",
        "name": "Canopus",
        "date": "21 March 1801",
        "campaign": "egypt-1798",
        "art": art("https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9f/Philip_James_de_Loutherbourg_-_The_Battle_of_Alexandria%2C_21_March_1801_-_Google_Art_Project.jpg/960px-Philip_James_de_Loutherbourg_-_The_Battle_of_Alexandria%2C_21_March_1801_-_Google_Art_Project.jpg",
                   "The Battle of Alexandria, 21 March 1801", "Philip James de Loutherbourg", "1802",
                   "https://commons.wikimedia.org/wiki/File:Philip_James_de_Loutherbourg_-_The_Battle_of_Alexandria,_21_March_1801_-_Google_Art_Project.jpg"),
        "sides": {"French": {"commander": "Jacques-François Menou"}, "British": {"commander": "Sir Ralph Abercromby"}},
        "summary": "Also called the Battle of Alexandria. Abercromby's army, landed at Abukir Bay, lay across the isthmus "
                   "east of Alexandria with its right in the ruins of the Roman camp by the sea. Menou attacked it "
                   "before dawn; his columns and cavalry broke into the ruins but were beaten off by Moore's men and the "
                   "Guards, and by mid-morning the French had fallen back. Abercromby was mortally wounded, and the "
                   "French in Egypt surrendered that summer.",
        "sources": [
            {"label": f"{BOOK}, Scenario 5: The Battle of Canopus"},
            {"label": "Battle of Alexandria (1801) (Wikipedia)", "url": "https://en.wikipedia.org/wiki/Battle_of_Alexandria_(1801)"},
        ],
        "forces": french + british,
    }


if __name__ == "__main__":
    for battle in (pyramids(), nile(), mount_tabor(), abukir(), canopus()):
        write(battle)
