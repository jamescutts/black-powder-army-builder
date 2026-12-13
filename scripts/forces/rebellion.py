"""
Writes the forces of the rest of the American War of Independence's battles (src/data/battles/<id>.json), on
Rebellion!'s points-free lists (scripts/lists/rebellion.py):

- nine of Rebellion!'s scenarios (pp. 74-147) that Revolution! doesn't refight, from their orders of battle;
- five battles neither book has (Long Island, Trenton, Freeman's Farm, Kings Mountain and the Yorktown redoubts),
  from Wikipedia's orders of battle and accounts, one unit to each battalion or regiment.

    python3 scripts/forces/rebellion.py && npm run check:forces

Rebellion! rates its troops afresh for each battle, so each unit is the list's nearest troop type, with the
scenario's special rules and sizes where the list offers them as upgrades. Summaries are our own words.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from revolution import art, many, side, u, write, PORTRAITS, key_for  # noqa: E402

BOOK = "Black Powder: Rebellion! (Warlord Games)"
CAMPAIGN = "american-revolution"
BRITISH, AMERICAN, FRENCH = "British", "American", "French"

RATED = {9: "Excellent Commander (Staff Rating 9)", 8: "Average Commander (Staff Rating 8)",
         7: "Poor Commander (Staff Rating 7)", 6: "Idiot Commander (Staff Rating 6)"}

SCENARIO_NOTES = [
    "Rebellion! rates its troops afresh for each battle: each unit is the list's nearest troop type, with the "
    "scenario's special rules and sizes where the list offers them. The scenario's stat table gives the exact "
    "values.",
    "Staff Ratings are the scenario's.",
]
OURS_NOTES = [
    "Rebellion! has no scenario for this battle. The force is built from the order of battle, one unit to each "
    "battalion or regiment, the smallest fielded as Small units, rated as the book rates the same troops in its "
    "other battles.",
    "Staff Ratings are ours: 8 unless the list has the general as a commander of note.",
]

# The books' commanders of note, as the lists name them
HOWE = "Lieutenant-General Sir William Howe (Staff Rating 9, 1775-1778 only)"
CORNWALLIS = "Lieutenant-General Charles, Earl Cornwallis (Staff Rating 9)"
BURGOYNE = "Major-General Sir John Burgoyne (Staff Rating 7, 1777 only)"
TARLETON = "Colonel Banastre Tarleton (Staff Rating 8, 1778-1781 only)"
WEBSTER = "Colonel James Webster (Staff Rating 9, 1778-1781 only)"
RIEDESEL = "Major-General Friedrich, Baron von Riedesel (Staff Rating 8, 1776-1781 only)"
WASHINGTON = "General George Washington (Staff Rating 9)"
GREENE = "Major-General Nathanael Greene (Staff Rating 8, 1780-1781 only)"
GATES = "Major-General Horatio Gates (Staff Rating 7, 1777-1780 only)"
LAFAYETTE = "Major-General the Marquis de Lafayette (Staff Rating 8, 1777-1781 only)"
MORGAN = "Colonel Daniel Morgan (Staff Rating 8)"
LAUZUN = "Colonel Armand-Louis, Duc de Lauzun (Staff Rating 8, 1780-1781 only)"


class K:
    """The Crown's Forces (rebellion-crown)"""
    nation, brigade, cinc = "rebellion-crown", "rbc-brigade", "rbc-cinc"
    line, grenadiers, light, guards, marksmen = "rbc-line", "rbc-grenadiers", "rbc-light", "rbc-guards", "rbc-marksmen"
    dragoons, foot_dragoons = "rbc-light-dragoons", "rbc-foot-dragoons"
    hessian, hessian_grenadiers, jagers = "rbc-hessian", "rbc-hessian-grenadiers", "rbc-jagers"
    loyalists, loyalist_light, loyalist_cav, indians = ("rbc-loyalists", "rbc-loyalist-light", "rbc-loyalist-cav",
                                                        "rbc-indians")
    light_art, medium_art, heavy_art, howitzer = "rbc-light-art", "rbc-medium-art", "rbc-heavy-art", "rbc-howitzer"


class R:
    """The Rebels (rebellion-rebels)"""
    nation, brigade, cinc = "rebellion-rebels", "rbr-brigade", "rbr-cinc"
    continentals, elite, light, state = ("rbr-continentals", "rbr-elite-continentals", "rbr-continental-light",
                                         "rbr-state")
    militia, riflemen, dragoons, mounted_militia = ("rbr-militia", "rbr-riflemen", "rbr-light-dragoons",
                                                    "rbr-mounted-militia")
    light_art, medium_art, heavy_art = "rbr-light-art", "rbr-medium-art", "rbr-heavy-art"


class F:
    """The French (rebellion-french)"""
    nation, brigade, cinc = "rebellion-french", "rbf-brigade", "rbf-cinc"
    fusiliers, grenadiers, chasseurs, hussars = "rbf-fusiliers", "rbf-grenadiers", "rbf-chasseurs", "rbf-hussars"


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


def force(fid, L, name, side_, summary, command, brigades, notes=(), base=SCENARIO_NOTES, missing=(), portrait=None):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side_, "summary": summary,
         "notes": [*base, *notes]}
    # The general's portrait, where we have one of the man the force's command names
    portrait = portrait or key_for(command[0].get("name") if command else None)
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def battle(bid, name, date, summary, sources, forces, sides, art_=None):
    d = {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN}
    if art_:
        d["art"] = art_
    d["sides"] = sides
    d["summary"] = summary
    d["sources"] = sources
    d["forces"] = forces
    return d


def wiki(title):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")}


def book(scenario, wiki_title):
    return [{"label": f"{BOOK}, Scenarios: {scenario}"}, wiki(wiki_title)]


def c(n, name, *options):
    """Continentals"""
    return many(n, R.continentals, name, *options)


def foot(n, name, *options):
    """British line infantry"""
    return many(n, K.line, name, *options)


# Paintings, from Wikimedia Commons (npm run localise:images copies them into public/art)
ART = {
    "long-island": art("/art/battleoflongisland-960.jpg", "Lord Stirling leading the attack at the Battle of Long Island",
                       "Alonzo Chappel", "https://commons.wikimedia.org/wiki/File:Battleoflongisland.jpg", "1858"),
    "trenton": art("/art/the-capture-of-the-hessians-at-trenton-december-26-1776-960.jpg",
                   "The Capture of the Hessians at Trenton, December 26, 1776", "John Trumbull",
                   "https://commons.wikimedia.org/wiki/File:The_Capture_of_the_Hessians_at_Trenton_December_26_1776.jpeg", "1786–1828"),
    "hubbardton": art("/art/battleofhubbardtonmap1777-960.jpg", "Plan of the Action at Huberton",
                      "P. Gerlach, engraved by William Faden", "https://commons.wikimedia.org/wiki/File:BattleOfHubbardtonMap1777.jpg", "1777–1780"),
    "freemans-farm": art("/art/the-encampment-position-of-the-army-under-his-excy-lt-gl-burgoyne-at-swords-s-and-freeman-s-farms-on-hudsons-river-near-stillwater-1777-loc-gm71000664-1-960.jpg",
                         "The encampment and position of the army under Lt. Gen. Burgoyne at Swords's and Freeman's Farms",
                         "William Cumberland Wilkinson",
                         "https://commons.wikimedia.org/wiki/File:The_encampment_%26_position_of_the_army_under_His_Excy._Lt._Gl-_Burgoyne_at_Swords%27s_and_Freeman%27s_Farms_on_Hudsons_River_near_Stillwater,_1777._LOC_gm71000664-1.jpg",
                         "1777"),
    "kings-mountain": art("/art/kingsmountain-deathofferguson-chappel-960.jpg",
                          "The death of Major Ferguson at King's Mountain", "Alonzo Chappel",
                          "https://commons.wikimedia.org/wiki/File:KingsMountain_DeathOfFerguson_Chappel.jpg", "1863"),
    "gloucester-point": art("/art/atlas-of-battles-of-the-american-revolution-sheet-35-a-plan-of-york-town-and-gloucester-in-the-province-of-virginia-shewing-the-works-constructed-for-the-defence-of-those-posts-by-the-british-army-under-the-nara-102279750-960.jpg",
                            "A Plan of York Town and Gloucester, in the Province of Virginia", "unknown",
                            "https://commons.wikimedia.org/wiki/File:Atlas_of_Battles_of_the_American_Revolution,_Sheet_35-_A_Plan_of_York_Town_and_Gloucester,_in_the_Province_of_Virginia,_Shewing_the_Works_constructed_for_the_Defence_of_those_Posts_by_the_British_Army,_under_the(...)_-_NARA_-_102279750.jpg",
                            "1785"),
    "yorktown-redoubts": art("/art/el-lami-storming-of-redoubt-10-during-the-siege-of-yorktown-1840-960.jpg",
                             "The Storming of Redoubt No. 10", "Eugène Lami",
                             "https://commons.wikimedia.org/wiki/File:EL_Lami_-_Storming_of_redoubt_10_during_the_Siege_of_Yorktown_(1840).jpg", "1840"),
}


# ─── Princeton, 3 January 1777 ────────────────────────────────────────────────────────────────

