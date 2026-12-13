"""
Writes the forces of the Jacobite Rising's battles (src/data/battles/<id>.json) on The Last Argument of Kings'
points-free lists (scripts/lists/last_argument_of_kings.py): the Highland Army of 1745-46 and the British Army in
Europe, which the book uses for the government's army of the '45.

The book's '45 is a campaign, "In My Boots for the Prince" (pp. 70-79), not a set of scenarios. It gives the
government's armies (Cope's at Prestonpans, Cumberland's on the march south) and how to rate the troops of both
sides; the rest comes from Wikipedia: Prestonpans, Clifton Moor, Inverurie, Falkirk Muir and Culloden, from their
articles, the Jacobite Army (1745) article and the Battle of Culloden order of battle.

    python3 scripts/forces/jacobite.py && npm run check:forces

One unit to each battalion or regiment. Summaries are our own words.
"""

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lists"))
from awi_portraits import PUBLIC, fetch, local_name, portrait  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/battles"

# The generals who lead a side, by the names the forces give them: public-domain portraits from Wikimedia Commons
# (their Wikipedia articles' pictures), served from public/portraits at 250px. Charles's is the list's own.
PORTRAIT_FILES = {
    "Charles Edward Stuart": ("Allan Ramsay - Prince Charles Edward Stuart, 1720 - 1788. Eldest Son of Prince James "
                              "Francis Edward Stuart - PG 3762 - National Galleries of Scotland.jpg",
                              "Prince Charles Edward Stuart", "Allan Ramsay", "1745", "50% 22%"),
    "Prince William, Duke of Cumberland": ("William Augustus, Duke of Cumberland by Sir Joshua Reynolds.jpg",
                                           "Prince William, Duke of Cumberland", "Joshua Reynolds", "c. 1759",
                                           "50% 20%"),
    "Lord George Murray": ("Lord George Murray.jpg", "Lord George Murray", "Robert Strange", "c. 1746", "50% 30%"),
    "Lord Lewis Gordon": ("John Alexander (1686-1766) - Lord Lewis Gordon (c.1724–1754), 2nd Duke of Gordon - PG "
                          "3325 - National Galleries of Scotland.jpg", "Lord Lewis Gordon", "John Alexander", "1738",
                          "50% 22%"),
    "Lieutenant-General Henry Hawley": ("Henry Hawley.jpg", "Henry Hawley", "Christian Friedrich Zincke", "1746",
                                        "50% 30%"),
}
PORTRAIT_FILES["Henry Hawley"] = PORTRAIT_FILES["Lieutenant-General Henry Hawley"]
PORTRAITS = {name: portrait(file, title, artist, date, focus)
             for name, (file, title, artist, date, focus) in PORTRAIT_FILES.items()}

BOOK = "Black Powder: The Last Argument of Kings (Warlord Games)"
CAMPAIGN_PAGES = "\"In My Boots for the Prince\": A Campaign of the 1745 Rebellion, pp. 70-79"
CAMPAIGN = "jacobite-rising"
GOVERNMENT, JACOBITE = "Government", "Jacobite"

AVERAGE, POOR, EXCELLENT = "Average Commander (Staff Rating 8)", "Poor Commander (Staff Rating 7)", \
    "Excellent Commander (Staff Rating 9)"
RATED = {9: EXCELLENT, 8: AVERAGE, 7: POOR}
CHARLIE = "Bonnie Prince Charlie (Staff Rating 7)"

NOTES = [
    "The Last Argument of Kings has no scenario for this battle: its '45 is a campaign. The force is built from "
    "Wikipedia's account of the battle, one unit to each battalion or regiment, with the troop types the campaign "
    "gives each side (p. 70-72).",
    "The lists have no Small units to choose: a regiment of a hundred or so men is a unit like the rest here, and "
    "the notes say where one was much smaller.",
    "Staff Ratings are ours: 8, or 7 for a commander who was beaten or let his men down, and Bonnie Prince "
    "Charlie's 7 from the list.",
]
GOVERNMENT_TROOPS = (
    "The campaign (p. 72) rates the government's men as Yeomen (the militia and new volunteers), British Infantry "
    "(the regulars at home) and veterans (the regiments back from Flanders: British Infantry with two upgrades, "
    "left here to the player).")
