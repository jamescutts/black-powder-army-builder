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

from jacobite import C, many, u, write  # also puts scripts/lists on the path
from jacobite import art as _art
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
    "George II": ("George II by Thomas Hudson.jpg", "George II, King of Great Britain and Elector of Hanover",
                  "Thomas Hudson", "1744", "50% 14%"),
    "Duc de Noailles": ("Féron - Adrien Maurice de Noailles (1678-1766) - MV 1082.jpg",
                        "Adrien Maurice, Duc de Noailles, Marshal of France", "Éloi Firmin Féron, after François de Troy",
                        "1834", "50% 18%"),
    "Prince Charles of Lorraine": ("Martin van Meytens 007.jpg", "Prince Charles Alexander of Lorraine",
                                   "Martin van Meytens", "1743", "50% 18%"),
    "Frederick II": ("Friedrich der Große - Johann Georg Ziesenis - Google Cultural Institute (cropped 2).jpg",
                     "Frederick II, King in Prussia", "Johann Georg Ziesenis", "1763", "50% 18%"),
    "Count Neipperg": ("Wilhelm-reinhard-neipperg.jpg", "Field Marshal Wilhelm Reinhard, Count Neipperg", "unknown",
                       "c. 1740", "50% 18%"),
    "Sir John Ligonier": ("Field Marshal Jean Louis Ligonier (Later Lord Ligonier), 1755 (c).jpg",
                          "Field Marshal Jean Louis Ligonier", "unknown", "c. 1755", "50% 18%"),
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


class P:
    """The Prussian Army (prussian-1740)"""
    nation, brigade, cinc = "prussian-1740", "lkp-brigade", "lkp-cinc"
    guards, infantry = "lkp-guards", "lkp-infantry"
    cuirassiers, dragoons, hussars, artillery = "lkp-cuirassiers", "lkp-dragoons", "lkp-hussars", "lkp-artillery"


FREDERICK = "Frederick the Great (Staff Rating 9)"
PRUSSIA, AUSTRIAN = "Prussian", "Austrian"
PRUSSIAN_TROOPS = ("The grenadier battalions, of the grenadier companies of two regiments, are Prussian Infantry: the "
                   "list has no grenadiers. The Gensdarmes, Garde du Corps and Karabiniers are Prussian Cuirassiers.")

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


def coming(side, name, summary, flag=None):
    """A contingent no source to hand gives unit by unit: a card saying it is still to come"""
    return {"side": side, "name": name, "summary": summary, **({"flag": flag} if flag else {})}


def battle(bid, name, date, summary, wiki, forces, sides, book=None, more=(), to_come=()):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": ART[bid]} if bid in ART else {}),
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items() if v}, "summary": summary,
            "sources": [*([{"label": f"{BOOK}, {book}"}] if book else []),
                        *({"label": f"{w} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + w.replace(" ", "_")}
                          for w in ([wiki] if isinstance(wiki, str) else wiki)), *more],
            "forces": forces, **({"toCome": list(to_come)} if to_come else {})}



def art(src, title, artist, date, page, **kw):
    """A battle's picture, without a date where its source gives none"""
    return {k: v for k, v in _art(src, title, artist, date, page, **kw).items() if v is not None}


ART = {
    "fontenoy": art("/art/pierre-lenfant-la-bataille-de-fontenoy-le-11-mai-1745-chateau-de-versailles-960.jpg",
                    "La Bataille de Fontenoy, le 11 mai 1745", "Pierre Lenfant", "c. 1760",
                    C + "Pierre_Lenfant_-_La_Bataille_de_Fontenoy,_le_11_mai_1745_(Château_de_Versailles).jpg"),
    "mollwitz": art("/art/battle-of-mollwitz-960.jpg", "The Battle of Mollwitz", "Richard Knötel", "1895",
                    C + "Battle_of_Mollwitz.webp", focus="50% 40%"),
    "soor": art("/art/bataille-de-sohr-le-rouge-960.jpg",
                "Bataille de Sohr remportée par le Roy de Prusse le 30 7bre 1745", "Georges-Louis Le Rouge", None,
                C + "Bataille_de_Sohr_remportee_par_le_Roy_de_Prusse_le_30_7bre_1745._A_Paris,_Chez_le_Sr._Le_Rouge_..."
                    "_(to_accompany)_Recueil_(IA_dr_bataille-de-sohr-remportee-par-le-roy-de-prusse-le-30-7bre-1745-a-"
                    "paris-c-11793042).jpg", focus="50% 45%"),
    "dettingen": art("/art/george-ii-at-the-battle-of-dettingen-960.jpg",
                     "George II at the Battle of Dettingen, with the Duke of Cumberland and the Earl of Holderness",
                     "John Wootton", "1743",
                     C + "John_Wootton_(c.1682-1764)_-_George_II_at_the_Battle_of_Dettingen,_with_the_Duke_of_"
                         "Cumberland_and_Robert,_4th_Earl_of_Holderness,_27_June_1743_-_NAM._1961-07-116_-_"
                         "National_Army_Museum.jpg", focus="50% 40%"),
    "rocoux": art("/art/rocoux-painting-blarenberghe-960.jpg", "The Battle of Rocoux, 11 October 1746",
                  "Louis-Nicolas van Blarenberghe", "1784", C + "Rocoux_painting_Blarenberghe.png", focus="50% 50%"),
    "lauffeld": art("/art/bataille-de-lawfeld-2-juillet-1747-960.jpeg", "Bataille de Lawfeld, 2 juillet 1747",
                    "Auguste Couder", "1836", C + "Bataille_de_Lawfeld,_2_juillet_1747.jpeg", focus="50% 40%"),
}