def princeton():
    CRACK = "crack-line"
    crown = force(
        "princeton-crown", K, "Mawhood's Brigade", BRITISH,
        "The three battalions left at Princeton, marching to join Cornwallis at Trenton, who turned to fight "
        "Washington's army as it came up the Quaker Road.",
        general(K, "Lieutenant-Colonel Charles Mawhood", 9),
        [bde(K, "17th Foot", "Lieutenant-Colonel Charles Mawhood", 9, [
            *foot(4, "17th Foot", CRACK),
            u(K.light_art, "Royal Artillery (6-pounders)"),
        ]),
         bde(K, "55th Foot", "Captain Luke", 6, foot(4, "55th Foot", CRACK)),
         bde(K, "40th Foot", "Lieutenant-Colonel Thomas Musgrave", 6, [
             *foot(4, "40th Foot", CRACK),
             u(K.foot_dragoons, "16th Light Dragoons (dismounted)"),
             u(K.dragoons, "16th Light Dragoons (mounted)", "small-light-dragoons"),
         ])],
        notes=["Each battalion is four units, one to each two-company division, so each battalion is a brigade.",
               "Mawhood's Staff Rating falls to 6 when he orders units outside his own brigade.",
               "The guns are 6-pounders, but have the scenario's 36\" range."])
    rebels = force(
        "princeton-rebels", R, "Washington's Army", AMERICAN,
        "The Continentals and Pennsylvania Associators who slipped away from Trenton by night; Mercer's brigade "
        "was broken in the orchard, and Washington rallied the army and drove Mawhood off.",
        general(R, None, WASHINGTON),
        [bde(R, "Mercer's Brigade", "Brigadier-General Hugh Mercer", 7, [
            u(R.continentals, "1st Virginia Regiment"),
            u(R.continentals, "Smallwood's Maryland Regiment"),
            u(R.riflemen, "Maryland and Virginia Rifle Regiment"),
            *many(2, R.riflemen, "Miles's Pennsylvania Rifle Regiment"),
            u(R.light_art, "New Jersey State Artillery"),
        ]),
         bde(R, "Cadwalader's Brigade", "Brigadier-General John Cadwalader", 7, [
             *many(6, R.militia, "Pennsylvania Militia", "large-militia", "unreliable-militia"),
             u(R.continentals, "Marine detachment"),
             *c(2, "Henry's Battalion"),
             u(R.riflemen, "Philadelphia Rifle Battalion"),
             *many(2, R.light_art, "Pennsylvania Artillery"),
         ]),
         bde(R, "St Clair's Brigade", "Brigadier-General Arthur St Clair", 7, [
             *c(3, "New Hampshire Continentals"),
             *c(7, "Massachusetts Continentals"),
             *c(2, "Connecticut Continentals"),
             u(R.continentals, "Connecticut State Levies"),
             u(R.light_art, "New York Artillery Company"),
         ]),
         bde(R, "Fermoy's Brigade", "Brigadier-General Matthias Alexis de Fermoy", 7, [
             *many(3, R.riflemen, "1st Continental Regiment"),
             *c(3, "German Battalion"),
         ]),
         bde(R, "Angell's Command", "Major Israel Angell", 7, [
             u(R.continentals, "Massachusetts Continentals"),
             *c(2, "Rhode Island Continentals"),
             u(R.continentals, "2nd Rhode Island State Regiment"),
             u(R.light_art, "Massachusetts Artillery"),
         ])],
        notes=["Washington is rated 9 and his brigade commanders 7. St Clair, Fermoy and Angell were under Sullivan, "
               "who may be added as a second general at Staff Rating 8, giving orders only to their brigades.",
               "Cadwalader, Fermoy and Angell enter in turn from the second turn; St Clair can't enter before "
               "turn 6.",
               "The militia are brave but untrained: Large and Unreliable, with a Stamina of 2."],
        portrait="washington")
    return battle(
        "princeton", "Princeton", "3 January 1777",
        "With Cornwallis's army facing him across the Assunpink at Trenton, Washington left his campfires burning "
        "and slipped away by night round the British flank. At dawn his column met Mawhood's brigade marching out "
        "of Princeton. Mercer's brigade was broken in an orchard and Mercer bayoneted, but Washington rode in among "
        "the wavering militia, rallied them, and the British were driven off before Cornwallis could return.",
        book("Princeton", "Battle of Princeton"),
        [crown, rebels],
        {BRITISH: side("Charles Mawhood"), AMERICAN: side("George Washington", "washington")},
        art("/art/the-death-of-general-mercer-at-the-battle-of-princeton-january-3-1777-960.jpg",
            "The Death of General Mercer at the Battle of Princeton", "John Trumbull",
            "https://commons.wikimedia.org/wiki/File:The_Death_of_General_Mercer_at_the_Battle_of_Princeton_January_3_1777.jpeg",
            "c. 1787–1831"))


# ─── Hubbardton, 7 July 1777 ──────────────────────────────────────────────────────────────────

def hubbardton():
    crown = force(
        "hubbardton-crown", K, "Fraser's Advanced Corps", BRITISH,
        "The flank companies and the 24th Foot, with Peters's Loyalists, marksmen and Indians, that Fraser drove "
        "through the night after the garrison of Ticonderoga.",
        general(K, "Brigadier-General Simon Fraser", 9),
        [bde(K, "Peters's Command", "Lieutenant-Colonel John Peters", 8, [
            u(K.marksmen, "Marksmen"),
            u(K.indians, "Indians"),
            u(K.loyalists, "Jessup's Loyalists", "unreliable-loyalists", "morale-5-loyalists"),
            *foot(2, "Grant's detachment, 24th Foot", "ferocious-charge-line"),
        ]),
         bde(K, "Acland's Grenadiers", "Major John Acland", 8, [
             u(K.grenadiers, f"Grenadier Company, {r} Foot", "ferocious-charge-grenadiers", "elite-3-grenadiers")
             for r in ("9th", "20th", "29th", "34th", "62nd")
         ]),
         bde(K, "Balcarres's Light Infantry", "Major the Earl of Balcarres", 9, [
             u(K.light, f"Light Company, {r} Foot", "ferocious-charge-light", "elite-3-light")
             for r in ("24th", "29th", "34th", "53rd", "62nd")
         ])],
        notes=["Fraser's British regulars, grenadiers and light infantry all have Ferocious Charge."])
    rebels = force(
        "hubbardton-rebels", R, "Warner's Rearguard", AMERICAN,
        "The rearguard of St Clair's army, Warner's Green Mountain Boys with Francis's and Hale's regiments, "
        "caught at breakfast in the Vermont hills; they fought Fraser to a standstill until Riedesel's Germans "
        "came up.",
        general(R, "Colonel Seth Warner", 8),
        [bde(R, "Warner's Command", "Colonel Seth Warner", 8, [
            *c(2, "Warner's Green Mountain Boys"),
            u(R.continentals, "Carr's 3rd Company, 2nd New Hampshire"),
            u(R.militia, "Militia", "large-militia", "first-fire-militia"),
        ]),
         bde(R, "Francis's Command", "Colonel Ebenezer Francis", 8, [
             *c(5, "11th Massachusetts Regiment"),
             u(R.continentals, "Detachment, 2nd New Hampshire"),
             u(R.continentals, "Detachment, Warner's Regiment"),
         ]),
         bde(R, "Hale's Command", "Colonel Nathan Hale", 8, [
             *c(3, "2nd New Hampshire Regiment"),
             *many(3, R.militia, "Stragglers", "unreliable-militia"),
         ])],
        notes=["Warner leads his own brigade as the army's commander.",
               "The stragglers are the list's Militia at the scenario's stats: Shooting 1, Morale 5+, Stamina 2, "
               "Unreliable, and moving only 6\".",
               "Colonel Nathan Hale of the 2nd New Hampshire, captured here, isn't the Nathan Hale hanged as a spy."])
    return battle(
        "hubbardton", "Hubbardton", "7 July 1777",
        "Burgoyne's advance down Lake Champlain forced St Clair to abandon Ticonderoga. Fraser's advanced corps "
        "chased the retreating garrison through the night and caught its rearguard at Hubbardton. Warner's, "
        "Francis's and Hale's men held their ridge against the grenadiers and light infantry until Riedesel's "
        "Brunswickers arrived with their band playing; Francis fell and the rearguard scattered, but it had bought "
        "St Clair his escape.",
        book("Hubbardton", "Battle of Hubbardton"),
        [crown, rebels],
        {BRITISH: side("Simon Fraser"), AMERICAN: side("Seth Warner")},
        ART.get("hubbardton"))


# ─── Bennington, 16 August 1777 ───────────────────────────────────────────────────────────────

