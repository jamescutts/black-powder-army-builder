"""
Writes the forces of the War of the Spanish Succession's battles (src/data/battles/<id>.json) on The Last Argument
of Kings' points-free lists (scripts/lists/last_argument_of_kings.py): the British Army in Europe (with its Allied
Infantry and Dragoons for the Dutch and the German princes' contingents in Anglo-Dutch pay), the Austrian Army for
Prince Eugene's Imperials, and the French Army in Europe, which stands too for the Bavarians and Philip V's Spanish.
Also the war's two great fleet actions, which link out to Fleet Ledger.

The book has the Duke of Marlborough and Prince Eugene as named commanders, Holcroft Blood's guns and the Dutch
platoon firing of this war, but no scenarios or lists for its battles, so the forces come from Wikipedia: Blenheim
from its order of battle, Villaviciosa from its Bourbon deployment, the rest from the battles' accounts (in English,
and for the smaller battles the German, Italian, Dutch, Spanish and Catalan articles too), with British Battles' lists
of the British regiments at Blenheim, Ramillies, Oudenarde and Malplaquet.

    python3 scripts/forces/spanish_succession.py && npm run check:forces

Summaries are our own words.
"""

import time

from jacobite import C, many, u, write  # also puts scripts/lists on the path
from jacobite import art as _art
from awi_portraits import PUBLIC, fetch, local_name, portrait  # noqa: E402

CAMPAIGN = "spanish-succession"
ALLIED, FRANCO_BAVARIAN, FRENCH, BOURBON, IMPERIAL = "Allied", "Franco-Bavarian", "French", "Bourbon", "Imperial"

AVERAGE, POOR, EXCELLENT = "Average Commander (Staff Rating 8)", "Poor Commander (Staff Rating 7)", \
    "Excellent Commander (Staff Rating 9)"
RATED = {9: EXCELLENT, 8: AVERAGE, 7: POOR}
MARLBOROUGH = "The Duke of Marlborough (Staff Rating 9, 1704-1711 only)"
EUGENE = "Prince Eugene of Savoy (Staff Rating 9, 1690-1738 only)"

# The generals who lead a side or a force, by the names the forces give them: public-domain portraits from Wikimedia
# Commons, served from public/portraits at 250px. Marlborough's and Eugene's are their lists' own.
PORTRAIT_FILES = {
    "The Duke of Marlborough": ("1st Duke of Marlborough.jpg", "John Churchill, 1st Duke of Marlborough",
                                "Godfrey Kneller", "1702", "50% 14%"),
    "Prince Eugene of Savoy": ("Prince Eugene of Savoy - Kupetzky.jpg", "Prince Eugene of Savoy", "Jan Kupecký", "1717",
                               "50% 18%"),
    "Marshal Tallard": ("Portrait du comte de Tallard, en buste, de 3-4 dirigé à droite - estampe - btv1b8408689c.jpg",
                        "Camille d'Hostun, Comte de Tallard, Marshal of France", "unknown engraver", None, "50% 20%"),
    "Duc de Villeroi": ("Caminade - François de Neufville de Villeroy (1644-1730) - MV 1043.jpg",
                        "François de Neufville, Duc de Villeroy, Marshal of France", "Alexandre-François Caminade",
                        "1834–1835", "50% 16%"),
    "Duc de Vendôme": ('Workshop or follower of Santerre - "Louis-Joseph de Bourbon, duc de Vendôme" - Blois.jpg',
                       "Louis-Joseph de Bourbon, Duc de Vendôme", "workshop or follower of Jean-Baptiste Santerre",
                       "1715–1723", "50% 18%"),
    "Marshal Villars": ("Rigaud - Claude Louis Hector de Villars - Château de Vaux-le-Vicomte.jpg",
                        "Claude Louis Hector, Duc de Villars, Marshal of France", "Hyacinthe Rigaud", "1704",
                        "50% 22%"),
    "Duke of Berwick": ("James FitzJames 1st Duke of Berwick.jpg", "James FitzJames, 1st Duke of Berwick",
                        "Charles-Émile Callande de Champmartin, after a 17th-century portrait", "1833–1834",
                        "50% 12%"),
    "Earl of Galway": ("Henri de Massue, Marquis de Ruvigny, 1st Earl of Galway, attributed to Michael Dahl "
                       "(1659-1743).jpg", "Henri de Massue, Marquis de Ruvigny, 1st Earl of Galway",
                       "attributed to Michael Dahl", None, "50% 18%"),
    "Guido Starhemberg": ("Johann Kupetzky - Porträt eines Adeligen (Guido Graf Starhemberg) - 4268 - Österreichische "
                          "Galerie Belvedere.jpg", "Guido, Count Starhemberg", "Jan Kupecký", "1710", "50% 18%"),
    "Duke of Orléans": ("Portrait of Philippe d'Orléans, Duke of Orléans in armour by Jean-Baptiste Santerre.png",
                        "Philippe, Duke of Orléans", "Jean-Baptiste Santerre", "c. 1710–1717", "50% 25%"),
    "Maximilian II Emanuel, Elector of Bavaria": ("Max Emanuel als Feldherr-Vivien, 1706.jpg",
                                                  "Maximilian II Emanuel, Elector of Bavaria", "Joseph Vivien", "1706",
                                                  "50% 16%"),
    "Margrave of Baden": ("HGM Ludwig Wilhelm von Baden Baden.jpg", "Louis William, Margrave of Baden-Baden",
                          "unknown", "c. 1705", "50% 12%"),
    "Lord Overkirk": ("Hendrik van Nassau-Ouwerkerk.jpg", "Henry de Nassau, Lord Overkirk", "after Godfrey Kneller",
                      "c. 1700", "50% 22%"),
    "Earl of Albemarle": ("Arnold Joost van Keppel, 1st Earl of Albemarle by Sir Godfrey Kneller, Bt.jpg",
                          "Arnold Joost van Keppel, 1st Earl of Albemarle", "Godfrey Kneller", "c. 1700", "50% 28%"),
    "Victor Amadeus II, Duke of Savoy": ("Maria Giovanna Battista Clementi, La Clementina, Portrait of Victor Amadeus "
                                         "II of Savoy, during the siege of Turin (1706), Reggia di Venaria (from Castle "
                                         "of Racconigi).jpg", "Victor Amadeus II of Savoy during the siege of Turin",
                                         "Maria Giovanna Clementi", "1730–1740", "50% 4%"),
    "Earl Stanhope": ("James Stanhope, 1st Earl Stanhope by Sir Godfrey Kneller, Bt.jpg",
                      "James Stanhope, 1st Earl Stanhope", "Godfrey Kneller", "c. 1705–1710", "50% 20%"),
    "Leopold of Anhalt-Dessau": ("Fürst Leopold von Anhalt-Dessau (Pesne-Werkstatt).jpg",
                                 "Leopold I, Prince of Anhalt-Dessau", "workshop of Antoine Pesne", None, "50% 18%"),
    "Count Reventlow": ("CDReventlow.jpg", "Christian Detlev von Reventlow", "Martin Bernigeroth", None, "50% 20%"),
}
PORTRAITS = {name: portrait(file, title, artist, date, focus)
             for name, (file, title, artist, date, focus) in PORTRAIT_FILES.items()}

NOTES = [
    "The Last Argument of Kings has no scenario lists for this war: the force is built from Wikipedia's order of "
    "battle or account of the battle.",
    "Staff Ratings are ours: 8, or 7 for a commander who was beaten or let his men down (or where the list needs one "
    "at 7), and the book's own for Marlborough and Prince Eugene.",
    "The armies of this war were coalitions: each force here is one contingent or wing of its army, so it seldom keeps "
    "to the list's shares of each troop type, which are meant for a whole army.",
]
BATTALION = "One unit to each battalion, or to each regiment of horse (two small ones of a brigade together)."
PAIRS = ("One unit to about two battalions or six squadrons, to keep an army of this size playable: the British "
         "regiments, mostly of one battalion, are paired. Where the account gives a contingent's numbers but not its "
         "regiments, its units are named for it.")
ALLIED_TROOPS = (
    "The book has Allied Infantry and Dragoons stand for the Dutch, Hessians and Hanoverians (p. 25); here they stand "
    "too for the Danes, Prussians, Swiss and other troops in Anglo-Dutch pay. The Dutch battalions take the Platoon "
    "Firing of this war, grenadier battalions the Grenadiers upgrade. Allied Dragoons stand for all their horse, which "
    "the list has no other template for.")
FRENCH_TROOPS = ("The Swiss, German, Walloon, Italian and Irish regiments are Foreign Infantry. The Maison du Roi and "
                 "Gendarmerie are Gendarmerie, the other regiments of horse French Line Cavalry.")
BAVARIAN_TROOPS = ("The book has no list for the Elector's army: it's built from the French one, the Bavarian foot as "
                   "French Infantry and the Elector's Leibgarde as Guards, his cuirassiers as Line Cavalry.")
SPANISH_TROOPS = ("The book has no list for Philip V's army: it's built from the French one, the Spanish and Walloon "
                  "Guards as French Guards, the line regiments as French Infantry and the horse as Line Cavalry "
                  "(the Guardias de Corps as Gendarmerie) and Dragoons.")
IMPERIAL_TROOPS = ("The Prussians, Danes and the German princes' contingents with Prince Eugene are built from the "
                   "Austrian list: their foot Austrian Infantry (their grenadier battalions Grenadiers), their horse "
                   "Cuirassiers or Dragoons as they were.")
SAVOY_TROOPS = ("The book has no list for the Duke of Savoy's army: it's built from the French one, his foot as "
                "French Infantry and his horse as Line Cavalry.")
CONTINGENTS = ("One unit to about two battalions or six squadrons. Where the account gives a contingent's numbers but "
               "not its regiments, its units are named for it.")
AUSTRIAN_EIGHTS = "The Austrian list allows no more than three commanders at Staff Rating 8: the others are 7."

GRENADIERS = "grenadiers-allied-infantry"
PLATOON = "platoon-firing-allied-infantry"
BLOOD = "colonel-holcroft-blood-artillery"

ENGLAND, BRITAIN, AUSTRIA, DUTCH, BAVARIA, SPAIN, PRUSSIA, SAVOY = (
    "/flags/england.svg", "/flags/britain-1707.svg", "/flags/austria.svg", "/flags/netherlands.svg",
    "/flags/bavaria.svg", "/flags/spain-burgundy.svg", "/flags/prussia.png", "/flags/savoy.svg")


class F:
    """The French Army in Europe (french-1700)"""
    nation, brigade, cinc = "french-1700", "lkf-brigade", "lkf-cinc"
    guards, infantry, foreign, militia = "lkf-guards", "lkf-infantry", "lkf-foreign", "lkf-militia"
    gendarmerie, horse, dragoons, hussars = "lkf-gendarmerie", "lkf-line-cavalry", "lkf-dragoons", "lkf-hussars"
    artillery = "lkf-artillery"


class B:
    """The British Army in Europe (british-1700), with its Allied Infantry and Dragoons"""
    nation, brigade, cinc = "british-1700", "lkb-brigade", "lkb-cinc"
    guards, infantry = "lkb-guards", "lkb-infantry"
    horse, dragoons, artillery = "lkb-horse", "lkb-dragoons", "lkb-artillery"
    allied, allied_dragoons = "lkb-allied-infantry", "lkb-allied-dragoons"


class A:
    """The Austrian Army (austrian-1700)"""
    nation, brigade, cinc = "austrian-1700", "lka-brigade", "lka-cinc"
    grenadiers, infantry = "lka-grenadiers", "lka-infantry"
    cuirassiers, dragoons, artillery = "lka-cuirassiers", "lka-dragoons", "lka-artillery"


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


def force(fid, L, name, side, summary, command, brigades, troops, scale, notes=(), flag=None, missing=()):
    d = {"id": fid, "nationId": L.nation, "name": name, "side": side, "summary": summary,
         "notes": [*NOTES, scale, troops, *notes]}
    if (who := command[0].get("name")) in PORTRAITS:
        d["portrait"] = PORTRAITS[who]
    if flag:
        d["flag"] = flag
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = command
    d["brigades"] = brigades
    return d


def battle(bid, name, date, summary, wiki, forces, sides, more=()):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": ART[bid]} if bid in ART else {}),
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items() if v}, "summary": summary,
            "sources": [*({"label": f"{w} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + w.replace(" ", "_")}
                          for w in ([wiki] if isinstance(wiki, str) else wiki)), *more],
            "forces": forces}


def art(src, title, artist, date, page, **kw):
    """A battle's picture, without a date where its source gives none"""
    return {k: v for k, v in _art(src, title, artist, date, page, **kw).items() if v is not None}