BB = "https://www.britishbattles.com/king-georges-war-austrian-succession/"
BRITISH_NOTE = ("British Battles names the British regiments at the battle, without their brigades or battalions: one "
                "unit to each regiment, and the brigades here are ours.")
FRANCE, AUSTRIA, DUTCH, HESSE = "/flags/france-bourbon.svg", "/flags/austria.svg", "/flags/netherlands.svg", \
    "/flags/hesse.svg"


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


# ─── Dettingen, 27 June 1743 ─────────────────────────────────────────────────────────────────────────────────

def dettingen():
    british = force(
        "dettingen-british", B, "The King's British", ALLIED,
        "The British of the Pragmatic Army, caught on the march between the Main and the Spessart hills with the French "
        "across their road at Dettingen and their guns across the river. The foot formed under fire, rode out the "
        "Maison du Roi's charge and the Gardes Françaises' rush, and broke them with their volleys; the cavalry, "
        "green and badly mounted, fared worse.",
        general(B, "George II", 8),
        [bde(B, "The First Brigade of Foot", None, 8, [
            u(B.infantry, "Howard's Buffs (3rd Foot)"),
            u(B.infantry, "Barrell's (4th Foot)"),
            u(B.infantry, "11th Foot"),
            u(B.infantry, "12th Foot"),
        ]),
         bde(B, "The Second Brigade of Foot", None, 8, [
             u(B.infantry, "13th Foot"),
             u(B.infantry, "20th Foot"),
             u(B.infantry, "Royal Scots Fusiliers (21st Foot)"),
             u(B.infantry, "Royal Welch Fusiliers (23rd Foot)"),
         ]),
         bde(B, "The Third Brigade of Foot", None, 8, [
             u(B.infantry, "31st Foot"),
             u(B.infantry, "32nd Foot"),
             u(B.infantry, "33rd Foot"),
             u(B.infantry, "37th Foot"),
         ]),
         bde(B, "The Household and the Horse", None, 7, [
             u(B.horse, "Horse Guards (3rd and 4th Troops) and Horse Grenadier Guards (2nd Troop)"),
             u(B.horse, "Royal Regiment of Horse, the Blues"),
             u(B.horse, "King's Horse"),
             u(B.horse, "7th Horse"),
         ]),
         bde(B, "The Dragoons", None, 8, [
             u(B.dragoons, "Royal Dragoons"),
             u(B.dragoons, "Royal Scots Greys"),
             u(B.dragoons, "Bland's King's Own Dragoons"),
             u(B.dragoons, "4th Dragoons"),
             u(B.dragoons, "6th Dragoons (Inniskilling)"),
             u(B.dragoons, "7th Dragoons"),
         ])],
        ALLIED_TROOPS,
        notes=[BRITISH_NOTE,
               "George II led them in person, the last British king to do so; Stair had the nominal command. The "
               "household and horse are rated 7: British Battles has the King's Horse and the Blues bolting "
               "through their own foot.",
               "The sources name no British guns; the Hanoverian battery that fired into the French foot at close "
               "range was with Ilten's Hanoverians."],
        missing=[("The 1st, 2nd and 3rd Foot Guards", "sent back with the Hanoverian Foot Guards to hold Aschaffenburg "
                                                     "when Noailles crossed into the army's rear")])
    french = force(
        "dettingen-french", F, "Gramont's Corps", FRENCH,
        "The French who crossed the Main to bar the road at Dettingen, under Noailles' nephew the Duc de Gramont. Told "
        "to hold the village and the marshy brook before it, they came out instead: the Maison du Roi charged, the "
        "Gardes Françaises followed pell-mell, masking Vallière's guns over the river, and when they broke they ran "
        "for the bridges of boats, one of which gave way.",
        general(F, "Duc de Noailles", 8),
        [bde(F, "Gramont's Foot", "Duc de Gramont", 7, [
            u(F.guards, "Gardes Françaises"),
            u(F.infantry, "Régiment de Noailles"),
            u(F.infantry, "Régiment de Chartres"),
            u(F.infantry, "Régiment du Roi"),
        ]),
         bde(F, "The Maison du Roi", "Duc d'Harcourt", 8, [
             u(F.gendarmerie, "Maison du Roi"),
             u(F.gendarmerie, "Chevau-légers de la Garde"),
         ]),
         bde(F, "Vallière's Batteries, across the Main", "Florent-Jean de Vallière", 8, [
             *many(2, F.artillery, "Vallière's guns"),
         ])],
        FRENCH_TROOPS,
        notes=["Wikipedia names only these regiments: the Gardes Françaises (Gramont's own), Noailles' and "
               "Chartres' (French Wikipedia), the Maison du Roi with its Chevau-légers, and the Régiment du Roi, "
               "in which Vauvenargues served there. One unit to each here; the brigades are ours.",
               "Noailles commanded from across the Main; Gramont, his nephew, disobeyed him and attacked, and is rated "
               "7. British Battles has some 50 French guns firing across the river: two units here."],
        missing=[("The four other brigades that followed Gramont", "French Wikipedia doesn't name them"),
                 ("The 12,000 men Noailles sent over at Aschaffenburg", "they never came into action")])
    return battle(
        "dettingen", "Dettingen", "27 June 1743",
        "The Pragmatic Army of British, Hanoverians and Austrians, with George II at its head, was starving at "
        "Aschaffenburg on the Main, and set off down the north bank for Hanau. Noailles, across the river, sent "
        "Gramont over to bar the road at Dettingen and more troops to cross behind them, and lined the south bank with "
        "guns. The allies were trapped; but Gramont came out of his position to attack, the Maison du Roi charge "
        "broke through the allied horse and was shot to pieces by the foot, and the French infantry that followed "
        "were thrown back in rout over the Main. The King led on foot after his horse bolted.",
        "Battle of Dettingen", [british, french], {ALLIED: "George II", FRENCH: "Duc de Noailles"},
        more=[{"label": "British Battles: the Battle of Dettingen (the British regiments)",
               "url": BB + "battle-of-dettingen/"},
              {"label": "Bataille de Dettingen (French Wikipedia)",
               "url": "https://fr.wikipedia.org/wiki/Bataille_de_Dettingen"}],
        to_come=[coming(ALLIED, "Ilten's Hanoverians",
                        "General von Ilten's Hanoverian foot, horse and guns, whose battery fired into the French foot "
                        "at close range. The sources to hand don't list their regiments."),
                 coming(ALLIED, "Arenberg's Austrians",
                        "The Duc d'Arenberg's and Neipperg's Austrians, whose brigade took the French foot in the "
                        "flank and won Arenberg most of the credit. The sources to hand don't list their regiments.",
                        AUSTRIA)])