def bennington():
    M = R.militia
    crown = force(
        "bennington-crown", K, "Baum's and Breymann's Columns", BRITISH,
        "Baum's foraging column of dismounted Brunswick dragoons, Loyalists, Canadians and Indians, dug in on the "
        "hills above the Walloomsac, and Breymann's relief that came up too late.",
        general(K, "Lieutenant-Colonel Friedrich Baum", 7),
        [bde(K, "Baum's Brunswickers", "Lieutenant-Colonel Friedrich Baum", 7, [
            *many(3, K.hessian, "Prinz Ludwig Dragoons"),
            u(K.hessian, "Brunswick Light Infantry"),
            u(K.hessian, "Brunswick Line and Grenadiers"),
            u(K.light_art, "Hesse-Hanau 3-pounders"),
        ]),
         bde(K, "Peters's Loyalists", "Lieutenant-Colonel John Peters", 7, [
             *many(3, K.loyalists, "Jessup's Loyalists"),
             *many(3, K.loyalists, "Pfister's Loyalists"),
             u(K.marksmen, "British Marksmen", "morale-4-marksmen"),
             u(K.loyalists, "Canadians"),
             *many(2, K.indians, "Indians"),
         ]),
         bde(K, "Breymann's Relief", "Lieutenant-Colonel Heinrich von Breymann", 7, [
             *many(4, K.hessian, "Grenadier Battalion"),
             *many(3, K.hessian, "Light Battalion"),
             u(K.medium_art, "Hesse-Hanau 6-pounders"),
         ])],
        notes=["Baum leads his own brigade as the army's commander. Breymann's brigade arrives as reinforcements.",
               "For the first two turns, Crown units may not move, charge or shoot unless they've been shot at or "
               "attacked.",
               "The scenario rates all the Germans alike, as average infantry: the grenadiers and light infantry "
               "are the list's Hessian Musketeers. The Loyalists have Hand-to-Hand 5, and the Indians Shooting 2."])
    rebels = force(
        "bennington-rebels", R, "Stark's Militia", AMERICAN,
        "Stark's New Hampshire militia, with men from Massachusetts and Vermont, who surrounded Baum's redoubts "
        "and stormed them, then held off Breymann with Warner's fresh Continentals.",
        general(R, "Brigadier-General John Stark", 8),
        [bde(R, "Stark's Brigade", "Brigadier-General John Stark", 8,
             many(4, M, "New Hampshire Militia", "ferocious-charge-militia", "morale-4-militia")),
         bde(R, "Nichols's Regiment", "Colonel Moses Nichols", 8,
             many(3, M, "New Hampshire Militia", "ferocious-charge-militia", "morale-4-militia")),
         bde(R, "Simonds's Regiment (reinforcements)", "Colonel Benjamin Simonds", 8,
             many(3, M, "Massachusetts Militia", "ferocious-charge-militia", "morale-4-militia")),
         bde(R, "Herrick's Rangers", "Colonel Samuel Herrick", 8,
             many(4, M, "Vermont Militia", "ferocious-charge-militia", "morale-4-militia")),
         bde(R, "Warner's Regiment", "Colonel Seth Warner", 8, [
             *c(2, "Warner's Additional Continental Regiment", "first-fire-continentals"),
             *many(3, R.state, "Vermont Rangers", "morale-4-state"),
         ])],
        notes=["Stark leads his own brigade as the army's commander. The scenario allows the rebel commanders a "
               "Staff Rating of 9 if both players agree.",
               "The militia's Ferocious Charge counts only in the first round of a combat they charged into."])
    return battle(
        "bennington", "Bennington", "16 August 1777",
        "Burgoyne sent Baum's Brunswickers to seize horses and stores at Bennington. Stark's New England militia "
        "met them on the Walloomsac; while Baum entrenched on the hills, Stark's columns surrounded his scattered "
        "redoubts and stormed them in a single afternoon. Breymann's relief arrived as the fighting ended, and was "
        "driven off in turn by Stark and Warner's Continentals. Burgoyne lost nearly a thousand men.",
        book("Bennington", "Battle of Bennington"),
        [crown, rebels],
        {BRITISH: side("Friedrich Baum"), AMERICAN: side("John Stark")},
        art("https://upload.wikimedia.org/wikipedia/commons/9/98/The_Battle_of_Bennington_by_Don_Troiani.jpg",
            "The Battle of Bennington", "Don Troiani, for the National Guard",
            "https://commons.wikimedia.org/wiki/File:The_Battle_of_Bennington_by_Don_Troiani.jpg"))


# ─── Freeman's Farm, 19 September 1777 ────────────────────────────────────────────────────────

def freemans_farm():
    crown = force(
        "freemans-farm-crown", K, "Burgoyne's Army", BRITISH,
        "Burgoyne's three columns, advancing on Bemis Heights: Fraser's on the right, Hamilton's brigade in the "
        "centre that fought in Freeman's clearing all afternoon, and Riedesel's Germans, who came up at dusk.",
        general(K, None, BURGOYNE),
        [bde(K, "Fraser's Advanced Corps", "Brigadier-General Simon Fraser", 9, [
            u(K.line, "24th Foot"),
            u(K.grenadiers, "Grenadier Battalion"),
            u(K.light, "Light Infantry Battalion"),
        ]),
         bde(K, "Breymann's Reserve", "Lieutenant-Colonel Heinrich von Breymann", 8, [
             u(K.hessian_grenadiers, "Brunswick Grenadier Battalion"),
             u(K.hessian, "Brunswick Light Infantry Battalion"),
             u(K.jagers, "Brunswick Jägers"),
         ]),
         bde(K, "Hamilton's Brigade", "Brigadier-General James Inglis Hamilton", 8, [
             u(K.line, "9th Foot"), u(K.line, "20th Foot"), u(K.line, "21st Foot"), u(K.line, "62nd Foot"),
             *many(2, K.medium_art, "Royal Artillery"),
         ]),
         bde(K, "Riedesel's Column", None, RIEDESEL, [
             u(K.hessian, "Regiment von Rhetz"),
             u(K.hessian, "Regiment von Riedesel"),
             u(K.light_art, "Hesse-Hanau Artillery (Pausch)"),
         ])],
        notes=["Riedesel's column marched by the river road and reached the field only at dusk; the 47th Foot and "
               "the rest of his Germans stayed to guard the boats and baggage.",
               "Fraser is rated 9, as Rebellion! rates him at Hubbardton and Bemis Heights."],
        base=OURS_NOTES, portrait="burgoyne")
    rebels = force(
        "freemans-farm-rebels", R, "Gates's Left Wing", AMERICAN,
        "The troops Gates let Arnold send out from Bemis Heights: Morgan's riflemen and Dearborn's light infantry, "
        "then Poor's and Learned's brigades, who fought Hamilton's battalions for Freeman's clearing.",
        general(R, None, GATES),
        [bde(R, "Morgan's Corps", None, MORGAN, [
            *many(2, R.riflemen, "Morgan's Riflemen"),
            u(R.light, "Dearborn's Light Infantry"),
        ]),
         bde(R, "Poor's Brigade", "Brigadier-General Enoch Poor", 8, [
             u(R.continentals, "1st New Hampshire Regiment"),
             u(R.continentals, "2nd New Hampshire Regiment"),
             u(R.continentals, "3rd New Hampshire Regiment"),
             u(R.continentals, "2nd New York Regiment"),
             u(R.continentals, "4th New York Regiment"),
             u(R.continentals, "1st Canadian Regiment"),
             u(R.militia, "Cook's Connecticut Militia"),
             u(R.militia, "Latimer's Connecticut Militia"),
         ]),
         bde(R, "Learned's Brigade", "Brigadier-General Ebenezer Learned", 8, [
             u(R.continentals, "2nd Massachusetts Regiment"),
             u(R.continentals, "8th Massachusetts Regiment"),
             u(R.continentals, "9th Massachusetts Regiment"),
         ])],
        notes=["Arnold commanded the left wing and sent these troops out, but whether he was on the field himself "
               "is disputed; add him as a brigade commander of note if you like.",
               "Learned's brigade came out late in the afternoon."],
        base=OURS_NOTES, portrait="gates")
    return battle(
        "freemans-farm", "Freeman's Farm", "19 September 1777",
        "The first battle of Saratoga. Burgoyne advanced on the American lines at Bemis Heights in three columns; "
        "Morgan's riflemen met the centre at John Freeman's farm and shot down its officers. All afternoon Poor's "
        "Continentals and Hamilton's redcoats fought back and forth across the clearing, the British guns taken "
        "and retaken, until Riedesel's Germans came up on the American flank at dusk. Burgoyne held the field, "
        "but had lost six hundred men he could not replace.",
        [wiki("Battles of Saratoga"), wiki("Battle of Bemis Heights order of battle")],
        [crown, rebels],
        {BRITISH: side("John Burgoyne", "burgoyne"), AMERICAN: side("Horatio Gates", "gates")},
        ART.get("freemans-farm"))


# ─── Bemis Heights, 7 October 1777 ────────────────────────────────────────────────────────────

def bemis_heights():
    crown = force(
        "bemis-heights-crown", K, "Burgoyne's Reconnaissance in Force", BRITISH,
        "The fifteen hundred men Burgoyne led out into the wheatfield to probe the American left, and the Germans "
        "and redcoats holding the redoubts behind them.",
        general(K, "Lieutenant-General John Burgoyne", 8),
        [bde(K, "Fraser's Brigade", "Brigadier-General Simon Fraser", 9, [
            u(K.light, "British Light Infantry", "crack-light"),
            u(K.line, "24th Foot", "crack-line"),
            u(K.loyalist_light, "Scouts", "small-loyalist-light"),
        ]),
         bde(K, "Riedesel's Germans", None, RIEDESEL, [
             *many(2, K.hessian, "Hessian Battalion"),
             u(K.jagers, "Hessian Jägers"),
             u(K.medium_art, "Hessian 6-pounders"),
             u(K.heavy_art, "Hessian 12-pounders"),
             u(K.hessian_grenadiers, "Hessian Grenadiers (in Breymann's Redoubt)"),
             u(K.medium_art, "Hessian 6-pounders (in Breymann's Redoubt)"),
         ]),
         bde(K, "Phillips's Command", "Major-General William Phillips", 8, [
             u(K.grenadiers, "British Grenadiers", "crack-grenadiers"),
             u(K.line, "British Battalion (in Balcarres's Redoubt)", "crack-line"),
             u(K.medium_art, "Royal Artillery 6-pounders (in Balcarres's Redoubt)"),
             u(K.howitzer, "Royal Artillery Howitzers (in Balcarres's Redoubt)"),
         ])],
        notes=["Burgoyne has the scenario's Staff Rating of 8, not the 7 the list gives him.",
               "The British light infantry and grenadiers are the scenario's British Elite Infantry, and the scouts "
               "Small skirmishers with Marauders and no sharpshooting."],
        portrait="burgoyne")
    rebels = force(
        "bemis-heights-rebels", R, "Arnold's Attack", AMERICAN,
        "Morgan's riflemen and the brigades of Poor, Learned and Ten Broeck, who broke Burgoyne's line in the "
        "wheatfield and, led by Arnold, stormed Breymann's redoubt.",
        general(R, "Major-General Benedict Arnold", 9),
        [bde(R, "Morgan's Corps", None, MORGAN, [
            *many(2, R.riflemen, "Morgan's Rifles", "morale-3-riflemen"),
            u(R.light, "Dearborn's Light Infantry", "morale-3-continental-light"),
        ]),
         bde(R, "Poor's Brigade", "Brigadier-General Enoch Poor", 8, [
             u(R.continentals, "1st New Hampshire Continentals"),
             u(R.continentals, "2nd New Hampshire Continentals"),
             u(R.continentals, "3rd New Hampshire Continentals"),
             u(R.continentals, "2nd New York Continentals"),
             u(R.continentals, "4th New York Continentals"),
             *many(2, R.militia, "Connecticut Militia", "unreliable-militia"),
             u(R.medium_art, "State Artillery (6-pounder section)"),
         ]),
         bde(R, "Learned's Brigade", "Brigadier-General Ebenezer Learned", 8, [
             u(R.continentals, "2nd Massachusetts Continentals"),
             u(R.continentals, "8th Massachusetts Continentals"),
             u(R.continentals, "9th Massachusetts Continentals"),
             u(R.continentals, "1st Canadian Regiment"),
             u(R.medium_art, "State Artillery (6-pounders)"),
         ]),
         bde(R, "Ten Broeck's Militia", "Brigadier-General Abraham Ten Broeck", 8,
             many(3, R.militia, "Albany County Militia", "large-militia", "unreliable-militia"))],
        notes=["The scenario gives the command to Arnold, rated 9 and Aggressive: Gates stayed in camp. The list's "
               "Arnold is a brigade commander rated 8, so he's an Excellent general here.",
               "Morgan's riflemen and Dearborn's light infantry are Crack.",
               "Morgan was a colonel at Saratoga; the scenario names him a brigadier."],
        portrait="arnold")
    return battle(
        "bemis-heights", "Bemis Heights", "7 October 1777",
        "The second battle of Saratoga. Short of food and with no word of Clinton, Burgoyne led fifteen hundred men "
        "out to probe the American left. Morgan, Poor and Learned fell on them in a wheatfield and drove them back; "
        "Fraser was shot rallying his men, and Arnold, without a command, rode into the fight, led the storm of "
        "Breymann's redoubt and fell wounded. Ten days later Burgoyne surrendered his army at Saratoga.",
        book("Bemis Heights", "Battle of Bemis Heights"),
        [crown, rebels],
        {BRITISH: side("John Burgoyne", "burgoyne"), AMERICAN: side("Benedict Arnold", "arnold")},
        art("/art/battle-of-saratoga-gen-arnold-wounded-in-the-attack-on-th-3990851016-960.jpg",
            "General Arnold wounded in the attack on the Hessian redoubt", "after Alonzo Chappel",
            "https://commons.wikimedia.org/wiki/File:Battle_of_Saratoga_-_Gen._Arnold_wounded_in_the_attack_on_th_-_(3990851016).jpg",
            crop=[0, 0, 0, 10]))


