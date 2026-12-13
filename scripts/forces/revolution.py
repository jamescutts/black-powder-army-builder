"""
Writes the forces of ten battles of the American War of Independence (src/data/battles/<id>.json) from the orders
of battle in Black Powder Epic Battles: Revolution!'s scenarios (pp. 207-247), built from that book's British and
Continental lists (scripts/lists/epic_battles_revolution.py).

    python3 scripts/forces/revolution.py && npm run check:forces

The scenarios give each brigade's units and its commander's Staff Rating, so the ratings are the book's, not ours;
where a rating changes during the game the starting one is used and a note says when it changes. Where the
scenario's general also leads a brigade, he is both the army's general (free) and that brigade's commander.
Upgrades the lists don't offer (a Tiny militia unit, First Fire on militia, Crack on line infantry and the like) are
noted on the force. Summaries are our own words.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lists"))
from awi_portraits import PORTRAITS, key_for  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "src" / "data" / "battles"
BOOK = "Black Powder Epic Battles: Revolution! (Warlord Games)"
RATINGS = "Staff Ratings are the scenario's."
CAMPAIGN = "american-revolution"
BRITISH, AMERICAN = "British", "American"

RATED = {9: "Excellent Commander (Staff Rating 9)", 8: "Average Commander (Staff Rating 8)",
         7: "Poor Commander (Staff Rating 7)", 6: "Idiot Commander (Staff Rating 6)"}
# The books' Commanders of Note, as the lists name them
CORNWALLIS = "Lieutenant-General Charles, Earl Cornwallis (Staff Rating 9)"
HOWE = "Lieutenant-General Sir William Howe (Staff Rating 9)"
TARLETON = "Colonel Banastre Tarleton (Staff Rating 8)"
WASHINGTON = "General George Washington (Staff Rating 7-9, rolled)"
MORGAN = "Brigadier-General Daniel Morgan (Staff Rating 9)"


# ─── The lists' units ──────────────────────────────────────────────────────────────────────────

class B:
    """The British list (ebr-british)"""
    nation, brigade, cinc, cmd = "ebr-british", "ebb-brigade", "ebb-cinc", "ebb-commander"
    guards, grenadiers, line, light = "ebb-guards", "ebb-grenadiers", "ebb-line", "ebb-light"
    highlanders, loyalist, loyalist_rifles = "ebb-highlanders", "ebb-loyalist", "ebb-loyalist-rifles"
    loyalist_militia, hessian, hessian_grenadiers, jagers = ("ebb-loyalist-militia", "ebb-hessian",
                                                             "ebb-hessian-grenadiers", "ebb-jagers")
    light_cav, tiny_cav, loyalist_cav, mounted_rifles = ("ebb-light-cav", "ebb-light-cav-tiny", "ebb-loyalist-cav",
                                                         "ebb-mounted-rifles")
    light_art, medium_art, howitzer = "ebb-light-art", "ebb-medium-art", "ebb-howitzer"
    STEADY, ELITE_LI, FIRST_FIRE = "upgrade-to-steady-line", "upgrade-to-elite-4-light", "upgrade-to-first-fire-loyalist"
    NOT_WAVERING = "remove-wavering-loyalist-militia"
    FEROCIOUS_CAV, FEROCIOUS_HIGHLANDERS = "upgrade-to-ferocious-charge-light-cav", "upgrade-to-ferocious-charge-highlanders"


class C:
    """The Continental list (ebr-continental)"""
    nation, brigade, cinc, cmd = "ebr-continental", "ebc-brigade", "ebc-cinc", "ebc-commander"
    elite, continental, light, state = "ebc-elite", "ebc-continental", "ebc-light", "ebc-state"
    militia, riflemen = "ebc-militia", "ebc-riflemen"
    light_cav, tiny_cav, mounted_militia = "ebc-light-cav", "ebc-light-cav-tiny", "ebc-mounted-militia"
    light_art, medium_art = "ebc-light-art", "ebc-medium-art"
    NOT_WAVERING, VALIANT = "remove-wavering-militia", "upgrade-to-valiant-continental"


# ─── Building blocks ───────────────────────────────────────────────────────────────────────────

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
    """A brigade led by `commander` (a name, or None for an unnamed one) at Staff Rating `r` (or a famous general's
    variant label)"""
    c = {"variant": rating(r)}
    if commander:
        c["name"] = commander
    return {"type": L.brigade, "name": name, "commander": c, "units": units}


def general(L, name, r):
    d = {"unit": L.cinc, "variant": rating(r)}
    if name:
        d["name"] = name
    return [d]


def force(fid, L, name, side, summary, command, brigades, notes=(), missing=(), portrait=None):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*notes, RATINGS]}
    # The general's portrait, where we have one of the man the force's command names
    portrait = portrait or key_for(command[0].get("name") if command else None)
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def side(commander, portrait=None):
    d = {"commander": commander}
    portrait = portrait or key_for(commander)
    if portrait:
        d["portrait"] = PORTRAITS[portrait]
    return d


def battle(bid, name, date, summary, scenario, wiki, forces, sides, art=None):
    d = {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN}
    if art:
        d["art"] = art
    d["sides"] = sides
    d["summary"] = summary
    d["sources"] = [{"label": f"{BOOK}, {scenario}"},
                    {"label": f"{wiki} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")}]
    d["forces"] = forces
    return d


def art(src, title, artist, page, date=None, **kw):
    d = {"src": src, "title": title, "artist": artist}
    if date:
        d["date"] = date
    d["page"] = page
    d.update(kw)
    return d


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(OUT.parents[2])}")


# ─── 1. Bunker Hill, 17 June 1775 ─────────────────────────────────────────────────────────────

def bunker_hill():
    M = C.militia
    rebels = force(
        "bunker-hill-rebels", C, "The Rebels on the Charlestown Peninsula", AMERICAN,
        "Massachusetts, Connecticut and New Hampshire militia dug in overnight on Breed's Hill, with more in the "
        "houses of Charlestown; behind their redoubt, flèches and rail fence they shot the first two British "
        "assaults to pieces before their powder ran out.",
        general(C, "Colonel William Prescott", 8),
        [bde(C, "Prescott's Command", "Colonel William Prescott", 8, [
            u(M, "Connecticut Militia", C.NOT_WAVERING),
            *many(2, M, "Massachusetts Militia", C.NOT_WAVERING),
            u(M, "New Hampshire Militia", C.NOT_WAVERING),
            u(C.light_art, "Massachusetts Artillery (4-pounders)"),
            *many(3, M, "Massachusetts Militia detachment, Charlestown", "small-militia", C.NOT_WAVERING),
            *many(5, M, "Massachusetts Militia company (reinforcement)", "small-militia", C.NOT_WAVERING),
        ])],
        notes=["No rebel militia in this battle count as Wavering, so each has the list's Remove Wavering upgrade.",
               "The three detachments in Charlestown are Tiny units in the scenario; the list has no Tiny infantry, "
               "so they're Small here.",
               "The five Small militia companies arrive as reinforcements during the game.",
               "There was no overall rebel commander: the scenario gives the command to Prescott."])
    crown = force(
        "bunker-hill-crown", B, "Howe's Landing Force", BRITISH,
        "The battalions of the Boston garrison ferried across to the Charlestown peninsula, who went up the hill in "
        "close order three times; they took it, but lost nearly half their number.",
        general(B, "Major-General William Howe", 7),
        [bde(B, "Howe's Brigade", "Major-General William Howe", 7, [
            u(B.grenadiers, "Grenadier Battalion"),
            u(B.light, "Light Infantry Battalion", B.ELITE_LI),
            u(B.line, "5th Foot"),
            u(B.line, "52nd Foot"),
            u(B.medium_art, "Royal Artillery (2-pounders)"),
            u(B.howitzer, "Royal Artillery (howitzers)"),
        ]),
         bde(B, "Pigot's Brigade", "Brigadier-General Robert Pigot", 7, [
             u(B.line, "38th Foot"),
             u(B.line, "43rd Foot"),
             u(B.line, "47th Foot"),
             u(B.line, "1st Marine Battalion"),
             u(B.line, "Flank Battalion", B.STEADY),
         ]),
         bde(B, "Clinton's Brigade (reinforcements)", "Major-General Henry Clinton", 7, [
             u(B.line, "2nd Marine Battalion"),
             u(B.line, "63rd Foot"),
         ])],
        notes=["Howe has his rules as a Commander of Note but the scenario's Staff Rating of 7, as do all the British "
               "generals here. He leads his own brigade; the scenario lets him be made the army's general, his "
               "brigade then led by a Staff Rating 7 commander.",
               "All the British infantry have the Superbly Drilled rule, and may be given +1 Stamina.",
               "Clinton's brigade arrives as reinforcements."],
        portrait="howe")
    return battle(
        "bunker-hill", "Bunker Hill", "17 June 1775",
        "The rebels besieging Boston fortified Breed's Hill on the Charlestown peninsula overnight. Gage sent Howe "
        "across the river with the garrison's best battalions to drive them off; two assaults up the hill were shot "
        "to pieces before the third carried the redoubt at the bayonet, when the defenders' powder ran out. The "
        "British held the peninsula, at a cost of over a thousand men.",
        "Battles of the Revolution: Bunker Hill", "Battle of Bunker Hill",
        [rebels, crown],
        {AMERICAN: side("William Prescott"), BRITISH: side("William Howe", "howe")},
        art("/art/the-death-of-general-warren-at-the-battle-of-bunker-s-hill-960.jpg",
            "The Death of General Warren at the Battle of Bunker's Hill", "John Trumbull",
            "https://commons.wikimedia.org/wiki/File:The_Death_of_General_Warren_at_the_Battle_of_Bunker%27s_Hill.jpg",
            "1786", crop=[1.5, 1.5, 1.5, 1.5]))


# ─── 2. Chatterton's Hill, 28 October 1776 ────────────────────────────────────────────────────

def chattertons_hill():
    rebels = force(
        "chattertons-hill-rebels", C, "McDougall's and Douglas's Brigades", AMERICAN,
        "The Continentals sent to hold the hill on Washington's right at White Plains, with Connecticut levies and "
        "Massachusetts and New York militia beside them; the militia broke when the Hessians came up the slope.",
        general(C, "Major-General Joseph Spencer", 8),
        [bde(C, "McDougall's Brigade", "Brigadier-General Alexander McDougall", 8, [
            u(C.elite, "Smallwood's Maryland Regiment", "large-elite"),
            u(C.continental, "1st New York Continentals"),
            u(C.continental, "3rd New York Continentals"),
            u(C.continental, "19th Continentals"),
            u(C.light_art, "Continental Artillery"),
            u(C.riflemen, "1st Continental Rifle Regiment"),
        ]),
         bde(C, "Douglas's Brigade", "Colonel William Douglas", 8, [
             u(C.elite, "Haslet's Delaware Regiment"),
             u(C.state, "1st Connecticut State Levies"),
             u(C.state, "5th Connecticut State Levies"),
             u(C.militia, "Brook's Massachusetts Militia", "large-militia"),
             u(C.militia, "Mosley's Massachusetts Militia", "large-militia"),
             u(C.militia, "Graham's New York Militia", "small-militia"),
         ])],
        notes=["The scenario suggests a Staff Rating of 8 for every commander on both sides.",
               "The riflemen are the scenario's guess, as the Jägers were said to have been opposed by riflemen."])
    crown = force(
        "chattertons-hill-crown", B, "Von Heister's Attack", BRITISH,
        "The British and Hessians who forded the Bronx River under the guns massed opposite and stormed the hill, "
        "Rall's Hessians turning its flank.",
        general(B, "Lieutenant-General Leopold von Heister", 8),
        [bde(B, "Maitland's Command", "Major Maitland", 8, [
            *many(3, B.light_art, "Royal Artillery (6-pounders)"),
            *many(3, B.medium_art, "Royal Artillery (12-pounders)"),
            u(B.light_cav, "17th Light Dragoons"),
            u(B.light, "3rd Light Infantry Battalion"),
            *many(2, B.jagers, "Hesse-Cassel Jägers"),
        ]),
         bde(B, "Leslie's Brigade", "Brigadier-General Alexander Leslie", 8, [
             u(B.line, "5th Foot"), u(B.line, "28th Foot"), u(B.line, "35th Foot"), u(B.line, "49th Foot"),
         ]),
         bde(B, "Rall's Brigade", "Colonel Johann Rall", 8, [
             u(B.hessian, "Leib Regiment"),
             u(B.hessian, "Grenadier Regiment Rall"),
             u(B.hessian, "Fusilier Regiment Knyphausen"),
         ]),
         bde(B, "Von Donop's Brigade", "Colonel Carl von Donop", 8, [
             u(B.hessian, "Grenadier Battalion von Block"),
             u(B.hessian, "Grenadier Battalion von Minnigerode"),
             u(B.hessian, "Grenadier Battalion von Linsingen"),
         ])],
        notes=["The scenario fields the Hessian grenadier battalions as Hessian Infantry.",
               "The scenario suggests a Staff Rating of 8 for every commander on both sides."])
    return battle(
        "chattertons-hill", "Chatterton's Hill", "28 October 1776",
        "Part of the Battle of White Plains. Washington had fortified his lines but left Chatterton's Hill on his "
        "right undefended; when he saw Howe moving that way he sent McDougall's brigade to hold it. Under a "
        "bombardment from the far bank, the British and Hessians forded the Bronx River and stormed the hill; the "
        "militia broke, the Continentals fell back, and Washington withdrew north.",
        "Battles of the Revolution: Chatterton's Hill", "Battle of White Plains",
        [rebels, crown],
        {AMERICAN: side("Joseph Spencer"), BRITISH: side("Leopold von Heister")},
        art("/art/the-engagement-on-the-white-plains-the-28th-of-october-1776-between-the-american-british-forces-lccn2006683477-960.jpg",
            "The engagement on the White Plains the 28th of October 1776", "unknown engraver",
            "https://commons.wikimedia.org/wiki/File:%22The_engagement_on_the_White_Plains_the_28th_of_October_1776,_between_the_American_%26_British_forces%22_LCCN2006683477.jpg",
            "1796"))


# ─── 3. Brandywine, 11 September 1777 ─────────────────────────────────────────────────────────

def brandywine():
    CI = C.continental
    rebels = force(
        "brandywine-rebels", C, "Washington's Army", AMERICAN,
        "The Continental army behind the Brandywine, watching the fords at Chadds Ford, whose right was turned by "
        "Howe's march round the upper fords; Sullivan's, Stephen's and Alexander's divisions faced about at "
        "Birmingham Meeting House while Greene held the road behind them.",
        general(C, None, WASHINGTON),
        [bde(C, "Nash's Brigade", "Brigadier-General Francis Nash", 8, [
            u(CI, "North Carolina Continental Brigade"),
            u(C.light_cav, "1st and 2nd Continental Light Dragoons"),
            u(C.light_cav, "3rd and 4th Continental Light Dragoons"),
        ]),
         bde(C, "Greene's Division", "Major-General Nathanael Greene", 8, [
             u(CI, "1st Virginia Continental Brigade"), u(CI, "2nd Virginia Continental Brigade"),
         ]),
         bde(C, "Wayne's Division", "Brigadier-General Anthony Wayne", 8, [
             u(CI, "1st Pennsylvania Continental Brigade"), u(CI, "2nd Pennsylvania Continental Brigade"),
             u(C.light, "Maxwell's Light Infantry"),
         ]),
         bde(C, "Armstrong's Militia", "Major-General John Armstrong", 8, [
             u(C.militia, "1st Pennsylvania Militia Brigade"), u(C.militia, "2nd Pennsylvania Militia Brigade"),
         ]),
         bde(C, "Stephen's Division", "Major-General Adam Stephen", 8, [
             u(CI, "3rd Virginia Continental Brigade"), u(CI, "4th Virginia Continental Brigade"),
         ]),
         bde(C, "Sullivan's Division", "Major-General John Sullivan", 8, [
             u(C.elite, "1st Maryland Continental Brigade"), u(C.elite, "2nd Maryland Continental Brigade"),
             u(CI, "Hazen's Canadian Regiment", "small-continental"),
         ]),
         bde(C, "Alexander's Division", "Major-General William Alexander, Lord Stirling", 8, [
             u(CI, "3rd Pennsylvania Continental Brigade"),
             u(CI, "New Jersey Continental Brigade", "small-continental"),
         ])],
        notes=["Every rebel commander's Staff Rating changes through the game: 6 on the first turn, 7 on the second "
               "and 8 thereafter. The brigade commanders are shown at 8; Washington has his own rules as a "
               "Commander of Note."])
    crown = force(
        "brandywine-crown", B, "Howe's Army", BRITISH,
        "Cornwallis's column, which marched seventeen miles round Washington's right to fall on it at Birmingham "
        "Meeting House, and Knyphausen's, which held the rebels' attention at Chadds Ford and then crossed.",
        general(B, None, HOWE),
        [bde(B, "Cornwallis's Column", None, CORNWALLIS, [
            u(B.light_cav, "16th Light Dragoons (detachment)"),
            u(B.jagers, "Hessian Jägers"),
            u(B.guards, "Brigade of Guards"),
            u(B.grenadiers, "British Grenadiers"),
            u(B.light, "British Light Infantry", B.ELITE_LI),
            u(B.line, "Grey's Brigade"),
            u(B.line, "Agnew's Brigade"),
            u(B.hessian_grenadiers, "Hessian Grenadiers"),
        ]),
         bde(B, "Knyphausen's Column", "Lieutenant-General Wilhelm von Knyphausen", 9, [
             u(B.light_cav, "16th Light Dragoons (detachment)"),
             u(B.loyalist_rifles, "Ferguson's Riflemen"),
             u(B.loyalist, "Queen's American Rangers"),
             u(B.line, "Vaughan's Brigade"),
             u(B.line, "Grant's Brigade"),
             u(B.line, "Reserve Brigade"),
             u(B.hessian, "Stirn's Brigade"),
         ])],
        notes=["The scenario's 16th Light Dragoon detachment in Cornwallis's column is a Small unit; the list's "
               "Regular Light Cavalry already are."],
        portrait="howe")
    return battle(
        "brandywine", "Brandywine", "11 September 1777",
        "Howe landed at the head of the Chesapeake and marched on Philadelphia; Washington stood behind Brandywine "
        "Creek to stop him. While Knyphausen held the rebels' attention at Chadds Ford, Howe and Cornwallis marched "
        "round their right by the upper fords and fell on it at Birmingham Meeting House. The Continentals faced "
        "about and fought hard, but were driven back on both fronts, and Philadelphia fell a fortnight later.",
        "Battles of the Revolution: Brandywine", "Battle of Brandywine",
        [rebels, crown],
        {AMERICAN: side("George Washington", "washington"), BRITISH: side("William Howe", "howe")},
        art("/art/pylenationmakerspre1911-960.jpg", "The Nation Makers", "Howard Pyle",
            "https://commons.wikimedia.org/wiki/File:PyleNationmakersPre1911.jpg", "c. 1902"))


# ─── 4. Germantown, 4 October 1777 ────────────────────────────────────────────────────────────

def germantown():
    CI = C.continental
    rebels = force(
        "germantown-rebels", C, "Washington's Army", AMERICAN,
        "The four columns that marched through the night to fall on Howe's camp at Germantown; they drove in the "
        "light infantry in the fog, but stalled round the Chew house, fired on one another, and fell back.",
        general(C, None, WASHINGTON),
        [bde(C, "Armstrong's Militia", "Major-General John Armstrong", 7, [
            u(C.militia, "1st Pennsylvania Militia Brigade"), u(C.militia, "2nd Pennsylvania Militia Brigade"),
        ]),
         bde(C, "Sullivan's Division", "Major-General John Sullivan", 7, [
             u(C.elite, "1st Maryland Continental Brigade"), u(C.elite, "2nd Maryland Continental Brigade"),
             u(CI, "1st Pennsylvania Continental Brigade"), u(CI, "2nd Pennsylvania Continental Brigade"),
             u(CI, "3rd Pennsylvania Continental Brigade"),
         ]),
         bde(C, "Greene's Division", "Major-General Nathanael Greene", 7, [
             u(CI, "1st Virginia Continental Brigade"), u(CI, "2nd Virginia Continental Brigade"),
             u(CI, "3rd Virginia Continental Brigade"), u(CI, "4th Virginia Continental Brigade"),
             u(C.militia, "Huntington's Brigade"),
         ]),
         bde(C, "Smallwood's Militia", "Brigadier-General William Smallwood", 7, [
             u(C.militia, "Maryland Militia Brigade"), u(C.militia, "New Jersey Militia Brigade"),
         ]),
         bde(C, "Alexander's Division", "Major-General William Alexander, Lord Stirling", 7, [
             u(CI, "New Jersey Continental Brigade"), u(CI, "North Carolina Continental Brigade"),
             u(C.light_cav, "1st and 2nd Continental Light Dragoons"),
             u(C.light_cav, "3rd and 4th Continental Light Dragoons"),
         ])],
        notes=["The scenario gives Washington a Staff Rating of 7, with his rules as a Commander of Note.",
               "The fog means every commander on both sides fights with the ratings given here until it lifts; see "
               "the scenario."])
    crown = force(
        "germantown-crown", B, "Howe's Army", BRITISH,
        "Howe's camp at Germantown, surprised in the fog; the 40th Foot held the Chew house against the rebel "
        "columns, and Cornwallis came up from Philadelphia to complete their defeat.",
        general(B, None, HOWE),
        [bde(B, "Grant's Wing", "Major-General James Grant", 7, [
            u(B.loyalist, "Queen's American Rangers"),
            u(B.guards, "Brigade of Guards"),
            u(B.line, "40th Foot"),
            u(B.line, "Vaughan's Brigade (part)"),
            u(B.line, "Grant's Brigade (part)"),
            u(B.light, "1st British Light Infantry"),
            u(B.light, "2nd British Light Infantry"),
        ]),
         bde(B, "Knyphausen's Wing", "Lieutenant-General Wilhelm von Knyphausen", 7, [
             u(B.line, "Grey's Brigade"),
             u(B.line, "Agnew's Brigade"),
             u(B.hessian, "Stirn's Brigade"),
             u(B.jagers, "Hessian Jägers"),
         ]),
         bde(B, "Cornwallis's Reinforcements", None, CORNWALLIS, [
             u(B.line, "27th Foot"),
             u(B.line, "28th Foot"),
         ])],
        notes=["Grant and Knyphausen have a Staff Rating of 7, rising to 9 once Cornwallis arrives.",
               "Cornwallis's brigade arrives as reinforcements."],
        portrait="howe")
    return battle(
        "germantown", "Germantown", "4 October 1777",
        "With Philadelphia lost, Washington marched four columns through the night to surprise Howe's camp at "
        "Germantown. In the morning fog they drove in the British light infantry, but the 40th Foot barricaded "
        "itself in the Chew house and held up the attack; the rebel columns lost their way and fired on one "
        "another, and as Cornwallis came up from Philadelphia they fell back in confusion.",
        "Battles of the Revolution: Germantown", "Battle of Germantown",
        [rebels, crown],
        {AMERICAN: side("George Washington", "washington"), BRITISH: side("William Howe", "howe")},
        art("/art/edward-lamson-henry-the-attack-on-chew-s-house-during-the-battle-of-germantown-1777-1982-770-art-institute-of-chicago-960.jpg",
            "The Attack on Chew's House during the Battle of Germantown", "Edward Lamson Henry",
            "https://commons.wikimedia.org/wiki/File:Edward_Lamson_Henry_-_The_Attack_on_Chew%27s_House_during_the_Battle_of_Germantown,_1777_-_1982.770_-_Art_Institute_of_Chicago.jpg",
            "1878"))


# ─── 5. Monmouth Courthouse, 28 June 1778 ─────────────────────────────────────────────────────

def monmouth():
    CI = C.continental
    crown = force(
        "monmouth-crown", B, "Cornwallis's Rearguard", BRITISH,
        "The rear of Clinton's army on its march from Philadelphia to New York, the Guards, grenadiers and light "
        "dragoons, which turned on Lee's advance guard and drove it back until Washington came up.",
        general(B, "Lieutenant-General Charles, Earl Cornwallis", 8),
        [bde(B, "Webster's Brigade", "Colonel James Webster", 8, [
            u(B.line, "15th Foot"), u(B.line, "17th Foot"), u(B.line, "44th Foot"),
            u(B.line, "1st Battalion, 42nd Foot"), u(B.line, "2nd Battalion, 42nd Foot"),
        ]),
         bde(B, "Mathew's Brigade", "Brigadier-General Edward Mathew", 8, [
             *many(2, B.light_cav, "16th Light Dragoons"),
             *many(2, B.grenadiers, "1st Battalion of Grenadiers"),
             *many(2, B.grenadiers, "2nd Battalion of Grenadiers"),
             u(B.guards, "1st Battalion, Brigade of Guards"),
             u(B.guards, "2nd Battalion, Brigade of Guards"),
             *many(2, B.medium_art, "Royal Artillery"),
         ])],
        notes=["The scenario gives every British commander a Staff Rating of 8 throughout, Cornwallis among them; "
               "he has his rules as a Commander of Note.",
               "The scenario fields the 42nd's two battalions as British Line Infantry."],
        missing=[("16th \"Foot Dragoons\" (Dismounted Cavalry)",
                  "The list's Dismounted Cavalry line has no points of its own: field it from the book")],
        portrait="cornwallis")
    rebels = force(
        "monmouth-rebels", C, "Lee's Advance Guard", AMERICAN,
        "The battalions of picked men that Lee led against the British rearguard, whose attack collapsed in "
        "confusion until Washington rode up, relieved Lee and rallied them.",
        general(C, None, WASHINGTON),
        [bde(C, "Maxwell's Brigade", "Brigadier-General William Maxwell", 7, [
            u(C.mounted_militia, "White's Militia Light Horse"),
            u(CI, "2nd New Jersey Regiment"), u(CI, "3rd New Jersey Regiment"), u(CI, "4th New Jersey Regiment"),
        ]),
         bde(C, "Grayson's Brigade", "Colonel William Grayson", 7, [
             u(CI, "Woods' Virginia Battalion"), u(CI, "Patton's Additional Regiment"),
             u(CI, "Grayson's Additional Regiment"), u(CI, "Jackson's Additional Regiment"),
         ]),
         bde(C, "Scott's Brigade", "Brigadier-General Charles Scott", 7, [
             u(CI, "Butler's Pennsylvania Battalion"), u(CI, "Cilley's New Hampshire Battalion"),
             u(CI, "Parker's Virginia Battalion"), u(CI, "Gist's Maryland Battalion"),
             u(C.medium_art, "Continental Artillery"),
         ]),
         bde(C, "Wayne's Brigade", "Brigadier-General Anthony Wayne", 7, [
             u(CI, "Livingston's New York Battalion"), u(CI, "Durkee's Connecticut Battalion"),
             u(CI, "Olney's Rhode Island Battalion"), u(CI, "Ogden's New Jersey Battalion"),
             u(CI, "Stewart's Pennsylvania Battalion"), u(CI, "Ramsay's Massachusetts Battalion"),
             u(C.medium_art, "Continental Artillery"),
         ])],
        notes=["Charles Lee commands at first. Every rebel commander has a Staff Rating of 7 until one of them "
               "blunders; Washington then relieves Lee and takes command (at Staff Rating 8, as the scenario fixes "
               "it), and from the next turn the rebel commanders are rated 8.",
               "Maxwell and Grayson can't give orders until Washington takes command."])
    return battle(
        "monmouth", "Monmouth Courthouse", "28 June 1778",
        "Clinton gave up Philadelphia and marched for New York; Washington's army, newly drilled at Valley Forge, "
        "followed. Lee's advance guard caught the British rearguard near Monmouth Courthouse, but its attack fell "
        "apart and Cornwallis drove it back. Washington rode up, relieved Lee and rallied the army along a ridge, "
        "and the armies fought through a scorching afternoon until the British drew off in the night.",
        "Battles of the Revolution: Monmouth Courthouse", "Battle of Monmouth",
        [crown, rebels],
        {BRITISH: side("Charles, Earl Cornwallis", "cornwallis"), AMERICAN: side("George Washington", "washington")},
        art("/art/washington-rallying-the-troops-at-monmouth-1857-leutze-960.jpg",
            "Washington Rallying the Troops at Monmouth", "Emanuel Leutze",
            "https://commons.wikimedia.org/wiki/File:Washington_Rallying_the_Troops_at_Monmouth,_1857,_Leutze.jpg",
            "1857"))


# ─── 6. Briar Creek, 3 March 1779 ─────────────────────────────────────────────────────────────

def briar_creek():
    crown = force(
        "briar-creek-crown", B, "Prevost's Column", BRITISH,
        "Mark Prevost's regulars, Highlanders and Loyalists, who marched fifty miles round the rebel camp and fell "
        "on it from behind.",
        general(B, "Lieutenant-Colonel Mark Prevost", 8),
        [bde(B, "Prevost's Command", "Lieutenant-Colonel Mark Prevost", 8, [
            *many(2, B.line, "Grenadiers, 60th Foot"),
            u(B.loyalist_cav, "Georgia Dragoons"),
        ]),
         bde(B, "Maitland's Brigade", "Lieutenant-Colonel John Maitland", 8, [
             *many(4, B.line, "2nd Battalion, 71st Foot"),
             u(B.light, "Light Infantry, 71st Foot"),
             u(B.medium_art, "Loyalist Artillery"),
         ]),
         bde(B, "Brown's Loyalists", "Lieutenant-Colonel Thomas Brown", 8, [
             *many(4, B.loyalist, "South Carolina Loyalists"),
             u(B.loyalist_rifles, "Brown's King's Rangers"),
             u(B.loyalist_cav, "Florida Rangers"),
             u(B.loyalist_cav, "Hamilton's Light Horse"),
         ])],
        notes=["Prevost leads his own brigade; the scenario lets him be made the army's general, his brigade then "
               "led by a Staff Rating 8 commander.",
               "The 60th's grenadiers are treated as British Line Infantry, not grenadiers."])
    rebels = force(
        "briar-creek-rebels", C, "Ashe's Camp", AMERICAN,
        "North Carolina and Georgia militia camped by the broken bridge over Briar Creek; most ran without firing, "
        "while Elbert's Georgia Continentals and militia stood and were overwhelmed.",
        general(C, "Major-General John Ashe", 8),
        [bde(C, "Ashe's Command", "Major-General John Ashe", 8, [
            u(C.mounted_militia, "Georgia Horse Rangers"),
        ]),
         bde(C, "Elbert's Brigade", "Brigadier-General Samuel Elbert", 8, [
             u(C.elite, "Georgia Continentals"),
             u(C.militia, "Georgia Militia", C.NOT_WAVERING),
             u(C.light_art, "Artillery"),
         ]),
         bde(C, "Young's Brigade", "Lieutenant-Colonel Henry Young", 8, many(4, C.militia, "North Carolina Militia")),
         bde(C, "Bryant's Brigade", "General William Bryant", 8, many(4, C.militia, "North Carolina Militia")),
         bde(C, "Lytle's Light Infantry (reinforcements)", "Lieutenant-Colonel Archibald Lytle", 8,
             many(2, C.continental, "North Carolina Light Infantry"))],
        notes=["Ashe leads his own brigade; the scenario lets him be made the army's general, his brigade then led "
               "by a Staff Rating 8 commander.",
               "Every rebel militia unit but the Georgia Militia is Wavering.",
               "Lytle's North Carolina Light Infantry arrive as reinforcements; they're treated as average "
               "Continental Infantry."])
    return battle(
        "briar-creek", "Briar Creek", "3 March 1779",
        "Ashe's North Carolina militia had crossed into Georgia to threaten Augusta and camped by Briar Creek, "
        "whose bridge the British had broken. Mark Prevost marched round them and fell on the camp from the rear; "
        "most of the militia fled without firing, and only Elbert's Georgians stood, until they were overwhelmed. "
        "Georgia stayed in British hands.",
        "Battles of the Revolution: Briar Creek", "Battle of Brier Creek",
        [crown, rebels],
        {BRITISH: side("Mark Prevost"), AMERICAN: side("John Ashe")})


# ─── 7. Hanging Rock, 6 August 1780 ───────────────────────────────────────────────────────────

def hanging_rock():
    M = C.militia
    MILITIA = (C.NOT_WAVERING,)
    crown = force(
        "hanging-rock-crown", B, "The Hanging Rock Garrison", BRITISH,
        "The Loyalist provincials, militia and British Legion detachment camped at Hanging Rock, whose regulars "
        "held a hollow square in the camp after Bryan's militia had been routed.",
        general(B, "Major John Carden", 8),
        [bde(B, "Carden's Command", "Major John Carden", 8,
             many(4, B.loyalist, "Prince of Wales' American Regiment", B.FIRST_FIRE)),
         bde(B, "Rousselet's Command", "Captain John Rousselet", 8, [
             *many(2, B.loyalist, "Royal North Carolina Regiment", B.FIRST_FIRE),
             *many(2, B.loyalist, "British Legion Infantry", B.FIRST_FIRE),
             u(B.loyalist_militia, "Rugeley's North Carolina Loyalists"),
             u(B.light_art, "Royal Artillery section"),
         ]),
         bde(B, "Bryan's Loyalists", "Colonel Samuel Bryan", 8, many(6, B.loyalist_militia, "North Carolina Loyalists")),
         bde(B, "Stewart's Detachment (reinforcements)", "Captain Stewart", 8, [
             u(B.light_cav, "British Legion Cavalry", B.FEROCIOUS_CAV),
         ])],
        notes=["Carden leads his own brigade as the army's commander. The book suggests reducing his Staff Rating "
               "to 7, as he seems to have lost his nerve.",
               "Stewart's British Legion cavalry arrive as reinforcements."])
    rebels = force(
        "hanging-rock-rebels", C, "Sumter's Partisans", AMERICAN,
        "The Carolina militia Sumter led in three columns against the Loyalist camp, who routed Bryan's men and "
        "broke into the camp before plunder and the regulars' stand stopped them.",
        general(C, "Brigadier-General Thomas Sumter", 8),
        [bde(C, "Hill's Column", "Colonel William Hill", 8, many(5, M, "South Carolina Militia", *MILITIA)),
         bde(C, "Irwin's Column", "Colonel Robert Irwin", 8, many(7, M, "North Carolina Militia", *MILITIA)),
         bde(C, "Winn's Column", "Major Richard Winn", 8, [
             u(M, "North Carolina Militia", *MILITIA),
             u(M, "South Carolina Militia", *MILITIA),
             u(C.light_cav, "Davie's Light Dragoons"),
             u(C.light, "Davie's Foot"),
         ])],
        notes=["No rebel militia in this battle count as Wavering, so each has the list's Remove Wavering upgrade. "
               "They also have First Fire, which the list doesn't offer them, and become Poor Shooters once they "
               "have fired.",
               "Davie's Light Dragoons have Ferocious Charge in the scenario, which the Continental list doesn't "
               "offer."])
    return battle(
        "hanging-rock", "Hanging Rock", "6 August 1780",
        "After the fall of Charleston, Thomas Sumter's partisans struck at the British posts in the Carolina "
        "back country. At Hanging Rock his three columns surprised the Loyalist camp and routed Bryan's North "
        "Carolinians, but as they broke in among the tents many stopped to plunder, while the provincial regulars "
        "formed and held on; Sumter drew off with his prisoners and booty.",
        "Battles of the Revolution: Hanging Rock", "Battle of Hanging Rock",
        [crown, rebels],
        {BRITISH: side("John Carden"), AMERICAN: side("Thomas Sumter")})


# ─── 8. Cowpens, 17 January 1781 ──────────────────────────────────────────────────────────────

def cowpens():
    crown = force(
        "cowpens-crown", B, "Tarleton's Column", BRITISH,
        "The British Legion, the 7th and 71st Foot and a troop of the 17th Light Dragoons, who drove in Morgan's "
        "skirmishers and militia, charged the Continentals' line and were caught front and flank.",
        general(B, "Lieutenant-Colonel Banastre Tarleton", 8),
        [bde(B, "Tarleton's Column", None, TARLETON, [
            u(B.line, "7th Foot (Royal Fusiliers)"),
            u(B.highlanders, "71st Foot (Fraser's Highlanders)", "large-highlanders", B.FEROCIOUS_HIGHLANDERS),
            u(B.line, "British Legion Infantry"),
            u(B.light, "Light Infantry"),
            u(B.loyalist_militia, "Chesney's Loyalists", "small-loyalist-militia", B.NOT_WAVERING),
            u(B.light_cav, "British Legion Light Dragoons"),
            u(B.light_cav, "British Legion detachment"),
            u(B.light_cav, "17th Light Dragoons", B.FEROCIOUS_CAV),
            u(B.light_art, "Royal Artillery (3-pounder \"grasshoppers\")"),
        ])],
        notes=["Tarleton is the only British commander, so he is the army's general and leads its one brigade. If "
               "he falls, roll a die: 1-3, Major George Hanger takes over at Staff Rating 7; 4-6, Major McPherson at "
               "Staff Rating 8.",
               "The 7th Foot are Crack and Freshly Raised, and the 71st Highlanders Elite 4+ as well as Large with "
               "Ferocious Charge: the list doesn't offer those upgrades.",
               "Chesney's Loyalists are a Tiny unit in the scenario, Small here."])
    rebels = force(
        "cowpens-rebels", C, "Morgan's Flying Army", AMERICAN,
        "Morgan's militia, Continentals and cavalry drawn up in three lines on an open pasture; the militia fired "
        "two volleys and fell back as ordered, and the Continentals and Washington's dragoons destroyed Tarleton's "
        "column.",
        general(C, None, MORGAN),
        [bde(C, "Howard's Continentals", "Lieutenant-Colonel John Eager Howard", 8, [
            u(C.continental, "Delaware and Maryland Continental Infantry", "large-continental", C.VALIANT),
            u(C.continental, "Virginia Continental Infantry", "small-continental", C.VALIANT),
            u(C.militia, "Virginia Militia", C.NOT_WAVERING),
            u(C.militia, "Combined Militia", "small-militia"),
        ]),
         bde(C, "Pickens's Militia", "Colonel Andrew Pickens", 8, [
             u(C.riflemen, "Georgia Riflemen"),
             u(C.riflemen, "North Carolina Riflemen"),
             u(C.militia, "North Carolina Militia"),
             u(C.militia, "South Carolina Militia", "small-militia"),
         ]),
         bde(C, "Washington's Cavalry", "Lieutenant-Colonel William Washington", 8, [
             u(C.light_cav, "Washington's Continental Dragoons"),
             u(C.mounted_militia, "Mounted Militia"),
         ])],
        notes=["The Virginia, North Carolina and South Carolina militia have First Fire, which the list doesn't "
               "offer them.",
               "Washington's Continental Dragoons are a standard-sized unit in the scenario; the list's Regular "
               "Light Cavalry are Small."])
    return battle(
        "cowpens", "Cowpens", "17 January 1781",
        "Greene split his army and sent Morgan west; Cornwallis sent Tarleton after him. Morgan turned at the "
        "Cowpens and drew up in three lines: riflemen, then militia told to fire twice and fall back, then the "
        "Continentals, with Washington's cavalry behind. Tarleton charged straight in, and as the militia fell back "
        "his men surged after them into the Continentals' volleys and bayonets and Washington's dragoons; his column "
        "was destroyed.",
        "Battles of the Revolution: Cowpens", "Battle of Cowpens",
        [crown, rebels],
        {BRITISH: side("Banastre Tarleton", "tarleton"), AMERICAN: side("Daniel Morgan", "morgan")},
        art("/art/cowpens-960.jpg", "The Battle of Cowpens", "William Ranney",
            "https://commons.wikimedia.org/wiki/File:Cowpens.jpg", "1845"))


# ─── 9. Guilford Courthouse, 15 March 1781 ────────────────────────────────────────────────────

def guilford_courthouse():
    crown = force(
        "guilford-courthouse-crown", B, "Cornwallis's Army", BRITISH,
        "Cornwallis's redcoats, Guards and Germans, worn down by the chase across North Carolina, who fought "
        "through Greene's three lines and held the field.",
        general(B, None, CORNWALLIS),
        [bde(B, "Webster's Brigade", "Lieutenant-Colonel James Webster", 9, [
            u(B.line, "23rd Foot"), u(B.line, "33rd Foot"),
            u(B.light, "Guards Light Infantry"),
            u(B.jagers, "Ansbach-Bayreuth Jägers"),
            u(B.medium_art, "McLeod's Royal Artillery"),
            u(B.light_art, "O'Hara's Royal Artillery"),
        ]),
         bde(B, "Leslie's Brigade", "Major-General Alexander Leslie", 8, [
             u(B.line, "2nd Battalion, 71st Foot"),
             u(B.hessian, "Musketeer Regiment von Bose"),
         ]),
         bde(B, "O'Hara's Guards", "Brigadier-General Charles O'Hara", 8, [
             u(B.line, "1st Guards Battalion"),
             u(B.line, "2nd Guards Battalion"),
             u(B.grenadiers, "Guards Grenadiers"),
             u(B.tiny_cav, "Tarleton's British Legion Cavalry"),
         ])],
        notes=["The scenario fields the two Guards battalions as British Line Infantry."],
        portrait="cornwallis")
    rebels = force(
        "guilford-courthouse-rebels", C, "Greene's Army", AMERICAN,
        "Greene's three lines: North Carolina militia behind a rail fence, Virginia militia in the woods, and the "
        "Continentals on the rise by the courthouse, with Lee's and Washington's horse on the flanks.",
        general(C, "Major-General Nathanael Greene", 8),
        [bde(C, "Eaton's and Butler's Militia", "Brigadier-Generals Thomas Eaton and John Butler", 7,
             many(4, C.militia, "North Carolina Militia")),
         bde(C, "Stevens's Brigade", "Brigadier-General Edward Stevens", 7, [
             u(C.militia, "Virginia Militia", C.NOT_WAVERING),
             u(C.riflemen, "Campbell's Virginia Rifles"),
             u(C.light_cav, "Lee's Legion Cavalry"),
             u(C.riflemen, "Lee's Legion Infantry"),
         ]),
         bde(C, "Lawson's Brigade", "Brigadier-General Robert Lawson", 7, [
             u(C.militia, "Virginia Militia"),
             u(C.riflemen, "Lynch's Virginia Rifles"),
             u(C.light_cav, "Washington's Cavalry"),
             u(C.riflemen, "Kirkwood's Light Infantry"),
         ]),
         bde(C, "Williams's Marylanders", "Colonel Otho Williams", 8, [
             u(C.elite, "1st Maryland Regiment"),
             u(C.continental, "2nd Maryland Regiment"),
             u(C.medium_art, "Singleton's Artillery"),
         ]),
         bde(C, "Huger's Virginians", "Brigadier-General Isaac Huger", 8, [
             u(C.elite, "4th Virginia Regiment"),
             u(C.continental, "5th Virginia Regiment"),
             u(C.medium_art, "Finley's Artillery"),
         ])],
        notes=["The scenario gives Greene no Staff Rating; he's rated 8 here."])
    return battle(
        "guilford-courthouse", "Guilford Courthouse", "15 March 1781",
        "Having led Cornwallis on a long chase to the Dan, Greene turned and offered battle at Guilford Courthouse, "
        "drawing up his army in three lines as Morgan had at Cowpens. Cornwallis's regulars fought through the "
        "militia of the first two lines and met the Continentals at the courthouse, where Cornwallis fired grapeshot "
        "into the mêlée to stop the 2nd Maryland. Greene withdrew in good order; Cornwallis held the field, but had "
        "lost a quarter of his army, and marched away to the coast.",
        "Battles of the Revolution: Guilford Courthouse", "Battle of Guilford Court House",
        [crown, rebels],
        {BRITISH: side("Charles, Earl Cornwallis", "cornwallis"), AMERICAN: side("Nathanael Greene", "greene")},
        art("/art/battle-of-guilford-courthouse-15-march-1781-960.jpg", "The Battle of Guilford Courthouse",
            "H. Charles McBarron",
            "https://commons.wikimedia.org/wiki/File:Battle_of_Guilford_Courthouse_15_March_1781.jpg"))


# ─── 10. Spencer's Ordinary, 26 June 1781 ─────────────────────────────────────────────────────

def spencers_ordinary():
    rebels = force(
        "spencers-ordinary-rebels", C, "Lafayette's Light Troops", AMERICAN,
        "Butler's Pennsylvanians, Gimat's light infantry, the Virginia riflemen and Armand's and the 1st Continental "
        "dragoons, sent ahead by Lafayette to catch Simcoe's foragers.",
        general(C, "Colonel Richard Butler", 9),
        [bde(C, "Butler's Pennsylvanians", "Colonel Richard Butler", 9,
             many(6, C.continental, "2nd Pennsylvania Battalion")),
         bde(C, "Gimat's Light Infantry", "Colonel Jean-Joseph de Gimat", 9, many(4, C.riflemen, "Light Infantry")),
         bde(C, "Call's Riflemen", "Major Richard Call", 8, [
             *many(2, C.riflemen, "Call's Virginia Rifles"),
             *many(2, C.riflemen, "Willis's Virginia Rifles"),
         ]),
         bde(C, "McPherson's Horse", "Major William McPherson", 7, [
             *many(3, C.tiny_cav, "1st Continental Light Dragoons"),
             *many(2, C.tiny_cav, "Armand's Legion Cavalry"),
             u(C.light, "Armand's Legion Infantry"),
         ])],
        notes=["Butler leads his own brigade; the scenario lets him be made the army's general, his brigade then led "
               "by a Staff Rating 9 commander.",
               "McPherson is Aggressive, and his dragoons have Ferocious Charge, which the Continental list doesn't "
               "offer."])
    crown = force(
        "spencers-ordinary-crown", B, "Simcoe's Queen's Rangers", BRITISH,
        "The Queen's Rangers, horse and foot, with Ewald's jägers and Loyalists, foraging by Spencer's tavern when "
        "Butler's men caught them; Simcoe charged, rallied and fought his way back to Williamsburg.",
        general(B, "Lieutenant-Colonel John Graves Simcoe", 8),
        [bde(B, "Armstrong's Infantry", "Major Richard Armstrong", 8, [
            *many(8, B.line, "Queen's American Rangers"),
            u(B.grenadiers, "Grenadier Company"),
            u(B.light, "Light Company"),
            u(B.highlanders, "Highland Company"),
            u(B.light_art, "Artillery"),
        ]),
         bde(B, "Schank's Cavalry", "Captain Schank", 8, [
             *many(2, B.tiny_cav, "Light Dragoons"),
             *many(2, B.tiny_cav, "Hussars"),
             u(B.mounted_rifles, "Mounted Riflemen"),
         ]),
         bde(B, "Ewald's Command", "Captain Johann Ewald", 8, [
             *many(2, B.loyalist_rifles, "Jägers"),
             *many(2, B.loyalist, "New York Volunteers"),
             u(B.loyalist, "North Carolina Loyalists"),
         ])],
        notes=["All three British commanders are Aggressive.",
               "The scenario fields the Queen's Rangers' eight companies as British Line Infantry.",
               "The Hussars have Ferocious Charge, which the list's Tiny cavalry don't offer; the North Carolina "
               "Loyalists are Untested; and the gun's range is 24\"."],
        missing=[("Wagons", "Simcoe's foraging train, which the scenario places on the table")])
    return battle(
        "spencers-ordinary", "Spencer's Ordinary", "26 June 1781",
        "Cornwallis had marched into Virginia and was falling back on Williamsburg, with Lafayette following. "
        "Simcoe's Queen's Rangers, out foraging, were caught at a tavern crossroads by Butler's Pennsylvanians and "
        "Virginia riflemen and Lafayette's light horse. Simcoe's dragoons charged and the Rangers fought back "
        "through the woods until the rebels drew off for fear of Cornwallis's army coming up; both sides claimed "
        "the day.",
        "Battles of the Revolution: Spencer's Ordinary", "Battle of Spencer's Ordinary",
        [rebels, crown],
        {AMERICAN: side("Richard Butler"), BRITISH: side("John Graves Simcoe")},
        art("/art/ewald-spencersordinary-1781-960.jpg", "Plan of the action at Spencer's house",
            "Johann Ewald", "https://commons.wikimedia.org/wiki/File:Ewald_SpencersOrdinary_1781.jpg", "1781"))


if __name__ == "__main__":
    for b in (bunker_hill(), chattertons_hill(), brandywine(), germantown(), monmouth(), briar_creek(),
              hanging_rock(), cowpens(), guilford_courthouse(), spencers_ordinary()):
        write(b)