# ─── Rocoux, 11 October 1746 ─────────────────────────────────────────────────────────────────────────────────

def rocoux():
    french = force(
        "rocoux-french", F, "Saxe's Army", FRENCH,
        "Saxe's army before Liège, half as large again as the allies. While a screen held the Austrians on the allied "
        "right, three columns went in against the Dutch at Ans and the British and Germans in the fortified "
        "villages of Rocoux, Varoux and Liers, and carried them by evening.",
        general(F, "Maurice de Saxe", SAXE),
        [bde(F, "The First Brigade of Foot", None, 8, [
            u(F.guards, "Gardes Françaises"),
            u(F.infantry, "Régiment de Picardie"),
            u(F.infantry, "Régiment de Navarre"),
            u(F.infantry, "Régiment d'Auvergne"),
            u(F.infantry, "Régiment de Dauphiné"),
            u(F.infantry, "Régiment de Rouergue"),
            u(F.infantry, "Régiment d'Aunis"),
            u(F.light, "Fusiliers de La Morlière"),
        ]),
         bde(F, "The Second Brigade of Foot", None, 8, [
             u(F.infantry, "Régiment de Bigorre"),
             u(F.infantry, "Régiment de Bresse"),
             u(F.infantry, "Régiment de Cambrésis"),
             u(F.infantry, "Régiment d'Enghien"),
             u(F.infantry, "Régiment de Fleury"),
             u(F.infantry, "Régiment de Gondrin"),
             u(F.infantry, "Régiment de Guise"),
         ]),
         bde(F, "The Third Brigade of Foot", None, 8, [
             u(F.infantry, "Régiment de Limousin"),
             u(F.infantry, "Régiment de Lorraine"),
             u(F.infantry, "Régiment de Mailly"),
             u(F.infantry, "Régiment de Monaco"),
             u(F.infantry, "Régiment de Montboissier"),
             u(F.infantry, "Régiment de Montmorin"),
             u(F.infantry, "Régiment de Nice"),
         ]),
         bde(F, "The Fourth Brigade of Foot", None, 8, [
             u(F.infantry, "Régiment de Nivernais"),
             u(F.infantry, "Régiment de Rohan-Rochefort"),
             u(F.infantry, "Régiment de La Tour d'Auvergne"),
             u(F.infantry, "Régiment du Vexin"),
             u(F.foreign, "Régiment de La Marck (German)"),
             u(F.foreign, "Régiment de Nassau-Saarbrück (German)"),
             u(F.foreign, "Régiment de Wittmer (Swiss)"),
         ]),
         bde(F, "The Irish", None, 8, [
             u(F.foreign, "Régiment de Clare"),
             u(F.foreign, "Régiment de Dillon"),
             *many(3, F.artillery, "French guns"),
         ]),
         bde(F, "The Horse", None, 8, [
             u(F.horse, "Carabiniers"),
             u(F.horse, "Berry Cavalerie"),
             u(F.horse, "Mestre de Camp Général Cavalerie"),
             u(F.dragoons, "Colonel-Général Dragons"),
             u(F.hussars, "Berchény Hussards"),
             u(F.hussars, "Beausobre Hussards"),
             u(F.hussars, "Polleretzky Hussards"),
         ])],
        FRENCH_TROOPS,
        notes=["French Wikipedia lists the regiments at the battle without their battalions, brigades or columns: one "
               "unit to each regiment here, and the brigades are ours. Saxe had 110,000 to 120,000 men; most of "
               "them are not in the list.",
               "Clermont-Tonnerre and Löwendahl led the two columns of the frontal attack, Contades the third, "
               "through Liège round the Dutch flank. The sources give no French guns; the three units here are ours."])
    british = force(
        "rocoux-british", B, "Ligonier's British", ALLIED,
        "The British in the allied centre, under Ligonier, fortified in the villages of Rocoux, Varoux and Liers with "
        "the Hanoverians and Hessians. Driven out of Rocoux and Varoux, they fell back in order towards the Meuse, "
        "the 13th and 26th, arriving as the battle began, forming the rearguard.",
        general(B, "Sir John Ligonier", 8),
        [bde(B, "The British Foot", None, 8, [
            u(B.infantry, "8th Foot"),
            u(B.infantry, "19th Foot"),
            u(B.infantry, "33rd Foot"),
            u(B.infantry, "43rd Foot"),
        ]),
         bde(B, "The Rearguard", None, 8, [
             u(B.infantry, "13th Foot"),
             u(B.infantry, "26th Foot"),
         ]),
         bde(B, "The British Dragoons", None, 8, [
             u(B.dragoons, "Royal Scots Greys (2nd Dragoons)"),
             u(B.dragoons, "6th Dragoons (Inniskilling)"),
             u(B.dragoons, "7th Dragoons"),
         ])],
        ALLIED_TROOPS,
        notes=[BRITISH_NOTE,
               "Most of the British army had gone home to fight the Jacobites: these few regiments are all British "
               "Battles has at Rocoux. The 13th and 26th arrive as the battle starts."])
    return battle(
        "rocoux", "Rocoux", "11 October 1746",
        "With the British army mostly called home against the Jacobites, Saxe overran the Austrian Netherlands. The "
        "allies under Charles of Lorraine stood to cover Liège, the Dutch on the left, the British and Germans in the "
        "fortified villages of the centre, the Austrians on the right behind ravines that kept them out of the fight. "
        "Saxe screened the Austrians and threw three columns at the left and centre: the Dutch held Ance for two "
        "hours before giving way, the British and Germans were driven from Rocoux and Varoux, and the allies crossed "
        "the Meuse in the dark, losing 8,000 to 10,000 men to the French 3,000 to 4,000.",
        ["Battle of Rocoux"], [french, british], {FRENCH: "Maurice de Saxe", ALLIED: "Prince Charles of Lorraine"},
        more=[{"label": "Bataille de Rocourt (French Wikipedia): the French regiments",
               "url": "https://fr.wikipedia.org/wiki/Bataille_de_Rocourt"},
              {"label": "British Battles: the Battle of Rocoux (the British regiments)", "url": BB + "battle-of-roucoux/"}],
        to_come=[coming(ALLIED, "Waldeck's Dutch",
                        "The Dutch on the allied left by Ans, who held Ance for two hours against Saxe's columns and "
                        "fell back under cover of their cavalry. The sources to hand don't list their regiments.", DUTCH),
                 coming(ALLIED, "Zastrow's Hanoverians and the Hessians",
                        "The Germans who held the fortified villages beside the British, Zastrow keeping Liers to the "
                        "end. The sources to hand don't list their regiments."),
                 coming(ALLIED, "The Austrians",
                        "The largest part of the allied army, on the right behind the ravines of the Jeker, which "
                        "played little part and covered the retreat. The sources to hand don't list their regiments.",
                        AUSTRIA)])