# ─── Newport (Rhode Island), 29 August 1778 ───────────────────────────────────────────────────

def newport():
    BR = ("crack-line", "first-fire-line")
    HESS = ("large-hessian", "first-fire-hessian")
    CONT = ("first-fire-continentals",)
    MIL = ("large-militia", "unreliable-militia", "wavering-militia")
    LIGHT = ("small-continental-light", "sharpshooters-continental-light")
    crown = force(
        "newport-crown", K, "Pigot's Garrison", BRITISH,
        "The British and Anspach and Hessian regiments of the Newport garrison, who followed Sullivan's army up the "
        "island and attacked it on Quaker and Turkey Hills.",
        general(K, "Major-General Robert Pigot", 8),
        [bde(K, "Smith's Brigade", "Brigadier-General Francis Smith", 8, [
            u(K.line, "22nd Foot", *BR), u(K.line, "43rd Foot", *BR), u(K.line, "54th Foot", *BR),
            u(K.line, "Flank companies, 38th and 54th Foot", "small-line", *BR),
            u(K.loyalists, "Prince of Wales' American Regiment", "first-fire-loyalists"),
            u(K.loyalists, "King's American Regiment", "first-fire-loyalists"),
            u(K.medium_art, "Royal Artillery"),
        ]),
         bde(K, "Lossberg's Germans", "Major-General Friedrich Wilhelm von Lossberg", 8, [
             u(K.hessian, "1st Anspach Regiment", *HESS),
             u(K.hessian, "2nd Anspach Regiment", *HESS),
             u(K.hessian, "Garrison Regiment von Bunau", *HESS),
             u(K.hessian, "Garrison Regiment von Huyn", *HESS),
             u(K.hessian, "Fusilier Regiment von Ditfurth", *HESS),
             u(K.hessian, "Musketeer Regiment Landgraf", *HESS),
             u(K.jagers, "Jäger detachment"),
             u(K.medium_art, "Hesse-Cassel Artillery"),
         ])],
        notes=["This is the book's historical scenario; it also has one in which d'Estaing's French stay and "
               "Clinton's relief arrives in time.",
               "The Jäger detachment is a Tiny unit in the scenario, Small here."])
    rebels = force(
        "newport-rebels", R, "Sullivan's Army", AMERICAN,
        "Continentals, state regiments and New England militia falling back up Aquidneck Island after the French "
        "fleet sailed away; Greene's wing held the right, the 1st Rhode Island among them.",
        general(R, "Major-General John Sullivan", 8),
        [bde(R, "Greene's Wing", "Major-General Nathanael Greene", 8, [
            u(R.light, "Laurens's detachment", *LIGHT),
            u(R.continentals, "2nd Rhode Island Regiment", *CONT),
            u(R.continentals, "1st Canadian Regiment", *CONT),
            u(R.continentals, "Sherburne's Additional Regiment", *CONT),
            u(R.continentals, "Webb's Additional Regiment", *CONT),
            u(R.continentals, "Jackson's Additional Regiment", *CONT),
            u(R.state, "1st Rhode Island State Regiment"),
            u(R.state, "2nd Rhode Island State Regiment"),
            u(R.militia, "Jacob's Massachusetts Militia", *MIL),
            u(R.militia, "McIntosh's Massachusetts Militia", *MIL),
            u(R.medium_art, "Rhode Island 6-pounders"),
            u(R.medium_art, "Continental 12-pounders"),
            u(R.heavy_art, "Continental 18-pounders"),
        ]),
         bde(R, "Glover's Wing", "Brigadier-General John Glover", 8, [
             u(R.light, "Livingston's detachment", *LIGHT),
             u(R.continentals, "1st Rhode Island Regiment", *CONT),
             u(R.continentals, "1st Massachusetts Regiment", *CONT),
             u(R.continentals, "4th Massachusetts Regiment", *CONT),
             u(R.continentals, "13th Massachusetts Regiment", *CONT),
             u(R.continentals, "15th Massachusetts Regiment", *CONT),
             u(R.state, "Peabody's New Hampshire State Regiment"),
             u(R.militia, "Wade's Massachusetts Militia", *MIL),
             u(R.militia, "Taylor's Connecticut Militia", *MIL),
             u(R.light_art, "Massachusetts 4-pounders"),
             u(R.medium_art, "Massachusetts 12-pounders"),
         ])],
        notes=["Glover is Hesitant, as the core rules describe, commanding at a higher level than he was used to.",
               "The Continentals are Crack as well as First Fire; the list doesn't offer Crack."])
    return battle(
        "newport", "Newport", "29 August 1778",
        "Sullivan's army and d'Estaing's French fleet had come to retake Newport, but a storm scattered the fleet "
        "and the French sailed for Boston. Sullivan gave up the siege and fell back up Aquidneck Island; Pigot "
        "followed, and his British and Germans attacked the American lines on Quaker and Turkey Hills. Greene's "
        "wing held, and two nights later Sullivan's army slipped away to the mainland, just before Clinton arrived.",
        book("Newport", "Battle of Rhode Island"),
        [crown, rebels],
        {BRITISH: side("Robert Pigot"), AMERICAN: side("John Sullivan")},
        art("/art/battle-of-rhode-island-960.jpg", "The Siege of Rhode Island, from Mr. Brindley's House",
            "unknown engraver", "https://commons.wikimedia.org/wiki/File:Battle_of_Rhode_Island.jpg", "1779",
            crop=[2, 3, 2, 18]))


# ─── Camden, 16 August 1780 ───────────────────────────────────────────────────────────────────