JACOBITE_TROOPS = (
    "Clan regiments are Highland Clans, in the list's four-rank template; the regiments raised in the Lowlands and "
    "in England are Lowland Infantry, and the regulars from France French Piquets. The book has about half the clans "
    "take Stubborn or Tough Fighters, left here to the player.")
NO_MORTARS = "The list has no mortars"


class G:
    """The British Army in Europe (british-1700), for the government"""
    nation, brigade, cinc, commander = "british-1700", "lkb-brigade", "lkb-cinc", "lkb-commander"
    guards, infantry, highlanders, yeomen = "lkb-guards", "lkb-infantry", "lkb-highlanders", "lkb-yeomen"
    horse, dragoons, artillery = "lkb-horse", "lkb-dragoons", "lkb-artillery"


class J:
    """The Highland Army of 1745-46 (jacobite-1745)"""
    nation, brigade, cinc, commander = "jacobite-1745", "lkh-brigade", "lkh-cinc", "lkh-commander"
    clan, lowland, piquets, horse, artillery = "lkh-clan", "lkh-lowland", "lkh-piquets", "lkh-horse", "lkh-artillery"


FRESH_DRAGOONS = "freshly-raised-dragoons"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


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


def force(fid, L, name, side, summary, command, brigades, notes=(), troops=None, missing=()):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*NOTES, troops or (GOVERNMENT_TROOPS if L is G else JACOBITE_TROOPS), *notes]}
    if (who := command[0].get("name")) in PORTRAITS:
        d["portrait"] = PORTRAITS[who]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def battle(bid, name, date, summary, wiki, forces, sides, book=None, more=()):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": ART[bid]} if bid in ART else {}),
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items() if v}, "summary": summary,
            "sources": [*([{"label": f"{BOOK}, {book}"}] if book else []),
                        *({"label": f"{w} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + w.replace(" ", "_")}
                          for w in ([wiki] if isinstance(wiki, str) else wiki)), *more],
            "forces": forces}


def art(src, title, artist, date, page, **kw):
    return {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}


C = "https://commons.wikimedia.org/wiki/File:"

# Pictures from Commons: an 1873 engraving of Prestonpans (Commons has no painting of it), the printed plans of
# Falkirk and Clifton, and Morier's Culloden. Inverurie has none of its own, so it gets one
# of the Penicuik sketches of Jacobite soldiers.
ART = {
    "prestonpans": art("/art/advance-of-the-highlanders-at-prestonpans-960.jpg",
                       "Advance of the Highlanders at Prestonpans, from British Battles on Land and Sea", "James Grant",
                       "1873", C + "Advance_of_the_highlanders_at_Prestonpans.jpg", focus="50% 35%"),
    "clifton-moor": art("/art/map-of-clifton-moor-action-1745-960.jpg",
                        "Skirmish at Clifton Hall, 18th December 1745, from the Memoirs of the Chevalier de Johnstone",
                        "James Johnstone", "1820", C + "Map_of_Clifton_Moor_action_1745.jpg", focus="50% 30%"),
    "inverurie": art("/art/penicuik-drawing-23-13-960.jpg",
                     "Jacobite soldiers, from the Penicuik drawings", "unknown", "1745–1746",
                     C + "Penicuik_drawing_23_(13).jpg", focus="50% 30%"),
    "falkirk-muir": art("/art/plan-of-the-battle-of-falkirk-17-january-1746-960.jpg",
                        "A Plan of the Battle near Falkirk, Friday 17th Jan. 1746", "unknown", "1746",
                        C + "Plan-of-the-battle-of-falkirk-17-january-1746.jpg", focus="55% 65%"),
    "culloden": art("/art/attributed-to-david-morier-1705-70-an-incident-in-the-rebellion-of-1745-rcin-401243-royal-"
                    "collection-960.jpg", "An Incident in the Rebellion of 1745", "attributed to David Morier",
                    "c. 1745–1785",
                    C + "Attributed_to_David_Morier_(1705%5E-70)_-_An_Incident_in_the_Rebellion_of_1745_-_RCIN_401243_-"
                    "_Royal_Collection.jpg"),
}


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