HUCHTENBURGH = "after Jan van Huchtenburgh"
ART = {
    "schellenberg": art("/art/battle-of-schellenberg-huchtenburgh-960.jpg", "The Battle of the Schellenberg",
                        "Jan van Huchtenburgh", "c. 1704", C + "Prince_Eugene's_battle_of_Schellenberg_(cropped).webp"),
    "blenheim": art("/art/the-battle-of-blenheim-huchtenburgh-960.jpg", "The Battle of Blenheim (or Höchstädt), 1704",
                    HUCHTENBURGH, "c. 1720–1730",
                    C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Blenheim_(or_"
                        "H%C3%B6chst%C3%A4dt),_1704._-_RCIN_404899_-_Royal_Collection.jpg"),
    "ramillies": art("/art/de-slag-bij-ramillies-960.jpg",
                     "De slag bij Ramillies tussen de Fransen en de Geallieerden, 23 mei 1706", "unknown", "1706–1710",
                     C + "De_slag_bij_Ramillies_tussen_de_Fransen_en_de_Geallieerden,_23_mei_1706,_SK-A-4061.jpg"),
    "turin": art("/art/karl-von-blaas-die-schlacht-bei-turin-1706-960.jpg", "Die Schlacht bei Turin 1706",
                 "Karl von Blaas", "1864",
                 C + "Karl_von_Blaas_-_Die_Schlacht_bei_Turin_1706_-_2734_-_Kunsthistorisches_Museum.jpg"),
    "almansa": art("/art/balaca-battle-of-almansa-960.jpg", "The Battle of Almansa", "Ricardo Balaca", None,
                   C + "Balaca-Battle_of_Almansa.jpg"),
    "oudenarde": art("/art/the-battle-of-oudenarde-huchtenburgh-960.jpg", "The Battle of Oudenarde, 1708", HUCHTENBURGH,
                     "c. 1720–1730",
                     C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Oudenarde,_"
                         "1708._-_RCIN_404900_-_Royal_Collection.jpg"),
    "malplaquet": art("/art/the-battle-of-malplaquet-huchtenburgh-960.jpg", "The Battle of Malplaquet, 1709",
                      HUCHTENBURGH, "c. 1720–1730",
                      C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Malplaquet,_"
                          "1709_-_RCIN_404898_-_Royal_Collection.jpg"),
    "villaviciosa": art("/art/alaux-bataille-de-villaviciosa-960.jpg", "Bataille de Villaviciosa, 10 décembre 1710",
                        "Jean Alaux", "1836", C + "Vendome-and-PhilipV.jpg"),
    "denain": art("/art/alaux-bataille-de-denain-960.jpg", "Bataille de Denain, 24 juillet 1712", "Jean Alaux", "1839",
                  C + "Villars_a_Denain1.jpg"),
    "chiari": art("/art/the-battle-of-chiari-huchtenburgh-960.jpg", "The Battle of Chiari, 1701", HUCHTENBURGH,
                  "c. 1720–1730",
                  C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Chiari,_1701_-_"
                      "RCIN_404897_-_Royal_Collection.jpg"),
    "luzzara": art("/art/the-battle-of-luzzara-huchtenburgh-960.jpg", "The Battle of Luzzara, 1702", HUCHTENBURGH,
                   "c. 1720–1730",
                   C + "Copy_after_Jan_van_Huchtenburgh_(Haarlem_1647-Amsterdam_1733)_-_The_Battle_of_Luzzara,_1702._-_"
                       "RCIN_404901_-_Royal_Collection.jpg"),
    "friedlingen": art("/art/battle-of-friedlingen-saint-simon-960.jpg", "The Battle of Friedlingen",
                       "unknown engraver, for Saint-Simon's memoirs", None, C + "BattleOfFriedlingen.jpg"),
    "hochstadt-1703": art("/art/haussard-hochstadt-1703-960.jpg", "The Battle of Höchstädt, 1703",
                          "Jean-Baptiste Haussard", "1703", C + "Haussard_-_Guerre_de_succession_d'Espagne.jpg"),
    "cassano-1705": art("/art/martin-battle-of-cassano-1705-960.jpg", "The Battle of Cassano, 1705",
                        "Jean-Baptiste Martin", None, C + "Jean_Baptiste_Martin_Schlacht_bei_Cassano_1705.jpg"),
    "calcinato": art("/art/martin-battle-of-calcinato-1706-960.jpg", "The Battle of Calcinato, 1706",
                     "Jean-Baptiste Martin", None, C + "Jean_Baptiste_Martin_Schlacht_bei_Calcinato_1706.jpg"),
    "wynendael": art("/art/webbs-attack-at-wijnendale-1708-960.jpg", "Webb's attack at the Battle of Wijnendale, 1708",
                     "unknown engraver", "c. 1873", C + "Webb's_attack_at_the_battle_of_Wijnendale,_1708.jpg"),
    "saragossa-1710": art("/art/batalla-de-zaragoza-1710-960.jpg", "The Battle of Saragossa, 1710", "unknown", None,
                          C + "Batalla_de_Zaragoza-1710.jpg"),
    "brihuega": art("/art/slag-bij-brihuega-1710-960.jpg", "Slag bij Brihuega in Castilië, 1710", "unknown", "1710",
                    C + "Slag_bij_Brihuega_in_Castili%C3%AB,_1710_den_9_Nov._1710_heeft_sig_de_Stad_Aire_met_accoort_"
                        "over_gegeven_(titel_op_object),_RP-P-OB-83.328.jpg"),
    "vigo-bay": art("/art/battle-of-vigo-bay-1702-960.jpg", "The Battle of Vigo Bay, 1702", "Ludolf Bakhuizen", None,
                    C + "Battle_of_Vigo_Bay_1702.webp"),
    "malaga-1704": art("/art/battle-of-malaga-1704-960.jpg", "The Battle of Malaga, 13 August 1704", "Isaac Sailmaker",
                       None, C + "Battle_of_Malaga,_1704.jpg"),
}

BB = "https://www.britishbattles.com/war-of-the-spanish-succession/"
FLEET = "https://fleet-ledger.shakosandsprues.com/wars/spanish-succession/battles/"


def british_battles(battle_name, path):
    return {"label": f"British Battles: the {battle_name} (the British regiments)", "url": BB + path + "/"}


# ─── Schellenberg, 2 July 1704 ────────────────────────────────────────────────────────────────────────────────

def schellenberg():
    allied = force(
        "schellenberg-allied", B, "Marlborough's Storming Columns", ALLIED,
        "The vanguard of Marlborough's army, at the foot of the Schellenberg after a fifteen-mile march: a forlorn hope "
        "of Guards grenadiers, Goor's stormers carrying fascines, two echelons of eight battalions each, English, Dutch, "
        "Hanoverian and Hessian, and the horse and dragoons waiting below. Twice thrown back from the breastworks, "
        "they went in a third time as Baden broke in on the flank.",
        general(B, "The Duke of Marlborough", MARLBOROUGH),
        [bde(B, "The Forlorn Hope", "Viscount Mordaunt", 8, [
            u(B.guards, "Grenadiers of the 1st Foot Guards, with Colonel Munden"),
        ]),
         bde(B, "Goor's Stormers", "Lieutenant-General Johan Wijnand van Goor", 8, [
             *many(2, B.infantry, "English and Scots stormers"),
             *many(2, B.allied, "Dutch and German stormers"),
         ]),
         bde(B, "Withers's Echelon", "Major-General Henry Withers", 8, [
             *many(4, B.infantry, "English battalions"),
             *many(2, B.allied, "Dutch battalions", PLATOON),
             u(B.allied, "Hanoverian battalion"),
             u(B.allied, "Hessian battalion"),
         ]),
         bde(B, "Horn's Echelon", "Count Horn", 7, [
             *many(3, B.infantry, "English and Scots battalions"),
             *many(3, B.allied, "Dutch battalions", PLATOON),
             *many(2, B.allied, "Hanoverian and Hessian battalions"),
         ]),
         bde(B, "The Reserve", None, 8, [
             *many(4, B.allied, "Reserve battalions sent to Baden"),
         ]),
         bde(B, "Lumley's Horse", "Lieutenant-General Henry Lumley", 8, [
             *many(3, B.horse, "English horse"),
             *many(2, B.dragoons, "English dragoons"),
         ]),
         bde(B, "Hompesch's Dutch Horse", "Count Reynard van Hompesch", 8, [
             *many(4, B.allied_dragoons, "Dutch horse"),
         ]),
         bde(B, "Blood's Guns", "Colonel Holcroft Blood", 8, [
             u(B.artillery, "Blood's batteries by Berg", BLOOD),
             u(B.artillery, "Blood's batteries by Berg"),
         ])],
        ALLIED_TROOPS, BATTALION,
        notes=["Wikipedia gives the attack's shape rather than its regiments: a forlorn hope of 80 grenadiers of the "
               "1st Guards, 5,850 stormers drawn 130 men from each battalion (four units here), two echelons of eight "
               "battalions under Withers and Horn, and Lumley's and Hompesch's 35 squadrons, British and Dutch (nine "
               "units). Eight of the reserve battalions went to support Baden's breakthrough: four units.",
               "Goor was killed in the first assault; Horn is rated 7 for the list, which needs one commander at 7.",
               "Holcroft Blood's guns, the book's upgrade, ranged on the summit from beside Berg."])
    baden = force(
        "schellenberg-baden", A, "Baden's Imperials", ALLIED,
        "The Margrave of Baden's wing, half an hour behind Marlborough: a brigade of Imperial grenadiers that crossed "
        "the Kaibach and found the line between the town walls and the hill almost unmanned, broke in, beat off d'Arco's "
        "dismounted dragoons and came up behind the defenders of the summit.",
        general(A, "Margrave of Baden", 8),
        [bde(A, "The Imperial Grenadiers", None, 8, [
            *many(3, A.grenadiers, "Imperial grenadiers"),
        ]),
         bde(A, "Baden's Foot", None, 7, [
             *many(4, A.infantry, "Imperial battalions"),
             u(A.artillery, "Imperial guns"),
         ])],
        IMPERIAL_TROOPS, BATTALION,
        notes=["Wikipedia has a brigade of Imperial grenadiers, three of whose companies drove off the French "
               "dragoons, and Baden's Imperial troops behind them, without their numbers: the units here are ours.",
               "Baden had his horse shot from under him and was wounded in the foot."],
        flag=AUSTRIA)
    arco = force(
        "schellenberg-franco-bavarian", F, "D'Arco's Franco-Bavarians", FRANCO_BAVARIAN,
        "The 12,000 men sent to hold the Schellenberg, the best of the Bavarian army, the Elector's Guards and the "
        "Prince Electoral's regiment among them, and seven French battalions, behind breastworks still half dug, with "
        "de la Colonie's grenadiers on the open summit under Blood's fire.",
        general(F, "Count d'Arco", 7),
        [bde(F, "The Elector's Guards", "Marquis de Maffei", 8, [
            *many(2, F.guards, "Bavarian Leibgarde"),
            *many(2, F.infantry, "Regiment Kurprinz"),
            *many(4, F.infantry, "Bavarian battalions"),
        ]),
         bde(F, "The Bavarian Line", None, 8, [
             *many(8, F.infantry, "Bavarian battalions"),
             *many(2, F.artillery, "The guns in Gustavus's fort"),
         ]),
         bde(F, "The French", "Comte de Lée", 8, [
             u(F.foreign, "De la Colonie's Grenadiers Rouges"),
             *many(6, F.infantry, "French battalions"),
             *many(2, F.artillery, "The guns by the Boschberg wood"),
         ]),
         bde(F, "The Dragoons", None, 7, [
             *many(2, F.dragoons, "French dragoons"),
             u(F.dragoons, "Bavarian dragoons"),
         ]),
         bde(F, "The Garrison of Donauwörth", "Colonel Du Bordet", 7, [
             u(F.infantry, "French battalion"),
             *many(2, F.militia, "Bavarian militia"),
         ])],
        BAVARIAN_TROOPS, BATTALION,
        notes=["Wikipedia gives the garrison as 16 Bavarian and seven French battalions, six squadrons of French "
               "dragoons and three of Bavarian, and 16 guns (four units here); in Donauwörth, a French battalion "
               "and two of Bavarian militia. Its regiments, beyond the Guards and the Prince Electoral's, aren't "
               "named.",
               "De la Colonie's regiment, French-officered in the Elector's pay, is Foreign Infantry. Du Bordet shut "
               "the town's gates and left the Schellenberg's flank to Baden."],
        flag=BAVARIA)
    return battle(
        "schellenberg", "Schellenberg", "2 July 1704",
        "After his long march from the Rhine to the Danube, Marlborough needed a crossing and a magazine, and chose "
        "Donauwörth. Count d'Arco held the Schellenberg heights above the town with 12,000 Franco-Bavarians in "
        "half-finished works. Rather than lay siege, Marlborough stormed the hill that evening; his first attacks were "
        "thrown back with terrible loss, until the Margrave of Baden's men broke in where the defences were weakest "
        "and the defenders fled for the Danube.",
        "Battle of Schellenberg", [allied, baden, arco],
        {ALLIED: "The Duke of Marlborough", FRANCO_BAVARIAN: "Count d'Arco"})


# ─── Blenheim, 13 August 1704 ─────────────────────────────────────────────────────────────────────────────────

def blenheim():
    cutts = force(
        "blenheim-cutts", B, "Cutts's Column and the British", ALLIED,
        "The allied left, facing the village of Blenheim across the Nebel: Lord Cutts's column of English, Scots, "
        "Hessian and Hanoverian foot, whose attacks shut twenty-seven French battalions up in the village, with the "
        "British horse and dragoons, Orkney's British brigade in the centre, and Holcroft Blood's guns.",
        general(B, "The Duke of Marlborough", MARLBOROUGH),
        [bde(B, "Rowe's Brigade", "Brigadier-General Archibald Rowe", 7, [
            u(B.infantry, "Howe's (15th Foot)"),
            u(B.infantry, "The Welch Fusiliers (23rd Foot)"),
            u(B.infantry, "Marlborough's (24th Foot)"),
            u(B.infantry, "The Scots Fusiliers (21st Foot)"),
            u(B.infantry, "North and Grey's (10th Foot)"),
        ]),
         bde(B, "Ferguson's Brigade", "Brigadier-General James Ferguson", 8, [
             u(B.infantry, "Derby's (16th Foot)"),
             u(B.infantry, "Ferguson's Cameronians (26th Foot)"),
             u(B.infantry, "The Royal Regiment of Ireland (18th Foot)"),
             u(B.infantry, "The Royal Regiment of Foot, 2nd Battalion (1st Foot)"),
             u(B.guards, "1st Regiment of Foot Guards"),
         ]),
         bde(B, "Wilkes's Hessians", "Major-General John Wilkes", 8, [
             u(B.allied, "Prinz Wilhelm"),
             u(B.allied, "Erbprinz von Hessen-Kassel"),
             u(B.allied, "Hessian Grenadiers", GRENADIERS),
             u(B.allied, "Hessian Leibregiment"),
             u(B.allied, "Wartensleben"),
         ]),
         bde(B, "St Paul's Hanoverians", "Major-General St Paul", 8, [
             u(B.allied, "De Luc (Celle)"),
             u(B.allied, "De Breuil (Celle)"),
             u(B.allied, "Gauvin (Hanover)"),
             *many(2, B.allied, "Hanoverian Guard"),
         ]),
         bde(B, "Webb's Brigade", "Major-General John Richmond Webb", 8, [
             u(B.infantry, "Churchill's, the Buffs (3rd Foot)"),
             u(B.infantry, "Meredyth's (37th Foot)"),
             u(B.infantry, "The Queen's (8th Foot)"),
             u(B.infantry, "The Royal Regiment of Foot, 1st Battalion (1st Foot)"),
         ]),
         bde(B, "Lumley's Horse", "Lieutenant-General Henry Lumley", 8, [
             u(B.horse, "The King's Carabiniers (9th Horse) and a squadron of Wood's (4th Horse)"),
             u(B.horse, "Schomberg's (8th Horse)"),
             u(B.horse, "The Queen's Regiment of Horse (2nd Horse)"),
             u(B.horse, "A squadron each of Plymouth's (4th Horse) and Cadogan's (7th Horse)"),
         ]),
         bde(B, "Ross's Dragoons", "Major-General Charles Ross", 8, [
             u(B.dragoons, "Ross's Dragoons (5th Dragoons)"),
             u(B.dragoons, "The Grey Dragoons (2nd Dragoons)"),
             u(B.allied_dragoons, "Erbprinz von Hessen-Kassel Dragoons"),
         ]),
         bde(B, "The Artillery", "Colonel Holcroft Blood", 8, [
             u(B.artillery, "Sakers", BLOOD),
             *many(2, B.artillery, "Sakers"),
             u(B.artillery, "Howitzers and demi-culverins"),
             *many(2, B.artillery, "3-pounders"),
         ])],
        ALLIED_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle gives Cutts's column brigade by brigade, with Orkney's division (Webb's "
               "brigade) of the centre: its brigades are kept. Palmes' and Wood's brigades of horse are Lumley's here, "
               "four units of their eleven squadrons.",
               "Blood's guns: three batteries of ten sakers, one of four howitzers, one of six demi-culverins and two "
               "of 3-pounders, 52 guns in six units. The book's Holcroft Blood is on one of them.",
               "Rowe was shot down leading Rowe's brigade against the palisades of Blenheim, which threw it back."],
        flag=ENGLAND)
    centre = force(
        "blenheim-centre", B, "Churchill's Centre", ALLIED,
        "The allied centre under Marlborough's brother Charles Churchill: the Hanoverian, Hessian, Dutch, Prussian, "
        "Swiss and Danish foot, and behind them the great mass of horse that crossed the Nebel, beat off the "
        "Gendarmerie and broke Tallard's thin line of cavalry and infantry in the evening.",
        general(B, "Charles Churchill", 8),
        [bde(B, "D'Herleville's Brigade", "Major-General d'Herleville", 8, [
            u(B.allied, "Schöpping (Hesse)"),
            u(B.allied, "Stückrad (Hesse)"),
            u(B.allied, "D'Herleville (Hanover)"),
            u(B.allied, "Von Tozin (Celle)"),
            u(B.allied, "Hulsen (Hanover)"),
        ]),
         bde(B, "Seckendorff's Württembergers", "Brigadier-General Friedrich Heinrich von Seckendorff", 8, [
             u(B.allied, "Württemberg Regiment Stenfels"),
             u(B.allied, "Württemberg Regiment Hermann"),
             u(B.allied, "Württemberg Grenadiers", GRENADIERS),
             u(B.allied, "Seckendorff's (Ansbach)"),
         ]),
         bde(B, "Holstein-Beck's Brigade", "Prince of Holstein-Beck", 7, [
             u(B.allied, "Heidebrecht (Ansbach)"),
             u(B.allied, "Stürler (Swiss)"),
             u(B.allied, "Hirzel (Swiss)"),
             u(B.allied, "Rechteren (Dutch)", PLATOON),
             u(B.allied, "Goor (Dutch)", PLATOON),
         ]),
         bde(B, "Pallandt's Brigade", "Major-General Johan van Pallandt", 8, [
             u(B.allied, "Bynheim (Palatine)"),
             u(B.allied, "Schwerin (Mecklenburg)"),
             u(B.allied, "De Varenne (Prussian)"),
             u(B.allied, "Wulffen (Prussian)"),
             u(B.allied, "Erbprinz von Hessen-Kassel (Prussian)"),
         ]),
         bde(B, "Rantzau's Hanoverians", "Major-General von Rantzau", 8, [
             *many(2, B.allied, "Rantzau (Celle)"),
             u(B.allied, "Bernsdorff (Celle)"),
             u(B.allied, "Teckelenberg (Hanover)"),
             u(B.allied, "St Paul (Hanover)"),
         ]),
         bde(B, "Bülow's Horse", "Lieutenant-General Cuno Josua von Bülow", 8, [
             u(B.allied_dragoons, "Leib and Voigt's Horse (Hanover)"),
             u(B.allied_dragoons, "Noyelles' Horse"),
             u(B.allied_dragoons, "Bülow's Dragoons (Hanover)"),
             u(B.allied_dragoons, "Viller's Dragoons (Celle)"),
             u(B.allied_dragoons, "Bothmer's Dragoons (Celle)"),
         ]),
         bde(B, "Hompesch's Horse", "Lieutenant-General Count Hompesch", 8, [
             u(B.allied_dragoons, "Hessian Leib Horse and Spiegel's Carabiniers"),
             u(B.allied_dragoons, "Schulenburg's Dragoons and Breidenbach's Horse (Hanover)"),
             u(B.allied_dragoons, "Erbach's and Baldwin's Horse (Dutch)"),
             u(B.allied_dragoons, "Schmettau's Dragoons (Ansbach)"),
         ]),
         bde(B, "East Frisia's Horse", "Count of East Frisia", 8, [
             u(B.allied_dragoons, "Grevendorff's Dragoons (Saxe-Gotha)"),
             u(B.allied_dragoons, "Hardenberg's Dragoons (Saxe-Gotha)"),
             u(B.allied_dragoons, "Sachsen-Heilburg and Bannier's Horse"),
             u(B.allied_dragoons, "Erbach's Horse (Hesse)"),
             u(B.allied_dragoons, "Auroch's Dragoons (Hesse)"),
         ]),
         bde(B, "Rantzau's Danish Horse", "Brigadier Jørgen Rantzau", 8, [
             u(B.allied_dragoons, "2nd Sjællandske Horse"),
             u(B.allied_dragoons, "5th Jydske Horse"),
             u(B.allied_dragoons, "4th Jydske Horse"),
             u(B.allied_dragoons, "Livregimentet Rytter"),
             u(B.allied_dragoons, "Württemberg-Öls Dragoons"),
         ]),
         bde(B, "Brockdorff's Danish Horse", "Brigadier Ditlev von Brockdorff", 8, [
             u(B.allied_dragoons, "3rd Jydske Horse"),
             u(B.allied_dragoons, "Ahlefeldt's Cuirassiers"),
             u(B.allied_dragoons, "2nd Jydske Horse"),
             u(B.allied_dragoons, "Holstein's Cuirassiers"),
             u(B.allied_dragoons, "Württemberg-Öls Dragoons, second squadrons"),
         ])],
        ALLIED_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle gives the centre's brigades: they are kept, the horse by its lieutenant-"
               "generals; Württemberg-Neuenstadt led the Danes. Most of these regiments of horse had two squadrons; "
               "the Danish ones were big, of 450 to 1,000 men.",
               "Holstein-Beck's brigade crossed the Nebel before Oberglau and was cut up by the Irish; he was mortally "
               "wounded, and Eugene's cuirassiers saved it."],
        flag=DUTCH)
    eugene = force(
        "blenheim-eugene", A, "Eugene's Imperial Army", ALLIED,
        "The allied right, facing Marsin and the Elector across broken, wooded ground by Lutzingen: Anhalt-Dessau's "
        "Prussian foot and the Danes, and the Imperial and German princes' horse. Eugene's three attacks held the "
        "Elector's army fast all afternoon while Marlborough broke the centre.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "Natzmer's Prussian Horse", "Major-General Dubislav von Natzmer", 8, [
            u(A.dragoons, "Prussian Leib Dragoons"),
            u(A.cuirassiers, "Margraf Philip's Cuirassiers"),
            u(A.cuirassiers, "Wartensleben's Horse"),
            u(A.cuirassiers, "Bayreuth-Kulmbach Cuirassiers"),
            u(A.dragoons, "Krassow's Dragoons"),
        ]),
         bde(A, "Brunswick's Horse", "Duke Maximilian of Brunswick-Lüneburg", 7, [
             u(A.cuirassiers, "Alt-Hanover Cuirassiers"),
             u(A.cuirassiers, "Lobkowicz's Cuirassiers"),
             u(A.dragoons, "Limburg-Styrum's Dragoons"),
             u(A.dragoons, "Württemberg Leib Dragoons"),
             u(A.cuirassiers, "Fugger's Horse (Swabia)"),
             u(A.dragoons, "Öttingen's Dragoons (Swabia)"),
         ]),
         bde(A, "Württemberg-Teck's Horse", "Duke Eberhard Louis of Württemberg", 7, [
             u(A.dragoons, "Sonsfeld's Dragoons"),
             u(A.cuirassiers, "L'Ostange's Cuirassiers"),
             u(A.cuirassiers, "Helmstaett's Cuirassiers (Swabia)"),
             u(A.cuirassiers, "Nagel's Carabiniers (Münster) and Hachenberg's Cuirassiers"),
             u(A.cuirassiers, "Vennigen's Carabiniers (Palatinate)"),
         ]),
         bde(A, "Cusani's and Caraffa's Horse", "Marquis de Cusani", 7, [
             u(A.cuirassiers, "Darmstadt's Cuirassiers"),
             u(A.cuirassiers, "Cusani's Cuirassiers"),
             u(A.dragoons, "Fechenbach's Dragoons (Würzburg)"),
             u(A.cuirassiers, "Württemberg Leibgarde"),
             u(A.dragoons, "Bibra's Dragoons (Mainz)"),
         ]),
         bde(A, "La Tour's Reserve", "Count de la Tour", 7, [
             u(A.cuirassiers, "Moorheim's (Mecklenburg) and Leutsch's (Saxe-Gotha) Cuirassiers"),
             u(A.cuirassiers, "Ostheim's Cuirassiers (Holstein-Gottorp)"),
             u(A.dragoons, "Auffess's Dragoons (Franconia)"),
             u(A.cuirassiers, "Bayreuth's Cuirassiers (Franconia)"),
         ]),
         bde(A, "Finck's Prussians", "Prince Leopold of Anhalt-Dessau", 8, [
             *many(2, A.grenadiers, "Grenadier Garde"),
             *many(2, A.infantry, "Margraf Ludwig"),
             *many(2, A.infantry, "Anhalt-Dessau"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "Canitz's Prussians", "Major-General Christopher von Canitz", 7, [
             *many(2, A.infantry, "Margraf Philipp"),
             u(A.infantry, "Leibgarde"),
             *many(2, A.infantry, "Canitz"),
         ]),
         bde(A, "Scholten's Danes", "Lieutenant-General Jobst von Scholten", 8, [
             u(A.infantry, "Prince George, 1st Battalion"),
             u(A.infantry, "Prince Carl, 2nd Battalion"),
             u(A.infantry, "Danish Livgarde til Fods"),
             u(A.infantry, "Prince George, 2nd Battalion"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "Rebsdorff's Danes", "Brigadier Rebsdorff", 7, [
             u(A.infantry, "Fynske Regiment, 1st Battalion"),
             u(A.infantry, "Sjællandske Regiment, 2nd Battalion"),
             u(A.infantry, "Christian Ulrich's Regiment"),
         ])],
        IMPERIAL_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle gives Eugene's wing brigade by brigade: they are kept, the four brigades of "
               "Württemberg-Teck's division as two. Regiments of one squadron join another of their brigade.",
               "The order of battle gives Eugene's guns no numbers: the two units here are ours.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    tallard = force(
        "blenheim-tallard", F, "Tallard's Army", FRANCO_BAVARIAN,
        "The French right, from the Danube at Blenheim to the centre: the village crammed with infantry under "
        "Clérambault, the reserve fed into it, and between Blenheim and Oberglau the Gendarmerie and the horse with "
        "only nine battalions among them. When the allied horse broke the centre, Tallard was taken and the "
        "twenty-seven battalions in Blenheim laid down their arms.",
        general(F, "Marshal Tallard", 7),
        [bde(F, "Hautefeuille's Dragoons", "Brigadier Hautefeuille", 8, [
            u(F.dragoons, "Mestre de Camp Général Dragons, dismounted"),
            u(F.dragoons, "Dragons de la Reine, dismounted"),
            u(F.dragoons, "Rohan-Chabot Dragons, dismounted"),
            u(F.dragoons, "Vasse Dragons, dismounted"),
        ]),
         bde(F, "The Garrison of Blenheim", "Marquis de Clérambault", 7, [
             *many(3, F.infantry, "Régiment de Navarre"),
             *many(2, F.infantry, "Régiment d'Artois"),
             u(F.infantry, "Régiment de Provence"),
             *many(2, F.foreign, "Régiment de Greder (German)"),
             u(F.infantry, "Régiment de Lassay"),
         ]),
         bde(F, "The Reserve of Blenheim", "Marquis de Blansac", 7, [
             *many(2, F.infantry, "Régiment de Languedoc"),
             *many(2, F.infantry, "Régiment de Santerre"),
             *many(2, F.foreign, "Régiment de Zurlauben (Walloon)"),
             u(F.foreign, "Saint-Second (Italian)"),
         ]),
         bde(F, "Marivaux's Reserve", "Marquis de Marivaux", 8, [
             u(F.foreign, "Régiment de Montroux (Italian)"),
             *many(2, F.infantry, "Régiment d'Aunis"),
             *many(2, F.foreign, "Régiment de Montfort (Walloon)"),
             u(F.infantry, "Régiment de Blaisois"),
             *many(3, F.infantry, "Régiment Royal"),
             *many(2, F.infantry, "Régiment de Boulonnais"),
         ]),
         bde(F, "Zurlauben's Horse", "Comte de Zurlauben", 8, [
             *many(2, F.gendarmerie, "Gendarmerie de France"),
             u(F.horse, "Régiment du Roi"),
             u(F.horse, "Tarneau and La Baume"),
             u(F.horse, "Mestre de Camp Général"),
             u(F.horse, "Grignan"),
         ]),
         bde(F, "Humières's Horse", "Duc d'Humières", 7, [
             u(F.horse, "Gaetano (Spanish)"),
             u(F.horse, "Acosta (Spanish)"),
             u(F.horse, "Heider (Spanish)"),
             u(F.horse, "Bourgogne"),
             u(F.horse, "La Vallière and Noailles"),
             u(F.horse, "Beringhen"),
             u(F.horse, "Orléans"),
             u(F.horse, "Montrevel, Saint-Pouange and Ligondès"),
         ]),
         bde(F, "Saint-Pierre's Battalions", "Marquis de Saint-Pierre", 7, [
             *many(2, F.foreign, "Régiment de Robecque (Walloon)"),
             u(F.infantry, "Régiment d'Albaret"),
             *many(2, F.infantry, "Régiment d'Auxerrois"),
             u(F.infantry, "Régiment de Chabrillant"),
             u(F.infantry, "Régiment de Nice"),
             u(F.infantry, "Régiment de Tavannes"),
             u(F.infantry, "Régiment de Bandeville"),
         ]),
         bde(F, "Frézelière's Artillery", "Marquis de la Frézelière", 8, [
             u(F.artillery, "8-pounders"),
             *many(2, F.artillery, "4-pounders"),
             u(F.artillery, "24-pounders"),
         ])],
        FRENCH_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle gives Tallard's army brigade by brigade: the small brigades of each "
               "command are put together here, under its general. Regiments of horse under 150 men are joined.",
               "The nine battalions of Saint-Pierre's brigades stood alone among the horse in the centre and were cut "
               "down where they stood. Clérambault, who had packed Blenheim with the reserve, drowned in the Danube; "
               "Blansac surrendered the village.",
               "Frézelière's guns: a battery of eight 8-pounders, five of four 4-pounders and one of four 24-pounders."])
    marsin = force(
        "blenheim-marsin", F, "Marsin's Army", FRANCO_BAVARIAN,
        "The French left, from Oberglau to Lutzingen: Blainville's and Rosel's infantry and the Irish brigade, who held "
        "Oberglau and cut up Holstein-Beck's brigade, and long lines of horse that faced Eugene all day. Marsin drew "
        "off in good order when Tallard's army broke.",
        general(F, "Marshal Marsin", 8),
        [bde(F, "Du Bourg's Horse", "Marquis du Bourg", 8, [
            u(F.horse, "Royal"),
            u(F.horse, "La Ferronnaye"),
            u(F.horse, "Lévis"),
            u(F.horse, "Prince Charles de Lorraine"),
            u(F.horse, "Choiseul"),
            u(F.horse, "Anlezy"),
            u(F.horse, "Livry"),
            u(F.horse, "Heudicourt"),
            u(F.horse, "Dauphin-Étranger"),
        ]),
         bde(F, "Blainville's Infantry", "Marquis de Blainville", 7, [
             *many(3, F.infantry, "Régiment de Champagne"),
             u(F.infantry, "Régiment de Saintonge"),
             *many(2, F.infantry, "Régiment de Bourbonnais"),
             u(F.infantry, "Régiment de Foix"),
             u(F.infantry, "Régiment d'Agenois"),
         ]),
         bde(F, "The Irish and La Reine", "Viscount Clare", 8, [
             *many(3, F.infantry, "Régiment de la Reine"),
             u(F.foreign, "Dorrington's (Irish)"),
             u(F.foreign, "Clare's (Irish)"),
             u(F.foreign, "Lee's (Irish)"),
         ]),
         bde(F, "Rosel's Infantry", "Prince d'Isenghien", 8, [
             *many(2, F.infantry, "Régiment de Coëtquen"),
             u(F.infantry, "Régiment de Chartres"),
             u(F.infantry, "Régiment de Poitou"),
             u(F.infantry, "Régiment de Guyenne"),
             u(F.foreign, "Régiment d'Isenghien (Walloon)"),
             *many(2, F.infantry, "Régiment de Beauferme"),
         ]),
         bde(F, "Magnac's Horse", "Marquis de Magnac", 7, [
             u(F.horse, "Condé"),
             u(F.horse, "Montmain"),
             u(F.horse, "Bourck (Irish)"),
             u(F.horse, "Aubusson"),
             u(F.horse, "Vivans"),
             u(F.horse, "Fourquevaux"),
         ]),
         bde(F, "Legall's Horse", "Marquis de Legall", 8, [
             u(F.horse, "Barentin"),
             u(F.horse, "La Billarderie"),
             u(F.horse, "Bissy"),
             u(F.horse, "Royal-Piémont"),
             u(F.horse, "Vigier"),
             u(F.horse, "Mérinville"),
         ]),
         bde(F, "Dreux's Dragoons", "Comte de Dreux", 8, [
             u(F.dragoons, "Listenois Dragons"),
             u(F.dragoons, "La Vrillière Dragons"),
             u(F.dragoons, "Fontbeausard Dragons"),
             u(F.horse, "Conflans"),
             u(F.horse, "Rouvray"),
         ]),
         bde(F, "Montbron's Brigade", "Marquis de Montbron", 8, [
             *many(3, F.infantry, "Régiment Dauphin"),
             u(F.infantry, "Régiment de Condé"),
             u(F.infantry, "Régiment de Montboissier"),
         ]),
         bde(F, "Tourouvre's and Montmorency's Brigades", "Chevalier de Tourouvre", 8, [
             u(F.infantry, "Régiment de Lorraine"),
             *many(2, F.infantry, "Régiment de Toulouse"),
             u(F.infantry, "Régiment de Béarn"),
             u(F.infantry, "Régiment de Bourbon"),
             u(F.infantry, "Régiment de Nivernais"),
             u(F.infantry, "Régiment de Vermandois"),
         ]),
         bde(F, "Houville's Artillery", "Marquis d'Houville", 8, [
             *many(2, F.artillery, "8-pounders"),
             u(F.artillery, "12-pounders"),
             u(F.artillery, "16- and 24-pounders"),
         ])],
        FRENCH_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle lists the French of the left among the Elector's army, under du Bourg, "
               "Blainville, Rosel and d'Arco: they are Marsin's here, the Bavarians the Elector's. Its brigades are "
               "kept, Rosel's two as one and Sauffrey's division as two.",
               "Houville's guns: four batteries of four 8-pounders, three of four 12-pounders, six 16-pounders and two "
               "24-pounders. Blainville was killed at Oberglau."])
    bavaria = force(
        "blenheim-bavarians", F, "The Elector's Bavarians", FRANCO_BAVARIAN,
        "The Bavarian army on the far left by Lutzingen: the Elector's cuirassiers and his guards, Maffei's and Mercy's "
        "foot, who threw back Eugene's first attacks. The Elector led them off the field with Marsin, and Bavaria was "
        "out of the war.",
        general(F, "Maximilian II Emanuel, Elector of Bavaria", 8),
        [bde(F, "Weickel's Horse", "Major-General von Weickel", 8, [
            u(F.horse, "D'Arco's Cuirassiers"),
            u(F.horse, "Weickel's Cuirassiers"),
            u(F.horse, "Garde-Karabiniers and Horse Grenadiers"),
            u(F.hussars, "Locatelli's Hussars"),
        ]),
         bde(F, "Wolframsdorff's Horse", "Major-General von Wolframsdorff", 7, [
             u(F.dragoons, "Törring-Seefeld's Dragoons"),
             u(F.horse, "Wolframsdorff's Cuirassiers"),
             u(F.horse, "De Costa's Cuirassiers"),
         ]),
         bde(F, "Maffei's Brigade", "Marquis de Maffei", 8, [
             u(F.infantry, "Regiment Maffei"),
             u(F.infantry, "Regiment Kurprinz"),
             *many(2, F.guards, "Leibgarde Fusiliers"),
             u(F.guards, "Leibgarde Grenadiers"),
             u(F.infantry, "Regiment d'Ocfort"),
             *many(2, F.artillery, "Bavarian 4-pounders"),
         ]),
         bde(F, "Mercy's Brigade", "Count Mercy", 7, [
             *many(2, F.infantry, "Regiment Mercy"),
             u(F.infantry, "Regiment Tattenbach"),
             u(F.infantry, "Regiment Karthausen"),
             u(F.infantry, "Regiment Spilburg"),
         ])],
        BAVARIAN_TROOPS, BATTALION,
        notes=["Wikipedia's order of battle gives the Bavarian brigades under d'Arco: they are kept. D'Arco's "
               "Cuirassiers and Wolframsdorff's and de Costa's had six squadrons each.",
               "The order of battle has twenty-two 4-pounders spread along the front: two units here."],
        flag=BAVARIA)
    return battle(
        "blenheim", "Blenheim", "13 August 1704",
        "With the Franco-Bavarians threatening Vienna, Marlborough marched 250 miles from the Low Countries to the "
        "Danube and joined Prince Eugene. They found Tallard, Marsin and the Elector of Bavaria behind the marshy Nebel "
        "by the village of Blindheim. Attacks on Blenheim and Oberglau pinned the French infantry in the villages while "
        "Marlborough crossed the stream in the centre and broke Tallard's thin line with his horse. Tallard was taken "
        "and the twenty-seven battalions shut in Blenheim surrendered; Bavaria was knocked out of the war.",
        ["Battle of Blenheim", "Battle of Blenheim order of battle"],
        [cutts, centre, eugene, tallard, marsin, bavaria],
        {ALLIED: "The Duke of Marlborough", FRANCO_BAVARIAN: "Marshal Tallard"},
        more=[british_battles("Battle of Blenheim", "battle-of-blenheim")])