def camden():
    crown = force(
        "camden-crown", K, "Cornwallis's Army", BRITISH,
        "Cornwallis's redcoats, Highlanders, provincials and British Legion, who met Gates's army on the road "
        "north of Camden at dawn and routed it.",
        general(K, None, CORNWALLIS),
        [bde(K, "Webster's Brigade", None, WEBSTER, [
            u(K.line, "23rd Foot", "large-line", "morale-3-line"),
            u(K.line, "33rd Foot", "large-line", "morale-3-line"),
            u(K.light, "Light Infantry", "small-light"),
        ]),
         bde(K, "Rawdon's Brigade", "Colonel Lord Rawdon", 9, [
             u(K.loyalists, "Volunteers of Ireland", "first-fire-loyalists"),
             u(K.loyalists, "Royal North Carolina Regiment", "first-fire-loyalists"),
             u(K.loyalists, "British Legion Infantry", "first-fire-loyalists"),
             u(K.loyalists, "Bryan's North Carolina Militia", "unreliable-loyalists", "morale-5-loyalists"),
             u(K.medium_art, "Royal Artillery 6-pounders"),
             u(K.light_art, "Royal Artillery 3-pounders"),
         ]),
         bde(K, "Tarleton's Reserve", "Lieutenant-Colonel Banastre Tarleton", 9, [
             u(K.loyalist_cav, "British Legion Cavalry", "large-loyalist-cav"),
             u(K.line, "1st Battalion, 71st Foot", "small-line", "morale-3-line"),
             u(K.line, "2nd Battalion, 71st Foot", "small-line", "morale-3-line"),
             u(K.medium_art, "Royal Artillery 6-pounders"),
         ])],
        notes=["Every British commander is rated 9, Tarleton too, above the list's 8 for him.",
               "Bryan's militia have Morale 6 and are Wavering as well as Unreliable."],
        portrait="cornwallis")
    rebels = force(
        "camden-rebels", R, "Gates's Grand Army", AMERICAN,
        "Gates's Maryland and Delaware Continentals and the Virginia and North Carolina militia, worn out by "
        "their march; the militia broke at the first volley, and de Kalb's Continentals fought on alone until they "
        "were overwhelmed.",
        general(R, None, GATES),
        [bde(R, "Smallwood's Brigade", "Brigadier-General William Smallwood", 9, [
            u(R.elite, "1st Maryland Continentals", "first-fire-elite-continentals"),
            u(R.continentals, "3rd Maryland Continentals", "first-fire-continentals"),
            u(R.continentals, "5th Maryland Continentals", "first-fire-continentals"),
            u(R.continentals, "7th Maryland Continentals", "first-fire-continentals"),
        ]),
         bde(R, "Gist's Brigade", "Brigadier-General Mordecai Gist", 9, [
             u(R.elite, "Delaware Continentals", "first-fire-elite-continentals"),
             u(R.continentals, "2nd Maryland Continentals", "first-fire-continentals"),
             u(R.continentals, "4th Maryland Continentals", "first-fire-continentals"),
             u(R.continentals, "6th Maryland Continentals", "first-fire-continentals"),
         ]),
         bde(R, "Caswell's North Carolinians", "Major-General Richard Caswell", 7, [
             u(R.militia, "Butler's Militia", "wavering-militia"),
             u(R.militia, "Rutherford's Militia", "wavering-militia"),
             u(R.militia, "Gregory's Militia", "wavering-militia"),
             *many(2, R.medium_art, "Continental 6-pounders"),
             u(R.light_art, "Continental 3-pounders"),
         ]),
         bde(R, "Stevens's Virginians", "Brigadier-General Edward Stevens", 7, [
             u(R.militia, "Stevens's Virginia Militia", "large-militia", "wavering-militia"),
             u(R.state, "Virginia State Regiment", "first-fire-state"),
             u(R.light, "North Carolina Light Infantry", "small-continental-light", "first-fire-continental-light"),
             u(R.light_art, "Continental 2-pounders"),
         ]),
         bde(R, "Armand's Legion", "Baron von Ottendorf", 7, [
             u(R.light, "Armand's Legion Infantry", "small-continental-light"),
             u(R.dragoons, "Armand's Legion Cavalry", "small-light-dragoons"),
             u(R.mounted_militia, "South Carolina Mounted Militia", "small-mounted-militia",
               "wavering-mounted-militia"),
         ])],
        notes=["Smallwood and Gist are rated 9, Gates and the rest 7.",
               "The Continentals are Crack too, which the list doesn't offer; the militia have Morale 6.",
               "Armand's Legion Infantry are a Tiny unit in the scenario, Small here.",
               "De Kalb commanded the Continentals on the field; the scenario leaves him out."],
        portrait="gates")
    return battle(
        "camden", "Camden", "16 August 1780",
        "Gates marched his half-starved army on Camden by night and ran into Cornwallis, marching the other way. "
        "At dawn the British regulars attacked; the Virginia and North Carolina militia facing them fled at the "
        "first volley, and Gates rode off with them. De Kalb's Maryland and Delaware Continentals fought on against "
        "the whole British army until de Kalb fell and Tarleton's dragoons broke them. It was the worst American "
        "defeat of the war.",
        book("Camden", "Battle of Camden"),
        [crown, rebels],
        {BRITISH: side("Charles, Earl Cornwallis", "cornwallis"), AMERICAN: side("Horatio Gates", "gates")},
        art("/art/battle-of-camden-death-of-de-kalb-nypl-hades-257486-em15410-960.jpg",
            "Battle of Camden: the death of de Kalb", "after Alonzo Chappel",
            "https://commons.wikimedia.org/wiki/File:Battle_of_Camden_-_death_of_De_Kalb_(NYPL_Hades-257486-EM15410).jpg",
            crop=[11, 4, 10, 30]))


# ─── Weitzel's Mill, 6 March 1781 ─────────────────────────────────────────────────────────────

def weitzels_mill():
    BR = ("ferocious-charge-line", "morale-3-line")
    MIL = ("small-militia", "unreliable-militia", "wavering-militia")
    crown = force(
        "weitzels-mill-crown", K, "Cornwallis's Advance", BRITISH,
        "Tarleton's Legion and Webster's and Leslie's brigades, sent to catch Williams's light troops at the ford "
        "on Reedy Fork.",
        general(K, None, CORNWALLIS),
        [bde(K, "Tarleton's Cavalry", None, TARLETON, [
            *many(3, K.loyalist_cav, "British Legion Cavalry", "small-loyalist-cav"),
            u(K.jagers, "Anspach-Bayreuth Jägers"),
        ]),
         bde(K, "Webster's Brigade", None, WEBSTER, [
             u(K.light, "Guards Light Infantry", "small-light", "ferocious-charge-light"),
             u(K.line, "23rd Foot", *BR),
             u(K.line, "33rd Foot", *BR),
             u(K.light_art, "Royal Artillery 3-pounders", "marauders-light-art"),
             u(K.medium_art, "Royal Artillery 6-pounders", "marauders-medium-art"),
         ]),
         bde(K, "Leslie's Brigade", "Major-General Alexander Leslie", 8, [
             u(K.line, "71st Foot", *BR),
             u(K.hessian, "Musketeer Regiment von Bose", "large-hessian", "first-fire-hessian"),
         ])],
        notes=["The British infantry are Elite 4+ as well, which the list doesn't offer line infantry.",
               "Tarleton's Staff Rating rises to 9 when he orders a charge.",
               "Every unit may use skirmish formation."],
        portrait="cornwallis")
    rebels = force(
        "weitzels-mill-rebels", R, "Williams's Light Corps", AMERICAN,
        "The light troops Greene kept between his army and Cornwallis: Howard's Continentals, Lee's Legion, "
        "Washington's dragoons and the Virginia riflemen, who held the ford long enough to get away.",
        general(R, "Colonel Otho Williams", 9),
        [bde(R, "Howard's Command", "Lieutenant-Colonel John Eager Howard", 8, [
            u(R.continentals, "Continental Light Infantry", "elite-4-continentals", "first-fire-continentals",
              "steady-continentals", "morale-3-continentals"),
            u(R.militia, "North Carolina Militia", *MIL),
            u(R.dragoons, "Washington's Dragoons", "morale-3-light-dragoons"),
        ]),
         bde(R, "Preston's Riflemen", "Colonel William Preston", 8, many(3, R.riflemen, "Virginia Rifles")),
         bde(R, "Campbell's Command", "Colonel William Campbell", 8, [
             u(R.riflemen, "Virginia Rifles"),
             u(R.militia, "North Carolina Militia", *MIL),
         ]),
         bde(R, "Lee's Legion", "Lieutenant-Colonel Henry Lee", 8, [
             u(R.light, "Lee's Legion Infantry", "small-continental-light", "sharpshooters-continental-light",
               "morale-3-continental-light"),
             u(R.light, "Lee's Legion Marksmen", "small-continental-light", "morale-3-continental-light"),
             u(R.dragoons, "Lee's Legion Dragoons", "morale-3-light-dragoons"),
         ])],
        notes=["Williams is rated 9 and his subordinates 8.",
               "Lee's Legion marksmen are a Tiny unit with Marauders in the scenario, Small here. The dragoons are "
               "Elite 4+ too.",
               "Every unit may use skirmish formation."])
    return battle(
        "weitzels-mill", "Weitzel's Mill", "6 March 1781",
        "In the weeks before Guilford Courthouse, Cornwallis tried to trap Greene's light troops under Otho "
        "Williams. He caught them at Weitzel's Mill on Reedy Fork; Webster's brigade forced the ford under the fire "
        "of the Virginia riflemen, but Williams drew his men off in good order.",
        book("Weitzel's Mill", "Battle of Wetzell's Mill"),
        [crown, rebels],
        {BRITISH: side("Charles, Earl Cornwallis", "cornwallis"), AMERICAN: side("Otho Williams")},
        ART.get("weitzels-mill"))


# ─── Eutaw Springs, 8 September 1781 ──────────────────────────────────────────────────────────