# ─── Prestonpans, 21 September 1745 ───────────────────────────────────────────────────────────────────────────

def prestonpans():
    government = force(
        "prestonpans-government", G, "Cope's Army", GOVERNMENT,
        "Sir John Cope's small army of raw regiments and dragoons, the only government troops in Scotland, drawn up "
        "behind a marsh east of Edinburgh. The Highlanders came through the marsh before dawn and onto its flank; "
        "the gunners fled, the dragoons rode off, and the foot were overrun in minutes.",
        general(G, "Sir John Cope", 8),
        [bde(G, "The Foot", "Colonel Peregrine Lascelles", 8, [
            u(G.yeomen, "Murray's Regiment (46th Foot)"),
            u(G.yeomen, "Lascelles's Regiment (47th Foot)"),
            u(G.yeomen, "Guise's Regiment (6th Foot), two companies"),
            u(G.yeomen, "Lee's Regiment (44th Foot)"),
            u(G.highlanders, "Loudon's Highlanders, companies"),
            *many(3, G.artillery, "Lieutenant-Colonel Whitefoord's guns"),
        ]),
         bde(G, "The Dragoons", "Brigadier Thomas Fowke", 7, [
             u(G.dragoons, "Gardiner's Dragoons (13th)", FRESH_DRAGOONS),
             u(G.dragoons, "Hamilton's Dragoons (14th)", FRESH_DRAGOONS),
         ])],
        troops="The campaign's Part 1 (p. 73) gives Cope's army: four battalions of British Yeomen, two regiments of "
               "British Dragoons, and three light guns at Stamina 1; Wikipedia adds the companies of Loudon's "
               "Highlanders. The dragoons are Freshly Raised, as the list allows in the '45.",
        notes=["Wikipedia's strengths: Murray's 580, Lascelles's and Guise's 570, Lee's 291, the Highlanders 183, "
               "the dragoons 567. Guise's was only two companies, fighting with Lascelles's.",
               "The guns were crewed by borrowed seamen, who fled: the book has them at Stamina 1, and only their "
               "officers fired them."])
    jacobites = force(
        "prestonpans-jacobite", J, "The Prince's Army", JACOBITE,
        "The clans who had come out at Glenfinnan and the men raised on the march to Edinburgh, about 2,500 of "
        "them. Guided through the marsh by a local farmer's son, they formed on Cope's flank in the dark and "
        "charged as the sun came up.",
        general(J, "Charles Edward Stuart", CHARLIE),
        [bde(J, "The Duke of Perth's Wing", "James Drummond, Duke of Perth", 8, [
            u(J.clan, "MacDonald of Clanranald's Regiment"),
            u(J.clan, "MacDonnell of Glengarry's Regiment"),
            u(J.clan, "MacDonald of Keppoch's Regiment"),
            u(J.clan, "The MacGregors"),
            u(J.lowland, "Duke of Perth's Regiment"),
        ]),
         bde(J, "Lord George Murray's Wing", "Lord George Murray", 8, [
             u(J.clan, "Appin Regiment"),
             u(J.clan, "Cameron of Lochiel's Regiment"),
         ]),
         bde(J, "The Second Line", "Lord Nairne", 7, [
             u(J.clan, "The Atholl Men"),
             u(J.clan, "The Robertsons"),
             u(J.clan, "The MacLachlans"),
             u(J.clan, "MacDonald of Glencoe's Regiment"),
         ])],
        notes=["The order of battle is the plan of the battle in John Home's History of the Rebellion (1802): a first "
               "line of seven regiments, the Duke of Perth's on the right, by the sea, and Lord George Murray's on "
               "the left, and a second line of four. Home's plan sets the MacGregors and Perth's own men between the "
               "two wings; they are under Perth here, as his regiment was.",
               "The plan names no one over the second line: Lord Nairne, whose Atholl men stood in it, is ours.",
               "Duke of Perth's Regiment was then the 200 of his tenants from around Crieff."])
    return battle(
        "prestonpans", "Prestonpans", "21 September 1745",
        "Charles took Edinburgh, and Cope, back by sea from Aberdeen, met him at Prestonpans with the only army "
        "the government had in Scotland. Cope's line faced a marsh, but in the night a local man led the "
        "Highlanders through it onto his open flank. Cope just had time to turn his line before they charged out "
        "of the dawn mist: his gunners ran, his dragoons broke, and his foot were overrun in less than fifteen "
        "minutes. Cope got away with a few hundred men, and Scotland was the Prince's.",
        ["Battle of Prestonpans", "Jacobite Army (1745)"], [jacobites, government],
        {JACOBITE: "Charles Edward Stuart", GOVERNMENT: "Sir John Cope"}, book=CAMPAIGN_PAGES,
        more=[{"label": "John Home, The History of the Rebellion in the Year 1745 (1802): plan of the Battle of "
                        "Preston, 21 September 1745",
               "url": "https://commons.wikimedia.org/wiki/File:The_history_of_the_rebellion_in_the_year_1745_(1802)_"
                      "(14779752262).jpg"}])


