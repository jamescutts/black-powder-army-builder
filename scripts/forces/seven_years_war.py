"""
Writes the forces of the Seven Years' War's battles in Europe (src/data/battles/<id>.json) on The Last Argument of
Kings' points-free lists (scripts/lists/last_argument_of_kings.py): the Prussian Army, the Austrian Army (with its
Reichsarmee upgrades for the Empire's army), the Russian Army, the French Army in Europe, and the British Army in
Europe, whose Allied Infantry and Dragoons stand for the Hanoverians, Hessians and Brunswickers. Also the war's fleet
actions in European waters, which link out to Fleet Ledger.

The book has Frederick the Great as a named commander, and the Prussians' drill, but no scenarios or lists for the
war's battles, so the forces come from the Project Seven Years War's orders of battle (kronoskaf.com), themselves
mostly from the German General Staff's history, with Wikipedia's accounts of the battles.

    python3 scripts/forces/seven_years_war.py && npm run check:forces

Summaries are our own words.
"""

import time

from jacobite import C, many, u, write  # also puts scripts/lists on the path
from jacobite import art as _art
from awi_portraits import PUBLIC, fetch, local_name, portrait  # noqa: E402

CAMPAIGN = "seven-years-war"
PRUSSIAN, AUSTRIAN, RUSSIAN, FRENCH, ALLIED, FRANCO_IMPERIAL = (
    "Prussian", "Austrian", "Russian", "French", "Allied", "Franco-Imperial")

EXCELLENT, AVERAGE, POOR, IDIOT = ("Excellent Commander (Staff Rating 9)", "Average Commander (Staff Rating 8)",
                                   "Poor Commander (Staff Rating 7)", "Idiot Commander (Staff Rating 6)")
RATED = {9: EXCELLENT, 8: AVERAGE, 7: POOR, 6: IDIOT}
FREDERICK = "Frederick the Great (Staff Rating 9)"

# The generals who lead a side or a force, by the names the forces give them: public-domain portraits from Wikimedia
# Commons, served from public/portraits at 250px.
PORTRAIT_FILES = {
    "Frederick II": ("Friedrich der Große - Johann Georg Ziesenis - Google Cultural Institute (cropped 2).jpg",
                     "Frederick II, King in Prussia", "Johann Georg Ziesenis", "1763", "50% 18%"),
    "Prince Charles of Lorraine": ("Martin van Meytens 007.jpg", "Prince Charles Alexander of Lorraine",
                                   "Martin van Meytens", "1743", "50% 18%"),
    "Prince William, Duke of Cumberland": ("William Augustus, Duke of Cumberland by Sir Joshua Reynolds.jpg",
                                           "Prince William, Duke of Cumberland", "Joshua Reynolds", "c. 1759",
                                           "50% 20%"),
    "Count Browne": ("Maximilian Ulysses Browne (18th-century painting).jpg",
                     "Field Marshal Maximilian Ulysses, Count Browne", "unknown", None, "50% 14%"),
    "Count Daun": ("Leopold Joseph Graf Daun.jpg", "Field Marshal Leopold Joseph, Count Daun",
                   "attributed to Martin van Meytens or his workshop", None, "50% 14%"),
    "Duc d'Estrées": ("Louis Charles César Le Tellier.jpg", "Louis Charles César Le Tellier, Duc d'Estrées",
                      "Louis-Michel van Loo", "1759", "50% 22%"),
    "Count Apraksin": ("Stepaapraxin.jpg", "Field Marshal Stepan Fyodorovich Apraksin", "unknown", None, "50% 16%"),
    "Hans von Lehwaldt": ("Johann von Lewaldt RSAO.png", "Field Marshal Hans von Lehwaldt", "Leonhard Schorer", None,
                          "50% 20%"),
    "Prince of Soubise": ("Charles de Rohan, Prince of Soubise, Marshal of France - Versailles MV 1098.jpg",
                          "Charles de Rohan, Prince of Soubise, Marshal of France", "unknown", None, "50% 16%"),
    "Duke of Brunswick-Bevern": ("AugustWilhelmBraunschweigBevernPhAKilian.jpg",
                                 "August Wilhelm, Duke of Brunswick-Bevern", "Philipp Andreas Kilian", None,
                                 "50% 20%"),
    "Prince of Hildburghausen": ("Prinz-von-Sachsen-Hildburghausen.jpg",
                                 "Prince Joseph Frederick of Saxe-Hildburghausen", "Johann Valentin Tischbein", None,
                                 "50% 20%"),
    "Count Nádasdy": ("Franz Leopold von Nádasdy ban of Croatia.jpg", "Field Marshal Franz Leopold, Count Nádasdy",
                      "unknown Hungarian painter", None, "50% 16%"),
}
PORTRAITS = {name: portrait(file, title, artist, date, focus)
             for name, (file, title, artist, date, focus) in PORTRAIT_FILES.items()}

NOTES = [
    "The Last Argument of Kings has no scenario lists for this war: the force is built from the Project Seven Years "
    "War's order of battle, after the German General Staff's history.",
    "Staff Ratings are ours: 8, or 7 for a commander who was beaten or let his men down (or where the list needs it), "
    "and the book's own for Frederick.",
]
REGIMENTS = ("One unit to each regiment of foot (two battalions, three for a few), each grenadier battalion, and each "
             "regiment of horse (five or six squadrons; ten-squadron regiments of dragoons and hussars count as one "
             "or two, as they fought). Single battalions brigaded together are one unit. About one unit of guns to "
             "fifteen heavy pieces: battalion guns aren't counted.")
PRUSSIAN_TROOPS = ("Grenadier battalions, of the grenadier companies of two regiments, are Prussian Infantry: the list "
                   "has no grenadiers. The Garde du Corps, Gens d'Armes and Leib-Carabiniers are Prussian Cuirassiers "
                   "like the line regiments. Platoon Firing and the Crack upgrade are left to the player: the list "
                   "allows them, not every regiment earned them.")
PRUSSIAN_CUIRASSIERS = ("The Prussian list allows Cuirassiers up to a tenth of the army; Frederick's armies had far "
                        "more, and all are here.")
AUSTRIAN_TROOPS = ("The grenzer battalions of the Military Border are Austrian Light Infantry; the grenadier "
                   "companies, massed into battalions, Austrian Grenadiers; the elite carabinier and horse grenadier "
                   "companies, massed, Cuirassiers.")
AUSTRIAN_EIGHTS = "The Austrian list allows no more than three commanders at Staff Rating 8: the others are 7."

AUSTRIA, PRUSSIA, RUSSIA, FRANCE, REICH, SAXONY = (
    "/flags/austria.svg", "/flags/prussia.png", "/flags/russia.svg", "/flags/france-bourbon.svg",
    "/flags/reichsadler.svg", "/flags/saxony.svg")


class P:
    """The Prussian Army (prussian-1740)"""
    nation, brigade, cinc = "prussian-1740", "lkp-brigade", "lkp-cinc"
    guards, infantry, garrison, jaegers = "lkp-guards", "lkp-infantry", "lkp-garrison", "lkp-jaegers"
    cuirassiers, dragoons, hussars, artillery = "lkp-cuirassiers", "lkp-dragoons", "lkp-hussars", "lkp-artillery"


class A:
    """The Austrian Army (austrian-1700)"""
    nation, brigade, cinc = "austrian-1700", "lka-brigade", "lka-cinc"
    grenadiers, infantry, light = "lka-grenadiers", "lka-infantry", "lka-light-infantry"
    cuirassiers, dragoons, hussars, artillery = "lka-cuirassiers", "lka-dragoons", "lka-hussars", "lka-artillery"


class R:
    """The Russian Army (russian-1700)"""
    nation, brigade, cinc = "russian-1700", "lkr-brigade", "lkr-cinc"
    guards, infantry, garrison = "lkr-guards", "lkr-infantry", "lkr-garrison"
    horse_guards, cuirassiers, dragoons, cossacks = "lkr-horse-guards", "lkr-cuirassiers", "lkr-dragoons", \
        "lkr-cossacks"
    artillery = "lkr-artillery"


class F:
    """The French Army in Europe (french-1700)"""
    nation, brigade, cinc = "french-1700", "lkf-brigade", "lkf-cinc"
    guards, infantry, foreign, militia, light = "lkf-guards", "lkf-infantry", "lkf-foreign", "lkf-militia", \
        "lkf-light-infantry"
    gendarmerie, horse, dragoons, hussars = "lkf-gendarmerie", "lkf-line-cavalry", "lkf-dragoons", "lkf-hussars"
    artillery = "lkf-artillery"


class B:
    """The British Army in Europe (british-1700), with its Allied Infantry and Dragoons"""
    nation, brigade, cinc = "british-1700", "lkb-brigade", "lkb-cinc"
    guards, infantry, highlanders = "lkb-guards", "lkb-infantry", "lkb-highlanders"
    horse, dragoons, artillery = "lkb-horse", "lkb-dragoons", "lkb-artillery"
    allied, allied_dragoons = "lkb-allied-infantry", "lkb-allied-dragoons"


GRENADIERS = "grenadiers-allied-infantry"
REICH_RAW, REICH_UNTESTED = "reichsarmee-raw-infantry", "reichsarmee-untested-infantry"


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


def force(fid, L, name, side, summary, command, brigades, troops, notes=(), flag=None, missing=(),
          scale=REGIMENTS):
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


KRONOSKAF = "https://www.kronoskaf.com/syw/index.php?title="


def battle(bid, name, date, summary, wiki, kronoskaf, forces, sides, more=()):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": ART[bid]} if bid in ART else {}),
            "sides": {k: {"commander": v, **({"portrait": PORTRAITS[v]} if v in PORTRAITS else {})}
                      for k, v in sides.items() if v}, "summary": summary,
            "sources": [{"label": f"Project Seven Years War: {kronoskaf.split(' - ', 1)[1]} (order of battle)",
                         "url": KRONOSKAF + kronoskaf.replace(" ", "_")},
                        {"label": f"{wiki} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")},
                        *more],
            "forces": forces}


def art(src, title, artist, date, page, **kw):
    """A battle's picture, without a date where its source gives none"""
    return {k: v for k, v in _art(src, title, artist, date, page, **kw).items() if v is not None}


ART = {
    "lobositz": art("/art/schlacht-bei-lobositz-960.jpg", "The Battle of Lobositz", "unknown engraver", None,
                    C + "Schlacht_bei_Lobositz.jpg"),
    "prague": art("/art/johann-christoph-frisch-death-of-field-marshal-schwerin-960.jpg",
                  "The Death of Field Marshal von Schwerin at the Battle of Prague", "Johann Christoph Frisch", None,
                  C + "Johann_Christoph_Frisch_-_Death_of_Field_Marshal_Schwerin.jpg"),
    "kolin": art("/art/hgm-querfurt-die-schlacht-bei-kolin-960.jpg", "Die Schlacht bei Kolin", "August Querfurt",
                 "c. 1760", C + "HGM_Querfurt_Die_Schlacht_bei_Kolin.jpg"),
    "hastenbeck": art("/art/hastenbeck-rioult-960.jpg", "The Battle of Hastenbeck", "Louis-Édouard Rioult", None,
                      C + "Hastenbeck-Rioult.jpg"),
    "gross-jagersdorf": art("/art/battle-gross-egersdorf-960.jpg", "The Battle of Gross-Jägersdorf",
                            "Alexander von Kotzebue", None, C + "Battle_Gross-Egersdorf.jpg"),
    "rossbach": art("/art/schlacht-bei-rossbach-960.jpg", "The Battle of Rossbach", "unknown", "c. 1757",
                    C + "Schlacht_bei_Ro%C3%9Fbach.jpg"),
    "breslau": art("/art/breslau-22-nov-1757-960.jpg", "Breslau, 22 November 1757 (a plan of the battle)", "unknown",
                   "1839", C + "Breslau_(22_Nov._1757).jpg"),
    "leuthen": art("/art/battle-of-leuthen-2-960.jpg", "The Battle of Leuthen", "Carl Röchling", None,
                   C + "Battle_of_Leuthen_2.jpg"),
    "minorca-1756": art("/art/position-des-flottes-francaises-et-anglaises-bataille-de-minorque-1756-960.jpg",
                        "First position of the English and French fleets at two in the afternoon, 20 May 1756",
                        "unknown engraver", "c. 1756",
                        C + "Position_des_flottes_francaises_et_anglaises_bataille_de_Minorque_1756.jpg"),
}

FLEET = "https://fleet-ledger.shakosandsprues.com/wars/seven-years-war/battles/"


# ─── Lobositz, 1 October 1756 ─────────────────────────────────────────────────────────────────────────────────

