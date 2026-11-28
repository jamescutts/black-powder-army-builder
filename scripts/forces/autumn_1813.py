"""
Writes the battles of 1813 outside Leipzig (src/data/battles/{dresden,kulm,gohrde,altenburg,lowenberg,goldberg,luneburg,
kitzen}.json): every side's forces from Nafziger's orders of battle where he has them, or the nearest he has, and
the accounts named in each battle's sources otherwise, one force a division (or a corps, for the Prussians, as liberation_1813.py does).

    python3 scripts/forces/autumn_1813.py && npm run check:forces

There are no 1813 army lists, so every force borrows the nearest, as liberation_1813.py's do: A Clash of Eagles'
1812 lists for the French, the Imperial Guard, Saxony, Austria and Russia, and Albion Triumphant's 1815 list for
the Prussians. Each force's notes say so. Summaries are our own words. Staff Ratings are set by ratings.py.
"""

import copy

from hundred_days import bde, cmd, force, u
from liberation_1813 import (AU, CAV_ONLY, FIG, FR, LIST_AU, LIST_FR, LIST_RU, LIST_SAX, MARINES, NAF, PR15, PR_GROUPED,
                             PR_LIST, PR_SUB, PR_WHOLE, RU, SAX, WT, ML_COMPANS, ML_FRIEDERICHS, ML_LAGRANGE, ML_NORMANN,
                             battle, bn_list, bns, foot, pc, pi, pres, provisional, regt, ru_regt, write)

LIST_FIG = "Built from A Clash of Eagles' Imperial Guard 1812 list, the nearest to 1813."
LIST_WT = "Built from A Clash of Eagles' Württemberg 1812 list, the nearest to 1813."
SMALL = {"options": ["small-cavalry"]}
M, F_, LW = "M", "F", "L"  # Prussian battalion kinds, as pi() takes them


def yg(reg, unit=None):
    """A Young Guard regiment of two battalions, "1/1st Voltigeurs" and "2/1st Voltigeurs" """
    unit = unit or ("fig-yg-voltigeurs" if "Voltigeur" in reg else "fig-yg-tirailleurs")
    return regt(reg, [u(unit, f"{i}/{reg}") for i in (1, 2)])


def og(reg, unit):
    """A Guard regiment of two battalions"""
    return regt(reg, [u(unit, f"{i}/{reg}") for i in (1, 2)])


def au(name, n, hungarian=False):
    """An Austrian regiment, "Froon Infantry (IR 54)", as its battalions"""
    short = name.split(" Infantry")[0]
    return regt(name, bns("at-infantry-hungarian" if hungarian else "at-infantry-german", short, n))