# ─── Clifton Moor, 18 December 1745 ───────────────────────────────────────────────────────────────────────────

def clifton_moor():
    government = force(
        "clifton-moor-government", G, "Honywood's Dragoons", GOVERNMENT,
        "The dragoons at the head of Cumberland's pursuit, who caught up with the Jacobite rearguard at Clifton at "
        "dusk and went at it dismounted, through the hedges and ditches of the enclosures.",
        general(G, "Prince William, Duke of Cumberland", 8),
        [bde(G, "The Dragoons", "Sir Philip Honywood", 7, [
            u(G.dragoons, "Bland's Dragoons (3rd, the King's Own)"),
            u(G.dragoons, "Cobham's Dragoons (10th)"),
            u(G.dragoons, "Kerr's Dragoons (11th)"),
        ])],
        notes=["About 500 dragoons dismounted and advanced: Wikipedia names the King's Own, Kerr's and Cobham's.",
               "Cumberland stayed back with the rest of his army, a mile or so behind; he commands here only as the "
               "army's general."])
    jacobites = force(
        "clifton-moor-jacobite", J, "Lord George Murray's Rearguard", JACOBITE,
        "The rearguard of the army falling back from Derby, about 1,000 men, holding the enclosures at Clifton "
        "while the guns and baggage went on to Penrith. They beat off the dragoons with a volley and a charge, "
        "and marched on in the night.",
        general(J, "Lord George Murray", 8),
        [bde(J, "West of the Road", "Colonel Brown", 7, [
            u(J.clan, "MacDonnell of Glengarry's Regiment"),
            u(J.lowland, "John Roy Stuart's (Edinburgh) Regiment"),
        ]),
         bde(J, "East of the Road", "Ewen MacPherson of Cluny", 8, [
             u(J.clan, "MacPherson of Cluny's Regiment"),
             u(J.clan, "Appin Regiment"),
         ])],
        notes=["Charles was at Penrith with the army: Murray leads the rearguard, as the campaign lets him lead a "
               "force of its own (p. 70).",
               "Glengarry's held the enclosures west of the road, the Appin men and the MacPhersons the east, with "
               "the Edinburgh Regiment on the road nearer Clifton, advanced by Colonel Brown of the Irish Brigade."])
    return battle(
        "clifton-moor", "Clifton Moor", "18 December 1745",
        "Falling back from Derby, the Jacobite army's rearguard under Lord George Murray was caught by "
        "Cumberland's dragoons at the village of Clifton, south of Penrith. In the failing light and rain the "
        "dragoons came on dismounted through the enclosures; the MacPhersons took their fire, then charged them "
        "with the broadsword across the ditches, while Glengarry's men fired into them from the hedges. The "
        "dragoons drew off, and the rearguard went on to Penrith in the night: the last battle fought in England.",
        "Clifton Moor Skirmish", [jacobites, government],
        {JACOBITE: "Lord George Murray", GOVERNMENT: "Sir Philip Honywood"}, book=CAMPAIGN_PAGES)


# ─── Inverurie, 23 December 1745 ──────────────────────────────────────────────────────────────────────────────