# ─── Lauffeld, 2 July 1747 ───────────────────────────────────────────────────────────────────────────────────

def lauffeld():
    british = force(
        "lauffeld-british", B, "Cumberland's British", ALLIED,
        "The British on the allied left by Lauffeld, back from Culloden. Cumberland pulled them out of the burning "
        "villages, then sent them back in; Lauffeld changed hands four or five times before the French held it, and "
        "Ligonier's charge with the cavalry saved the army as it fell back on Maastricht.",
        general(B, "Prince William, Duke of Cumberland", 7),
        [bde(B, "The Guards", None, 8, [
            u(B.guards, "1st Foot Guards"),
            u(B.guards, "3rd Foot Guards"),
        ]),
         bde(B, "The First Brigade of Foot", None, 8, [
             u(B.infantry, "Howard's Old Buffs (3rd Foot)"),
             u(B.infantry, "Barrell's (4th Foot)"),
             u(B.infantry, "13th Foot"),
             u(B.infantry, "Howard's (19th Foot)"),
             u(B.infantry, "Campbell's Royal Scots Fusiliers (21st Foot)"),
             u(B.infantry, "Royal Welch Fusiliers (23rd Foot)"),
         ]),
         bde(B, "The Second Brigade of Foot", None, 8, [
             u(B.infantry, "Sempill's (25th Foot)"),
             u(B.infantry, "32nd Foot"),
             u(B.infantry, "33rd Foot"),
             u(B.infantry, "36th Foot"),
             u(B.infantry, "37th Foot"),
             u(B.infantry, "Conway's (48th Foot)"),
         ]),
         bde(B, "Ligonier's Dragoons", "Sir John Ligonier", 9, [
             u(B.dragoons, "Royal Scots Greys (2nd Dragoons)"),
             u(B.dragoons, "4th Dragoons"),
             u(B.dragoons, "6th Dragoons (Inniskilling)"),
             u(B.dragoons, "7th Dragoons"),
             u(B.dragoons, "The Duke of Cumberland's Dragoons"),
         ])],
        ALLIED_TROOPS,
        notes=[BRITISH_NOTE,
               "Cumberland is rated 7 for pulling his foot out of the villages and then changing his mind; Ligonier "
               "9 for the charge Saxe said alone saved the allies. He was taken in the second, and the Greys lost "
               "nearly two-fifths of their men."])
    return battle(
        "lauffeld", "Lauffeld", "2 July 1747",
        "Cumberland, back from Culloden, came to cover Maastricht and met Saxe's army on the ridge west of the Meuse, "
        "with the Austrians on his right, the Dutch in the centre and the British, Hanoverians and Hessians in the "
        "villages of Vlytingen and Lauffeld on the left. He pulled his foot out of the villages and set them alight, "
        "then sent them back; the French found Lauffeld held, and it changed hands four or five times before they "
        "took it. When a Dutch cavalry regiment broke and the allied line gave way, Ligonier charged with sixty "
        "squadrons into the French horse massing round Wilre, and again with three regiments, and was taken; but the "
        "army got back to Maastricht.",
        ["Battle of Lauffeld"], [british], {FRENCH: "Maurice de Saxe", ALLIED: "Prince William, Duke of Cumberland"},
        more=[{"label": "British Battles: the Battle of Lauffeldt (the British regiments)",
               "url": BB + "battle-of-lauffeldt/"}],
        to_come=[coming(FRENCH, "Saxe's Army",
                        "Saxe's French, with Louis XV watching, whose foot stormed Lauffeld again and again, the Irish "
                        "Brigade losing more than 1,400 men there, and whose 150 squadrons were massing round Wilre "
                        "when Ligonier struck them. The sources to hand don't list their regiments.", FRANCE),
                 coming(ALLIED, "Frederick of Hesse-Kassel's Hessians and the Hanoverians",
                        "The Germans of the allied left, whose Hessians re-occupied Lauffeld before the French came. "
                        "The sources to hand don't list their regiments.", HESSE),
                 coming(ALLIED, "Waldeck's Dutch",
                        "The Dutch in the allied centre, who made two attacks that the French guns threw back. The "
                        "sources to hand don't list their regiments.", DUTCH),
                 coming(ALLIED, "Batthyány's Austrians",
                        "The Austrians on the allied right behind a ravine at the Spouwens, who covered the retreat. "
                        "The sources to hand don't list their regiments.", AUSTRIA)])