def lobositz():
    prussians = force(
        "lobositz-prussian", P, "Frederick's Army", PRUSSIAN,
        "The 28,500 men Frederick brought out of Saxony to stop Browne relieving the Saxons shut up at Pirna, "
        "coming through the pass between the Lobosch and the Homolka in a thick morning mist. His cuirassiers charged "
        "twice into the Austrian centre and were shot to pieces at the Morellenbach; the battle was won by Bevern's "
        "foot, who cleared the vineyards of the Lobosch at the point of the bayonet when their cartridges ran out and "
        "stormed the burning town.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "Bevern's Brigade", "Duke of Brunswick-Bevern", 9, [
            u(P.infantry, "Infantry Regiment Manteuffel"),
            u(P.infantry, "Infantry Regiment Blanckensee"),
            u(P.infantry, "Infantry Regiment Braunschweig-Bevern"),
            u(P.infantry, "Grenadier Battalion Jung-Billerbeck"),
            u(P.infantry, "Infantry Regiment Hülsen"),
        ]),
         bde(P, "Ferdinand of Brunswick's Brigade", "Prince Ferdinand of Brunswick", 8, [
             u(P.infantry, "Infantry Regiment Alt-Anhalt"),
             u(P.infantry, "Infantry Regiment Alt-Braunschweig"),
             u(P.infantry, "Infantry Regiment Quadt"),
             u(P.infantry, "Grenadier Battalion Kleist"),
             u(P.infantry, "Grenadier Battalion Grumbkow"),
         ]),
         bde(P, "Kleist's Division", "Lieutenant-General Franz Ulrich von Kleist", 8, [
             u(P.infantry, "Infantry Regiment Kleist"),
             u(P.infantry, "Fusilier Regiment Münchow"),
             u(P.infantry, "Grenadier Battalion Puttkamer"),
             u(P.infantry, "Infantry Regiment Itzenplitz"),
             u(P.infantry, "I./Zastrow"),
         ]),
         bde(P, "Katzler's Cuirassiers", "Lieutenant-General Katzler", 8, [
             u(P.cuirassiers, "Cuirassier Regiment Markgraf Friedrich"),
             u(P.cuirassiers, "Leibregiment zu Pferde"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich"),
             u(P.cuirassiers, "Cuirassier Regiment Driesen"),
         ]),
         bde(P, "Kyau's Cuirassiers", "Lieutenant-General von Kyau", 8, [
             u(P.cuirassiers, "Gens d'Armes and Garde du Corps"),
             u(P.cuirassiers, "Cuirassier Regiment Prinz von Preußen"),
             u(P.cuirassiers, "Leib-Carabiniers"),
             u(P.cuirassiers, "Cuirassier Regiment Rochow"),
         ]),
         bde(P, "The Dragoons", "Lieutenant-General von Katte", 8, [
             u(P.dragoons, "Dragoon Regiment Oertzen"),
             u(P.dragoons, "Dragoon Regiment Truchseß"),
             *many(2, P.dragoons, "Bayreuth Dragoons"),
             u(P.hussars, "Székely Hussars"),
         ]),
         bde(P, "The Guns", "Lieutenant-Colonel Moller", 8, [
             u(P.artillery, "Moller's battery on the Homolka"),
             *many(2, P.artillery, "Heavy guns"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["The order of battle gives 26 battalions, 61 squadrons and 46 heavy guns, with 52 battalion guns: "
               "Kleist's division is its two brigades together, and the single Hülsen battalions of the two brigades "
               "one unit with Bevern.",
               PRUSSIAN_CUIRASSIERS,
               "Bevern, who took the Lobosch, is the one commander at 9 the list allows besides Frederick, who left the "
               "field at one o'clock thinking the battle lost and left Keith in command. Kleist was mortally wounded "
               "in the opening cannonade."],
        flag=PRUSSIA)
    austrians = force(
        "lobositz-austrian", A, "Browne's Army", AUSTRIAN,
        "The relief army Browne had marched up from Prague, hidden in the mist behind the Morellenbach's ponds and a "
        "sunken road, with grenzer marksmen in the walled vineyards of the Lobosch and a vanguard of grenadiers and "
        "elite horse before Lobositz. Its cuirassiers drove off both Prussian charges, but its right wing broke when "
        "the town fell, and Browne covered its retreat with his untouched centre and left.",
        general(A, "Count Browne", 8),
        [bde(A, "The Vanguard", "Major-General Hadik", 8, [
            *many(2, A.grenadiers, "Converged Grenadiers"),
            u(A.cuirassiers, "Converged Carabiniers and Horse Grenadiers"),
            u(A.hussars, "Hadik Hussars"),
            u(A.hussars, "Baranyay Hussars"),
        ]),
         bde(A, "Lacy's Detachment", "Colonel Count Lacy", 8, [
             u(A.light, "Karlstädter-Lykaner Grenzer, in the vineyards"),
             u(A.infantry, "Infantry Regiment Browne"),
             u(A.infantry, "Infantry Regiment Alt-Colloredo"),
         ]),
         bde(A, "Drašković's Grenzer", "Major-General Count Drašković", 7, [
             u(A.light, "Banal Grenzer"),
             u(A.light, "Karlstädter-Ottochaner and Lykaner Grenzer"),
         ]),
         bde(A, "The First Line", "General Count Kolowrat", 7, [
             u(A.infantry, "Infantry Regiment Nikolaus Esterházy"),
             u(A.infantry, "Infantry Regiment Kaiser"),
             u(A.infantry, "Infantry Regiment Harsch"),
             u(A.infantry, "Infantry Regiment Alt-Wolfenbüttel"),
             u(A.infantry, "Infantry Regiment Baden-Durlach"),
             u(A.infantry, "Infantry Regiment Wallis"),
             u(A.infantry, "Infantry Regiment Harrach"),
         ]),
         bde(A, "The Second Line", "Lieutenant-General Count Starhemberg", 7, [
             u(A.infantry, "Infantry Regiment Jung-Wolfenbüttel"),
             u(A.infantry, "Infantry Regiment Hildburghausen"),
             u(A.infantry, "Infantry Regiment Kolowrat"),
             u(A.infantry, "Infantry Regiment Joseph Esterházy"),
             u(A.infantry, "Infantry Regiment Kheul"),
             u(A.infantry, "Infantry Regiment Waldeck"),
         ]),
         bde(A, "Radicati's Horse", "Lieutenant-General Radicati", 7, [
             u(A.dragoons, "Erzherzog Joseph Dragoons"),
             u(A.cuirassiers, "Cordova Cuirassiers"),
             u(A.cuirassiers, "Anspach Cuirassiers"),
             u(A.cuirassiers, "Erzherzog Ferdinand Cuirassiers"),
             u(A.cuirassiers, "Stampach Cuirassiers"),
         ]),
         bde(A, "Löwenstein's Horse", "Major-General Prince Löwenstein", 7, [
             u(A.cuirassiers, "Trautmansdorf Cuirassiers"),
             u(A.cuirassiers, "Serbelloni Cuirassiers"),
             u(A.dragoons, "Liechtenstein Dragoons"),
             u(A.cuirassiers, "Bretlach Cuirassiers"),
             u(A.cuirassiers, "Carl Pálffy Cuirassiers"),
         ]),
         bde(A, "Feuerstein's Guns", "General Feuerstein", 7, [
             *many(2, A.artillery, "Heavy batteries before Lobositz"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["The order of battle gives 34 battalions, 35 grenadier companies (two units), 69 squadrons and 24 "
               "heavy guns, with 70 battalion guns.",
               "Radicati was killed in the opening cannonade; Lobkowitz, who led the cuirassiers' counter-charge, was "
               "wounded and taken. Lacy, wounded on the Lobosch, became one of Austria's great generals.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "lobositz", "Lobositz", "1 October 1756",
        "Frederick opened the war by overrunning Saxony and shutting the Saxon army up in its camp at Pirna. Browne "
        "marched from Bohemia to relieve it, and Frederick went to meet him at Lobositz on the Elbe. In the morning "
        "mist the king took the Austrians for a rearguard and sent his cuirassiers at them, to be shot up at the "
        "Morellenbach; but his infantry fought their way through the vineyards of the Lobosch and stormed Lobositz, "
        "and Browne drew off in good order. The Saxons at Pirna surrendered a fortnight later.",
        "Battle of Lobositz", "1756-10-01 - Battle of Lobositz", [prussians, austrians],
        {PRUSSIAN: "Frederick II", AUSTRIAN: "Count Browne"})


# ─── Prague, 6 May 1757 ───────────────────────────────────────────────────────────────────────────────────────

def prague():
    prussians = force(
        "prague-prussian", P, "Frederick's and Schwerin's Armies", PRUSSIAN,
        "The two Prussian armies that had invaded Bohemia by separate roads, joined on the morning of the battle east "
        "of Prague: 64,000 men who marched round the Austrian right to attack it from the flank. Schwerin's "
        "grenadiers went in across fields that turned out to be drained fishponds and were shot to pieces; Schwerin "
        "was killed carrying a regiment's colour. The battle was won when Zieten's horse routed the Austrian right "
        "wing cavalry and Prussian battalions forced the gap opening in the Austrian line.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "Schwerin's Grenadiers", "Field-Marshal Count Schwerin", 9, [
            u(P.infantry, "Grenadier Battalion Ostenreich"),
            u(P.infantry, "Grenadier Battalion Waldow"),
            u(P.infantry, "Grenadier Battalion Möllendorff"),
            u(P.infantry, "Grenadier Battalion Kahlden"),
            u(P.infantry, "Grenadier Battalion Plötz"),
            u(P.infantry, "Grenadier Battalion Burgsdorff"),
        ]),
         bde(P, "Fouqué's Brigade", "Lieutenant-General Fouqué", 8, [
             u(P.infantry, "Fusilier Regiment Kurssell"),
             u(P.infantry, "Fusilier Regiment Fouqué"),
             u(P.infantry, "Infantry Regiment Schwerin"),
         ]),
         bde(P, "Lestwitz's and Hautcharmoy's Brigades", "Lieutenant-General von Hautcharmoy", 8, [
             u(P.infantry, "Infantry Regiment Kleist"),
             u(P.infantry, "Infantry Regiment Meyerinck"),
             u(P.infantry, "Infantry Regiment Tresckow"),
             u(P.infantry, "Infantry Regiment Schultze"),
             u(P.infantry, "Infantry Regiment Hautcharmoy"),
             u(P.infantry, "Infantry Regiment Lestwitz"),
         ]),
         bde(P, "Bevern's Brigade", "Duke of Brunswick-Bevern", 8, [
             u(P.infantry, "Infantry Regiment Erbprinz von Hessen-Darmstadt"),
             u(P.infantry, "Infantry Regiment Forcade"),
             u(P.infantry, "Infantry Regiment Amstell"),
         ]),
         bde(P, "Ferdinand of Brunswick's Brigade", "Prince Ferdinand of Brunswick", 8, [
             u(P.infantry, "Infantry Regiment Winterfeldt"),
             u(P.infantry, "Infantry Regiment Markgraf Carl"),
             u(P.infantry, "Infantry Regiment Kannacher"),
             u(P.infantry, "Infantry Regiment Prinz von Preußen"),
         ]),
         bde(P, "Prince Henry's Brigade", "Prince Henry of Prussia", 8, [
             u(P.infantry, "Grenadier Battalion Wrede"),
             u(P.infantry, "Infantry Regiment Anhalt-Dessau"),
             u(P.infantry, "Grenadier Battalion Wedell"),
             u(P.infantry, "Grenadier Battalion Finck"),
             u(P.infantry, "Grenadier Battalion Kanitz"),
         ]),
         bde(P, "The Second Line", "Major-General von Kannacher", 8, [
             u(P.infantry, "Grenadier Battalion Wangenheim"),
             u(P.infantry, "Infantry Regiment Itzenplitz"),
             u(P.infantry, "Infantry Regiment Manteuffel"),
             u(P.infantry, "Fusilier Regiment Wied"),
             u(P.infantry, "Fusilier Regiment Brandes"),
             u(P.infantry, "Fusilier Regiment Jung-Braunschweig"),
         ]),
         bde(P, "The Second Line's Left", "Major-General von Kalckreuth", 8, [
             u(P.infantry, "I./Alt-Württemberg and II./Prinz Heinrich Fusiliers"),
             u(P.infantry, "Fusilier Regiment Kalckreuth"),
             u(P.infantry, "Fusilier Regiment Markgraf von Brandenburg"),
             u(P.infantry, "Fusilier Regiment Kreytzen"),
             u(P.infantry, "Grenadier Battalion Alt-Billerbeck"),
             u(P.infantry, "Grenadier Battalion Ingersleben"),
         ]),
         bde(P, "Penavaire's Horse", "Lieutenant-General von Penavaire", 8, [
             u(P.cuirassiers, "Garde du Corps"),
             u(P.cuirassiers, "Leibregiment zu Pferde"),
             u(P.cuirassiers, "Cuirassier Regiment Markgraf Friedrich"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich"),
             u(P.cuirassiers, "Cuirassier Regiment Driesen"),
             u(P.dragoons, "Dragoon Regiment Meinicke"),
         ]),
         bde(P, "Schönaich's Horse", "Lieutenant-General Prince Schönaich", 8, [
             u(P.cuirassiers, "Cuirassier Regiment Geßler"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich-Carolath"),
             u(P.cuirassiers, "Cuirassier Regiment Krockow"),
             u(P.cuirassiers, "Cuirassier Regiment Kyau"),
             u(P.dragoons, "Dragoon Regiment Blanckensee"),
             u(P.dragoons, "Dragoon Regiment Württemberg"),
             u(P.dragoons, "Dragoon Regiment Normann"),
             u(P.dragoons, "Dragoon Regiment Oertzen"),
         ]),
         bde(P, "Zieten's Reserve", "Lieutenant-General von Zieten", 8, [
             u(P.hussars, "Zieten Hussars"),
             u(P.hussars, "Werner Hussars"),
             u(P.hussars, "Wartenberg Hussars"),
             u(P.hussars, "Puttkamer Hussars"),
             u(P.dragoons, "Dragoon Regiment Stechow"),
         ]),
         bde(P, "The Guns", None, 8, [
             *many(5, P.artillery, "Heavy guns"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["The order of battle gives 66 battalions, 113 squadrons and 82 heavy guns, with 128 battalion guns. "
               "Its brigades of the first line are paired where they fought together, and the two flank guards of "
               "grenadiers are with Schwerin's and Prince Henry's.",
               "Keith's corps of some 30,000 on the far bank of the Moldau, by the Weissenberg, took no part and isn't "
               "here.",
               PRUSSIAN_CUIRASSIERS,
               "Schwerin is the one commander at 9 the list allows besides Frederick. Winterfeldt led his grenadiers "
               "and was wounded; Amstell was killed, Fouqué and Hautcharmoy wounded."],
        flag=PRUSSIA)
    austrians = force(
        "prague-austrian", A, "Prince Charles's Army", AUSTRIAN,
        "The Austrian army of 61,000 drawn up on the Zischkaberg east of Prague to wait for Daun, which had to swing "
        "its right wing round to face the Prussians coming in on its flank. Browne's counter-attack threw Schwerin's "
        "grenadiers back, until Browne fell; then Hadik's and Lucchesi's horse were beaten by Zieten, a gap opened "
        "between the turned wing and the centre, and the army was rolled up and driven into Prague.",
        general(A, "Prince Charles of Lorraine", 7),
        [bde(A, "Browne's Right", "Count Browne", 8, [
            u(A.infantry, "Infantry Regiment Kaiser"),
            u(A.infantry, "Infantry Regiment Waldeck"),
            u(A.infantry, "Infantry Regiment Browne"),
            u(A.infantry, "Infantry Regiment Kheul"),
            u(A.infantry, "Infantry Regiment Baden-Durlach"),
        ]),
         bde(A, "Königsegg's Second Line", "General Count Königsegg", 8, [
             u(A.infantry, "Infantry Regiment Harrach"),
             u(A.infantry, "Infantry Regiment Los Rios"),
             u(A.infantry, "Infantry Regiment Mercy-Argenteau"),
             u(A.infantry, "Infantry Regiment Harsch"),
             u(A.infantry, "Infantry Regiment d'Arberg"),
         ]),
         bde(A, "The Grenadiers", None, 7, [
             *many(4, A.grenadiers, "Converged Grenadiers"),
         ]),
         bde(A, "Kheul's Left", "Lieutenant-General Baron Kheul", 7, [
             u(A.infantry, "Infantry Regiment Sincère"),
             u(A.infantry, "Infantry Regiment Joseph Esterházy"),
             u(A.infantry, "I./Forgách and I./Nikolaus Esterházy"),
             u(A.infantry, "Infantry Regiment Jung-Colloredo"),
             u(A.infantry, "I./Alt-Wolfenbüttel and I./Gyulay"),
             u(A.infantry, "Infantry Regiment Marschall"),
             u(A.infantry, "Infantry Regiment Pallavicini"),
             u(A.infantry, "Infantry Regiment Jung-Wolfenbüttel"),
             u(A.infantry, "Infantry Regiment Carl Lothringen"),
         ]),
         bde(A, "Wied's Division", "Lieutenant-General Count Wied", 7, [
             u(A.infantry, "Infantry Regiment Bethlen"),
             u(A.infantry, "Infantry Regiment Mainz-Lamberg"),
             u(A.infantry, "Infantry Regiment Wied"),
             u(A.infantry, "I./Sprecher"),
             u(A.infantry, "Infantry Regiment Alt-Colloredo"),
             u(A.infantry, "Infantry Regiment Kolowrat"),
             u(A.infantry, "Infantry Regiment Wallis"),
             u(A.infantry, "Infantry Regiment Hildburghausen"),
         ]),
         bde(A, "Macquire's Reserve", "Lieutenant-General Count Macquire", 7, [
             u(A.infantry, "Infantry Regiment Königsegg"),
             u(A.infantry, "Infantry Regiment Starhemberg"),
             u(A.infantry, "Infantry Regiment Leopold Pálffy"),
             u(A.infantry, "Infantry Regiment Bayreuth"),
             u(A.infantry, "Infantry Regiment Macquire"),
         ]),
         bde(A, "The Grenzer", "Major-General Count Drašković", 7, [
             u(A.light, "Karlstädter-Lykaner Grenzer"),
             u(A.light, "Karlstädter-Szluiner Grenzer"),
             u(A.light, "Warasdiner-Creutzer and Sankt Georger Grenzer"),
         ]),
         bde(A, "Lucchesi's Horse", "General Count Lucchesi", 7, [
             u(A.dragoons, "Erzherzog Joseph Dragoons"),
             u(A.cuirassiers, "Erzherzog Leopold Cuirassiers"),
             u(A.cuirassiers, "Lucchesi Cuirassiers"),
             u(A.cuirassiers, "Trautmansdorf Cuirassiers"),
             u(A.dragoons, "Batthyányi Dragoons"),
             u(A.cuirassiers, "Stampach Cuirassiers"),
             u(A.cuirassiers, "Anhalt-Zerbst Cuirassiers"),
         ]),
         bde(A, "Esterházy's Horse", "General Prince Esterházy", 7, [
             u(A.cuirassiers, "Anspach Cuirassiers"),
             u(A.cuirassiers, "Erzherzog Ferdinand Cuirassiers"),
             u(A.dragoons, "Liechtenstein Dragoons"),
             u(A.cuirassiers, "Löwenstein Cuirassiers"),
             u(A.cuirassiers, "Bretlach Cuirassiers"),
             u(A.dragoons, "Porporati Dragoons"),
         ]),
         bde(A, "Hadik's Reserve", "Major-General Count Hadik", 8, [
             u(A.hussars, "Hadik Hussars"),
             u(A.hussars, "Baranyay Hussars"),
             u(A.hussars, "Paul Anton Esterházy Hussars"),
             u(A.dragoons, "Jung-Modena Dragoons"),
             u(A.cuirassiers, "Pálffy Cuirassiers"),
             u(A.hussars, "Dessewffy Hussars"),
             u(A.hussars, "Splényi Hussars and Karlstädter Grenz-Hussars"),
         ]),
         bde(A, "Feuerstein's Guns", "Lieutenant-General Baron Feuerstein", 7, [
             *many(4, A.artillery, "Heavy guns"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["The order of battle gives 56 regular and 5 grenzer battalions, 62 grenadier companies (four units), "
               "132 squadrons and 61 heavy guns, with 116 battalion guns. Single battalions brigaded together are "
               "one unit; Roth-Würzburg, which only some sources put in the second line, is left out.",
               "The six battalions of Prague's garrison took no part and aren't here, nor is Daun's army, a day's "
               "march away.",
               "Browne was mortally wounded leading the counter-attack on the right.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "prague", "Prague", "6 May 1757",
        "Frederick invaded Bohemia by several roads in the spring of 1757 and drove the Austrians back on Prague, "
        "where Prince Charles of Lorraine stood on the heights east of the city to wait for Daun. Frederick and "
        "Schwerin marched round his right flank at dawn and attacked across marshy meadows; Schwerin fell leading his "
        "beaten grenadiers, and Browne fell leading the Austrian counter-attack. A gap opening in the Austrian line "
        "decided it: the Austrians were driven into Prague, and Frederick laid siege to the city, the bloodiest "
        "battle of the war so far behind him.",
        "Battle of Prague (1757)", "1757-05-06 - Battle of Prague", [prussians, austrians],
        {PRUSSIAN: "Frederick II", AUSTRIAN: "Prince Charles of Lorraine"})


# ─── Kolin, 18 June 1757 ──────────────────────────────────────────────────────────────────────────────────────

def kolin():
    prussians = force(
        "kolin-prussian", P, "Frederick's Army", PRUSSIAN,
        "The 33,000 men Frederick took from the siege of Prague to stop Daun's relief army, marching across the "
        "Austrian front along the Kaiserstrasse to fall on its right flank at Krzeczhorz. Hülsen's vanguard took the "
        "village, but the battalions behind turned to attack too soon, straight up the slopes into Daun's line, and "
        "when the Saxon and Austrian horse broke the Prussian right the army lost nearly half its men.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "Manstein's Brigade", "Major-General von Manstein", 8, [
            u(P.infantry, "Grenadier Battalion Wangenheim"),
            u(P.infantry, "Grenadier Battalion Möllendorff"),
            u(P.infantry, "Grenadier Battalion Kahlden"),
            u(P.infantry, "Infantry Regiment Kalckstein"),
            u(P.infantry, "Infantry Regiment Prinz Moritz von Anhalt"),
            u(P.infantry, "Infantry Regiment Manteuffel"),
        ]),
         bde(P, "Hülsen's and Puttkamer's Brigades", "Major-General von Hülsen", 8, [
             u(P.infantry, "Grenadier Battalion Gemmingen"),
             u(P.guards, "I./Leibgarde"),
             u(P.infantry, "Fusilier Regiment Kreytzen"),
             u(P.infantry, "Infantry Regiment Schultze"),
             u(P.infantry, "Fusilier Regiment Münchow"),
         ]),
         bde(P, "Tresckow's Left", "Lieutenant-General von Tresckow", 8, [
             u(P.infantry, "Infantry Regiment Bornstedt"),
             u(P.infantry, "Infantry Regiment Anhalt-Dessau"),
             u(P.infantry, "Infantry Regiment Hülsen"),
             u(P.infantry, "Infantry Regiment Braunschweig-Bevern"),
             u(P.infantry, "Grenadier Battalion Nimschöfsky"),
             u(P.infantry, "Grenadier Battalion Waldow"),
             u(P.infantry, "Grenadier Battalion Finck"),
         ]),
         bde(P, "Ingersleben's Brigade", "Major-General von Ingersleben", 8, [
             u(P.infantry, "Fusilier Regiment Prinz Heinrich"),
             u(P.infantry, "Fusilier Regiment Wied"),
         ]),
         bde(P, "Penavaire's Horse", "Lieutenant-General von Penavaire", 8, [
             u(P.cuirassiers, "Cuirassier Regiment Schönaich, with a squadron of the Garde du Corps"),
             u(P.cuirassiers, "Cuirassier Regiment Driesen"),
             u(P.cuirassiers, "Cuirassier Regiment Kyau"),
             u(P.cuirassiers, "Cuirassier Regiment Krockow"),
             u(P.dragoons, "Dragoon Regiment Meinicke"),
             u(P.dragoons, "Dragoon Regiment Normann"),
         ]),
         bde(P, "Krosigk's Horse", "Major-General von Krosigk", 8, [
             u(P.cuirassiers, "Leib-Carabiniers"),
             u(P.cuirassiers, "Leibregiment zu Pferde"),
             u(P.cuirassiers, "Cuirassier Regiment Prinz von Preußen"),
             u(P.cuirassiers, "Cuirassier Regiment Rochow"),
             u(P.dragoons, "Dragoon Regiment Blanckensee"),
             u(P.dragoons, "Dragoon Regiment Katte"),
         ]),
         bde(P, "Zieten's Reserve", "Lieutenant-General von Zieten", 8, [
             u(P.hussars, "Zieten Hussars"),
             u(P.hussars, "Werner Hussars"),
             u(P.hussars, "Puttkamer Hussars"),
             u(P.dragoons, "Dragoon Regiment Stechow"),
             u(P.hussars, "Seydlitz and Székely Hussars"),
             u(P.hussars, "Wartenberg Hussars"),
         ]),
         bde(P, "The Guns", None, 8, [
             *many(2, P.artillery, "Heavy guns"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["The order of battle gives 32 battalions, 116 squadrons and 28 heavy guns, with 62 regimental guns. "
               "Grenadier Battalion Manteuffel, left to guard the baggage at Kaurzim, isn't here.",
               PRUSSIAN_CUIRASSIERS,
               "Manstein's premature attack, which drew the right of the army into the frontal assault, cost Frederick "
               "his plan; the Prussian list has no commanders below 8, so he isn't rated down. Krosigk was killed "
               "leading his cuirassiers."],
        flag=PRUSSIA)
    austrians = force(
        "kolin-austrian", A, "Daun's Army", AUSTRIAN,
        "Daun's relief army of 54,000, with the Saxon chevauxlegers, drawn up on the low heights south of the "
        "Kaiserstrasse with Nádasdy's hussars and grenzer screening its right. It shifted its reserves to meet the "
        "Prussian flank march, held the slopes against attack after attack, and finished the battle with a charge "
        "of the Saxon and Austrian horse that broke Frederick's right.",
        general(A, "Count Daun", 8),
        [bde(A, "Nádasdy's Light Troops", "General Count Nádasdy", 8, [
            u(A.light, "Banal Grenzer, in Krzeczhorz"),
            u(A.light, "Karlstädter-Szluiner Grenzer, in Chotzemitz"),
            u(A.light, "Warasdiner-Creutzer Grenzer"),
            u(A.grenadiers, "Converged Grenadier Battalions Soro and Fiorenza"),
        ]),
         bde(A, "Morocz's Hussars", "Major-General Morocz", 7, [
             u(A.hussars, "Festetics Hussars"),
             u(A.hussars, "Morocz Hussars"),
             u(A.hussars, "Kaiser Franz I Hussars"),
         ]),
         bde(A, "Nostitz's Saxons", "Major-General Count Nostitz", 7, [
             u(A.dragoons, "Saxon Chevauxlegers Prinz Karl"),
             u(A.dragoons, "Saxon Chevauxlegers Prinz Albrecht and Graf Brühl"),
         ]),
         bde(A, "Hadik's Hussars", "Major-General Count Hadik", 7, [
             u(A.hussars, "Banalisten, Warasdiner Grenz-Hussars and Splényi Hussars"),
             u(A.hussars, "Jazygier-Kumanier, Esterházy and Baranyay Hussars"),
             u(A.hussars, "Kálnoky Hussars"),
             u(A.hussars, "Nádasdy and Hadik Hussars"),
             u(A.cuirassiers, "Detached troopers of the line cavalry"),
         ]),
         bde(A, "Serbelloni's Horse", "General Count Serbelloni", 7, [
             u(A.dragoons, "Prinz Savoyen Dragoons"),
             u(A.dragoons, "Kolowrat-Krakowski Dragoons"),
             u(A.cuirassiers, "Kalkreuth Cuirassiers"),
             u(A.dragoons, "de Ligne Dragoons"),
             u(A.cuirassiers, "Infant von Portugal Cuirassiers"),
             u(A.cuirassiers, "Schmerzing Cuirassiers"),
         ]),
         bde(A, "Andlau's and Puebla's Divisions", "Lieutenant-General Baron Marschall", 7, [
             u(A.infantry, "Infantry Regiment Erzherzog Carl"),
             u(A.infantry, "Infantry Regiment Moltke"),
             u(A.infantry, "Infantry Regiment Puebla"),
             u(A.infantry, "I./Mercy-Argenteau"),
             u(A.infantry, "Infantry Regiment Arenberg"),
             u(A.infantry, "Infantry Regiment Türheim"),
             u(A.infantry, "Infantry Regiment Leopold Daun"),
             u(A.infantry, "Infantry Regiment Harrach"),
         ]),
         bde(A, "Starhemberg's and Sincère's Divisions", "Lieutenant-General Count Starhemberg", 7, [
             u(A.infantry, "Infantry Regiment Neipperg"),
             u(A.infantry, "Infantry Regiment Gaisruck"),
             u(A.infantry, "Infantry Regiment Haller"),
             u(A.infantry, "Infantry Regiment Deutschmeister"),
             u(A.infantry, "Infantry Regiment Baden-Baden"),
             u(A.infantry, "Infantry Regiment Botta"),
         ]),
         bde(A, "Wied's Reserve", "Lieutenant-General Count Wied", 8, [
             u(A.infantry, "I./Los Rios and I./Platz"),
             u(A.infantry, "Infantry Regiment Salm"),
             u(A.infantry, "I./Starhemberg and I./d'Arberg"),
             u(A.infantry, "I./Sachsen-Gotha and II./Mercy-Argenteau"),
             u(A.infantry, "I./de Ligne"),
         ]),
         bde(A, "Lützow's Horse", "Lieutenant-General Baron Lützow", 7, [
             u(A.cuirassiers, "O'Donell Cuirassiers"),
             u(A.cuirassiers, "Birkenfeld Cuirassiers"),
             u(A.dragoons, "Jung-Modena Dragoons"),
             u(A.dragoons, "Herzog Württemberg Dragoons"),
             u(A.cuirassiers, "Saxon Karabiniergarde"),
         ]),
         bde(A, "Stampach's Horse", "General Count Stampach", 7, [
             u(A.cuirassiers, "Serbelloni Cuirassiers"),
             u(A.dragoons, "Porporati Dragoons"),
             u(A.dragoons, "Hessen-Darmstadt Dragoons"),
             u(A.cuirassiers, "Gelhay Cuirassiers"),
             u(A.cuirassiers, "Alt-Modena Cuirassiers"),
             u(A.dragoons, "Sachsen-Gotha Dragoons"),
         ]),
         bde(A, "Beck's Flank Guard", "Colonel Beck", 7, [
             u(A.light, "Slavonisch-Gradiskaner Grenzer"),
             u(A.light, "Slavonisch-Brooder Grenzer"),
             u(A.infantry, "Detached volunteers of the line infantry"),
         ]),
         bde(A, "The Guns", None, 7, [
             *many(4, A.artillery, "Heavy guns"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["The order of battle gives 46 line and 9 grenzer battalions, 43 grenadier companies, 158 squadrons and "
               "60 heavy guns in three batteries. Many of the reserve's battalions stood alone and are paired; the "
               "hussars' small detachments are massed.",
               "The Saxon chevauxlegers and Karabiniergarde, refugees of the army that surrendered at Pirna, are "
               "Dragoons and Cuirassiers of the Austrian list.",
               "Lützow was killed; Daun was wounded.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "kolin", "Kolin", "18 June 1757",
        "While Frederick besieged Prague, Daun gathered a relief army, and Frederick marched to meet him with what he "
        "could spare. He found Daun on the heights above the Kaiserstrasse near Kolin and set his army marching "
        "across its front to turn the Austrian right; but his battalions turned to attack too soon, against the "
        "whole Austrian line, and were beaten one after another. It was Frederick's first defeat: he raised the "
        "siege of Prague and left Bohemia.",
        "Battle of Kolín", "1757-06-18 - Battle of Kolin", [prussians, austrians],
        {PRUSSIAN: "Frederick II", AUSTRIAN: "Count Daun"})


# ─── Hastenbeck, 26 July 1757 ─────────────────────────────────────────────────────────────────────────────────

ALLIED_TROOPS = ("The book has Allied Infantry and Dragoons stand for the Hanoverians, Hessians and Brunswickers "
                 "(p. 25): their grenadier battalions take the Grenadiers upgrade, the Hanoverian Jäger are British "
                 "Light Infantry, and Allied Dragoons stand for all their horse, which the list has no other template "
                 "for. There were no British troops: the list's shares of British units can't be met.")
ALLIED_SCALE = ("One unit to about two battalions (most German regiments had one), or to four to six squadrons. "
                "About one unit of guns to each of the army's batteries.")
FRENCH_TROOPS = ("The Swiss, German, Palatine and Swedish regiments are Foreign Infantry, as are the Austrian "
                 "battalions with the army. The volunteer companies are French Light Infantry, the Carabiniers "
                 "Gendarmerie, the other horse French Line Cavalry.")
FRENCH_SCALE = ("One unit to two battalions, or to about six squadrons (French regiments of horse had two). About "
                "one unit of guns to fifteen heavy pieces.")


def hastenbeck():
    allied = force(
        "hastenbeck-allied", B, "The Army of Observation", ALLIED,
        "Cumberland's army of Hanoverians, Hessians and Brunswickers, raised to defend George II's electorate, "
        "drawn up behind the Hamelner Bach between the Weser and the wooded Obensburg, with its grenadiers holding "
        "batteries forward of the line. Its left held, and the Hereditary Prince of Brunswick retook the batteries; "
        "but when Chevert's columns came over the wooded heights on its flank, Cumberland ordered the retreat.",
        general(B, "Prince William, Duke of Cumberland", 7),
        [bde(B, "Zastrow's Right", "Lieutenant-General von Zastrow", 8, [
            u(B.allied, "Druchtleben and Knesebeck"),
            u(B.allied, "Scheither and the Bückeburg Battalion"),
            u(B.allied, "Sachsen-Gotha and Stolzenberg"),
            u(B.allied, "Post"),
            u(B.allied, "Jung-Zastrow and Diepenbroick"),
            u(B.artillery, "Hanoverian batteries on the right"),
        ]),
         bde(B, "The Hanoverian Horse", "Major-General von Dachenhausen", 8, [
             u(B.allied_dragoons, "Busche and Breidenbach Dragoons"),
             u(B.allied_dragoons, "Leibgarde, Grenadiers zu Pferde and Dachenhausen Dragoons"),
             u(B.allied_dragoons, "Hammerstein and Schollen"),
             u(B.allied_dragoons, "Reden and Gilten"),
         ]),
         bde(B, "Wutginau's Hessians", "Lieutenant-General von Wutginau", 8, [
             u(B.allied, "Hessian Leib-Regiment and Prinz Karl"),
             u(B.allied, "Prinz von Anhalt and Fürstenberg"),
             u(B.allied, "Kanitz and Hanau"),
             u(B.allied, "Haudring and Prinz Ysenburg"),
             u(B.allied, "Mansbach and Erbprinz"),
             u(B.allied, "Hessian Grenadier-Regiment", GRENADIERS),
             u(B.artillery, "The battery north of Hastenbeck"),
         ]),
         bde(B, "The Hessian Horse", "Major-General von Einsiedel", 8, [
             u(B.allied_dragoons, "Hessian Leib-Regiment, Miltitz and Ysenburg"),
             u(B.allied_dragoons, "Prinz Wilhelm and the Leib-Dragoner"),
         ]),
         bde(B, "Imhoff's Brunswickers", "Lieutenant-General von Imhoff", 8, [
             u(B.allied, "Brunswick Behr"),
             u(B.allied, "Brunswick Leib-Regiment"),
             u(B.allied, "Brunswick Imhoff"),
             u(B.allied, "Brunswick Zastrow"),
             u(B.allied, "Hanoverian Brunck and Block"),
         ]),
         bde(B, "Kielmansegg's Hanoverians", "Major-General von Kielmansegg", 8, [
             u(B.allied, "Kielmansegg and Oberg"),
             u(B.allied, "Hanoverian Garde"),
             u(B.allied, "Wangenheim and Hodenberg"),
         ]),
         bde(B, "The Grenadiers by the Batteries", "Major-General von Hardenberg", 8, [
             u(B.allied, "Hanoverian Grenadiers", GRENADIERS),
             u(B.allied, "Hessian and Brunswick Grenadiers", GRENADIERS),
             u(B.allied, "Schulenburg's Brunswick, Hessian and Hanoverian Grenadiers", GRENADIERS),
             u(B.artillery, "The battery east of Hastenbeck"),
             u(B.artillery, "The battery below the Obensburg"),
             u("lkb-light-infantry", "Freytag's Jäger on the Obensburg"),
         ])],
        ALLIED_TROOPS,
        notes=["The order of battle gives 48 battalions, 45 squadrons, five companies of Jäger and 42 heavy guns and "
               "howitzers in four batteries; about a third of the army was out on detachment, at Afferde, on the "
               "Schecken, along the Weser and in Hameln, and isn't here.",
               "The British list needs one commander at 7: Cumberland, who retreated with the battle half won and "
               "signed away his army at Klosterzeven."],
        scale=ALLIED_SCALE)
    french = force(
        "hastenbeck-french", F, "D'Estrées's Army", FRENCH,
        "The French army of 60,000 that had crossed the Weser to invade Hanover: d'Estrées pinned Cumberland's "
        "front with his centre and left while Chevert led four brigades and the light troops on a long march "
        "through the woods to come down on the allied left from the Obensburg. A counter-attack retook the "
        "batteries and threw d'Estrées into doubt, but by then Cumberland was already marching away.",
        general(F, "Duc d'Estrées", 8),
        [bde(F, "Chevert's Flank March", "Lieutenant-General de Chevert", 8, [
            u(F.light, "Volontaires du Hainaut and de Flandre"),
            u(F.infantry, "Converged grenadiers"),
            *many(2, F.infantry, "Picardie brigade"),
            *many(2, F.infantry, "Navarre brigade"),
            *many(2, F.infantry, "La Marine brigade"),
            u(F.infantry, "Eu"),
            u(F.infantry, "Enghien"),
        ]),
         bde(F, "D'Armentières's Right", "Marquis d'Armentières", 7, [
             u(F.foreign, "The Austrian battalions: de Ligne and Sachsen-Gotha"),
             *many(2, F.infantry, "Belzunce brigade"),
             u(F.infantry, "La Couronne"),
             u(F.infantry, "Conty"),
             u(F.foreign, "Alsace"),
             u(F.foreign, "Alsace and Saint-Germain"),
             u(F.dragoons, "Colonel Général and Mestre de Camp Général Dragoons, dismounted"),
             u(F.dragoons, "Orléans Dragoons, dismounted"),
         ]),
         bde(F, "Contades's Centre", "Marquis de Contades", 8, [
             *many(2, F.infantry, "Mailly brigade"),
             u(F.infantry, "Lyonnais and La Roche Aymon"),
             u(F.infantry, "Vaubécourt and Condé"),
             u(F.infantry, "Orléans and Chartres"),
         ]),
         bde(F, "The Reserve", "M. d'Anlézy", 7, [
             *many(2, F.infantry, "Champagne brigade"),
             u(F.foreign, "Reding (Swiss)"),
             u(F.foreign, "Salis de Mayenfeld (Swiss)"),
         ]),
         bde(F, "Broglie's Left", "Duc de Broglie", 8, [
             *many(2, F.infantry, "Du Roi brigade"),
             u(F.infantry, "Grenadiers Royaux de Solar"),
             *many(2, F.infantry, "Grenadiers de France"),
         ]),
         bde(F, "Souvré's Germans", "M. de Souvré", 7, [
             u(F.foreign, "Palatine Osten"),
             u(F.foreign, "Palatine Prinz Karl von Zweibrücken"),
             u(F.foreign, "Palatine Preysing"),
             u(F.foreign, "Palatine Baaden"),
             u(F.foreign, "Palatine Prinz Birkenfeld"),
             u(F.infantry, "Poitou"),
             u(F.infantry, "Provence"),
             u(F.foreign, "Royal Suédois"),
             u(F.foreign, "Royal Bavière"),
         ]),
         bde(F, "Orléans's Horse", "Duc d'Orléans", 7, [
             u(F.horse, "Colonel Général and Clermont-Tonnerre"),
             u(F.horse, "Dauphin, Moustiers and Talleyrand"),
             u(F.horse, "Cuirassiers du Roy, with two more regiments", "cuirassiers-du-roi-line-cavalry"),
             u(F.horse, "Commissaire Général, Bellefonds and Aquitaine"),
             u(F.horse, "Bourgogne and Bourbon-Busset"),
             u(F.horse, "Royal Roussillon, Saluces and Fumel"),
         ]),
         bde(F, "Brissac's Horse", "Duc de Brissac", 7, [
             u(F.horse, "Royal Cravate, Noailles and Charost"),
             u(F.horse, "Mestre de Camp Général, with two more regiments"),
             u(F.horse, "Royal-Pologne, Harcourt and Henrichemont"),
             u(F.horse, "Du Roy, Rochefoucauld-Langeac and Condé"),
         ]),
         bde(F, "Poyanne's Reserve", "Marquis de Poyanne", 7, [
             u(F.gendarmerie, "Royal-Carabiniers"),
             u(F.hussars, "Bercheny Hussars"),
             u(F.hussars, "Polleresky Hussars"),
         ]),
         bde(F, "Vallière's Guns", "M. de Vallière", 7, [
             *many(5, F.artillery, "Heavy guns"),
         ])],
        FRENCH_TROOPS,
        notes=["The order of battle gives 84 battalions, 83 squadrons and 68 heavy guns and eight howitzers, with 84 "
               "battalion guns. Two of the cavalry brigades' regiments aren't known, and its generals are partly "
               "guessed.",
               "Chevert, whose flank march won the battle, is rated 8 with Broglie and Contades; the French list needs "
               "two commanders at 7."],
        scale=FRENCH_SCALE)
    return battle(
        "hastenbeck", "Hastenbeck", "26 July 1757",
        "France's army for Germany crossed the Weser to conquer Hanover, and the Duke of Cumberland stood to defend "
        "it with an army of Germans in British pay near Hameln. D'Estrées held his front while Chevert marched "
        "through the woods to turn his left from the Obensburg. The allied counter-attack recovered the lost "
        "batteries and might have won the day, but Cumberland had already ordered the retreat; it ended at "
        "Klosterzeven, where he agreed to disband his army and leave Hanover to the French.",
        "Battle of Hastenbeck", "1757-07-26 - Battle of Hastenbeck", [allied, french],
        {ALLIED: "Prince William, Duke of Cumberland", FRENCH: "Duc d'Estrées"})


# ─── Gross-Jägersdorf, 30 August 1757 ─────────────────────────────────────────────────────────────────────────

RUSSIAN_TROOPS = ("Each Russian regiment of three battalions, with its two grenadier companies, is one unit. Horse "
                  "grenadiers are Dragoons, the hussars, Cossacks and Kalmyks Cossacks/Hussars. Shuvalov's secret "
                  "howitzers and the unicorns are with the guns.")
RUSSIAN_RATINGS = ("The Russian list needs one commander at 7 and one at 6, and allows no more than two at 8: "
                   "Rumyantsev, whose regiments came through the wood to decide the battle, and Lieven of the "
                   "vanguard.")


def gross_jagersdorf():
    prussians = force(
        "gross-jagersdorf-prussian", P, "Lehwaldt's Army", PRUSSIAN,
        "The 24,700 men left to defend East Prussia, a third of them in garrison regiments, who attacked a Russian army "
        "twice their size in the early-morning fog as it was coming out of the Norkitten wood. The Prussian right "
        "drove deep into the Russian vanguard, until Rumyantsev's regiments came through the wood "
        "on its flank; Lehwaldt drew off with his army intact.",
        general(P, "Hans von Lehwaldt", 8),
        [bde(P, "Holstein's Horse", "Duke of Holstein-Gottorp", 8, [
            u(P.dragoons, "Dragoon Regiment Holstein-Gottorp"),
            u(P.dragoons, "II./Schorlemmer Dragoons"),
            u(P.hussars, "Ruesch \"Black\" Hussars"),
        ]),
         bde(P, "Kanitz's Brigade", "Lieutenant-General von Kanitz", 8, [
             u(P.infantry, "Grenadier Battalion Gohr"),
             u(P.infantry, "Infantry Regiment Lehwaldt"),
             u(P.infantry, "Infantry Regiment Kalnein"),
             u(P.infantry, "Infantry Regiment Kanitz"),
             u(P.infantry, "Grenadier Battalion Lossau"),
         ]),
         bde(P, "Dohna's Brigade", "Lieutenant-General Count Dohna", 8, [
             u(P.infantry, "Infantry Regiment Below"),
             u(P.infantry, "Infantry Regiment Dohna"),
             u(P.infantry, "Grenadier Battalion Polentz"),
             u(P.infantry, "Grenadier Battalion Manstein"),
         ]),
         bde(P, "Kalnein's Garrison Regiments", "Lieutenant-General von Kalnein", 8, [
             *many(2, P.garrison, "Garrison Regiment Sydow"),
             *many(2, P.garrison, "Garrison Regiment Manteuffel"),
         ]),
         bde(P, "Schorlemmer's Horse", "Lieutenant-General von Schorlemmer", 8, [
             u(P.dragoons, "Dragoon Regiment Alt-Platen"),
             u(P.dragoons, "Dragoon Regiment Plettenberg"),
             u(P.dragoons, "I./Schorlemmer Dragoons"),
             u(P.dragoons, "Dragoon Regiment Finckenstein"),
             u(P.hussars, "Malachowski \"Yellow\" Hussars"),
         ]),
         bde(P, "The Guns", None, 8, [
             *many(2, P.artillery, "Heavy guns"),
         ])],
        "The grenadier battalions are Prussian Infantry: the list has no grenadiers. The garrison regiments, of four "
        "battalions each, are Prussian Garrison Infantry, two units to a regiment.",
        notes=["The order of battle gives 22 battalions, 50 squadrons and 20 heavy guns, with 35 battalion guns."],
        flag=PRUSSIA)
    russians = force(
        "gross-jagersdorf-russian", R, "Apraksin's Army", RUSSIAN,
        "The Russian army of 55,000 that had invaded East Prussia, caught in the fog filing out of the Norkitten wood "
        "and across the Pregel with its baggage. Its vanguard, still forming, was badly mauled and Lopukhin mortally "
        "wounded at the head of his division; but the infantry stood, the guns tore the Prussian lines, and Rumyantsev's "
        "reserve brigade came through the wood to turn the battle.",
        general(R, "Count Apraksin", 7),
        [bde(R, "Lieven's Vanguard", "Lieutenant-General Wilhelm von Lieven", 8, [
            u(R.infantry, "Pskovskiy"),
            u(R.infantry, "Arkhangelogorodskiy"),
            u(R.infantry, "Belozerskiy"),
            u(R.infantry, "Butyrskiy"),
            u(R.infantry, "Apsheronskiy"),
            *many(2, R.artillery, "The vanguard's guns and Shuvalov howitzers"),
        ]),
         bde(R, "Sibilsky's Horse", "General Sibilsky", 6, [
             u(R.dragoons, "Tobolskiy and Tverskiy Dragoons"),
             u(R.cuirassiers, "Kazanskiy, Kievskiy and Novotroitskiy Cuirassiers"),
             u(R.dragoons, "Kargopolskiy and Narvskiy Horse Grenadiers"),
             u(R.dragoons, "Ryazanskiy Horse Grenadiers"),
             u(R.cossacks, "Gruzinskiy, Moldavskiy and Novoserbskiy Hussars"),
         ]),
         bde(R, "The Cossacks", "Brigadier Krasnoshchekov", 7, [
             u(R.cossacks, "Don Cossacks of the Old Command"),
             u(R.cossacks, "Don Cossacks of the New Command"),
             u(R.cossacks, "Slobodian and Ukrainian Cossacks"),
             u(R.cossacks, "Kalmyks of the Volga"),
         ]),
         bde(R, "Lopukhin's Division", "General-in-Chief Lopukhin", 7, [
             u(R.infantry, "Rostovskiy"),
             u(R.infantry, "2nd Moskovskiy"),
             u(R.infantry, "Vyborgskiy"),
             u(R.infantry, "Shlisselburgskiy"),
             u(R.infantry, "Kazanskiy"),
             u(R.infantry, "Sankt-Peterburgskiy"),
             u(R.infantry, "Combined Grenadier Regiment"),
             u(R.infantry, "Narvskiy"),
             u(R.infantry, "Kievskiy"),
         ]),
         bde(R, "Browne's Division", "General-in-Chief Browne", 7, [
             u(R.infantry, "Vologodskiy"),
             u(R.infantry, "Suzdalskiy"),
             u(R.infantry, "Uglitskiy"),
             u(R.infantry, "Azovskiy"),
             u(R.infantry, "Sibirskiy"),
             u(R.infantry, "Nevskiy"),
             u(R.infantry, "Ladozhskiy"),
             u(R.infantry, "3rd Grenadier Regiment"),
         ]),
         bde(R, "Fermor's Division", "General-in-Chief Fermor", 7, [
             u(R.infantry, "Combined Grenadier Regiment"),
             u(R.infantry, "Chernigovskiy"),
             u(R.infantry, "Muromskiy"),
             u(R.infantry, "Viatskiy"),
             u(R.infantry, "1st Grenadier Regiment"),
             u(R.infantry, "Nizhegorodskiy"),
         ]),
         bde(R, "Rumyantsev's Brigade", "Major-General Rumyantsev", 8, [
             u(R.infantry, "Troitskiy"),
             u(R.infantry, "Voronezhskiy"),
             u(R.infantry, "Novgorodskiy"),
         ]),
         bde(R, "The Rearguard Horse", None, 7, [
             u(R.cossacks, "Chuguevskiy Cossacks"),
             u(R.cossacks, "Serbskiy and Vengerskiy Hussars"),
             u(R.dragoons, "Nizhegorodskiy Dragoons, Rizhskiy Horse Grenadiers and a squadron of Cuirassiers"),
         ]),
         bde(R, "Tolstoy's Guns", "Lieutenant-General Tolstoy", 7, [
             *many(4, R.artillery, "Field guns from Riga"),
         ])],
        RUSSIAN_TROOPS,
        notes=["The order of battle gives 89 battalions and 40 grenadier companies, 41 squadrons, some 7,000 "
               "Cossacks and Kalmyks, and 109 field guns, howitzers and unicorns, with 154 battalion guns. The 2nd "
               "Grenadiers, guarding headquarters, aren't here.",
               "The Cossacks are far more than the list's tenth of the army.",
               RUSSIAN_RATINGS,
               "The ratings are ours: Sibilsky of the vanguard's horse is the list's commander at 6, and Apraksin, "
               "who won and then marched back to Russia, is 7 with the division commanders."],
        flag=RUSSIA)
    return battle(
        "gross-jagersdorf", "Gross-Jägersdorf", "30 August 1757",
        "Russia's first blow of the war fell on East Prussia, which Lehwaldt was left to defend with 25,000 men "
        "against Apraksin's 55,000. He attacked in the fog as the Russians came out of the Norkitten wood, and his "
        "right drove deep into their vanguard; but the Russian infantry stood and fought, and Rumyantsev's reserve "
        "came through the wood onto his flank. Lehwaldt withdrew in good order, and Apraksin, rather than follow up "
        "his victory, marched back to Russia.",
        "Battle of Gross-Jägersdorf", "1757-08-30 - Battle of Gross-Jägersdorf", [prussians, russians],
        {PRUSSIAN: "Hans von Lehwaldt", RUSSIAN: "Count Apraksin"})


# ─── Rossbach, 5 November 1757 ────────────────────────────────────────────────────────────────────────────────

def rossbach():
    prussians = force(
        "rossbach-prussian", P, "Frederick's Army", PRUSSIAN,
        "The 22,000 men with whom Frederick had marched west to deal with the French and the Empire's army, camped "
        "below the Janus Hill at Bedra. When the allies marched round his left to cut him off, he broke camp, hid "
        "his army behind the hill, and Seydlitz's cuirassiers came over it into the heads of their columns; seven "
        "Prussian battalions, firing a few volleys, finished it in an hour and a half.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "Seydlitz's Horse", "Major-General von Seydlitz", 9, [
            u(P.dragoons, "Dragoon Regiment Meinicke"),
            u(P.dragoons, "Dragoon Regiment Czettritz"),
            u(P.cuirassiers, "Leibregiment zu Pferde"),
            u(P.cuirassiers, "Garde du Corps"),
            u(P.cuirassiers, "Gens d'Armes"),
            u(P.cuirassiers, "Cuirassier Regiment Rochow"),
            u(P.cuirassiers, "Cuirassier Regiment Driesen"),
            u(P.hussars, "Székely Hussars"),
        ]),
         bde(P, "Ferdinand of Brunswick's Right", "Prince Ferdinand of Brunswick", 8, [
             u(P.infantry, "Grenadier Battalion Wedell"),
             u(P.infantry, "Grenadier Battalion Kremzow"),
             u(P.infantry, "Grenadier Battalion Ramin"),
             u(P.infantry, "Infantry Regiment Markgraf Karl"),
             u(P.infantry, "Infantry Regiment Meyerinck"),
             u(P.guards, "II. and III./Garde"),
             u(P.guards, "Grenadier Garde Battalion Retzow"),
         ]),
         bde(P, "Forcade's Second Line", "Lieutenant-General von Forcade", 8, [
             u(P.infantry, "Infantry Regiment Winterfeldt"),
             u(P.infantry, "Infantry Regiment Goltz"),
             u(P.infantry, "I./Hülsen and Grenadier Battalion Finck"),
         ]),
         bde(P, "Prince Henry's Left", "Prince Henry of Prussia", 8, [
             u(P.infantry, "Infantry Regiment Itzenplitz"),
             u(P.infantry, "Infantry Regiment Forcade"),
             u(P.infantry, "Infantry Regiment Kleist"),
             u(P.infantry, "Infantry Regiment Alt-Braunschweig"),
             u(P.infantry, "Grenadier Battalion Jung-Billerbeck"),
             u(P.infantry, "Grenadier Battalion Lubath"),
         ]),
         bde(P, "Moller's Battery", "Lieutenant-Colonel Moller", 8, [
             *many(2, P.artillery, "Moller's battery on the Janus Hill"),
         ])],
        PRUSSIAN_TROOPS,
        notes=["The order of battle gives 27 battalions, 45 squadrons and 22 heavy guns in Moller's battery, with 56 "
               "battalion guns. Mayr's free battalion and seven squadrons of hussars, watching the French between "
               "Schortau and Leiha, aren't here.",
               PRUSSIAN_CUIRASSIERS,
               "Seydlitz, a major-general of 36 put over the heads of his seniors to command the horse, is the one "
               "commander at 9 the list allows besides Frederick."],
        flag=PRUSSIA)
    french = force(
        "rossbach-french", F, "Soubise's French", FRANCO_IMPERIAL,
        "The French corps of 30,000 sent to join the Empire's army, marching in three columns round the Prussian "
        "left in the belief that Frederick was retreating. Seydlitz's horse fell on its leading cavalry before it "
        "could form; its infantry, still in column, took the Prussian volleys and broke, and only Saint-Germain's "
        "detachment on the Schortau heights kept its order.",
        general(F, "Prince of Soubise", 7),
        [bde(F, "Poulpry's Horse", "Marquis de Poulpry", 7, [
            u(F.horse, "Penthièvre, Saluces and Bussy-Lameth"),
            u(F.dragoons, "Apchon Dragoons"),
        ]),
         bde(F, "Montboisier's Foot", "Comte de Montboisier", 7, [
             *many(2, F.infantry, "Piémont brigade"),
             u(F.infantry, "La Viefville Saint-Chamond"),
             u(F.infantry, "Cossé Brissac"),
             u(F.foreign, "Royal Deux-Ponts"),
             u(F.infantry, "I./Royal Roussillon"),
             u(F.foreign, "Reding (Swiss)"),
             u(F.foreign, "Planta (Swiss)"),
         ]),
         bde(F, "Lorges's Foot", "Comte de Lorges", 7, [
             *many(2, F.infantry, "Mailly brigade"),
             u(F.foreign, "La Marck"),
             u(F.foreign, "Royal-Pologne and Saint-Germain"),
             u(F.foreign, "Castellas (Swiss)"),
             u(F.foreign, "Salis de Mayenfeld (Swiss)"),
             u(F.foreign, "Wittmer (Swiss)"),
             u(F.foreign, "Diesbach (Swiss)"),
         ]),
         bde(F, "Broglie's Reserve", "Duc de Broglie", 8, [
             u(F.infantry, "Poitou"),
             u(F.infantry, "Provence"),
             u(F.infantry, "Rohan-Montbazon"),
             u(F.infantry, "Beauvoisis"),
         ]),
         bde(F, "Mailly's Horse", "Comte de Mailly", 7, [
             u(F.horse, "La Reine, Bourbon-Busset and Fitz-James"),
             u(F.horse, "Beauvilliers, the Volontaires Liégeois and Bourbon"),
             u(F.horse, "Lusignan and Descars"),
         ]),
         bde(F, "Saint-Germain's Corps", "Comte de Saint-Germain", 8, [
             u(F.horse, "Condé, Bezons and Lastic de Saint-Jal"),
             u(F.infantry, "Condé"),
             u(F.infantry, "Touraine"),
             *many(2, F.infantry, "La Marine brigade"),
             u(F.horse, "Grammont, Montcalm and Poly Saint-Thiébault"),
         ]),
         bde(F, "The Guns", None, 7, [
             *many(2, F.artillery, "Aumale's battalion of the Corps Royal"),
         ])],
        FRENCH_TROOPS,
        notes=["The order of battle gives 48 French battalions, 40 squadrons and 33 guns. The hussars scouting ahead "
               "of the columns aren't here.",
               "The Swiss and German regiments are far more than the list's fifth of the army."],
        scale=FRENCH_SCALE, flag=FRANCE)
    imperials = force(
        "rossbach-imperial", A, "Hildburghausen's Reichsarmee", FRANCO_IMPERIAL,
        "The army of the Holy Roman Empire, raised from the contingents of its circles, with two Austrian cuirassier "
        "regiments and Loudon's grenzer: its horse rode with the French at the head of the march and were swept away "
        "with them, and its infantry, many of them Protestants with little stomach for fighting Frederick, mostly "
        "ran without firing.",
        general(A, "Prince of Hildburghausen", 7),
        [bde(A, "The Austrian and Imperial Horse", "Lieutenant-General Baron Bretlach", 8, [
            u(A.cuirassiers, "Bretlach Cuirassiers"),
            u(A.cuirassiers, "Trautmansdorf Cuirassiers"),
            u(A.cuirassiers, "Hatzfeld Carabiniers and Hohenzollern Cuirassiers"),
            u(A.cuirassiers, "Brandenburg-Bayreuth Cuirassiers"),
            u(A.dragoons, "Württemberg and Brandenburg-Ansbach Dragoons"),
        ]),
         bde(A, "The Imperial Infantry", "Prince of Hessen-Darmstadt", 7, [
             u(A.infantry, "Blau Würzburg and Hessen-Darmstadt", REICH_UNTESTED),
             u(A.infantry, "Varell", REICH_UNTESTED),
             u(A.infantry, "Kurtrier", REICH_UNTESTED),
             u(A.infantry, "Cronegk", REICH_UNTESTED),
             u(A.infantry, "Ferntheil", REICH_UNTESTED),
             u(A.artillery, "Imperial guns"),
         ]),
         bde(A, "Loudon's Corps", "Colonel Loudon", 8, [
             u(A.light, "Grenzer"),
             u(A.hussars, "Hussars, probably Splényi's"),
         ])],
        "The Empire's regiments are Austrian Regular Infantry with the list's Reichsarmee upgrade, Untested; its "
        "horse Cuirassiers and Dragoons as they were. Loudon's grenzer are Austrian Light Infantry.",
        notes=["The order of battle gives 14 Imperial battalions and 42 squadrons, with 12 guns. Many more of the "
               "Empire's regiments and its grenadier companies were out on detachment, at Freyburg, Kösen and "
               "elsewhere, and aren't here.",
               "Bretlach and Loudon, a colonel who would soon be one of Austria's best generals, are the Austrian "
               "commanders rated 8."],
        flag=REICH)
    return battle(
        "rossbach", "Rossbach", "5 November 1757",
        "With the Austrians invading Silesia and the Swedes in Pomerania, Frederick turned west against "
        "the French and the Empire's army advancing into Saxony. They outnumbered him two to one and set out to "
        "march round his left; he hid his army behind the Janus Hill and struck their columns on the march, "
        "Seydlitz's cavalry first, then seven battalions of foot. In an hour and a half the allied army was routed "
        "for some 550 Prussian casualties, and the French never fought Frederick again.",
        "Battle of Rossbach", "1757-11-05 - Battle of Rossbach", [prussians, french, imperials],
        {PRUSSIAN: "Frederick II", FRANCO_IMPERIAL: "Prince of Hildburghausen"})


# ─── Breslau, 22 November 1757 ────────────────────────────────────────────────────────────────────────────────

FREE_BATTALIONS = ("The free battalions, raised from deserters and foreigners and not trusted in line, are Prussian "
                   "Garrison Infantry; the foot Jäger Prussian Jaegers.")
GERMAN_AUXILIARIES = ("The Bavarian and Württemberg auxiliaries are Austrian Regular Infantry (their grenadier "
                      "battalions Grenadiers), and the Saxon chevauxlegers Dragoons: the book has no lists of their "
                      "own.")


def breslau():
    prussians = force(
        "breslau-prussian", P, "Bevern's Army", PRUSSIAN,
        "The army of 28,000 Frederick had left to hold Silesia, entrenched behind the Lohe west of Breslau with the "
        "Oder at its back. Attacked along its whole front, it beat off Nádasdy on its left, where Zieten commanded, "
        "but its centre was broken at Kleinburg and Gräbschen; that night it marched back through the city and over "
        "the Oder, and Bevern, riding out to reconnoitre, was taken by Croats.",
        general(P, "Duke of Brunswick-Bevern", 8),
        [bde(P, "Brandes's Right", "Lieutenant-General von Brandes", 8, [
            u(P.infantry, "Grenadier Battalion Manteuffel"),
            u(P.garrison, "Free Battalion Kalben"),
            u(P.infantry, "Grenadier Battalion Burgsdorf"),
            u(P.infantry, "Grenadier Battalion Kleist"),
            u(P.infantry, "Grenadier Battalion Hacke"),
            u(P.infantry, "Fusilier Regiment Brandes"),
            u(P.infantry, "I./Kalckreuth Fusiliers"),
        ]),
         bde(P, "Rohr's Flank Guard", "Major-General von Rohr", 8, [
             u(P.jaegers, "Jäger zu Fuss"),
             u(P.infantry, "Grenadier Battalion Unruh"),
             u(P.infantry, "Grenadier Battalion Östenreich"),
             u(P.infantry, "Grenadier Battalion Plötz"),
         ]),
         bde(P, "Lestwitz's Division", "Lieutenant-General von Lestwitz", 8, [
             u(P.infantry, "Infantry Regiment Kannacher"),
             u(P.infantry, "Infantry Regiment Bornstedt"),
             u(P.infantry, "Infantry Regiment Kalckstein"),
             u(P.infantry, "Infantry Regiment Geist"),
             u(P.infantry, "Infantry Regiment Asseburg"),
         ]),
         bde(P, "Schultze's Division", "Lieutenant-General von Schultze", 8, [
             u(P.infantry, "Infantry Regiment Prinz Ferdinand von Preußen"),
             u(P.infantry, "Infantry Regiment Prinz von Preußen"),
             u(P.infantry, "Infantry Regiment Lestwitz"),
             u(P.infantry, "Infantry Regiment Pannwitz"),
             u(P.infantry, "Infantry Regiment Schultze"),
         ]),
         bde(P, "Kyau's and Penavaire's Cuirassiers", "Lieutenant-General Baron von Kyau", 8, [
             u(P.cuirassiers, "Leib-Carabiniers"),
             u(P.cuirassiers, "Cuirassier Regiment Prinz von Preußen"),
             u(P.cuirassiers, "Cuirassier Regiment Kyau"),
             u(P.cuirassiers, "Cuirassier Regiment Krockow"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich-Carolath"),
         ]),
         bde(P, "Zieten's Foot", "Prince Franz of Brunswick", 8, [
             u(P.infantry, "Grenadier Battalion Schenkendorff"),
             u(P.infantry, "Grenadier Battalion Kahlden"),
             u(P.infantry, "I./Münchow Fusiliers"),
             u(P.infantry, "Fusilier Regiment Prinz Heinrich"),
             u(P.infantry, "I./Alt-Württemberg and I./Jung-Braunschweig Fusiliers"),
             u(P.garrison, "Free Battalion Angelelli"),
         ]),
         bde(P, "Zieten's Horse", "Lieutenant-General von Zieten", 9, [
             u(P.cuirassiers, "Cuirassier Regiment Markgraf Friedrich"),
             u(P.cuirassiers, "Cuirassier Regiment Geßler"),
             u(P.hussars, "Zieten Hussars"),
             *many(2, P.dragoons, "Bayreuth Dragoons"),
             u(P.dragoons, "Dragoon Regiment Stechow"),
         ]),
         bde(P, "Württemberg's Dragoons", "Major-General Prince of Württemberg", 8, [
             u(P.dragoons, "Dragoon Regiment Herzog von Württemberg"),
             u(P.dragoons, "Dragoon Regiment Krockow"),
             u(P.dragoons, "Dragoon Regiment Normann"),
             u(P.hussars, "Werner Hussars"),
         ]),
         bde(P, "The Guns", None, 8, [
             *many(2, P.artillery, "Heavy guns in the redoubts"),
         ])],
        f"{PRUSSIAN_TROOPS} {FREE_BATTALIONS}",
        notes=["The order of battle gives 40½ battalions and 102 squadrons, but not the guns: the two units here are "
               "ours. Krockow's detachment on the far bank of the Oder isn't here.",
               PRUSSIAN_CUIRASSIERS,
               "Zieten, who held the left against Nádasdy, is the one commander at 9 the list allows. Kleist was "
               "killed, Schultze and Penavaire mortally wounded."],
        flag=PRUSSIA)
    austrians = force(
        "breslau-austrian", A, "Prince Charles's Army", AUSTRIAN,
        "The main Austrian army, back in Silesia after Frederick's march west and the fall of Schweidnitz: its "
        "batteries opened on the Prussian works across the Lohe, its infantry crossed on bridges laid under fire, "
        "and Sprecher's grenadiers and the centre stormed Kleinburg and the villages behind, at the cost of nearly "
        "6,000 men.",
        general(A, "Prince Charles of Lorraine", 7),
        [bde(A, "Lucchesi's Horse", "General Count Lucchesi", 7, [
            u(A.dragoons, "Erzherzog Joseph Dragoons"),
            u(A.cuirassiers, "Erzherzog Leopold Cuirassiers"),
            u(A.cuirassiers, "Lucchesi Cuirassiers"),
            u(A.dragoons, "Benedikt Daun Dragoons"),
            u(A.dragoons, "Herzog Württemberg Dragoons"),
            u(A.cuirassiers, "Serbelloni Cuirassiers"),
            u(A.cuirassiers, "Anhalt-Zerbst Cuirassiers"),
        ]),
         bde(A, "Kheul's First Line", "General Baron Kheul", 8, [
             u(A.infantry, "Infantry Regiment Kaiser"),
             u(A.infantry, "Infantry Regiment Neipperg"),
             u(A.infantry, "Infantry Regiment Botta"),
             u(A.infantry, "Infantry Regiment Leopold Daun"),
             u(A.infantry, "Infantry Regiment Puebla"),
             u(A.infantry, "Infantry Regiment Arenberg"),
             u(A.infantry, "Infantry Regiment Alt-Wolfenbüttel"),
             u(A.infantry, "I./Joseph Esterházy and I./Nikolaus Esterházy"),
             u(A.infantry, "Infantry Regiment Türheim"),
             u(A.infantry, "I./Kheul"),
         ]),
         bde(A, "Starhemberg's Second Line", "Lieutenant-General Count Starhemberg", 7, [
             u(A.infantry, "I./Carl Lothringen and I./Waldeck"),
             u(A.infantry, "I./Wallis and I./Pallavicini"),
             u(A.infantry, "Infantry Regiment Kolowrat"),
             u(A.infantry, "I./Baden-Durlach and I./Deutschmeister"),
             u(A.infantry, "I./Roth-Würzburg"),
             u(A.infantry, "I./Browne and I./Bethlen"),
             u(A.infantry, "Infantry Regiment Harsch"),
             u(A.infantry, "I./Baden-Baden and I./Gaisruck"),
             u(A.infantry, "Infantry Regiment Jung-Wolfenbüttel"),
         ]),
         bde(A, "Puebla's Left", "Lieutenant-General Count Puebla", 7, [
             u(A.infantry, "Infantry Regiment Harrach"),
             u(A.infantry, "Infantry Regiment Moltke"),
             u(A.infantry, "I./Hildburghausen"),
             u(A.infantry, "Infantry Regiment Erzherzog Carl"),
         ]),
         bde(A, "The Reserve", "Lieutenant-General Count Wied", 7, [
             u(A.infantry, "I./Andlau and I./Wied"),
             u(A.infantry, "I./Sprecher and I./Mercy-Argenteau"),
             u(A.infantry, "I./Los Rios and I./d'Arberg"),
             u(A.infantry, "Infantry Regiment Alt-Colloredo"),
             u(A.infantry, "I./Haller and I./Mainz-Lamberg"),
             u(A.infantry, "I./Königsegg and I./Sachsen-Gotha"),
             u(A.infantry, "I./de Ligne"),
         ]),
         bde(A, "Sprecher's Grenadiers and Carabiniers", "Lieutenant-General Baron Sprecher", 8, [
             *many(3, A.grenadiers, "Combined Grenadiers"),
             u(A.cuirassiers, "Combined Carabiniers and Horse Grenadiers"),
         ]),
         bde(A, "Serbelloni's Horse", "General Count Serbelloni", 7, [
             u(A.cuirassiers, "Anspach-Bayreuth Cuirassiers"),
             u(A.cuirassiers, "Gelhay Cuirassiers"),
             u(A.cuirassiers, "Kalkreuth Cuirassiers"),
             u(A.cuirassiers, "Erzherzog Ferdinand Cuirassiers"),
             u(A.dragoons, "Hessen-Darmstadt Dragoons"),
             u(A.cuirassiers, "O'Donell Cuirassiers"),
             u(A.cuirassiers, "Schmerzing Cuirassiers"),
             u(A.cuirassiers, "Birkenfeld Cuirassiers"),
             u(A.dragoons, "Kolowrat-Krakowski Dragoons"),
         ]),
         bde(A, "The Guns", None, 7, [
             *many(4, A.artillery, "Heavy guns and howitzers"),
         ])],
        AUSTRIAN_TROOPS,
        notes=["The order of battle gives 56 battalions, 67 grenadier companies, 103 squadrons and 60 heavy guns and "
               "howitzers, with 160 battalion guns. Most regiments had a battalion with Nádasdy, and the single "
               "battalions left are paired.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    nadasdy = force(
        "breslau-nadasdy", A, "Nádasdy's Corps", AUSTRIAN,
        "The corps on the Austrian right, fresh from taking Schweidnitz, with the Bavarian and Württemberg "
        "auxiliaries, the Saxon chevauxlegers and most of the army's grenzer and hussars. It crossed the Lohe "
        "against Zieten and was held there all day.",
        general(A, "Count Nádasdy", 8),
        [bde(A, "Nádasdy's Dragoons", None, 7, [
            u(A.dragoons, "Batthyányi Dragoons"),
            u(A.dragoons, "Zweibrücken-Birkenfeld Dragoons"),
            u(A.dragoons, "Sachsen-Gotha Dragoons"),
            u(A.dragoons, "Jung-Modena Dragoons"),
        ]),
         bde(A, "Arenberg's Division", "Lieutenant-General Duke of Arenberg", 7, [
             u(A.infantry, "I./Erzherzog Carl and I./Botta"),
             u(A.infantry, "Infantry Regiment Heinrich Daun"),
             u(A.infantry, "I./Luzan and I./Türheim"),
             u(A.infantry, "I./Clerici and I./Forgách"),
             u(A.infantry, "I./Batthyányi and I./Johann Pálffy"),
             u(A.infantry, "I./Haller and I./Leopold Daun"),
             u(A.infantry, "I./Moltke and I./Neipperg"),
             u(A.infantry, "I./Arenberg, I./Maquire and I./Leopold Pálffy"),
         ]),
         bde(A, "The Württembergers", "Lieutenant-General von Spiznass", 7, [
             u(A.infantry, "Truchsess Fusiliers"),
             u(A.infantry, "Roeder"),
             u(A.infantry, "Spiznass"),
             u(A.infantry, "Prinz Louis"),
             u(A.infantry, "Leib-Infanterie"),
             *many(2, A.grenadiers, "Württemberg grenadier battalions"),
         ]),
         bde(A, "The Bavarians", "Major-General Count Seyssel d'Aix", 7, [
             u(A.infantry, "Leib-Regiment"),
             u(A.infantry, "I./Preysing and II./Kurprinz"),
             u(A.infantry, "Herzog Clemens"),
             u(A.infantry, "Minucci"),
             u(A.infantry, "Morawitzky"),
         ]),
         bde(A, "The Saxon Chevauxlegers", None, 7, [
             u(A.dragoons, "Prinz Albrecht and Prinz Karl Chevauxlegers"),
             u(A.dragoons, "Graf Brühl Chevauxlegers"),
         ]),
         bde(A, "The Light Troops", "Major-General Beck", 8, [
             *many(4, A.light, "Grenzer"),
             *many(3, A.hussars, "Hussars"),
         ])],
        f"{AUSTRIAN_TROOPS} {GERMAN_AUXILIARIES}",
        notes=["The order of battle gives 40 battalions, 26 grenadier companies and 38 squadrons, with some 8,700 "
               "grenzer and 2,700 hussars it doesn't name unit by unit: four units and three here. It gives the corps "
               "no guns beyond its battalion pieces.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "breslau", "Breslau", "22 November 1757",
        "While Frederick was away beating the French at Rossbach, the Austrians retook Schweidnitz and came down on "
        "the Duke of Bevern's army, entrenched behind the Lohe in front of Breslau. Prince Charles attacked along "
        "the whole line: Zieten held off Nádasdy on the left, but the Prussian centre was broken, and Bevern fell "
        "back through the city and over the Oder in the night. Bevern was captured soon after, and "
        "Breslau surrendered.",
        "Battle of Breslau (1757)", "1757-11-22 - Battle of Breslau", [prussians, austrians, nadasdy],
        {PRUSSIAN: "Duke of Brunswick-Bevern", AUSTRIAN: "Prince Charles of Lorraine"})


# ─── Leuthen, 5 December 1757 ─────────────────────────────────────────────────────────────────────────────────

def leuthen():
    prussians = force(
        "leuthen-prussian", P, "Frederick's Army", PRUSSIAN,
        "The army Frederick brought back from Saxony, joined with Bevern's survivors: 36,000 men against twice "
        "their number. A feint at the Austrian right drew its reserves north; behind a line of low hills the army "
        "marched across the Austrian front and came down in oblique order on its left at Sagschütz, rolled it up "
        "to Leuthen, stormed the village, and when Lucchesi's horse came at its open flank, Driesen's cuirassiers "
        "rode them down.",
        general(P, "Frederick II", FREDERICK),
        [bde(P, "Wedel's Vanguard", "Major-General von Wedel", 8, [
            u(P.infantry, "Grenadier Battalion Manteuffel"),
            u(P.infantry, "Grenadier Battalion Wedell"),
            u(P.infantry, "Grenadier Battalion Ramin"),
            u(P.infantry, "I./Bornstedt and I./Asseburg"),
            u(P.infantry, "Infantry Regiment Itzenplitz"),
            u(P.infantry, "Infantry Regiment Meyerinck"),
            u(P.artillery, "Ten Brummer 12-pounders from the walls of Glogau"),
        ]),
         bde(P, "Angelelli's Light Troops", "Colonel Marquis d'Angelelli", 8, [
             u(P.garrison, "Free Battalion le Noble"),
             u(P.garrison, "Free Battalion Angelelli"),
             u(P.garrison, "Free Battalion Kalben"),
             u(P.jaegers, "Jäger zu Fuss"),
         ]),
         bde(P, "Prince Moritz's Right", "Lieutenant-General Prince Moritz of Anhalt-Dessau", 8, [
             u(P.infantry, "Grenadier Battalion Kleist"),
             u(P.infantry, "Grenadier Battalion Unruh"),
             u(P.infantry, "Grenadier Battalion Kremzow"),
             u(P.infantry, "Infantry Regiment Markgraf Carl"),
             u(P.guards, "II. and III./Garde"),
             u(P.guards, "Grenadier Garde Battalion Retzow"),
             u(P.infantry, "Infantry Regiment Kannacher"),
             u(P.infantry, "Infantry Regiment Pannwitz"),
         ]),
         bde(P, "Retzow's Left", "Lieutenant-General von Retzow", 8, [
             u(P.infantry, "Infantry Regiment Geist"),
             u(P.infantry, "Infantry Regiment Winterfeldt"),
             u(P.infantry, "Infantry Regiment Forcade"),
             u(P.infantry, "Infantry Regiment Alt-Braunschweig"),
             u(P.infantry, "Grenadier Battalion Hacke"),
             u(P.infantry, "Grenadier Battalion Schenkendorff"),
             u(P.infantry, "Grenadier Battalion Dieringshofen"),
             u(P.infantry, "I./Kurssell Fusiliers"),
         ]),
         bde(P, "Forcade's Second Line", "Lieutenant-General von Forcade", 8, [
             u(P.infantry, "I./Prinz von Preußen and I./Münchow Fusiliers"),
             u(P.infantry, "I./Jung-Braunschweig and I./Alt-Württemberg Fusiliers"),
             u(P.infantry, "Grenadier Battalion Östenreich"),
             u(P.infantry, "Grenadier Battalion Plötz"),
             u(P.infantry, "I./Prinz Ferdinand and I./Prinz Heinrich Fusiliers"),
             u(P.infantry, "Grenadier Battalion Kahlden"),
             u(P.infantry, "Infantry Regiment Kalckstein"),
         ]),
         bde(P, "Zieten's Horse", "Lieutenant-General von Zieten", 9, [
             u(P.cuirassiers, "Garde du Corps"),
             u(P.cuirassiers, "Gens d'Armes"),
             u(P.cuirassiers, "Cuirassier Regiment Seydlitz"),
             u(P.cuirassiers, "Cuirassier Regiment Markgraf Friedrich"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich"),
             u(P.dragoons, "Dragoon Regiment Normann"),
             u(P.dragoons, "Dragoon Regiment Czettritz"),
             u(P.dragoons, "Dragoon Regiment Jung-Krockow"),
             u(P.dragoons, "Dragoon Regiment Stechow"),
         ]),
         bde(P, "Württemberg's Vanguard Horse", "Lieutenant-General Prince of Württemberg", 8, [
             u(P.hussars, "Zieten Hussars"),
             u(P.hussars, "Werner Hussars"),
             u(P.hussars, "Warnery and Seydlitz Hussars"),
             u(P.dragoons, "Dragoon Regiment Herzog von Württemberg"),
             u(P.hussars, "Székely \"Green\" Hussars"),
             u(P.hussars, "Puttkamer \"White\" Hussars"),
         ]),
         bde(P, "Driesen's Horse", "Lieutenant-General von Driesen", 8, [
             u(P.cuirassiers, "Cuirassier Regiment Krockow"),
             u(P.cuirassiers, "Leib-Carabiniers"),
             u(P.cuirassiers, "Cuirassier Regiment Driesen"),
             *many(2, P.dragoons, "Bayreuth Dragoons"),
             u(P.cuirassiers, "Cuirassier Regiment Kyau"),
             u(P.cuirassiers, "Cuirassier Regiment Schönaich-Carolath"),
             u(P.cuirassiers, "Cuirassier Regiment Geßler"),
         ]),
         bde(P, "The Guns", None, 8, [
             *many(4, P.artillery, "Heavy guns"),
         ])],
        f"{PRUSSIAN_TROOPS} {FREE_BATTALIONS}",
        notes=["The order of battle gives 47½ battalions, 133 squadrons and 78 heavy guns, with 94 battalion guns. "
               "Grenadier Battalion Burgsdorff, left in the castle of Neumarkt, isn't here.",
               PRUSSIAN_CUIRASSIERS,
               "Zieten is the one commander at 9 the list allows besides Frederick. Prince Moritz, who led the right "
               "wing's attack, was made a field marshal on the battlefield."],
        flag=PRUSSIA)
    austrians = force(
        "leuthen-austrian", A, "Prince Charles's Army", AUSTRIAN,
        "The Austrian army that had taken Breslau, come out to meet Frederick in a line some four miles long from Nippern "
        "to Sagschütz. Its right drew in its reserves against a feint; when the blow fell on its far left the "
        "battalions sent south arrived piecemeal and were packed up to a hundred ranks deep in Leuthen, and "
        "Lucchesi's counter-charge was caught in the flank by Driesen and broken.",
        general(A, "Prince Charles of Lorraine", 7),
        [bde(A, "Luzinsky's Reserve", "Major-General von Luzinsky", 7, [
            u(A.infantry, "I./Los Rios and I./Königsegg"),
            u(A.infantry, "I./Sachsen-Gotha and I./d'Arberg"),
            u(A.infantry, "I./Haller and I./Andlau"),
            u(A.infantry, "I./Mercy-Argenteau and I./de Ligne"),
        ]),
         bde(A, "Lucchesi's Horse", "General Count Lucchesi", 8, [
             u(A.light, "Karlstädter-Lykaner Grenzer"),
             u(A.hussars, "Esterházy and Szechényi Hussars"),
             u(A.dragoons, "Erzherzog Joseph Dragoons"),
             u(A.cuirassiers, "Erzherzog Leopold Cuirassiers"),
             u(A.cuirassiers, "Lucchesi Cuirassiers"),
             u(A.cuirassiers, "Stampach Cuirassiers"),
             u(A.cuirassiers, "Löwenstein Cuirassiers"),
         ]),
         bde(A, "Esterházy's Horse", "General Prince Esterházy", 7, [
             u(A.dragoons, "Graf Daun Dragoons"),
             u(A.dragoons, "Herzog Württemberg Dragoons"),
             u(A.cuirassiers, "Serbelloni Cuirassiers"),
             u(A.cuirassiers, "Anhalt-Zerbst Cuirassiers"),
         ]),
         bde(A, "Kheul's Right", "Feldzeugmeister Baron Kheul", 7, [
             u(A.infantry, "Infantry Regiment Kaiser"),
             u(A.infantry, "Infantry Regiment Neipperg"),
             u(A.infantry, "Infantry Regiment Botta"),
             u(A.infantry, "Infantry Regiment Leopold Daun"),
             u(A.infantry, "Infantry Regiment Puebla"),
             u(A.infantry, "I./Arenberg"),
             u(A.infantry, "I./Carl Lothringen and I./Waldeck"),
             u(A.infantry, "I./Wallis and I./Pallavicini"),
             u(A.infantry, "Infantry Regiment Kolowrat"),
             u(A.infantry, "I./Baden-Durlach"),
         ]),
         bde(A, "Colloredo's Left", "Feldzeugmeister Count Colloredo", 8, [
             u(A.infantry, "Infantry Regiment Alt-Wolfenbüttel"),
             u(A.infantry, "Infantry Regiment Joseph Esterházy"),
             u(A.infantry, "Infantry Regiment Nikolaus Esterházy"),
             u(A.infantry, "I./Türheim and I./Moltke"),
             u(A.infantry, "Infantry Regiment Kheul"),
             u(A.infantry, "Infantry Regiment Hildburghausen"),
             u(A.infantry, "Infantry Regiment Erzherzog Carl"),
         ]),
         bde(A, "Haller's and Wied's Brigades", "Lieutenant-General Baron Haller", 7, [
             u(A.infantry, "I./Deutschmeister and I./Roth-Würzburg"),
             u(A.infantry, "I./Browne and I./Bethlen"),
             u(A.infantry, "Infantry Regiment Harsch"),
             u(A.infantry, "I./Baden-Baden and I./Gaisruck"),
             u(A.infantry, "Infantry Regiment Jung-Wolfenbüttel"),
             u(A.infantry, "Infantry Regiment Harrach"),
         ]),
         bde(A, "Serbelloni's Horse", "General Count Serbelloni", 7, [
             u(A.cuirassiers, "Anspach Cuirassiers"),
             u(A.cuirassiers, "Gelhay Cuirassiers"),
             u(A.cuirassiers, "Kalkreuth Cuirassiers"),
             u(A.cuirassiers, "Erzherzog Ferdinand Cuirassiers"),
             u(A.dragoons, "Hessen-Darmstadt Dragoons"),
             u(A.cuirassiers, "O'Donell Cuirassiers"),
             u(A.cuirassiers, "Schmerzing Cuirassiers"),
             u(A.cuirassiers, "Birkenfeld Cuirassiers"),
             u(A.dragoons, "Kolowrat-Krakowski Dragoons"),
         ]),
         bde(A, "Nostitz's Vanguard", "Lieutenant-General Count Nostitz", 7, [
             u(A.hussars, "Dessewffy Hussars"),
             u(A.hussars, "Nádasdy Hussars"),
             u(A.dragoons, "Saxon Chevauxlegers Prinz Albrecht and Graf Brühl"),
             u(A.dragoons, "Saxon Chevauxlegers Prinz Karl"),
         ]),
         bde(A, "The Guns", None, 7, [
             *many(4, A.artillery, "Heavy guns"),
         ])],
        f"{AUSTRIAN_TROOPS} The Saxon chevauxlegers are Dragoons.",
        notes=["The order of battle gives the whole army 84 battalions, 144 squadrons and 210 guns, battalion guns "
               "among them: the four units of guns here are ours. Most regiments had a battalion with Nádasdy, and the "
               "single battalions left are paired.",
               "Lucchesi was killed leading the counter-charge; Nostitz was mortally wounded with the Saxons.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    nadasdy = force(
        "leuthen-nadasdy", A, "Nádasdy's Corps", AUSTRIAN,
        "The far left of the Austrian line, where the Prussian blow fell: the Württembergers on the extreme flank, "
        "Protestants whose will to fight the Austrians doubted, who held a while and gave way; then the Bavarians and the Austrian battalions of "
        "Forgách's reserve, rolled up one after another towards Leuthen, with O'Donell's dragoons behind them.",
        general(A, "Count Nádasdy", 8),
        [bde(A, "The Württembergers", "Lieutenant-General von Spiznass", 7, [
            u(A.infantry, "Truchsess Fusiliers"),
            u(A.infantry, "Roeder"),
            u(A.infantry, "Prinz Louis"),
            u(A.infantry, "Garde zu Fuss"),
            u(A.grenadiers, "Grenadier Battalions Plessen and Georgi"),
            u(A.grenadiers, "Grenadier Battalion Rettenburg"),
            u(A.infantry, "Spiznass"),
        ]),
         bde(A, "The Bavarians", "Count d'Air", 7, [
             u(A.infantry, "I./Kurprinz and I./Preysing"),
             u(A.infantry, "Herzog Clemens"),
             u(A.infantry, "Leib-Regiment"),
             u(A.infantry, "Morawitzky"),
             u(A.infantry, "Minucci"),
         ]),
         bde(A, "Forgách's Reserve", "Lieutenant-General Count Forgách", 7, [
             u(A.light, "Slavonisch-Gradiskaner Grenzer"),
             u(A.infantry, "Infantry Regiment Heinrich Daun"),
             u(A.infantry, "I./Leopold Pálffy and I./Haller"),
             u(A.infantry, "I./Macquire and I./Luzan"),
             u(A.infantry, "I./Clerici and I./Forgách"),
             u(A.infantry, "I./Batthyányi and I./Johann Pálffy"),
             u(A.infantry, "I./Waldeck"),
         ]),
         bde(A, "O'Donell's Dragoons", "Lieutenant-General Count O'Donell", 8, [
             u(A.dragoons, "Batthyányi Dragoons"),
             u(A.dragoons, "Zweibrücken-Birkenfeld Dragoons"),
             u(A.dragoons, "Jung-Modena Dragoons"),
             u(A.dragoons, "Sachsen-Gotha Dragoons"),
         ])],
        f"{AUSTRIAN_TROOPS} {GERMAN_AUXILIARIES}",
        notes=["The order of battle lists the corps battalion by battalion: one unit to each regiment, single "
               "battalions paired. It gives it no guns beyond its battalion pieces.",
               AUSTRIAN_EIGHTS],
        flag=AUSTRIA)
    return battle(
        "leuthen", "Leuthen", "5 December 1757",
        "A month after Rossbach Frederick was back in Silesia, where the Austrians had taken Breslau and beaten "
        "Bevern. With 36,000 men he attacked 65,000 drawn up in a four-mile line west of the city. He feinted at "
        "their right, then marched his army behind low hills across their front and fell on their left in oblique "
        "order, rolling it up towards Leuthen. The village was stormed, the Austrian cavalry's counter-charge was "
        "broken, and the Austrians fled for the Schweidnitzer Wasser, having lost 22,000 men, most of them prisoners: "
        "Frederick's masterpiece.",
        "Battle of Leuthen", "1757-12-05 - Battle of Leuthen", [prussians, austrians, nadasdy],
        {PRUSSIAN: "Frederick II", AUSTRIAN: "Prince Charles of Lorraine"})


# ─── The fleet actions, on Fleet Ledger ───────────────────────────────────────────────────────────────────────

def fleet_battle(bid, name, date, summary, wiki, slug):
    url = FLEET + slug
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, "art": ART[bid], "summary": summary,
            "sources": [{"label": f"{wiki} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + wiki.replace(" ", "_")},
                        {"label": f"{wiki.split(' (')[0]} (Fleet Ledger)", "url": url}],
            "fleet": {"url": url}, "forces": []}


def minorca():
    return fleet_battle(
        "minorca-1756", "Minorca", "20 May 1756",
        "The French opened the war by landing on Minorca and besieging the British garrison of Fort St Philip at "
        "Port Mahon. Admiral Byng was sent with a scratch squadron to relieve it and met La Galissonière's fleet "
        "off the island, twelve ships of the line a side. Byng's line came down at an angle, his van was badly cut "
        "up while his rear never closed, and after a council of war he sailed back to Gibraltar. The fort "
        "surrendered, and Byng was court-martialled and shot on the quarterdeck of HMS Monarch.",
        "Battle of Minorca (1756)", "minorca-1756")


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for file, *_ in {v[0]: v for v in PORTRAIT_FILES.values()}.values():
        out = PUBLIC / local_name(file)
        if not out.exists():
            fetch(file, out)
            print("fetched", out.name)
            time.sleep(6)
    for b in (minorca(), lobositz(), prague(), kolin(), hastenbeck(), gross_jagersdorf(), rossbach(), breslau(),
              leuthen()):
        write(b)