# ─── Ramillies, 23 May 1706 ───────────────────────────────────────────────────────────────────────────────────

def ramillies():
    british = force(
        "ramillies-british", B, "Orkney's British", ALLIED,
        "The allied right before Offus and Autre-Église: Orkney's redcoats, whose attack across the boggy Petite "
        "Gheete drew Villeroi's reserves to his left before Marlborough called them back, and whose second line "
        "slipped away south behind its colours to Ramillies. Lumley's horse and Hay's Scots Greys finished the rout.",
        general(B, "The Duke of Marlborough", MARLBOROUGH),
        [bde(B, "Orkney's First Line", "Earl of Orkney", 8, [
            u(B.guards, "1st Regiment of Foot Guards"),
            u(B.infantry, "The Royal Regiment (1st Foot, two battalions)"),
            u(B.infantry, "The Buffs (3rd) and the King's (8th Foot)"),
            u(B.infantry, "10th and 15th Foot"),
            u(B.infantry, "16th Foot and the Royal Irish (18th Foot)"),
        ]),
         bde(B, "The Second Line", "Brigadier-General van Pallandt", 7, [
             u(B.infantry, "Royal Scots Fusiliers (21st) and Royal Welch Fusiliers (23rd Foot)"),
             u(B.infantry, "24th Foot and the Cameronians (26th Foot)"),
             u(B.infantry, "28th and 29th Foot"),
             u(B.infantry, "37th Foot"),
             *many(2, B.allied, "Danish battalions"),
         ]),
         bde(B, "Lumley's Horse", "Lieutenant-General Henry Lumley", 8, [
             u(B.horse, "The King's Regiment of Horse and the 3rd Horse"),
             u(B.horse, "5th and 6th Horse"),
             u(B.horse, "7th Horse"),
         ]),
         bde(B, "Lord John Hay's Dragoons", "Lord John Hay", 8, [
             u(B.dragoons, "The Royal North British Dragoons, the Scots Greys, and Ross's (5th Dragoons)"),
         ]),
         bde(B, "The Great Battery", None, 8, [
             *many(2, B.artillery, "The thirty 24-pounders facing Ramillies"),
             u(B.artillery, "The batteries over the Petite Gheete"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["British Battles names the British regiments at the battle, without their brigades: the two lines here "
               "are ours. Van Pallandt led the second line, British and Danish, south to Ramillies, leaving its colours "
               "on the plateau so the French would think it still there; the Danes' regiments aren't named.",
               "Van Pallandt is rated 7 for the list, which needs one commander at 7."],
        flag=ENGLAND)
    centre = force(
        "ramillies-dutch", B, "Churchill's Centre", ALLIED,
        "The mass of the allied centre under Charles Churchill, perhaps 30,000 Dutch, German, Swiss and Scottish foot: "
        "four brigades went at Ramillies and were thrown back, until the British came down from the north and broke "
        "into the village, and Murray's Swiss saved Marlborough when he was unhorsed.",
        general(B, "Charles Churchill", 8),
        [bde(B, "Scholten's and Sparre's Dutch", "Major-General Scholten", 7, [
            *many(6, B.allied, "Dutch battalions", PLATOON),
        ]),
         bde(B, "Schulenburg's Saxons", "Count Schulenburg", 8, [
             *many(4, B.allied, "Saxon battalions"),
         ]),
         bde(B, "Argyll's Scots-Dutch", "Duke of Argyll", 8, [
             u(B.allied, "Borthwick's Scots-Dutch regiment"),
             *many(2, B.allied, "The Scots Brigade in Dutch service"),
         ]),
         bde(B, "Murray's Swiss", "Major-General Murray", 8, [
             u(B.allied, "Murray's two Swiss battalions"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives the attack on Ramillies as 12 Dutch battalions under Scholten and Sparre, two brigades "
               "of Saxons, a Scots brigade in Dutch service and a small brigade of Protestant Swiss: their units are "
               "ours. Borthwick was killed as his regiment and the British broke the Régiment de Picardie."],
        flag=DUTCH)
    overkirk = force(
        "ramillies-overkirk", B, "Overkirk's Left", ALLIED,
        "The allied left on the open plain between Ramillies and Taviers, where Marlborough meant the battle to be won: "
        "the Dutch Guards who stormed Franquenée and Taviers, the Dutch foot, and 69 squadrons of Dutch and Danish horse "
        "that fought the Maison du Roi to a standstill until the Danes swept round its flank.",
        general(B, "Lord Overkirk", 8),
        [bde(B, "Wertmüller's Guards", "Colonel Wertmüller", 8, [
            *many(2, B.allied, "Dutch Guards", PLATOON),
            u(B.allied_dragoons, "Dutch dragoons, dismounted in Taviers"),
        ]),
         bde(B, "The Dutch Foot", None, 8, [
             *many(7, B.allied, "Dutch battalions", PLATOON),
         ]),
         bde(B, "Hompesch's Dutch Horse", "Lieutenant-General Hompesch", 8, [
             *many(4, B.allied_dragoons, "Dutch horse"),
         ]),
         bde(B, "D'Auvergne's Dutch Horse", "Lieutenant-General d'Auvergne", 7, [
             *many(4, B.allied_dragoons, "Dutch horse"),
         ]),
         bde(B, "Württemberg's Danish Horse", "Duke of Württemberg-Neuenstadt", 8, [
             *many(4, B.allied_dragoons, "Danish horse"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives Overkirk 69 squadrons, 48 Dutch and 21 Danish, under Tilly with Hompesch, d'Auvergne, "
               "East Frisia and Dopff, and 19 Dutch battalions; four of them, the Guards under Wertmüller, took "
               "Franquenée and Taviers with two field guns. The brigades of horse are ours.",
               "D'Auvergne's is rated 7: ten squadrons beside Ramillies broke under the Maison du Roi's counter-attack."],
        flag=DUTCH)
    right = force(
        "ramillies-french-right", F, "Villeroi's Right", FRENCH,
        "The French right on the plain: the Swiss in Taviers, and Guiscard's 82 squadrons, the Maison du Roi at their "
        "heart, with brigades of French, Swiss and Bavarian foot among them. They threw back the first Dutch charge, "
        "but with Taviers lost and Villeroi stripping their infantry for his left, the Danes came round their flank.",
        general(F, "Duc de Villeroi", 7),
        [bde(F, "Greder's Swiss", None, 7, [
            *many(2, F.foreign, "Régiment de Greder (Swiss)"),
        ]),
         bde(F, "The Maison du Roi", "Comte de Guiscard", 8, [
             u(F.gendarmerie, "Gardes du Corps"),
             u(F.gendarmerie, "Gendarmes and Chevau-légers de la Garde"),
             u(F.gendarmerie, "Mousquetaires and Grenadiers à cheval"),
             u(F.gendarmerie, "Gendarmerie de France"),
             u(F.horse, "Bavarian cuirassiers (four squadrons)"),
         ]),
         bde(F, "The Horse of the Plain", None, 7, [
             *many(6, F.horse, "French horse"),
         ]),
         bde(F, "The Dragoons", None, 8, [
             *many(2, F.dragoons, "French dragoons"),
         ]),
         bde(F, "The Foot among the Horse", None, 8, [
             u(F.foreign, "De la Colonie's Grenadiers Rouges and the Cologne Guards"),
             *many(2, F.infantry, "French battalions"),
             u(F.foreign, "Swiss battalion"),
             *many(2, F.artillery, "French guns"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia gives two battalions of Greder's Swiss in Taviers and two more sent to retake it, Guiscard's "
               "82 squadrons, the Maison du Roi with four squadrons of Bavarian cuirassiers among them, 14 squadrons of "
               "dragoons, and some brigades of foot among the horse. The units of the horse and foot are ours.",
               "Villeroi, warned by the king to watch for the English, is rated 7: he drew his infantry off to the left "
               "and never used the Elector's 50 squadrons."])
    villages = force(
        "ramillies-french-villages", F, "The Villages", FRENCH,
        "The French centre and left in the line of villages: twenty French and Bavarian battalions in Ramillies under "
        "Maffei, la Guiche's Walloons at Offus, the Régiment du Roi in Autre-Église, and the battalions Villeroi drew "
        "off from his right to meet the British attack that never came on.",
        general(F, None, 8),
        [bde(F, "Ramillies", "Marquis de Maffei", 7, [
            u(F.infantry, "Régiment de Picardie"),
            u(F.foreign, "Clare's Irish Dragoons, on foot"),
            u(F.guards, "Bavarian and Cologne Guards"),
            *many(7, F.infantry, "French and Bavarian battalions"),
            *many(2, F.artillery, "The guns in Ramillies"),
        ]),
         bde(F, "La Guiche's Walloons", "Major-General de la Guiche", 8, [
             *many(4, F.foreign, "Walloon battalions"),
             u(F.artillery, "The guns at Offus"),
         ]),
         bde(F, "Autre-Église", None, 7, [
             *many(2, F.infantry, "Régiment du Roi"),
             *many(2, F.infantry, "French battalions"),
         ]),
         bde(F, "The Battalions Sent to the Left", None, 8, [
             *many(6, F.infantry, "French battalions"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia gives Ramillies 20 battalions, the Irish of Clare's Dragoons fighting on foot (who took a "
               "colour from the Buffs) and Maffei's Bavarian and Cologne Guards among them; Walloon infantry at Offus "
               "and the Régiment du Roi at Autre-Église. The units without a name are ours, from the 70 battalions of "
               "Villeroi's army. Maffei was taken by the Danish horse."])
    elector = force(
        "ramillies-elector", F, "The Elector's Horse", FRENCH,
        "Fifty squadrons of Bavarian and Walloon horse on the plateau of Mont St André behind the villages, which "
        "stood all day and tried far too late to turn south, through the French camp's tents and baggage, as the "
        "allied horse came up from the plain.",
        general(F, "Maximilian II Emanuel, Elector of Bavaria", 8),
        [bde(F, "The Electoral Guards", None, 7, [
            u(F.horse, "Bavarian Horse Grenadiers"),
            u(F.horse, "The Electoral Guards"),
            *many(2, F.horse, "Bavarian cuirassiers"),
        ]),
         bde(F, "The Walloon Horse", None, 7, [
             *many(4, F.horse, "Walloon and Spanish horse"),
         ])],
        BAVARIAN_TROOPS, PAIRS,
        notes=["Wikipedia gives the Elector 50 squadrons, Bavarian and Walloon; it names only the Horse Grenadiers and "
               "the Electoral Guards, who covered his and Villeroi's flight until Lumley scattered them. The Walloon "
               "and Spanish regiments of the Spanish Netherlands are Line Cavalry."],
        flag=BAVARIA)
    return battle(
        "ramillies", "Ramillies", "23 May 1706",
        "Villeroi came out of Louvain to seek battle, and drew up along a four-mile arc of villages from Taviers to "
        "Autre-Église. Marlborough feinted at the French left with the British, drawing Villeroi's reserves there, then "
        "shifted his weight to the open plain in the centre and south, where the Dutch and Danish horse broke the "
        "French cavalry and the Maison du Roi. Villeroi's army dissolved in the rout that followed, and most of the "
        "Spanish Netherlands fell to the Allies within weeks.",
        "Battle of Ramillies", [british, centre, overkirk, right, villages, elector],
        {ALLIED: "The Duke of Marlborough", FRENCH: "Duc de Villeroi"},
        more=[{"label": "Bataille de Ramillies (French Wikipedia)", "url": "https://fr.wikipedia.org/wiki/Bataille_de_Ramillies"},
              british_battles("Battle of Ramillies", "battle-of-ramillies")])


# ─── Turin, 7 September 1706 ──────────────────────────────────────────────────────────────────────────────────

def turin():
    eugene = force(
        "turin-eugene", A, "Eugene's Relief Army", ALLIED,
        "The army Eugene had brought 200 miles up the Po, Imperial, Prussian, Palatine and Württemberg troops, drawn "
        "up in eight columns of two lines each, guns between them, against the weakest stretch of the French lines "
        "between the Dora and the Stura. The Prussians and Württembergers broke in on the left at the fourth attempt.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "Württemberg's Column", "Duke Charles Alexander of Württemberg", 8, [
            *many(4, A.infantry, "Württemberg and Palatine battalions"),
            u(A.grenadiers, "Württemberg grenadiers"),
            u(A.artillery, "Imperial guns"),
        ]),
         bde(A, "Anhalt-Dessau's Prussians", "Prince Leopold of Anhalt-Dessau", 8, [
             *many(5, A.infantry, "Prussian battalions"),
             u(A.grenadiers, "Prussian grenadiers"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "Saxe-Gotha's Column", "Prince John William of Saxe-Gotha", 8, [
             *many(5, A.infantry, "Saxe-Gotha and Imperial battalions"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "The Imperial Horse", None, 7, [
             *many(3, A.cuirassiers, "Imperial cuirassiers"),
             *many(2, A.dragoons, "Imperial dragoons"),
         ])],
        IMPERIAL_TROOPS, PAIRS,
        notes=["Wikipedia gives the relief army as 30,000 with the Savoyard horse, in eight columns: Saxe-Gotha on the "
               "right, Anhalt-Dessau in the centre and Charles of Württemberg on the left (the Italian article has the "
               "Prussians break the French right). It names no regiments: the units are ours.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    savoy = force(
        "turin-savoy", A, "Victor Amadeus's Horse", ALLIED,
        "The 7,000 Savoyard horse with which the Duke of Savoy had broken out of his besieged capital in June to raid "
        "the French lines of supply, and which joined Eugene at Carmagnola for the attack.",
        general(A, "Victor Amadeus II, Duke of Savoy", 8),
        [bde(A, "The Savoyard Horse", None, 7, [
            *many(4, A.cuirassiers, "Savoyard horse"),
            *many(2, A.dragoons, "Savoyard dragoons"),
        ])],
        "The book has no list for the Duke of Savoy's army: his horse is built from the Austrian list, as Cuirassiers "
        "and Dragoons.", PAIRS,
        notes=["Wikipedia gives Victor Amadeus 7,000 cavalry, without its regiments: the units are ours."],
        flag=SAVOY)
    daun = force(
        "turin-daun", A, "Daun's Garrison", ALLIED,
        "The garrison of Turin under the Austrian general Daun, fourteen Imperial and fourteen Piedmontese battalions "
        "who had held the citadel through three months of bombardment and mining, and sallied against the siege lines "
        "as Eugene's attack went in.",
        general(A, "Count Daun", 8),
        [bde(A, "The Imperial Garrison", None, 8, [
            *many(4, A.infantry, "Imperial battalions of the garrison"),
            u(A.grenadiers, "Grenadiers of the garrison"),
        ]),
         bde(A, "The Piedmontese Garrison", None, 7, [
             *many(4, A.infantry, "Piedmontese battalions of the garrison"),
             u(A.cuirassiers, "Piemonte Reale Cavalleria"),
             *many(2, A.artillery, "The citadel's guns"),
         ])],
        IMPERIAL_TROOPS + " The Piedmontese too, the book having no list for Savoy.", PAIRS,
        notes=["The Italian article gives the garrison as more than 10,000 men in 14 Imperial and 14 Piedmontese "
               "battalions, with horse, gunners and miners, the Piemonte Reale among them: the units here are those "
               "of the sortie, ours."])
    orleans = force(
        "turin-orleans", F, "Orléans's Army", FRENCH,
        "The French covering army, spread along fifteen miles of siege lines and low in heart after the failed "
        "assaults on the citadel: La Marine on the far right ran out of powder as the Prussians came on, while Piémont "
        "and Normandie held Lucento to the end. Orléans was wounded and Marsin mortally.",
        general(F, "Duke of Orléans", 7),
        [bde(F, "The Right by the Stura", None, 7, [
            u(F.infantry, "Régiment de la Marine"),
            *many(3, F.infantry, "French battalions of the right"),
            u(F.artillery, "French guns"),
        ]),
         bde(F, "Lucento", None, 8, [
             u(F.infantry, "Régiment de Piémont"),
             u(F.infantry, "Régiment de Normandie"),
             *many(2, F.infantry, "French battalions"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "Marsin's Centre", "Marshal Marsin", 7, [
             *many(5, F.infantry, "French battalions between the Dora and the Stura"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "The French Horse", None, 8, [
             *many(4, F.horse, "French horse"),
             *many(2, F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia and the Italian article name only La Marine, Piémont and Normandie: the other units are ours, "
               "from the 44,000 men of the besieging army. Marsin, who held the command with Orléans, is a brigade "
               "commander here."])
    feuillade = force(
        "turin-feuillade", F, "La Feuillade's Siege Lines", FRENCH,
        "The besiegers in the trenches before the citadel and the siege batteries that had thrown 95,000 shot and "
        "21,000 bombs into the city, with Philip V's Spanish: they had the Dora between them and Eugene's attack, and "
        "fell back with the rest when the lines broke.",
        general(F, "Duc de La Feuillade", 7),
        [bde(F, "The Trenches before the Citadel", None, 8, [
            *many(6, F.infantry, "French battalions of the siege"),
        ]),
         bde(F, "The Spanish", None, 7, [
             *many(2, F.infantry, "Spanish battalions"),
         ]),
         bde(F, "The Siege Batteries", None, 7, [
             *many(3, F.artillery, "Siege guns"),
         ])],
        FRENCH_TROOPS + " " + SPANISH_TROOPS, PAIRS,
        notes=["The sources give the siege lines no order of battle: the units are ours. La Feuillade, whose "
               "bombardment of the citadel had failed, is rated 7."])
    return battle(
        "turin", "Turin", "7 September 1706",
        "The French had besieged Turin, the Duke of Savoy's capital, since June. Prince Eugene out-marched the French "
        "field army along the Po, joined Victor Amadeus and his cavalry, and fell on the siege lines from the west, "
        "between the Dora and the Stura. After hard fighting the Prussians on his left broke in and the French gave "
        "way; the Duke of Orléans was wounded, Marshal Marsin mortally, and the French were driven out of northern "
        "Italy.",
        "Siege of Turin", [eugene, savoy, daun, orleans, feuillade],
        {ALLIED: "Prince Eugene of Savoy", FRENCH: "Duke of Orléans"},
        more=[{"label": "Assedio di Torino (Italian Wikipedia)", "url": "https://it.wikipedia.org/wiki/Assedio_di_Torino"}])


# ─── Almansa, 25 April 1707 ───────────────────────────────────────────────────────────────────────────────────

def almansa():
    galway = force(
        "almansa-allied", B, "Galway's English, Dutch and Huguenots", ALLIED,
        "The allied centre and left, tired from a long march: the English battalions landed at Alicante that winter, "
        "the Dutch and the Huguenot regiments, and the English dragoons. They drove back the Bourbon centre, then found "
        "themselves alone when the Portuguese broke, and thirteen battalions cut off from the rest surrendered the "
        "next morning.",
        general(B, "Earl of Galway", 7),
        [bde(B, "The English Foot", None, 8, [
            *many(6, B.infantry, "English battalions"),
        ]),
         bde(B, "The Dutch and Huguenot Foot", None, 8, [
             *many(4, B.allied, "Dutch battalions", PLATOON),
             *many(2, B.allied, "Huguenot battalions"),
             *many(2, B.artillery, "Allied guns"),
         ]),
         bde(B, "The English Dragoons", None, 8, [
             *many(3, B.dragoons, "English dragoons"),
         ]),
         bde(B, "The Dutch Horse", None, 8, [
             *many(2, B.allied_dragoons, "Dutch horse"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["The Spanish article gives the allies 42 battalions and 60 squadrons, and has three regiments of "
               "dragoons and 13 battalions landed from England at Alicante in February; of the 13 battalions taken the "
               "next day, five were English, five Dutch and three Portuguese (French Wikipedia). The sources name no "
               "regiments: the units are ours.",
               "Galway, who lost his right arm in the battle, attacked a larger army after a long march: he is rated 7."],
        flag=ENGLAND)
    minas = force(
        "almansa-portuguese", B, "Das Minas's Portuguese", ALLIED,
        "The Portuguese on the allied right under the 63-year-old Marquis das Minas, who fought bravely for a while "
        "and then broke before the Franco-Spanish horse, opening the gap that undid the army; a few squadrons under Das "
        "Minas himself covered their flight.",
        general(B, "Marquis das Minas", 7),
        [bde(B, "The Portuguese Foot", None, 8, [
            *many(9, B.allied, "Portuguese battalions"),
        ]),
         bde(B, "The Portuguese Horse", None, 7, [
             *many(5, B.allied_dragoons, "Portuguese horse"),
         ])],
        "The book has no list for Portugal's army: its foot is Allied Infantry and its horse Allied Dragoons.", PAIRS,
        notes=["The sources give the Portuguese no numbers of their own: their share of the allies' 42 battalions and "
               "60 squadrons is ours. Das Minas's mistress, fighting beside him dressed as a man, was killed."])
    berwick = force(
        "almansa-french", F, "Berwick's French", BOURBON,
        "The French half of Berwick's army, drawn up in two lines before the town with the Irish regiments: their "
        "cavalry on the wings turned the allied flanks once the Portuguese gave way, and the allied centre was taken on "
        "three sides.",
        general(F, "Duke of Berwick", 8),
        [bde(F, "The French Foot", None, 7, [
            *many(8, F.infantry, "French battalions"),
            *many(3, F.artillery, "Berwick's guns"),
        ]),
         bde(F, "The Irish", None, 8, [
             *many(2, F.foreign, "Irish battalions in French service"),
         ]),
         bde(F, "The French Horse", None, 7, [
             *many(5, F.horse, "French horse"),
             *many(2, F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["The Spanish article gives the Bourbons 50 battalions and 81 squadrons; Wikipedia has Berwick's army "
               "half French, half Spanish, with exiled Irish regiments. The sources name no French regiments: the units "
               "are ours.",
               "The French foot of the centre, driven back by Galway's attack, is rated 7; the list needs two "
               "commanders at 7."])
    spanish = force(
        "almansa-spanish", F, "The Spanish", BOURBON,
        "Philip V's Spanish half of the army, the only Valencians in the battle among them in the Regiment of Valencia, "
        "and the Spanish horse whose charges broke the Portuguese and chased the allied infantry from the field.",
        general(F, None, 8),
        [bde(F, "The Spanish Foot", None, 7, [
            u(F.infantry, "Regiment of Valencia (Colonel Riera)"),
            *many(14, F.infantry, "Spanish battalions"),
        ]),
         bde(F, "The Spanish Horse", None, 7, [
             *many(6, F.horse, "Spanish horse"),
         ])],
        SPANISH_TROOPS, PAIRS,
        notes=["The Spanish article names only the Regiment of Valencia, 300 men under Colonel Riera, later renamed "
               "Jaén: the other units are ours. Berwick commanded both halves of the army."],
        flag=SPAIN)
    return battle(
        "almansa", "Almansa", "25 April 1707",
        "In the plain before Almansa the Bourbon army of the Duke of Berwick, illegitimate son of James II, met the "
        "British, Portuguese, Dutch and Huguenot army of the Earl of Galway, a French Protestant exile: the English "
        "commanded by a Frenchman and the French by an Englishman. Galway attacked the larger army; his centre pushed "
        "the Franco-Spanish foot back, but his Portuguese horse fled, his flanks were turned, and much of his infantry "
        "surrendered the next day. Valencia and Aragon were restored to Philip V.",
        "Battle of Almansa", [galway, minas, berwick, spanish],
        {ALLIED: "Earl of Galway", BOURBON: "Duke of Berwick"},
        more=[{"label": "Batalla de Almansa (Spanish Wikipedia)", "url": "https://es.wikipedia.org/wiki/Batalla_de_Almansa"}])


# ─── Oudenarde, 11 July 1708 ──────────────────────────────────────────────────────────────────────────────────

def oudenarde():
    british = force(
        "oudenarde-british", B, "Marlborough's Left and Cadogan's Vanguard", ALLIED,
        "Cadogan's vanguard, which threw bridges over the Scheldt and smashed Biron's Swiss, Rantzau's horse with the "
        "future George II, Argyll's British brigades as they came up, and the Hessians and Hanoverians with whom "
        "Marlborough held the French right through the evening.",
        general(B, "The Duke of Marlborough", MARLBOROUGH),
        [bde(B, "Cadogan's Vanguard", "William Cadogan", 8, [
            *many(6, B.allied, "Hanoverian and Prussian battalions of the vanguard"),
            *many(2, B.allied, "The battalions guarding the pontoons"),
        ]),
         bde(B, "Rantzau's Horse", "Jørgen Rantzau", 8, [
             u(B.allied_dragoons, "Hanoverian squadrons, with the Electoral Prince George"),
             *many(2, B.allied_dragoons, "Hanoverian horse and dragoons"),
         ]),
         bde(B, "Argyll's British", "Duke of Argyll", 8, [
             u(B.guards, "1st and Coldstream Foot Guards"),
             u(B.infantry, "The Royal Regiment (1st Foot, two battalions)"),
             u(B.infantry, "The Buffs (3rd) and the King's (8th Foot)"),
             u(B.infantry, "10th and 15th Foot"),
             u(B.infantry, "16th Foot and the Royal Irish"),
             u(B.infantry, "Royal Scots Fusiliers and Royal Welch Fusiliers"),
             u(B.infantry, "24th Foot and the Cameronians (26th Foot)"),
             u(B.infantry, "28th and 29th Foot"),
             u(B.infantry, "37th Foot"),
         ]),
         bde(B, "The British Horse", "Lieutenant-General Henry Lumley", 8, [
             u(B.horse, "The King's Regiment of Horse and the 3rd Horse"),
             u(B.horse, "5th and 6th Horse"),
             u(B.horse, "7th Horse"),
             u(B.dragoons, "The Scots Greys and Ross's (5th Dragoons)"),
         ]),
         bde(B, "The Hessians and Hanoverians", None, 7, [
             *many(9, B.allied, "Hessian and Hanoverian battalions"),
             *many(3, B.artillery, "Allied guns"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives Cadogan 11,000 men and twenty battalions in line by the bridges (four of them left to "
               "guard the pontoons), Rantzau's horse, Argyll's British arriving, and the 18 Hessian and Hanoverian "
               "battalions that relieved Lottum's Prussians on the left. British Battles names the British regiments, "
               "without their brigades. The rest of the units are ours.",
               "The Hessians and Hanoverians are rated 7 for the list, which needs one commander at 7."],
        flag=BRITAIN)
    eugene = force(
        "oudenarde-eugene", A, "Eugene's Right", ALLIED,
        "The allied right, which Eugene took over when the French attack fell on it: Natzmer's Prussian horse, which "
        "met Burgundy's first assault by Eine, and Lottum's twenty Prussian battalions, sent across from the left to "
        "hold the hedges and lanes against the French infantry Vendôme led in person.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "Natzmer's Prussian Horse", "Major-General Dubislav von Natzmer", 8, [
            *many(5, A.cuirassiers, "Prussian horse"),
        ]),
         bde(A, "Lottum's Prussians", "Count Lottum", 8, [
             *many(10, A.infantry, "Prussian battalions"),
         ])],
        IMPERIAL_TROOPS, PAIRS,
        notes=["Eugene's own army was still on the march; he fought with the Prussians in Anglo-Dutch pay, here on his "
               "Austrian list. Wikipedia gives twenty squadrons of Prussian horse across the river with him and 28 on "
               "the right of Cadogan's infantry, and Lottum's 20 battalions: the units are ours."],
        flag=PRUSSIA)
    dutch = force(
        "oudenarde-dutch", B, "Overkirk's Dutch", ALLIED,
        "25,000 fresh Dutch troops, delayed an hour crossing by Oudenarde's stone bridges, who came round the French "
        "right over the Boser heights at six: Weck's brigades into the gap on Marlborough's left, then the Swiss and "
        "Dutch battalions Goslinga and the Prince of Orange led down into the French, and Tilly's horse cutting the "
        "road to Courtrai.",
        general(B, "Lord Overkirk", 7),
        [bde(B, "Weck's Brigades", "Major-General Coenraad Weck", 8, [
            *many(4, B.allied, "Dutch battalions", PLATOON),
        ]),
         bde(B, "Orange's and Goslinga's Attack", "Prince of Orange", 8, [
             u(B.allied, "Two Swiss battalions, led by Goslinga"),
             *many(3, B.allied, "Dutch battalions", PLATOON),
             *many(4, B.allied, "Dutch battalions of the Prince of Orange", PLATOON),
         ]),
         bde(B, "Oxenstierna's Line", "Lieutenant-General Bengt Oxenstierna", 7, [
             *many(3, B.allied, "Dutch battalions", PLATOON),
         ]),
         bde(B, "Tilly's Dutch Horse", "Count Tilly", 8, [
             *many(6, B.allied_dragoons, "Dutch horse"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives Goslinga's attack as two Swiss battalions, five Dutch behind them and eight more the "
               "Prince of Orange brought up alongside, roughly 10,000 men; Oxenstierna's line of six battalions would "
               "not attack, and Overkirk was exhausted. The units are ours."],
        flag=DUTCH)
    vendome = force(
        "oudenarde-vendome", F, "Vendôme's Right", FRENCH,
        "The French troops that fought: Biron's vanguard, whose Swiss were overrun by Cadogan, and the infantry of the "
        "right that Vendôme led into the hedges by Groenewald half-pike in hand, lengthening the line to the right "
        "until the Dutch came round its end.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "Biron's Vanguard", "Duc de Biron", 7, [
            *many(4, F.foreign, "Swiss battalions of the vanguard"),
            *many(3, F.horse, "Biron's squadrons"),
        ]),
         bde(F, "Vendôme's Attack", None, 8, [
             *many(12, F.infantry, "French battalions of the right"),
             *many(3, F.artillery, "French guns"),
         ]),
         bde(F, "The Horse of the Right", None, 7, [
             *many(4, F.horse, "French horse"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia gives Biron seven Swiss battalions and twenty squadrons, and Vendôme's attack twelve "
               "regiments of infantry: the units are ours."])
    burgundy = force(
        "oudenarde-burgundy", F, "Burgundy's Left", FRENCH,
        "The other half of the French army, on the high ground beyond the Norken with Burgundy, which never came down: "
        "told the ground before it was impassable for horse, it watched while the right was enveloped. Only the Maison "
        "du Roi was thrown in, against Eugene's horse and then the Dutch.",
        general(F, "Duke of Burgundy", 7),
        [bde(F, "The Maison du Roi", None, 8, [
            *many(3, F.gendarmerie, "Maison du Roi"),
            u(F.gendarmerie, "Gendarmerie de France"),
        ]),
         bde(F, "The Foot of the Left", None, 7, [
             *many(10, F.infantry, "French battalions, held back"),
             *many(3, F.artillery, "French guns"),
         ]),
         bde(F, "The Horse of the Left", None, 8, [
             *many(6, F.horse, "French horse, held back"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia has about half the French army kept in reserve on the left and never called on: its units "
               "are ours. Burgundy, the king's grandson, is rated 7."])
    return battle(
        "oudenarde", "Oudenarde", "11 July 1708",
        "The French under Burgundy and Vendôme, quarrelling over what to do, had taken Ghent and Bruges and turned on "
        "Oudenarde. Marlborough and Eugene made a forced march, threw bridges over the Scheldt and attacked the French "
        "as they came up, piecemeal, in the hedged ground beyond. The battle grew through the afternoon as more of each "
        "army arrived, until Overkirk's Dutch came round the French right over the Boser heights and only nightfall "
        "let half the French army get away.",
        "Battle of Oudenarde", [british, eugene, dutch, vendome, burgundy],
        {ALLIED: "The Duke of Marlborough", FRENCH: "Duc de Vendôme"},
        more=[british_battles("Battle of Oudenarde", "battle-of-oudenarde")])


# ─── Malplaquet, 11 September 1709 ────────────────────────────────────────────────────────────────────────────

def malplaquet():
    eugene = force(
        "malplaquet-eugene", A, "Eugene's Right", ALLIED,
        "The allied right, which went into the Wood of Sars at half past eight behind Finckenstein, Lottum and "
        "Schulenburg and fought there for three hours, tree by tree, until Villars had stripped his centre to hold it. "
        "Eugene was hit in the head and would not leave the field.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "Finckenstein's Column", "Count Finckenstein", 8, [
            *many(6, A.infantry, "Prussian battalions"),
            u(A.artillery, "Allied guns"),
        ]),
         bde(A, "Lottum's Column", "Count Lottum", 8, [
             *many(8, A.infantry, "Prussian and German battalions"),
             u(A.artillery, "Allied guns"),
         ]),
         bde(A, "Schulenburg's Column", "Count Schulenburg", 8, [
             *many(8, A.infantry, "Imperial and Saxon battalions"),
             u(A.artillery, "Allied guns"),
         ]),
         bde(A, "The Imperial Horse", None, 7, [
             *many(6, A.cuirassiers, "Imperial cuirassiers"),
             *many(2, A.dragoons, "Imperial dragoons"),
         ])],
        IMPERIAL_TROOPS, PAIRS,
        notes=["Wikipedia names the commanders of the attack on the Wood of Sars, not its regiments: the units are "
               "ours, from the allies' 129 battalions and 252 squadrons.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    british = force(
        "malplaquet-british", B, "Orkney's Centre", ALLIED,
        "The allied centre: Orkney's British foot, who took the French redoubts at midday once Villars had emptied "
        "them, the great battery, and the horse that poured through the gap and fought Boufflers's cavalry to a "
        "standstill; with them Withers's 21 battalions from Tournai, who came round through the north of the Wood of "
        "Sars too late.",
        general(B, "The Duke of Marlborough", MARLBOROUGH),
        [bde(B, "Orkney's British", "Earl of Orkney", 8, [
            u(B.guards, "1st and Coldstream Foot Guards"),
            u(B.infantry, "The Royal Regiment (1st Foot, two battalions)"),
            u(B.infantry, "The Buffs (3rd) and the King's (8th Foot)"),
            u(B.infantry, "10th and 15th Foot"),
            u(B.infantry, "16th Foot and the Royal Irish (18th Foot)"),
            u(B.infantry, "19th Foot and Royal Scots Fusiliers"),
            u(B.infantry, "Royal Welch Fusiliers and 24th Foot"),
            u(B.infantry, "The Cameronians (26th) and 28th Foot"),
            u(B.infantry, "29th and 37th Foot"),
        ]),
         bde(B, "Withers's Detachment", "Lieutenant-General Henry Withers", 7, [
             *many(10, B.allied, "Withers's battalions from Tournai"),
         ]),
         bde(B, "The British Horse", "Lieutenant-General Henry Lumley", 8, [
             u(B.horse, "The King's Regiment of Horse and the 3rd Horse"),
             u(B.horse, "5th and 6th Horse"),
             u(B.horse, "7th Horse"),
             u(B.dragoons, "The Scots Greys and Ross's (5th Dragoons)"),
         ]),
         bde(B, "The Horse of the Centre", "Prince of Auvergne", 8, [
             *many(8, B.allied_dragoons, "Dutch, Hanoverian and Prussian horse"),
         ]),
         bde(B, "The Great Battery", None, 8, [
             *many(3, B.artillery, "The great battery"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["British Battles names the British regiments at the battle, without their brigades. Wikipedia gives "
               "the 21 battalions under Withers and the eighty squadrons of the centre at midday: their units are ours.",
               "Withers, who arrived after the fighting had largely ended, is rated 7."],
        flag=BRITAIN)
    dutch = force(
        "malplaquet-dutch", B, "Orange's Dutch", ALLIED,
        "The allied left, sent against the French entrenchments by the Wood of Lanière to pin Boufflers: Fagel's 13 "
        "battalions, the Scots Brigade and the Swiss among them, then 17 more under the young Prince of Orange. They "
        "took Blairon Farm and broke into the works, and were thrown back with 8,000 men down.",
        general(B, "Prince of Orange", 7),
        [bde(B, "Fagel's Attack", "François Nicolas Fagel", 8, [
            *many(2, B.allied, "The Scots Brigade in Dutch service"),
            *many(2, B.allied, "Swiss battalions in Dutch service"),
            *many(3, B.allied, "Dutch battalions", PLATOON),
        ]),
         bde(B, "Orange's Second Attack", "Sicco van Goslinga", 7, [
             u(B.allied, "Dutch Guards", PLATOON),
             *many(2, B.allied, "Swiss battalions in Dutch service"),
             *many(5, B.allied, "Dutch battalions", PLATOON),
             *many(2, B.artillery, "Dutch guns"),
         ]),
         bde(B, "Tilly's Dutch Horse", "Count Tilly", 8, [
             *many(6, B.allied_dragoons, "Dutch horse"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives Fagel 13 battalions with Swiss and the Scots Brigade, then 17 more sent in by Orange and "
               "Goslinga, and eight Swiss battalions in all with the Dutch; the Dutch infantry lost 8,462 men. The units "
               "are ours. Orange, who pressed the second attack, is rated 7."],
        flag=DUTCH)
    villars = force(
        "malplaquet-villars", F, "Villars's Left and Centre", FRENCH,
        "The French left in its entrenchments in the Wood of Sars, the Irish Brigade among them, and the centre "
        "between the woods, which Villars emptied battalion by battalion to hold the wood until only nine were left "
        "against twenty-three; then he was badly wounded in the knee.",
        general(F, "Marshal Villars", 8),
        [bde(F, "The Wood of Sars", None, 7, [
            *many(10, F.infantry, "French battalions in the Wood of Sars"),
            *many(3, F.foreign, "The Irish Brigade"),
            u(F.artillery, "French guns"),
        ]),
         bde(F, "The Reinforcements from the Centre", None, 7, [
             *many(6, F.infantry, "French battalions sent to the left"),
         ]),
         bde(F, "The Centre", "Colonel de la Colonie", 8, [
             u(F.guards, "Bavarian Guards"),
             u(F.guards, "Cologne Guards"),
             *many(3, F.infantry, "French battalions of the redoubts"),
             *many(2, F.artillery, "The redoubts' guns"),
         ])],
        FRENCH_TROOPS + " " + BAVARIAN_TROOPS, PAIRS,
        notes=["Wikipedia gives the French army 75,000 to 90,000 men with Bavarians, Swiss and the Irish Brigade, and "
               "has Villars move another twelve battalions to his left; by midday nine battalions held the centre. The "
               "units are ours.",
               "The Bavarian and Cologne Guards of the exiled Elector, with de la Colonie, are French Guards here."])
    boufflers = force(
        "malplaquet-boufflers", F, "Boufflers's Right", FRENCH,
        "The French right behind its entrenchments by the Wood of Lanière, where Villars had put the bulk of his foot "
        "under the old Marshal Boufflers, who had volunteered to serve under his junior: it broke the Dutch attacks and "
        "made no counter-attack, then covered the army's orderly retreat.",
        general(F, "Marshal Boufflers", 8),
        [bde(F, "The Guards", None, 8, [
            *many(2, F.guards, "Gardes Françaises"),
            u(F.guards, "Gardes Suisses"),
        ]),
         bde(F, "The First Line of the Right", None, 7, [
             *many(12, F.infantry, "French battalions of the right"),
             *many(2, F.foreign, "Swiss battalions in French service"),
             *many(2, F.artillery, "French guns"),
         ]),
         bde(F, "The Second Line of the Right", None, 7, [
             *many(13, F.infantry, "French battalions of the right"),
             *many(2, F.artillery, "French guns"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia gives Boufflers over 60 battalions, and six Swiss battalions with the French, two of them the "
               "Swiss Guards. The units are ours. Both lines are rated 7 for the list, which needs two commanders at 7: "
               "Boufflers made no counter-attack."])
    horse = force(
        "malplaquet-horse", F, "The French Horse", FRENCH,
        "The French cavalry massed behind the infantry: the Maison du Roi, badly placed and cut up by the allied guns "
        "through the morning, which Boufflers led in charge after charge against the allied horse coming through the "
        "redoubts, and held the centre while the army withdrew.",
        general(F, None, 8),
        [bde(F, "The Maison du Roi", None, 8, [
            *many(4, F.gendarmerie, "Maison du Roi"),
            *many(2, F.gendarmerie, "Gendarmerie de France"),
        ]),
         bde(F, "The Horse of the Centre", None, 7, [
             *many(10, F.horse, "French horse"),
         ]),
         bde(F, "The Carabiniers", None, 7, [
             *many(2, F.horse, "Carabiniers"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["British Battles gives the French 260 squadrons: these are the sixty or so of the centre and the Maison "
               "du Roi that fought; the rest are left out. The units are ours."])
    return battle(
        "malplaquet", "Malplaquet", "11 September 1709",
        "To save Mons, Villars dug in his army in the gap between two woods at Malplaquet. Marlborough and Eugene "
        "attacked both flanks to draw in his reserves: the Dutch on the left were cut to pieces before the French works, "
        "and the fighting in the woods on the right was murderous. When Villars, wounded, had stripped his centre, the "
        "allied infantry took its redoubts and the horse went through, but Boufflers' cavalry held them while the "
        "French withdrew in good order. The allies lost a quarter of their army, the bloodiest battle of the century "
        "until Borodino.",
        "Battle of Malplaquet", [eugene, british, dutch, villars, boufflers, horse],
        {ALLIED: "The Duke of Marlborough", FRENCH: "Marshal Villars"},
        more=[british_battles("Battle of Malplaquet", "battle-of-malplaquet")])


# ─── Villaviciosa, 11 December 1710 ───────────────────────────────────────────────────────────────────────────

def villaviciosa():
    allied = force(
        "villaviciosa-allied", A, "Starhemberg's Army", ALLIED,
        "The Austrian, Palatine, Portuguese and Catalan army falling back from Madrid, which turned to help Stanhope "
        "not knowing he had already surrendered at Brihuega. Its left was swept away by Valdecañas's horse, but "
        "Starhemberg's grenadiers and cavalry on the right and Villarroel's centre drove the Bourbon centre back and "
        "held the field until dark.",
        general(A, "Guido Starhemberg", 8),
        [bde(A, "Frankenberg's Left", "General von Frankenberg", 7, [
            *many(4, A.infantry, "Austrian battalions"),
            *many(3, A.dragoons, "Portuguese and Catalan horse"),
            u(A.artillery, "Allied guns"),
        ]),
         bde(A, "Villarroel's Centre", "Antoni de Villarroel", 8, [
             *many(6, A.infantry, "Austrian and Palatine battalions"),
             *many(2, A.infantry, "Catalan battalions"),
             u(A.artillery, "Allied guns"),
         ]),
         bde(A, "Starhemberg's Right", "Count of Atalaia", 8, [
             *many(4, A.grenadiers, "The army's best grenadiers"),
             *many(3, A.cuirassiers, "Austrian horse"),
             *many(2, A.dragoons, "Portuguese horse"),
             u(A.artillery, "Allied guns"),
         ])],
        IMPERIAL_TROOPS + " The Portuguese and Catalan horse are Dragoons, the Catalan foot Austrian Infantry, the "
        "book having no lists for them.", BATTALION,
        notes=["Wikipedia gives Starhemberg 12,000 to 14,000 men, the left under Frankenberg of Austrian infantry and "
               "Portuguese and Habsburg Spanish horse, the right of the army's best grenadiers and cavalry, the centre "
               "under Villarroel, and 23 guns in three batteries. It names no regiments: the units are ours."],
        flag=AUSTRIA)
    british = force(
        "villaviciosa-british-dutch", B, "The British and Dutch", ALLIED,
        "The British and Dutch battalions left to Starhemberg after Stanhope's surrender, sent to help the broken left "
        "and beaten by the Spanish who had taken its guns; Brigadier Lepell, the senior British officer, was killed.",
        general(B, None, 8),
        [bde(B, "Lepell's Brigade", "Brigadier-General Nicholas Lepell", 7, [
            *many(3, B.infantry, "British battalions"),
            *many(3, B.allied, "Dutch battalions", PLATOON),
        ])],
        ALLIED_TROOPS, BATTALION,
        notes=["Wikipedia has British and Dutch troops sent to aid the left, and British regiments suffering heavily; "
               "it doesn't give their numbers: the units are ours."],
        flag=BRITAIN)
    bourbon = force(
        "villaviciosa-bourbon", F, "Vendôme's Spanish", BOURBON,
        "Philip V's army under Vendôme, the king himself riding with the horse of the right: the Spanish and Walloon "
        "Guards and the line in the centre, and the dragoons and horse of Valdecañas and Aguilar on the wings, which "
        "broke both allied flanks and pursued the beaten army towards Barcelona.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "Valdecañas's Right", "Marquis of Valdecañas", 8, [
            u(F.dragoons, "Dragoons of Caylus"),
            u(F.dragoons, "Dragoons of Vallejo"),
            u(F.dragoons, "Dragoons of Osuna"),
            u(F.gendarmerie, "Guardias de Corps, with Philip V"),
            u(F.horse, "Old Granada"),
            u(F.horse, "Piñateli"),
            u(F.horse, "Old Órdenes"),
        ]),
         bde(F, "Torres's Centre", "Count of Torres", 7, [
             *many(3, F.guards, "Spanish Guards"),
             *many(3, F.guards, "Walloon Guards"),
             u(F.infantry, "Comesfort"),
             u(F.infantry, "Castellar"),
             u(F.infantry, "Gueldres"),
             u(F.infantry, "Benmel"),
             u(F.infantry, "Santal of Gende"),
             u(F.infantry, "Armada"),
             u(F.infantry, "Lombardy"),
             u(F.infantry, "Milan"),
             u(F.infantry, "Uribe"),
             u(F.infantry, "Mulfeta"),
         ]),
         bde(F, "Aguilar's Left", "Count of Aguilar", 8, [
             u(F.dragoons, "Dragoons of Marimon"),
             u(F.dragoons, "Dragoons of Quimalol"),
             u(F.dragoons, "Dragoons of Grinao"),
             u(F.horse, "Old Santiago"),
             u(F.horse, "Bargas"),
             u(F.horse, "Reina"),
         ]),
         bde(F, "Merode's Second Line", "Count of Merode", 8, [
             u(F.horse, "Asturias"),
             u(F.horse, "Muerte"),
             u(F.horse, "Pozoblanco"),
             u(F.horse, "Estrella"),
             u(F.horse, "Lanzarote"),
             u(F.horse, "Extremadura"),
         ]),
         bde(F, "Zúñiga's Second Line", "Lieutenant-General Pedro de Zúñiga", 8, [
             u(F.infantry, "Castile"),
             u(F.infantry, "Murcia"),
             u(F.infantry, "Trujillo"),
             u(F.infantry, "Savoy"),
             u(F.infantry, "Écija"),
             u(F.infantry, "Naples Sea"),
             u(F.infantry, "Extremadura"),
             u(F.infantry, "Toledo"),
             u(F.infantry, "Sicily"),
             u(F.infantry, "Coria"),
             u(F.infantry, "León"),
             u(F.infantry, "Vitoria"),
             *many(2, F.infantry, "Segovia"),
             u(F.infantry, "Naples"),
         ]),
         bde(F, "Navamorquende's Second Line", "Lieutenant-General Navamorquende", 7, [
             u(F.horse, "New Roussillon"),
             u(F.horse, "New Granada"),
             u(F.horse, "Velasco"),
             u(F.horse, "Carvajal"),
             u(F.horse, "Cavalry of Raja"),
             u(F.horse, "Cavalry of Jaén"),
             u(F.horse, "Old Roussillon"),
         ]),
         bde(F, "Canales's Artillery", "Marquis of Canales", 8, [
             *many(3, F.artillery, "Spanish batteries"),
         ])],
        SPANISH_TROOPS, BATTALION,
        notes=["Wikipedia gives the Bourbon deployment line by line and wing by wing: its commands are kept. Each "
               "battalion is a unit, and each regiment of horse, of three or four squadrons or fewer.",
               "Canales's 23 guns were in three batteries. The Bourbon centre was driven back by Starhemberg; Torres "
               "is rated 7, with Navamorquende, whose wing Starhemberg charged three times."],
        flag=SPAIN)
    return battle(
        "villaviciosa", "Villaviciosa", "11 December 1710",
        "Falling back from Madrid, the allied army in Spain marched in two parts. Vendôme caught Stanhope's British at "
        "Brihuega and forced them to surrender, then turned the next day on Starhemberg's Austrians and Dutch at "
        "Villaviciosa. Starhemberg's infantry held its ground until dark, but the Spanish dragoons swept away his left, "
        "and he retreated in the night, abandoning his guns. Barely 7,000 of his men reached Barcelona, and Spain was "
        "Philip V's.",
        "Battle of Villaviciosa", [allied, british, bourbon],
        {ALLIED: "Guido Starhemberg", BOURBON: "Duc de Vendôme"})


# ─── Denain, 24 July 1712 ─────────────────────────────────────────────────────────────────────────────────────

def denain():
    villars = force(
        "denain-french", F, "Villars's Columns", FRENCH,
        "The 24,000 infantry Villars picked to lead himself: after a night march feinting at Landrecies they swung "
        "behind the Selle in three columns, seized the Scheldt bridges at Neuville, and with the sappers at their head "
        "took the camp at Denain with the bayonet, while Broglie's dragoons took the allied convoy.",
        general(F, "Marshal Villars", 8),
        [bde(F, "The First Column", None, 8, [
            *many(8, F.infantry, "French battalions"),
            u(F.artillery, "French guns"),
        ]),
         bde(F, "The Second Column", None, 7, [
             *many(8, F.infantry, "French battalions"),
         ]),
         bde(F, "The Third Column", None, 7, [
             *many(8, F.infantry, "French battalions"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "Broglie's Dragoons", "Comte de Broglie", 8, [
             *many(3, F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, PAIRS,
        notes=["Wikipedia gives Villars 24,000 to 26,000 men at Denain, the infantry in three columns, and Broglie's "
               "dragoons; it names no regiments: the units are ours. Two columns are rated 7 for the list, which needs "
               "two commanders at 7.",
               "Tingry's men, who held the bridge at Prouvy against Eugene's army, didn't fight at Denain and are left "
               "out."])
    albemarle = force(
        "denain-allied", B, "Albemarle's Camp", ALLIED,
        "The Dutch and Imperial corps holding the fortified camp at Denain on Eugene's line of supply, behind field "
        "works with no palisade and no outer ditch: overrun by the French columns, its infantry fled for the mill "
        "bridge over the Scheldt, which broke under them, and Albemarle was taken with 4,100 men.",
        general(B, "Earl of Albemarle", 7),
        [bde(B, "Albemarle's Foot", None, 8, [
            *many(4, B.allied, "Dutch battalions", PLATOON),
            u(B.allied, "Imperial battalions"),
            u(B.artillery, "The camp's guns"),
        ]),
         bde(B, "Albemarle's Horse", None, 7, [
             *many(4, B.allied_dragoons, "Dutch and Imperial horse"),
         ])],
        ALLIED_TROOPS, PAIRS,
        notes=["Wikipedia gives Albemarle 10 battalions and 23 squadrons, 8,500 to 10,500 men: the units are ours."],
        flag=DUTCH)
    return battle(
        "denain", "Denain", "24 July 1712",
        "With the British gone home to make peace, Prince Eugene besieged Landrecies, his supplies running along a line "
        "of entrenchments from Marchiennes through Denain. Villars feinted towards Landrecies, then marched through the "
        "night, crossed the Scheldt and stormed the camp at Denain, held by the Earl of Albemarle with some 10,000 Dutch "
        "and Imperial troops. They were driven into the river, where many drowned as a bridge collapsed. Villars went on "
        "to retake the Allied conquests along the border, and the war in Flanders was over.",
        "Battle of Denain", [villars, albemarle],
        {FRENCH: "Marshal Villars", ALLIED: "Earl of Albemarle"})


# ─── Chiari, 1 September 1701 ─────────────────────────────────────────────────────────────────────────────────

def chiari():
    eugene = force(
        "chiari-imperial", A, "Eugene's Entrenched Army", IMPERIAL,
        "Prince Eugene's Imperials, dug in before the little fortress of Chiari with streams on three sides and no room "
        "for cavalry, so that the enemy had to come at them on foot. Forbidden to fire until the Bourbon infantry was "
        "at point-blank range, they met them with canister and volleys and drove them back with heavy loss.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "The Chiari Garrison", None, 7, [
            u(A.infantry, "The battalions in Chiari"),
            u(A.artillery, "The guns in Chiari"),
        ]),
         bde(A, "The Entrenched Foot of the Left", None, 8, [
             *many(6, A.infantry, "Imperial battalions"),
             u(A.artillery, "Imperial guns, loaded with canister"),
         ]),
         bde(A, "The Entrenched Foot of the Right", None, 8, [
             u(A.grenadiers, "Imperial grenadiers"),
             *many(6, A.infantry, "Imperial battalions"),
             u(A.artillery, "Imperial guns, loaded with canister"),
         ]),
         bde(A, "The Imperial Horse", None, 7, [
             *many(4, A.cuirassiers, "Imperial cuirassiers"),
             *many(2, A.dragoons, "Imperial dragoons"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Eugene 22,000 men, with two battalions and a few guns in Chiari itself; it names no "
               "regiments: the units are ours. The cavalry, with no room to fight, is rated 7.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    french = force(
        "chiari-french", F, "Villeroi's French", BOURBON,
        "The French of the army that Villeroi, sent to replace Catinat with orders to fight, led across the Oglio "
        "expecting to catch Eugene's rearguard. Three brigades took Chiari easily; the rest marched straight into the "
        "whole Imperial army in its trenches and were shot down.",
        general(F, "Duc de Villeroi", 7),
        [bde(F, "The Three Leading Brigades", None, 8, [
            *many(6, F.infantry, "French battalions"),
        ]),
         bde(F, "The French Foot", None, 7, [
             *many(8, F.infantry, "French battalions"),
             *many(2, F.artillery, "French guns"),
         ]),
         bde(F, "The French Horse", None, 7, [
             *many(5, F.horse, "French horse"),
             u(F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives the Franco-Spanish-Savoyard army 38,000 men and has three French brigades take Chiari; "
               "it doesn't divide the army among its contingents or name its regiments: the units and their shares are "
               "ours.",
               "Villeroi ignored Catinat's warning and attacked an entrenched army: he is rated 7."])
    savoy = force(
        "chiari-savoy", F, "The Duke of Savoy's Army", BOURBON,
        "Victor Amadeus's Piedmontese, then Louis XIV's allies and the Duke himself one of Villeroi's generals, who went "
        "in with the French against the Imperial trenches; two years later he changed sides.",
        general(F, "Victor Amadeus II, Duke of Savoy", 8),
        [bde(F, "The Savoyard Foot", None, 7, [
            *many(6, F.infantry, "Savoyard battalions"),
        ]),
         bde(F, "The Savoyard Horse", None, 7, [
             *many(3, F.horse, "Savoyard horse"),
         ])],
        SAVOY_TROOPS, CONTINGENTS,
        notes=["The sources give the Savoyards no numbers at Chiari; a year later they were 10,000 of Vendôme's army at "
               "Luzzara. Their share here is ours."],
        flag=SAVOY)
    spanish = force(
        "chiari-spanish", F, "Vaudémont's Spanish", BOURBON,
        "The Spanish troops of the Duchy of Milan under its governor, the Prince of Vaudémont.",
        general(F, "Prince of Vaudémont", 8),
        [bde(F, "The Spanish Foot", None, 7, [
            *many(4, F.infantry, "Spanish battalions"),
        ]),
         bde(F, "The Spanish Horse", None, 7, [
             *many(3, F.horse, "Spanish horse"),
         ])],
        SPANISH_TROOPS, CONTINGENTS,
        notes=["The sources give the Spanish no numbers of their own: their share of the army is ours."],
        flag=SPAIN)
    return battle(
        "chiari", "Chiari", "1 September 1701",
        "The war's first summer in Italy went badly for France: Prince Eugene crossed the Alps, beat Catinat at Carpi "
        "and pushed the French back to the Oglio. Louis XIV sent Villeroi with orders to fight, and Eugene, expecting "
        "him, entrenched his smaller army before Chiari and waited. Villeroi attacked, believing the enemy in retreat, "
        "and lost over 3,000 men and 250 officers in a few hours against barely a few hundred Imperials. Within a week "
        "Britain, the Dutch and the Emperor had signed the Grand Alliance.",
        "Battle of Chiari", [eugene, french, savoy, spanish],
        {IMPERIAL: "Prince Eugene of Savoy", BOURBON: "Duc de Villeroi"})


# ─── Luzzara, 15 August 1702 ──────────────────────────────────────────────────────────────────────────────────

def luzzara():
    right = force(
        "luzzara-right", A, "Eugene's Right", IMPERIAL,
        "The Imperial right, hidden behind the Po dykes to fall on the Franco-Spanish army as it made camp: it went in "
        "at five in the afternoon against the Irish and Albemarle's Regiment on the French left and was thrown back "
        "four times.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "The Foot of the Right", None, 8, [
            *many(7, A.infantry, "Imperial battalions"),
            u(A.artillery, "Imperial guns"),
        ]),
         bde(A, "The Horse of the Right", None, 7, [
             *many(3, A.cuirassiers, "Imperial cuirassiers"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Eugene 26,000 men in two lines, the left under Visconti and the Prince of Commercy; it "
               "names no regiments: the units are ours. The broken ground left the horse little part: it is rated 7."],
        flag=AUSTRIA)
    left = force(
        "luzzara-left", A, "Commercy's Left", IMPERIAL,
        "The Imperial left under the Prince of Commercy, whose Danish infantry came close to breaking through again and "
        "again until he and several of his senior officers were killed, and Visconti's cavalry.",
        general(A, "Prince of Commercy", 8),
        [bde(A, "The Danish Foot", None, 8, [
            *many(5, A.infantry, "Danish battalions"),
        ]),
         bde(A, "The Imperial Foot of the Left", None, 7, [
             *many(4, A.infantry, "Imperial battalions"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "Visconti's Horse", "Count Visconti", 7, [
             *many(2, A.cuirassiers, "Imperial cuirassiers"),
             *many(2, A.dragoons, "Imperial dragoons"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["Wikipedia names Commercy's Danes but not their numbers: the units are ours. Commercy was killed.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    french = force(
        "luzzara-french", F, "Vendôme's French and Irish", BOURBON,
        "Vendôme's French, caught as they made camp outside Luzzara, which had just surrendered to them: they formed up "
        "in time, and the Irish regiments and Albemarle's on the left held against four attacks until midnight.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "The Irish Brigade and Albemarle's", None, 8, [
            u(F.foreign, "Albemarle's Regiment"),
            *many(3, F.foreign, "Irish Brigade battalions"),
        ]),
         bde(F, "The French Foot of the Left", None, 7, [
             *many(5, F.infantry, "French battalions"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "The French Foot of the Right", None, 7, [
             *many(6, F.infantry, "French battalions"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "The French Horse", None, 8, [
             *many(4, F.horse, "French horse"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives the Franco-Spanish-Savoyard army 30,000 to 35,000 men, among them 10,000 Savoyards and "
               "five regiments of the Irish Brigade; it names only Albemarle's Regiment: the other units are ours."])
    savoy = force(
        "luzzara-savoy", F, "The Savoyards", BOURBON,
        "The 10,000 troops of Victor Amadeus of Savoy, still Louis XIV's ally, serving in Vendôme's army.",
        general(F, None, 8),
        [bde(F, "The Savoyard Foot", None, 7, [
            *many(7, F.infantry, "Savoyard battalions"),
        ]),
         bde(F, "The Savoyard Horse", None, 7, [
             *many(3, F.horse, "Savoyard horse"),
         ])],
        SAVOY_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives the Savoyards 10,000 men, without their regiments: the units are ours."],
        flag=SAVOY)
    spanish = force(
        "luzzara-spanish", F, "Philip V's Spanish", BOURBON,
        "The small Spanish force, some 2,000 men, that the nineteen-year-old Philip V brought with him on his tour of "
        "his Italian kingdoms, with the king himself at their head.",
        general(F, "Philip V of Spain", 7),
        [bde(F, "The King's Spanish", None, 7, [
            *many(2, F.infantry, "Spanish battalions"),
        ])],
        SPANISH_TROOPS, CONTINGENTS,
        notes=["The Italian article gives Philip some 2,000 men: the units are ours. The young king, in his first "
               "battle, is rated 7."],
        flag=SPAIN)
    return battle(
        "luzzara", "Luzzara", "15 August 1702",
        "With Villeroi captured at Cremona, Louis XIV sent Vendôme to Italy, joined there by the young Philip V. Their "
        "army took Luzzara and its bridge over the Po, cutting Prince Eugene from his base, and Eugene came up and hid "
        "his army behind the river's dykes to fall on them as they made camp. Discovered, he attacked anyway at five in "
        "the afternoon; the fighting went on until midnight on broken ground where the cavalry could do little, the "
        "Prince of Commercy was killed, and neither army could renew it in the morning. Both claimed the victory, but "
        "the French had won back almost all they had lost the year before.",
        ["Battle of Luzzara"], [right, left, french, savoy, spanish],
        {IMPERIAL: "Prince Eugene of Savoy", BOURBON: "Duc de Vendôme"},
        more=[{"label": "Battaglia di Luzzara (Italian Wikipedia)",
               "url": "https://it.wikipedia.org/wiki/Battaglia_di_Luzzara"}])


# ─── Friedlingen, 14 October 1702 ─────────────────────────────────────────────────────────────────────────────

def friedlingen():
    villars = force(
        "friedlingen-french", F, "Villars's Army", FRENCH,
        "The 17,000 men and 35 guns Villars brought over the Rhine at Huningue to join the Bavarians. His infantry "
        "under Desbordes drove the Imperials off the Tüllinger heights and out of the Käferholz, then, with Desbordes "
        "dead, fled down the vineyards in panic; Magnac's cavalry beat the larger Imperial horse on the plain.",
        general(F, "Marshal Villars", 8),
        [bde(F, "Desbordes's Infantry", "Lieutenant-General Desbordes", 7, [
            u(F.infantry, "Régiment de Champagne"),
            u(F.infantry, "Régiment de Bourbonnais"),
            u(F.infantry, "Régiment de Poitou"),
            u(F.infantry, "Régiment de Vermandois"),
            *many(2, F.infantry, "French battalions"),
            u(F.artillery, "French guns"),
        ]),
         bde(F, "The Second Line of Foot", None, 7, [
             *many(5, F.infantry, "French battalions"),
             *many(2, F.artillery, "French guns"),
         ]),
         bde(F, "Magnac's Horse", "Comte de Magnac", 8, [
             *many(5, F.horse, "French horse"),
             u(F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Villars 17,000 men and 35 guns, the German article 17,000 to 20,000, and names Champagne, "
               "Bourbonnais, Poitou and Vermandois among his regiments: the other units are ours.",
               "Villars was made a Marshal of France two weeks later. His infantry, which broke when Desbordes was killed, is rated 7."])
    baden = force(
        "friedlingen-imperial", A, "Baden's Imperials and Circle Troops", IMPERIAL,
        "The Margrave of Baden's army of a few Imperial regiments and the Swabian and Franconian Circle troops of the "
        "Reichsarmee, turned about in the act of retreating: its infantry lost the heights and then retook the "
        "Käferholz at the point of the bayonet, while its cavalry, thrown in to cover them, was beaten back to the "
        "Kander.",
        general(A, "Margrave of Baden", 8),
        [bde(A, "Fürstenberg-Möskirch's Rearguard", "Karl von Fürstenberg-Möskirch", 7, [
            *many(2, A.infantry, "Imperial battalions"),
        ]),
         bde(A, "Prosper Fürstenberg's Foot", "Count Prosper Fürstenberg", 8, [
             *many(4, A.infantry, "Swabian Circle battalions"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "The Margraves' Foot", "Margrave of Baden-Durlach", 7, [
             *many(3, A.infantry, "Franconian Circle and Baden-Durlach battalions"),
         ]),
         bde(A, "Hohenzollern's Horse", "Count Hohenzollern", 8, [
             *many(4, A.cuirassiers, "Imperial and Circle cuirassiers"),
             *many(2, A.dragoons, "Imperial dragoons"),
         ])],
        "The Imperial regiments and the Swabian and Franconian Circle troops of the Reichsarmee are built from the "
        "Austrian list: their foot Austrian Infantry, their horse Cuirassiers or Dragoons.", CONTINGENTS,
        notes=["Wikipedia gives Baden 14,000 men; he reported only 8,000 engaged, French accounts 22,000 to 25,000. "
               "The sources name no regiments: the units are ours. Karl and Prosper von Fürstenberg and Hohenzollern "
               "all died of their wounds.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "friedlingen", "Friedlingen", "14 October 1702",
        "To join hands with Bavaria, which had just entered the war on France's side, Villars crossed the Rhine at "
        "Huningue. The Margrave of Baden, who had been blocking him, began to withdraw, then turned his army about to "
        "fight in the bend of the Rhine below the Tüllinger heights. The French infantry stormed the heights and the "
        "woods behind them, then broke and fled when the Imperial foot counter-attacked; on the plain the French "
        "cavalry beat the Imperial horse. Both claimed the victory: Villars was made a Marshal of France, but Baden had "
        "kept him from the Bavarians for that year.",
        "Battle of Friedlingen", [villars, baden],
        {FRENCH: "Marshal Villars", IMPERIAL: "Margrave of Baden"},
        more=[{"label": "Schlacht bei Friedlingen (German Wikipedia)",
               "url": "https://de.wikipedia.org/wiki/Schlacht_bei_Friedlingen"}])


# ─── Höchstädt, 20 September 1703 ─────────────────────────────────────────────────────────────────────────────

def hochstadt():
    stirum = force(
        "hochstadt-1703-imperial", A, "Limburg Stirum's Imperials", IMPERIAL,
        "The Imperial corps left on the Danube to hold Villars and the Elector while Baden marched on Augsburg, caught "
        "between two Franco-Bavarian armies. It beat off d'Husson's attack from the west, then had to fight its way "
        "north to Nördlingen, its cavalry spent by five hours in action and its baggage abandoned.",
        general(A, "Count Limburg Stirum", 7),
        [bde(A, "Schulenburg's Foot", "Johann Matthias von der Schulenburg", 8, [
            *many(5, A.infantry, "Imperial battalions"),
            u(A.artillery, "Imperial guns"),
        ]),
         bde(A, "The Imperial Horse", None, 7, [
             *many(3, A.cuirassiers, "Imperial cuirassiers"),
             u(A.dragoons, "Imperial dragoons"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["The German article gives Limburg Stirum 10,000 Imperials and 6,000 Prussians, Wikipedia 18,000 in all; "
               "neither names regiments: the units are ours. Limburg Stirum, caught between two armies, is rated 7."],
        flag=AUSTRIA)
    prussians = force(
        "hochstadt-1703-prussians", A, "Anhalt-Dessau's Prussians", IMPERIAL,
        "The 6,000 Prussians of Leopold of Anhalt-Dessau, whose stubborn rearguard kept the road to Nördlingen open "
        "and let the rest of the infantry escape. They lost 900 men.",
        general(A, "Leopold of Anhalt-Dessau", 8),
        [bde(A, "The Prussian Foot", None, 8, [
            u(A.grenadiers, "Prussian grenadiers"),
            *many(4, A.infantry, "Prussian battalions"),
        ]),
         bde(A, "The Prussian Horse", None, 7, [
             *many(2, A.cuirassiers, "Prussian horse"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["The German article gives the Prussians 6,000 men, without their regiments: the units are ours."],
        flag=PRUSSIA)
    husson = force(
        "hochstadt-1703-husson", F, "D'Husson's Corps", FRANCO_BAVARIAN,
        "The French corps left at Dillingen, which took the Imperial signal guns for Villars's and attacked alone at "
        "eight in the morning. Its men held Höchstädt and its castle against the Prussians, but by eleven the corps "
        "was falling apart.",
        general(F, "Marquis d'Husson", 7),
        [bde(F, "Cheyladet's Advance Guard", "General Cheyladet", 8, [
            *many(2, F.dragoons, "French dragoons"),
            u(F.horse, "French horse"),
        ]),
         bde(F, "D'Husson's Foot", None, 7, [
             *many(5, F.infantry, "French battalions"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives d'Husson 8,000 men in its summary and 13,000 in its account; it names no regiments: "
               "the units are ours. He attacked before Villars could come up: he is rated 7."])
    main = force(
        "hochstadt-1703-main", F, "Villars and the Elector", FRANCO_BAVARIAN,
        "The main Franco-Bavarian army, 15,000 strong, marching from Donauwörth: Arco's Bavarian cavalry charged as "
        "soon as it arrived to hold the Imperials while the slower infantry tried to cut the road north, and four "
        "French battalions got across it before they were thrown off.",
        general(F, "Marshal Villars", 8),
        [bde(F, "Arco's Bavarian Horse", "Count Arco", 8, [
            *many(4, F.horse, "Bavarian cuirassiers"),
        ]),
         bde(F, "The French Foot", None, 7, [
             *many(6, F.infantry, "French battalions"),
             u(F.artillery, "French guns"),
         ]),
         bde(F, "The Bavarian Foot", None, 7, [
             *many(4, F.infantry, "Bavarian battalions"),
         ]),
         bde(F, "The French Horse", None, 8, [
             *many(2, F.horse, "French horse"),
         ])],
        FRENCH_TROOPS + " " + BAVARIAN_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives the main army 15,000 men, led by Villars with the Elector; it names no regiments and "
               "doesn't divide it between French and Bavarians: the units and their shares are ours."])
    return battle(
        "hochstadt-1703", "Höchstädt", "20 September 1703",
        "The first battle at Höchstädt, eleven months before Blenheim was fought over much the same ground. While the "
        "Margrave of Baden marched on Augsburg, he left Count Limburg Stirum with 18,000 Imperials and Prussians on the "
        "Danube. Villars and the Elector of Bavaria caught him between two armies; he beat off the first, d'Husson's, "
        "then had to fight his way north to Nördlingen, leaving his baggage and 4,500 men behind, his Prussians holding "
        "the road open to the last.",
        "First Battle of Höchstädt", [stirum, prussians, husson, main],
        {IMPERIAL: "Count Limburg Stirum", FRANCO_BAVARIAN: "Marshal Villars"},
        more=[{"label": "Erste Schlacht bei Höchstädt (German Wikipedia)",
               "url": "https://de.wikipedia.org/wiki/Erste_Schlacht_bei_H%C3%B6chst%C3%A4dt"}])


# ─── Cassano, 16 August 1705 ──────────────────────────────────────────────────────────────────────────────────

def cassano():
    vendome = force(
        "cassano-french", F, "Vendôme's Army", FRENCH,
        "The French army Vendôme rushed to Cassano with 2,000 horse at its head, to find his brother's troops caught "
        "between the Retorto canal and the Adda with their baggage blocking the bridge. Saint-Hilaire's guns in the "
        "town swept the bridge, the Irish Brigade went to the left, and the line held through hours of fighting back "
        "and forth across the water.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "The Left on the Retorto", None, 7, [
            *many(5, F.infantry, "French battalions"),
        ]),
         bde(F, "The Irish Brigade", None, 8, [
             *many(3, F.foreign, "Irish Brigade battalions"),
         ]),
         bde(F, "The Centre at the Bridge", None, 7, [
             *many(5, F.infantry, "French battalions"),
         ]),
         bde(F, "Saint-Hilaire's Guns", "Armand de Saint-Hilaire", 8, [
             *many(3, F.artillery, "French guns in Cassano"),
         ]),
         bde(F, "The French Horse", None, 8, [
             *many(4, F.horse, "French horse"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Vendôme 22,000 to 24,000 men and has four regiments of the Irish Brigade sent to the "
               "left; it names no other regiments: the units are ours."],
        missing=[("The Grand Prior's four brigades", "Left at Rivolta d'Adda, ten kilometres off, and never called in")])
    eugene = force(
        "cassano-imperial", A, "Eugene's Imperials", IMPERIAL,
        "Prince Eugene's army, which had marched through the night to cross the Adda at Cassano. Its grenadiers took "
        "the Retorto bridge and lost it to the French guns, then seized the sluices to drain the canal; Eugene was "
        "wounded twice and had to leave the field.",
        general(A, "Prince Eugene of Savoy", EUGENE),
        [bde(A, "The Grenadiers at the Retorto", None, 8, [
            *many(2, A.grenadiers, "Imperial grenadiers"),
        ]),
         bde(A, "The Imperial Foot", None, 8, [
             *many(6, A.infantry, "Imperial battalions"),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "The Imperial Horse", None, 7, [
             *many(4, A.cuirassiers, "Imperial cuirassiers"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Eugene 20,000 to 24,000 men, the German article 8,000 of them Prussians; neither names "
               "regiments: the units are ours.", AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    prussians = force(
        "cassano-prussians", A, "Anhalt-Dessau's Prussians", IMPERIAL,
        "The Prussians of Leopold of Anhalt-Dessau and Stille, sent into the half-drained canal against the French "
        "left. They took the far bank, at heavy cost, and Anhalt-Dessau was wounded; their wet muskets, the French "
        "said, would not fire.",
        general(A, "Leopold of Anhalt-Dessau", 8),
        [bde(A, "The Prussian Foot", None, 8, [
            *many(6, A.infantry, "Prussian battalions"),
        ]),
         bde(A, "Stille's Brigade", "Ulrich Christoph von Stille", 7, [
             *many(2, A.infantry, "Prussian battalions"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["The German article gives the Prussians 8,000 men under Anhalt-Dessau and Stille, without their "
               "regiments: the units are ours."],
        flag=PRUSSIA)
    return battle(
        "cassano-1705", "Cassano", "16 August 1705",
        "Prince Eugene, marching to relieve Victor Amadeus in Turin, made for the crossing of the Adda at Cassano while "
        "the French thought him bound for Mantua. Vendôme raced there with his cavalry, found his brother's troops "
        "caught between a canal and the river, and threw their baggage into the water to clear the bridge. For three to "
        "five hours the fighting surged back and forth across the canal and the river; Eugene was twice wounded, nearly "
        "a quarter of those engaged were lost, and the armies ended where they began. The relief of Turin was put off a "
        "year.",
        "Battle of Cassano (1705)", [vendome, eugene, prussians],
        {FRENCH: "Duc de Vendôme", IMPERIAL: "Prince Eugene of Savoy"},
        more=[{"label": "Schlacht bei Cassano (German Wikipedia)",
               "url": "https://de.wikipedia.org/wiki/Schlacht_bei_Cassano_(1705)"}])


# ─── Calcinato, 19 April 1706 ─────────────────────────────────────────────────────────────────────────────────

def calcinato():
    vendome = force(
        "calcinato-french", F, "Vendôme's Army", FRENCH,
        "The 18,000 infantry and 5,000 cavalry Vendôme marched overnight on Calcinato, having let it be thought he was "
        "ill and short of supplies. They crossed the Lonato canal at daybreak, went uphill with the bayonet, and turned "
        "the Imperial retreat into a rout.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "The French Right", None, 8, [
            *many(6, F.infantry, "French battalions"),
        ]),
         bde(F, "The French Centre", None, 7, [
             *many(6, F.infantry, "French battalions"),
             *many(2, F.artillery, "French guns"),
         ]),
         bde(F, "The French Left", None, 7, [
             *many(6, F.infantry, "French and Spanish battalions"),
         ]),
         bde(F, "The French Horse", None, 8, [
             *many(4, F.horse, "French horse"),
             *many(2, F.dragoons, "French dragoons"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Vendôme 18,000 infantry and 5,000 cavalry, the German article 58 battalions and 65 "
               "squadrons in the army; neither names regiments: the units are ours."])
    reventlow = force(
        "calcinato-imperial", A, "Reventlow's Imperials", IMPERIAL,
        "The Imperial army left in winter quarters under the Danish general Reventlow while Prince Eugene was away, "
        "with most of its guns at Gavardo. Surprised, it made a stand on the heights; its left was driven in by the "
        "bayonet, its right gave way, and the retreat to Salò became a rout.",
        general(A, "Count Reventlow", 7),
        [bde(A, "The Imperial Left", None, 7, [
            *many(4, A.infantry, "Imperial battalions"),
        ]),
         bde(A, "The Imperial Right", None, 7, [
             *many(4, A.infantry, "Imperial battalions"),
             u(A.artillery, "The guns not at Gavardo"),
         ]),
         bde(A, "The Prussian Contingent", None, 8, [
             *many(2, A.infantry, "Prussian battalions"),
         ]),
         bde(A, "Reventlow's Horse", None, 8, [
             *many(2, A.cuirassiers, "Imperial cuirassiers"),
         ])],
        IMPERIAL_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Reventlow 10,000 to 12,000 men, the German article 19,000 with 37 battalions, 15 "
               "squadrons and 16 guns, a Prussian contingent among them; neither names regiments: the units are ours.",
               "Reventlow, surprised with his guns elsewhere, is rated 7."],
        flag=AUSTRIA)
    return battle(
        "calcinato", "Calcinato", "19 April 1706",
        "With Prince Eugene still in Vienna, his army in Lombardy wintered under the Danish general Reventlow around "
        "Calcinato and Montichiari. Vendôme let it be thought he was ill and unready, then marched overnight with "
        "23,000 men and fell on Reventlow at daybreak. The Imperials stood on the heights until their left was driven "
        "in with the bayonet and their right gave way; the retreat became a rout, with 6,000 men killed, wounded or "
        "taken. Eugene arrived that evening to gather what was left.",
        "Battle of Calcinato", [vendome, reventlow],
        {FRENCH: "Duc de Vendôme", IMPERIAL: "Count Reventlow"},
        more=[{"label": "Schlacht bei Calcinato (German Wikipedia)",
               "url": "https://de.wikipedia.org/wiki/Schlacht_bei_Calcinato"}])


# ─── Wynendael, 28 September 1708 ─────────────────────────────────────────────────────────────────────────────

def wynendael():
    webb = force(
        "wynendael-allied", B, "Webb's Convoy Escort", ALLIED,
        "The 6,000 infantry and 1,500 cavalry escorting 700 wagons of ammunition from Ostend to the siege of Lille, "
        "drawn up by Webb in two lines across a clearing with woods on both flanks, Prussian, Hanoverian and Dutch "
        "regiments hidden among the trees. They stood while the convoy rolled on behind them.",
        general(B, "John Richmond Webb", 8),
        [bde(B, "The First Line", None, 8, [
            *many(2, B.infantry, "British battalions"),
            u(B.allied, "Dutch battalions", PLATOON),
        ]),
         bde(B, "The Second Line", "Cornelis van Nassau-Woudenberg", 7, [
             u(B.infantry, "British battalions"),
             u(B.allied, "Dutch and German battalions", PLATOON),
         ]),
         bde(B, "The Right-Hand Wood", None, 8, [
             u(B.allied, "Heukelom's Regiment", PLATOON),
             u(B.allied, "Dutch and Hanoverian grenadiers", GRENADIERS),
         ]),
         bde(B, "The Left-Hand Wood", None, 8, [
             u(B.allied, "A Prussian regiment"),
             u(B.allied, "Prussian grenadiers", GRENADIERS),
         ]),
         bde(B, "The Third Line, from Oudenburg", None, 7, [
             u(B.allied, "Two battalions from Oudenburg"),
             u(B.allied, "Six hundred grenadiers", GRENADIERS),
         ]),
         bde(B, "The Escort's Horse", "Carl von Lottum", 8, [
             *many(2, B.allied_dragoons, "Allied horse"),
         ])],
        ALLIED_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives Webb 6,000 infantry and 1,500 cavalry, with Prussian, Hanoverian and Dutch regiments in "
               "the woods; the Dutch article puts the Dutch regiment of Heukelom on the right with grenadiers and "
               "Hanoverians, a Prussian regiment with grenadiers on the left, and a third line of two battalions and "
               "600 grenadiers from Oudenburg. The other units are ours.",
               "Lottum harried the French approach with only 150 horse before the battle."],
        missing=[("Cadogan's cavalry", "Sent by Marlborough, it arrived when the battle was as good as won")],
        flag=BRITAIN)
    la_mothe = force(
        "wynendael-french", F, "La Mothe's Army", FRENCH,
        "The French and Spanish troops the Comte de la Mothe gathered from the garrison of Bruges to stop the convoy: "
        "four lines of infantry and four of dragoons in the clearing, forty heavy guns, and two lines of cavalry behind. "
        "Crowded into the gap between the woods, the infantry was shot to pieces from the front and both flanks.",
        general(F, "Comte de la Mothe", 7),
        [bde(F, "The First and Second Lines of Foot", None, 8, [
            *many(5, F.infantry, "French battalions"),
        ]),
         bde(F, "The Third and Fourth Lines of Foot", None, 7, [
             *many(5, F.infantry, "French and Spanish battalions"),
         ]),
         bde(F, "The Dragoons", None, 8, [
             *many(4, F.dragoons, "French dragoons"),
         ]),
         bde(F, "The Great Battery", None, 8, [
             *many(3, F.artillery, "Heavy guns"),
         ]),
         bde(F, "The Horse", None, 8, [
             *many(4, F.horse, "French horse"),
         ])],
        FRENCH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives La Mothe 22,000 to 24,000 men; the Dutch article has four lines of infantry, four of "
               "dragoons, a battery of forty heavy guns and two lines of cavalry. Neither names regiments: the units are "
               "ours. La Mothe's plan, the Dutch article says, was uninspired: he is rated 7."])
    return battle(
        "wynendael", "Wynendael", "28 September 1708",
        "Besieging Lille, Marlborough needed ammunition, shipped to Ostend and sent on in a convoy of 700 slow wagons "
        "under Major-General Webb with 7,500 men. The Comte de la Mothe came out from Bruges with three times as many "
        "to stop it. Webb drew up across a clearing near Wijnendale castle, with woods on both flanks hiding his "
        "Prussian, Hanoverian and Dutch regiments; the French, packed into the gap, were cut down from three sides and "
        "after two attacks gave up the field. The convoy reached Lille the next day, and the city fell three weeks "
        "later.",
        "Battle of Wijnendale", [webb, la_mothe],
        {ALLIED: "John Richmond Webb", FRENCH: "Comte de la Mothe"},
        more=[{"label": "Slag bij Wijnendale (Dutch Wikipedia)",
               "url": "https://nl.wikipedia.org/wiki/Slag_bij_Wijnendale"}])


# ─── Saragossa, 20 August 1710 ────────────────────────────────────────────────────────────────────────────────

def saragossa():
    centre = force(
        "saragossa-1710-centre", A, "Starhemberg's Centre", ALLIED,
        "The German, Austrian and Habsburg Spanish infantry of the centre, which Starhemberg led himself down under "
        "heavy fire into the ravine of the Barranco de la Muerte and up the other side straight at the Bourbon line.",
        general(A, "Guido Starhemberg", 8),
        [bde(A, "The Austrian and German Foot", None, 8, [
            *many(6, A.infantry, "Austrian and German battalions"),
            u(A.artillery, "Allied guns"),
        ]),
         bde(A, "The Habsburg Spanish Foot", None, 7, [
             *many(3, A.infantry, "Habsburg Spanish battalions"),
             u(A.artillery, "Allied guns"),
         ])],
        IMPERIAL_TROOPS + " The Habsburg Spanish foot is Austrian Infantry, the book having no list for it.",
        CONTINGENTS,
        notes=["Wikipedia gives Starhemberg 37 battalions and 43 squadrons, the centre mainly German, Austrian and "
               "Spanish infantry; it names no regiments: the units, and the share of each wing, are ours."],
        flag=AUSTRIA)
    right = force(
        "saragossa-1710-right", B, "Stanhope's Right", ALLIED,
        "The allied right under James Stanhope, British, Portuguese and Austrian cavalry with the British foot. Eight "
        "Portuguese squadrons were beaten and chased from the field, but the Bourbon left broke its order to pursue "
        "them, and Stanhope rode into the gap.",
        general(B, "Earl Stanhope", 8),
        [bde(B, "The British Foot", None, 8, [
            *many(3, B.infantry, "British battalions"),
        ]),
         bde(B, "The British Dragoons", None, 8, [
             *many(2, B.dragoons, "British dragoons"),
         ]),
         bde(B, "The Portuguese and Austrian Horse", None, 7, [
             *many(2, B.allied_dragoons, "Portuguese horse"),
             u(B.allied_dragoons, "Austrian horse"),
         ])],
        ALLIED_TROOPS + " The Portuguese and Austrian horse are Allied Dragoons too.", CONTINGENTS,
        notes=["Wikipedia has the right of British, Portuguese and Austrian cavalry, and eight Portuguese squadrons "
               "routed; it names no regiments: the units are ours."],
        flag=BRITAIN)
    left = force(
        "saragossa-1710-left", B, "Atalaia's Left", ALLIED,
        "The allied left under the Portuguese Count of Atalaia, Dutch battalions and the Catalan, Aragonese and "
        "Valencian regiments raised for Charles III, which threw back the Bourbon attack and scattered its recruits.",
        general(B, "Count of Atalaia", 8),
        [bde(B, "The Dutch Foot", None, 8, [
            *many(3, B.allied, "Dutch battalions", PLATOON),
        ]),
         bde(B, "The Catalan Foot", None, 7, [
             *many(3, B.allied, "Catalan, Aragonese and Valencian battalions"),
         ]),
         bde(B, "The Horse of the Left", None, 7, [
             *many(2, B.allied_dragoons, "Catalan horse"),
         ])],
        ALLIED_TROOPS + " The Catalan, Aragonese and Valencian regiments are Allied Infantry and Dragoons too.",
        CONTINGENTS,
        notes=["Wikipedia has the left of Catalan and Dutch troops, the Catalan article Aragonese, Valencian and "
               "Catalan regiments and Dutch; neither names them: the units are ours."],
        flag=DUTCH)
    bourbon = force(
        "saragossa-1710-bourbon", F, "De Bay's Army", BOURBON,
        "Philip V's army, beaten at Almenar and drawn up before Saragossa between the Ebro and the Torrero heights: its "
        "Spanish and Walloon veterans charged well, but its horse halted to fire pistols and carbines instead of "
        "charging home, and in under three hours it lost its guns, up to 87 flags and standards, some 6,000 killed and "
        "wounded and as many taken.",
        general(F, "Marquis de Bay", 7),
        [bde(F, "The Guards", "Duke of Havré", 8, [
            *many(2, F.guards, "Spanish Guards"),
            *many(2, F.guards, "Walloon Guards"),
        ]),
         bde(F, "The Bourbon Centre", None, 7, [
             *many(8, F.infantry, "Spanish battalions"),
             *many(2, F.artillery, "Bourbon guns"),
         ]),
         bde(F, "The Bourbon Right", None, 7, [
             *many(7, F.infantry, "Spanish battalions"),
             u(F.artillery, "Bourbon guns"),
         ]),
         bde(F, "The Horse of the Left", None, 8, [
             *many(5, F.horse, "Castilian horse"),
         ]),
         bde(F, "The Horse of the Right", None, 7, [
             *many(4, F.horse, "Spanish horse"),
         ])],
        SPANISH_TROOPS, CONTINGENTS,
        notes=["Wikipedia gives de Bay 38 battalions, 54 squadrons and up to 36 guns, with Spanish and Walloon veterans "
               "and raw recruits among them; it names no regiments: the units are ours, the Guards among them our guess. "
               "The Duke of Havré was killed.",
               "De Bay was beaten in three hours: he is rated 7."],
        flag=SPAIN)
    return battle(
        "saragossa-1710", "Saragossa", "20 August 1710",
        "Beaten at Almenar in July, Philip V's army fell back on Saragossa and drew up under the Marquis de Bay between "
        "the Ebro and the Torrero heights. Starhemberg's allies crossed the river and, after four hours of cannonade, "
        "attacked: the Bourbon horse beat the Portuguese on the right but Stanhope broke through the gap they left, "
        "the Dutch and Catalans threw back the attack on the left, and Starhemberg led the centre through the "
        "Barranco de la Muerte. In under three hours the Bourbon army was destroyed, and the road to Madrid lay open.",
        "Battle of Saragossa", [centre, right, left, bourbon],
        {ALLIED: "Guido Starhemberg", BOURBON: "Marquis de Bay"},
        more=[{"label": "Batalla de Monte de Torrero (Catalan Wikipedia)",
               "url": "https://ca.wikipedia.org/wiki/Batalla_de_Monte_de_Torrero"}])


# ─── Brihuega, 8–9 December 1710 ──────────────────────────────────────────────────────────────────────────────

def brihuega():
    vendome = force(
        "brihuega-bourbon", F, "Vendôme's Pursuit", BOURBON,
        "The Franco-Spanish army Vendôme had rebuilt from Spanish volunteers and regulars, the Irish brigade and French "
        "troops quietly sent into Spanish service, which marched day and night from Talavera, swam the flooded "
        "Henares, and caught the British in Brihuega. Its heavy guns breached the walls, a mine blew in a gate, and it "
        "stormed the town street by street.",
        general(F, "Duc de Vendôme", 8),
        [bde(F, "The Spanish Foot", None, 7, [
            *many(6, F.infantry, "Spanish battalions"),
        ]),
         bde(F, "The Irish Brigade", None, 8, [
             *many(2, F.foreign, "Irish battalions in Spanish service"),
         ]),
         bde(F, "The French Foot", None, 7, [
             *many(4, F.infantry, "French battalions in Spanish service"),
             *many(2, F.artillery, "Heavy guns"),
         ]),
         bde(F, "Vendôme's Horse", None, 8, [
             *many(4, F.horse, "Spanish horse"),
         ])],
        SPANISH_TROOPS + " The French battalions are French Infantry, the Irish Foreign Infantry.", BATTALION,
        notes=["Wikipedia gives Vendôme 10,000 men at Brihuega, the Spanish article more than 20,000 in his army; "
               "neither names regiments: the units are ours."],
        flag=SPAIN)
    stanhope = force(
        "brihuega-allied", B, "Stanhope's Rearguard", ALLIED,
        "The 4,000 British of the allied army retreating from Madrid, a day's march behind Starhemberg, resting in "
        "Brihuega and sure no enemy foot was within days of them. They fired until their powder was gone, charged with "
        "the bayonet, set fire to the houses the enemy took, and surrendered on honourable terms.",
        general(B, "Earl Stanhope", 7),
        [bde(B, "Wills's Foot", "Charles Wills", 8, [
            *many(6, B.infantry, "British battalions"),
        ]),
         bde(B, "The British Dragoons", None, 8, [
             *many(2, B.dragoons, "British dragoons"),
         ])],
        "The British foot is British Infantry and the dragoons British Dragoons.", BATTALION,
        notes=["Wikipedia gives Stanhope 4,000 British, with Charles Wills among his generals; it names no regiments: "
               "the units, and the split into foot and dragoons, are ours.",
               "Stanhope, caught unawares and forced to surrender, is rated 7."],
        flag=BRITAIN)
    return battle(
        "brihuega", "Brihuega", "8–9 December 1710",
        "With Madrid untenable, the allies left it in November and retreated towards Catalonia in two bodies for want "
        "of forage, the 4,000 British under James Stanhope a day behind Starhemberg's main army. Vendôme pursued with "
        "astonishing speed, swimming the flooded Henares, and caught Stanhope resting in Brihuega. The British held the "
        "walls until their powder ran out and fought on in the burning streets, then surrendered on 9 December. "
        "Starhemberg, marching back to help, met Vendôme at Villaviciosa two days later.",
        "Battle of Brihuega", [vendome, stanhope],
        {BOURBON: "Duc de Vendôme", ALLIED: "Earl Stanhope"},
        more=[{"label": "Batalla de Brihuega (Spanish Wikipedia)",
               "url": "https://es.wikipedia.org/wiki/Batalla_de_Brihuega"}])


# ─── The fleet actions, on Fleet Ledger ───────────────────────────────────────────────────────────────────────

def fleet_battle(bid, name, date, summary, wiki, slug):
    url = FLEET + slug
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": ART[bid], "summary": summary,
            "sources": [{"label": f"{wiki} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")},
                        {"label": f"{wiki.split(" (")[0]} (Fleet Ledger)", "url": url}],
            "fleet": {"url": url}, "forces": []}


def vigo_bay():
    return fleet_battle(
        "vigo-bay", "Vigo Bay", "23 October 1702",
        "Rooke's Anglo-Dutch fleet, turned away from Cádiz, found the Spanish treasure fleet and its French escort "
        "under Châteaurenault in the inner bay at Rande, behind a boom and forts. Troops stormed the forts, Hopsonn's "
        "Torbay broke the boom, and every French ship of the line was taken or burned with the galleons, though most of "
        "the silver had already been landed. The victory helped bring Portugal into the alliance.",
        "Battle of Vigo Bay", "vigo-bay-1702")


def malaga():
    return fleet_battle(
        "malaga-1704", "Málaga", "24 August 1704",
        "The war's only great fleet battle: the Comte de Toulouse brought the French fleet out of Toulon to retake "
        "Gibraltar and met Rooke's Anglo-Dutch fleet off Vélez-Málaga, some fifty ships of the line a side, and they "
        "fought in parallel lines all day without a ship lost. The allies, short of shot after Gibraltar, drew off, but "
        "the French went home, Gibraltar was saved, and their battle fleet never again put to sea in strength.",
        "Battle of Málaga (1704)", "malaga-1704")


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in {v[0]: v for v in PORTRAIT_FILES.values()}.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in (chiari(), luzzara(), friedlingen(), hochstadt(), schellenberg(), blenheim(), cassano(), calcinato(),
              ramillies(), turin(), almansa(), oudenarde(), wynendael(), malplaquet(), saragossa(), brihuega(),
              villaviciosa(), denain(), vigo_bay(), malaga()):
        write(b)