def eutaw_springs():
    LARGE_C = ("large-continentals", "first-fire-continentals")
    crown = force(
        "eutaw-springs-crown", K, "Stewart's Army", BRITISH,
        "The regulars and provincials left to hold South Carolina, camped by the springs; they were driven through "
        "their camp, but Marjoribanks's flank battalion and the Loyalists in the brick house held, and the "
        "redcoats rallied.",
        general(K, "Lieutenant-Colonel Alexander Stewart", 8),
        [bde(K, "Stewart's Brigade", "Lieutenant-Colonel Alexander Stewart", 8, [
            *foot(4, "3rd Foot", "first-fire-line"),
            u(K.medium_art, "Royal Artillery 6-pounders"),
            u(K.light_art, "Royal Artillery 3- and 4-pounders"),
        ]),
         bde(K, "Marjoribanks's Flank Battalion", "Major John Marjoribanks", 8,
             many(2, K.grenadiers, "Flank companies", "large-grenadiers")),
         bde(K, "Cruger's Loyalists", "Lieutenant-Colonel John Harris Cruger", 8, [
             u(K.loyalists, "1st DeLancey's", "small-loyalists", "first-fire-loyalists"),
             u(K.loyalists, "New Jersey Volunteers", "small-loyalists", "first-fire-loyalists"),
             u(K.loyalists, "New York Volunteers", "small-loyalists", "first-fire-loyalists"),
             u(K.loyalist_light, "Provincial Light Infantry", "first-fire-loyalist-light"),
             u(K.loyalist_cav, "Coffin's Dragoons", "marauders-loyalist-cav"),
         ]),
         bde(K, "Major Stewart's Veterans", "Major Charles Stewart", 8, [
             u(K.line, "63rd Foot", "first-fire-line"),
             *foot(2, "64th Foot", "first-fire-line"),
             u(K.line, "2nd Battalion, 84th Foot", "first-fire-line"),
         ])],
        notes=["Stewart leads his own brigade as the army's commander.",
               "The flank companies are the scenario's Elite British Infantry, Large with First Fire. The veteran "
               "battalions have Stamina 4."])
    rebels = force(
        "eutaw-springs-rebels", R, "Greene's Army", AMERICAN,
        "Greene's last army in the South: Marion's and Pickens's militia in front, the Maryland, Virginia and North "
        "Carolina Continentals behind, and Lee's and Washington's horse on the flanks.",
        general(R, None, GREENE),
        [bde(R, "Henderson's State Troops", "Colonel William Henderson", 8, [
            u(R.state, "South Carolina State Infantry", "first-fire-state"),
            u(R.mounted_militia, "South Carolina State Cavalry"),
        ]),
         bde(R, "Lee's Legion", "Lieutenant-Colonel Henry Lee", 8, [
             u(R.dragoons, "Lee's Legion Cavalry", "morale-3-light-dragoons"),
             u(R.light, "Lee's Legion Infantry", "sharpshooters-continental-light"),
         ]),
         bde(R, "Marion's Militia", "Brigadier-General Francis Marion", 8, [
             *many(5, R.militia, "South Carolina Militia"),
             *many(2, R.militia, "North Carolina Militia"),
             u(R.light_art, "Continental 3-pounders"),
         ]),
         bde(R, "Williams's Marylanders", "Colonel Otho Williams", 8, [
             u(R.continentals, "1st Maryland", *LARGE_C), u(R.continentals, "2nd Maryland", *LARGE_C),
         ]),
         bde(R, "Campbell's Virginians", "Lieutenant-Colonel Richard Campbell", 8, [
             u(R.continentals, "4th Virginia", *LARGE_C), u(R.continentals, "5th Virginia", *LARGE_C),
             u(R.medium_art, "Continental 6-pounders"),
         ]),
         bde(R, "Sumner's North Carolinians", "Brigadier-General Jethro Sumner", 8, [
             u(R.continentals, "1st North Carolina", *LARGE_C), u(R.continentals, "2nd North Carolina", *LARGE_C),
             u(R.continentals, "3rd North Carolina", *LARGE_C),
         ]),
         bde(R, "Washington's Reserve", "Lieutenant-Colonel William Washington", 8, [
             u(R.dragoons, "3rd Continental Light Dragoons", "morale-3-light-dragoons"),
             u(R.elite, "Kirkwood's Delaware Company", "first-fire-elite-continentals"),
         ])],
        notes=["The scenario puts all the militia under Marion, as the senior officer; on the day there were three "
               "commands.",
               "The South Carolina State Cavalry are the list's Mounted Militia at the scenario's stats: Hand-to-Hand "
               "5, Morale 5+.",
               "Kirkwood's Delawares have Marauders, and the Continentals' brigades Large units with First Fire."],
        portrait="greene")
    return battle(
        "eutaw-springs", "Eutaw Springs", "8 September 1781",
        "The last great battle in the South. Greene attacked Stewart's camp at Eutaw Springs and his Continentals "
        "drove the redcoats back through their tents, but there the hungry men fell to plundering the camp. "
        "Marjoribanks's flank battalion held in a thicket and Loyalists fired from a brick house, and Stewart's "
        "counter-attack drove the Americans off. Stewart held the field, but fell back to Charleston days later.",
        book("Eutaw Springs", "Battle of Eutaw Springs"),
        [crown, rebels],
        {BRITISH: side("Alexander Stewart"), AMERICAN: side("Nathanael Greene", "greene")},
        art("/art/battle-of-eutaw-springs-nypl-hades-254180-478749-960.jpg", "The Battle of Eutaw Springs",
            "after Alonzo Chappel",
            "https://commons.wikimedia.org/wiki/File:Battle_of_Eutaw_Springs_(NYPL_Hades-254180-478749).jpg"))


# ─── Gloucester Point, 3 October 1781 ─────────────────────────────────────────────────────────

def gloucester_point():
    crown = force(
        "gloucester-point-crown", K, "Tarleton's Foragers", BRITISH,
        "Tarleton's British Legion and a troop of the 17th Light Dragoons, covering Simcoe's Queen's Rangers and "
        "a train of wagons foraging out from Gloucester.",
        general(K, "Lieutenant-Colonel Banastre Tarleton", 8),
        [bde(K, "Tarleton's Legion", None, TARLETON, [
            *many(4, K.loyalist_cav, "British Legion Dragoons"),
            u(K.medium_art, "Royal Artillery (9-pounders)"),
        ]),
         bde(K, "Shank's Command", "Captain David Shank", 8, [
             *many(2, K.dragoons, "17th Light Dragoons (detachment)", "morale-4-light-dragoons"),
             *many(3, K.loyalists, "Queen's Rangers Infantry"),
         ]),
         bde(K, "23rd Foot Light Company (reinforcements)", None, 8,
             foot(2, "23rd Foot, Light Company", "crack-line"))],
        notes=["Tarleton is Aggressive, and leads his own brigade as the army's commander.",
               "The light company of the 23rd enters from Gloucester Point during the game."],
        missing=[("Wagon", "The foraging train the dragoons are covering, placed on the table by the scenario")],
        portrait="tarleton")
    french = force(
        "gloucester-point-french", F, "Lauzun's Legion", FRENCH,
        "The hussars and infantry of Lauzun's Legion, the French force blockading Gloucester, who met Tarleton's "
        "dragoons on the road and charged them.",
        general(F, "Colonel the Duc de Lauzun", 8),
        [bde(F, "Lauzun's Hussars", None, LAUZUN, many(6, F.hussars, "Lauzun's Hussars")),
         bde(F, "Dillon's Infantry", "Colonel-en-second Robert Dillon", 8,
             many(4, F.fusiliers, "Lauzun's Legion Infantry"))],
        notes=["Lauzun commands the Virginia militia too, and is Aggressive. The scenario has him as the general of "
               "both; here the militia are a force of their own, on the list of the Rebels.",
               "The hussars fight with Spears as well as sabres."],
        portrait="lauzun")
    rebels = force(
        "gloucester-point-rebels", R, "Mercer's Virginia Militia", AMERICAN,
        "The Virginia militia, many of them old Continentals, whose volleys stopped Tarleton's pursuit of Lauzun's "
        "hussars.",
        general(R, "Lieutenant-Colonel John Francis Mercer", 8),
        [bde(R, "Mercer's Militia", "Lieutenant-Colonel John Francis Mercer", 8,
             many(4, R.militia, "Virginia Militia", "unreliable-militia", "morale-4-militia"))],
        notes=["One of the militia units may be fielded as Riflemen.",
               "The militia are veterans: Hand-to-Hand 6 and Morale 4+, but still Unreliable."])
    return battle(
        "gloucester-point", "Gloucester Point", "3 October 1781",
        "Across the York River from Yorktown, Tarleton's dragoons were covering a foraging party out of Gloucester "
        "when they met Lauzun's Legion on the road. Lauzun's hussars charged; Tarleton was unhorsed in the mêlée, "
        "and when his men chased the hussars back, the volleys of Mercer's Virginia militia sent them back to their "
        "lines. Gloucester was blockaded for the rest of the siege.",
        book("Gloucester Point", "Siege of Yorktown"),
        [crown, french, rebels],
        {BRITISH: side("Banastre Tarleton", "tarleton"), FRENCH: side("Duc de Lauzun", "lauzun"),
         AMERICAN: side("John Francis Mercer")},
        ART.get("gloucester-point"))


# ─── Long Island, 27 August 1776 ──────────────────────────────────────────────────────────────