# ─── Mollwitz, 10 April 1741 ─────────────────────────────────────────────────────────────────────────────────

def mollwitz():
    prussians = force(
        "mollwitz-prussian", P, "Frederick's Army", PRUSSIA,
        "The young king's army in the snow before Mollwitz, deployed in two lines with too little room on the right. "
        "Römer's horse swept away its right-wing cavalry, and Frederick rode off on Schwerin's advice; but the "
        "infantry stood, beat off the Austrian horse with its fire, and advanced in its long lines until the "
        "Austrian foot broke.",
        general(P, "Frederick II", 8),
        [bde(P, "Posadowsky's Horse", "Colonel von Posadowsky", 8, [
            u(P.dragoons, "Dragoon Regiment Platen"),
            u(P.cuirassiers, "Cuirassier Regiment Prinz Heinrich"),
            u(P.dragoons, "Dragoon Regiment Bayreuth"),
            u(P.infantry, "Grenadier Battalion Puttkammer"),
        ]),
         bde(P, "Jeetze's Brigade", "Major-General von Jeetze", 8, [
             u(P.infantry, "Grenadier Battalion Buddenbrock"),
             u(P.infantry, "Grenadier Battalion Reibnitz"),
             *many(2, P.infantry, "Infantry Regiment Schwerin"),
             *many(2, P.infantry, "Infantry Regiment Prinz Leopold"),
         ]),
         bde(P, "The Margrave Karl's Brigade", "Margrave Karl of Brandenburg-Schwedt", 8, [
             *many(2, P.infantry, "Infantry Regiment Prinz Dietrich"),
             *many(2, P.infantry, "Infantry Regiment Truchsess"),
         ]),
         bde(P, "Marwitz's Brigade", "Lieutenant-General von der Marwitz", 8, [
             u(P.infantry, "Infantry Regiment Kalckstein"),
             u(P.guards, "The Guard"),
             u(P.infantry, "Grenadier Battalion Kleist"),
         ]),
         bde(P, "Prince Dietrich's Brigade", "Prince Dietrich of Anhalt-Dessau", 8, [
             *many(2, P.infantry, "Infantry Regiment Markgraf Karl"),
             *many(2, P.infantry, "Infantry Regiment Kleist"),
         ]),
         bde(P, "Bredow's Brigade", "Major-General von Bredow", 8, [
             *many(2, P.infantry, "Infantry Regiment Bredow"),
             *many(2, P.infantry, "Infantry Regiment Sydow"),
             u(P.infantry, "Grenadier Battalion Saldern"),
         ]),
         bde(P, "Prince Heinrich's Brigade", "Major-General Prince Heinrich", 8, [
             *many(2, P.infantry, "Infantry Regiment Prinz Heinrich"),
             *many(2, P.infantry, "Infantry Regiment Graevenitz"),
             u(P.infantry, "Infantry Regiment Glasenapp"),
             u(P.infantry, "Infantry Regiment Brocke"),
         ]),
         bde(P, "Schulenburg's Horse", "Lieutenant-General Count von der Schulenburg", 8, [
             u(P.dragoons, "Dragoon Regiment Schulenburg"),
             u(P.cuirassiers, "Karabiniers"),
             u(P.cuirassiers, "Gensdarmes"),
             u(P.infantry, "Grenadier Battalion Winterfeldt"),
             u(P.infantry, "Grenadier Battalion Bolstern"),
         ]),
         bde(P, "The Reserve", None, 8, [
             u(P.hussars, "Leib-Korps Hussars, under Major von Zieten"),
             *many(4, P.artillery, "Prussian guns, under Major von Merkatz"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["German Wikipedia lists the Prussian army battalion by battalion, under its brigade commanders: the "
               "brigades here are theirs. Kalckstein commanded the first line, Prince Leopold of Anhalt-Dessau the "
               "second, and Schwerin the left wing; the King led the right himself.",
               "Wikipedia gives 58 guns, most of them battalion guns: four units here.",
               "Frederick is an Average Commander here, not yet the list's Frederick the Great. When his cavalry "
               "broke he left the field on Schwerin's advice, and Schwerin, an Excellent Commander, won the battle: "
               "he may take over as commander-in-chief.",
               "Schulenburg was killed trying to rally his horse."])
    austrians = force(
        "mollwitz-austrian", A, "Neipperg's Army", AUSTRIAN,
        "Neipperg's army, caught cooking in its bivouacs round Mollwitz and formed up in haste. Römer, without "
        "orders, charged with the horse of the left wing and routed the Prussian cavalry, but was killed against "
        "the Prussian foot; the Austrian infantry, out-fired and out-drilled, gave way at dusk.",
        general(A, "Count Neipperg", 7),
        [bde(A, "Römer's Horse", "Lieutenant Field Marshal von Römer", 8, [
            u(A.dragoons, "Dragoon Regiment Althann"),
            u(A.cuirassiers, "Cuirassier Regiment Seherr"),
            u(A.cuirassiers, "Cuirassier Regiment Hohenems"),
            u(A.dragoons, "Dragoon Regiment Römer"),
            u(A.cuirassiers, "Cuirassier Regiment Lanthieri"),
            u(A.cuirassiers, "Cuirassier Regiment Birkenfeld"),
        ]),
         bde(A, "Grünne's Brigade", "Count Grünne", 8, [
             *many(2, A.infantry, "Infantry Regiment Franz von Lothringen"),
             u(A.infantry, "Infantry Regiment Schmettau"),
             u(A.infantry, "Infantry Regiment Botta"),
             u(A.infantry, "Infantry Regiment Browne"),
             u(A.artillery, "Austrian guns"),
         ]),
         bde(A, "Browne's Brigade", "Lieutenant Field Marshal Browne", 8, [
             u(A.infantry, "Infantry Regiment Kolowrat"),
             *many(2, A.infantry, "Infantry Regiment Baden"),
             u(A.infantry, "Infantry Regiment O'Gilvy"),
             u(A.infantry, "Infantry Regiment Karl von Lothringen"),
             u(A.artillery, "Austrian guns"),
         ]),
         bde(A, "The Second Line", "Count Kolowrat", 7, [
             u(A.infantry, "Infantry Regiment Alt-Daun"),
             *many(2, A.infantry, "Infantry Regiment Thüngen"),
             u(A.infantry, "Infantry Regiment Grünne"),
             *many(2, A.infantry, "Infantry Regiment Harrach"),
         ]),
         bde(A, "Berlichingen's Horse", "Baron von Berlichingen", 7, [
             u(A.cuirassiers, "Cuirassier Regiment Cordova"),
             u(A.dragoons, "Dragoon Regiment Liechtenstein"),
             u(A.dragoons, "Dragoon Regiment Batthyány"),
             u(A.cuirassiers, "Cuirassier Regiment Hohenzollern"),
             u(A.dragoons, "Dragoon Regiment Württemberg"),
             u(A.hussars, "Hussar Regiment Ghilanyi"),
             u(A.hussars, "Hussar Regiment Splenyi"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["German Wikipedia lists the Austrian army battalion by battalion, under its commanders: the brigades "
               "here are theirs, but for the second line, where Kolowrat's and Kheul's are one.",
               "Wikipedia gives 19 guns: two units here.",
               "Neipperg is rated 7 for being caught unready; Römer, who was killed, is in his brigade's command."])
    return battle(
        "mollwitz", "Mollwitz", "10 April 1741",
        "Frederick II had seized Silesia; Maria Theresa sent Neipperg to take it back, and he slipped past the Prussians "
        "to cut them off from home. Frederick found him in the snow at Mollwitz, but instead of falling on the camp "
        "took hours to deploy, giving Neipperg time to form. Römer's Austrian horse routed the Prussian cavalry of "
        "the right, and the King, persuaded the battle was lost, rode from the field. Schwerin led the infantry on: "
        "its drill and rapid fire beat off the cavalry and broke the Austrian foot, and Frederick's first battle was "
        "a victory he had not seen.",
        ["Battle of Mollwitz"], [prussians, austrians], {PRUSSIA: "Frederick II", AUSTRIAN: "Count Neipperg"},
        more=[{"label": "Schlacht bei Mollwitz (German Wikipedia): the units and officers of both armies",
               "url": "https://de.wikipedia.org/wiki/Schlacht_bei_Mollwitz"}])


# ─── Soor, 30 September 1745 ─────────────────────────────────────────────────────────────────────────────────

def soor():
    prussians = force(
        "soor-prussian", P, "Frederick's Army", PRUSSIA,
        "Frederick's army, worn down to 22,500 by the detachments of the campaign, surprised in its camp at Staudenz "
        "by an army nearly twice its size on the hills above it. It turned and attacked uphill: the cavalry of the "
        "right broke the Austrian horse, the grenadiers and foot took the Graner Koppe at the second try, and "
        "regiments that ignored their orders stormed Burkersdorf.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "The Horse of the Left", None, 8, [
            u(P.dragoons, "Dragoon Regiment Alt-Württemberg"),
            u(P.cuirassiers, "Cuirassier Regiment Gessler"),
            u(P.cuirassiers, "Cuirassier Regiment Rochow"),
            u(P.cuirassiers, "Cuirassier Regiment Bornstedt"),
        ]),
         bde(P, "The Foot of the Left", None, 8, [
             u(P.infantry, "Grenadier Battalion Grumbkow"),
             u(P.infantry, "Grenadier Battalion Stangen"),
             u(P.guards, "Grenadier Garde Battalion Retzow"),
             u(P.guards, "I/Leibgarde"),
             u(P.infantry, "Infantry Regiment Markgraf Karl"),
             u(P.infantry, "Infantry Regiment Dohna"),
             u(P.infantry, "Infantry Regiment Lehwaldt"),
             u(P.infantry, "Infantry Regiment Kalckstein"),
         ]),
         bde(P, "The Foot of the Right", None, 8, [
             u(P.infantry, "Infantry Regiment Anhalt"),
             u(P.infantry, "Grenadier Battalion Finck"),
             u(P.infantry, "Grenadier Battalion Tresckow"),
             u(P.infantry, "Grenadier Battalion Wedel"),
             u(P.infantry, "Infantry Regiment Hagen"),
             u(P.infantry, "Infantry Regiment Blanckensee"),
             u(P.infantry, "Infantry Regiment La Motte"),
         ]),
         bde(P, "The Horse of the Right", None, 8, [
             u(P.cuirassiers, "Cuirassier Regiment Buddenbrock"),
             u(P.cuirassiers, "Gensdarmes"),
             u(P.cuirassiers, "Cuirassier Regiment Kyau"),
             u(P.cuirassiers, "Cuirassier Regiment Prinz von Preussen"),
             u(P.dragoons, "Dragoon Regiment Rothenburg"),
             u(P.cuirassiers, "Garde du Corps"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["Wikipedia's order of battle gives the Prussian divisions regiment by regiment, without their "
               "commanders: one unit to each regiment or battalion it names, and its divisions are the brigades.",
               "It names no guns, and none are here."])
    austrians = force(
        "soor-austrian", A, "Prince Charles's Army", AUSTRIAN,
        "The Austro-Saxon army that marched round the Prussian camp in the night to take the Graner Koppe and fall on "
        "Frederick at dawn. The surprise failed: its horse was broken in the valley below, its foot on the hill gave "
        "way to the second Prussian assault, and Burkersdorf fell to a bayonet charge.",
        general(A, "Prince Charles of Lorraine", 7),
        [bde(A, "The Horse of the Right", None, 8, [
            u(A.dragoons, "Kohary Dragoons"),
            u(A.cuirassiers, "Palffy Cuirassiers"),
            u(A.cuirassiers, "Bretlach Cuirassiers"),
            u(A.dragoons, "Liechtenstein Dragoons"),
            u(A.cuirassiers, "Hohenems Cuirassiers"),
            u(A.cuirassiers, "St. Ignon Cuirassiers"),
        ]),
         bde(A, "The Foot of the Right, on the Graner Koppe", None, 8, [
             u(A.infantry, "Hessen-Kassel Infantry"),
             u(A.infantry, "Damnitz Infantry"),
             u(A.infantry, "Baden-Baden Infantry"),
             u(A.infantry, "Kolowrat Infantry"),
             u(A.infantry, "J. Harrach Infantry"),
             u(A.infantry, "Neipperg Infantry"),
             u(A.infantry, "Waldeck Infantry"),
             u(A.infantry, "L. Daun Infantry"),
             u(A.infantry, "Grünne Infantry"),
             u(A.infantry, "Platz Infantry"),
             u(A.infantry, "Landlau Infantry"),
             u(A.light, "A Croatian battalion"),
             *many(2, A.artillery, "The guns on the Graner Koppe"),
         ]),
         bde(A, "The Foot of the Centre", None, 7, [
             u(A.infantry, "Marschall von Bieberstein Infantry"),
             u(A.infantry, "Braunschweig-Wolfenbüttel Infantry"),
             u(A.infantry, "Bayreuth Infantry"),
             u(A.infantry, "Kokomesde de Vettes Infantry"),
             u(A.infantry, "Botta d'Adorno Infantry"),
             *many(3, A.infantry, "Imperial infantry"),
             u(A.infantry, "S. Gyulay Infantry"),
             u(A.infantry, "U. Browne Infantry"),
         ]),
         bde(A, "The Foot of the Left", None, 7, [
             u(A.infantry, "Kaiser Infantry"),
             u(A.infantry, "Karl von Lothringen Infantry"),
             u(A.infantry, "Livingstein Infantry"),
             u(A.infantry, "Wurmbrand Infantry"),
             u(A.infantry, "J. Harrach Infantry (listed again)"),
             *many(3, A.grenadiers, "Grenadier battalion"),
             u(A.grenadiers, "Converged elite companies"),
         ]),
         bde(A, "The Horse of the Left", None, 7, [
             u(A.cuirassiers, "Bernes Cuirassiers"),
             u(A.cuirassiers, "Serbelloni Cuirassiers"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["Wikipedia's order of battle gives the Austro-Saxon divisions regiment by regiment, without their "
               "commanders: one unit to each regiment it names, its spellings kept, and its divisions are the "
               "brigades. It lists J. Harrach's regiment twice, and doesn't say which regiments were Saxon: all are "
               "on the Austrian list here.",
               "It names no guns; the account has the Austrian guns on the Graner Koppe firing into the Prussian "
               "camp and the attack up the hill: two units here.",
               "Prince Charles is rated 7, the division commanders 8 on the right, where the fighting was, and 7 "
               "elsewhere."])
    return battle(
        "soor", "Soor", "30 September 1745",
        "After Hohenfriedberg Frederick lingered in Bohemia, his army whittled down to 22,500, in a camp at Staudenz "
        "overlooked by the Graner Koppe hill. Prince Charles marched round it in the night with 40,000 Austrians and "
        "Saxons and at dawn opened fire from the hill. Frederick turned his army to face them under fire: the "
        "cavalry of his right broke the Austrian horse, his grenadiers and foot took the hill at the second attempt, "
        "and regiments that disobeyed orders to stand stormed Burkersdorf and its battery, and the Austrian line "
        "fell apart.",
        ["Battle of Soor"], [prussians, austrians], {PRUSSIA: "Frederick II", AUSTRIAN: "Prince Charles of Lorraine"})


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in {v[0]: v for v in PORTRAIT_FILES.values()}.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in (mollwitz(), dettingen(), fontenoy(), soor(), rocoux(), lauffeld()):
        write(b)