def inverurie():
    government = force(
        "inverurie-government", G, "MacLeod's Independent Companies", GOVERNMENT,
        "The Laird of MacLeod's 500 men of the Independent Highland Companies, sent to secure Aberdeen for the "
        "government, who were caught in their quarters at Inverurie and driven out of the town.",
        general(G, "Norman MacLeod of MacLeod", 7),
        [bde(G, "The Independent Companies", None, 8, many(2, G.highlanders, "Independent Highland Companies"))],
        notes=["Wikipedia gives MacLeod 500 men and doesn't divide them: two units of the list's Highland Infantry "
               "here, its most."])
    jacobites = force(
        "inverurie-jacobite", J, "Lord Lewis Gordon's Column", JACOBITE,
        "The Jacobites holding the north-east: Lord Lewis Gordon's three battalions raised in Aberdeenshire, part "
        "of Ogilvy's and a detachment of regulars from France, about 1,100 men and five guns, who marched out of "
        "Aberdeen in two columns and fell on MacLeod at dusk.",
        general(J, "Lord Lewis Gordon", 8),
        [bde(J, "The Fintray Column", "Major Lancelot Cuthbert", 8, [
            u(J.lowland, "Lord Lewis Gordon's Regiment (Moir of Stonywood's Aberdeen battalion)"),
            u(J.clan, "Lord Lewis Gordon's Regiment (Farquharson of Monaltrie's Mar battalion)"),
            u(J.lowland, "Lord Ogilvy's Regiment, part"),
            u(J.artillery, "The five guns"),
        ]),
         bde(J, "The Tyrebagger Column", "John Gordon of Avochie", 7, [
             u(J.lowland, "Lord Lewis Gordon's Regiment (Gordon of Avochie's Strathbogie battalion)"),
             u(J.piquets, "Irish Picquets and Royal Écossais"),
         ])],
        notes=["Gordon nominally commanded, but Major Lancelot Cuthbert of the Royal Écossais \"did all the "
               "business\".",
               "A detachment of 300, with the French regulars, went by the Tyrebagger road and the main body by "
               "Fintray: Wikipedia doesn't say which battalions went which way, so the columns are ours.",
               "Monaltrie's Mar battalion were Farquharson clansmen, so a Highland Clan here."])
    return battle(
        "inverurie", "Inverurie", "23 December 1745",
        "While the army was in England, the north-east was held for the Prince by Lord Lewis Gordon. When MacLeod "
        "of MacLeod came south with 500 men of the Independent Companies to retake Aberdeen, Gordon marched out "
        "against him. At dusk the Irish picquets forded the Don and attacked the town from the south-west, and "
        "Gordon's men came over the Ury by the church; MacLeod's men fired a few volleys, gave way down the main "
        "street, and fell back to Elgin, leaving some fifty prisoners.",
        "Battle of Inverurie (1745)", [jacobites, government],
        {JACOBITE: "Lord Lewis Gordon", GOVERNMENT: "Norman MacLeod of MacLeod"})


# ─── Falkirk Muir, 17 January 1746 ────────────────────────────────────────────────────────────────────────────

