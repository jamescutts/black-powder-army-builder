"""
Writes the forces of the War of the Austrian Succession's battles (src/data/battles/<id>.json) on The Last Argument
of Kings' points-free lists (scripts/lists/last_argument_of_kings.py): the French Army in Europe, the British Army in
Europe (with its Allied Infantry and Dragoons for the Hanoverians and Dutch) and the Austrian Army.

The book's chapter on the war (pp. 52-61) gives Saxe's special rules and an account of Fontenoy, with how it was
refought as a club game: 25 British and Hanoverian battalions, 21 Dutch and nearly 50 French. It has no scenario
lists, so the forces come from Wikipedia: Fontenoy from its order of battle (with the French article's Austrian
contingent).

    python3 scripts/forces/austrian_succession.py && npm run check:forces

One unit to each battalion or cavalry regiment. Summaries are our own words.
"""

import time

from jacobite import C, art, many, u, write  # also puts scripts/lists on the path
from awi_portraits import PUBLIC, fetch, local_name, portrait  # noqa: E402

BOOK = "Black Powder: The Last Argument of Kings (Warlord Games)"
CAMPAIGN = "austrian-succession"
ALLIED, FRENCH = "Allied", "French"

AVERAGE, POOR, EXCELLENT = "Average Commander (Staff Rating 8)", "Poor Commander (Staff Rating 7)", \
    "Excellent Commander (Staff Rating 9)"
RATED = {9: EXCELLENT, 8: AVERAGE, 7: POOR}
SAXE = "Marshal Maurice de Saxe (Staff Rating 9, 1742-1748 only)"

# The generals who lead a side or a force, by the names the forces give them: public-domain portraits from Wikimedia
# Commons, served from public/portraits at 250px. Saxe's is the French list's own, Cumberland's the '45's.
PORTRAIT_FILES = {
    "Prince William, Duke of Cumberland": ("William Augustus, Duke of Cumberland by Sir Joshua Reynolds.jpg",
                                           "Prince William, Duke of Cumberland", "Joshua Reynolds", "c. 1759",
                                           "50% 20%"),
    "Maurice de Saxe": ("Maurice de Saxe (1696-1750) 1.jpg", "Maurice de Saxe, Marshal of France",
                        "after Jean-Étienne Liotard", None, "50% 14%"),
}
PORTRAITS = {name: portrait(file, title, artist, date, focus)
             for name, (file, title, artist, date, focus) in PORTRAIT_FILES.items()}

NOTES = [
    "The Last Argument of Kings has no scenario lists for this war. The force is built from Wikipedia's order of "
    "battle or account of the battle, one unit to each battalion, or each cavalry regiment of three or four squadrons.",
    "Staff Ratings are ours: 8, or 7 for a commander who was beaten or let his men down, and the book's own for its "
    "famous generals.",
]
ALLIED_TROOPS = (
    "The book has Allied Infantry and Dragoons stand for the Dutch, Hessians and Hanoverians (p. 25): the Dutch of "
    "this war may be Freshly Raised or Untested, left here to the player; only grenadier battalions take the "
    "Grenadiers upgrade. Allied Dragoons stand for all their horse, which the list has no other template for.")
FRENCH_TROOPS = (
    "The Swiss, German and Irish regiments are Foreign Infantry; the Arquebusiers de Grassin French Light Infantry. "
    "The Maison du Roi and Gendarmerie are Gendarmerie, the other regiments of horse French Line Cavalry.")
AUSTRIAN_TROOPS = "The free companies are Austrian Light Infantry."


class F:
    """The French Army in Europe (french-1700)"""
    nation, brigade, cinc = "french-1700", "lkf-brigade", "lkf-cinc"
    guards, infantry, foreign, light = "lkf-guards", "lkf-infantry", "lkf-foreign", "lkf-light-infantry"
    gendarmerie, horse, dragoons, hussars = "lkf-gendarmerie", "lkf-line-cavalry", "lkf-dragoons", "lkf-hussars"
    artillery = "lkf-artillery"