def long_island():
    howe = force(
        "long-island-howe", K, "Howe's Flanking Column", BRITISH,
        "The column Howe and Clinton led through the night to the unguarded Jamaica Pass: light infantry and "
        "dragoons in front, then the grenadiers and Highlanders of Cornwallis's reserve and the brigades of the "
        "first and second lines, which came down behind the American outer line.",
        general(K, None, HOWE),
        [bde(K, "Leslie's Light Infantry", "Brigadier-General Alexander Leslie", 8, [
            u(K.light, "1st Battalion Light Infantry"),
            u(K.light, "2nd Battalion Light Infantry"),
            u(K.light, "3rd Battalion Light Infantry"),
            u(K.dragoons, "16th Light Dragoons"),
            u(K.dragoons, "17th Light Dragoons"),
        ]),
         bde(K, "Cornwallis's Reserve", None, CORNWALLIS, [
             u(K.grenadiers, "1st Battalion Grenadiers"),
             u(K.grenadiers, "2nd Battalion Grenadiers"),
             u(K.grenadiers, "3rd Battalion Grenadiers"),
             u(K.grenadiers, "4th Battalion Grenadiers"),
             u(K.line, "33rd Foot"),
             u(K.line, "42nd Foot (Royal Highland)"),
         ]),
         bde(K, "Robertson's 1st Brigade", "Major-General James Robertson", 8,
             [u(K.line, f"{r} Foot") for r in ("4th", "15th", "27th", "45th")]),
         bde(K, "Pigot's 2nd Brigade", "Major-General Robert Pigot", 8,
             [u(K.line, f"{r} Foot") for r in ("5th", "28th", "35th", "49th")]),
         bde(K, "Smith's 5th Brigade", "Brigadier-General Francis Smith", 8,
             [u(K.line, f"{r} Foot") for r in ("22nd", "43rd", "63rd")]),
         bde(K, "Jones's 3rd Brigade", "Major-General Valentine Jones", 8,
             [u(K.line, f"{r} Foot") for r in ("10th", "37th", "38th", "52nd")]),
         bde(K, "Erskine's 7th Brigade", "Brigadier-General William Erskine", 8, [
             u(K.line, "1st Battalion, 71st Foot"),
             u(K.line, "2nd Battalion, 71st Foot"),
         ]),
         bde(K, "Royal Artillery", "Brigadier-General Samuel Cleaveland", 8,
             many(3, K.medium_art, "Royal Artillery"))],
        notes=["Clinton led the column's van and Percy its second line; Rebellion! has Clinton as a commander of "
               "note, rated 8, if you'd rather he led a brigade.",
               "The order of battle gives the artillery only as a whole: three batteries is our estimate."],
        base=OURS_NOTES, portrait="howe")
    grant = force(
        "long-island-grant", K, "Grant's Column", BRITISH,
        "The two brigades and the marines that pressed Stirling along the Gowanus Road by the bay, holding the "
        "American right in place while Howe's column came round behind it.",
        general(K, "Major-General James Grant", 8),
        [bde(K, "Grant's 4th Brigade", "Major-General James Grant", 8,
             [u(K.line, f"{r} Foot") for r in ("17th", "40th", "46th", "55th")]),
         bde(K, "Agnew's 6th Brigade", "Brigadier-General James Agnew", 8,
             [u(K.line, f"{r} Foot") for r in ("23rd", "44th", "57th", "64th")]),
         bde(K, "Royal Marines", None, 8, many(2, K.line, "Royal Marines"))],
        notes=["Grant leads his own brigade as the column's commander.",
               "The two thousand marines were landed in the morning to support Grant: two units here."],
        base=OURS_NOTES)
    hessians = force(
        "long-island-hessians", K, "De Heister's Hessians", BRITISH,
        "The Hessian brigades that stormed the Flatbush Pass when Howe's guns signalled that his column was in "
        "the Americans' rear.",
        general(K, "Lieutenant-General Leopold von Heister", 8),
        [bde(K, "Mirbach's Brigade", "Major-General Werner von Mirbach", 8, [
            u(K.hessian, "Regiment Knyphausen"), u(K.hessian, "Regiment Rall"), u(K.hessian, "Regiment Lossberg"),
        ]),
         bde(K, "Stirn's Brigade", "Major-General Johann Daniel von Stirn", 8, [
             u(K.hessian, "Regiment Donop"), u(K.hessian, "Regiment Mirbach"),
             u(K.hessian, "Regiment Erbprinz"),
         ]),
         bde(K, "Donop's Grenadiers", "Colonel Carl von Donop", 8, [
             u(K.hessian_grenadiers, "Grenadier Battalion von Bloch"),
             u(K.hessian_grenadiers, "Grenadier Battalion von Minnigerode"),
             u(K.hessian_grenadiers, "Grenadier Battalion von Linsingen"),
             u(K.jagers, "Feldjäger Corps"),
         ])],
        notes=["Lossberg's brigade stayed on Staten Island."],
        base=OURS_NOTES)
    rebels = force(
        "long-island-rebels", R, "Putnam's Command on Long Island", AMERICAN,
        "The Continentals, state troops and militia holding the wooded Heights of Guan in front of the Brooklyn "
        "lines: Stirling's men on the right, by the bay, and Sullivan's at the passes, all of them turned by the "
        "march through Jamaica Pass.",
        general(R, "Major-General Israel Putnam", 8),
        [bde(R, "Stirling's Brigade", "Brigadier-General William Alexander, Lord Stirling", 8, [
            u(R.elite, "1st Maryland Regiment"),
            u(R.elite, "1st Delaware Regiment"),
            *many(2, R.riflemen, "Pennsylvania State Rifle Regiment"),
            u(R.state, "Pennsylvania State Battalion of Musketry"),
            u(R.militia, "Lutz's Pennsylvania Militia", "small-militia"),
            u(R.militia, "Kachlein's Pennsylvania Militia", "small-militia"),
            u(R.militia, "Hay's Pennsylvania Militia", "small-militia"),
        ]),
         bde(R, "Parsons's Brigade", "Brigadier-General Samuel Holden Parsons", 8,
             [u(R.continentals, f"{r} Continental Regiment") for r in ("10th", "17th", "20th", "21st", "22nd")]),
         bde(R, "Nixon's Brigade", "Brigadier-General John Nixon", 8, [
             u(R.riflemen, "1st Pennsylvania Regiment (Hand's Riflemen)"),
             *[u(R.continentals, f"{r} Continental Regiment") for r in ("4th", "7th", "9th", "11th", "12th")],
         ]),
         bde(R, "Heard's Brigade", "Brigadier-General Nathaniel Heard", 8, [
             u(R.state, "New Jersey State Troops"),
             u(R.militia, "Johnston's New Jersey Militia"),
             u(R.militia, "Martin's New Jersey Militia"),
             u(R.militia, "Newcomb's New Jersey Militia"),
             u(R.militia, "Van Cortlandt's New Jersey Militia"),
         ]),
         bde(R, "Scott's Brigade", "Brigadier-General John Morin Scott", 8, [
             u(R.militia, "Lasher's New York Militia", "large-militia"),
             u(R.state, "Malcolm's New York Levies"),
             u(R.militia, "Drake's New York Militia"),
             u(R.militia, "Humphrey's New York Militia"),
         ]),
         bde(R, "Wadsworth's Connecticut Battalions", "Brigadier-General James Wadsworth", 8, [
             u(R.state, "Silliman's Battalion"), u(R.state, "Sage's Battalion"), u(R.state, "Chester's Battalion"),
         ]),
         bde(R, "McDougall's Brigade", "Brigadier-General Alexander McDougall", 8, [
             u(R.continentals, "19th Continental Regiment"),
         ])],
        notes=["Putnam commanded on Long Island and Sullivan the outer line; Washington crossed over from Manhattan "
               "during the battle.",
               "The 1st Maryland and 1st Delaware are the list's Elite Continentals, as the Maryland 400's stand "
               "earned them."],
        base=OURS_NOTES,
        missing=[("Continental Artillery", "The order of battle gives Knox's artillery only for the whole army")])
    return battle(
        "long-island", "Long Island", "27 August 1776",
        "Howe landed on Long Island with twenty thousand men to take New York. The Americans held the wooded "
        "heights in front of Brooklyn, but left the Jamaica Pass on their far left all but unguarded. Through the "
        "night Howe and Clinton marched round it; at dawn, as Grant and the Hessians attacked in front, the column "
        "fell on the Americans' rear and rolled up their line. Stirling's Marylanders charged again and again to "
        "let the rest escape, and two nights later Washington ferried his army across to Manhattan.",
        [wiki("Battle of Long Island order of battle"), wiki("Battle of Long Island")],
        [howe, grant, hessians, rebels],
        {BRITISH: side("William Howe", "howe"), AMERICAN: side("Israel Putnam")},
        ART.get("long-island"))


# ─── Trenton, 26 December 1776 ────────────────────────────────────────────────────────────────

def trenton():
    hessians = force(
        "trenton-hessians", K, "Rall's Brigade", BRITISH,
        "The three Hessian regiments wintering at Trenton, with their guns, a company of jägers and a few British "
        "dragoons, surprised in the snow on the morning after Christmas.",
        general(K, "Colonel Johann Rall", 7),
        [bde(K, "Grenadier Regiment Rall", "Lieutenant-Colonel Balthasar Brethauer", 7, [
            u(K.hessian, "Grenadier Regiment Rall"),
            *many(2, K.light_art, "Hessian Artillery (3-pounders)"),
            u(K.dragoons, "16th Light Dragoons (detachment)", "small-light-dragoons"),
        ]),
         bde(K, "Fusilier Regiment von Lossberg", "Lieutenant-Colonel Franz Scheffer", 7, [
             u(K.hessian, "Fusilier Regiment von Lossberg"),
             *many(2, K.light_art, "Hessian Artillery (3-pounders)"),
         ]),
         bde(K, "Fusilier Regiment von Knyphausen", "Major Friedrich von Dechow", 7, [
             u(K.hessian, "Fusilier Regiment von Knyphausen"),
             *many(2, K.light_art, "Hessian Artillery (3-pounders)"),
             u(K.jagers, "Jägers"),
         ])],
        notes=["Each regiment's acting commander leads it as a brigade, with a section of its guns.",
               "The Hessian commanders are rated 7 here, as they were taken by surprise."],
        base=OURS_NOTES)
    rebels = force(
        "trenton-rebels", R, "Washington's Army", AMERICAN,
        "The Continentals Washington took across the icy Delaware on Christmas night, who came into Trenton in two "
        "columns, Greene's down the Pennington road and Sullivan's by the river.",
        general(R, None, WASHINGTON),
        [bde(R, "Stephen's Brigade", "Brigadier-General Adam Stephen", 8, [
            u(R.continentals, "4th Virginia Regiment"),
            u(R.continentals, "5th Virginia Regiment", "small-continentals"),
            u(R.continentals, "6th Virginia Regiment"),
        ]),
         bde(R, "Stirling's Brigade", "Brigadier-General William Alexander, Lord Stirling", 8, [
             u(R.continentals, "1st Virginia Regiment"),
             u(R.elite, "1st Delaware Regiment", "small-elite-continentals"),
             u(R.continentals, "3rd Virginia Regiment"),
             u(R.riflemen, "1st Pennsylvania Rifle Regiment"),
         ]),
         bde(R, "Mercer's Brigade", "Brigadier-General Hugh Mercer", 8, [
             u(R.continentals, "20th Connecticut Regiment"),
             u(R.elite, "1st Maryland Regiment"),
             u(R.continentals, "5th Massachusetts Regiment", "small-continentals"),
             u(R.state, "Bradley's Battalion, Connecticut State Troops"),
             u(R.riflemen, "Maryland and Virginia Rifle Regiment"),
         ]),
         bde(R, "Fermoy's Brigade", "Brigadier-General Matthias Alexis de Fermoy", 8, [
             u(R.riflemen, "1st Pennsylvania Regiment (Hand's Riflemen)"),
             u(R.continentals, "German Battalion"),
         ]),
         bde(R, "Glover's Brigade", "Colonel John Glover", 8, [
             u(R.continentals, "14th (Marblehead) Regiment"),
             u(R.continentals, "3rd Massachusetts Regiment"),
             u(R.continentals, "19th Connecticut Regiment"),
             u(R.continentals, "23rd Continental Regiment"),
             u(R.continentals, "26th Continental Regiment"),
         ]),
         bde(R, "Sargent's Brigade", "Colonel Paul Dudley Sargent", 8, [
             u(R.continentals, "16th Continental Regiment"),
             u(R.continentals, "Ward's Connecticut Regiment"),
             u(R.state, "6th Battalion, Connecticut State Troops"),
             u(R.continentals, "13th Continental Regiment"),
             u(R.continentals, "1st New York Regiment"),
             u(R.continentals, "3rd New York Regiment"),
         ]),
         bde(R, "St Clair's Brigade", "Brigadier-General Arthur St Clair", 8, [
             u(R.continentals, "5th Continental Regiment"),
             u(R.continentals, "8th Continental Regiment"),
             u(R.continentals, "2nd Continental Regiment"),
             u(R.continentals, "15th Continental Regiment"),
         ]),
         bde(R, "Knox's Artillery", "Colonel Henry Knox", 8, [
             u(R.light_art, "New York Company of Continental Artillery (Baumann)"),
             u(R.light_art, "Massachusetts Company of Continental Artillery (Sargent)"),
             u(R.light_art, "New York State Company of Artillery (Hamilton)"),
             u(R.light_art, "Eastern Company, New Jersey State Artillery"),
             u(R.light_art, "Western Company, New Jersey State Artillery"),
             u(R.light_art, "2nd Company, Pennsylvania State Artillery"),
             u(R.light_art, "2nd Company, Philadelphia Associators"),
             u(R.dragoons, "Philadelphia Troop of Light Horse", "small-light-dragoons"),
         ])],
        notes=["Greene's division was Stephen's, Stirling's, Mercer's and Fermoy's brigades, Sullivan's Glover's, "
               "Sargent's and St Clair's; Knox's companies marched with both.",
               "Regiments under 150 men are Small units. Stryker has the 6th Connecticut State Troops staying on "
               "the far bank."],
        base=OURS_NOTES, portrait="washington")
    return battle(
        "trenton", "Trenton", "26 December 1776",
        "After the loss of New York, with his army melting away as enlistments ran out, Washington crossed the "
        "ice-choked Delaware on Christmas night with 2,400 men. In the morning his two columns came into Trenton "
        "from north and west, their guns commanding the streets. Rall's Hessians tried to form and counter-attack, "
        "but Rall fell and his regiments were surrounded in an orchard and forced to surrender: two thirds of the "
        "brigade were taken.",
        [wiki("Battle of Trenton order of battle"), wiki("Battle of Trenton")],
        [rebels, hessians],
        {AMERICAN: side("George Washington", "washington"), BRITISH: side("Johann Rall")},
        ART.get("trenton"))