def falkirk_muir():
    government = force(
        "falkirk-muir-government", G, "Hawley's Army", GOVERNMENT,
        "Henry Hawley's army, marching to relieve Stirling: the veteran regiments back from Flanders, three "
        "regiments of dragoons, and the Glasgow and Argyll militia. Caught climbing onto the moor in a storm, "
        "its dragoons broke on the MacDonalds' volley and carried away its left; only three battalions held.",
        general(G, "Lieutenant-General Henry Hawley", 7),
        [bde(G, "The Dragoons", "Colonel Francis Ligonier", 8, [
            u(G.dragoons, "Ligonier's Dragoons (13th)", FRESH_DRAGOONS),
            u(G.dragoons, "Cobham's Dragoons (10th)"),
            u(G.dragoons, "Hamilton's Dragoons (14th)", FRESH_DRAGOONS),
        ]),
         bde(G, "The Front Line", "Major-General John Huske", 8, [
             u(G.infantry, "Wolfe's Regiment (8th Foot)"),
             u(G.infantry, "Cholmondeley's Regiment (34th Foot)"),
             u(G.infantry, "Pulteney's Regiment (13th Foot)"),
             u(G.infantry, "The Royals (1st Foot)"),
             u(G.infantry, "Price's Regiment (14th Foot)"),
             u(G.infantry, "Ligonier's Regiment (59th Foot)"),
         ]),
         bde(G, "The Second Line", "Brigadier James Cholmondeley", 8, [
             u(G.infantry, "Blakeney's Regiment (27th Foot)"),
             u(G.infantry, "Munro's Regiment (37th Foot)"),
             u(G.infantry, "Fleming's Regiment (36th Foot)"),
             u(G.infantry, "Barrell's Regiment (4th Foot)"),
             u(G.infantry, "Battereau's Regiment (62nd Foot)"),
         ]),
         bde(G, "The Reserve and Militia", None, 7, [
             u(G.infantry, "Howard's Regiment (3rd Foot, the Buffs)"),
             u(G.yeomen, "Argyll Militia", "freshly-raised-yeomen"),
             u(G.yeomen, "Glasgow Militia", "untested-yeomen"),
         ])],
        notes=["Ligonier's and Hamilton's dragoons had run at Prestonpans (Ligonier's was then Gardiner's), so they "
               "are Freshly Raised here; the Glasgow Militia were raw, behind the dragoons on the left.",
               "Huske and Cholmondeley led the three battalions on the right that held behind a ravine. Wikipedia "
               "gives Huske as Hawley's deputy, not the front line's commander: the lines' commanders are ours.",
               "Hawley's guns stuck in a morass on the way up and never fired, so the force has none."])
    jacobites = force(
        "falkirk-muir-jacobite", J, "The Prince's Army", JACOBITE,
        "The Jacobite army at its strongest, some 8,000 men, back from England and joined by the northern clans "
        "and the regulars from France. It took the high ground first and waited for the dragoons with its muskets "
        "loaded, then charged down the hill and through the government camp.",
        general(J, "Charles Edward Stuart", CHARLIE),
        [bde(J, "The Right: the MacDonalds", "Lord George Murray", 8, [
            u(J.clan, "MacDonald of Keppoch's Regiment"),
            u(J.clan, "MacDonnell of Glengarry's Regiment"),
            u(J.clan, "MacDonald of Clanranald's Regiment"),
        ]),
         bde(J, "The Centre", "Donald Cameron of Lochiel", 8, [
             u(J.clan, "Cameron of Lochiel's Regiment"),
             u(J.clan, "Lord Lovat's Regiment"),
             u(J.clan, "MacPherson of Cluny's Regiment"),
             u(J.clan, "Lady Mackintosh's Regiment"),
         ]),
         bde(J, "The Left", "Lord John Drummond", 7, [
             u(J.clan, "Earl of Cromartie's Regiment"),
             u(J.clan, "Farquharson of Monaltrie's Battalion"),
             u(J.clan, "Appin Regiment"),
         ]),
         bde(J, "The Second Line", "John William O'Sullivan", 8, [
             u(J.lowland, "Lord Lewis Gordon's Regiment"),
             u(J.lowland, "Lord Ogilvy's Regiment"),
             u(J.clan, "Atholl Brigade"),
             u(J.piquets, "Irish Picquets"),
             u(J.horse, "The Horse"),
         ])],
        notes=["The front line, right to left, as Wikipedia has it: the three MacDonald regiments, then Lochiel's, "
               "Lovat's, Cluny's, Lady Mackintosh's, Cromartie's, Monaltrie's and Appin; behind them Gordon's, "
               "Ogilvy's and the Atholl Brigade, with a small body of horse and 150 Irish regulars at the rear.",
               "Murray marched on foot with the MacDonalds; Drummond led the left, arriving late. Lochiel's and "
               "O'Sullivan's commands are ours.",
               "The Jacobites had no guns in the battle."])
    return battle(
        "falkirk-muir", "Falkirk Muir", "17 January 1746",
        "The Jacobites were besieging Stirling Castle when Hawley marched to relieve it. They got onto Falkirk Muir "
        "before him, and his army came up the hill late in the afternoon, into a storm of wind and rain. Hawley "
        "sent his dragoons straight at the MacDonalds, who held their fire to pistol range: one volley broke them, "
        "and they rode down their own foot. The Highlanders charged after them, the government left gave way and "
        "the camp was plundered, but three battalions held on the right behind a ravine, and night and the storm "
        "ended it. A victory, but a hollow one: Stirling held, and the Jacobites fell back to the north.",
        "Battle of Falkirk Muir", [jacobites, government],
        {JACOBITE: "Charles Edward Stuart", GOVERNMENT: "Henry Hawley"}, book=CAMPAIGN_PAGES)