class B:
    """The British Army in Europe (british-1700), with its Allied Infantry and Dragoons"""
    nation, brigade, cinc = "british-1700", "lkb-brigade", "lkb-cinc"
    guards, infantry, highlanders = "lkb-guards", "lkb-infantry", "lkb-highlanders"
    horse, dragoons, artillery = "lkb-horse", "lkb-dragoons", "lkb-artillery"
    allied, allied_dragoons = "lkb-allied-infantry", "lkb-allied-dragoons"


class A:
    """The Austrian Army (austrian-1700)"""
    nation, brigade, cinc = "austrian-1700", "lka-brigade", "lka-cinc"
    grenadiers, infantry, light = "lka-grenadiers", "lka-infantry", "lka-light-infantry"
    cuirassiers, dragoons, hussars, artillery = "lka-cuirassiers", "lka-dragoons", "lka-hussars", "lka-artillery"


GRENADIERS = "grenadiers-allied-infantry"
CUIRASSIERS_DU_ROI = "cuirassiers-du-roi-line-cavalry"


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


def force(fid, L, name, side, summary, command, brigades, troops, notes=(), missing=()):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*NOTES, troops, *notes]}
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


ART = {
    "fontenoy": art("/art/pierre-lenfant-la-bataille-de-fontenoy-le-11-mai-1745-chateau-de-versailles-960.jpg",
                    "La Bataille de Fontenoy, le 11 mai 1745", "Pierre Lenfant", "c. 1760",
                    C + "Pierre_Lenfant_-_La_Bataille_de_Fontenoy,_le_11_mai_1745_(Château_de_Versailles).jpg"),
}


# ─── Fontenoy, 11 May 1745 (pp. 58-61) ────────────────────────────────────────────────────────────────────────

FONTENOY_BOOK = "The Battle of Fontenoy, pp. 58-61"