def au_bde(name, commander, regiments, battery=True):
    return bde("at-line-infantry-brigade", name, commander,
               units=[u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")] if battery else (), regiments=regiments)


def ru_bde(type_, name, commander, regiments, units=()):
    return bde(type_, name, commander, units=units, regiments=regiments)


def jager(name, n):
    return ru_regt(name, n, "ru-jager")


def gren(name, n=2):
    return ru_regt(name, n, "ru-grenadier")


def guard(name, n, unit="ru-life-guard-infantry"):
    return ru_regt(name, n, unit)


def again(f, id_, summary, notes, formation=None):
    """A force from another battle, as it fought here, with its own summary and notes"""
    g = copy.deepcopy(f)
    g["id"], g["summary"], g["notes"] = id_, summary, notes
    if formation:
        g["formation"] = formation
    g.pop("missing", None)
    return g


def wiki(title, path):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + path}


# ================================================================ Dresden, 26–27 August 1813

DR_FR = {"label": "French Forces at Dresden, 26/27 August 1813 (Nafziger Collection 813HHG)", "url": NAF + "813HHG.pdf"}
DR_AL = {"label": "Allied Forces at Dresden, 26/27 August 1813 (Nafziger Collection 813HHF)", "url": NAF + "813HHF.pdf"}
DR_WIKI = wiki("Battle of Dresden", "Battle_of_Dresden")
DR_NOTE = "After Nafziger's order of battle for Dresden, from Friederich's history of the autumn campaign and the French archives."
DR_AL_NOTE = "After Nafziger's order of battle for Dresden, with strengths of mid-August from Quistorp's and Friederich's histories."
DR_YG = ("Each Young Guard division had three foot batteries of six 6-pdrs and two howitzers; they are with its brigades "
         "here, the list's Young Guard brigade taking its own battery.")

# --- The Imperial Guard

YG_SUMMARY = ("The Young Guard came into the city with the Emperor on the 26th. At half past five, under Mortier and Ney, its "
              "divisions counter-attacked on both flanks and drove the allies back from the suburbs; on the 27th they "
              "attacked the allied right with Saint-Cyr's corps and Nansouty's cavalry.")

DR_FRIANT = force(
    "dresden-friant", FIG, "Friant's Old Guard", "1st Old Guard Division, Imperial Guard (Mortier)", "French",
    "The Old Guard, which came into Dresden from the north with the Emperor on the morning of the 26th after three days of "
    "forced marches, and stood in reserve in the city through both days of the battle.",
    [bde("fig-old-guard-brigade", "Michel's Brigade", "Gén. de Brigade Michel",
         units=[u("fig-og-foot-arty", "1st Old Guard Foot Battery")],
         regiments=[og("1st Grenadiers à Pied", "fig-old-guard-grenadiers"), og("2nd Grenadiers à Pied", "fig-middle-guard-grenadiers")]),
     bde("fig-old-guard-brigade", "Curial's Brigade", "Gén. de Division Curial",
         regiments=[og("1st Chasseurs à Pied", "fig-old-guard-chasseurs"), og("2nd Chasseurs à Pied", "fig-middle-guard-chasseurs")]),
     bde("fig-italian-brigade", "The Vélites", units=[u("fig-velites-turin", "Vélites of Turin"), u("fig-velites-florence", "Vélites of Florence")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Friant")],
    notes=[LIST_FIG, DR_NOTE,
           "The 1st Grenadiers and Chasseurs à Pied are the list's Old Guard, and the 2nd, raised in 1811, its Middle Guard. "
           "Nafziger gives the four regiments 1,130 to 1,575 men each, and the Vélites of Turin and Florence about 300 and 200.",
           "The Vélites, a battalion each, are the list's Italian brigade."])
DR_FRIANT["missing"] = [{"name": "The Guard's reserve artillery",
                         "reason": "Five Old Guard foot batteries, four of them 12-pdrs, two horse batteries and a Young Guard battery; Nafziger counts 218 guns in all with the Guard."}]

DR_DUMOUSTIER = force(
    "dresden-dumoustier", FIG, "Dumoustier's Division", "1st Young Guard Division, Imperial Guard", "French",
    "Dumoustier was wounded on the 26th, and Curial took the division over. " + YG_SUMMARY,
    [bde("fig-young-guard-brigade", "Rousseau's Brigade", "Col Rousseau",
         units=[u("fig-yg-foot-arty", "1st Young Guard Foot Battery")],
         regiments=[og("Fusilier-Chasseurs", "fig-fusilier-chasseurs"), og("Fusilier-Grenadiers", "fig-fusilier-grenadiers")]),
     bde("fig-young-guard-brigade", "Tindal's Brigade", "Gén. de Brigade Tindal",
         units=[u("fig-yg-foot-arty", "2nd Young Guard Foot Battery")], regiments=[yg("1st Voltigeurs"), yg("2nd Voltigeurs")]),
     bde("fig-young-guard-brigade", "Couloumy's Brigade", "Col Couloumy",
         units=[u("fig-yg-foot-arty", "8th Young Guard Foot Battery")], regiments=[yg("3rd Voltigeurs"), yg("6th Voltigeurs"), yg("7th Voltigeurs")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Dumoustier")],
    notes=[LIST_FIG, DR_NOTE, DR_YG,
           "Dumoustier was wounded on the 26th and Curial took over the division.", "Three Young Guard brigades, where the list allows two, and a battery with each brigade of four battalions, where it wants six for one, show as historical departures.",
           "The Fusilier-Chasseurs and Fusilier-Grenadiers, the Middle Guard's fusiliers, are a brigade of their own, without "
           "the Young Guard regiment the list's brigade wants beside them."])

DR_BARROIS = force(
    "dresden-barrois", FIG, "Barrois's Division", "2nd Young Guard Division, Imperial Guard", "French",
    YG_SUMMARY,
    [bde("fig-young-guard-brigade", "Rottembourg's Brigade", "Gén. de Brigade Rottembourg",
         units=[u("fig-yg-foot-arty", "3rd Young Guard Foot Battery")], regiments=[yg("1st Tirailleurs"), yg("2nd Tirailleurs")]),
     bde("fig-young-guard-brigade", "Poret de Morvan's Brigade", "Gén. de Brigade Poret de Morvan",
         units=[u("fig-yg-foot-arty", "4th Young Guard Foot Battery")], regiments=[yg("3rd Tirailleurs"), yg("6th Tirailleurs"), yg("7th Tirailleurs")]),
     bde("fig-young-guard-brigade", "Boyeldieu's Brigade", "Gén. de Brigade Boyeldieu",
         units=[u("fig-yg-foot-arty", "12th Young Guard Foot Battery")],
         regiments=[yg("Flanqueurs-Chasseurs", "fig-yg-tirailleurs"), yg("Flanqueurs-Grenadiers", "fig-yg-voltigeurs")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Barrois")],
    notes=[LIST_FIG, DR_NOTE, DR_YG,
           "Nafziger gives Lieutenant-Colonel Vionnet as commanding Rottembourg's brigade on the day.",
           "The Flanqueurs-Chasseurs, the Young Guard's light infantry, are the list's Tirailleurs, and the Flanqueurs-Grenadiers its Voltigeurs.",
           "Three Young Guard brigades, where the list allows two, and a battery with each brigade of four battalions, where it wants six for one, show as historical departures."])

DR_DECOUZ = force(
    "dresden-decouz", FIG, "Decouz's Division", "3rd Young Guard Division, Imperial Guard", "French",
    "Delaborde had been wounded the day before, and Decouz led the division. " + YG_SUMMARY,
    [bde("fig-young-guard-brigade", "Decouz's First Brigade",
         units=[u("fig-yg-foot-arty", "5th Young Guard Foot Battery"), u("fig-yg-foot-arty", "6th Young Guard Foot Battery")],
         regiments=[yg("4th Voltigeurs"), yg("5th Voltigeurs")]),
     bde("fig-young-guard-brigade", "Combelle's Brigade", "Gén. de Brigade Combelle",
         units=[u("fig-yg-foot-arty", "7th Young Guard Foot Battery")], regiments=[yg("8th Voltigeurs"), yg("9th Voltigeurs"), yg("10th Voltigeurs")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Decouz")],
    notes=[LIST_FIG, DR_NOTE, DR_YG,
           "Delaborde, its commander, was wounded on the 25th and replaced by Decouz. Nafziger doesn't name the first brigade's "
           "commander, and the third battery is with it.", "Two batteries with the first brigade, where the list allows one, and batteries with brigades of four and six battalions, where it wants six for one, show as historical departures."])

DR_ROGUET = force(
    "dresden-roguet", FIG, "Roguet's Division", "4th Young Guard Division, Imperial Guard", "French",
    YG_SUMMARY,
    [bde("fig-young-guard-brigade", "Boyer de Rébeval's Brigade", "Gén. de Brigade Boyer de Rébeval",
         units=[u("fig-yg-foot-arty", "9th Young Guard Foot Battery"), u("fig-yg-foot-arty", "10th Young Guard Foot Battery")],
         regiments=[yg("4th Tirailleurs"), yg("5th Tirailleurs")]),
     bde("fig-young-guard-brigade", "Pelet's Brigade", "Gén. de Brigade Pelet",
         units=[u("fig-yg-foot-arty", "11th Young Guard Foot Battery")], regiments=[yg("8th Tirailleurs"), yg("9th Tirailleurs"), yg("10th Tirailleurs")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Roguet")],
    notes=[LIST_FIG, DR_NOTE, DR_YG, "Two batteries with the first brigade, where the list allows one, and batteries with brigades of four and six battalions, where it wants six for one, show as historical departures."])

DR_ORNANO = force(
    "dresden-ornano", FIG, "Ornano's Guard Cavalry", "1st Guard Cavalry Division (Nansouty)", "French",
    "The Guard's light horse of the Dutch lancers, with two squadrons of the Empress Dragoons; with the rest of Nansouty's "
    "cavalry it rode against the allied right on the 27th.",
    [bde("fig-light-cavalry-brigade", "Ornano's Lancers", units=[u("fig-dutch-red-lancers", "2nd (Dutch) Chevau-légers Lanciers"),
                                                                 u("fig-og-horse-arty", "1st Old Guard Horse Battery")]),
     bde("fig-heavy-cavalry-brigade", "Young Guard Dragoons", units=[u("fig-empress-dragoons", "Empress Dragoons (5th and 6th squadrons)")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Ornano")],
    notes=[LIST_FIG, DR_NOTE,
           "The 2nd Lancers had ten squadrons, Old and Young Guard together. The Guard's four horse batteries are one with each "
           "light division here and two with Walther's."])
DR_ORNANO["missing"] = [{"name": "Berg Lancers", "reason": "A line regiment of the Grand Duchy of Berg riding with the Guard, which the Guard list can't take."}]

DR_LEFEBVRE = force(
    "dresden-lefebvre-desnouettes", FIG, "Lefebvre-Desnouettes's Guard Cavalry", "2nd Guard Cavalry Division (Nansouty)", "French",
    "The Polish lancers of the Guard and the young squadrons of its chasseurs and grenadiers, part of Nansouty's charges "
    "against the allied right on the 27th.",
    [bde("fig-light-cavalry-brigade", "Lefebvre-Desnouettes's Light Cavalry",
         units=[u("fig-polish-lancers", "1st (Polish) Chevau-légers Lanciers"), u("fig-chasseurs-a-cheval", "Chasseurs à Cheval (7th to 10th squadrons)"),
                u("fig-og-horse-arty", "2nd Old Guard Horse Battery")]),
     bde("fig-heavy-cavalry-brigade", "Young Guard Grenadiers", units=[u("fig-grenadiers-a-cheval-regt", "Grenadiers à Cheval (5th and 6th squadrons)")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Lefebvre-Desnouettes")],
    notes=[LIST_FIG, DR_NOTE,
           "The Young Guard squadrons of the Chasseurs and Grenadiers à Cheval, raised in 1813, are shown as units of their own "
           "regiments' types.",
           "The Polish Lancers and the Chasseurs together in one brigade, where the list's takes one or the other, show as a historical departure."])

DR_WALTHER = force(
    "dresden-walther", FIG, "Walther's Guard Cavalry", "3rd Guard Cavalry Division (Nansouty)", "French",
    "The Old Guard squadrons of the Grenadiers, Dragoons and Chasseurs à Cheval, with the new Gardes d'Honneur, the heavy "
    "reserve of the Guard cavalry.",
    [bde("fig-heavy-cavalry-brigade", "The Old Guard Heavy Cavalry",
         units=[u("fig-grenadiers-a-cheval-regt", "Grenadiers à Cheval"), u("fig-empress-dragoons", "Empress Dragoons"),
                u("fig-og-horse-arty", "3rd Old Guard Horse Battery")]),
     bde("fig-light-cavalry-brigade", "The Old Guard Chasseurs",
         units=[u("fig-chasseurs-a-cheval", "Chasseurs à Cheval"), u("fig-og-horse-arty", "4th Old Guard Horse Battery")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Walther")],
    notes=[LIST_FIG, DR_NOTE, "The Grenadiers and Dragoons had four squadrons each here, and the Chasseurs six."])
DR_WALTHER["missing"] = [{"name": "1st to 4th Gardes d'Honneur",
                          "reason": "Six squadrons of the regiments raised in 1813; the list has only the Italian Gardes d'Honneur, and only with its Italian vélites."}]

# --- The line

DR_TESTE = force(
    "dresden-teste", FR, "Teste's Division", "23rd Division, I Corps", "French",
    "A division of Vandamme's corps left at Dresden when the corps marched on Pirna; Quiot's brigade, its other, went "
    "with Vandamme and fought at Kulm.",
    [bde("fr-infantry-brigade", "O'Meara's Brigade", "Gén. de Brigade O'Meara",
         regiments=[bn_list("fr-line-infantry", "21st Line", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "33rd Line", ["1", "2", "3", "4"])]),
     foot("21/4th Foot Artillery")],
    command=[cmd("fr-div-cmd", "Gén. de Division Teste")],
    notes=[LIST_FR, DR_NOTE])


def victor(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, FR, name, formation, "French", summary, brigades, command=[cmd("fr-div-cmd", commander)],
                 notes=[LIST_FR, DR_NOTE] + list(notes))


DR_VICTOR = ("Victor's corps came up overnight and attacked on the French right on the 27th, beyond the Weisseritz, where "
             "the flooded stream had cut Gyulai's and Klenau's Austrians off from the rest of the army. ")

DR_DUBRETON = victor(
    "dresden-dubreton", "Dubreton's Division", "4th Division, II Corps (Victor)",
    "Victor's leading division. " + DR_VICTOR + "In the rain the Austrians' muskets would not fire, and Victor's infantry and Murat's horsemen took them by battalions.",
    [bde("fr-infantry-brigade", "Ferrière's Brigade", "Gén. de Brigade Ferrière",
         regiments=[bn_list("fr-light-infantry", "24th Léger", ["1", "2", "4"]), bn_list("fr-line-infantry", "19th Line", ["1", "2", "4"])]),
     bde("fr-infantry-brigade", "Brun's Brigade", "Gén. de Brigade Brun",
         regiments=[bn_list("fr-line-infantry", "37th Line", ["1", "2", "4"]), bn_list("fr-line-infantry", "56th Line", ["1", "2", "4"])]),
     foot("7/2nd Foot Artillery", "11/4th Foot Artillery"),
     bde("fr-artillery-brigade", "II Corps Reserve Artillery",
         units=[u("fr-heavy-foot-arty", "10/6th Foot Artillery (12-pdrs)"), u("fr-horse-arty", "1/2nd Horse Artillery")])],
    "Gén. de Division Dubreton",
    ["Victor's corps reserve, a 12-pdr battery and a horse battery, is with this division.",
     "Its two foot batteries, where the list allows one, and the reserve's horse battery with no cavalry to allow it, show as historical departures."])

DR_DUFOUR = victor(
    "dresden-dufour", "Dufour's Division", "5th Division, II Corps (Victor)",
    "Only d'Estko's brigade of the division was at Dresden; Reuss's was with Vandamme at Pirna. " + DR_VICTOR.strip(),
    [bde("fr-infantry-brigade", "d'Estko's Brigade", "Gén. de Brigade d'Estko",
         regiments=[bn_list("fr-light-infantry", "26th Léger", ["1", "2", "4"]), bn_list("fr-line-infantry", "93rd Line", ["1", "2", "4"])]),
     foot("13/5th Foot Artillery", "12/8th Foot Artillery")],
    "Gén. de Division Dufour",
    ["Prince Reuss's brigade, the division's other, was detached to Vandamme at Pirna and fought at Kulm.", "The division's two foot batteries, where the list allows one, show as a historical departure."])

DR_VIAL = victor(
    "dresden-vial", "Vial's Division", "6th Division, II Corps (Victor)", "Victor's third division. " + DR_VICTOR.strip(),
    [bde("fr-infantry-brigade", "Valory's Brigade", "Gén. de Brigade Valory",
         regiments=[bn_list("fr-light-infantry", "11th Léger", ["1", "2", "4"]), bn_list("fr-line-infantry", "2nd Line", ["1", "2", "4"])]),
     bde("fr-infantry-brigade", "Bronikowski's Brigade", "Gén. de Brigade Bronikowski",
         regiments=[bn_list("fr-line-infantry", "4th Line", ["1", "2", "4"]), bn_list("fr-line-infantry", "18th Line", ["1", "2", "4"])]),
     foot("25/3rd Foot Artillery", "26/3rd Foot Artillery")],
    "Gén. de Division Vial", ["The division's two foot batteries, where the list allows one, show as a historical departure."])

# --- Marmont's VI Corps, as at Möckern seven weeks later

DR_VI = ("Marmont's corps came up overnight and held the French centre on the 27th, between the Guard on the left and Victor "
         "on the right, where the day was largely a duel of guns. ")
DR_VI_NOTE = "Nafziger's Dresden return gives the corps as his Möckern return does seven weeks later, battalion for battalion."

DR_COMPANS = again(
    ML_COMPANS, "dresden-compans", DR_VI + "Its marines, sailors of the fleet brought inland that spring, fought their first battle in the open.",
    [LIST_FR, DR_NOTE, DR_VI_NOTE, MARINES, "Its two foot batteries, where the list allows one, show as a historical departure.",
     "Marmont's corps reserve artillery is with this division: two 12-pdr batteries and a horse battery. Two 12-pdr batteries, "
     "where the list allows one for the division's battalions, and the horse battery with no cavalry to allow it, show as "
     "historical departures."])
DR_COMPANS["brigades"][-1]["units"] = [u("fr-heavy-foot-arty", "18/5th Foot Artillery (12-pdrs)"), u("fr-heavy-foot-arty", "26/5th Foot Artillery (12-pdrs)"),
                                       u("fr-horse-arty", "1/1st Horse Artillery")]
DR_COMPANS["missing"] = [{"name": "3/4th Horse Artillery", "reason": "The corps reserve's second horse battery, more than the list takes."}]

DR_LAGRANGE = again(
    ML_LAGRANGE, "dresden-lagrange", DR_VI,
    [LIST_FR, DR_NOTE, DR_VI_NOTE, MARINES, "The Joseph Napoleon Regiment, raised from Spanish prisoners, is the list's Spanish infantry.",
     "The 2nd Marine Regiment's six battalions, where the list takes five in a regiment, and the division's two foot batteries, "
     "where it allows one, show as historical departures."])

DR_FRIEDERICHS = again(
    ML_FRIEDERICHS, "dresden-friederichs", DR_VI + "Its regiments were provisional ones, put together from depot battalions.",
    [LIST_FR, DR_NOTE, DR_VI_NOTE,
     "Coehorn's four regiments, where the list's brigade takes three, and the division's two foot batteries, where it allows "
     "one, show as historical departures."])
DR_FRIEDERICHS["brigades"][1]["commander"] = {"name": "Gén. de Brigade Bachelet"}
DR_FRIEDERICHS["brigades"][1]["name"] = "Bachelet's Brigade"

DR_NORMANN = again(
    ML_NORMANN, "dresden-normann", "Marmont's corps cavalry, the 2nd and 4th Württemberg Chevau-légers, with Marmont in the centre on the 27th.",
    [LIST_WT, DR_NOTE, "Each regiment had four squadrons. Nafziger gives the brigade the 3rd Württemberg Horse Battery, of four "
     "6-pdrs and two 7-pdr howitzers.", "Cavalry with no infantry brigade to allow it shows as a historical departure."])
DR_NORMANN["brigades"][0]["units"].append(u("wt-horse-arty", "3rd Württemberg Horse Battery"))

# --- Saint-Cyr's XIV Corps, the garrison

DR_XIV = ("Saint-Cyr's corps had held Dresden alone until the Emperor came, in the redoubts and the walled gardens of the "
          "suburbs, and took the allied assault of the afternoon of the 26th. ")


def stcyr(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, FR, name, formation, "French", DR_XIV + summary, brigades, command=[cmd("fr-div-cmd", commander)],
                 notes=[LIST_FR, DR_NOTE, "Its battalions were young conscripts of the classes of 1813 and 1814, many of them "
                        "in provisional demi-brigades of two depot battalions; they are rated as ordinary Line."] + list(notes))


DR_CLAPAREDE = stcyr(
    "dresden-claparede", "Claparède's Division", "43rd Division, XIV Corps (Saint-Cyr)",
    "On the 27th the corps attacked the allied right with the Young Guard, round Strehlen and Leubnitz.",
    [bde("fr-infantry-brigade", "Godard's Brigade", "Gén. de Brigade Godard",
         regiments=[bn_list("fr-light-infantry", "27th Léger", ["2", "3"]), bn_list("fr-light-infantry", "29th Léger", ["3"]),
                    bn_list("fr-line-infantry", "100th Line", ["2", "3", "4"])]),
     bde("fr-infantry-brigade", "Butrand's Brigade", "Gén. de Brigade Butrand",
         regiments=[bn_list("fr-line-infantry", "45th Line", ["2", "3"]), bn_list("fr-line-infantry", "65th Line", ["3"]),
                    bn_list("fr-line-infantry", "103rd Line", ["2", "4"]), provisional("21st Provisional Demi-brigade", ["2/59th Line", "3/94th Line"])]),
     foot("2/7th Foot Artillery", "4/6th Foot Artillery"),
     bde("fr-artillery-brigade", "XIV Corps Reserve Artillery",
         units=[u("fr-heavy-foot-arty", "15/7th Foot Artillery (12-pdrs)"), u("fr-heavy-foot-arty", "5/6th Foot Artillery (12-pdrs)"),
                u("fr-horse-arty", "5/2nd Horse Artillery")])],
    "Gén. de Division Claparède",
    ["Saint-Cyr's corps reserve is with this division: two 12-pdr batteries and one of its two horse batteries.",
     "Two light regiments, where the list allows one in a division, four regiments in Butrand's brigade, "
     "where it takes three, two foot batteries, where it allows one, and two 12-pdr batteries and a horse battery with no "
     "cavalry, show as historical departures."])
DR_CLAPAREDE["missing"] = [{"name": "3/6th Horse Artillery", "reason": "The corps reserve's second horse battery, more than the list takes."}]

DR_BERTHEZENE = stcyr(
    "dresden-berthezene", "Berthezène's Division", "44th Division, XIV Corps (Saint-Cyr)", "",
    [bde("fr-infantry-brigade", "Paillard's Brigade", "Gén. de Brigade Paillard",
         regiments=[bn_list("fr-light-infantry", "8th Léger", ["1", "3"]), bn_list("fr-line-infantry", "64th Line", ["3", "4"]),
                    provisional("34th Provisional Demi-brigade", ["2/16th Léger", "1/18th Léger"], True)]),
     bde("fr-infantry-brigade", "Letellier's Brigade", "Gén. de Brigade Letellier",
         regiments=[provisional("19th Provisional Demi-brigade", ["2/50th Line", "2/75th Line"]),
                    provisional("Provisional Demi-brigade (24th and 39th)", ["3/24th Line", "3/39th Line"]),
                    provisional("Provisional Demi-brigade (54th and 95th)", ["3/54th Line", "3/95th Line"])]),
     foot("4/1st Foot Artillery", "15/7th Foot Artillery")],
    "Gén. de Division Berthezène",
    ["Nafziger doesn't number two of Letellier's demi-brigades; they're named here for their battalions. He lists the 15/7th Foot "
     "Artillery both with this division and in the corps reserve.",
     "Two light regiments in Paillard's brigade and the division's two foot batteries show as historical departures."])

DR_RAZOUT = stcyr(
    "dresden-razout", "Razout's Division", "45th Division, XIV Corps (Saint-Cyr)", "",
    [bde("fr-infantry-brigade", "Goguet's Brigade", "Gén. de Brigade Goguet",
         regiments=[bn_list("fr-light-infantry", "6th Léger", ["3"]), provisional("26th Provisional Demi-brigade", ["3/5th Line", "3/11th Line"]),
                    provisional("Provisional Demi-brigade (8th and 28th)", ["3/8th Line", "2/28th Line"])]),
     bde("fr-infantry-brigade", "d'Esclevin's Brigade", "Gén. de Brigade d'Esclevin",
         regiments=[provisional("Provisional Demi-brigade (32nd and 58th)", ["4/32nd Line", "4/58th Line"]),
                    provisional("7th Provisional Demi-brigade", ["3/79th Line", "6/81st Line"]),
                    provisional("18th Provisional Demi-brigade", ["6/34th Line", "3/69th Line"]), bn_list("fr-line-infantry", "60th Line", ["4"])]),
     foot("21/5th Foot Artillery")],
    "Gén. de Division Razout",
    ["Nafziger doesn't number two of the demi-brigades; they're named here for their battalions.",
     "d'Esclevin's four regiments, where the list's brigade takes three, show as a historical departure."])

DR_PAJOL = force(
    "dresden-pajol", FR, "Pajol's Cavalry", "10th Light Cavalry Division, XIV Corps (Saint-Cyr)", "French",
    "Saint-Cyr's cavalry, which rode with Victor and Murat against the cut-off Austrian left on the 27th.",
    [bde("fr-light-cavalry-brigade", "Jacquet's Brigade", "Gén. de Brigade Jacquet",
         units=[u("fr-hussar-regt", "14th Hussars"), u("fr-chasseur-a-cheval", "2nd Italian Chasseurs à Cheval")]),
     bde("fr-light-cavalry-brigade", "Stedmann's Brigade", "Gén. de Brigade Stedmann", units=[u("fr-lancer", "7th Chevau-légers Lanciers")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "3/6th Horse Artillery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division Pajol")],
    notes=[LIST_FR, DR_NOTE, "Each regiment had four squadrons. The chevau-légers lanciers are the list's Lancers, and the Italian chasseurs its Chasseurs à Cheval.",
           "The horse battery is one of the two of Saint-Cyr's reserve.", CAV_ONLY])

# --- Murat's cavalry

DR_MURAT = ("Latour-Maubourg's corps rode with Murat on the 27th against the Austrian left, cut off beyond the flooded "
            "Weisseritz. In the rain the Austrian infantry's muskets would not fire, and battalion after battalion was ridden "
            "down or laid down its arms. ")

DR_CHASTEL = force(
    "dresden-chastel", FR, "Chastel's Light Cavalry", "3rd Light Cavalry Division, I Cavalry Corps (Latour-Maubourg)", "French",
    "The chasseurs of Latour-Maubourg's corps. " + DR_MURAT.strip(),
    [bde("fr-light-cavalry-brigade", "Vallin's Brigade", "Gén. de Brigade Vallin",
         units=[u("fr-chasseur-a-cheval", "1st Chasseurs à Cheval"), u("fr-chasseur-a-cheval", "19th Chasseurs à Cheval")]),
     bde("fr-light-cavalry-brigade", "Van Merlen's Brigade", "Gén. de Brigade Van Merlen",
         units=[u("fr-chasseur-a-cheval", "8th Chasseurs à Cheval"), u("fr-chasseur-a-cheval", "9th Chasseurs à Cheval"),
                u("fr-chasseur-a-cheval", "25th Chasseurs à Cheval")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "3/1st Horse Artillery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division Chastel")],
    notes=[LIST_FR, DR_NOTE, "Regiments of two to four squadrons. The corps' horse batteries are one with each division here.", CAV_ONLY])

DR_BORDESOULLE = force(
    "dresden-bordesoulle", FR, "Bordesoulle's Cuirassiers", "1st Heavy Cavalry Division, I Cavalry Corps (Latour-Maubourg)", "French",
    "The cuirassiers of Latour-Maubourg's corps. One Austrian division stood in square and refused to surrender to them "
    "until Bordesoulle brought up six guns to within thirty paces. " + DR_MURAT.strip(),
    [bde("fr-heavy-cavalry-brigade", "Berckheim's Brigade", "Gén. de Brigade Berckheim",
         units=[u("fr-cuirassier", "2nd Cuirassiers"), u("fr-cuirassier", "3rd Cuirassiers"), u("fr-cuirassier", "6th Cuirassiers")]),
     bde("fr-heavy-cavalry-brigade", "Bessières's Brigade", "Gén. de Brigade Bessières",
         units=[u("fr-cuirassier", "9th Cuirassiers"), u("fr-cuirassier", "11th Cuirassiers"), u("fr-cuirassier", "12th Cuirassiers")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "6/3rd Horse Artillery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division Bordesoulle")],
    notes=[LIST_FR, DR_NOTE, "Regiments of two or three squadrons.",
           "Lessing's Saxon cuirassiers, the division's third brigade, are a force of their own from the Saxon list.", CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

DR_LESSING = force(
    "dresden-lessing", SAX, "Lessing's Saxon Cuirassiers", "3rd Brigade, 1st Heavy Cavalry Division (Bordesoulle), I Cavalry Corps", "French",
    "The two Saxon heavy regiments of four squadrons each, which rode with Bordesoulle's French cuirassiers against the "
    "Austrian left on the 27th.",
    [bde("sax-cavalry-reserve", "Lessing's Brigade", "Gen-Maj von Lessing",
         units=[u("sax-garde-du-corps", "Garde du Corps"), u("sax-cuirassier", "Zastrow Cuirassiers"), u("sax-horse-arty", "4th Saxon Horse Battery")])],
    command=[cmd("sax-div-cmd", "Gen-Maj von Lessing")],
    notes=[LIST_SAX, DR_NOTE, "The 4th Saxon Horse Battery is one of the corps' horse batteries.",
           "Cavalry with no infantry brigade to allow it shows as a historical departure."])

DR_DOUMERC = force(
    "dresden-doumerc", FR, "Doumerc's Heavy Cavalry", "3rd Heavy Cavalry Division, I Cavalry Corps (Latour-Maubourg)", "French",
    "Cuirassiers and dragoons of Latour-Maubourg's corps. " + DR_MURAT.strip(),
    [bde("fr-heavy-cavalry-brigade", "d'Audenarde's Brigade", "Gén. de Brigade d'Audenarde",
         units=[u("fr-cuirassier", "4th Cuirassiers"), u("fr-cuirassier", "7th Cuirassiers"), u("fr-cuirassier", "14th Cuirassiers"),
                u("fr-dragoon", "Italian Napoleon Dragoons")]),
     bde("fr-heavy-cavalry-brigade", "Reiset's Brigade", "Gén. de Brigade Reiset",
         units=[u("fr-dragoon", "7th Dragoons"), u("fr-dragoon", "23rd Dragoons"), u("fr-dragoon", "28th Dragoons"), u("fr-dragoon", "30th Dragoons")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "1/4th Horse Artillery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division Doumerc")],
    notes=[LIST_FR, DR_NOTE, "Regiments of two to four squadrons; the Italian Napoleon Dragoons, four, are the list's Dragoons.",
           "Two heavy brigades, where the list allows one for each two infantry brigades, four regiments in each, where it takes "
           "three, and dragoons with cuirassiers in d'Audenarde's, where it takes one or the other, show as historical departures.", CAV_ONLY])
DR_DOUMERC["missing"] = [{"name": "1/6th Horse Artillery and the 1st Westphalian Horse Battery",
                          "reason": "The rest of the corps' horse artillery, more than the list takes."}]

DR_LHERITIER = force(
    "dresden-lheritier", FR, "L'Héritier's Cavalry", "V Cavalry Corps (Milhaud)", "French",
    "Three thousand horsemen, squadrons of ten regiments of dragoons and two of chasseurs, with Murat on the 27th.",
    [bde("fr-light-cavalry-brigade", "Klicky's Brigade", "Gén. de Brigade Klicky",
         units=[u("fr-chasseur-a-cheval", "14th Chasseurs à Cheval", **SMALL), u("fr-chasseur-a-cheval", "26th Chasseurs à Cheval", **SMALL)]),
     bde("fr-heavy-cavalry-brigade", "Collaert's Dragoons", "Gén. de Brigade Collaert",
         units=[u("fr-dragoon", "2nd and 6th Dragoons"), u("fr-dragoon", "11th Dragoons"), u("fr-dragoon", "13th and 15th Dragoons")]),
     bde("fr-heavy-cavalry-brigade", "Lamotte's Dragoons", "Gén. de Brigade Lamotte",
         units=[u("fr-dragoon", "18th, 19th and 20th Dragoons"), u("fr-dragoon", "22nd and 25th Dragoons")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "5/2nd Horse Artillery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division L'Héritier")],
    notes=[LIST_FR, DR_NOTE,
           "The corps was eighteen squadrons, of 30 to 280 men each: Nafziger gives each regiment one or two. Squadrons of the "
           "same brigade are put together here as units of about three hundred, and Klicky's chasseurs, about 250 men a "
           "regiment, take the list's Small upgrade.",
           "Nafziger gives both dragoon divisions to brigade generals, Collaert and Lamotte, and doesn't name the brigades' own commanders.",
           CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

# --- The allies: the Austrians

DR_HOMBURG = "With the Austrian right under the Prince of Hessen-Homburg, which attacked the southern suburbs on the 26th. "
DR_GYULAI = ("With Gyulai's command on the Austrian left. On the 27th the flooded Weisseritz cut it off from the rest of the "
             "army, and Murat's cavalry and Victor's infantry fell on it in the rain. ")
DR_KLENAU = ("Klenau's corps came up on the far left on the 27th, beyond the Weisseritz, where Murat's cavalry fell on it. ")
LIST_AU_DR = LIST_AU
AU_BDE = "Its brigade batteries are one with each brigade."


def austrian(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, AU, name, formation, "Austrian", summary, brigades, command=[cmd("at-inf-div-cmd", commander)],
                 notes=[LIST_AU_DR, DR_AL_NOTE] + list(notes))


DR_M_LIECHTENSTEIN = austrian(
    "dresden-m-liechtenstein", "Moritz Liechtenstein's Light Division", "1st Light Division, Austrian Right (Hessen-Homburg)",
    "Jäger, Grenzers and chevau-légers covering the Austrian line. " + DR_HOMBURG.strip(),
    [bde("at-advanced-guard-brigade", "Hardegg's Brigade", "Gen-Maj Hardegg",
         units=[u("at-jager", "1st Jäger Battalion"), u("at-jager", "2nd Jäger Battalion"), u("at-chevauleger", "Kaiser Chevau-légers (CL 1)"),
                u("at-cavalry-arty", "Cavalry Battery")]),
     bde("at-advanced-guard-brigade", "Scheither's Brigade", "Gen-Maj Scheither",
         units=[u("at-jager", "7th Jäger Battalion"), u("at-grenz", "I/Broder Grenz (IR 7)"), u("at-chevauleger", "Vincent Chevau-légers (CL 4)"),
                u("at-cavalry-arty", "Cavalry Battery")])],
    "FML Prince Moritz Liechtenstein",
    ["Each chevau-léger regiment had six squadrons. The division's two 6-pdr cavalry batteries are one with each brigade.",
     "Two advanced guard brigades with no line infantry brigade to allow them, and a Grenz battalion with no line battalions, show as historical departures."])

DR_COLLOREDO = austrian(
    "dresden-colloredo", "Colloredo's Division", "1st Line Division, Austrian Right (Hessen-Homburg)",
    "Colloredo's regiments drove the French out of a lunette on the 26th, but were stopped at a garden wall beyond it. " + DR_HOMBURG.strip(),
    [au_bde("Chiesa's Brigade", "Gen-Maj Chiesa", [au("Froon Infantry (IR 54)", 2), au("Devaux Infantry (IR 25)", 2)]),
     au_bde("Drechsel's Brigade", "Gen-Maj Drechsel", [au("Argenteau Infantry (IR 35)", 2), au("Erbach Infantry (IR 42)", 2)]),
     au_bde("Andrassy's Brigade", "Gen-Maj Andrassy", [au("de Ligne Infantry (IR 30)", 3), au("Czartoryski Infantry (IR 9)", 2)])],
    "FML Count Colloredo-Mansfeld",
    ["Nafziger's Dresden return gives the division no artillery; his Kulm return gives it three brigade batteries, one with each brigade here.",
     "The de Ligne regiment's three battalions, where the list takes two, and three brigade batteries, where it allows one "
     "for each six line battalions, show as historical departures."])

DR_CIVALART = austrian(
    "dresden-civalart", "Civalart's Division", "3rd Line Division, Austrian Right (Hessen-Homburg)", DR_HOMBURG,
    [au_bde("Quasdanovich's Brigade", "Gen-Maj Quasdanovich", [au("Albert Gyulai Infantry (IR 21)", 2), au("Reuss-Plauen Infantry (IR 17)", 2)]),
     au_bde("Giffing's Brigade", "Gen-Maj Giffing", [au("Strauch Infantry (IR 24)", 2), au("Bellegarde Infantry (IR 44)", 2)]),
     au_bde("Reichlin-Meldegg's Brigade", "Gen-Maj Reichlin-Meldegg",
            [au("Weidenfeld Infantry (IR 37)", 2, True), au("Ignaz Gyulai Infantry (IR 60)", 2, True)])],
    "FML Count Civalart",
    [AU_BDE, "The Weidenfeld and Ignaz Gyulai regiments, recruited in Hungary, are the list's Hungarian infantry.", "Three brigade batteries, where the list allows one for each six line battalions, show as a historical departure."])

DR_CHASTELER = austrian(
    "dresden-chasteler", "Chasteler's Grenadiers", "1st Reserve Division, Austrian Right (Hessen-Homburg)",
    "The Austrian grenadiers, behind the right wing's attack on the 26th.",
    [bde("at-grenadier-brigade", "Koller's Brigade", "Gen-Maj Baron Koller",
         units=[u("at-grenadier", f"{n} Grenadier Battalion") for n in ("Czarnotzky", "Obermeyer", "Berger", "Oklopsia")] + [u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")]),
     bde("at-grenadier-brigade", "Murray's Brigade", "Gen-Maj Count Murray",
         units=[u("at-grenadier", f"{n} Grenadier Battalion") for n in ("Habinay", "Portner", "Fischer", "Rüber")] + [u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")])],
    "FML Marquis Chasteler",
    ["Eight grenadier battalions of 500 to 800 men, each named for its commander.",
     "Two grenadier brigades with no line infantry brigade to allow them, and their brigade batteries, show as historical departures."])

DR_BIANCHI = force(
    "dresden-bianchi", AU, "Bianchi's Division", "2nd Reserve Division, Austrian Right (Hessen-Homburg)", "Austrian",
    "Bianchi's Hungarian regiments, in reserve behind the right wing on the 26th.",
    [au_bde("Philipp of Hessen-Homburg's Brigade", "Gen-Maj Prince Philipp of Hessen-Homburg",
            [au("Hiller Infantry (IR 2)", 2, True), au("Hieronymus Colloredo Infantry (IR 33)", 2, True)]),
     au_bde("Mariassy's Brigade", "Gen-Maj Mariassy", [au("Simbschen Infantry (IR 48)", 2, True), au("Hessen-Homburg Infantry (IR 19)", 2, True)]),
     au_bde("Quallenberg's Brigade", "Gen-Maj Quallenberg", [au("Esterházy Infantry (IR 32)", 2, True), au("Davidovich Infantry (IR 34)", 2, True)])],
    command=[{"unit": "at-cmd-bianchi"}],
    notes=[LIST_AU_DR, DR_AL_NOTE, "Bianchi is the book's named commander.", AU_BDE,
           "All six regiments were recruited in Hungary, and are the list's Hungarian infantry.",
           "Hungarian regiments only, where the list wants as many German, and three brigade batteries, where it allows one for "
           "each six line battalions, show as historical departures."])

DR_NOSTITZ = austrian(
    "dresden-nostitz", "Nostitz's Cuirassiers", "1st Cavalry Division, Austrian Right (Hessen-Homburg)",
    "The Austrian heavy horse of the right wing.",
    [bde("at-heavy-cavalry-brigade", "Rothkirch's Brigade", "Gen-Maj Rothkirch",
         units=[u("at-cuirassier", "Erbprinz Franz Cuirassiers (CR 2)"), u("at-cuirassier", "Kronprinz Ferdinand Cuirassiers (CR 4)")]),
     bde("at-heavy-cavalry-brigade", "Kroyher's Brigade", "Gen-Maj Kroyher",
         units=[u("at-cuirassier", "Hohenzollern Cuirassiers (CR 8)"), u("at-cuirassier", "Sommariva Cuirassiers (CR 5)")])],
    "FML Count Nostitz",
    ["Each regiment had four squadrons of about 600 men.", "Two heavy brigades with no line infantry brigade to allow them show as a historical departure."])

DR_SCHNELLER = austrian(
    "dresden-schneller", "Schneller's Light Cavalry", "3rd Cavalry Division, Austrian Right (Hessen-Homburg)",
    "The right wing's light horse.",
    [bde("at-light-cavalry-brigade", "Sechmeister's Brigade", "Gen-Maj Sechmeister",
         units=[u("at-chevauleger", "O'Reilly Chevau-légers (CL 3)"), u("at-chevauleger", "Hohenzollern Chevau-légers (CL 2)")]),
     bde("at-light-cavalry-brigade", "Gustav of Hessen-Homburg's Brigade", "Gen-Maj Prince Gustav of Hessen-Homburg",
         units=[u("at-hussar", "Kienmayer Hussars (HR 8)"), u("at-hussar", "Hessen-Homburg Hussars (HR 4)")])],
    "FML Schneller",
    ["The chevau-léger regiments had four and five squadrons, the hussars six. Nafziger's name for the first brigade's commander is hard to read.",
     "Two light cavalry brigades with no line infantry brigade to allow them show as a historical departure."])

DR_WEISSENWOLF = austrian(
    "dresden-weissenwolf", "Weissenwolf's Division", "2nd Line Division, Austrian Left (Gyulai)", DR_GYULAI,
    [au_bde("Czollich's Brigade", "Gen-Maj Czollich", [au("Kottulinsky Infantry (IR 41)", 3), au("Kaiser Infantry (IR 1)", 3)], battery=False),
     au_bde("Grimmer's Brigade", "Gen-Maj Grimmer", [au("Kollowrat Infantry (IR 36)", 2), au("Fröhlich Infantry (IR 28)", 2)]),
     au_bde("Herzogenberg's Brigade", "Gen-Maj Herzogenberg", [au("Würzburg Infantry (IR 7)", 2), au("Archduke Ludwig Infantry (IR 8)", 2)])],
    "FML Weissenwolf",
    ["Nafziger gives brigade batteries to Grimmer's and Herzogenberg's brigades only.",
     "Czollich's two regiments of three battalions, where the list takes two, show as a historical departure."])

DR_A_LIECHTENSTEIN = austrian(
    "dresden-a-liechtenstein", "Alois Liechtenstein's Division", "4th Line Division, Austrian Left (Gyulai)", DR_GYULAI,
    [au_bde("Seethal's Brigade", "Gen-Maj Seethal", [au("Kaunitz Infantry (IR 20)", 2), au("Wenzel Colloredo Infantry (IR 56)", 2)]),
     au_bde("Mecsery's Brigade", "Gen-Maj Mecsery", [au("Vogelsang Infantry (IR 47)", 2), au("Reuss-Greiz Infantry (IR 18)", 2)]),
     au_bde("Mumb's Brigade", "Gen-Maj Mumb von Mühlheim", [au("Archduke Rainer Infantry (IR 11)", 2), au("Lusignan Infantry (IR 16)", 2)])],
    "FML Prince Alois Liechtenstein", [AU_BDE, "Three brigade batteries, where the list allows one for each six line battalions, show as a historical departure."])

DR_CRENNEVILLE = austrian(
    "dresden-crenneville", "Crenneville's Division", "3rd Reserve Division, Austrian Left (Gyulai)", DR_GYULAI,
    [bde("at-advanced-guard-brigade", "Greth's Brigade", "Gen-Maj Greth",
         units=[u("at-grenz", "I/Walachian-Illyrian Grenz (IR 13)"), u("at-grenz", "I/Gradiska Grenz (IR 8)"), u("at-grenz", "I/German-Banat Grenz (IR 12)"),
                u("at-grenz", "I/Warasdin-Kreuz Grenz (IR 5)"), u("at-grenz", "I/Warasdin-St George Grenz (IR 6)"), u("at-3pdr-brigade-battery", "3-pdr Brigade Battery")]),
     bde("at-light-cavalry-brigade", "Haecht's Brigade", "Gen-Maj Haecht",
         units=[u("at-chevauleger", "Klenau Chevau-légers (CL 5)"), u("at-chevauleger", "Rosenberg Chevau-légers (CL 6)")])],
    "FML Count Crenneville",
    ["Five Grenz battalions of 750 to 1,250 men, the list's Grenzers; each chevau-léger regiment had six squadrons.",
     "Five Grenz battalions in one brigade, where the list's advanced guard brigade takes fewer, and its light cavalry brigade "
     "with no line infantry brigade to allow it, show as historical departures."])

DR_LEDERER = austrian(
    "dresden-lederer", "Lederer's Cavalry", "2nd Cavalry Division, Austrian Left (Gyulai)", DR_GYULAI,
    [bde("at-heavy-cavalry-brigade", "Desfours's Brigade", "Gen-Maj Desfours",
         units=[u("at-cuirassier", "Kaiser Cuirassiers (CR 1)"), u("at-dragoon", "Archduke Johann Dragoons (DR 1)")]),
     bde("at-heavy-cavalry-brigade", "Raigecourt's Brigade", "Gen-Maj Raigecourt",
         units=[u("at-dragoon", "Levenehr Dragoons (DR 3)"), u("at-dragoon", "Riesch Dragoons (DR 6)")])],
    "FML Baron Lederer",
    ["Regiments of four squadrons, and the Riesch Dragoons six.",
     "Two heavy brigades with no line infantry brigade to allow them, and cuirassiers with dragoons in Desfours's, where the "
     "list takes one or the other, show as historical departures."])

DR_MESKO = austrian(
    "dresden-mesko", "Mesko's Light Division", "3rd Light Division, Klenau's Corps",
    "The division on the extreme left of the allied army, which was surrounded by Murat's cavalry on the 27th and forced to "
    "surrender; Mesko was wounded. " + DR_KLENAU.strip(),
    [bde("at-advanced-guard-brigade", "Paumgarten's Brigade", "Gen-Maj Paumgarten",
         units=[u("at-grenz", "I/1st Walachian Grenz (IR 16)"), u("at-grenz", "II/German-Banat Grenz (IR 12)"),
                u("at-grenz", "II/Walachian-Illyrian Grenz (IR 13)"), u("at-hussar", "Palatinal Hussars (HR 12)"),
                u("at-3pdr-brigade-battery", "3-pdr Brigade Battery")]),
     au_bde("Szecsen's Brigade", "Gen-Maj Szecsen", [au("Beaulieu Infantry (IR 58)", 3)])],
    "FML Mesko",
    ["Nafziger lists the Archduke Ferdinand Hussars with Szecsen's brigade; they're its light cavalry brigade's here.",
     "One line brigade, where the list wants two for the force's size, the Beaulieu regiment's three battalions, where it "
     "takes two, three Grenz battalions in a brigade, where it takes two and wants line battalions for them, and a brigade "
     "battery with three line battalions, where it wants six, show as historical departures."])
DR_MESKO["brigades"].append(bde("at-light-cavalry-brigade", "Szecsen's Hussars", units=[u("at-hussar", "Archduke Ferdinand Hussars (HR 3)")]))

DR_MAYER = austrian(
    "dresden-mayer", "Mayer's Division", "1st Line Division, Klenau's Corps", DR_KLENAU,
    [au_bde("Haugwitz's Brigade", "Gen-Maj Haugwitz", [au("Alois Liechtenstein Infantry (IR 12)", 3), au("Koburg Infantry (IR 22)", 2)]),
     au_bde("de Best's Brigade", "Gen-Maj de Best", [au("Archduke Karl Infantry (IR 3)", 2), au("Kerpen Infantry (IR 49)", 2)]),
     au_bde("Czerwenka's Brigade", "Gen-Maj Czerwenka", [au("Saint-Julien Infantry (IR 61)", 2, True), au("Vacquant Infantry (IR 62)", 2, True)])],
    "FML Mayer",
    [AU_BDE, "The Saint-Julien and Vacquant regiments, recruited in Hungary, are the list's Hungarian infantry.",
     "The Alois Liechtenstein regiment's three battalions, where the list takes two, and three brigade batteries, where it "
     "allows one for each six line battalions, show as historical departures."])

DR_HOHENLOHE = austrian(
    "dresden-hohenlohe", "Hohenlohe-Bartenstein's Division", "2nd Line Division, Klenau's Corps", DR_KLENAU,
    [au_bde("Schäffer's Brigade", "Gen-Maj Schäffer", [au("Joseph Colloredo Infantry (IR 57)", 2), au("Zach Infantry (IR 15)", 2)]),
     au_bde("Splényi's Brigade", "Gen-Maj Splényi", [au("Württemberg Infantry (IR 40)", 2), au("Lindenau Infantry (IR 29)", 2)]),
     bde("at-heavy-cavalry-brigade", "Kuttalek's Brigade", "Gen-Maj Kuttalek",
         units=[u("at-cuirassier", "Albert Cuirassiers (CR 3)"), u("at-cuirassier", "Lothringen Cuirassiers (CR 7)")])],
    "FML Prince Hohenlohe-Bartenstein",
    [AU_BDE, "Kuttalek's cuirassiers, the corps' cavalry division, are with this division here.",
     "Two brigade batteries with eight line battalions, where the list allows one for each six, show as a historical departure."])

# --- The Russians

DR_WITT = "With Wittgenstein's Russians on the allied right, between the Elbe and the Great Garden. "

DR_ROTH = force(
    "dresden-roth", RU, "Roth's Advance Guard", "Advance Guard, Russian right (Wittgenstein)", "Russian",
    DR_WITT + "The Jäger attacked towards the suburbs on the 26th and suffered heavily from the French guns; on the 27th, "
    "pressed by the Young Guard, they were driven back.",
    [ru_bde("ru-jager-brigade", "Roth's First Brigade", "", [jager("20th Jäger", 3), jager("21st Jäger", 1), jager("24th Jäger", 2)],
            units=[u("ru-light-arty", "Light Battery #6")]),
     ru_bde("ru-jager-brigade", "Roth's Second Brigade", "", [jager("25th Jäger", 2), jager("26th Jäger", 2)]),
     ru_bde("ru-infantry-brigade", "Selenginsk Infantry", "", [ru_regt("Selenginsk Infantry", 2)])],
    command=[cmd("ru-div-cmd", "Maj-Gen Roth")],
    notes=[LIST_RU, DR_AL_NOTE,
           "Nafziger gives the advance guard's regiments without brigades; they're split here into two Jäger brigades and the "
           "Selenginsk regiment.",
           "Two Jäger brigades, where the list allows one, and the 20th Jäger's three battalions, where it takes two, show as historical departures."])

DR_GORCHAKOV = force(
    "dresden-mezentsov", RU, "Mezentsov's Division", "5th Division, I Corps (Gorchakov)", "Russian",
    DR_WITT + "The one division of Gorchakov's corps at Dresden; Helfreich's was with Ostermann at Pirna.",
    [ru_bde("ru-infantry-brigade", "Lukov's Brigade", "Maj-Gen Lukov", [ru_regt("Perm Infantry", 2), ru_regt("Mogilev Infantry", 2)],
            units=[u("ru-position-arty", "Position Battery #3")]),
     ru_bde("ru-infantry-brigade", "Vlastov's Brigade", "Maj-Gen Vlastov", [ru_regt("Kaluga Infantry", 2), ru_regt("Sevsk Infantry", 2)],
            units=[u("ru-light-arty", "Light Battery #7")]),
     ru_bde("ru-jager-brigade", "23rd Jäger", "", [jager("23rd Jäger", 2)])],
    command=[cmd("ru-div-cmd", "Maj-Gen Mezentsov")],
    notes=[LIST_RU, DR_AL_NOTE,
           "Nafziger gives the 23rd Jäger to Lukov's brigade; they're a Jäger brigade of their own here, as the list takes them.",
           "A Jäger brigade of one regiment, where the list wants two, shows as a historical departure."])

DR_PAHLEN = force(
    "dresden-pahlen", RU, "Pahlen's Cavalry", "Cavalry Corps (Pahlen III), Russian right (Wittgenstein)", "Russian",
    DR_WITT + "Wittgenstein's cavalry.",
    [bde("ru-light-cavalry-brigade", "Lissanevich's Brigade", "Maj-Gen Lissanevich",
         units=[u("ru-uhlan", "Chuguev Uhlans (6 squadrons)"), u("ru-uhlan", "Serpukhov Uhlans (4 squadrons)"), u("ru-horse-arty", "Horse Battery #6")]),
     bde("ru-light-cavalry-brigade", "Rüdinger's Brigade", "Maj-Gen Rüdinger",
         units=[u("ru-hussar", "Grodno Hussars (6 squadrons)"), u("ru-hussar", "Sumy Hussars (7 squadrons)"), u("ru-horse-arty", "Horse Battery #7")]),
     bde("ru-light-cavalry-brigade", "Shufanov's Brigade", "Col Shufanov", units=[u("ru-hussar", "Lubny Hussars (4 squadrons)")]),
     bde("ru-cossack-brigade", "Pahlen's Cossacks",
         units=[u("ru-mounted-cossack", "Rebinin #2 Cossacks"), u("ru-mounted-cossack", "Yagodin #2 Cossacks"),
                u("ru-mounted-cossack", "Gorin #2 Cossacks"), u("ru-mounted-cossack", "Ilovaisky #10 Cossacks")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Count Pahlen")],
    notes=[LIST_RU, DR_AL_NOTE,
           "Nafziger lists Pahlen's corps after Eugen of Württemberg's, with Ostermann's detachment at Pirna; it is with "
           "Wittgenstein here, as his accounts of the battle have it. His Kulm return puts the Serpukhov Uhlans and Lubny "
           "Hussars with Knorring's cavalry there.",
           "Three light cavalry brigades and a Cossack brigade with no infantry brigade to allow them, and two uhlan regiments "
           "in Lissanevich's, where the list takes one, show as historical departures."])

DR_RAEVSKY = force(
    "dresden-raevsky", RU, "Raevsky's Grenadiers", "1st Grenadier Division, III (Grenadier) Corps (Raevsky)", "Russian",
    "The Russian grenadiers, in Barclay's reserve behind the allied centre.",
    [ru_bde("ru-grenadier-brigade", "Zvelikov's Brigade", "Maj-Gen Zvelikov", [gren("Ekaterinoslav Grenadiers"), gren("Count Arakcheyev Grenadiers")],
            units=[u("ru-position-arty", "Position Battery #33")]),
     ru_bde("ru-grenadier-brigade", "Acht's Brigade", "Col Acht", [gren("Tauride Grenadiers"), gren("St Petersburg Grenadiers")],
            units=[u("ru-light-arty", "Light Battery #14")]),
     ru_bde("ru-grenadier-brigade", "Yemelianov's Brigade", "Col Yemelianov", [gren("Pernau Grenadiers"), gren("Kexholm Grenadiers")])],
    command=[{"unit": "ru-cmd-raevsky"}],
    notes=[LIST_RU, DR_AL_NOTE, "Raevsky, the corps commander, is one of the book's named commanders; Choglokov commanded the division.",
           "Each regiment had two battalions of about six hundred men.",
           "Three grenadier brigades, where the list allows one, and grenadiers with no infantry brigade to allow them, show as "
           "historical departures."])

DR_UDOM = force(
    "dresden-udom", RU, "Udom's Guard Division", "2nd Guard Infantry Division, V (Guard) Corps", "Russian",
    "The Russian Guard's second division, in reserve behind the allied centre with the monarchs.",
    [bde("ru-guard-infantry-brigade", "Krishanovsky's Brigade", "Col Krishanovsky", units=[u("ru-guard-light-arty", "2nd Guard Light Battery")],
         regiments=[guard("Lithuania Guard", 3), guard("Finland Guard", 3)]),
     bde("ru-guard-infantry-brigade", "Sheltukhin's Brigade", "Maj-Gen Sheltukhin II",
         regiments=[guard("Life Guard Grenadiers", 2), guard("Pavlov Grenadiers", 2)])],
    command=[cmd("ru-div-cmd", "Maj-Gen Udom")],
    notes=[LIST_RU, DR_AL_NOTE,
           "The Life Guard and Pavlov Grenadiers, raised to the Guard in 1813, are the list's Life Guard infantry.",
           "Guard brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, show "
           "as historical departures."])

DR_DEPRERADOVICH = force(
    "dresden-depreradovich", RU, "Depreradovich's Guard Cuirassiers", "1st Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian",
    "The Guard's heavy horse, in Barclay's reserve behind the allied centre.",
    [bde("ru-guard-heavy-cavalry-brigade", "Arsenyev's Brigade", "Maj-Gen Arsenyev",
         units=[u("ru-chevalier-guard", "Chevalier Guard (6 squadrons)"), u("ru-life-guard-horse", "Horse Guard (6 squadrons)")]),
     bde("ru-guard-heavy-cavalry-brigade", "Rosen's Brigade", "Maj-Gen Rosen",
         units=[u("ru-life-guard-cuirassier", "Leib Cuirassiers (3 squadrons)"), u("ru-guard-horse-arty", "1st Guard Horse Battery"),
                u("ru-guard-horse-arty", "2nd Guard Horse Battery")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Depreradovich")],
    notes=[LIST_RU, DR_AL_NOTE, "The Leib Cuirassiers, raised to the Guard in 1813, are the list's Life Guard Cuirassiers.",
           "Guard heavy brigades with no line brigades to allow them, the Guard making up more than a quarter of the force, and "
           "two horse batteries in a brigade, show as historical departures."])

DR_KRETOV = force(
    "dresden-kretov", RU, "Kretov's Cuirassiers", "2nd Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian",
    "Line cuirassiers in Barclay's reserve behind the allied centre.",
    [bde("ru-heavy-cavalry-brigade", "Leontiev's Brigade", "Maj-Gen Leontiev",
         units=[u("ru-cuirassier", "Glukhov Cuirassiers (5 squadrons)"), u("ru-cuirassier", "Pskov Cuirassiers (3 squadrons)")]),
     bde("ru-heavy-cavalry-brigade", "Karatiev's Brigade", "Maj-Gen Karatiev",
         units=[u("ru-cuirassier", "Astrakhan Cuirassiers (3 squadrons)"), u("ru-cuirassier", "Ekaterinoslav Cuirassiers (3 squadrons)")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Kretov")],
    notes=[LIST_RU, DR_AL_NOTE, "Its regiments were 350 to 620 strong.", "Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])

DR_DUKA = force(
    "dresden-duka", RU, "Duka's Cuirassiers", "3rd Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian",
    "Line cuirassiers in Barclay's reserve behind the allied centre.",
    [bde("ru-heavy-cavalry-brigade", "Gudovich's Brigade", "Maj-Gen Gudovich",
         units=[u("ru-cuirassier", "Military Order Cuirassiers (4 squadrons)"), u("ru-cuirassier", "Little Russia Cuirassiers (4 squadrons)")]),
     bde("ru-heavy-cavalry-brigade", "Levashov's Brigade", "Maj-Gen Levashov",
         units=[u("ru-cuirassier", "Novgorod Cuirassiers (4 squadrons)"), u("ru-cuirassier", "Starodub Cuirassiers (4 squadrons)")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Duka")],
    notes=[LIST_RU, DR_AL_NOTE, "Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])

DR_CHEVICH = force(
    "dresden-chevich", RU, "Chevich's Guard Light Cavalry", "Guard Light Cavalry Division, Reserve Cavalry (Golitsyn)", "Russian",
    "The Guard hussars and dragoons, with the Guard Cossacks, in the allied reserve.",
    [bde("ru-guard-light-cavalry-brigade", "Chalikov's Brigade", "Maj-Gen Chalikov",
         units=[u("ru-lg-hussar", "Guard Hussars (6 squadrons)"), u("ru-lg-dragoon", "Guard Dragoons (6 squadrons)")]),
     bde("ru-guard-light-cavalry-brigade", "Orlov-Denisov's Cossacks", "Maj-Gen Orlov-Denisov",
         units=[u("ru-life-guard-cossack", "Life Guard Cossacks (4 squadrons)")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Chevich")],
    notes=[LIST_RU, DR_AL_NOTE, "Guard light brigades with no line brigades to allow them, and the Guard making up more than a "
           "quarter of the force, show as historical departures."])

DR_ILOVAISKY = force(
    "dresden-ilovaisky", RU, "Ilovaisky's Cossacks", "Cossack Brigade, Reserve Cavalry", "Russian",
    "Don Cossacks with the allied reserve.",
    [bde("ru-cossack-brigade", "Ilovaisky's Brigade", "Maj-Gen Ilovaisky XII",
         units=[u("ru-mounted-cossack", "Ataman Cossacks"), u("ru-mounted-cossack", "Ilovaisky #12 Cossacks"), u("ru-mounted-cossack", "Rebrikov #3 Cossacks"),
                ])],
    command=[cmd("ru-div-cmd", "Maj-Gen Ilovaisky XII")],
    notes=[LIST_RU, DR_AL_NOTE, "A Cossack brigade with no infantry brigade to allow it shows as a historical departure."])
DR_ILOVAISKY["missing"] = [{"name": "1st Don Cossack Horse Battery", "reason": "Twelve guns with the brigade, which the list's Cossack brigade can't take."}]

# --- The Prussians

DR_KLEIST = force(
    "dresden-kleist", PR15, "Kleist's Corps", "II Corps, Army of Bohemia", "Prussian",
    "Kleist's Prussians attacked beside Wittgenstein's Russians on the 26th: Zieten's and Pirch's brigades took the Great "
    "Garden, but the columns that went on against the barrier of the suburb were shot back by the French batteries. On the "
    "27th Röder's cavalry was driven back with Roth's Russians, and the Prussian infantry fought for Strehlen and Leubnitz.",
    [pi("9th Brigade (Klüx)", "Gen-Maj von Klüx",
        [("1st West Prussian Infantry", [(M, "I/1st West Prussian Infantry"), (M, "II/1st West Prussian Infantry"), (F_, "F/1st West Prussian Infantry")]),
         ("6th Reserve Infantry", [(M, "I/6th Reserve Infantry"), (M, "II/6th Reserve Infantry"), (M, "III/6th Reserve Infantry")]),
         ("7th Silesian Landwehr", [(LW, f"{r}/7th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-schutzen", "Silesian Schützen (2nd company)"), u("pr15-hussar-attached", "Neumark Dragoons (1st and 3rd squadrons)"),
         u("pr15-mounted-landwehr-attached", "1st Silesian Landwehr Cavalry (1st and 2nd squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery #7")],
        sub="Lt-Col von Schmalensee"),
     pi("10th Brigade (Pirch)", "Gen-Maj von Pirch I",
        [("2nd West Prussian Infantry", [(M, "I/2nd West Prussian Infantry"), (M, "II/2nd West Prussian Infantry"), (F_, "F/2nd West Prussian Infantry")]),
         ("7th Reserve Infantry", [(M, "I/7th Reserve Infantry"), (M, "II/7th Reserve Infantry"), (M, "III/7th Reserve Infantry")]),
         ("9th Silesian Landwehr", [(LW, f"{r}/9th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-hussar-attached", "Neumark Dragoons (2nd and 4th squadrons)"),
         u("pr15-mounted-landwehr-attached", "1st Silesian Landwehr Cavalry (3rd and 4th squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery #8")],
        sub="Lt-Col von Jagow"),
     pi("11th Brigade (Zieten)", "Gen-Maj von Zieten",
        [("1st Silesian Infantry", [(M, "I/1st Silesian Infantry"), (M, "II/1st Silesian Infantry"), (F_, "F/1st Silesian Infantry")]),
         ("10th Reserve Infantry", [(M, "I/10th Reserve Infantry"), (M, "II/10th Reserve Infantry"), (M, "III/10th Reserve Infantry")]),
         ("8th Silesian Landwehr", [(LW, f"{r}/8th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-schutzen", "Silesian Schützen (3rd and 4th companies)"), u("pr15-hussar-attached", "1st Silesian Hussars"),
         u("pr15-mounted-landwehr-attached", "2nd Silesian Landwehr Cavalry (1st and 2nd squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery #9")],
        sub="Lt-Col von Carnall"),
     pi("12th Brigade (Prince August)", "Gen-Lt Prince August of Prussia",
        [("2nd Silesian Infantry", [(M, "I/2nd Silesian Infantry"), (M, "II/2nd Silesian Infantry"), (F_, "F/2nd Silesian Infantry")]),
         ("11th Reserve Infantry", [(M, "I/11th Reserve Infantry"), (M, "II/11th Reserve Infantry"), (M, "III/11th Reserve Infantry")]),
         ("10th Silesian Landwehr", [(LW, f"{r}/10th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-mounted-landwehr-attached", "2nd Silesian Landwehr Cavalry (3rd and 4th squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery #13")],
        sub="Lt-Col von Funck"),
     pc("Reserve Cavalry (Wrangel)", "Col von Wrangel",
        [u("pr15-dragoon", "East Prussian Cuirassiers"), u("pr15-dragoon", "Silesian Cuirassiers"), u("pr15-dragoon", "Brandenburg Cuirassiers"),
         u("pr15-horse-arty", "Horse Battery #7")]),
     pc("Reserve Cavalry (Laroche)", "Col Laroche von Starkenfels",
        [u("pr15-uhlan", "Silesian Uhlans"), u("pr15-hussar", "Silesian National Cavalry"), u("pr15-hussar", "2nd Silesian Hussars"),
         u("pr15-horse-arty", "Horse Battery #8")]),
     pc("Reserve Cavalry (Mutius)", "Col von Mutius",
        [u("pr15-mounted-landwehr", "7th Silesian Landwehr Cavalry"), u("pr15-mounted-landwehr", "8th Silesian Landwehr Cavalry")], landwehr=True),
     pres(u("pr15-heavy-arty", "12-pdr Foot Battery #3"), u("pr15-heavy-arty", "12-pdr Foot Battery #6"),
          u("pr15-foot-arty", "6-pdr Foot Battery #14"), u("pr15-foot-arty", "6-pdr Foot Battery #21"),
          u("pr15-horse-arty", "Horse Battery #9"), u("pr15-horse-arty", "Horse Battery #10"))],
    command=[cmd("pr15-corps-cmd", "Gen-Lt von Kleist")],
    notes=[PR_LIST, DR_AL_NOTE, PR_WHOLE, PR_SUB,
           "Each brigade was a regiment of line infantry, one of reserve and one of Silesian Landwehr, with its own cavalry and "
           "battery: the list's brigade, with Landwehr of four battalions where it takes three.",
           "The list has no cuirassiers: Wrangel's three cuirassier regiments are its Dragoons, its only heavy cavalry. The "
           "Neumark Dragoons, two squadrons with each of two brigades, are its attached Hussars, the only line cavalry it "
           "lets a brigade take.",
           "Röder commanded the reserve cavalry, of three brigades; Nafziger doesn't give which horse battery was with which.",
           "Reserve regiments of three battalions and Landwehr of four, where the list takes two and three, Schützen with two "
           "brigades, where it allows them with one, the Neumark Dragoons and Silesian Hussars attached to three brigades, where "
           "it allows one, three cuirassier regiments in Wrangel's brigade, where it takes two, a Landwehr and a line cavalry "
           "brigade together, and more reserve batteries than it takes, show as historical departures."])
DR_KLEIST["missing"] = [{"name": "7-pdr Howitzer Battery #1", "reason": "A battery of howitzers in the reserve artillery, which the list doesn't have."}]

DR_PR_GUARD = force(
    "dresden-prussian-guard", PR15, "The Prussian Guard", "Guard Brigade (Alvensleben) and Guard Cavalry (Werder), Allied Reserve", "Prussian",
    "The Prussian Guard, in the allied reserve behind the centre with the King.",
    [pi("Guard Brigade (Alvensleben)", "Lt-Col von Alvensleben",
        [("1st Foot Guards", [(M, "I/1st Foot Guards"), (M, "II/1st Foot Guards"), (F_, "F/1st Foot Guards")]),
         ("2nd Foot Guards", [(M, "I/2nd Foot Guards"), (M, "II/2nd Foot Guards"), (F_, "F/2nd Foot Guards")])],
        [u("pr15-schutzen", "Guard Jäger Battalion"), u("pr15-foot-arty", "Guard 6-pdr Foot Battery #4")]),
     pc("Guard Cavalry (Werder)", "Col von Werder",
        [u("pr15-dragoon", "Garde du Corps"), u("pr15-hussar", "Guard Light Cavalry"), u("pr15-horse-arty", "Guard Horse Battery #4")])],
    command=[cmd("pr15-corps-cmd", "Lt-Col von Alvensleben")],
    notes=[PR_LIST, DR_AL_NOTE,
           "The list has no Guard: the 1st and 2nd Foot Guards are its Musketeers and Fusiliers with its Veteran upgrade, the "
           "Guard Jäger its attached Schützen, the Garde du Corps its Dragoons and the Guard Light Cavalry its Hussars.",
           "A cavalry brigade with one infantry brigade, where the list wants more for it, and no Landwehr in the brigade show as historical departures."])

DR_SUMMARY = (
    "Schwarzenberg's Army of Bohemia, two hundred thousand strong, came down out of the mountains on Dresden, held by "
    "Saint-Cyr's corps alone. The monarchs debated through the morning of the 26th, while Napoleon, marching back from "
    "Silesia, reached the city with the Guard. The allied assault went in at three: the Austrians took a lunette and the "
    "Prussians the Great Garden, but at half past five the Young Guard counter-attacked on both flanks and drove them back. "
    "Victor's and Marmont's corps came up overnight in torrential rain. On the 27th the flooded Weisseritz cut the Austrian "
    "left off from the rest of the army; Murat fell on it with Latour-Maubourg's cuirassiers, and with muskets that would "
    "not fire in the rain whole battalions surrendered, Mesko's division among them. The allies lost nearly 40,000 men and "
    "fell back into Bohemia that night: Napoleon's last great victory in Germany.")

DRESDEN = battle(
    "dresden", "Dresden", "26–27 August 1813", DR_SUMMARY, [DR_FR, DR_AL, DR_WIKI],
    [DR_FRIANT, DR_DUMOUSTIER, DR_BARROIS, DR_DECOUZ, DR_ROGUET, DR_ORNANO, DR_LEFEBVRE, DR_WALTHER,
     DR_TESTE, DR_DUBRETON, DR_DUFOUR, DR_VIAL, DR_COMPANS, DR_LAGRANGE, DR_FRIEDERICHS, DR_NORMANN,
     DR_CLAPAREDE, DR_BERTHEZENE, DR_RAZOUT, DR_PAJOL, DR_CHASTEL, DR_BORDESOULLE, DR_LESSING, DR_DOUMERC, DR_LHERITIER,
     DR_M_LIECHTENSTEIN, DR_COLLOREDO, DR_CIVALART, DR_CHASTELER, DR_BIANCHI, DR_NOSTITZ, DR_SCHNELLER,
     DR_WEISSENWOLF, DR_A_LIECHTENSTEIN, DR_CRENNEVILLE, DR_LEDERER, DR_MESKO, DR_MAYER, DR_HOHENLOHE,
     DR_ROTH, DR_GORCHAKOV, DR_PAHLEN, DR_RAEVSKY, DR_UDOM, DR_DEPRERADOVICH, DR_KRETOV, DR_DUKA, DR_CHEVICH, DR_ILOVAISKY,
     DR_KLEIST, DR_PR_GUARD],
    [], alliances=(("Austrian", "Russian", "Prussian"),))


# ================================================================ Kulm, 29–30 August 1813

KU_FR = {"label": "French Forces, Battle of Kulm, 30 August 1813 (Nafziger Collection 813HHK)", "url": NAF + "813HHK.pdf"}
KU_AL = {"label": "Allied Forces at the Battle of Kulm, 30 August 1813 (Nafziger Collection 813HHD)", "url": NAF + "813HHD.pdf"}
KU_WIKI = wiki("Battle of Kulm", "Battle_of_Kulm")
KU_NOTE = ("After Nafziger's order of battle for Kulm, from Simon's history of the fighting between Teplitz and Pirna; its "
           "battalion numbers are from his return for Dresden.")
KU_AL_NOTE = "After Nafziger's order of battle for Kulm, from the Austrian war archives' history of the battle and Simon's."
KU_FRONT = ("Vandamme came down from the mountains on the 29th with his corps to cut the road the allies were retreating "
            "along from Dresden, and attacked Ostermann's Russians before Kulm. On the 30th, as he renewed the attack, Kleist's "
            "Prussians came over the hills behind him; attacked front and rear, the corps broke, and Vandamme was taken. ")


def vandamme(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, FR, name, formation, "French", (summary + " " if summary else "") + KU_FRONT.strip(), brigades, command=[cmd("fr-div-cmd", commander)],
                 notes=[LIST_FR, KU_NOTE] + list(notes))


KU_PHILIPPON = vandamme(
    "kulm-philippon", "Philippon's Division", "1st Division, I Corps (Vandamme)",
    "The leading division of Vandamme's own corps; Pouchelon, commanding its first brigade, was wounded.",
    [bde("fr-infantry-brigade", "Pouchelon's Brigade", "Gén. de Brigade Pouchelon",
         regiments=[bn_list("fr-light-infantry", "7th Léger", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "12th Line", ["1", "2", "3", "4"])]),
     bde("fr-infantry-brigade", "Fezensac's Brigade", "Gén. de Brigade Fezensac",
         regiments=[bn_list("fr-line-infantry", "17th Line", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "36th Line", ["3", "4"])]),
     foot("8/2nd Foot Artillery", "15/9th Foot Artillery"),
     bde("fr-artillery-brigade", "I Corps Reserve Artillery (Coisy)",
         units=[u("fr-heavy-foot-arty", "6/7th Foot Artillery (12-pdrs)"), u("fr-heavy-foot-arty", "9/8th Foot Artillery (12-pdrs)"),
                u("fr-horse-arty", "2/4th Horse Artillery")])],
    "Gén. de Division Philippon",
    ["Vandamme's corps reserve, two 12-pdr batteries and a horse battery, is with this division. Of his 84 guns, 82 were lost.",
     "Its two foot batteries, where the list allows one, two 12-pdr batteries, where it allows one for the division's "
     "battalions, and a horse battery with no cavalry to allow it, show as historical departures."])
KU_PHILIPPON["missing"] = [{"name": "5/6th Horse Artillery", "reason": "The corps reserve's second horse battery, more than the list takes."}]

KU_DUMONCEAU = vandamme(
    "kulm-dumonceau", "Dumonceau's Division", "2nd Division, I Corps (Vandamme)",
    "Vandamme's second division; Dunesme, commanding its first brigade, was killed.",
    [bde("fr-infantry-brigade", "Dunesme's Brigade", "Gén. de Brigade Dunesme",
         regiments=[bn_list("fr-light-infantry", "13th Léger", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "25th Line", ["1", "2", "3", "4"])]),
     bde("fr-infantry-brigade", "Doucet's Brigade", "Gén. de Brigade Doucet",
         regiments=[bn_list("fr-line-infantry", "57th Line", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "51st Line", ["3", "4"])]),
     foot("23/3rd Foot Artillery", "24/3rd Foot Artillery")],
    "Gén. de Division Dumonceau",
    ["The division's two foot batteries, where the list allows one, show as a historical departure."])

KU_QUIOT = vandamme(
    "kulm-quiot", "Quiot's Brigade", "2nd Brigade, 23rd Division, I Corps (Vandamme)",
    "The brigade of Teste's division that marched with Vandamme; Quiot was wounded and taken.",
    [bde("fr-infantry-brigade", "Quiot's Brigade", "Gén. de Brigade Quiot",
         regiments=[bn_list("fr-line-infantry", "85th Line", ["1", "2", "3", "4"]), bn_list("fr-line-infantry", "55th Line", ["3", "4"])]),
     foot("21/4th Foot Artillery")],
    "Gén. de Brigade Quiot",
    ["The brigade of Teste's division that went with Vandamme to Pirna; Teste's other brigade stayed at Dresden."])

KU_REUSS = vandamme(
    "kulm-reuss", "Reuss's Brigade", "Brigade of the 5th Division, II Corps, with Vandamme's advance guard",
    "A brigade of Victor's corps sent ahead with Vandamme's advance guard.",
    [bde("fr-infantry-brigade", "Reuss's Brigade", "Gén. de Brigade Revest",
         regiments=[bn_list("fr-line-infantry", "46th Line", ["1", "2", "4"]), bn_list("fr-line-infantry", "72nd Line", ["1", "2", "4"])])],
    "Gén. de Brigade Prince Reuss",
    ["The brigade of Dufour's division of Victor's corps detached to Vandamme. Nafziger gives it as Prince Reuss's brigade, "
     "under Revest on the 30th."])

KU_MOUTON = vandamme(
    "kulm-mouton-duvernet", "Mouton-Duvernet's Division", "42nd Division, XIV Corps, with Vandamme's advance guard",
    "The division of Saint-Cyr's corps sent ahead with Vandamme's advance guard, its demi-brigades put together from depot battalions of conscripts.",
    [bde("fr-infantry-brigade", "Mouton-Duvernet's First Brigade",
         regiments=[provisional("4th Provisional Demi-brigade", ["3/28th Léger"], True), provisional("3rd Provisional Demi-brigade", ["4/10th Léger", "3/21st Léger"], True)]),
     bde("fr-infantry-brigade", "Creutzer's Brigade", "Gén. de Brigade Creutzer",
         regiments=[provisional("17th Provisional Demi-brigade", ["3/27th Line", "3/63rd Line"]),
                    provisional("16th Provisional Demi-brigade", ["4/40th Line", "3/43rd Line"]), bn_list("fr-line-infantry", "96th Line", ["2", "3"])]),
     foot("1/7th Foot Artillery", "9/7th Foot Artillery")],
    "Gén. de Division Mouton-Duvernet",
    ["The division of Saint-Cyr's corps sent to Vandamme. The 4th Provisional's other battalion, the 6/9th Léger, its "
     "22nd Provisional and the 76th Line were at Aussig, with Creutzer, whom Nafziger names there too.",
     "Two light demi-brigades, where the list allows one light regiment in a division, and its two foot batteries, where it "
     "allows one, show as historical departures."])

KU_CORBINEAU = force(
    "kulm-corbineau", FR, "Corbineau's Light Cavalry", "1st Light Cavalry Division, I Cavalry Corps", "French",
    "The light horse with Vandamme. On the 30th, as the corps broke, Corbineau's squadrons cut their way out through "
    "Kleist's Prussians on the Nollendorf road; Heimrodt was killed. " + KU_FRONT.strip(),
    [bde("fr-light-cavalry-brigade", "Montmarie's Brigade", "Gén. de Brigade Montmarie",
         units=[u("fr-lancer", "1st Chevau-légers Lanciers"), u("fr-lancer", "3rd Chevau-légers Lanciers"), u("fr-chasseur-a-cheval", "16th Chasseurs à Cheval")]),
     bde("fr-light-cavalry-brigade", "Heimrodt's Brigade", "Gén. de Brigade Heimrodt",
         units=[u("fr-lancer", "5th Chevau-légers Lanciers"), u("fr-lancer", "8th Chevau-légers Lanciers"), u("fr-chasseur-a-cheval", "1st Italian Chasseurs à Cheval")]),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "Horse Battery")])],
    command=[cmd("fr-div-cmd", "Gén. de Division Corbineau")],
    notes=[LIST_FR, KU_NOTE, "Regiments of two or three squadrons, and the Italian chasseurs four. The chevau-légers lanciers are the "
           "list's Lancers; Nafziger doesn't identify the horse battery.", CAV_ONLY])

KU_GOBRECHT = force(
    "kulm-gobrecht", FR, "Gobrecht's Light Cavalry", "21st Light Cavalry Brigade, I Corps (Vandamme)", "French",
    "Vandamme's corps cavalry. " + KU_FRONT.strip(),
    [bde("fr-light-cavalry-brigade", "Gobrecht's Brigade", "Gén. de Brigade Gobrecht",
         units=[u("fr-lancer", "9th Chevau-légers Lanciers"), u("fr-wurttemberg-horse-jager", "Anhalt Jäger zu Pferd")])],
    command=[cmd("fr-div-cmd", "Gén. de Brigade Gobrecht")],
    notes=[LIST_FR, KU_NOTE, "Two squadrons each. The Anhalt Jäger zu Pferd, of a Confederation duchy, are the list's Württemberg Jäger zu Pferd, its German light horse.",
           CAV_ONLY])

# --- The allies

KU_OSTERMANN = ("On the 29th Ostermann's Russians, the Guard among them, held the road to Teplitz before Kulm against "
                "Vandamme's attacks through the day; Ostermann lost an arm, and Yermolov took command. ")
KU_30TH = ("On the 30th the allied army coming down from the passes joined in the counter-attack, as Kleist came on the "
           "French rear. ")


def ru_kulm(f, id_, summary, notes=(), formation=None):
    return again(f, id_, summary, [LIST_RU, KU_AL_NOTE] + list(notes), formation)


KU_ROSEN = force(
    "kulm-rosen", RU, "Rosen's Guard Division", "1st Guard Infantry Division, V (Guard) Corps (Yermolov)", "Russian",
    "The Russian Guard's first division, which bore the brunt of the 29th and lost heavily. " + KU_OSTERMANN.strip(),
    [bde("ru-guard-infantry-brigade", "Potemkin's Brigade", "Maj-Gen Potemkin", units=[u("ru-guard-position-arty", "2nd Guard Position Battery")],
         regiments=[guard("Preobrazhensky Guard", 3), guard("Semenovsky Guard", 3)]),
     bde("ru-guard-infantry-brigade", "Krapovitsky's Brigade", "Maj-Gen Krapovitsky", units=[u("ru-guard-light-arty", "1st Guard Light Battery")],
         regiments=[guard("Izmailovsky Guard", 3), guard("Guard Jäger", 3, "ru-life-guard-jager")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Baron Rosen")],
    notes=[LIST_RU, KU_AL_NOTE,
           "Nafziger's Dresden return gives the division the Guard Equipage battalion, of about six hundred sailors, as well.",
           "Guard brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, show "
           "as historical departures."])
KU_ROSEN["missing"] = [{"name": "1st Guard Horse Battery", "reason": "Horse guns with the division, which the list's Guard infantry brigade can't take."}]

KU_UDOM = ru_kulm(DR_UDOM, "kulm-udom", "The Guard's second division, which came up with the army. " + KU_30TH.strip(),
                  ["The Life Guard and Pavlov Grenadiers, raised to the Guard in 1813, are the list's Life Guard infantry. Nafziger's "
                   "Kulm return gives the division no battery; the one here is from his Dresden return.",
                   "Guard brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, "
                   "show as historical departures."])
KU_UDOM["brigades"][0]["commander"] = {"name": "Maj-Gen Kryzhanovsky"}
KU_UDOM["brigades"][0]["name"] = "Kryzhanovsky's Brigade"

KU_RAEVSKY = force(
    "kulm-raevsky", RU, "Raevsky's Grenadiers", "1st Grenadier Division, III (Grenadier) Corps (Raevsky)", "Russian",
    "The grenadiers, who came up with Barclay's army. " + KU_30TH.strip(),
    [ru_bde("ru-grenadier-brigade", "Kniazhnin's Brigade", "Maj-Gen Kniazhnin", [gren("Count Arakcheyev Grenadiers"), gren("Ekaterinoslav Grenadiers")],
            units=[u("ru-position-arty", "Position Battery #33")]),
     ru_bde("ru-grenadier-brigade", "Acht's Brigade", "Col Acht", [gren("Tauride Grenadiers"), gren("St Petersburg Grenadiers")],
            units=[u("ru-light-arty", "Light Battery #14")]),
     ru_bde("ru-grenadier-brigade", "Yemelianov's Brigade", "Col Yemelianov", [gren("Kexholm Grenadiers"), gren("Pernau Grenadiers")])],
    command=[{"unit": "ru-cmd-raevsky"}],
    notes=[LIST_RU, KU_AL_NOTE, "Raevsky, the corps commander, is one of the book's named commanders; Pisarev commanded the division.",
           "Nafziger's Kulm return gives the division no batteries; its two are from his Dresden return.",
           "Three grenadier brigades, where the list allows one, and grenadiers with no infantry brigade to allow them, show as "
           "historical departures."])

KU_EUGEN = force(
    "kulm-eugen", RU, "Eugen of Württemberg's Corps", "II Corps, with Ostermann", "Russian",
    "Eugen's corps had faced Vandamme by Pirna since the 26th, and fell back with Ostermann. " + KU_OSTERMANN.strip(),
    [ru_bde("ru-infantry-brigade", "Wolff's Brigade", "Col Baron Wolff", [ru_regt("Murom Infantry", 2), ru_regt("Chernigov Infantry", 2)],
            units=[u("ru-position-arty", "Position Battery #5")]),
     ru_bde("ru-infantry-brigade", "Schelwinsky's Brigade", "Col Schelwinsky", [ru_regt("Reval Infantry", 2)]),
     ru_bde("ru-jager-brigade", "4th Jäger", "", [jager("4th Jäger", 2)]),
     ru_bde("ru-infantry-brigade", "Treffurt's Brigade", "Col Treffurt", [ru_regt("Tobolsk Infantry", 2), ru_regt("Minsk Infantry", 1)],
            units=[u("ru-light-arty", "Light Battery #13")]),
     ru_bde("ru-infantry-brigade", "Mononov's Brigade", "Col Mononov", [ru_regt("Volhynia Infantry", 2), ru_regt("Kremenchug Infantry", 2)])],
    command=[{"unit": "ru-cmd-eugene-wurttemberg"}],
    notes=[LIST_RU, KU_AL_NOTE,
           "Prince Eugen of Württemberg is one of the list's named commanders. Shakhovskoi's 3rd Division (the first three "
           "brigades) and Pyshnitsky's 4th (the last two); Nafziger gives the 4th Jäger to Schelwinsky's brigade, and they're "
           "a Jäger brigade here, as the list takes them. His Dresden return gives the 4th Division the 34th Jäger as well.",
           "Four infantry brigades, where the list allows three, and a Jäger brigade of one regiment, where it wants two, show "
           "as historical departures."])

KU_HELFREICH = force(
    "kulm-helfreich", RU, "Helfreich's Division", "14th Division, I Corps, with Ostermann", "Russian",
    "Gorchakov's other division, which had been with Eugen at Pirna. " + KU_OSTERMANN.strip(),
    [ru_bde("ru-infantry-brigade", "Lyalin's Brigade", "Maj-Gen Lyalin",
            [ru_regt("Tenginsk Infantry", 2),
             regt("Estonia Infantry with Grand Duchess Catherine's Battalion",
                  bns("ru-inf-combined-grenadier", "Estonia Infantry", 2) + [u("ru-volunteer-jager", "Grand Duchess Catherine's Battalion")])],
            units=[u("ru-light-arty-half", "½ Light Battery #6")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Helfreich")],
    notes=[LIST_RU, KU_AL_NOTE,
           "Grand Duchess Catherine's Battalion, raised from the militia, is attached to the Estonia regiment as the list's "
           "Volunteer Jäger. Nafziger's Dresden return names the brigade's commander, Lyalin.",
           "Its half battery, with five battalions where the list wants six for a light battery, shows as a historical departure."])

KU_CHEVICH = force(
    "kulm-chevich", RU, "Chevich's Guard Light Cavalry", "Guard Light Cavalry Division", "Russian",
    "The Guard's hussars, dragoons and uhlans. " + KU_OSTERMANN.strip(),
    [bde("ru-guard-light-cavalry-brigade", "Chevich's Hussars and Dragoons",
         units=[u("ru-lg-hussar", "Guard Hussars (6 squadrons)"), u("ru-lg-dragoon", "Guard Dragoons (6 squadrons)")]),
     bde("ru-guard-light-cavalry-brigade", "Guard Uhlans", units=[u("ru-life-guard-uhlan", "Guard Uhlans (6 squadrons)")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Chevich")],
    notes=[LIST_RU, KU_AL_NOTE, "Nafziger gives the division's regiments without brigades.",
           "Guard light brigades with no line brigades to allow them, and the Guard making up more than a quarter of the "
           "force, show as historical departures."])

KU_KNORRING = force(
    "kulm-knorring", RU, "Knorring's Cavalry", "Cavalry Division, with Ostermann", "Russian",
    "Ostermann's cavalry, of the Empress's Cuirassiers, uhlans, hussars and Cossacks. " + KU_OSTERMANN.strip(),
    [bde("ru-guard-heavy-cavalry-brigade", "Empress's Cuirassiers", units=[u("ru-life-guard-cuirassier", "Empress's Cuirassiers (4 squadrons)")]),
     bde("ru-light-cavalry-brigade", "Uhlans and Hussars", units=[u("ru-uhlan", "Tatar Uhlans (6 squadrons)"), u("ru-hussar", "Lubny Hussars (2 squadrons)")]),
     bde("ru-light-cavalry-brigade", "Serpukhov Uhlans and Cossacks",
         units=[u("ru-uhlan", "Serpukhov Uhlans (3 squadrons)"), u("ru-mounted-cossack", "Ilovaisky #12 Cossacks")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Knorring")],
    notes=[LIST_RU, KU_AL_NOTE,
           "Nafziger gives the division's regiments without brigades. The Empress's Cuirassiers, raised to the Guard in 1813, "
           "are the list's Life Guard Cuirassiers. His Dresden return gives Ostermann a cavalry brigade under Prince Leopold of "
           "Saxe-Coburg, of the Empress's Cuirassiers, Guard and Tatar Uhlans and Olviopol Hussars.",
           "Two light brigades and a Guard heavy brigade with no infantry to allow them, and the Guard cuirassiers making up more "
           "than a quarter of the force, show as historical departures."])

KU_DEPRERADOVICH = ru_kulm(DR_DEPRERADOVICH, "kulm-depreradovich", "The Guard's heavy horse. " + KU_30TH.strip(),
                           ["The Leib Cuirassiers, the Emperor's, raised to the Guard in 1813, are the list's Life Guard Cuirassiers. "
                            "Nafziger's Kulm return gives the division no horse artillery; its batteries are from his Dresden return.",
                            "Guard heavy brigades with no line brigades to allow them, the Guard making up more than a quarter of the "
                            "force, and two horse batteries in a brigade, show as historical departures."])
KU_KRETOV = ru_kulm(DR_KRETOV, "kulm-kretov", "Line cuirassiers of Golitsyn's reserve. " + KU_30TH.strip(), ["Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])
KU_DUKA = ru_kulm(DR_DUKA, "kulm-duka", "Line cuirassiers of Golitsyn's reserve. " + KU_30TH.strip(), ["Nafziger's Kulm return gives the division Horse Battery #3 as well.",
                                                   "Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])

KU_COLLOREDO = force(
    "kulm-colloredo", AU, "Colloredo's Division", "1st Line Division, Army of Bohemia", "Austrian",
    "Colloredo's Austrians, who attacked on the allied left on the 30th. " + KU_30TH.strip(),
    [au_bde("Abele's Brigade", "Col Abele", [au("Erbach Infantry (IR 42)", 2), au("Argenteau Infantry (IR 35)", 2)]),
     au_bde("Chiesa's Brigade", "Gen-Maj Chiesa", [au("Devaux Infantry (IR 25)", 2), au("Froon Infantry (IR 54)", 2)]),
     au_bde("Kolb's Brigade", "Col Kolb", [au("de Ligne Infantry (IR 30)", 3), au("Czartoryski Infantry (IR 9)", 2)]),
     bde("at-heavy-cavalry-brigade", "Sorbenberg's Brigade", "Gen-Maj Sorbenberg",
         units=[u("at-cuirassier", "Kaiser Cuirassiers (CR 1, 2 squadrons)"), u("at-dragoon", "Archduke Johann Dragoons (DR 1)")])],
    command=[cmd("at-inf-div-cmd", "FML Count Colloredo-Mansfeld")],
    notes=[LIST_AU, KU_AL_NOTE, AU_BDE, "Sorbenberg's cavalry brigade, Nafziger's last Austrian unit, is with this division here.",
           "The de Ligne regiment's three battalions, where the list takes two, three brigade batteries, where it allows one for "
           "each six line battalions, and cuirassiers with dragoons in Sorbenberg's brigade, where it takes one or the other, "
           "show as historical departures."])

KU_BIANCHI = force(
    "kulm-bianchi", AU, "Bianchi's Division", "1st Reserve Division, Army of Bohemia", "Austrian",
    "Bianchi's Hungarians, who came up behind Colloredo's division. " + KU_30TH.strip(),
    [au_bde("Quallenberg's Brigade", "Gen-Maj Quallenberg", [au("Davidovich Infantry (IR 34)", 2, True), au("Esterházy Infantry (IR 32)", 2, True)]),
     au_bde("Mariassy's Brigade", "Gen-Maj Mariassy", [au("Hessen-Homburg Infantry (IR 19)", 2, True), au("Simbschen Infantry (IR 48)", 2, True)]),
     au_bde("Philipp of Hessen-Homburg's Brigade", "Gen-Maj Prince Philipp of Hessen-Homburg",
            [au("Hiller Infantry (IR 2)", 2, True), au("Hieronymus Colloredo Infantry (IR 33)", 2, True)])],
    command=[{"unit": "at-cmd-bianchi"}],
    notes=[LIST_AU, KU_AL_NOTE, "Bianchi is the book's named commander.", AU_BDE,
           "All six regiments were recruited in Hungary, and are the list's Hungarian infantry.",
           "Hungarian regiments only, where the list wants as many German, and three brigade batteries, where it allows one for "
           "each six line battalions, show as historical departures."])

KU_KLEIST = again(
    DR_KLEIST, "kulm-kleist",
    "Kleist's corps, retreating from Dresden by the mountain roads, found its way south blocked and came down from the "
    "Nollendorf heights on the 30th straight into Vandamme's rear. Corbineau's horsemen cut their way out through it, but "
    "the French infantry, attacked from both sides, broke; Kleist took the title of Nollendorf from the day.",
    [PR_LIST, KU_AL_NOTE, PR_WHOLE, PR_SUB] + DR_KLEIST["notes"][4:-1] + [
     "Only a detachment of Klüx's 9th Brigade was with the corps: the Schützen, the Fusilier battalion of the 1st West "
     "Prussian, the 6th Reserve Infantry and two squadrons of the Neumark Dragoons. Nafziger gives the corps' reserve "
     "artillery as at Dresden.",
     "Reserve regiments of three battalions and Landwehr of four, where the list takes two and three, Schützen with two "
     "brigades, where it allows them with one, the Neumark Dragoons and Silesian Hussars attached to three brigades, where "
     "it allows one, three cuirassier regiments in Wrangel's brigade, where it takes two, a Landwehr and a line cavalry "
     "brigade together, more reserve batteries than it takes, and Klüx's detachment with a Fusilier battalion and no "
     "Musketeers or Landwehr, show as historical departures."])
KU_KLEIST["brigades"][0] = pi(
    "9th Brigade (Klüx, detachment)", "Gen-Maj von Klüx",
    [("1st West Prussian Infantry", [(F_, "F/1st West Prussian Infantry")]),
     ("6th Reserve Infantry", [(M, "I/6th Reserve Infantry"), (M, "II/6th Reserve Infantry"), (M, "III/6th Reserve Infantry")])],
    [u("pr15-schutzen", "Silesian Schützen (1st and 2nd companies)"), u("pr15-hussar-attached", "Neumark Dragoons (1st and 3rd squadrons)")])
KU_KLEIST["missing"] = [{"name": "7-pdr Howitzer Battery #1", "reason": "A battery of howitzers in the reserve artillery, which the list doesn't have."}]

KU_SUMMARY = (
    "As the Army of Bohemia fell back from Dresden over the Erzgebirge, Napoleon sent Vandamme's corps from Pirna to cut "
    "its road into Bohemia. On the 29th Vandamme came down on Ostermann-Tolstoy's Russians, the Guard among them, before "
    "Kulm; they held him all day, Ostermann losing an arm, until the army came up behind them. On the 30th Barclay's "
    "Russians and Colloredo's Austrians counter-attacked, and Kleist's Prussians, retreating by the mountain roads, came "
    "down the Nollendorf pass straight into the French rear. Attacked front and rear, the corps broke: Vandamme was taken "
    "with thousands of his men and 82 of his 84 guns, undoing the victory at Dresden.")

KULM = battle(
    "kulm", "Kulm", "29–30 August 1813", KU_SUMMARY, [KU_FR, KU_AL, KU_WIKI],
    [KU_PHILIPPON, KU_DUMONCEAU, KU_QUIOT, KU_REUSS, KU_MOUTON, KU_CORBINEAU, KU_GOBRECHT,
     KU_ROSEN, KU_UDOM, KU_EUGEN, KU_HELFREICH, KU_CHEVICH, KU_KNORRING, KU_RAEVSKY, KU_DEPRERADOVICH, KU_KRETOV, KU_DUKA,
     KU_COLLOREDO, KU_BIANCHI, KU_KLEIST],
    [], alliances=(("Russian", "Austrian", "Prussian"),))


# ================================================================ The Göhrde, 16 September 1813

AN = "anglo-netherlands-british"
GO_FR = {"label": "French Forces, Battle of Göhrde, 16 September 1813 (Nafziger Collection 813IIO)", "url": NAF + "813IIO.pdf"}
GO_AL = {"label": "Corps of Count Wallmoden, Battle of Göhrde, 16 September 1813 (Nafziger Collection 813IIH)", "url": NAF + "813IIH.pdf"}
GO_WIKI = {"label": "Schlacht an der Göhrde (German Wikipedia)", "url": "https://de.wikipedia.org/wiki/Schlacht_an_der_G%C3%B6hrde"}
GO_NOTE = "After Nafziger's order of battle for the Göhrde, from the French archives, with each battalion's strength."
GO_AL_NOTE = "After Nafziger's order of battle for the Göhrde, from Schwertfeger's history of the King's German Legion."
LIST_AN = ("Built from Albion Triumphant's British list for 1815, the nearest to 1813: its Hanoverian battalions, King's "
           "German Legion and British infantry are the same army two years on.")
RGL = ("The Russian-German Legion, raised in Russian service from Germans who had deserted or been taken in 1812, became the "
       "Prussian 30th and 31st Infantry and 8th Uhlans in 1815, so it is built from the Prussian list.")
GO_FIGHT = ("On the 16th Wallmoden's columns came up one after another on the Steinker heights and attacked Pécheux's "
            "squares piecemeal; each attack was beaten off, until in the evening Halkett's Hanoverian brigade broke the "
            "French centre. ")

GO_PECHEUX = force(
    "gohrde-pecheux", FR, "Pécheux's Division", "50th Division, XIII Corps (Davout)", "French",
    "Davout sent Pécheux over the Elbe to clear the raiders from the Magdeburg road. Caught by Wallmoden's whole corps in the "
    "forest, his three thousand men formed on the heights and beat off attack after attack until the evening, when the line "
    "broke; Mielczynski was taken with 1,100 men.",
    [bde("fr-infantry-brigade", "Mielczynski's Brigade", "Gén. de Brigade Mielczynski",
         regiments=[bn_list("fr-line-infantry", "3rd Line", ["2", "3", "4", "6"]), bn_list("fr-line-infantry", "105th Line", ["3", "6"])]),
     foot("12/9th Foot Artillery"),
     bde("fr-light-cavalry-brigade", "Attached Cavalry", units=[u("fr-chasseur-a-cheval", "2/28th Chasseurs à Cheval", **SMALL)])],
    command=[cmd("fr-div-cmd", "Gén. de Division Pécheux")],
    notes=[LIST_FR, GO_NOTE,
           "Battalions of 430 to 790 men, mostly conscripts; the one squadron of the 28th Chasseurs, a hundred men, takes the "
           "list's Small upgrade. The battery had six 6-pdrs and two howitzers.",
           "The chasseur squadron, a cavalry brigade with one infantry brigade, where the list wants more for it, shows as a historical departure."])

GO_ARENTSCHILDT = force(
    "gohrde-arentschildt", PR15, "Arentschildt's Russian-German Legion", "1st (Left) Division, Wallmoden's Corps", "Russian",
    "The Russian-German Legion, on Wallmoden's left. " + GO_FIGHT.strip(),
    [pi("Natzmer's Brigade", "Maj von Natzmer",
        [("Russian-German Legion (1st and 2nd)", [(M, "1st Battalion, Russian-German Legion"), (M, "2nd Battalion, Russian-German Legion")]),
         ("Russian-German Legion (5th)", [(M, "5th Battalion, Russian-German Legion")])],
        [u("pr15-foot-arty", "Erlenbusch Foot Battery")]),
     pi("Wardenburg's Brigade", "Lt-Col von Wardenburg",
        [("Russian-German Legion (3rd and 4th)", [(M, "3rd Battalion, Russian-German Legion"), (M, "4th Battalion, Russian-German Legion")]),
         ("Russian-German Legion (6th)", [(M, "6th Battalion, Russian-German Legion")])],
        [u("pr15-foot-arty", "2nd Legion Battery (Tiedemann)")]),
     pc("Legion Cavalry", "", [u("pr15-hussar", "1st Hussars, Russian-German Legion"), u("pr15-horse-arty", "1st Legion Horse Battery (Scheele)")])],
    command=[cmd("pr15-corps-cmd", "Col von Arentschildt")],
    notes=[PR_LIST, GO_AL_NOTE, RGL,
           "Battalions of 480 to 770 men. Nafziger lists Tiedemann's battery after the corps' artillery; it is with Wardenburg's brigade here.",
           "Nafziger gives the Legion's battalions without regiments; each brigade's are split into two regiments here, as the list takes them.",
           "Brigades with no Landwehr, a foot battery with each brigade of three battalions, where the list wants four for one, and "
           "the hussars alone in a cavalry brigade with the horse battery, where it wants two regiments, show as historical departures."])

GO_TETTENBORN = force(
    "gohrde-tettenborn", PR15, "Lützow's Free Corps and Tettenborn's Jäger", "2nd (Centre) Division, Wallmoden's Corps", "Prussian",
    "Tettenborn's division in Wallmoden's centre, Lützow's volunteers and the Jäger. Eleonore Prochaska, serving disguised as "
    "a man in Lützow's infantry, was mortally wounded in the attacks. " + GO_FIGHT.strip(),
    [pi("Tettenborn's Infantry", "Gen-Maj von Tettenborn",
        [("Lützow's Free Corps", [(F_, "Lützow Infantry")]),
         ("Reiche's and Staalts's Battalions", [(F_, "Reiche Jäger Battalion"), (M, "Staalts Foot Battalion")])],
        [u("pr15-jager-coy", "Kielmannsegge Hanoverian Jäger (2 companies)"), u("pr15-jager-coy", "Jäger Company, Russian-German Legion")]),
     pc("Lützow's Cavalry", "", [u("pr15-uhlan", "Lützow Free Corps Cavalry (5 squadrons)"), u("pr15-horse-arty", "Hanseatic Horse Battery (4 guns)", options=["half-battery"])])],
    command=[cmd("pr15-corps-cmd", "Gen-Maj von Tettenborn")],
    notes=[PR_LIST, GO_AL_NOTE,
           "Lützow's Free Corps, Prussian volunteers from all over Germany, are the list's Fusiliers; its cavalry, 427 men, its "
           "Uhlans. Nafziger gives Lützow's infantry, Reiche's Jäger and the battalion he calls Staalts's as 1,470 men together. "
           "The Hanoverian and Legion Jäger companies are the list's Jäger companies.",
           "A brigade with no Musketeers in its first regiment and no Landwehr, and a cavalry brigade of one regiment with one "
           "infantry brigade, where the list wants two regiments and more brigades, show as historical departures."])

GO_COSSACKS = force(
    "gohrde-cossacks", RU, "Tettenborn's Cossacks", "2nd (Centre) Division, Wallmoden's Corps", "Russian",
    "Three regiments of Don Cossacks with Tettenborn, six hundred men. " + GO_FIGHT.strip(),
    [bde("ru-cossack-brigade", "Tettenborn's Cossacks",
         units=[u("ru-mounted-cossack", "Komissarov #1 Cossacks"), u("ru-mounted-cossack", "Sulima #9 Cossacks"), u("ru-mounted-cossack", "Denisov #7 Cossacks")])],
    command=[cmd("ru-div-cmd", "Gen-Maj von Tettenborn")],
    notes=[LIST_RU, GO_AL_NOTE, "Komissarov's regiment had 394 men; Sulima's and Denisov's 602 together.",
           "A Cossack brigade with no infantry brigade to allow it shows as a historical departure."])

GO_LYON = force(
    "gohrde-lyon", AN, "Lyon's Division", "3rd (Right) Division, Wallmoden's Corps", "British",
    "Hanoverian battalions, a composite battalion of the King's German Legion and the 2nd battalion of the 73rd, on "
    "Wallmoden's right, with the British rocket half troop, whose rockets were fired on German soil for the first time. "
    "After the corps' piecemeal attacks had been beaten off, Halkett's Hanoverians broke the French centre in the evening.",
    [bde("anb-hanoverian-brigade", "Halkett's Brigade", "Lt-Col Halkett",
         [u("anb-hanover-line", "Langrehr Battalion"), u("anb-hanover-line", "Bennigsen Battalion"), u("anb-hanover-line", "Lauenburg Battalion")]),
     bde("anb-hanoverian-brigade", "Martin's Brigade", "Lt-Col Martin",
         [u("anb-hanover-light", "Bremen and Verden Battalion"), u("anb-hanover-line", "Anhalt-Dessau Battalion")]),
     bde("anb-british-infantry-brigade", "73rd Foot", "", [u("anb-line", "2/73rd (Highland) Regiment")]),
     bde("anb-kgl-infantry-brigade", "Holtzermann's Battalion", "", [u("anb-kgl-line", "KGL Composite Battalion (Holtzermann)", options=["kgl-light-infantry"])]),
     bde("anb-divisional-artillery", "Wiering's Battery", "", [u("anb-hanover-foot-arty", "Hanoverian Foot Battery (Wiering)")]),
     bde("anb-horse-artillery", "Brückmann's Horse Artillery", "Maj Brückmann",
         [u("anb-royal-horse-arty", "1st KGL Horse Battery (Sympher)"), u("anb-royal-horse-arty", "2nd KGL Horse Battery")])],
    command=[cmd("anb-div-cmd", "Maj-Gen Lyon")],
    notes=[LIST_AN, GO_AL_NOTE,
           "The Hanoverians were 2,554 men in four battalions of six or eight companies. The Anhalt-Dessau battalion, 534 men, is "
           "shown as a Hanoverian field battalion; the 73rd, 500 men, as British line. The KGL battalion, two hundred men from "
           "the 1st and 2nd Light and 5th Line, takes the list's light infantry option.",
           "Martin's light brigade is split between a Hanoverian brigade and the 73rd as the list takes them. Brückmann's horse "
           "artillery of the KGL is with this division.",
           "The 73rd and the KGL battalion alone in their brigades, where the list wants two battalions, the KGL battalion as light "
           "infantry, and two horse batteries with no cavalry to allow them, show as historical departures."])
GO_LYON["missing"] = [{"name": "British rocket half troop (Strangways)", "reason": "Sixteen Congreve rocket launchers, which the 1815 list doesn't have."}]

GO_DORNBERG = force(
    "gohrde-dornberg", AN, "Dörnberg's Cavalry", "4th (Cavalry) Division, Wallmoden's Corps", "British",
    "The King's German Legion's 3rd Hussars, with two Hanoverian hussar regiments. " + GO_FIGHT.strip(),
    [bde("anb-light-cavalry-brigade", "KGL Hussars", "", [u("anb-light-dragoon-hussar", "3rd Hussars, KGL (5 squadrons)")]),
     bde("anb-hanoverian-cavalry-brigade", "Hanoverian Hussars", "",
         [u("anb-hanover-light-cav", "Lüneburg Hussars (2 squadrons)"), u("anb-hanover-light-cav", "Bremen and Verden Hussars (1 squadron)")])],
    command=[cmd("anb-div-cmd", "Gen-Maj von Dörnberg")],
    notes=[LIST_AN, GO_AL_NOTE, "The 3rd KGL Hussars had 805 men; the Lüneburg Hussars 240 and the Bremen and Verden squadron 180.",
           "Cavalry with no infantry brigade to allow it, and the KGL Hussars alone in their brigade, where the list wants two regiments, show as historical departures."])

GOHRDE = battle(
    "gohrde", "The Göhrde", "16 September 1813",
    "In the forests of the Göhrde, east of Lüneburg, Wallmoden's army of Russians, Hanoverians, the King's German Legion "
    "and Lützow's Free Corps caught Pécheux's division of Davout's corps, sent over the Elbe to clear the road to "
    "Magdeburg. Wallmoden's twelve thousand came up in column after column and attacked piecemeal; Pécheux's three thousand "
    "held the heights until the evening, when Halkett's Hanoverians broke their centre. British rockets were fired in "
    "Germany for the first time, and Eleonore Prochaska, serving disguised as a man with Lützow's infantry, was mortally "
    "wounded.",
    [GO_FR, GO_AL, GO_WIKI],
    [GO_PECHEUX, GO_ARENTSCHILDT, GO_TETTENBORN, GO_COSSACKS, GO_LYON, GO_DORNBERG],
    [], alliances=(("Russian", "Prussian", "British"),))

# ================================================================ Altenburg, 28 September 1813: the armies still to come

AL_WIKI = wiki("Battle of Altenburg", "Battle_of_Altenburg")
AL_DE = {"label": "Gefecht bei Altenburg (German Wikipedia)", "url": "https://de.wikipedia.org/wiki/Gefecht_bei_Altenburg"}


def tc(side, name, formation, summary, flag):
    return {"side": side, "name": name, "formation": formation, "summary": summary, "flag": flag}


ALTENBURG = battle(
    "altenburg", "Altenburg", "28 September 1813",
    "Through September the allies' raiding columns cut the roads between Erfurt and Leipzig, taking couriers and convoys and "
    "the garrisons of Naumburg and Merseburg. Napoleon sent Lefebvre-Desnouettes with eight thousand men to put an end to "
    "them; on the 28th Thielmann's and Platov's raiders, joined by Mensdorff's Austrians, surprised him south of Altenburg "
    "and drove him back on Zeitz, taking some 1,500 prisoners, five guns and three standards.",
    [AL_WIKI, AL_DE], [],
    [tc("French", "Lefebvre-Desnouettes's Command", "Guard and line cavalry, with the 2nd Baden Infantry",
        "About 6,500 horse, the Guard cavalry among them, and 1,500 foot with six guns. The Baden infantry were taken trying to hold the retreat.", "/flags/france.svg"),
     tc("Russian", "Thielmann's Streifkorps", "Cossacks, Saxon horse and volunteers, in Russian service",
        "About 2,200 men: seven regiments of Cossacks, a squadron each of Saxon hussars and dragoons and Saxon volunteers, under the Saxon general Thielmann.", "/flags/russia.svg"),
     tc("Russian", "Platov's Cossacks", "Cossack Corps", "Platov's Cossacks, who led the attack on Altenburg itself.", "/flags/russia.svg"),
     tc("Austrian", "Mensdorff's Streifkorps", "Austrian raiding column", "About a thousand Austrian horse under Colonel Mensdorff-Pouilly.", "/flags/austria.svg"),
     tc("Prussian", "Colomb's and Pückler's Streifkorps", "Prussian raiding columns",
        "The raiding columns of the Prussian majors Colomb and Pückler-Muskau, which joined Thielmann before the attack.", "/flags/prussia.png")],
    alliances=(("Russian", "Austrian", "Prussian"),))


# ================================================================ Löwenberg (21 August) and Goldberg (23 August) 1813

from liberation_1813 import (KB_AL, KB_ALBERT, KB_BEURMANN, KB_BRAYER, KB_CHARPENTIER, KB_DELMAS, KB_DERMONCOURT, KB_FR, KB_HENIN,
                             KB_KAPTSEVICH, KB_KARPOV, KB_KORFF, KB_MAISON, KB_MARCHAND, KB_NOTE, KB_OLSUFIEV, KB_RICARD, KB_ROCHAMBEAU,
                             KB_SACKEN, KB_SHCHERBATOV, KB_VASILCHIKOV, KB_WET, KB_XI_CAV, KB_YORCK, PW_FR, PW_PUTHOD,
                             PW_RU_NOTE)

LO_HOW = {"label": "Combat of the Bobr or Lowenberg, 21 August 1813 (History of War)", "url": "https://www.historyofwar.org/articles/combat_bobr.html"}
GL_HOW = {"label": "Combat of Goldberg, 23 August 1813 (History of War)", "url": "https://www.historyofwar.org/articles/combat_goldberg.html"}
GL_WIKI = wiki("Combat of Goldberg", "Battle_of_Goldberg")


def nearest(battle_name, days_kb, days_dr):
    """The note naming each force's order of battle, by which of Nafziger's returns it came from"""
    return {KB_NOTE: f"After Nafziger's order of battle for the Katzbach, {days_kb} days later; he has none for {battle_name}, and History "
                     "of War's account names the corps engaged.",
            DR_NOTE: f"After Nafziger's order of battle for Dresden, {days_dr} days later; he has none for {battle_name}, and History of "
                     "War's account names the corps engaged."}


def earlier(f, id_, summary, notes_for):
    """A force from the Katzbach, Dresden or Plagwitz, days before, its source note saying so and the Katzbach's rain left out"""
    notes = []
    for n in f["notes"]:
        if n in (KB_WET, PW_RU_NOTE):
            continue
        if n.startswith("After Nafziger's return of the Grande Armée for 15 August"):
            n = "After Nafziger's return of the Grande Armée for 15 August, the nearest to the day; History of War's account names the corps engaged."
        notes.append(notes_for.get(n, n))
    return again(f, id_, summary, notes)


LO_NOTES = nearest("Löwenberg", "five", "five")
LO_V_XI = ("Lauriston's corps took Löwenberg without trouble on the 21st and at noon crossed the Bober by the town's bridges, "
           "Macdonald's following. Blücher, ordered not to risk a battle with the Emperor himself, fell back before them, and "
           "Yorck's corps went back along the road to Goldberg.")
LO_NORTH = ("Further north Ney's and Marmont's corps crossed the Bober at Bunzlau, where Sacken's Russians fell back before them.")


def lo(f, summary):
    return earlier(f, f["id"].replace("katzbach-", "lowenberg-").replace("plagwitz-", "lowenberg-").replace("dresden-", "lowenberg-"),
                   summary, LO_NOTES)


LOWENBERG = battle(
    "lowenberg", "Löwenberg", "21 August 1813",
    "As the armistice ended Blücher pushed west into the neutral ground, and Napoleon turned on him with Ney's, Lauriston's, "
    "Macdonald's and Marmont's corps, the Guard coming up behind. On the 21st the French took Löwenberg and crossed the Bober there and at Bunzlau, but Blücher, under the "
    "Trachenberg Plan's orders not to fight the Emperor himself, fell back behind the Katzbach. Napoleon, called back to "
    "Dresden, left Macdonald to follow him with three corps.",
    [KB_FR, KB_AL, PW_FR, DR_FR, LO_HOW],
    [lo(KB_MAISON, LO_V_XI), lo(KB_ROCHAMBEAU, LO_V_XI), lo(PW_PUTHOD, LO_V_XI), lo(KB_DERMONCOURT, LO_V_XI),
     lo(KB_HENIN, LO_V_XI), lo(KB_CHARPENTIER, LO_V_XI), lo(KB_XI_CAV, LO_V_XI),
     lo(KB_BRAYER, LO_NORTH), lo(KB_DELMAS, LO_NORTH), lo(KB_ALBERT, LO_NORTH), lo(KB_RICARD, LO_NORTH), lo(KB_MARCHAND, LO_NORTH),
     lo(KB_BEURMANN, LO_NORTH), lo(DR_COMPANS, LO_NORTH), lo(DR_LAGRANGE, LO_NORTH), lo(DR_FRIEDERICHS, LO_NORTH), lo(DR_NORMANN, LO_NORTH),
     lo(KB_YORCK, "Yorck's corps faced Löwenberg across the Bober, and fell back before Lauriston's and Macdonald's crossing along the road to Goldberg."),
     lo(KB_SACKEN, "Sacken's Russians, on the allied right at Bunzlau, fell back before Ney's and Marmont's crossing."),
     lo(KB_VASILCHIKOV, "Sacken's cavalry, on the allied right at Bunzlau, as Ney's and Marmont's corps crossed the Bober."),
     lo(KB_KARPOV, "Sacken's Cossacks, on the allied right at Bunzlau, as Ney's and Marmont's corps crossed the Bober.")],
    [], alliances=(("Prussian", "Russian"),))

GL_NOTES = nearest("Goldberg", "three", "three")
GL_XI = ("On the 23rd Lauriston, commanding while Macdonald was away, sent Macdonald's corps against Goldberg on the left bank "
         "of the Katzbach: its leading division attacked the Prince of Mecklenburg's Prussians at Niederau, which held until its "
         "guns were dismounted, and the Russian advance guard was driven out of Oberau.")
GL_V = ("Lauriston's own corps came out of Seiffenau, up the river, against Langeron's Russians on the Wolfsberg; the heights "
        "were taken and retaken three times before a charge of Rochambeau's cavalry left them in French hands, and the Russians "
        "were driven off with heavy loss.")
GL_LANGERON = ("Langeron's corps held the allied left on the Wolfsberg and in Oberau. Lauriston's corps took the heights at the "
               "third attempt, and the Russians fell back with heavy loss.")


def gl(f, summary):
    return earlier(f, f["id"].replace("katzbach-", "goldberg-").replace("plagwitz-", "goldberg-"), summary, GL_NOTES)


GL_MECKLENBURG = gl(KB_YORCK, "The Prince of Mecklenburg's brigade of Yorck's corps held Niederau, before Goldberg, against Macdonald's leading "
                              "division, until the French guns dismounted its own and it fell back.")
GL_MECKLENBURG["id"] = "goldberg-mecklenburg"
GL_MECKLENBURG["name"], GL_MECKLENBURG["formation"] = "Mecklenburg's Brigade", "2nd Brigade, I Corps (Yorck), Army of Silesia"
GL_MECKLENBURG["brigades"] = [b for b in GL_MECKLENBURG["brigades"] if b["name"] == "2nd Brigade (Mecklenburg)"]
GL_MECKLENBURG["command"] = [cmd("pr15-corps-cmd", "Gen-Maj Prince Karl of Mecklenburg")]
GL_MECKLENBURG["notes"] = [PR_LIST, GL_NOTES[KB_NOTE],
                           "Only Mecklenburg's brigade of Yorck's corps fought at Goldberg; the rest of the corps is at the Katzbach and Löwenberg.",
                           "Its Landwehr regiment of four battalions, where the list takes three, shows as a historical departure."]

GOLDBERG = battle(
    "goldberg", "Goldberg", "23 August 1813",
    "With Napoleon gone back to Dresden, Lauriston, commanding Macdonald's army while the marshal was away, attacked "
    "Blücher's rearguards round Goldberg on the Katzbach. Macdonald's corps drove the Prince of Mecklenburg's Prussians out "
    "of Niederau once their guns were dismounted, and Lauriston's took the Wolfsberg from Langeron's Russians at the third "
    "attempt. It was a French success, but three days later Blücher turned on Macdonald at the Katzbach.",
    [KB_FR, KB_AL, PW_FR, GL_HOW, GL_WIKI],
    [gl(KB_HENIN, "Macdonald's leading division, which the accounts call Gérard's. " + GL_XI),
     gl(KB_CHARPENTIER, GL_XI), gl(KB_XI_CAV, GL_XI),
     gl(KB_MAISON, GL_V), gl(KB_ROCHAMBEAU, GL_V), gl(PW_PUTHOD, GL_V), gl(KB_DERMONCOURT, GL_V),
     GL_MECKLENBURG,
     gl(KB_SHCHERBATOV, GL_LANGERON), gl(KB_OLSUFIEV, GL_LANGERON), gl(KB_KAPTSEVICH, GL_LANGERON), gl(KB_KORFF, GL_LANGERON)],
    [{"side": "French", "name": "Latour-Maubourg's Light Cavalry", "formation": "A light cavalry division of the I Cavalry Corps",
      "summary": "Supported Macdonald's corps on the left bank; History of War doesn't say which of Latour-Maubourg's divisions it was.",
      "flag": "/flags/france.svg"}],
    alliances=(("Prussian", "Russian"),))


# ================================================================ Lüneburg, 2 April 1813

LU_WIKI = wiki("Battle of Lüneburg", "Battle_of_L%C3%BCneburg")
LU_DE = {"label": "Gefecht bei Lüneburg (German Wikipedia)", "url": "https://de.wikipedia.org/wiki/Gefecht_bei_L%C3%BCneburg"}
LU_BAUER = {"label": "Das Gefecht bei Lüneburg (Frank Bauer, with the Saxon General Staff's account of 1821)",
            "url": "https://edition-koenig-und-vaterland.info/beitraege/73-gefechtsberichte-das-gefecht-bei-lueneburg"}
LU_NOTE = ("After the Saxon General Staff's account of the fight (Cerrini, 1821), which Frank Bauer reproduces, and Wikipedia's; "
           "there is no order of battle for Lüneburg in Nafziger's collection.")
LU_FIGHT = ("On the 2nd Dörnberg's and Chernyshev's columns closed on the town from the south, drew Morand's few horsemen and "
            "two guns out into an ambush by the Russian hussars, and stormed the gates while the townspeople rose in the streets. "
            "Morand, mortally wounded, tried to break out towards Reppenstedt, but the Cossacks and a horse battery had closed "
            "the road, and about five in the afternoon the whole division surrendered.")

LU_MORAND = force(
    "luneburg-morand", FR, "Morand's French", "34th Division (Morand)", "French",
    "The French of Morand's small division, sent to punish Lüneburg for rising against its French officials: a battalion of "
    "the 54th Cohort, which held the high ground before the New Gate, with companies of customs men and marines. " + LU_FIGHT,
    [bde("fr-infantry-brigade", "Morand's French Infantry", regiments=[
        regt("54th Cohort", [u("fr-line-infantry", "Battalion of the 54th Cohort")]),
        regt("Douaniers and Marines", [u("fr-line-infantry", "Douaniers (3 companies)"), u("fr-line-infantry", "Marines (2 companies) and a march company")])]),
     foot("French Foot Battery (6 guns)")],
    command=[cmd("fr-div-cmd", "Gén. de Division Morand")],
    notes=[LIST_FR, LU_NOTE,
           "The cohort battalion, of National Guards called up for the army, had about 450 men; the three companies of "
           "douaniers, two of marines and a march company are shown as a second battalion. They are rated as ordinary Line.",
           "The foot battery, with three battalions where the list wants six for one, shows as a historical departure."])
LU_MORAND["missing"] = [{"name": "Morand's cavalry", "reason": "About 75 horsemen: mounted douaniers, gendarmes and men of the 20th and 23rd Dragoons and Chasseurs, too few for a unit."}]

LU_EHRENSTEIN = force(
    "luneburg-ehrenstein", SAX, "Ehrenstein's Saxons", "Saxon contingent, 34th Division (Morand)", "French",
    "The core of Morand's division, two battalions of the Saxon regiment Prinz Maximilian and Essenius's battery. They held "
    "the eastern gates against the Russian Jäger until Borcke's Prussian fusiliers broke in behind them. " + LU_FIGHT,
    [bde("sax-infantry-brigade", "Ehrenstein's Brigade", "Col von Ehrenstein",
         units=[u("sax-foot-arty", "Saxon Foot Battery (Essenius)")],
         regiments=[regt("Prinz Maximilian Infantry", [u("sax-musketeer", "I/Prinz Maximilian"), u("sax-musketeer", "II/Prinz Maximilian")])])],
    command=[cmd("sax-div-cmd", "Col von Ehrenstein")],
    notes=[LIST_SAX, LU_NOTE, "Two of the regiment's three battalions; the battery had six guns.",
           "A battery with a brigade of two battalions, where the list wants six for one, shows as a historical departure."])

LU_DORNBERG = force(
    "luneburg-dornberg", RU, "Dörnberg's Column", "Russian flying column (Dörnberg), with Benckendorff's Cossacks", "Russian",
    "Dörnberg's Russians, crossed over the Elbe at Lenzen to help the town. Its hussars sprang the ambush at the "
    "southern gate, taking Morand's two guns, and the Jäger attacked the Saxons at the eastern gates. " + LU_FIGHT,
    [bde("ru-jager-brigade", "Russian Jäger", regiments=[ru_regt("Jäger Battalion", 1, "ru-jager")]),
     bde("ru-light-cavalry-brigade", "Dörnberg's Cavalry", units=[u("ru-hussar", "Izyum Hussars (4 squadrons)"), u("ru-dragoon", "Dragoons (2 squadrons)")]),
     bde("ru-cossack-brigade", "Benckendorff's Cossacks", "Col Benckendorff",
         units=[u("ru-mounted-cossack", "Cossack Pulk"), u("ru-mounted-cossack", "Cossack Pulk"), u("ru-mounted-cossack", "Cossack Pulk"),
                u("ru-irregular-mounted-cossack", "Bashkir Pulk")])],
    command=[cmd("ru-div-cmd", "Gen-Maj von Dörnberg")],
    notes=[LIST_RU, LU_NOTE,
           "Wikipedia gives Dörnberg a Jäger battalion, four squadrons of hussars and two of dragoons, with Benckendorff's three "
           "Cossack pulks and one of Bashkirs; the Saxon account names the hussars as the Izyum regiment. No source names the "
           "Jäger or the dragoons. The Bashkirs are the list's irregular Cossacks.",
           "A Jäger brigade of one battalion, where the list wants two regiments, and cavalry with no infantry brigade to allow it, "
           "show as historical departures."])
LU_DORNBERG["missing"] = [{"name": "Benckendorff's two guns", "reason": "Two guns with the Cossacks, too few for a battery the list's Cossack brigade can take."}]

LU_BORCKE = force(
    "luneburg-borcke", PR15, "Borcke's Fusiliers", "Fusilier Battalion, 2nd (1st Pomeranian) Infantry, from Borstell's brigade", "Prussian",
    "The Prussian battalion with Dörnberg, which took the Lüner Gate after a two-hour fight and broke in behind the Saxons; "
    "Johanna Stegen, a Lüneburg girl, carried ammunition to its men from an abandoned wagon under fire. " + LU_FIGHT,
    [pi("Borcke's Battalion", "Maj von Borcke", [("1st Pomeranian Infantry", [(F_, "F/1st Pomeranian Infantry")])],
        [u("pr15-foot-arty", "½ Foot Battery (4 guns)", options=["half-battery"])])],
    command=[cmd("pr15-corps-cmd", "Maj von Borcke")],
    notes=[PR_LIST, LU_NOTE,
           "Lent to Dörnberg from Borstell's brigade with half a battery of four guns. Borcke won one of the first Iron Crosses here.",
           "A brigade of one battalion, with no Musketeers or Landwehr, and its half battery with one battalion, where the list "
           "wants four for a battery, show as historical departures."])

LUNEBURG = battle(
    "luneburg", "Lüneburg", "2 April 1813",
    "In March 1813 northern Germany rose against the French, and the townspeople of Lüneburg drove out their French "
    "officials. Vandamme sent Morand's small French and Saxon division to punish the town; it retook it on 1 April and "
    "condemned fifty citizens to be shot. Next morning Dörnberg's and Chernyshev's flying columns, with a Prussian fusilier "
    "battalion, stormed the gates while the townspeople rose in the streets, and by evening Morand was mortally wounded and "
    "his whole division taken: the first allied victory of the war in Germany.",
    [LU_WIKI, LU_DE, LU_BAUER],
    [LU_MORAND, LU_EHRENSTEIN, LU_DORNBERG, LU_BORCKE],
    [{"side": "Russian", "name": "Chernyshev's Streifkorps", "formation": "Russian flying column (Chernyshev)",
      "summary": "About 1,800 horse, most of them Cossacks, with four guns, which joined Dörnberg before the attack and closed Morand's road of retreat. No source gives its regiments.",
      "flag": "/flags/russia.svg"}],
    alliances=(("Russian", "Prussian"),))

# ================================================================ Kitzen, 17 June 1813

KI_LUTZOW_SRC = {"label": "Lützow's Freikorps and the armistice: the attack near Kitzen (Geschichte des Lützowschen Freikorps, 1826, tr. Geert van Uythoven)",
                 "url": "https://losthistory.net/g.vanuythoven/1813%20Lutzow%20Freikorps.htm"}
KI_NOTE = ("After the history of the Free Corps published in 1826, translated by Geert van Uythoven, which names its "
           "squadrons but gives no strengths; there is no order of battle for Kitzen in Nafziger's collection.")

KI_LUTZOW = force(
    "kitzen-lutzow", PR15, "Lützow's Free Corps", "Lützow's mounted detachment, Free Corps", "Prussian",
    "Lützow's horse, raiding behind the French lines when the armistice was signed, were marching back to the Elbe under "
    "safe-conduct when the Württemberg and French cavalry, given their word that there would be no fighting, turned on "
    "the column near Kitzen at dusk. The Cossacks and uhlans at its head cut their way out and reached the Elbe; the hussars "
    "and infantry behind were cut down or taken, Theodor Körner among the wounded, and Lützow escaped on a hussar's horse "
    "with twenty men.",
    [pc("Lützow's Cavalry", "Maj von Lützow",
        [u("pr15-uhlan", "Lützow Uhlan Squadron"), u("pr15-hussar", "Lützow Hussars")])],
    command=[cmd("pr15-corps-cmd", "Maj von Lützow")],
    notes=[PR_LIST, KI_NOTE,
           "The Free Corps' uhlan squadron, led that night by Oberjäger Beczwarzowsky, and its hussars, are the list's Uhlans and Hussars.",
           "Cavalry with no infantry brigade to allow it shows as a historical departure."])
KI_LUTZOW["missing"] = [{"name": "Cossacks", "reason": "A detachment of Winzingerode's Cossacks riding with the Free Corps, which a force from the Prussian list can't take."},
                        {"name": "Infantry detachment", "reason": "The few infantry at the tail of the column, whose strength the account doesn't give."}]

KITZEN = battle(
    "kitzen", "Kitzen", "17 June 1813",
    "During the armistice Lützow's Free Corps, raiding behind the French lines, was marching back to the Elbe under "
    "safe-conduct when it was stopped near Kitzen, south-west of Leipzig, by Württemberg and French cavalry under Normann "
    "and Fournier, about five thousand men. Their commanders gave their word there would be no fighting; then, as Fournier "
    "told Lützow, the armistice held 'for everyone except you'. The column was attacked at dusk and cut to pieces; the poet "
    "Theodor Körner was among the wounded, and the prisoners spent the rest of the war in French hulks.",
    [KI_LUTZOW_SRC],
    [KI_LUTZOW],
    [{"side": "French", "name": "Normann's Württemberg Cavalry", "formation": "First column, under the Duke of Padua (Arrighi)",
      "summary": "The Württemberg horse whose general, Normann, gave Lützow his word and then led the attack. The account doesn't name its regiments.",
      "flag": "/flags/wurttemberg.svg"},
     {"side": "French", "name": "Fournier's Cavalry", "formation": "Second column, III Cavalry Corps (Arrighi)",
      "summary": "French cavalry, its dragoons among them, under Fournier, who commanded both columns. The account doesn't name its regiments.",
      "flag": "/flags/france.svg"}],
    alliances=())


if __name__ == "__main__":
    for b in (DRESDEN, KULM, GOHRDE, ALTENBURG, LOWENBERG, GOLDBERG, LUNEBURG, KITZEN):
        write(b)