# ─── Culloden, 16 April 1746 ──────────────────────────────────────────────────────────────────────────────────

def culloden():
    government = force(
        "culloden-government", G, "Cumberland's Army", GOVERNMENT,
        "Cumberland's sixteen battalions, rested, resupplied and drilled since Falkirk, in two lines with a "
        "reserve, with dragoons and a Highland battalion on the left and ten 3-pounders between the battalions of "
        "the front line. Its canister and volleys broke the Highland charge in under an hour.",
        general(G, "Prince William, Duke of Cumberland", 8),
        [bde(G, "The Advance Guard", "Major-General Humphrey Bland", 8, [
            u(G.dragoons, "Cobham's Dragoons (10th)"),
            u(G.dragoons, "Kerr's Dragoons (11th)"),
            u(G.highlanders, "The Highland Battalion (Argyll Militia, Loudon's and the Black Watch)"),
        ]),
         bde(G, "The Front Line", "Major-General the Earl of Albemarle", 8, [
             u(G.infantry, "2nd Battalion, 1st (Royal) Regiment"),
             u(G.infantry, "Cholmondeley's Regiment (34th Foot)"),
             u(G.infantry, "Price's Regiment (14th Foot)"),
             u(G.infantry, "Royal North British Fusiliers (21st Foot)"),
             u(G.infantry, "Dejean's Regiment (37th Foot)"),
             u(G.infantry, "Barrell's Regiment (4th Foot)"),
             *many(5, G.artillery, "Royal Artillery 3-pounders"),
         ]),
         bde(G, "The Second Line", "Major-General John Huske", 8, [
             u(G.infantry, "Howard's Regiment (3rd Foot, the Buffs)"),
             u(G.infantry, "Fleming's Regiment (36th Foot)"),
             u(G.infantry, "Sackville's Regiment (20th Foot)"),
         ]),
         bde(G, "The Fourth Brigade", "Brigadier Lord Sempill", 7, [
             u(G.infantry, "Sempill's Regiment (25th Foot)"),
             u(G.infantry, "Conway's Regiment (59th Foot)"),
             u(G.infantry, "Wolfe's Regiment (8th Foot)"),
         ]),
         bde(G, "The Reserve", "Brigadier John Mordaunt", 8, [
             u(G.infantry, "Pulteney's Regiment (13th Foot)"),
             u(G.infantry, "Battereau's Regiment (62nd Foot)"),
             u(G.infantry, "Blakeney's Regiment (27th Foot)"),
             u(G.horse, "Duke of Kingston's Horse"),
         ])],
        notes=["The campaign gives Cumberland Staff Rating 8 (p. 75).",
               "The order of battle has Huske's second line in two brigades: the Second Brigade here and Sempill's "
               "Fourth. Albemarle's front line was the First and Third Brigades, together here.",
               "The battalions were about 300 to 500 men each; the dragoons some 270 a regiment, Kingston's Horse 211.",
               "The ten 3-pounders stood in pairs between the front line's battalions: five units of two here."],
        missing=[("Six Coehorn mortars", NO_MORTARS),
                 ("Duke of Cumberland's Hussars, about 20 men", "Too few for a unit: Cumberland's escort")])
    jacobites = force(
        "culloden-jacobite", J, "The Prince's Army", JACOBITE,
        "The Jacobite army on Drummossie Moor, worn out by the failed night march on Nairn and short of food: the "
        "clans in the front line, the Lowland regiments and the regulars from France behind, with a few horse and "
        "a dozen light guns. The right charged home into Barrell's and Munro's; the left never reached the line.",
        general(J, "Charles Edward Stuart", CHARLIE),
        [bde(J, "Lord George Murray's Division", "Lord George Murray", 8, [
            u(J.clan, "Atholl Brigade"),
            u(J.clan, "Cameron of Lochiel's Regiment"),
            u(J.clan, "Appin Regiment"),
        ]),
         bde(J, "Lord John Drummond's Division", "Lord John Drummond", 8, [
             u(J.clan, "Lord Lovat's Regiment"),
             u(J.clan, "Lady Mackintosh's Regiment"),
             u(J.clan, "Farquharson of Monaltrie's Battalion"),
             u(J.clan, "Maclachlans and Macleans"),
             u(J.clan, "Chisholms of Strathglass"),
         ]),
         bde(J, "The Duke of Perth's Division", "James Drummond, Duke of Perth", 8, [
             u(J.clan, "MacDonald of Keppoch's Regiment"),
             u(J.clan, "MacDonald of Clanranald's Regiment"),
             u(J.clan, "MacDonnell of Glengarry's Regiment"),
         ]),
         bde(J, "John Roy Stuart's Division", "Colonel John Roy Stuart", 7, [
             u(J.lowland, "Lord Lewis Gordon's Regiment (Gordon of Avochie's battalion)"),
             u(J.lowland, "Lord Lewis Gordon's Regiment (Moir of Stonywood's battalion)"),
             u(J.lowland, "Lord Ogilvy's Regiment (1st Battalion)"),
             u(J.lowland, "Lord Ogilvy's Regiment (2nd Battalion)"),
             u(J.lowland, "John Roy Stuart's (Edinburgh) Regiment"),
             u(J.lowland, "Kilmarnock's Footguards"),
             u(J.lowland, "Glenbucket's Regiment"),
             u(J.lowland, "Duke of Perth's Regiment"),
         ]),
         bde(J, "The Irish Brigade", "Brigadier Walter Stapleton", 7, [
             u(J.piquets, "Royal Écossais"),
             u(J.piquets, "Irish Picquets"),
         ]),
         bde(J, "The Horse and Guns", "Sir John MacDonald", 7, [
             u(J.horse, "Right Squadron: Fitzjames's Horse and the Lifeguards"),
             u(J.horse, "Left Squadron: the Scotch Hussars and Strathallan's Horse"),
             *many(3, J.artillery, "Captain Finlayson's guns"),
         ])],
        notes=["From Wikipedia's order of battle: the front line was Murray's, Drummond's and Perth's divisions, the "
               "Lowland regiments of John Roy Stuart's in reserve (Stuart's own and Perth's moved up into the "
               "front line during the battle).",
               "Regiments of 80 to 700 men: Lochiel's some 650-700, Glengarry's and the Atholl Brigade 500, the "
               "Chisholms 80 and Monaltrie's 150, most of the rest 200-350.",
               "The Royal Écossais (350) and the Irish Picquets (302) are the list's two French Piquets, though "
               "neither was a small unit.",
               "Eleven 3-pounders and a 4-pounder: three units, at the list's rate for so few trained crews.",
               "The book has Charles too often overruled to command well: here he did command, and chose the open "
               "moor against Murray's advice."])
    return battle(
        "culloden", "Culloden", "16 April 1746",
        "The Jacobites drew up on Drummossie Moor above Inverness, exhausted by a failed night march to surprise "
        "Cumberland's camp at Nairn. Cumberland's guns pounded their lines for half an hour before Charles ordered "
        "the charge. The right went in through canister and volleys and crashed into Barrell's and Munro's, but "
        "Huske's second line closed the gap and shot them down; the MacDonalds on the left, with further to go "
        "over boggy ground, never reached the government line. In less than an hour the army was broken, and "
        "Cumberland's dragoons cut down the fugitives. The rising was over.",
        ["Battle of Culloden", "Battle of Culloden order of battle"], [jacobites, government],
        {JACOBITE: "Charles Edward Stuart", GOVERNMENT: "Prince William, Duke of Cumberland"}, book=CAMPAIGN_PAGES)


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in {v[0]: v for v in PORTRAIT_FILES.values()}.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in (prestonpans(), clifton_moor(), inverurie(), falkirk_muir(), culloden()):
        write(b)