def fontenoy():
    french = force(
        "fontenoy-french", F, "Saxe's Army", FRENCH,
        "The French foot in their L-shaped line from the Wood of Barry by the Eu redoubt to the fortified village of "
        "Fontenoy, then down past three more redoubts to Antoing on the Scheldt, covering the siege of Tournai. Saxe, "
        "too ill with dropsy to ride, commanded from a coach.",
        general(F, "Maurice de Saxe", SAXE),
        [bde(F, "Brigade Normandie", "Comte de Bérenger", 8, [
            *many(4, F.infantry, "Régiment de Normandie"),
            *many(2, F.light, "Arquebusiers de Grassin, in the Wood of Barry"),
        ]),
         bde(F, "Brigade d'Eu", "Marquis de Chambonas", 8, [
             *many(2, F.infantry, "Régiment d'Eu, in the redoubts"),
             u(F.infantry, "Régiment Royal-Corse"),
             u(F.infantry, "Régiment d'Angoumois"),
             *many(2, F.artillery, "The Eu redoubt's guns"),
         ]),
         bde(F, "The Irish Brigade", "Milord Thomond", 8, [
             u(F.foreign, "Régiment de Dillon"),
             u(F.foreign, "Régiment de Bulkeley"),
             u(F.foreign, "Régiment de Clare"),
             u(F.foreign, "Régiment de Rooth"),
             u(F.foreign, "Régiment de Berwick"),
             u(F.foreign, "Régiment de Lally"),
         ]),
         bde(F, "The Guards", "Duc de Grammont", 7, [
             *many(4, F.guards, "Gardes Françaises"),
             *many(2, F.guards, "Gardes Suisses"),
         ]),
         bde(F, "Brigade Aubeterre", None, 8, [
             u(F.infantry, "Régiment d'Aubeterre"),
             *many(3, F.foreign, "Régiment de Courten (Swiss)"),
         ]),
         bde(F, "Brigade Dauphin, in Fontenoy", "General de Vauguyon", 8, [
             *many(3, F.infantry, "Régiment Dauphin"),
             u(F.infantry, "Régiment de Beauvoisis"),
             *many(2, F.artillery, "The guns in Fontenoy"),
         ]),
         bde(F, "Brigade Royal-Vaisseaux", "Comte de Guerchy", 8, [
             *many(3, F.infantry, "Régiment Royal-Vaisseaux"),
             u(F.infantry, "Régiment de Languedoc"),
         ]),
         bde(F, "Brigade du Roi", "Duc de Biron", 8, [
             *many(4, F.infantry, "Régiment du Roi"),
         ]),
         bde(F, "Brigade Royal", None, 8, [
             *many(4, F.infantry, "Régiment Royal"),
         ]),
         bde(F, "Brigade La Couronne", "Marquis de Croissy", 8, [
             *many(3, F.infantry, "Régiment de La Couronne"),
             u(F.infantry, "Régiment de Soissonnais"),
         ]),
         bde(F, "Brigade Bettens", None, 8, [
             *many(3, F.foreign, "Régiment de Bettens (Swiss)"),
             u(F.infantry, "Régiment de Hainault"),
             u(F.foreign, "Régiment de Diesbach (Swiss)"),
         ]),
         bde(F, "The Reserve", None, 7, [
             u(F.infantry, "Régiment Royal-Artillerie, as infantry"),
             u(F.infantry, "Régiment d'Auvergne"),
             *many(3, F.infantry, "Régiment de Touraine"),
             u(F.infantry, "Régiment de Nivernais"),
             *many(2, F.artillery, "The French guns"),
         ]),
         bde(F, "Brigade Crillon", "Colonel de Crillon", 8, [
             *many(3, F.infantry, "Régiment de Crillon"),
             u(F.infantry, "Régiment de Laval"),
             *many(2, F.artillery, "The guns of the redoubts before Antoing"),
         ]),
         bde(F, "Brigade Piémont, in Antoing", None, 7, [
             *many(4, F.infantry, "Régiment de Piémont"),
             u(F.infantry, "Régiment Royal-la-Marine"),
             u(F.infantry, "Régiment de Biron"),
         ])],
        FRENCH_TROOPS,
        notes=["Wikipedia's order of battle gives the French line from left to right: its brigades are kept, and the "
               "regiments it lists without one are our Reserve. Saxe had 55 battalions in the line, more arriving "
               "in the course of the day; Tresnel's battalions aren't counted there and are left out.",
               "Wikipedia gives 90 to 110 guns: eight 12-pounders, six 8-pounders, 36 4-pounders and 50 light "
               "Swedish 4-pounders with the battalions. Eight units of guns here, in the redoubts, in Fontenoy and "
               "in reserve, at about the list's rate; the battalion guns aren't units.",
               "Saxe may place one redoubt for every two brigades (the book's A Redoubtable Foe): here there were "
               "five, two by the Wood of Barry and three between Fontenoy and Antoing.",
               "The Duc de Gramont was killed by a cannonball before the British advance; the Gardes Françaises "
               "broke before the British Guards' first volley."],
        missing=[("Régiment de Tresnel", "Wikipedia names it without its battalions")])
    horse = force(
        "fontenoy-french-horse", F, "The French Horse", FRENCH,
        "Saxe's cavalry, behind the infantry between the Wood of Barry and Fontenoy: the Maison du Roi, the "
        "Carabiniers and twenty regiments of horse, flung in again and again against the flanks of the British column "
        "until the Irish and the foot of the second line could close on it.",
        general(F, None, 8),
        [bde(F, "The Maison du Roi", None, 8, [
            *many(2, F.gendarmerie, "Maison du Roi"),
            u(F.gendarmerie, "Gendarmerie de France"),
            *many(2, F.horse, "Carabiniers"),
        ]),
         bde(F, "The First Line of Horse", None, 7, [
             u(F.horse, "Royal-Roussillon"),
             u(F.horse, "Royal-Cravates"),
             u(F.horse, "Fiennes"),
             u(F.horse, "Penthièvre"),
             u(F.horse, "Noailles"),
             u(F.horse, "Berry"),
             u(F.horse, "Colonel-Général"),
             u(F.horse, "Brancas"),
             u(F.horse, "Mestre de Camp"),
             u(F.horse, "Orléans"),
         ]),
         bde(F, "The Second Line of Horse", None, 7, [
             u(F.horse, "Pons"),
             u(F.horse, "Prince Camille"),
             u(F.horse, "Cuirassiers du Roi", CUIRASSIERS_DU_ROI),
             u(F.horse, "Cavalerie du Roi"),
             u(F.horse, "Clermont-Prince"),
             u(F.horse, "Clermont-Tonnerre"),
             u(F.horse, "Egmont"),
             u(F.horse, "Fitz-James"),
             u(F.horse, "Brienne"),
             u(F.horse, "Chabrillant"),
             u(F.horse, "Royal-Étranger"),
             u(F.horse, "Talleyrand"),
             u(F.dragoons, "Dragons du Roi"),
         ])],
        FRENCH_TROOPS,
        notes=["Wikipedia lists the French horse regiment by regiment without their brigades: the three lines here "
               "are ours, and so is the force, split from Saxe's to keep each a size to play. Saxe commanded both; "
               "the commander-in-chief here is unnamed.",
               "The Maison du Roi's nine squadrons and the Carabiniers' ten are two units each; the other regiments "
               "had four squadrons.",
               "The lines of horse are rated 7: their charges went in one regiment at a time and broke on the "
               "column's volleys."])
    british = force(
        "fontenoy-british", B, "Cumberland's British and Hanoverians", ALLIED,
        "The right of the Pragmatic Army: twenty British battalions and five Hanoverian, which formed a great column "
        "and marched up between the Eu redoubt and Fontenoy, through the crossfire, into the heart of Saxe's line, "
        "and held there for hours before falling back in good order.",
        general(B, "Prince William, Duke of Cumberland", 8),
        [bde(B, "The Guards", "Colonel George Churchill", 8, [
            u(B.guards, "1st Foot Guards"),
            u(B.guards, "2nd Foot Guards (Coldstream)"),
            u(B.guards, "3rd Foot Guards"),
        ]),
         bde(B, "Ponsonby's Brigade", "Major-General Henry Ponsonby", 8, [
             u(B.infantry, "Royal Scots (1st Foot)"),
             u(B.infantry, "Royal Scots Fusiliers (21st Foot)"),
             u(B.infantry, "Handasyde's (31st Foot)"),
         ]),
         bde(B, "Onslow's Brigade", "Brigadier Onslow", 8, [
             u(B.infantry, "Onslow's (8th Foot)"),
             u(B.infantry, "Sempill's (25th Foot)"),
             u(B.infantry, "Johnson's (33rd Foot)"),
             u(B.infantry, "Howard's (19th Foot)"),
         ]),
         bde(B, "Howard's Brigade", "Major-General Charles Howard", 8, [
             u(B.infantry, "Howard's, the Buffs (3rd Foot)"),
             u(B.infantry, "Royal Welch Fusiliers (23rd Foot)"),
             u(B.infantry, "Skelton's (32nd Foot)"),
         ]),
         bde(B, "Bland's Brigade", "Humphrey Bland", 8, [
             u(B.infantry, "Sowle's (11th Foot)"),
             u(B.infantry, "Bragg's (28th Foot)"),
         ]),
         bde(B, "Skelton's Brigade", "Brigadier Henry Skelton", 8, [
             u(B.infantry, "Cholmondeley's (34th Foot)"),
             u(B.infantry, "Bligh's (20th Foot)"),
         ]),
         bde(B, "Ingoldsby's Brigade", "Brigadier Ingoldsby", 7, [
             u(B.infantry, "Duroure's (12th Foot)"),
             u(B.infantry, "Pulteney's (13th Foot)"),
             u(B.highlanders, "Sempill's Highlanders, the Black Watch (42nd Foot)"),
         ]),
         bde(B, "The Hanoverian Foot", "General von Ilten", 8, [
             u(B.allied, "Hanoverian Regiment Böschlanger"),
             u(B.allied, "Hanoverian Regiment von Zastrow"),
             u(B.allied, "Hanoverian Regiment von Sporcken"),
             u(B.allied, "Hanoverian Regiment von Oberg"),
             u(B.allied, "Hanoverian Regiment von Campen"),
         ]),
         bde(B, "The Artillery", "Colonel Jonathan Lewis", 8, [
             *many(6, B.artillery, "British guns"),
             *many(2, B.artillery, "Hanoverian 3-pounders"),
         ]),
         bde(B, "The Earl of Rothes' Dragoons", "Earl of Rothes", 8, [
             u(B.dragoons, "Royal North British Dragoons, the Scots Greys (2nd)"),
             u(B.dragoons, "Hawley's Royal Dragoons (1st)"),
             u(B.dragoons, "Bland's King's Own Dragoons (3rd)"),
             u(B.dragoons, "Cope's Queen's Own Dragoons (7th)"),
             u(B.dragoons, "Stair's Inniskilling Dragoons (6th)"),
         ]),
         bde(B, "The Household Horse", "Lieutenant-General James Campbell", 8, [
             u(B.horse, "Horse Guards (3rd and 4th Troops) and Horse Grenadier Guards"),
             u(B.horse, "Royal Horse Guards, the Blues"),
             u(B.horse, "Honywood's (1st King's Dragoon Guards)"),
             u(B.horse, "Ligonier's Black Horse (8th Horse)"),
         ]),
         bde(B, "The Hanoverian Horse", "General von Zastrow", 8, [
             u(B.allied_dragoons, "Hanoverian Regiment d'Acerre"),
             u(B.allied_dragoons, "Hanoverian Leib-Regiment"),
             u(B.allied_dragoons, "Hanoverian Regiment von Aldeleben"),
             u(B.allied_dragoons, "Hanoverian Regiment von Dachenhausen"),
             u(B.allied_dragoons, "Hanoverian Regiment von dem Bussche"),
             u(B.allied_dragoons, "Hanoverian Regiment von Montigny"),
             u(B.allied_dragoons, "Hanoverian Regiment von Wendt"),
         ])],
        ALLIED_TROOPS,
        notes=["Wikipedia's order of battle gives the British brigades and the Hanoverian regiments; Ligonier led the "
               "British foot, Campbell (killed early on) the horse, and Zastrow the Hanoverians.",
               "47 British guns (ten 6-pounders, 27 3-pounders, six 1½-pounders and four howitzers) and twelve "
               "Hanoverian 3-pounders: eight units, at about the list's rate.",
               "Ingoldsby was ordered to take the Eu redoubt, halted at the edge of the Wood of Barry for fear of the "
               "Grassins in it, and was court-martialled after the battle.",
               "The book has the Black Watch's attack on Fontenoy as the Dutch faltered, and a Highlander who killed "
               "nine Frenchmen with his broadsword before a gun took off his arm."])
    dutch = force(
        "fontenoy-dutch", B, "Waldeck's Dutch", ALLIED,
        "The left of the Pragmatic Army: the States' army under the young Prince of Waldeck, its guards, grenadiers, "
        "Swiss and national regiments, which went twice at Fontenoy and Antoing, wilted under the fire of the "
        "village and the redoubts, and stood off for the rest of the day.",
        general(B, "Prince of Waldeck", 7),
        [bde(B, "The Guards and Grenadiers", None, 8, [
            *many(2, B.allied, "Garde te Voet (Dutch Foot Guards)"),
            u(B.allied, "Van Dorth's Combined Grenadiers", GRENADIERS),
            u(B.allied, "Van Rijssel's Combined Grenadiers", GRENADIERS),
            *many(4, B.allied, "Dutch grenadiers", GRENADIERS),
        ]),
         bde(B, "The Swiss Regiments", None, 8, [
             *many(3, B.allied, "Regiment De Constant-Rebecque (Swiss)"),
             *many(2, B.allied, "Regiment Salis (Swiss)"),
             *many(2, B.allied, "Regiment Sturler (Swiss)"),
         ]),
         bde(B, "Cronström's Foot", "General Isaac Cronström", 7, [
             u(B.allied, "Regiment Waldeck (German)"),
             u(B.allied, "Regiment Cronström"),
             u(B.allied, "Regiment Aylva"),
             u(B.allied, "Regiment Smissaert (Walloon)"),
             u(B.allied, "Regiment Schaumburg-Lippe"),
             u(B.allied, "Regiment Bentinck"),
         ]),
         bde(B, "The National Regiments", None, 8, [
             u(B.allied, "Regiment Buddenbroek"),
             u(B.allied, "Regiment Bronckhorst"),
             u(B.allied, "Regiment Oranje-Vriesland"),
             u(B.allied, "Regiment Oranje-Groningen"),
             u(B.allied, "Regiment Broekhuysen"),
             *many(4, B.artillery, "Dutch guns"),
         ]),
         bde(B, "The Dutch Horse", None, 8, [
             u(B.allied_dragoons, "Garde-Dragonders"),
             u(B.allied_dragoons, "Regiment Hessen-Homburg"),
             u(B.allied_dragoons, "Regiment Ginkel"),
             u(B.allied_dragoons, "Regiment Hop"),
             u(B.allied_dragoons, "Regiment Schack"),
             u(B.allied_dragoons, "Regiment Sandouville"),
         ]),
         bde(B, "The Dutch Horse and Dragoons", None, 8, [
             u(B.allied_dragoons, "Hoeufft van Oyen's Carabiniers"),
             u(B.allied_dragoons, "Schlippenbach's Dragoons"),
             u(B.allied_dragoons, "Regiment Lynden, with Buys's squadron"),
             u(B.allied_dragoons, "Nassau-La Lecq's Dragoons"),
             u(B.allied_dragoons, "Regiment Rechteren-Overijssel"),
         ])],
        ALLIED_TROOPS,
        notes=["Wikipedia lists the Dutch battalions and regiments without their brigades: the brigades here are "
               "ours, but for Cronström, who led the Dutch foot and the attack on Antoing.",
               "26 battalions (the book counts 21) and 34 guns: twenty-four 3-pounders, six 6-pounders and four "
               "howitzers, four units here.",
               "The Dutch made up most of the Pragmatic Army's horse; the list has only Allied Dragoons for them."])
    austrians = force(
        "fontenoy-austrian", A, "Königsegg's Austrians", ALLIED,
        "The small Austrian contingent with the Pragmatic Army: a few squadrons of dragoons and hussars and two free "
        "companies, under the old Field Marshal Königsegg, who advised Cumberland.",
        general(A, "Field Marshal Count Königsegg", 8),
        [bde(A, "Königsegg's Horse", None, 8, [
            u(A.dragoons, "De Ligne Dragoons"),
            u(A.dragoons, "Limburg-Styrum Dragoons"),
            u(A.hussars, "Károlyi Hussars"),
            u(A.hussars, "Beleznay Hussars"),
            u(A.light, "Free companies of Bouvier and Pertuiseaux"),
        ])],
        AUSTRIAN_TROOPS,
        notes=["French Wikipedia gives the contingent as 1,350 men: four squadrons of dragoons (De Ligne and "
               "Limburg-Styrum), four of hussars (Károlyi and Beleznay) and two free companies. The English order of "
               "battle has 11 squadrons. Each regiment's two squadrons are a unit here."])
    return battle(
        "fontenoy", "Fontenoy", "11 May 1745",
        "Saxe was besieging Tournai when Cumberland marched to its relief with the British, Hanoverian, Dutch and "
        "Austrian Pragmatic Army. Saxe met him behind a line of redoubts from the Wood of Barry to the fortified "
        "village of Fontenoy and on to Antoing. The Dutch attacks on Fontenoy and Antoing failed, and Ingoldsby "
        "never took the Eu redoubt; so the British and Hanoverian foot marched straight up between them, in one "
        "great column, through the crossfire. Before the French Guards Lord Charles Hay invited them to fire first; "
        "the British volley broke them, and the column stood in Saxe's centre for hours, beating off charge after "
        "charge, until the Irish Brigade and the last French reserves closed on it and it fell back in good order. "
        "Tournai fell, and with it much of Flanders.",
        ["Battle of Fontenoy", "Battle of Fontenoy order of battle"], [french, horse, british, dutch, austrians],
        {FRENCH: "Maurice de Saxe", ALLIED: "Prince William, Duke of Cumberland"}, book=FONTENOY_BOOK,
        more=[{"label": "Bataille de Fontenoy (French Wikipedia): the Austrian contingent",
               "url": "https://fr.wikipedia.org/wiki/Bataille_de_Fontenoy"}])


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in {v[0]: v for v in PORTRAIT_FILES.values()}.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in (fontenoy(),):
        write(b)