# ─── Kings Mountain, 7 October 1780 ───────────────────────────────────────────────────────────

def kings_mountain():
    LOY = ("unreliable-loyalists",)
    loyalists = force(
        "kings-mountain-loyalists", K, "Ferguson's Loyalists", BRITISH,
        "Ferguson's Carolina Loyalist militia and his hundred red-coated provincials, camped on the ridge of Kings "
        "Mountain without a fortification, who charged down it three times with the bayonet.",
        general(K, "Major Patrick Ferguson", 8),
        [bde(K, "Ferguson's Command", "Major Patrick Ferguson", 8, [
            u(K.loyalist_light, "American Volunteers (provincials)", "small-loyalist-light"),
            *many(3, K.loyalists, "Carolina Loyalist Militia", *LOY),
        ]),
         bde(K, "De Peyster's Command", "Captain Abraham de Peyster", 8,
             many(4, K.loyalists, "Carolina Loyalist Militia", *LOY))],
        notes=["Ferguson was the only British regular on the field: the provincials came from New York, New Jersey "
               "and Connecticut.",
               "The Loyalist militia are the list's Loyalist Infantry with the Unreliable rule; one unit to some 150 "
               "men."],
        base=OURS_NOTES)
    rebels = force(
        "kings-mountain-rebels", R, "The Overmountain Men", AMERICAN,
        "The backwoods militia of the Watauga and Holston, Virginia and the Carolinas, rifles in hand, who "
        "surrounded the mountain in eight detachments and fought their way up it from tree to tree.",
        general(R, "Colonel William Campbell", 8),
        [bde(R, "Campbell's and Sevier's Men", "Colonel William Campbell", 8, [
            *many(2, R.riflemen, "Campbell's Virginians"),
            *many(2, R.riflemen, "Sevier's Watauga Men"),
        ]),
         bde(R, "Shelby's Wing", "Colonel Isaac Shelby", 8, [
             *many(2, R.riflemen, "Shelby's Holston Men"),
             u(R.militia, "Williams's South Carolina Militia"),
             u(R.militia, "Lacey's South Carolina Militia"),
         ]),
         bde(R, "Cleveland's Wing", "Colonel Benjamin Cleveland", 8, [
             *many(2, R.riflemen, "Cleveland's Wilkes County Men"),
             u(R.riflemen, "McDowell's Burke County Men"),
             u(R.riflemen, "Winston's Surry County Men"),
             u(R.militia, "Hambright's Lincoln County Militia"),
         ])],
        notes=["The colonels chose Campbell to command, but agreed to act in council, and once the fighting began "
               "each detachment fought on its own.",
               "The over-mountain men are the list's Riflemen; the Carolina militia who joined them are Militia."],
        base=OURS_NOTES)
    return battle(
        "kings-mountain", "Kings Mountain", "7 October 1780",
        "Ferguson had threatened to lay waste the settlements beyond the mountains, and their militia came over "
        "the mountains to find him. They caught his Loyalists camped on the ridge of Kings Mountain, surrounded it "
        "and climbed it from every side, firing from behind trees and rocks; three bayonet charges drove them down, "
        "and three times they came back. Ferguson was shot from his horse and his men surrendered, every one of "
        "them killed or taken. Cornwallis gave up his invasion of North Carolina.",
        [wiki("Battle of Kings Mountain")],
        [rebels, loyalists],
        {AMERICAN: side("William Campbell"), BRITISH: side("Patrick Ferguson")},
        ART.get("kings-mountain"))


# ─── Yorktown: the redoubts, 14 October 1781 ──────────────────────────────────────────────────

def yorktown_redoubts():
    crown = force(
        "yorktown-redoubts-crown", K, "The Redoubts' Garrisons", BRITISH,
        "The British and German garrisons of Redoubts 9 and 10, the two outworks in front of the Yorktown lines, "
        "behind their abatis and ditches.",
        general(K, None, CORNWALLIS),
        [bde(K, "Redoubt No. 10", "Major Patrick Campbell", 8, [
            u(K.line, "British garrison", "small-line"),
        ]),
         bde(K, "Redoubt No. 9", None, 8, [
             u(K.line, "British garrison", "small-line"),
             u(K.hessian, "German garrison", "small-hessian"),
         ])],
        notes=["Seventy men held Redoubt No. 10 and 120 British and Germans No. 9: one Small unit to some 60-70 "
               "men here, as this is a fight of a few hundred.",
               "The redoubts were ringed with abatis and ditches: the attackers must hack through before they can "
               "charge."],
        base=OURS_NOTES, portrait="cornwallis")
    french = force(
        "yorktown-redoubts-french", F, "Deux-Ponts's Column", FRENCH,
        "Four hundred grenadiers and chasseurs of the Royal Deux-Ponts and Gâtinais regiments, who stormed Redoubt "
        "No. 9 under fire as they cut through its abatis.",
        general(F, "Major-General the Baron de Vioménil", 8),
        [bde(F, "Deux-Ponts's Column", "Colonel Guillaume, Comte de Deux-Ponts", 8, [
            u(F.grenadiers, "Grenadiers, Royal Deux-Ponts", "small-grenadiers"),
            u(F.chasseurs, "Chasseurs, Royal Deux-Ponts"),
            u(F.grenadiers, "Grenadiers, Gâtinais", "small-grenadiers"),
            u(F.chasseurs, "Chasseurs, Gâtinais"),
        ])],
        notes=["The French attack began with a feint against the Fusiliers' redoubt."],
        base=OURS_NOTES)
    rebels = force(
        "yorktown-redoubts-rebels", R, "Hamilton's Column", AMERICAN,
        "Four hundred of Lafayette's light infantry under Alexander Hamilton, who took Redoubt No. 10 with the "
        "bayonet, their muskets unloaded, while Laurens cut off its rear.",
        general(R, None, LAFAYETTE),
        [bde(R, "Hamilton's Column", "Lieutenant-Colonel Alexander Hamilton", 8, [
            u(R.light, "Gimat's Battalion", "small-continental-light"),
            u(R.light, "Hamilton's Battalion (Fish)", "small-continental-light"),
            u(R.light, "Laurens's detachment", "small-continental-light"),
        ])],
        notes=["Washington ordered the attack made with cold steel alone: no musket was loaded until the men were "
               "inside the redoubt."],
        base=OURS_NOTES, portrait="lafayette")
    return battle(
        "yorktown-redoubts", "Yorktown Redoubts", "14 October 1781",
        "By mid-October the allied trenches had crept to within 150 yards of Cornwallis's lines at Yorktown, but "
        "two redoubts by the river blocked the second parallel. On a moonless night the French stormed Redoubt "
        "No. 9 and Hamilton's light infantry Redoubt No. 10, both at the point of the bayonet. With the redoubts "
        "taken, the allied guns could rake the whole British line, and five days later Cornwallis surrendered.",
        [wiki("Siege of Yorktown"), wiki("Siege of Yorktown order of battle")],
        [crown, french, rebels],
        {BRITISH: side("Charles, Earl Cornwallis", "cornwallis"), FRENCH: side("Baron de Vioménil"),
         AMERICAN: side("Marquis de Lafayette", "lafayette")},
        ART.get("yorktown-redoubts"))


if __name__ == "__main__":
    for b in (long_island(), trenton(), princeton(), hubbardton(), bennington(), freemans_farm(), bemis_heights(),
              newport(), camden(), kings_mountain(), weitzels_mill(), eutaw_springs(), gloucester_point(),
              yorktown_redoubts()):
        write(b)
