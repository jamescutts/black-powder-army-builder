"""
Writes Leipzig (src/data/battles/leipzig.json), the Battle of the Nations, 16–19 October 1813: the French from German
Wikipedia's order of battle (after Digby Smith and Clément), the allies from Stephen Millar's on the Napoleon Series,
one force a division. Möckern, fought on the 16th north of the city, is a battle of its own (liberation_1813.py);
its forces come back here for the 18th.

    python3 scripts/forces/leipzig_1813.py && npm run check:forces

Lists as autumn_1813.py's: A Clash of Eagles' 1812 lists, and Albion Triumphant's 1815 list for the Prussians.
Summaries are our own words. Staff Ratings are set by ratings.py.
"""

from autumn_1813 import (AU_BDE, F_, LIST_FIG, LIST_WT, LW, M, SMALL, again, au, au_bde, gren, guard, jager, og, ru_bde,
                         wiki, yg)
from hundred_days import bde, cmd, force, u
from liberation_1813 import (AU, CAV_ONLY, CONSCRIPTS, CR, FIG, FR, GDW, IT, LIST_AU, LIST_FR, LIST_RU, LIST_SAX, MARINES,
                             PR15, PR_GROUPED, PR_LIST, PR_SUB, PR_WHOLE, RU, SAX, WT, battle, bn_list, bns, foot, pc, pi,
                             pres, provisional, regt, ru_regt, write)

LIST_GDW = "Built from A Clash of Eagles' Grand Duchy of Warsaw list, the nearest to 1813."
LIST_IT = "Built from A Clash of Eagles' Kingdom of Italy 1812 list, the nearest to 1813."
LIST_CR = "Built from A Clash of Eagles' Confederation of the Rhine 1812 list, the nearest to 1813."

LP_FR = {"label": "Liste der französischen Truppen in der Völkerschlacht bei Leipzig (German Wikipedia, after Digby Smith and Clément)",
         "url": "https://de.wikipedia.org/wiki/Liste_der_franz%C3%B6sischen_Truppen_in_der_V%C3%B6lkerschlacht_bei_Leipzig"}
LP_AL = {"label": "Allied Order-of-Battle at Leipzig, 16–18 October 1813 (Stephen Millar, the Napoleon Series)",
         "url": "https://www.napoleon-series.org/military-info/battles/1813/CentralGermany/leipzig/c_leipzigoob.html"}
LP_WIKI = wiki("Battle of Leipzig", "Battle_of_Leipzig")
LP_NOTE = ("After German Wikipedia's order of battle for Leipzig, from Digby Smith's and Clément's histories, which gives each "
           "regiment's battalions and strength.")
LP_AL_NOTE = "After Stephen Millar's allied order of battle for Leipzig, which gives regiments' battalions but not their strengths."
TWO = "The division's two foot batteries, where the list allows one, show as a historical departure."

L, LT = "fr-line-infantry", "fr-light-infantry"


def lines(*regs):
    """French regiments as (name, [battalion numbers]), light if the name says Léger"""
    return [bn_list(LT if "Léger" in r else L, r, b) for r, b in regs]


def fr_div(id_, name, formation, summary, brigades, commander, notes=(), nation=FR, lst=LIST_FR):
    return force(id_, nation, name, formation, "French", summary, brigades, command=[cmd("fr-div-cmd", commander)],
                 notes=[lst, LP_NOTE] + list(notes))


def cav(*units):
    return [u(t, n, **(SMALL if small else {})) for t, n, small in units]


def ch(n, small=False):
    return ("fr-chasseur-a-cheval", f"{n} Chasseurs à Cheval", small)


def hu(n, small=False):
    return ("fr-hussar-regt", f"{n} Hussars", small)


def la(n, small=False):
    return ("fr-lancer", f"{n} Chevau-légers Lanciers", small)


def cu(n, small=False):
    return ("fr-cuirassier", f"{n} Cuirassiers", small)


def dr(n, small=False):
    return ("fr-dragoon", f"{n} Dragoons", small)


def horse(name="Horse Battery"):
    return bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", name)])


# ================================================================ The French

LP_16 = "On the 16th, "
LP_WACHAU = ("the great attack south of the city on the 16th, when Napoleon's line round Wachau and Liebertwolkwitz threw "
             "back the Army of Bohemia's columns, then went over to the attack itself behind Drouot's grand battery")
LP_YG = ("Oudinot's Young Guard went in on the 16th to retake Liebertwolkwitz and Wachau and break the allied centre, and "
         "was stopped by the Russian Guard and the Austrian grenadiers. On the 18th it held Probstheida and Dölitz, and on the "
         "19th part of it fought the rearguard in the city.")
YG_ARTY = ("Each Young Guard division had three foot batteries; they are with its brigades here. Batteries with brigades of "
           "fewer than six battalions, two batteries in one brigade, and three brigades in a division, where the list allows "
           "two, show as historical departures where they arise.")

LP_FRIANT = force(
    "leipzig-friant", FIG, "Friant's Old Guard", "1st Old Guard Division, Imperial Guard (Mortier)", "French",
    "The Old Guard, Napoleon's last reserve, behind the centre at Wachau on the 16th and at Probstheida on the 18th.",
    [bde("fig-old-guard-brigade", "Christiani's Brigade", "Gén. de Brigade Christiani", units=[u("fig-og-foot-arty", "1/1st Old Guard Foot Artillery")],
         regiments=[og("1st Chasseurs à Pied", "fig-old-guard-chasseurs"), og("2nd Chasseurs à Pied", "fig-middle-guard-chasseurs")]),
     bde("fig-old-guard-brigade", "Michel's Brigade", "Gén. de Brigade Michel", units=[u("fig-og-foot-arty", "2/1st Old Guard Foot Artillery")],
         regiments=[og("1st Grenadiers à Pied", "fig-old-guard-grenadiers"), og("2nd Grenadiers à Pied", "fig-middle-guard-grenadiers")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Friant")],
    notes=[LIST_FIG, LP_NOTE, "The 1st Chasseurs and Grenadiers à Pied are the list's Old Guard, and the 2nd its Middle Guard; each "
           "regiment had about 1,500 men."])
LP_FRIANT["missing"] = [{"name": "The Guard's park and reserve artillery (Dulauloy)",
                         "reason": "Four Old Guard foot and two horse companies, forty-four guns, with the Guard's sappers, marines and gendarmes."}]

LP_CURIAL = force(
    "leipzig-curial", FIG, "Curial's Old Guard", "2nd Old Guard Division, Imperial Guard (Mortier)", "French",
    "The Guard's fusiliers and vélites, with the guard battalions of its allies, Napoleon's reserve through the battle.",
    [bde("fig-young-guard-brigade", "Rousseau's Brigade", "Gén. de Brigade Rousseau",
         regiments=[og("Fusilier-Grenadiers", "fig-fusilier-grenadiers"), og("Fusilier-Chasseurs", "fig-fusilier-chasseurs")]),
     bde("fig-italian-brigade", "The Vélites", units=[u("fig-velites-turin", "Vélites of Turin"), u("fig-velites-florence", "Vélites of Florence")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Curial")],
    notes=[LIST_FIG, LP_NOTE,
           "German Wikipedia gives the fusiliers as the 1st and 2nd Fusilier-Grenadiers; they were the Fusilier-Grenadiers and "
           "Fusilier-Chasseurs, about a thousand men each. The Vélites of Turin and Florence, about five hundred each, are the "
           "list's Italian brigade.",
           "The Fusiliers, without the Young Guard regiment the list's brigade wants beside them, show as a historical departure."])
LP_CURIAL["missing"] = [{"name": "Rottembourg's brigade: the Saxon Leib-Grenadier Guard, the Westphalian Guard and the Polish Guard",
                         "reason": "A battalion each of Napoleon's allies' guards, which the Guard list can't take."},
                        {"name": "10/ and 14/1st Guard Foot Artillery", "reason": "The division's two batteries, which the list's Old Guard brigade takes but its fusiliers' brigade doesn't."}]


def yg_div(id_, name, n, summary, brigades, commander, notes=()):
    return force(id_, FIG, name, f"{n} Young Guard Division, Young Guard (Oudinot)", "French", summary, brigades,
                 command=[cmd("fig-div-cmd", commander)], notes=[LIST_FIG, LP_NOTE, YG_ARTY] + list(notes))


def ygb(name, commander, regs, batteries):
    return bde("fig-young-guard-brigade", name, commander, units=[u("fig-yg-foot-arty", b) for b in batteries], regiments=regs)


LP_PACTHOD = yg_div(
    "leipzig-pacthod", "Pacthod's Division", "1st", LP_YG,
    [ygb("Lacoste's Brigade", "Gén. de Brigade Lacoste", [yg("1st Voltigeurs"), yg("2nd Voltigeurs")], ["1/1st Guard Foot Artillery"]),
     ygb("Couloumy's Brigade", "Gén. de Brigade Couloumy", [yg("3rd Voltigeurs"), yg("4th Voltigeurs")], ["2/1st Guard Foot Artillery"]),
     ygb("Gros's Brigade", "Gén. de Brigade Gros", [yg("11th Voltigeurs"), yg("11th Tirailleurs")], ["8/1st Guard Foot Artillery"])],
    "Gén. de Division Pacthod", ["Each regiment had about 970 men."])

LP_BARROIS = yg_div(
    "leipzig-barrois", "Barrois's Division", "2nd", LP_YG,
    [ygb("Poret de Morvan's Brigade", "Gén. de Brigade Poret de Morvan", [yg("1st Tirailleurs"), yg("2nd Tirailleurs"), yg("3rd Tirailleurs")],
         ["3/1st Guard Foot Artillery", "4/1st Guard Foot Artillery"]),
     ygb("Dulong de Rosnay's Brigade", "Gén. de Brigade Dulong de Rosnay", [yg("4th Tirailleurs"), yg("5th Tirailleurs"), yg("6th Tirailleurs")],
         ["12/1st Guard Foot Artillery"])],
    "Gén. de Division Barrois", ["Each regiment had about 875 men."])

LP_DECOUZ = yg_div(
    "leipzig-decouz", "Decouz's Division", "3rd", LP_YG,
    [ygb("Boyer de Rébeval's Brigade", "Gén. de Brigade Boyer de Rébeval", [yg("5th Voltigeurs"), yg("6th Voltigeurs"), yg("7th Voltigeurs")],
         ["9/1st Guard Foot Artillery", "11/1st Guard Foot Artillery"]),
     ygb("Pelet's Brigade", "Gén. de Brigade Pelet", [yg("8th Voltigeurs"), yg("9th Voltigeurs"), yg("7th Tirailleurs")], ["13/1st Guard Foot Artillery"])],
    "Gén. de Division Decouz", ["Each regiment had about 780 men."])

LP_ROGUET = yg_div(
    "leipzig-roguet", "Roguet's Division", "4th", LP_YG,
    [ygb("Flamand's Brigade", "Gén. de Brigade Flamand", [yg("Flanqueurs-Chasseurs", "fig-yg-tirailleurs")],
         ["5/1st Guard Foot Artillery", "6/1st Guard Foot Artillery"]),
     ygb("Marguet's Brigade", "Gén. de Brigade Marguet", [yg("8th Tirailleurs"), yg("9th Tirailleurs"), yg("10th Tirailleurs")], ["7/1st Guard Foot Artillery"])],
    "Gén. de Division Roguet",
    ["The Flanqueurs-Chasseurs, about 1,100 men, are the list's Tirailleurs. German Wikipedia gives Marguet the 7th Tirailleurs, "
     "which it also gives Pelet's brigade; the 8th, with Roguet's division at Dresden, is shown."])

LP_GUARD_CAV = "Nansouty's Guard cavalry rode with Murat against the allied centre on the 16th. "

LP_ORNANO = force(
    "leipzig-ornano", FIG, "Ornano's Guard Cavalry", "1st Guard Cavalry Division (Nansouty)", "French",
    LP_GUARD_CAV + "Ornano's division was the Dutch lancers with two squadrons of the Empress Dragoons, and the Berg chevau-légers.",
    [bde("fig-light-cavalry-brigade", "Colbert's Brigade", "Gén. de Brigade Colbert",
         units=[u("fig-dutch-red-lancers", "2nd (Dutch) Chevau-légers Lanciers"), u("fig-og-horse-arty", "6th Old Guard Horse Artillery")]),
     bde("fig-heavy-cavalry-brigade", "Pinteville's Brigade", "Gén. de Brigade Pinteville",
         units=[u("fig-empress-dragoons", "Empress Dragoons (5th and 6th squadrons)")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Ornano")],
    notes=[LIST_FIG, LP_NOTE, "The 2nd Lancers had ten squadrons, 794 men; the young squadrons of the Empress Dragoons 241."])
LP_ORNANO["missing"] = [{"name": "Berg Chevau-légers", "reason": "Six squadrons of the Grand Duchy of Berg riding with the Guard, which the Guard list can't take."}]

LP_LEFEBVRE = force(
    "leipzig-lefebvre-desnouettes", FIG, "Lefebvre-Desnouettes's Guard Cavalry", "2nd Guard Cavalry Division (Nansouty)", "French",
    LP_GUARD_CAV + "Lefebvre-Desnouettes's division was the young squadrons of the Polish lancers, chasseurs and grenadiers.",
    [bde("fig-light-cavalry-brigade", "Krasinski's Brigade", "Gén. de Brigade Krasinski",
         units=[u("fig-polish-lancers", "1st (Polish) Chevau-légers Lanciers (4th, 5th and 7th squadrons)"),
                u("fig-chasseurs-a-cheval", "Chasseurs à Cheval (6th to 9th squadrons)"), u("fig-og-horse-arty", "5th Old Guard Horse Artillery")]),
     bde("fig-heavy-cavalry-brigade", "Castex's Brigade", "Gén. de Brigade Castex", units=[u("fig-grenadiers-a-cheval-regt", "Grenadiers à Cheval (5th and 6th squadrons)")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Lefebvre-Desnouettes")],
    notes=[LIST_FIG, LP_NOTE, "The Polish lancers had 578 men here, the chasseurs 666 and the grenadiers 307.",
           "The Polish Lancers and the Chasseurs together in one brigade, where the list's takes one or the other, show as a historical departure."])

LP_WALTHER = force(
    "leipzig-walther", FIG, "Walther's Guard Cavalry", "3rd Guard Cavalry Division (Nansouty)", "French",
    LP_GUARD_CAV + "The Guard Dragoons covered the French cavalry when the allied horse drove it back on the guns.",
    [bde("fig-light-cavalry-brigade", "Lion's Brigade", "Gén. de Brigade Lion",
         units=[u("fig-polish-lancers", "1st (Polish) Chevau-légers Lanciers (1st to 3rd squadrons)"), u("fig-chasseurs-a-cheval", "Chasseurs à Cheval"),
                u("fig-og-horse-arty", "3rd Old Guard Horse Artillery")]),
     bde("fig-heavy-cavalry-brigade", "Letort's Brigade", "Gén. de Brigade Letort",
         units=[u("fig-empress-dragoons", "Empress Dragoons"), u("fig-og-horse-arty", "4th Old Guard Horse Artillery")]),
     bde("fig-heavy-cavalry-brigade", "Laferrière's Brigade", "Gén. de Brigade Laferrière", units=[u("fig-grenadiers-a-cheval-regt", "Grenadiers à Cheval")])],
    command=[cmd("fig-div-cmd", "Gén. de Division Walther")],
    notes=[LIST_FIG, LP_NOTE, "The Old Guard squadrons: the chasseurs 922 men, the dragoons 792 and the grenadiers 938.",
           "The Polish Lancers and the Chasseurs together in one brigade, and two heavy brigades, show as historical departures."])
LP_WALTHER["missing"] = [{"name": "1st to 4th Gardes d'Honneur",
                          "reason": "Seven squadrons, about 900 men, one regiment with each brigade; the list has only the Italian Gardes d'Honneur."}]

# --- Murat's right wing: Victor, Poniatowski, Kellermann

LP_VICTOR = "Victor's corps held Wachau on the 16th, and took the Russian columns attacking it in the flank. "

LP_DUBRETON = fr_div(
    "leipzig-dubreton", "Dubreton's Division", "4th Division, II Corps (Victor)", LP_VICTOR,
    [bde("fr-infantry-brigade", "Ferrière's Brigade", "Gén. de Brigade Ferrière", regiments=lines(("24th Léger", ["1", "2", "4"]), ("19th Line", ["1", "2", "4"]))),
     bde("fr-infantry-brigade", "Brun's Brigade", "Gén. de Brigade Brun", regiments=lines(("37th Line", ["1", "2", "4"]), ("56th Line", ["1", "2", "4"]))),
     foot("7/2nd Foot Artillery"),
     bde("fr-artillery-brigade", "II Corps Reserve Artillery (Mongenet)",
         units=[u("fr-heavy-foot-arty", "10/6th Foot Artillery (12-pdrs)"), u("fr-horse-arty", "10/2nd Horse Artillery")])],
    "Gén. de Division Dubreton",
    ["Regiments of 1,140 to 1,440 men. German Wikipedia's entry for the division's artillery repeats the Old Guard's; its "
     "battery is from Nafziger's Dresden return. Victor's reserve, a 12-pdr and a horse battery, is with this division.",
     "The reserve's horse battery, with no cavalry to allow it, shows as a historical departure."])

LP_DUFOUR = fr_div(
    "leipzig-dufour", "Dufour's Division", "5th Division, II Corps (Victor)", LP_VICTOR,
    [bde("fr-infantry-brigade", "d'Estko's Brigade", "Gén. de Brigade d'Estko", regiments=lines(("26th Léger", ["1", "2", "4"]), ("93rd Line", ["1", "2", "4"]))),
     bde("fr-infantry-brigade", "Revest's Brigade", "Gén. de Brigade Revest", regiments=lines(("46th Line", ["1"]), ("72nd Line", ["1"]))),
     foot("13/5th Foot Artillery", "12/8th Foot Artillery")],
    "Gén. de Division Dufour",
    ["Revest's brigade was all that came back of Prince Reuss's from Kulm: a battalion each of the 46th and 72nd.", TWO])

LP_VIAL = fr_div(
    "leipzig-vial", "Vial's Division", "6th Division, II Corps (Victor)", LP_VICTOR,
    [bde("fr-infantry-brigade", "Valory's Brigade", "Gén. de Brigade Valory", regiments=lines(("11th Léger", ["1", "2", "4"]), ("4th Line", ["1", "2", "4"]))),
     bde("fr-infantry-brigade", "Bronikowski's Brigade", "Gén. de Brigade Bronikowski", regiments=lines(("2nd Line", ["1", "2", "4"]), ("18th Line", ["1", "2", "4"]))),
     foot("25/3rd Foot Artillery", "26/3rd Foot Artillery")],
    "Gén. de Division Vial", ["Regiments of 1,380 to 1,600 men. Vial was killed on the 18th.", TWO])

LP_PONIATOWSKI = force(
    "leipzig-poniatowski", GDW, "Poniatowski's Corps", "VIII (Polish) Corps", "French",
    "The Poles held the line of the Pleisse on the French right, at Markkleeberg and Dölitz, on the 16th, and threw "
    "Merveldt's Austrians back over the river, taking Merveldt himself. Napoleon made Poniatowski a marshal during the "
    "battle; on the 19th, covering the retreat, he drowned swimming the Elster.",
    [bde("gdw-infantry-brigade", "Sierawski's Brigade", "Gén. de Brigade Sierawski",
         regiments=[regt("Vistula Regiment", bns("gdw-polish-infantry", "Vistula Regiment", 2)), regt("1st Polish Infantry", bns("gdw-polish-infantry", "1st Polish", 2)),
                    regt("16th Polish Infantry", bns("gdw-polish-infantry", "16th Polish", 2))]),
     bde("gdw-infantry-brigade", "Malachowski's Brigade", "Gén. de Brigade Malachowski",
         regiments=[regt("8th Polish Infantry", bns("gdw-polish-infantry", "8th Polish", 2)), regt("15th Polish Infantry", bns("gdw-polish-infantry", "15th Polish", 2))]),
     bde("gdw-infantry-brigade", "Grabowski's Brigade", "Gén. de Brigade Grabowski",
         regiments=[regt("12th Polish Infantry", bns("gdw-polish-infantry", "12th Polish", 2)), regt("14th Polish Infantry", bns("gdw-polish-infantry", "14th Polish", 2))]),
     bde("gdw-cavalry-brigade", "Umiński's Brigade", "Gén. de Brigade Umiński", units=[u("gdw-uhlan", "Krakus (4 squadrons)", **SMALL)]),
     bde("gdw-divisional-artillery", "Foot Artillery", units=[u("gdw-foot-arty", "Polish Foot Artillery (1st to 4th companies)")])],
    command=[{"unit": "gdw-cmd-poniatowski"}],
    notes=[LIST_GDW, LP_NOTE,
           "Kamieniecki's 26th Division was all the corps' infantry: fourteen battalions of about 350 men. Poniatowski is the "
           "list's named commander. The Vistula Regiment is shown as Polish infantry.",
           "The Krakus, Cracow light horse with lances, about 180 men, are the list's Uhlans with its Small upgrade.",
           "Three infantry brigades, where the list allows two, and three regiments in a brigade, where it takes two, show as historical departures."])
LP_PONIATOWSKI["missing"] = [{"name": "14th Polish Cuirassiers", "reason": "Two squadrons, 120 men, which the Polish list can't take."},
                             {"name": "Reserve artillery", "reason": "Two Polish foot companies, sixteen guns, which the list's reserve can't take."}]

LP_KELLERMANN = force(
    "leipzig-kellermann", GDW, "Kellermann's Polish Cavalry", "IV Cavalry Corps", "French",
    "The Polish uhlans and chasseurs, which rode beside Poniatowski's infantry on the French right.",
    [bde("gdw-cavalry-brigade", "Tolinski's Brigade", "Gén. de Brigade Tolinski",
         units=[u("gdw-chasseur-a-cheval", "1st Polish Chasseurs à Cheval"), u("gdw-uhlan", "3rd Uhlans")]),
     bde("gdw-cavalry-brigade", "Krukowiecki's Brigade", "Gén. de Brigade Krukowiecki",
         units=[u("gdw-uhlan", "6th Uhlans"), u("gdw-uhlan", "8th Uhlans")]),
     bde("gdw-reserve-artillery", "Horse Artillery", units=[u("gdw-horse-arty", "Polish Horse Artillery (two companies of four guns)")])],
    command=[cmd("gdw-div-cmd", "Gén. de Division Kellermann")],
    notes=[LIST_GDW, LP_NOTE, "Sokolnicki's 7th and Sulkowski's 8th Light Cavalry Divisions, a brigade each; four regiments of about 730. "
           "Their two horse companies of four guns are one battery here.",
           "Cavalry with no infantry brigade to allow it, and a horse battery with no infantry battalions, show as historical departures."])

# --- Napoleon's centre: Lauriston, Macdonald, Augereau

LP_LIEBERT = ("Lauriston's and Macdonald's corps held Liebertwolkwitz on the 16th against Klenau's Austrians, lost it and took "
              "it back, and joined the attack behind the Young Guard in the afternoon. ")

LP_ALBERT = fr_div(
    "leipzig-albert", "Albert's Division", "10th Division, V Corps (Lauriston)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Bachelet-Damville's Brigade", "Gén. de Brigade Bachelet-Damville",
         regiments=[provisional("4th Provisional Léger", ["1/4th Provisional Léger", "2/4th Provisional Léger"], True), bn_list(L, "139th Line", ["1", "2", "3"])]),
     bde("fr-infantry-brigade", "Bertrand's Brigade", "Gén. de Brigade Bertrand", regiments=lines(("140th Line", ["1", "2", "3"]), ("141st Line", ["1", "2", "3"]))),
     foot("3/7th Foot Artillery", "4/7th Foot Artillery"),
     bde("fr-light-cavalry-brigade", "Dermoncourt's Brigade", "Gén. de Brigade Dermoncourt", units=cav(ch("2nd", True), ch("6th")))],
    "Gén. de Division Albert",
    [CONSCRIPTS, "Regiments of 530 to 1,440 men. Dermoncourt's corps cavalry, 540 men, is with this division; the 2nd Chasseurs takes the list's Small upgrade.", TWO])

LP_MAISON = fr_div(
    "leipzig-maison", "Maison's Division", "16th Division, V Corps (Lauriston)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Mandeville's Brigade", "Gén. de Brigade Mandeville", regiments=lines(("152nd Line", ["1", "2", "3"]))),
     bde("fr-infantry-brigade", "Simmer's Brigade", "Gén. de Brigade Simmer", regiments=lines(("154th Line", ["1", "2", "3"]))),
     foot("1/1st Foot Artillery", "3/1st Foot Artillery")],
    "Gén. de Division Maison", [CONSCRIPTS, "Two regiments of about 1,100 and 1,300 men.", TWO])
LP_MAISON["missing"] = [{"name": "V Corps reserve artillery", "reason": "Three foot companies and two horse, about twenty guns, more than the list's divisions take."}]

LP_ROCHAMBEAU = fr_div(
    "leipzig-rochambeau", "Rochambeau's Division", "19th Division, V Corps (Lauriston)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Lafitte's Brigade", "Gén. de Brigade Lafitte", regiments=lines(("135th Line", ["1", "2", "3"]))),
     bde("fr-infantry-brigade", "Harlet's Brigade", "Gén. de Brigade Harlet", regiments=lines(("150th Line", ["1", "2", "3"]), ("155th Line", ["1", "2", "3"]))),
     foot("12/5th Foot Artillery", "17/5th Foot Artillery")],
    "Gén. de Division Rochambeau", [CONSCRIPTS, TWO])

LP_LEDRU = fr_div(
    "leipzig-ledru", "Ledru's Division", "31st Division, XI Corps (Macdonald)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Fressinet's Brigade", "Gén. de Brigade Fressinet",
         regiments=[provisional("11th Provisional Demi-brigade", ["1/11th Provisional", "2/11th Provisional", "3/11th Provisional"]),
                    provisional("13th Provisional Demi-brigade", ["1/13th Provisional", "2/13th Provisional", "3/13th Provisional"])]),
     foot("5/1st Foot Artillery")],
    "Gén. de Division Ledru", [CONSCRIPTS, "Two provisional demi-brigades of three battalions, about 1,200 men each."])
LP_LEDRU["missing"] = [{"name": "The Neapolitan brigade (Macdonald)", "reason": "A battalion of the Neapolitan Elite and two of the 4th Neapolitan Light, about 1,200 men, of the Neapolitan list."},
                       {"name": "The Westphalian brigade", "reason": "Two battalions of the 8th Westphalian Line and one of the Light, about 1,200 men, with two Westphalian batteries, of the Westphalian list."}]

LP_GERARD = fr_div(
    "leipzig-gerard", "Gérard's Division", "35th Division, XI Corps (Macdonald)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Hénin's Brigade", "Gén. de Brigade Hénin", regiments=lines(("6th Line", ["3", "4", "7"]), ("112th Line", ["1", "2", "3", "4"])))],
    "Gén. de Division Gérard", ["Zucchi's Italian brigade, the division's other, is a force of its own from the Italian list, with the division's batteries."])

LP_ZUCCHI = force(
    "leipzig-zucchi", IT, "Zucchi's Italian Brigade", "2nd Brigade, 35th Division (Gérard), XI Corps", "French", LP_LIEBERT,
    [bde("it-infantry-brigade", "Zucchi's Brigade",
         regiments=[regt("2nd Italian Light", bns("it-light-infantry", "2nd Italian Light", 2, 2)), regt("5th Italian Line", bns("it-line-infantry", "5th Italian Line", 4))]),
     bde("it-divisional-artillery", "Italian Artillery", units=[u("it-foot-arty", "6/1st Italian Foot Artillery"), u("it-horse-arty", "3rd Italian Horse Artillery")])],
    command=[cmd("it-div-cmd", "Gén. de Brigade Zucchi")],
    notes=[LIST_IT, LP_NOTE, "About 1,600 men. Zucchi, a brigadier, commands the force.",
           "Its two batteries, with six battalions where the list wants eight in the army for each, show as historical departures."])

LP_CHARPENTIER = fr_div(
    "leipzig-charpentier", "Charpentier's Division", "36th Division, XI Corps (Macdonald)", LP_LIEBERT,
    [bde("fr-infantry-brigade", "Simmer's Brigade", "Gén. de Brigade Simmer", regiments=lines(("22nd Léger", ["1", "2", "3", "4"]), ("10th Line", ["4", "6"]))),
     bde("fr-infantry-brigade", "Meunier's Brigade", "Gén. de Brigade Meunier", regiments=lines(("3rd Léger", ["3", "4"]), ("14th Léger", ["3", "4", "7"]))),
     foot("5/1st Foot Artillery", "19/2nd Foot Artillery")],
    "Gén. de Division Charpentier",
    ["Regiments of 770 to 1,540 men. German Wikipedia gives the first brigade to Simmer, with a query, as it does Maison's second.",
     "Three light regiments, where the list allows one in a division, and the division's two foot batteries, where it allows one, show as historical departures."])

LP_MARCHAND = force(
    "leipzig-marchand", CR, "Marchand's Division", "39th Division, XI Corps (Macdonald)", "French",
    "Macdonald's German division, Baden and Hessian regiments. " + LP_LIEBERT.strip(),
    [bde("ocs-baden-infantry-brigade", "Stockhorn's Baden Brigade", "Gen-Maj von Stockhorn",
         units=[u("ocs-foot-arty", "Baden Foot Battery (4 guns)", options=["half-battery"])],
         regiments=[regt("1st Baden Line", bns("ocs-line-infantry", "1st Baden Line", 2)), regt("3rd Baden Line", bns("ocs-line-infantry", "3rd Baden Line", 2))]),
     bde("ocs-hessian-infantry-brigade", "Prince Emil's Hessian Brigade", "Gen-Maj Prince Emil of Hesse",
         units=[u("ocs-foot-arty", "Hessian Foot Battery (3 guns)", options=["half-battery"])],
         regiments=[regt("Hessian Leib-Garde", bns("ocs-hessian-guard", "Hessian Leib-Garde", 2)),
                    regt("Hessian Garde-Füsiliers", [u("ocs-hessian-guard-fusilier", "Hessian Garde-Füsiliers")])]),
     bde("rb-infantry-brigade", "Hessian Leib Regiment", regiments=[regt("Hessian Leib Regiment", bns("rb-line-infantry", "Hessian Leib Regiment", 2))])],
    command=[cmd("cotr-div-cmd", "Gén. de Division Marchand")],
    notes=[LIST_CR, LP_NOTE, "Battalions of about 500 men.",
           "The list's Hessian brigade has only Guard regiments, so the Hessian Leib Regiment, of the line, is a Rheinbund brigade."])

LP_AUGEREAU = "Augereau's small corps of conscripts fought beside Poniatowski's Poles at Markkleeberg on the 16th. "

LP_TURREAU = fr_div(
    "leipzig-turreau", "Turreau's Division", "51st Division, IX Corps (Augereau)", LP_AUGEREAU,
    [bde("fr-infantry-brigade", "Lagarde's Brigade", "Gén. de Brigade Lagarde",
         regiments=[provisional("32nd Provisional Demi-brigade", ["1/32nd Provisional", "2/32nd Provisional"]), bn_list(L, "63rd Line", ["2"])]),
     bde("fr-infantry-brigade", "Aymard's Brigade", "Gén. de Brigade Aymard", regiments=[provisional("34th Provisional Demi-brigade", ["1/34th Provisional", "2/34th Provisional"])]),
     foot("Foot Battery (9 guns)")],
    "Gén. de Division Turreau de Garambouville", [CONSCRIPTS, "Battalions of about 650 men.",
                                                  "Its battery, with five battalions where the list wants six for one, shows as a historical departure."])

LP_SEMELLE = fr_div(
    "leipzig-semelle", "Semellé's Division", "52nd Division, IX Corps (Augereau)", LP_AUGEREAU,
    [bde("fr-infantry-brigade", "Bagneris's Brigade", "Gén. de Brigade Bagneris", regiments=[provisional("37th Provisional Demi-brigade", ["1/37th Provisional", "2/37th Provisional"])]),
     bde("fr-infantry-brigade", "Godard's Brigade", "Gén. de Brigade Godard", regiments=lines(("121st Line", ["6"]), ("86th Line", ["2"]))),
     foot("Foot Battery (3 guns)"),
     bde("fr-light-cavalry-brigade", "Montbrun's Brigade", "Gén. de Brigade Montbrun", units=cav(ch("4th", True)) + [u("fr-wurttemberg-horse-jager", "Würzburg Jäger zu Pferd (1 squadron)", **SMALL)])],
    "Gén. de Division Semellé",
    [CONSCRIPTS, "Augereau's cavalry, Montbrun's brigade, is with this division: a few squadrons, about 450 men, with the list's "
     "Small upgrade. German Wikipedia gives it the 2nd Chasseurs as well, which it also gives Dermoncourt's brigade; the "
     "Würzburg Jäger are the list's German light horse.",
     "Its battery, with four battalions where the list wants six for one, shows as a historical departure."])

# --- The cavalry

LP_MURAT = ("Murat's cavalry, ten thousand French, Italian and Saxon horse, charged in deep columns through the gap "
            "Drouot's guns had opened at Wachau on the 16th, and was driven back on its own guns by the allied cavalry. ")

LP_BERCKHEIM = fr_div(
    "leipzig-berckheim", "Berckheim's Light Cavalry", "1st Light Cavalry Division, I Cavalry Corps (Latour-Maubourg)", LP_MURAT,
    [bde("fr-light-cavalry-brigade", "Montmarie's Brigade", "Gén. de Brigade Montmarie", units=cav(ch("16th"), la("1st"))),
     bde("fr-light-cavalry-brigade", "Piquet's Brigade", "Gén. de Brigade Piquet", units=cav(la("5th"), la("8th"), ("fr-chasseur-a-cheval", "1st Italian Chasseurs à Cheval", False)))],
    "Gén. de Division Berckheim", ["Each regiment about three hundred men. The chevau-légers lanciers are the list's Lancers.", CAV_ONLY])

LP_CORBINEAU = fr_div(
    "leipzig-corbineau", "Corbineau's Hussars", "2nd Light Cavalry Division, I Cavalry Corps (Latour-Maubourg)", LP_MURAT,
    [bde("fr-light-cavalry-brigade", "Coëtlosquet's Brigade", "Gén. de Brigade Coëtlosquet", units=cav(hu("6th"), hu("7th"), hu("8th")))],
    "Gén. de Division Corbineau", ["Each regiment two squadrons, about three hundred men.", CAV_ONLY,
                                   "Three hussar regiments in a brigade, where the list takes two, show as a historical departure."])

LP_CHASTEL = fr_div(
    "leipzig-chastel", "Chastel's Light Cavalry", "3rd Light Cavalry Division, I Cavalry Corps (Latour-Maubourg)", LP_MURAT,
    [bde("fr-light-cavalry-brigade", "Vallin's Brigade", "Gén. de Brigade Vallin", units=cav(ch("8th"), ch("9th"), ch("25th"))),
     bde("fr-light-cavalry-brigade", "Vial's Brigade", "Gén. de Brigade Vial", units=cav(ch("1st"), ch("19th"))),
     horse()],
    "Gén. de Division Chastel", ["Regiments of 290 to 590 men.", CAV_ONLY])

LP_BORDESOULLE = fr_div(
    "leipzig-bordesoulle", "Bordesoulle's Cuirassiers", "1st Heavy Cavalry Division, I Cavalry Corps (Latour-Maubourg)",
    "The cuirassiers at the head of Murat's charge. " + LP_MURAT.strip(),
    [bde("fr-heavy-cavalry-brigade", "Sopransi's Brigade", "Gén. de Brigade Sopransi", units=cav(cu("2nd", True), cu("3rd", True), cu("6th", True))),
     bde("fr-heavy-cavalry-brigade", "Bessières's Brigade", "Gén. de Brigade Bessières", units=cav(cu("9th", True), cu("11th", True), cu("12th", True))),
     horse()],
    "Gén. de Division Bordesoulle",
    ["Regiments of only 100 to 150 men, with the list's Small upgrade.", "Lessing's Saxon cuirassiers are a force of their own from the Saxon list.",
     CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

LP_LESSING = force(
    "leipzig-lessing", SAX, "Lessing's Saxon Cuirassiers", "3rd Brigade, 1st Heavy Cavalry Division (Bordesoulle), I Cavalry Corps", "French",
    "The two Saxon heavy regiments, with Bordesoulle's cuirassiers in Murat's charge. " + LP_MURAT.strip(),
    [bde("sax-cavalry-reserve", "Lessing's Brigade", "Gen-Maj von Lessing",
         units=[u("sax-garde-du-corps", "Garde du Corps"), u("sax-cuirassier", "Zastrow Cuirassiers"), u("sax-horse-arty", "Saxon Horse Artillery (3 guns)", options=["half-battery"])])],
    command=[cmd("sax-div-cmd", "Gen-Maj von Lessing")],
    notes=[LIST_SAX, LP_NOTE, "German Wikipedia gives each regiment four squadrons, about two hundred men, and the brigade's commander with a query.",
           "Cavalry with no infantry brigade to allow it shows as a historical departure."])

LP_DOUMERC = fr_div(
    "leipzig-doumerc", "Doumerc's Heavy Cavalry", "3rd Heavy Cavalry Division, I Cavalry Corps (Latour-Maubourg)", LP_MURAT,
    [bde("fr-heavy-cavalry-brigade", "d'Audenarde's Brigade", "Gén. de Brigade d'Audenarde",
         units=cav(cu("4th", True), cu("7th", True), cu("14th", True), ("fr-dragoon", "Italian Napoleon Dragoons", True))),
     bde("fr-heavy-cavalry-brigade", "Reiset's Brigade", "Gén. de Brigade Reiset", units=cav(dr("7th", True), dr("23rd", True), dr("28th", True), dr("30th", True))),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "Italian Horse Battery")])],
    "Gén. de Division Doumerc",
    ["Regiments of only 50 to 100 men, with the list's Small upgrade.",
     CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, four regiments in each, where it "
     "takes three, and dragoons with cuirassiers in d'Audenarde's, where it takes one or the other, show as historical departures."])

LP_SEBASTIANI = "Sébastiani's corps rode with Macdonald's wing on the French left of the southern front on the 16th. "

LP_ROUSSEL = fr_div(
    "leipzig-roussel", "Roussel d'Hurbal's Light Cavalry", "2nd Light Cavalry Division, II Cavalry Corps (Sébastiani)", LP_SEBASTIANI,
    [bde("fr-light-cavalry-brigade", "Lagrange's Brigade", "Gén. de Brigade Lagrange", units=cav(la("2nd"), ch("11th"), ch("12th"))),
     bde("fr-light-cavalry-brigade", "Dommanget's Brigade", "Gén. de Brigade Dommanget", units=cav(la("4th"), hu("5th"), hu("9th")))],
    "Gén. de Division Roussel d'Hurbal", ["Regiments of 340 to 450 men.", CAV_ONLY])

LP_EXELMANS = fr_div(
    "leipzig-exelmans", "Exelmans's Light Cavalry", "4th Light Cavalry Division, II Cavalry Corps (Sébastiani)", LP_SEBASTIANI,
    [bde("fr-light-cavalry-brigade", "Maurin's Brigade", "Gén. de Brigade Maurin", units=cav(la("6th"), ch("4th"), ch("7th"), ch("20th"))),
     bde("fr-light-cavalry-brigade", "Wathier's Brigade", "Gén. de Brigade Wathier", units=cav(hu("11th"), ch("23rd"), ch("24th")))],
    "Gén. de Division Exelmans",
    ["Regiments of 340 to 450 men.", CAV_ONLY])

LP_ST_GERMAIN = fr_div(
    "leipzig-saint-germain", "Saint-Germain's Heavy Cavalry", "2nd Heavy Cavalry Division, II Cavalry Corps (Sébastiani)", LP_SEBASTIANI,
    [bde("fr-heavy-cavalry-brigade", "d'Haugéranville's Brigade", "Gén. de Brigade d'Haugéranville",
         units=cav(("fr-carabinier", "1st Carabiniers", True), ("fr-carabinier", "2nd Carabiniers", True), cu("1st", True))),
     bde("fr-heavy-cavalry-brigade", "Thiry's Brigade", "Gén. de Brigade Thiry", units=cav(cu("5th", True), cu("8th", True), cu("10th", True)))],
    "Gén. de Division Saint-Germain",
    ["Regiments of 100 to 150 men, with the list's Small upgrade.", CAV_ONLY,
     "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

LP_PAJOL = "The V Cavalry Corps rode in Murat's attack on the 16th. "

LP_PIRE = fr_div(
    "leipzig-pire", "Piré's Light Cavalry", "9th Light Cavalry Division, V Cavalry Corps", LP_PAJOL,
    [bde("fr-light-cavalry-brigade", "Klicki's Brigade", "Gén. de Brigade Klicki", units=cav(hu("3rd"), ch("27th"))),
     bde("fr-light-cavalry-brigade", "Vial's Brigade", "Gén. de Brigade Vial", units=cav(ch("14th", True), ch("26th", True)))],
    "Gén. de Division Piré", ["Regiments of 190 to 400 men; the weakest take the list's Small upgrade.", CAV_ONLY])

LP_LHERITIER = fr_div(
    "leipzig-lheritier", "L'Héritier's Dragoons", "5th Heavy Cavalry Division, V Cavalry Corps", LP_PAJOL,
    [bde("fr-heavy-cavalry-brigade", "Queunot's Brigade", "Gén. de Brigade Queunot", units=cav(dr("2nd"), dr("6th"), dr("11th"))),
     bde("fr-heavy-cavalry-brigade", "Collaert's Brigade", "Gén. de Brigade Collaert", units=cav(dr("13th", True), dr("15th")))],
    "Gén. de Division L'Héritier",
    ["Regiments of 240 to 380 men.", CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

LP_MILHAUD = fr_div(
    "leipzig-milhaud", "Milhaud's Dragoons", "6th Heavy Cavalry Division, V Cavalry Corps", LP_PAJOL,
    [bde("fr-heavy-cavalry-brigade", "Lamotte's Brigade", "Gén. de Brigade Lamotte", units=cav(dr("18th", True), dr("19th"), dr("20th"))),
     bde("fr-heavy-cavalry-brigade", "Montélégier's Brigade", "Gén. de Brigade Montélégier", units=cav(dr("22nd"), dr("25th")))],
    "Gén. de Division Milhaud",
    ["Regiments of 220 to 480 men.", CAV_ONLY, "Two heavy brigades, where the list allows one for each two infantry brigades, show as a historical departure."])

# --- Bertrand at Lindenau, and the garrison

LP_LINDENAU = ("Bertrand's corps was sent west on the 16th to hold Lindenau and the road over the Elster against Gyulai's "
               "Austrians; on the 18th it drove them off, opening the only way out of Leipzig, by which the army retreated. ")

LP_MORAND = fr_div(
    "leipzig-morand", "Morand's Division", "12th Division, IV Corps (Bertrand)", LP_LINDENAU,
    [bde("fr-infantry-brigade", "Bellair's Brigade", "Gén. de Brigade Bellair", regiments=lines(("8th Léger", ["1", "2", "3", "4"]))),
     bde("fr-infantry-brigade", "Toussaint's Brigade", "Gén. de Brigade Toussaint", regiments=lines(("13th Line", ["1", "2", "3", "4"]))),
     bde("fr-infantry-brigade", "Hulot's Brigade", "Gén. de Brigade Hulot", regiments=lines(("23rd Line", ["1", "2", "4"]), ("137th Line", ["1", "2", "3"]))),
     foot("1/2nd Foot Artillery", "3/2nd Foot Artillery")],
    "Gén. de Division Morand", ["Regiments of 1,200 to 1,600 men.", TWO])

LP_FONTANELLI = force(
    "leipzig-fontanelli", IT, "Fontanelli's Italians", "15th Division, IV Corps (Bertrand)", "French", LP_LINDENAU,
    [bde("it-infantry-brigade", "Saint-Andrea's Brigade", "Gén. de Brigade Saint-Andrea",
         regiments=[regt("1st Italian Light", bns("it-light-infantry", "1st Italian Light", 2)), regt("6th Italian Line", [u("it-line-infantry", "6th Italian Line")])]),
     bde("it-infantry-brigade", "Martel's Brigade", "Gén. de Brigade Martel",
         regiments=[regt("1st Italian Line", [u("it-line-infantry", "1st Italian Line")]), regt("4th Italian Line", [u("it-line-infantry", "4th Italian Line")])]),
     bde("it-infantry-brigade", "Moroni's Brigade", "Gén. de Brigade Moroni",
         regiments=[regt("Milan Guards", [u("it-line-infantry", "Milan Guards")]), regt("7th Italian Line", [u("it-line-infantry", "7th Italian Line")])]),
     bde("it-divisional-artillery", "Italian Artillery", units=[u("it-foot-arty", "Italian Foot Battery")])],
    command=[cmd("it-div-cmd", "Gén. de Division Fontanelli")],
    notes=[LIST_IT, LP_NOTE, "Worn down at Dennewitz and Wartenburg, the division had 1,862 men, battalions of about 260; the list's "
           "Small upgrade would suit them. The Milan Guards are shown as line infantry.",
           "Its battery, with seven battalions where the list wants eight for one, shows as a historical departure."])

LP_FRANQUEMONT = force(
    "leipzig-franquemont", WT, "Franquemont's Württembergers", "38th Division, IV Corps (Bertrand)", "French", LP_LINDENAU,
    [bde("wt-light-infantry-brigade", "Stockmayer's Light Battalion", "Gen-Maj von Stockmayer",
         units=[u("wt-light-infantry", "I/Württemberg Light Infantry")]),
     bde("wt-infantry-brigade", "Stockmayer's Line Battalion", regiments=[regt("Württemberg Line", [u("wt-line-infantry", "III/Württemberg Line")])]),
     bde("wt-cavalry-brigade", "Jett's Brigade", "Gen-Maj von Jett",
         units=[u("wt-chevauleger", "1st Chevau-légers 'Prince Adam' (1 squadron)"), u("wt-chevauleger", "3rd Chevau-légers 'Duke Louis' (1 squadron)"),
                u("wt-horse-arty", "Württemberg Horse Battery")])],
    command=[cmd("wt-div-cmd", "Gen-Lt von Franquemont")],
    notes=[LIST_WT, LP_NOTE, "All that was left of the Württemberg division after Dennewitz and Wartenburg: two battalions of four hundred "
           "and two squadrons of ninety."])
LP_FRANQUEMONT["missing"] = [{"name": "Wolff's brigade", "reason": "A squadron each of Westphalian and Hessian chevau-légers, about 180 men, of other lists."}]

LP_MARGARON = fr_div(
    "leipzig-margaron", "Margaron's Garrison", "Garrison of Leipzig", "The garrison of Leipzig itself, with the dragoon regiments of drafts that had come up to the army.",
    [bde("fr-infantry-brigade", "Bertrand's Brigade", "Gén. de Brigade Bertrand",
         regiments=lines(("35th Léger", ["4"]), ("132nd Line", ["1"]), ("138th Line", ["1"])) +
                   [provisional("1st Provisional Line", ["1/1st Provisional Line", "2/1st Provisional Line"])]),
     bde("fr-heavy-cavalry-brigade", "Provisional Dragoons", units=cav(("fr-dragoon", "1st Provisional Dragoons", False), ("fr-dragoon", "2nd Provisional Dragoons", False)))],
    "Gén. de Division Margaron",
    ["Battalions of 350 to 970 men; the two provisional dragoon regiments about 850 each.",
     "Four regiments in the brigade, where the list takes three, and a heavy brigade with one infantry brigade, where it wants two, show as historical departures."])
LP_MARGARON["missing"] = [{"name": "Hochberg's Baden brigade", "reason": "The Baden Jäger battalion and two battalions of the 2nd Baden Infantry, about 2,400 men, of the Confederation list."}]

# ================================================================ The allies: the Army of Bohemia

LP_AU_RIGHT = ("On the 16th Merveldt's corps attacked across the Pleisse at Connewitz and Dölitz on the allied right; "
               "Merveldt rode into the Polish lines and was taken. ")
LP_GYULAI = ("Gyulai's corps attacked Lindenau from the west on the 16th, and was driven off by Bertrand on the 18th, leaving "
             "the French their road out. ")
LP_KLENAU = "Klenau's corps attacked Liebertwolkwitz on the 16th, took it and was thrown out again. "
LP_RESERVE = ("The Austrian reserve crossed the Pleisse on the 16th, and its grenadiers drove the Poles and French out of "
              "Markkleeberg. ")
LP_SOUTH18 = "On the 18th the Austrians took Lössnig and fought for Dölitz. "


def au_div(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, AU, name, formation, "Austrian", summary, brigades, command=[cmd("at-inf-div-cmd", commander)],
                 notes=[LIST_AU, LP_AL_NOTE] + list(notes))


def grenz(n, name="Grenz Battalion"):
    return [u("at-grenz", f"{name} {i}" if n > 1 else name) for i in range(1, n + 1)]


LANDWEHR = "Its Landwehr battalion is shown as German line infantry."

LP_M_LIECHTENSTEIN = au_div(
    "leipzig-m-liechtenstein", "Moritz Liechtenstein's Light Division", "1st Light Division, Austrian Advanced Guard",
    "The Austrian light troops on the right, along the Pleisse and Elster, on the 16th.",
    [bde("at-advanced-guard-brigade", "Hardegg's Brigade", "Gen-Maj Count Hardegg",
         units=[u("at-jager", "1st Jäger Battalion"), u("at-jager", "2nd Jäger Battalion"), u("at-chevauleger", "Kaiser Franz Chevau-légers (CL 1)"),
                u("at-cavalry-arty", "3-pdr Horse Battery")]),
     bde("at-advanced-guard-brigade", "Scheither's Brigade", "Gen-Maj Scheither",
         units=[u("at-jager", "7th Jäger Battalion"), u("at-grenz", "Broder Grenz (IR 7)"), u("at-dragoon", "Levenehr Dragoons (DR 4)"),
                u("at-chevauleger", "Vincent Chevau-légers (CL 4)"), u("at-cavalry-arty", "Horse Battery")])],
    "FML Prince Moritz Liechtenstein",
    ["Two advanced guard brigades with no line infantry brigade to allow them, and a Grenz battalion with no line battalions, show as historical departures."])

LP_BUBNA = au_div(
    "leipzig-bubna", "Bubna's Light Division", "2nd Light Division, Austrian Advanced Guard",
    "Bubna's light division marched with Bennigsen's army, and came up on the east on the 18th; its hussars drove back the "
    "French who had retaken Paunsdorf.",
    [bde("at-advanced-guard-brigade", "Zechmeister's Brigade", "Gen-Maj Zechmeister",
         units=[u("at-grenz", "Grenz Battalion"), u("at-jager", "Jäger Battalion"), u("at-hussar", "Liechtenstein Hussars (HR 7)"),
                u("at-cavalry-arty", "6-pdr Horse Battery")]),
     bde("at-advanced-guard-brigade", "Neipperg's Brigade", "Gen-Maj Count Neipperg",
         units=[u("at-jager", "Jäger Battalion"), u("at-hussar", "Kaiser Franz Hussars (HR 1)"), u("at-cavalry-arty", "6-pdr Horse Battery")]),
     bde("at-line-infantry-brigade", "Wieland's Brigade", "Col Wieland",
         regiments=[regt("Archduke Rainer Infantry (IR 11)", [u("at-infantry-german", "Archduke Rainer"), u("at-infantry-german", "Landwehr Battalion")])]),
     bde("at-light-cavalry-brigade", "Wieland's Hussars", units=[u("at-hussar", "Blankenstein Hussars (HR 6)")])],
    "FML Count Bubna",
    [LANDWEHR, "Wieland's battalion of the Archduke Rainer regiment and the Landwehr are one regiment here, and his hussars a light cavalry brigade.",
     "Two advanced guard brigades, a line brigade of one regiment with hussars, and a Grenz battalion with too few line battalions, show as historical departures."])


LP_BUBNA["missing"] = [{"name": "Wieland's 3-pdr foot battery", "reason": "A battery with a brigade of two battalions, which the list's line brigade can't take."}]

LP_LEDERER = au_div(
    "leipzig-lederer", "Lederer's Light Division", "Light Division, II Corps (Merveldt)", LP_AU_RIGHT,
    [bde("at-advanced-guard-brigade", "Sorenberg's Brigade", "Gen-Maj Sorenberg",
         units=[u("at-grenz", "Grenz Battalion"), u("at-hussar", "Kienmayer Hussars (HR 8)"), u("at-dragoon", "Archduke Johann Dragoons (DR 1)"),
                u("at-cavalry-arty", "Horse Battery")]),
     au_bde("Longueville's Brigade", "Gen-Maj Longueville", [au("Strauch Infantry (IR 24)", 2), au("Bellegarde Infantry (IR 44)", 2)])],
    "FML Lederer",
    ["Two companies of its Strauch regiment (IR 24) took the manor at Dölitz from the Poles on the 16th.",
     "Two cavalry regiments with one Grenz battalion in Sorenberg's brigade, where the list wants as many battalions, and a "
     "brigade battery with four line battalions, where it wants six, show as historical departures."])

LP_A_LIECHTENSTEIN = au_div(
    "leipzig-a-liechtenstein", "Alois Liechtenstein's Division", "Line Division, II Corps (Merveldt)", LP_AU_RIGHT,
    [au_bde("Klopstein's Brigade", "Gen-Maj Klopstein", [au("Kaunitz Infantry (IR 20)", 3), au("Wenzel Colloredo Infantry (IR 56)", 3)]),
     bde("at-line-infantry-brigade", "Mecsery's Brigade", "Gen-Maj Mecsery", units=[u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")],
         regiments=[au("Vogelsang Infantry (IR 47)", 3), regt("Reuss-Greiz Infantry (IR 18)", bns("at-infantry-german", "Reuss-Greiz", 2) + [u("at-infantry-german", "Landwehr Battalion")])])],
    "FML Prince Alois Liechtenstein",
    [AU_BDE, LANDWEHR, "Millar calls the first brigade's commander Ensbruck; he was Klopstein von Ennsbruck.",
     "Regiments of three battalions, where the list takes two, show as historical departures."])
LP_A_LIECHTENSTEIN["missing"] = [{"name": "II Corps reserve artillery", "reason": "A 12-pdr and two 6-pdr position batteries, more than the corps' divisions take."}]

LP_CRENNEVILLE = au_div(
    "leipzig-crenneville", "Crenneville's Light Division", "Light Division, III Corps (Gyulai)", LP_GYULAI,
    [bde("at-advanced-guard-brigade", "Hecht's Brigade", "Gen-Maj Hecht",
         units=grenz(2) + [u("at-chevauleger", "Klenau Chevau-légers (CL 5, 7 squadrons)"), u("at-cavalry-arty", "Horse Battery")]),
     bde("at-light-cavalry-brigade", "Rosenberg Chevau-légers", units=[u("at-chevauleger", "Rosenberg Chevau-légers (CL 6)")])],
    "FML Count Crenneville",
    ["Millar gives Hecht's brigade both chevau-léger regiments; the Rosenberg regiment is a brigade of its own here.",
     "An advanced guard and a light cavalry brigade with no line infantry brigade to allow them, and Grenz battalions with no line battalions, show as historical departures."])

LP_MURRAY = au_div(
    "leipzig-murray", "Murray's Division", "Line Division, III Corps (Gyulai)", LP_GYULAI,
    [au_bde("Lamezan-Salins's Brigade", "Gen-Maj Lamezan-Salins", [au("Würzburg Infantry (IR 7)", 3), au("Archduke Ludwig Infantry (IR 8)", 3)]),
     au_bde("Weigl's Brigade", "Gen-Maj Weigl", [au("Mariassy Infantry (IR 37)", 2, True), au("Ignaz Gyulai Infantry (IR 60)", 2, True)])],
    "FML Count Murray",
    [AU_BDE, "The Mariassy and Ignaz Gyulai regiments, recruited in Hungary, are the list's Hungarian infantry.",
     "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])

LP_P_HOMBURG = au_div(
    "leipzig-philipp-hessen-homburg", "Philipp of Hessen-Homburg's Division", "Line Division, III Corps (Gyulai)", LP_GYULAI,
    [au_bde("Czollich's Brigade", "Gen-Maj Czollich", [au("Kottulinsky Infantry (IR 41)", 3), au("Kaiser Infantry (IR 1)", 2)]),
     au_bde("Grimmer's Brigade", "Gen-Maj Grimmer", [au("Kollowrat Infantry (IR 36)", 2), au("Fröhlich Infantry (IR 28)", 3)])],
    "FML Prince Philipp of Hessen-Homburg",
    [AU_BDE, "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])
LP_P_HOMBURG["missing"] = [{"name": "III Corps reserve artillery", "reason": "A 12-pdr and two 6-pdr position batteries, more than the corps' divisions take."}]

LP_WEISSENWOLF = au_div(
    "leipzig-weissenwolf", "Weissenwolf's Grenadiers", "Grenadier Division, Austrian Reserve (Hessen-Homburg)", LP_RESERVE + LP_SOUTH18.strip(),
    [bde("at-grenadier-brigade", "Koller's Brigade", "Gen-Maj Baron Koller",
         units=[u("at-grenadier", f"{n} Grenadier Battalion") for n in ("Czarnotzky", "Obermeyer", "Berger", "Oklopsia")] + [u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")]),
     bde("at-grenadier-brigade", "Fürstenwärther's Brigade", "Gen-Maj Fürstenwärther",
         units=[u("at-grenadier", f"{n} Grenadier Battalion") for n in ("Habinay", "Portner", "Fischer", "Rüber")] + [u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")])],
    "FML Count Weissenwolf",
    ["Eight grenadier battalions, each named for its commander.",
     "Two grenadier brigades with no line infantry brigade to allow them, and their brigade batteries, show as historical departures."])

LP_BIANCHI = force(
    "leipzig-bianchi", AU, "Bianchi's Division", "Line Division, Austrian Reserve (Hessen-Homburg)", "Austrian",
    "Bianchi's Hungarians, who crossed the Pleisse with the reserve on the 16th and threw the French out of Lössnig on the 18th.",
    [au_bde("Philipp of Hessen-Homburg's Brigade", "Gen-Maj Prince Philipp of Hessen-Homburg",
            [au("Hiller Infantry (IR 2)", 2, True), au("Hieronymus Colloredo Infantry (IR 33)", 2, True)]),
     au_bde("Haugwitz's Brigade", "Gen-Maj Count Haugwitz", [au("Simbschen Infantry (IR 48)", 2, True), au("Hessen-Homburg Infantry (IR 19)", 2, True)]),
     au_bde("Quallenberg's Brigade", "Gen-Maj Quallenberg", [au("Esterházy Infantry (IR 32)", 2, True), au("Davidovich Infantry (IR 34)", 2, True)])],
    command=[{"unit": "at-cmd-bianchi"}],
    notes=[LIST_AU, LP_AL_NOTE, "Bianchi is the book's named commander.", AU_BDE,
           "All six regiments were recruited in Hungary, and are the list's Hungarian infantry.",
           "Hungarian regiments only, where the list wants as many German, and three brigade batteries, where it allows one for "
           "each six line battalions, show as historical departures."])

LP_NOSTITZ = au_div(
    "leipzig-nostitz", "Nostitz's Cuirassiers", "Cuirassier Corps, Austrian Reserve", "The Austrian cuirassiers, who charged Murat's horse on the 16th as it was driven back from the allied centre.",
    [bde("at-heavy-cavalry-brigade", "Rothkirch's Brigade", "Gen-Maj Rothkirch",
         units=[u("at-cuirassier", "Archduke Franz Cuirassiers (CR 2)"), u("at-cuirassier", "Archduke Ferdinand Cuirassiers (CR 4)")]),
     bde("at-heavy-cavalry-brigade", "Auersperg's Brigade", "Gen-Maj Auersperg",
         units=[u("at-cuirassier", "Hohenzollern Cuirassiers (CR 8)"), u("at-cuirassier", "Sommariva Cuirassiers (CR 5)")]),
     bde("at-heavy-cavalry-brigade", "Kuttalek's Brigade", "Gen-Maj Kuttalek",
         units=[u("at-cuirassier", "Albert Cuirassiers (CR 3)"), u("at-cuirassier", "Lothringen Cuirassiers (CR 7)")])],
    "FML Count Nostitz",
    ["Klebelsberg's 1st Cuirassier Division (the first two brigades) and Civalart's 2nd; regiments of four and six squadrons.",
     "Three heavy brigades with no line infantry brigade to allow them show as a historical departure."])

LP_HARDEGG = au_div(
    "leipzig-hardegg", "Hardegg's Light Division", "Light Division, I Corps (Colloredo)", "Colloredo's corps, of Barclay's southern wing, fought on the allied right by the Pleisse on the 18th. " + LP_SOUTH18.strip(),
    [bde("at-advanced-guard-brigade", "Raigecourt's Brigade", "Gen-Maj Raigecourt",
         units=grenz(2) + [u("at-dragoon", "Riesch Dragoons (DR 6)"), u("at-hussar", "Hessen-Homburg Hussars (HR 4)"), u("at-cavalry-arty", "Battery")])],
    "FML Count Hardegg",
    ["An advanced guard brigade with no line infantry brigade to allow it, and Grenz battalions with no line battalions, show as historical departures."])

LP_I_CORPS = "Colloredo's corps, of Barclay's southern wing, fought on the allied right by the Pleisse on the 18th, where the Austrians took Lössnig and fought for Dölitz. "

LP_WIMPFFEN = au_div(
    "leipzig-wimpffen", "Wimpffen's Division", "Line Division, I Corps (Colloredo)", LP_I_CORPS,
    [au_bde("Giffing's Brigade", "Gen-Maj Giffing", [au("Froon Infantry (IR 54)", 3), au("Devaux Infantry (IR 25)", 3)]),
     bde("at-line-infantry-brigade", "Czerwenka's Brigade", "Gen-Maj Czerwenka", units=[u("at-6pdr-brigade-battery", "6-pdr Brigade Battery")],
         regiments=[au("Argenteau Infantry (IR 35)", 2), regt("Erbach Infantry (IR 42)", bns("at-infantry-german", "Erbach", 2) + [u("at-infantry-german", "Landwehr Battalion")])])],
    "FML Baron Wimpffen",
    [AU_BDE, LANDWEHR, "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])

LP_GRETH = au_div(
    "leipzig-greth", "Greth's Division", "Line Division, I Corps (Colloredo)", LP_I_CORPS,
    [au_bde("Mumb's Brigade", "Gen-Maj Mumb von Mühlheim", [au("Czartoryski Infantry (IR 9)", 2), au("de Ligne Infantry (IR 30)", 3)]),
     au_bde("Quasdanovich's Brigade", "Gen-Maj Quasdanovich", [au("Albert Gyulai Infantry (IR 21)", 2), au("Reuss-Plauen Infantry (IR 17)", 3)])],
    "FML Greth",
    [AU_BDE, "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])
LP_GRETH["missing"] = [{"name": "I Corps reserve artillery", "reason": "A 12-pdr and two 6-pdr position batteries, more than the corps' divisions take."}]

LP_MOHR = au_div(
    "leipzig-mohr", "Mohr's Light Division", "Light Division, IV Corps (Klenau)", LP_KLENAU,
    [bde("at-advanced-guard-brigade", "Paumgartten's Brigade", "Gen-Maj Paumgartten",
         units=[u("at-grenz", "1st Walachian Grenz (IR 16)"), u("at-grenz", "I/Walachian-Illyrian Grenz (IR 13)"), u("at-grenz", "II/Walachian-Illyrian Grenz (IR 13)"),
                u("at-hussar", "Palatinal Hussars (HR 12)"), u("at-cavalry-arty", "6-pdr Horse Battery")]),
     bde("at-light-cavalry-brigade", "Paumgartten's Cavalry", units=[u("at-hussar", "Archduke Ferdinand Hussars (HR 3)"), u("at-chevauleger", "Hohenzollern Chevau-légers (CL 2)"),
                                                                    u("at-cavalry-arty", "6-pdr Horse Battery")])],
    "FML Baron Mohr",
    ["Millar gives the division as one brigade; its second and third cavalry regiments are a light cavalry brigade here, with the second horse battery.",
     "An advanced guard brigade with three Grenz battalions, where it takes two, a light cavalry brigade, both with no line "
     "infantry brigade to allow them, and a horse battery with a brigade of two regiments, where the list wants three, show "
     "as historical departures."])

LP_HOHENLOHE = au_div(
    "leipzig-hohenlohe", "Hohenlohe-Bartenstein's Division", "Line Division, IV Corps (Klenau)", LP_KLENAU,
    [au_bde("Schäffer's Brigade", "Gen-Maj Schäffer", [au("Joseph Colloredo Infantry (IR 57)", 2), au("Zach Infantry (IR 15)", 3)]),
     au_bde("Splényi's Brigade", "Gen-Maj Splényi", [au("Württemberg Infantry (IR 40)", 3), au("Lindenau Infantry (IR 29)", 3)])],
    "FML Prince Hohenlohe-Bartenstein", [AU_BDE, "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])

LP_MAYER = au_div(
    "leipzig-mayer", "Mayer's Division", "Line Division, IV Corps (Klenau)", LP_KLENAU,
    [au_bde("Abele's Brigade", "Gen-Maj Abele", [au("Alois Liechtenstein Infantry (IR 12)", 3), au("Coburg Infantry (IR 22)", 3)]),
     au_bde("de Best's Brigade", "Gen-Maj de Best", [au("Archduke Karl Infantry (IR 3)", 2), au("Kerpen Infantry (IR 49)", 2)]),
     bde("at-heavy-cavalry-brigade", "Desfours's Brigade", "Gen-Maj Count Desfours", units=[u("at-cuirassier", "Kaiser Franz Cuirassiers (CR 1)")]),
     bde("at-light-cavalry-brigade", "O'Reilly Chevau-légers", units=[u("at-chevauleger", "O'Reilly Chevau-légers (CL 3)")])],
    "FML Mayer",
    [AU_BDE, "Klenau's corps cavalry, Desfours's brigade of a cuirassier and a chevau-léger regiment, is with this division, "
     "split into a heavy and a light brigade as the list takes them.",
     "Two brigade batteries, where the list allows one for each six line battalions, and regiments of three battalions, where it takes two, show as historical departures."])
LP_MAYER["missing"] = [{"name": "IV Corps reserve artillery", "reason": "A 12-pdr and a 3-pdr battery, more than the corps' divisions take."}]

# --- The Russians and Prussians of the Army of Bohemia

LP_WACHAU_AL = ("On the 16th Wittgenstein's columns attacked the French line at Wachau and Liebertwolkwitz; Eugen's corps, "
                "caught in the flank and under Drouot's grand battery, was cut to pieces. ")
LP_PROBST = "On the 18th the column under Wittgenstein attacked Probstheida, the bloodiest fighting of the battle. "


def pairs(names, total, unit="ru-inf-combined-grenadier"):
    """Regiments Millar gives together, "Perm and Mogilev: 4 battalions", split as evenly as they go"""
    n = len(names)
    return [ru_regt(name, total // n + (1 if i < total % n else 0), unit) for i, name in enumerate(names)]


def jpairs(names, total):
    return pairs(names, total, "ru-jager")


LP_GORCHAKOV = force(
    "leipzig-gorchakov", RU, "Gorchakov's Corps", "I Corps, Wittgenstein's column", "Russian",
    LP_WACHAU_AL + "Helfreich's division turned the Poles out of Markkleeberg. " + LP_PROBST.strip(),
    [ru_bde("ru-jager-brigade", "Mezentsov's Jäger", "", jpairs(["23rd Jäger", "24th Jäger"], 4)),
     ru_bde("ru-infantry-brigade", "Vlastov's Brigade", "Maj-Gen Vlastov", pairs(["Sevsk Infantry", "Kaluga Infantry"], 4), units=[u("ru-position-arty", "Position Battery")]),
     ru_bde("ru-infantry-brigade", "Lukov's Brigade", "Maj-Gen Lukov",
            [ru_regt("Perm Infantry", 2), regt("Mogilev Infantry with Grand Duchess Catherine's Battalion",
                                               bns("ru-inf-combined-grenadier", "Mogilev Infantry", 2) + [u("ru-volunteer-jager", "Grand Duchess Catherine's Battalion")])],
            units=[u("ru-light-arty", "Light Battery")]),
     ru_bde("ru-jager-brigade", "Winstof's Brigade", "Maj-Gen Winstof", jpairs(["25th Jäger", "26th Jäger"], 4)),
     ru_bde("ru-infantry-brigade", "Helfreich's Infantry", "", pairs(["Tenginsk Infantry", "Estonia Infantry"], 4), units=[u("ru-light-arty", "Light Battery")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Prince Gorchakov")],
    notes=[LIST_RU, LP_AL_NOTE,
           "Mezentsov's 5th Division (the first three brigades) and Helfreich's 14th (the last two), with the corps' three batteries.",
           "Grand Duchess Catherine's Battalion, raised from the militia, is attached to the Mogilev regiment as the list's Volunteer Jäger.",
           "Two Jäger brigades, where the list allows one, show as a historical departure."])

LP_EUGEN = force(
    "leipzig-eugen", RU, "Eugen of Württemberg's Corps", "II Corps, Wittgenstein's column", "Russian",
    LP_WACHAU_AL + "Eugen, under fire all day, held his broken battalions together. " + LP_PROBST.strip(),
    [ru_bde("ru-jager-brigade", "Shakhovskoi's Jäger", "", jpairs(["20th Jäger", "21st Jäger"], 4), units=[u("ru-position-arty", "Position Battery")]),
     ru_bde("ru-infantry-brigade", "Shakhovskoi's First Brigade", "", pairs(["Murom Infantry", "Reval Infantry"], 4), units=[u("ru-light-arty", "Light Battery")]),
     ru_bde("ru-infantry-brigade", "Shakhovskoi's Second Brigade", "", pairs(["Chernigov Infantry", "Selenginsk Infantry"], 4)),
     ru_bde("ru-infantry-brigade", "Reibnitz's Brigade", "Col Reibnitz", pairs(["Kremenchug Infantry", "Minsk Infantry"], 4), units=[u("ru-position-arty", "Position Battery")]),
     ru_bde("ru-infantry-brigade", "Fedorov's Brigade", "Col Fedorov", pairs(["Tobolsk Infantry", "Volhynia Infantry"], 4)),
     ru_bde("ru-jager-brigade", "Pyshnitsky's Jäger", "", [jager("4th Jäger", 2), jager("34th Jäger", 2)])],
    command=[{"unit": "ru-cmd-eugene-wurttemberg"}],
    notes=[LIST_RU, LP_AL_NOTE,
           "Prince Eugen of Württemberg is one of the list's named commanders. Shakhovskoi's 3rd Division (the first three "
           "brigades) and Pyshnitsky's 4th (the last three); Millar gives the 4th and 34th Jäger to the 4th Division's two "
           "brigades, and they're a Jäger brigade here.",
           "Four infantry brigades and two Jäger, where the list allows three and one, show as historical departures.",
           "The corps' two horse batteries are left out."])

LP_KLEIST = force(
    "leipzig-kleist", PR15, "Kleist's Corps", "II Corps, Kleist's column", "Prussian",
    "Kleist's brigades fought beside the Russians at Markkleeberg and Wachau on the 16th: Klüx's took Wachau and was shot "
    "out of it, and four battalions of Prince August's were caught in the open by Poniatowski's guns and horse. On the 18th "
    "Kleist's brigades led the attacks on Probstheida, and were thrown back by the Guard artillery and Murat's cuirassiers.",
    [pi("9th Brigade (Klüx)", "Gen-Maj von Klüx",
        [("1st West Prussian Infantry", [(M, "I/1st West Prussian Infantry"), (M, "II/1st West Prussian Infantry"), (F_, "F/1st West Prussian Infantry")]),
         ("6th Reserve Infantry", [(M, "I/6th Reserve Infantry"), (M, "II/6th Reserve Infantry"), (M, "III/6th Reserve Infantry")]),
         ("7th Silesian Landwehr", [(LW, "I/7th Silesian Landwehr"), (LW, "II/7th Silesian Landwehr")])],
        [u("pr15-schutzen", "Silesian Schützen (2 companies)"), u("pr15-mounted-landwehr-attached", "1st Silesian Landwehr Cavalry (1 squadron)"),
         u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pi("10th Brigade (Pirch)", "Gen-Maj von Pirch I",
        [("2nd West Prussian Infantry", [(M, "I/2nd West Prussian Infantry"), (M, "II/2nd West Prussian Infantry"), (F_, "F/2nd West Prussian Infantry")]),
         ("7th Reserve Infantry", [(M, "I/7th Reserve Infantry"), (M, "II/7th Reserve Infantry"), (M, "III/7th Reserve Infantry")]),
         ("9th Silesian Landwehr", [(LW, f"{r}/9th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-mounted-landwehr-attached", "Silesian Landwehr Cavalry (2 squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pi("11th Brigade (Zieten)", "Gen-Maj von Zieten",
        [("1st Silesian Infantry", [(M, "I/1st Silesian Infantry"), (M, "II/1st Silesian Infantry"), (F_, "F/1st Silesian Infantry")]),
         ("10th Reserve Infantry", [(M, "I/10th Reserve Infantry"), (M, "II/10th Reserve Infantry"), (M, "III/10th Reserve Infantry")]),
         ("8th Silesian Landwehr", [(LW, f"{r}/8th Silesian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-schutzen", "Silesian Schützen"), u("pr15-hussar-attached", "Neumark Dragoons"),
         u("pr15-mounted-landwehr-attached", "1st Silesian Landwehr Cavalry (1 squadron)"), u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pi("12th Brigade (Prince August)", "Gen-Maj Prince August of Prussia",
        [("2nd Silesian Infantry", [(M, "I/2nd Silesian Infantry"), (M, "II/2nd Silesian Infantry"), (F_, "F/2nd Silesian Infantry")]),
         ("11th Reserve Infantry", [(M, "I/11th Reserve Infantry"), (M, "II/11th Reserve Infantry"), (M, "III/11th Reserve Infantry")]),
         ("10th Silesian Landwehr", [(LW, "I/10th Silesian Landwehr"), (LW, "II/10th Silesian Landwehr")])],
        [u("pr15-hussar-attached", "Silesian Uhlans"), u("pr15-mounted-landwehr-attached", "1st Silesian Landwehr Cavalry (1 squadron)"),
         u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pc("Reserve Cavalry (Wrangel)", "Gen-Maj von Wrangel",
        [u("pr15-dragoon", "East Prussian Cuirassiers"), u("pr15-dragoon", "Silesian Cuirassiers"), u("pr15-dragoon", "Brandenburg Cuirassiers"),
         u("pr15-horse-arty", "Horse Battery")]),
     pc("Reserve Cavalry (Mutius)", "Col von Mutius",
        [u("pr15-mounted-landwehr", "7th Silesian Landwehr Cavalry"), u("pr15-mounted-landwehr", "8th Silesian Landwehr Cavalry"), u("pr15-horse-arty", "Horse Battery")],
        landwehr=True),
     pres(u("pr15-heavy-arty", "12-pdr Foot Battery"), u("pr15-heavy-arty", "12-pdr Foot Battery"), u("pr15-foot-arty", "6-pdr Foot Battery"),
          u("pr15-horse-arty", "6-pdr Horse Battery"))],
    command=[cmd("pr15-corps-cmd", "Gen-Lt von Kleist")],
    notes=[PR_LIST, LP_AL_NOTE, PR_WHOLE, PR_SUB,
           "Röder commanded the reserve cavalry, Wrangel's cuirassiers and Mutius's Landwehr. The list has no cuirassiers: "
           "Wrangel's are its Dragoons, its only heavy cavalry. The Neumark Dragoons and Silesian Uhlans with the brigades are "
           "its attached Hussars, the only line cavalry it lets a brigade take.",
           "Reserve regiments of three battalions and Landwehr of four, where the list takes two and three, Schützen with two "
           "brigades, where it allows them with one, line cavalry attached to two brigades, where it allows one, three "
           "cuirassier regiments in Wrangel's brigade, where it takes two, a Landwehr and a line cavalry brigade together, and "
           "more reserve batteries than it takes, show as historical departures."])
LP_KLEIST["missing"] = [{"name": "Two 6-pdr foot batteries and the howitzer battery", "reason": "The rest of Braun's reserve artillery, more than the list takes."}]

LP_PAHLEN = force(
    "leipzig-pahlen", RU, "Pahlen's Cavalry", "Cavalry Corps, Wittgenstein's column", "Russian",
    "Wittgenstein's cavalry, which met Murat's charge at Wachau on the 16th in smaller, handier bodies and drove it back on "
    "its guns.",
    [bde("ru-light-cavalry-brigade", "Rüdinger's Brigade", "Maj-Gen Rüdinger", units=[u("ru-hussar", "Grodno Hussars"), u("ru-hussar", "Sumy Hussars")]),
     bde("ru-light-cavalry-brigade", "Lissanevich's Brigade", "Maj-Gen Lissanevich",
         units=[u("ru-hussar", "Lubny Hussars (4 squadrons)"), u("ru-uhlan", "Chuguev Uhlans (6 squadrons)")]),
     bde("ru-cossack-brigade", "Ilovaisky's Brigade", "Maj-Gen Ilovaisky XII",
         units=[u("ru-mounted-cossack", "Don Cossacks"), u("ru-mounted-cossack", "Don Cossacks"), u("ru-mounted-cossack", "Don Cossacks"),
                u("ru-irregular-mounted-cossack", "Tatar Regiment")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Count Pahlen")],
    notes=[LIST_RU, LP_AL_NOTE, "Millar doesn't name the Cossack regiments; the Tatars are the list's irregular Cossacks.",
           "Two light cavalry brigades and a Cossack brigade with no infantry brigade to allow them show as historical departures."])

LP_PLATOV = force(
    "leipzig-platov", RU, "Platov's Cossacks", "Cossack Corps, Army of Bohemia", "Russian",
    "Platov's Cossacks; on the 18th his heavy guns opened on the Saxons round Paunsdorf.",
    [bde("ru-cossack-brigade", "Bergmann's Brigade", "Lt-Col Bergmann", units=[u("ru-mounted-cossack", "Don Cossacks") for _ in range(4)]),
     bde("ru-cossack-brigade", "Platov's Second Brigade", units=[u("ru-mounted-cossack", "Don Cossacks") for _ in range(5)])],
    command=[{"unit": "ru-cmd-platov"}],
    notes=[LIST_RU, LP_AL_NOTE, "Platov is one of the list's named commanders. Millar doesn't name the nine regiments.",
           "Two Cossack brigades with no infantry brigade to allow them show as a historical departure."])

LP_PISAREV = force(
    "leipzig-pisarev", RU, "Pisarev's Grenadiers", "1st Grenadier Division, III (Grenadier) Corps (Raevsky)", "Russian",
    "The Russian grenadiers came up behind Wachau on the 16th to stop the French breakthrough, and on the 18th Raevsky led "
    "the third assault on Probstheida, which took the gardens before the Guard threw it back.",
    [ru_bde("ru-grenadier-brigade", "Kniazhnin's Brigade", "Maj-Gen Kniazhnin", pairs(["Count Arakcheyev Grenadiers", "Ekaterinoslav Grenadiers"], 4, "ru-grenadier"),
            units=[u("ru-position-arty", "Position Battery")]),
     ru_bde("ru-grenadier-brigade", "Sulima's Brigade", "Maj-Gen Sulima", pairs(["St Petersburg Grenadiers", "Tauride Grenadiers"], 2, "ru-grenadier")),
     ru_bde("ru-grenadier-brigade", "Yemelianov's Brigade", "Col Yemelianov", pairs(["Pernau Grenadiers", "Kexholm Grenadiers"], 4, "ru-grenadier"))],
    command=[{"unit": "ru-cmd-raevsky"}],
    notes=[LIST_RU, LP_AL_NOTE, "Raevsky, the corps commander, is one of the book's named commanders; Pisarev commanded the division.",
           "Three grenadier brigades, where the list allows one, and grenadiers with no infantry brigade to allow them, show as historical departures."])

LP_CHOGLOKOV = force(
    "leipzig-choglokov", RU, "Choglokov's Grenadiers", "2nd Grenadier Division, III (Grenadier) Corps (Raevsky)", "Russian",
    "Raevsky's second grenadier division, with the first at Wachau on the 16th and Probstheida on the 18th.",
    [ru_bde("ru-grenadier-brigade", "Levin's Brigade", "Maj-Gen Levin", pairs(["Kiev Grenadiers", "Moscow Grenadiers"], 4, "ru-grenadier"),
            units=[u("ru-position-arty", "Position Battery")]),
     ru_bde("ru-grenadier-brigade", "Damas's Brigade", "Maj-Gen Damas", pairs(["Astrakhan Grenadiers", "Fanagoria Grenadiers"], 2, "ru-grenadier"),
            units=[u("ru-light-arty", "Light Battery")]),
     ru_bde("ru-grenadier-brigade", "Hesse's Brigade", "Maj-Gen Hesse", pairs(["Siberia Grenadiers", "Little Russia Grenadiers"], 4, "ru-grenadier"))],
    command=[cmd("ru-div-cmd", "Maj-Gen Choglokov")],
    notes=[LIST_RU, LP_AL_NOTE, "The corps' three batteries are split between its divisions here.",
           "Three grenadier brigades, where the list allows one, and grenadiers with no infantry brigade to allow them, show as historical departures."])

GUARD_DEP = ("Guard brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, "
             "show as historical departures.")

LP_ROSEN = force(
    "leipzig-rosen", RU, "Rosen's Guard Division", "1st Guard Infantry Division, V (Guard) Corps (Yermolov)", "Russian",
    "The Russian Guard, which came up at Wachau on the 16th, formed square and stopped the Young Guard and Murat's horse there.",
    [bde("ru-guard-infantry-brigade", "Potemkin's Brigade", "Maj-Gen Prince Potemkin", units=[u("ru-guard-position-arty", "Guard 12-pdr Battery")],
         regiments=[guard("Preobrazhensky Guard", 3), guard("Semenovsky Guard", 3)]),
     bde("ru-guard-infantry-brigade", "Bistrom's Brigade", "Maj-Gen Bistrom", units=[u("ru-guard-light-arty", "Guard 6-pdr Battery")],
         regiments=[guard("Izmailovsky Guard", 2), guard("Guard Jäger", 2, "ru-life-guard-jager")])],
    command=[cmd("ru-div-cmd", "Maj-Gen Baron Rosen")], notes=[LIST_RU, LP_AL_NOTE, GUARD_DEP])

LP_UDOM = force(
    "leipzig-udom", RU, "Udom's Guard Division", "2nd Guard Infantry Division, V (Guard) Corps (Yermolov)", "Russian",
    "The Guard's second division, at Wachau with the first on the 16th; on the 18th the Tsar held it back.",
    [bde("ru-guard-infantry-brigade", "Kryzhanovsky's Brigade", "Maj-Gen Kryzhanovsky", units=[u("ru-guard-light-arty", "Guard 6-pdr Battery")],
         regiments=[guard("Lithuania Guard", 2), guard("Life Guard Grenadiers", 2)]),
     bde("ru-guard-infantry-brigade", "Sheltukhin's Brigade", "Maj-Gen Sheltukhin II", regiments=[guard("Finland Guard", 2), guard("Pavlov Grenadiers", 2)])],
    command=[cmd("ru-div-cmd", "Maj-Gen Udom")],
    notes=[LIST_RU, LP_AL_NOTE, "The Life Guard and Pavlov Grenadiers, raised to the Guard in 1813, are the list's Life Guard infantry.", GUARD_DEP])

LP_PR_GUARD = force(
    "leipzig-prussian-guard", PR15, "The Prussian Guard", "Prussian Guard, Allied Reserve", "Prussian",
    "The Prussian Guard came up at Wachau with the Russian Guard on the 16th to stop the French breakthrough.",
    [pi("Guard Brigade (Alvensleben)", "Lt-Col von Alvensleben",
        [("1st Foot Guards", [(M, "I/1st Foot Guards"), (M, "II/1st Foot Guards"), (F_, "F/1st Foot Guards")]),
         ("2nd Foot Guards", [(M, "I/2nd Foot Guards"), (M, "II/2nd Foot Guards"), (F_, "F/2nd Foot Guards")])],
        [u("pr15-schutzen", "Guard Jäger Battalion"), u("pr15-foot-arty", "Guard Foot Battery")]),
     pc("Guard Cavalry (La Roche-Aymon)", "Lt-Col Marquis de La Roche-Aymon",
        [u("pr15-dragoon", "Garde du Corps"), u("pr15-hussar", "Guard Light Cavalry"), u("pr15-horse-arty", "Guard Horse Battery (Willmann)")])],
    command=[cmd("pr15-corps-cmd", "Lt-Col von Alvensleben")],
    notes=[PR_LIST, LP_AL_NOTE,
           "Millar gives each Guard regiment four battalions; they had three, as Nafziger's Dresden return gives them. The "
           "Guard cavalry rode with Depreradovich's cuirassiers.",
           "The list has no Guard: the Foot Guards are its Musketeers and Fusiliers with its Veteran upgrade, the Guard Jäger "
           "its attached Schützen, the Garde du Corps its Dragoons and the Guard Light Cavalry its Hussars.",
           "A cavalry brigade with one infantry brigade, where the list wants more for it, and no Landwehr in the brigade show as historical departures."])

LP_GOLITSYN = "Golitsyn's cuirassiers came up at Wachau on the 16th, and charged Murat's horse as it was driven back. "

LP_DEPRERADOVICH = force(
    "leipzig-depreradovich", RU, "Depreradovich's Guard Cuirassiers", "1st Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian",
    "The Guard's heavy horse. " + LP_GOLITSYN.strip(),
    [bde("ru-guard-heavy-cavalry-brigade", "Arsenyev's Brigade", "Maj-Gen Arsenyev",
         units=[u("ru-chevalier-guard", "Chevalier Guard (6 squadrons)"), u("ru-life-guard-horse", "Horse Guard (6 squadrons)")]),
     bde("ru-guard-heavy-cavalry-brigade", "Rosen's Brigade", "Maj-Gen Rosen",
         units=[u("ru-life-guard-cuirassier", "Leib Cuirassiers (4 squadrons)"), u("ru-life-guard-cuirassier", "Empress's Cuirassiers (4 squadrons)"),
                u("ru-guard-horse-arty", "Guard Horse Battery")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Depreradovich")],
    notes=[LIST_RU, LP_AL_NOTE, "The Leib and Empress's Cuirassiers, raised to the Guard in 1813, are the list's Life Guard Cuirassiers.",
           "Guard heavy brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, show as historical departures."])

LP_KRETOV = force(
    "leipzig-kretov", RU, "Kretov's Cuirassiers", "2nd Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian", LP_GOLITSYN,
    [bde("ru-heavy-cavalry-brigade", "Karatiev's Brigade", "Maj-Gen Karatiev",
         units=[u("ru-cuirassier", "Astrakhan Cuirassiers"), u("ru-cuirassier", "Ekaterinoslav Cuirassiers")]),
     bde("ru-heavy-cavalry-brigade", "Leontiev's Brigade", "Maj-Gen Leontiev",
         units=[u("ru-cuirassier", "Glukhov Cuirassiers"), u("ru-cuirassier", "Pskov Cuirassiers"), u("ru-horse-arty", "Horse Battery")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Kretov")],
    notes=[LIST_RU, LP_AL_NOTE, "Four squadrons each.", "Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])

LP_DUKA = force(
    "leipzig-duka", RU, "Duka's Cuirassiers", "3rd Cuirassier Division, Reserve Cavalry (Golitsyn)", "Russian", LP_GOLITSYN,
    [bde("ru-heavy-cavalry-brigade", "Gudovich's Brigade", "Maj-Gen Gudovich",
         units=[u("ru-cuirassier", "Military Order Cuirassiers"), u("ru-cuirassier", "Little Russia Cuirassiers")]),
     bde("ru-heavy-cavalry-brigade", "Levashov's Brigade", "Maj-Gen Levashov", units=[u("ru-cuirassier", "Novgorod Cuirassiers"), u("ru-cuirassier", "Starodub Cuirassiers")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Duka")],
    notes=[LIST_RU, LP_AL_NOTE, "Four squadrons each.", "Heavy cavalry with no infantry brigade to allow it shows as a historical departure."])

LP_SHEVICH = force(
    "leipzig-shevich", RU, "Shevich's Guard Light Cavalry", "Guard Light Cavalry Division, Reserve Cavalry (Golitsyn)", "Russian",
    "The Guard's dragoons, uhlans, hussars and Cossacks; on the 16th the Life Guard Cossacks charged Murat's horse at Wachau "
    "beside the cuirassiers.",
    [bde("ru-guard-light-cavalry-brigade", "Chalikov's Brigade", "Maj-Gen Chalikov",
         units=[u("ru-lg-dragoon", "Guard Dragoons (6 squadrons)"), u("ru-life-guard-uhlan", "Guard Uhlans (6 squadrons)")]),
     bde("ru-guard-light-cavalry-brigade", "Hussars and Cossacks",
         units=[u("ru-lg-hussar", "Guard Hussars (6 squadrons)"), u("ru-life-guard-cossack", "Life Guard Cossacks (4 squadrons)")])],
    command=[cmd("ru-div-cmd", "Gen-Lt Shevich")],
    notes=[LIST_RU, LP_AL_NOTE, "The Black Sea Cossack squadron of the Guard is left out.",
           "Guard light brigades with no line brigades to allow them, and the Guard making up more than a quarter of the force, show as historical departures."])

# ================================================================ Ney's wing, the north and east

from liberation_1813 import (ML_BRAYER, ML_COMPANS, ML_DELMAS, ML_DOMBROWSKI, ML_FRIEDERICHS, ML_LAGRANGE, ML_LORGE, ML_NORMANN,
                             ML_NOTE, ML_YORCK)

LP_EAST = ("Ney's wing held the eastern front on the 18th, between Schönefeld and Paunsdorf, against Langeron's Russians, "
           "Bülow's Prussians and Bernadotte's army; in the afternoon the Saxons went over, and Langeron took Schönefeld. ")
LP_ML_NOTE = "After Nafziger's order of battle for Möckern, two days before; German Wikipedia gives its regiments as he does."


def at_leipzig(f, id_, summary):
    """A Möckern force as it fought on the 18th, its notes carried over with Möckern's source named for them"""
    notes = [LP_ML_NOTE if n == ML_NOTE else n for n in f["notes"]]
    return again(f, id_, summary, notes)


LP_COMPANS = at_leipzig(ML_COMPANS, "leipzig-compans",
                        "Marmont's corps, beaten at Möckern on the 16th, held Schönefeld on the 18th until Langeron's Russians stormed it in the evening; "
                        "the village burned in the fighting.")
LP_LAGRANGE = at_leipzig(ML_LAGRANGE, "leipzig-lagrange", "Marmont's second division, at Schönefeld with the first on the 18th. " + LP_EAST.strip())
LP_FRIEDERICHS = at_leipzig(ML_FRIEDERICHS, "leipzig-friederichs", "Marmont's third division, at Schönefeld on the 18th. " + LP_EAST.strip())
LP_NORMANN = at_leipzig(ML_NORMANN, "leipzig-normann",
                        "Marmont's Württemberg cavalry, which went over to the allies on the 18th with the Saxons. " + LP_EAST.strip())
LP_BRAYER = at_leipzig(ML_BRAYER, "leipzig-brayer", "Souham's leading division, marched between the fronts on the 16th. " + LP_EAST.strip())
LP_DELMAS = at_leipzig(ML_DELMAS, "leipzig-delmas", "Souham's second division, marched between the fronts on the 16th. " + LP_EAST.strip())

LP_RICARD = fr_div(
    "leipzig-ricard", "Ricard's Division", "11th Division, III Corps (Souham)", "Souham's third division. " + LP_EAST.strip(),
    [bde("fr-infantry-brigade", "Charrière's Brigade", "Gén. de Brigade Charrière",
         regiments=lines(("9th Léger", ["3", "4", "6"]), ("50th Line", ["2", "3", "4"]), ("65th Line", ["3", "4"]))),
     bde("fr-infantry-brigade", "Vergez's Brigade", "Gén. de Brigade Vergez", regiments=lines(("142nd Line", ["1", "2", "3"]), ("144th Line", ["1", "2", "3"]))),
     foot("5/9th Foot Artillery", "19/7th Foot Artillery")],
    "Gén. de Division Ricard", [CONSCRIPTS, "Regiments of 750 to 1,130 men.", TWO])

LP_REYNIER = ("Reynier's corps came up late, on the 17th, and stood round Paunsdorf on the 18th; Platov's guns and the British "
              "rockets fell on it there, and in the afternoon its Saxons went over to the allies. ")

LP_GUILLEMINOT = fr_div(
    "leipzig-guilleminot", "Guilleminot's Division", "13th Division, VII Corps (Reynier)", "The French division of Reynier's corps. " + LP_REYNIER.strip(),
    [bde("fr-infantry-brigade", "Gruyer's Brigade", "Gén. de Brigade Gruyer",
         regiments=lines(("1st Léger", ["4"]), ("18th Léger", ["1", "2"]), ("7th Line", ["3"]), ("156th Line", ["1"]))),
     bde("fr-infantry-brigade", "Lejeune's Brigade", "Gén. de Brigade Lejeune",
         regiments=lines(("Illyrian Regiment", ["2"]), ("52nd Line", ["3"]), ("67th Line", ["3"]), ("101st Line", ["2", "3"]))),
     foot("Foot Battery")],
    "Gén. de Division Guilleminot",
    ["Battalions of about five hundred men. German Wikipedia numbers it the 31st Division; it was the 13th. The Illyrian "
     "Regiment, raised in Napoleon's Adriatic provinces, is shown as line infantry.",
     "Four regiments in each brigade, where the list takes three, and two light regiments, where it allows one in a division, show as historical departures."])

LP_DURUTTE = fr_div(
    "leipzig-durutte", "Durutte's Division", "32nd Division, VII Corps (Reynier)",
    "Durutte's French held Paunsdorf with the Saxons until the rockets and Bülow's Prussians drove them out; left alone when "
    "the Saxons went over, they fell back on Sellerhausen.",
    [bde("fr-infantry-brigade", "Devaux's Brigade", "Gén. de Brigade Devaux", regiments=lines(("35th Léger", ["1"]), ("132nd Line", ["3"]), ("131st Line", ["3"]))),
     bde("fr-infantry-brigade", "Jarry's Brigade", "Gén. de Brigade Jarry",
         regiments=lines(("36th Léger", ["1"]), ("133rd Line", ["3"])) + [regt("Würzburg Infantry", [u("fr-rheinbund-infantry", "3/Würzburg Infantry")])]),
     foot("Foot Battery")],
    "Gén. de Division Durutte",
    ["Single battalions of about five hundred men. The Würzburg battalion is the list's Rheinbund infantry.",
     "Two light regiments, where the list allows one in a division, show as a historical departure."])

LP_ZESCHAU = force(
    "leipzig-zeschau", SAX, "Zeschau's Saxons", "24th Division, VII Corps (Reynier)", "French",
    "The Saxon division, with Reynier at Paunsdorf on the 18th. In the afternoon, as Bülow's Prussians came on, its "
    "battalions marched over to the allies, five thousand men and their guns, and Lindenau's hussars and uhlans with them.",
    [bde("sax-infantry-brigade", "Brause's Brigade", "Gen-Maj von Brause",
         units=[u("sax-grenadier", "Grenadier Battalion von Spiegel"), u("sax-foot-arty", "Saxon Foot Battery")],
         regiments=[regt("Line Battalions", [u("sax-musketeer", "Infantry Regiment von Steindel"), u("sax-musketeer", "Infantry Regiment Prinz Friedrich August"),
                                             u("sax-musketeer", "Infantry Regiment von Rechten")]),
                    regt("Saxon Light Infantry", [u("sax-light-infantry", "I/Saxon Light Infantry")])]),
     bde("sax-infantry-brigade", "Ryssel's Brigade", "Gen-Maj von Ryssel",
         units=[u("sax-grenadier", "Grenadier Battalion von Anger"), u("sax-foot-arty", "Saxon Foot Battery")],
         regiments=[regt("Infantry Regiment von Niesemeuschel", [u("sax-musketeer", "Infantry Regiment von Niesemeuschel")]),
                    regt("Saxon Light Infantry and Jäger", [u("sax-light-infantry", "II/Saxon Light Infantry"), u("sax-light-infantry", "Saxon Jäger")])]),
     bde("sax-cavalry-brigade", "Lindenau's Brigade", "Gen-Maj von Lindenau",
         units=[u("sax-hussar", "Saxon Hussars (6 squadrons)"), u("sax-uhlan", "Saxon Uhlans (5 squadrons)"), u("sax-horse-arty", "Saxon Horse Battery")])],
    command=[cmd("sax-div-cmd", "Gen-Lt von Zeschau")],
    notes=[LIST_SAX, LP_NOTE,
           "Single battalions of 160 to 900 men, grouped into regiments here as the list takes them. German Wikipedia's 'von "
           "Speidel' is the Steindel regiment. The Saxon Jäger, about nine hundred, are shown as light infantry, the list having no Jäger.",
           "Reynier's corps cavalry, Lindenau's Saxon hussars and uhlans, is with this division, with the corps' Saxon horse battery.",
           "Three line battalions together in Brause's brigade, where the list's regiment takes two, and a foot battery with each "
           "brigade, of five and four battalions where it wants six for one, show as historical departures."])

LP_ARRIGHI = "Arrighi's cavalry stood north of the city, and on the 17th Lanskoi's Russian hussars charged it and drove it back with heavy losses. "
LP_LORGE = at_leipzig(ML_LORGE, "leipzig-lorge", "The chasseurs of Arrighi's corps. " + LP_ARRIGHI.strip())

LP_FOURNIER = fr_div(
    "leipzig-fournier", "Fournier's Light Cavalry", "6th Light Cavalry Division, III Cavalry Corps (Arrighi)", "Squadrons of hussars and chasseurs. " + LP_ARRIGHI.strip(),
    [bde("fr-light-cavalry-brigade", "Fournier's First Brigade", units=cav(ch("29th", True), ch("31st", True), hu("1st"))),
     bde("fr-light-cavalry-brigade", "Ameil's Brigade", "Gén. de Brigade Ameil", units=cav(hu("2nd"), hu("4th", True), hu("12th", True))),
     bde("fr-divisional-artillery", "Horse Artillery", units=[u("fr-horse-arty", "Horse Artillery (half battery)", options=["half-battery"])])],
    "Gén. de Division Fournier",
    ["Squadrons of 30 to 350 men, one or two of each regiment; the weakest take the list's Small upgrade. German Wikipedia "
     "gives the first brigade to Merlin, whom it also gives Lorge's second.", CAV_ONLY,
     "Three hussar regiments in Ameil's brigade, where the list takes two, show as a historical departure."])

LP_DEFRANCE = fr_div(
    "leipzig-defrance", "Defrance's Heavy Cavalry", "4th Heavy Cavalry Division, III Cavalry Corps (Arrighi)", "Squadrons of dragoons. " + LP_ARRIGHI.strip(),
    [bde("fr-heavy-cavalry-brigade", "Axamitowski's Brigade", "Gén. de Brigade Axamitowski",
         units=cav(("fr-dragoon", "4th and 5th Dragoons", False), ("fr-dragoon", "12th Dragoons", False), ("fr-dragoon", "14th and 24th Dragoons", True))),
     bde("fr-heavy-cavalry-brigade", "Quinette's Brigade", "Gén. de Brigade Quinette",
         units=cav(("fr-dragoon", "16th and 17th Dragoons", False), ("fr-dragoon", "21st, 26th and 27th Dragoons", False), cu("13th", True)))],
    "Gén. de Division Defrance",
    ["A squadron each of eleven regiments, 33 to 340 men; those of the same brigade are put together here as units of two "
     "or three hundred.", CAV_ONLY,
     "Two heavy brigades, where the list allows one for each two infantry brigades, and a cuirassier squadron with dragoons in "
     "Quinette's, where it takes one or the other, show as historical departures."])

LP_DOMBROWSKI = at_leipzig(ML_DOMBROWSKI, "leipzig-dombrowski",
                           "Dombrowski's Poles held Wiederitzsch against Langeron on the 16th, and Gohlis against Sacken on the 17th, "
                           "until they were driven back on Pfaffendorf.")

# --- The Army of Silesia

LP_LANGERON = ("Langeron's corps took Gross- and Klein-Wiederitzsch from Dombrowski's Poles on the 16th. On the 18th it crossed "
               "the Parthe on pontoons at Mockau and stormed Schönefeld, which was taken and lost again until the evening. ")


def rcorps(id_, name, formation, summary, brigades, commander, notes=()):
    return force(id_, RU, name, formation, "Russian", summary, brigades,
                 command=[commander if isinstance(commander, dict) else cmd("ru-div-cmd", commander)], notes=[LIST_RU, LP_AL_NOTE] + list(notes))


def inf(name, commander, regs, units=()):
    return ru_bde("ru-infantry-brigade", name, commander, regs, units=list(units))


def jag(name, commander, regs, units=()):
    return ru_bde("ru-jager-brigade", name, commander, regs, units=list(units))


LP_ST_PRIEST = rcorps(
    "leipzig-saint-priest", "Saint-Priest's Corps", "VIII Corps (Langeron's group), Army of Silesia", LP_LANGERON,
    [jag("Bistrom's Brigade", "Maj-Gen Bistrom II", jpairs(["1st Jäger", "33rd Jäger"], 3), [u("ru-position-arty", "Position Battery")]),
     inf("Turgenev's Brigade", "Col Turgenev", pairs(["Ekaterinburg Infantry", "Rylsk Infantry"], 3), [u("ru-light-arty", "Light Battery")]),
     inf("Karpenko's Brigade", "Maj-Gen Karpenko", pairs(["Yelets Infantry", "Polotsk Infantry"], 3)),
     jag("Kharitonov's Brigade", "Lt-Col Kharitonov", jpairs(["30th Jäger", "48th Jäger"], 4)),
     inf("Kern's Brigade", "Maj-Gen Kern", pairs(["Ryazan Infantry", "Belozersk Infantry"], 4), [u("ru-light-arty", "Light Battery")]),
     inf("Chertov's Brigade", "Lt-Col Chertov", pairs(["Wilmanstrand Infantry", "Brest Infantry"], 4))],
    "Gen-Lt Count Saint-Priest",
    ["Gurialov's 11th Division (the first three brigades) and Pillar's 17th (the last three), with the corps' three batteries.",
     "Four infantry brigades and two Jäger, where the list allows three and one, show as historical departures."])

LP_OLSUFIEV = rcorps(
    "leipzig-olsufiev", "Olsufiev's Corps", "IX Corps (Langeron's group), Army of Silesia", LP_LANGERON,
    [jag("Tikhanovsky's Brigade", "Col Tikhanovsky", jpairs(["12th Jäger", "22nd Jäger"], 3), [u("ru-light-arty", "Light Battery")]),
     inf("Anensur's and Tern's Brigades", "Col Tern", [ru_regt("Kolyvan Infantry", 2)] + pairs(["Kozlov Infantry", "Vitebsk Infantry"], 2)),
     jag("Grimbladt's Brigade", "Col Grimbladt", jpairs(["10th Jäger", "38th Jäger"], 2)),
     inf("Poltaratsky's Brigade", "Col Poltaratsky", pairs(["Apsheron Infantry", "Nasheburg Infantry"], 3)),
     inf("Yuskov's Brigade", "Col Yuskov", pairs(["Ryazhsk Infantry", "Yakutsk Infantry"], 2))],
    "Gen-Lt Olsufiev",
    ["Kornilov's 15th Division (the first two brigades, Anensur's Kolyvan regiment put with Tern's) and Udom II's 9th (the "
     "last three). Millar gives Poltaratsky's regiments as the Anapa and Nasheburg; the 9th Division's were the Apsheron and Nasheburg.",
     "Two Jäger brigades, where the list allows one, and three regiments in a brigade, where it takes two, show as historical departures."])
LP_OLSUFIEV["missing"] = [{"name": "Horse Battery", "reason": "The corps' horse battery, with no cavalry to take it."}]

LP_KAPTSEVICH = rcorps(
    "leipzig-kaptsevich", "Kaptsevich's Corps", "X Corps (Langeron's group), Army of Silesia", LP_LANGERON,
    [jag("Reren's Jäger", "Col Reren", jpairs(["7th Jäger", "37th Jäger"], 3), [u("ru-position-arty", "Position Battery")]),
     inf("Reren's Infantry", "", [ru_regt("Old Ingermanland Infantry", 2)], [u("ru-light-arty", "Light Battery")]),
     inf("Shenshin's Brigade", "Maj-Gen Shenshin II", pairs(["Arkhangelsk Infantry", "Schlüsselburg Infantry"], 3), [u("ru-position-arty", "Position Battery")]),
     jag("Durnovo's Brigade", "Col Durnovo", jpairs(["29th Jäger", "45th Jäger"], 4), [u("ru-light-arty", "Light Battery")]),
     inf("Shkapsky's Brigade", "Maj-Gen Shkapsky", pairs(["Vyatka Infantry", "Staroskol Infantry", "Olonets Infantry"], 5))],
    "Gen-Lt Kaptsevich",
    ["Urusov's 8th Division (the first three brigades) and Turchaninov's 22nd (the last two). Millar gives Reren's Jäger as "
     "the 7th and 38th; the 8th Division's were the 7th and 37th. Four of the corps' seven foot batteries are here.",
     "Two Jäger brigades, where the list allows one, three regiments in Shkapsky's, where it takes two, and two position "
     "batteries, where it allows one for each nine battalions, show as historical departures."])
LP_KAPTSEVICH["missing"] = [{"name": "Three more foot batteries and a Cossack horse battery", "reason": "The rest of the corps' artillery, more than the list's brigades take."}]

LP_KORFF = rcorps(
    "leipzig-korff", "Korff's Cavalry", "I Cavalry Corps (Langeron's group), Army of Silesia", LP_LANGERON,
    [bde("ru-light-cavalry-brigade", "Emmanuel's Dragoons", "Maj-Gen Emmanuel",
         units=[u("ru-dragoon", "Kargopol Dragoons"), u("ru-dragoon", "Kiev Dragoons")]),
     bde("ru-light-cavalry-brigade", "Kinburn and Tver Dragoons", units=[u("ru-dragoon", "Kinburn Dragoons (2 squadrons)"), u("ru-dragoon", "Tver Dragoons (2 squadrons)")]),
     bde("ru-light-cavalry-brigade", "Horse Jäger", units=[u("ru-mounted-jager", "Arzamas Horse Jäger"), u("ru-mounted-jager", "Seversk Horse Jäger")]),
     bde("ru-light-cavalry-brigade", "Pahlen's Horse Jäger", "Col Pahlen", units=[u("ru-mounted-jager", "Lithuania Horse Jäger"), u("ru-mounted-jager", "Dorpat Horse Jäger")]),
     bde("ru-cossack-brigade", "Witte's Cossacks", "Maj-Gen de Witte", units=[u("ru-mounted-cossack", "Cossacks") for _ in range(4)])],
    "Gen-Lt Baron Korff",
    ["Regiments of two to four squadrons. Millar doesn't name the Cossack regiments.",
     "Four light cavalry brigades and a Cossack brigade with no infantry brigade to allow them show as historical departures."])

LP_SACKEN = rcorps(
    "leipzig-sacken", "Sacken's Corps", "XI Corps, Army of Silesia",
    "Sacken's Russians attacked Dombrowski's Poles at Gohlis on the 17th and drove them back on Pfaffendorf, and on the 18th "
    "and 19th fought into the northern suburbs.",
    [jag("Akhlestyshev's Brigade", "Col Akhlestyshev", jpairs(["8th Jäger", "39th Jäger"], 3), [u("ru-position-arty", "Position Battery")]),
     inf("Agalin's and Zass's Brigades", "Maj-Gen Zass II", [ru_regt("Yaroslavl Infantry", 2)] + pairs(["Crimea Infantry", "Belostok Infantry"], 3),
         [u("ru-light-arty", "Light Battery")]),
     inf("Rakhmanov's Brigade", "Col Rakhmanov", pairs(["Okhotsk Infantry", "Kamchatka Infantry"], 4), [u("ru-position-arty", "Position Battery")]),
     jag("Kologrivov's Brigade", "Maj-Gen Kologrivov", jpairs(["49th Jäger", "50th Jäger"], 3)),
     inf("Stavitsky's Brigade", "Col Stavitsky", pairs(["Vilna Infantry", "Simbirsk Infantry"], 2), [u("ru-light-arty", "Light Battery")]),
     inf("Alexeiev's Brigade", "Col Alexeiev", pairs(["Odessa Infantry", "Tarnopol Infantry"], 2))],
    "Gen-Lt Baron Sacken",
    ["Lieven's 10th Division (the first two brigades, Agalin's Yaroslavl regiment put with Zass's), Repninsky's 16th (the "
     "third) and Neverovsky's 27th (the last three). Millar gives Zass's second regiment as the Belozersk, which he also "
     "gives the 17th Division; the 10th Division's was the Belostok.",
     "Four infantry brigades and two Jäger, where the list allows three and one, and three regiments in a brigade, where it "
     "takes two, show as historical departures."])
LP_SACKEN["missing"] = [{"name": "Horse battery", "reason": "The corps' horse battery, with no cavalry to take it."}]

LP_VASILCHIKOV = rcorps(
    "leipzig-vasilchikov", "Vasilchikov's Cavalry", "IV Cavalry Corps, Army of Silesia",
    "Sacken's cavalry. On the 17th Lanskoi's hussar division, at Blücher's order, charged Arrighi's cavalry north of the "
    "city and drove it back with heavy losses.",
    [bde("ru-light-cavalry-brigade", "Yurkovsky's Brigade", "Col Yurkovsky", units=[u("ru-hussar", "White Russia Hussars"), u("ru-hussar", "Akhtyrka Hussars")]),
     bde("ru-light-cavalry-brigade", "Lanskoi's Second Brigade", units=[u("ru-hussar", "Mariupol Hussars"), u("ru-hussar", "Alexandria Hussars")]),
     bde("ru-light-cavalry-brigade", "Ushakov's Brigade", "Maj-Gen Ushakov", units=[u("ru-dragoon", "Smolensk Dragoons"), u("ru-dragoon", "Courland Dragoons")]),
     bde("ru-cossack-brigade", "Karpov's Brigade", "Maj-Gen Karpov II",
         units=[u("ru-mounted-cossack", "Don Cossacks") for _ in range(6)] + [u("ru-irregular-mounted-cossack", "Kalmyks and Bashkirs") for _ in range(3)])],
    "Gen-Lt Vasilchikov",
    ["Lanskoi's 2nd Hussar Division (the first two brigades and Karpov's Cossacks) and Panchulidzev's 3rd Dragoon "
     "Division. Millar gives Karpov nine Cossack, Kalmyk and Bashkir regiments without naming them; six are shown as Don "
     "Cossacks and three as the list's irregulars.",
     "Three light cavalry brigades and a Cossack brigade with no infantry to allow them, and nine regiments in the Cossack "
     "brigade, where the list takes six, show as historical departures."])

LP_YORCK = again(
    ML_YORCK, "leipzig-yorck",
    "Yorck's corps fought Marmont at Möckern on the 16th, a battle of its own here, and lost a third of its men there; this "
    "is the corps as it began the battle.",
    ML_YORCK["notes"])

# --- The Army of the North

LP_BULOW = force(
    "leipzig-bulow", PR15, "Bülow's Corps", "III Corps, Army of the North", "Prussian",
    "Bülow's Prussians came up with Bernadotte's army on the 18th and attacked Paunsdorf, which the British rocket battery "
    "helped them take; two of their battalions followed the French back to Sellerhausen as the Saxons came over. On the "
    "19th they broke into the city by the Grimma gate.",
    [pi("3rd Brigade (Hessen-Homburg)", "Gen-Maj Prince Ludwig of Hessen-Homburg",
        [("East Prussian Infantry", [(M, "II/2nd East Prussian Infantry"), (M, "I/3rd East Prussian Infantry"), (F_, "F/3rd East Prussian Infantry")]),
         ("4th Reserve Infantry", [(M, "I/4th Reserve Infantry"), (M, "II/4th Reserve Infantry"), (M, "III/4th Reserve Infantry")]),
         ("4th East Prussian Landwehr", [(LW, f"{r}/4th East Prussian Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-hussar-attached", "1st Leib Hussars"), u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pi("5th Brigade (Schön)", "Lt-Col von Schön",
        [("1st Pomeranian Infantry", [(M, "I/1st Pomeranian Infantry"), (M, "II/1st Pomeranian Infantry"), (F_, "F/1st Pomeranian Infantry")]),
         ("2nd Reserve Infantry", [(M, "I/2nd Reserve Infantry"), (M, "II/2nd Reserve Infantry"), (M, "III/2nd Reserve Infantry")]),
         ("2nd Kurmark Landwehr", [(LW, f"{r}/2nd Kurmark Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pc("5th Brigade Cavalry (Hobe)", "Col von Hobe", [u("pr15-hussar", "Pomeranian Hussars"), u("pr15-uhlan", "East Prussian Uhlans")]),
     pi("6th Brigade (Krafft)", "Gen-Maj von Krafft",
        [("Colberg Infantry", [(M, "I/Colberg Infantry"), (M, "II/Colberg Infantry")]),
         ("9th Reserve Infantry", [(M, "I/9th Reserve Infantry"), (M, "II/9th Reserve Infantry"), (M, "III/9th Reserve Infantry")]),
         ("1st Neumark Landwehr", [(LW, f"{r}/1st Neumark Landwehr") for r in ("I", "II", "III", "IV")])],
        [u("pr15-mounted-landwehr-attached", "Pomeranian Landwehr Cavalry (3 squadrons)"), u("pr15-foot-arty", "6-pdr Foot Battery")]),
     pc("Reserve Cavalry (Treskow)", "Col von Treskow",
        [u("pr15-dragoon", "Queen's Dragoons"), u("pr15-dragoon", "Brandenburg Dragoons"), u("pr15-dragoon", "2nd West Prussian Dragoons"),
         u("pr15-horse-arty", "Horse Battery")]),
     pc("Reserve Cavalry (Sydow)", "Lt-Col von Sydow",
        [u("pr15-mounted-landwehr", "2nd Kurmark Landwehr Cavalry"), u("pr15-mounted-landwehr", "4th Kurmark Landwehr Cavalry"),
         u("pr15-horse-arty", "Horse Battery")], landwehr=True),
     pres(u("pr15-heavy-arty", "12-pdr Foot Battery"), u("pr15-heavy-arty", "12-pdr Foot Battery"), u("pr15-foot-arty", "6-pdr Foot Battery"),
          u("pr15-horse-arty", "Horse Battery"))],
    command=[cmd("pr15-corps-cmd", "Gen-Lt von Bülow")],
    notes=[PR_LIST, LP_AL_NOTE, PR_WHOLE, PR_SUB, PR_GROUPED,
           "Thümen's 4th Brigade was away; Schön led Borstell's 5th. Oppen commanded the reserve cavalry, Treskow's dragoons "
           "and Sydow's Landwehr, with a squadron of Pomeranian cavalry left out.",
           "Reserve regiments of three battalions and Landwehr of four, where the list takes two and three, more cavalry brigades "
           "than the infantry allows, a Landwehr and a line cavalry brigade together, three dragoon regiments in Treskow's, "
           "where it takes two, and two 12-pdr batteries in the reserve, where it takes one, show as historical departures."])

LP_WINTZ = "Wintzingerode's Russians came up with Bernadotte's army east of the city on the 18th. "

LP_VORONTSOV = rcorps(
    "leipzig-vorontsov", "Vorontsov's Advance Guard and Laptev's Division", "Wintzingerode's Corps, Army of the North", LP_WINTZ,
    [jag("Kniper's Brigade", "Maj-Gen Kniper", [jager("2nd Jäger", 2), jager("13th Jäger", 2), jager("14th Jäger", 1)], [u("ru-position-arty", "12-pdr Battery")]),
     jag("Rüdiger's Jäger", "Col Rüdiger", [jager("44th Jäger", 2)], [u("ru-light-arty", "6-pdr Battery")]),
     inf("Rosen's Brigade", "Col Rosen", [ru_regt("Neva Infantry", 1)] + pairs(["Petrovsk Infantry", "Podolsk Infantry", "Lithuania Infantry"], 3))],
    {"unit": "ru-cmd-vorontsov"},
    ["Vorontsov, who led the advance guard, is one of the list's named commanders. Laptev's 21st Division is the last two "
     "brigades; Millar gives the Neva regiment to Rüdiger's, and it is with Rosen's here.",
     "Two Jäger brigades, where the list allows one, a Jäger brigade of one regiment, where it wants two, and four regiments "
     "in Rosen's, where it takes two, show as historical departures."])

LP_VUICH = rcorps(
    "leipzig-vuich", "Vuich's Division", "24th Division, Wintzingerode's Corps", LP_WINTZ,
    [jag("Bulinsky's Brigade", "Col Bulinsky", jpairs(["19th Jäger", "40th Jäger"], 3), [u("ru-light-arty", "6-pdr Battery")]),
     inf("Maznev's Brigade", "Col Maznev", pairs(["Butyrsk Infantry", "Tomsk Infantry"], 3)),
     inf("Zvarykin's Brigade", "Col Zvarykin", pairs(["Shirvan Infantry", "Ufa Infantry"], 4))],
    "Maj-Gen Vuich", [])

LP_HARPE = rcorps(
    "leipzig-harpe", "Harpe's Division", "Combined Division, Wintzingerode's Corps", LP_WINTZ,
    [inf("Harpe's Infantry", "", pairs(["Tula Infantry", "Navaginsk Infantry"], 4), [u("ru-position-arty", "12-pdr Battery")]),
     bde("ru-combined-grenadier-brigade", "Converged Grenadiers", units=[u("ru-inf-combined-grenadier", f"{n} Converged Grenadier Battalion") for n in ("1st", "2nd", "3rd")])],
    "Maj-Gen Harpe",
    ["Three converged grenadier battalions, the grenadier companies of regiments left in the rear, are the list's Combined Grenadiers.",
     "Its 12-pdr battery, with seven battalions where the list wants nine for one, shows as a historical departure."])

LP_WINTZ_CAV = rcorps(
    "leipzig-wintzingerode-cavalry", "Wintzingerode's Cavalry", "Wintzingerode's Corps, Army of the North", LP_WINTZ,
    [bde("ru-light-cavalry-brigade", "Manteuffel's Brigade", "Maj-Gen Manteuffel",
         units=[u("ru-dragoon", "St Petersburg Dragoons (4 squadrons)"), u("ru-hussar", "Elisavetgrad Hussars (6 squadrons)"), u("ru-horse-arty", "Horse Battery")]),
     bde("ru-light-cavalry-brigade", "Pahlen's Brigade", "Maj-Gen Paul Pahlen",
         units=[u("ru-dragoon", "Riga and Finland Dragoons (5 squadrons)"), u("ru-hussar", "Izyum Hussars (4 squadrons)"), u("ru-horse-arty-half", "½ Horse Battery")]),
     bde("ru-light-cavalry-brigade", "Zagryazhsky's Brigade", "Maj-Gen Zagryazhsky",
         units=[u("ru-mounted-jager", "Nezhin Horse Jäger (2 squadrons)"), u("ru-uhlan", "Polish Uhlans (6 squadrons)")]),
     bde("ru-cossack-brigade", "Ilovaisky's Cossacks", "Maj-Gen Ilovaisky IV", units=[u("ru-mounted-cossack", "Don Cossacks") for _ in range(4)])],
    "Gen Wintzingerode",
    ["The Riga and Finland Dragoons, five squadrons between them, are one unit here.",
     "Three light cavalry brigades and a Cossack brigade with no infantry to allow them show as historical departures."])

LP_OROURKE = rcorps(
    "leipzig-orourke", "O'Rourke's Cavalry", "Cavalry Corps, Army of the North", LP_WINTZ,
    [bde("ru-light-cavalry-brigade", "Benckendorff's Brigade", "Maj-Gen Benckendorff",
         units=[u("ru-uhlan", "Volhynia Uhlans (3 squadrons)"), u("ru-hussar", "Pavlograd Hussars (6 squadrons)"), u("ru-horse-arty", "Horse Battery")]),
     bde("ru-cossack-brigade", "Cossacks", units=[u("ru-mounted-cossack", "Don Cossacks") for _ in range(4)] + [u("ru-irregular-mounted-cossack", "Bashkirs")])],
    "Gen-Lt O'Rourke",
    ["Millar gives O'Rourke's Cossacks in three small brigades, under Melnikov, Stahl and Brandel, with one more with "
     "Benckendorff's; they're one brigade here.",
     "A light cavalry and a Cossack brigade with no infantry to allow them show as historical departures."])

# --- The Army of Poland

LP_BENNIGSEN = "Bennigsen's Army of Poland came up on the 17th and attacked from the south-east on the 18th, beside the Army of Bohemia. "

LP_STROGANOV = rcorps(
    "leipzig-stroganov", "Stroganov's Advance Guard", "Advance Guard, Dokhturov's Corps, Army of Poland", LP_BENNIGSEN,
    [jag("Glebov's Brigade", "Maj-Gen Glebov", jpairs(["6th Jäger", "41st Jäger"], 4), [u("ru-light-arty", "6-pdr Battery")]),
     bde("ru-light-cavalry-brigade", "Stroganov's Cavalry", units=[u("ru-hussar", "1st Combined Hussars (5 squadrons)"), u("ru-uhlan", "1st Combined Uhlans (5 squadrons)")]),
     bde("ru-cossack-brigade", "Cossacks and Bashkirs",
         units=[u("ru-mounted-cossack", "Cossacks") for _ in range(4)] + [u("ru-irregular-mounted-cossack", "Bashkirs"), u("ru-irregular-mounted-cossack", "Bashkirs")])],
    {"unit": "ru-cmd-stroganov"},
    ["Stroganov is one of the list's named commanders. The combined regiments were made up of the reserve squadrons of "
     "several. Tenishev's two regiments of Cossacks on foot are left out.",
     "Cavalry with no infantry brigade to allow it, and a light battery with four battalions, where the list wants six for one, show as historical departures."])

LP_KHOVANSKY = rcorps(
    "leipzig-khovansky", "Khovansky's Division", "12th Division, Dokhturov's Corps, Army of Poland", LP_BENNIGSEN,
    [inf("Sanders's Brigade", "Maj-Gen Sanders", pairs(["Smolensk Infantry", "Narva Infantry"], 4), [u("ru-position-arty", "12-pdr Battery")]),
     inf("Sheltukhin's Brigade", "Maj-Gen Sheltukhin", pairs(["Alexopol Infantry", "New Ingermanland Infantry"], 4), [u("ru-light-arty", "6-pdr Battery")])],
    "Maj-Gen Prince Khovansky", ["Its position battery, with eight battalions where the list wants nine for one, shows as a historical departure."])

LP_LINDFORS = rcorps(
    "leipzig-lindfors", "Lindfors's Division", "13th Division, Dokhturov's Corps, Army of Poland", LP_BENNIGSEN,
    [inf("Rossi's Brigade", "Maj-Gen Rossi", pairs(["Velikie Luki Infantry", "Galicia Infantry"], 6)),
     inf("Ivanov's Brigade", "Maj-Gen Ivanov", pairs(["Saratov Infantry", "Penza Infantry"], 5))],
    "Maj-Gen Lindfors",
    ["Millar gives the division no artillery."])

LP_PASKEVICH = rcorps(
    "leipzig-paskevich", "Paskevich's Division", "26th Division, Dokhturov's Corps, Army of Poland", LP_BENNIGSEN,
    [jag("Paskevich's Jäger", "", jpairs(["5th Jäger", "42nd Jäger"], 4), [u("ru-position-arty", "12-pdr Battery")]),
     inf("Savoini's Brigade", "Maj-Gen Savoini", pairs(["Ladoga Infantry", "Poltava Infantry"], 4), [u("ru-light-arty", "6-pdr Battery")]),
     inf("Paskevich's Third Brigade", "", pairs(["Nizhegorod Infantry", "Orel Infantry"], 4))],
    "Maj-Gen Paskevich", [])

LP_CHAPLITZ = rcorps(
    "leipzig-chaplitz", "Chaplitz's Cavalry", "Cavalry Division, Army of Poland", LP_BENNIGSEN,
    [bde("ru-light-cavalry-brigade", "Repninsky's Brigade", "Maj-Gen Repninsky",
         units=[u("ru-dragoon", "Combined Dragoons (5 squadrons)"), u("ru-mounted-jager", "1st Combined Horse Jäger"), u("ru-mounted-jager", "2nd Combined Horse Jäger")]),
     bde("ru-light-cavalry-brigade", "Kreutz's Brigade", "Maj-Gen Kreutz",
         units=[u("ru-uhlan", "2nd Combined Uhlans (4 squadrons)"), u("ru-uhlan", "Taganrog, Siberia and Zhitomir Uhlans (8 squadrons)"),
                u("ru-horse-arty", "Horse Battery")]),
     bde("ru-light-cavalry-brigade", "Knorring's Brigade", "Maj-Gen Knorring",
         units=[u("ru-uhlan", "Tatar Uhlans (6 squadrons)"), u("ru-mounted-cossack", "Cossacks"), u("ru-irregular-mounted-cossack", "Bashkirs")])],
    "Gen-Lt Chaplitz",
    ["The combined regiments were made up of the reserve squadrons of several. The foot Cossacks with Knorring's brigade are left out.",
     "Three light cavalry brigades with no infantry to allow them, and two uhlan regiments in Kreutz's, where the list takes one, show as historical departures."])


# ================================================================ Still to come

FR_FLAG, RU_FLAG, PR_FLAG, SW_FLAG = "/flags/france.svg", "/flags/russia.svg", "/flags/prussia.png", "/flags/sweden.svg"


def tc(side, name, formation, summary, flag):
    return {"side": side, "name": name, "formation": formation, "summary": summary, "flag": flag}


TO_COME = [
    tc("Swedish", "The Swedish Army", "Stedingk's two divisions and cavalry, Army of the North",
       "Its light infantry joined the storm of the city on the 19th. There is no Swedish army list, so its forces can't be built.", SW_FLAG),
]

LP_SUMMARY = (
    "The Battle of the Nations, the largest battle in Europe before the twentieth century. Four allied armies, Russians, "
    "Austrians, Prussians and Swedes, closed on Napoleon's army round Leipzig. On the 16th Schwarzenberg's Army of "
    "Bohemia attacked from the south: Napoleon threw it back at Wachau and Liebertwolkwitz and sent Murat's cavalry "
    "through the gap behind a grand battery of 150 guns, but the allied reserves stopped the breakthrough; Bertrand held "
    "Lindenau in the west, and Marmont was beaten at Möckern in the north. The allies brought up two more armies on the "
    "17th, and on the 18th attacked from every side: Probstheida held, but in the east the Saxons went over at Paunsdorf "
    "and Langeron took Schönefeld. Napoleon retreated through the city that night. On the 19th the Elster bridge was "
    "blown while the rearguard was still in the city; Poniatowski drowned, and some 30,000 men were taken.")

LEIPZIG = battle(
    "leipzig", "Leipzig", "16–19 October 1813", LP_SUMMARY, [LP_FR, LP_AL, LP_WIKI],
    [LP_FRIANT, LP_CURIAL, LP_PACTHOD, LP_BARROIS, LP_DECOUZ, LP_ROGUET, LP_ORNANO, LP_LEFEBVRE, LP_WALTHER,
     LP_DUBRETON, LP_DUFOUR, LP_VIAL, LP_PONIATOWSKI, LP_KELLERMANN,
     LP_ALBERT, LP_MAISON, LP_ROCHAMBEAU, LP_LEDRU, LP_GERARD, LP_ZUCCHI, LP_CHARPENTIER, LP_MARCHAND, LP_TURREAU, LP_SEMELLE,
     LP_BERCKHEIM, LP_CORBINEAU, LP_CHASTEL, LP_BORDESOULLE, LP_LESSING, LP_DOUMERC, LP_ROUSSEL, LP_EXELMANS, LP_ST_GERMAIN,
     LP_PIRE, LP_LHERITIER, LP_MILHAUD, LP_MORAND, LP_FONTANELLI, LP_FRANQUEMONT, LP_MARGARON,
     LP_M_LIECHTENSTEIN, LP_BUBNA, LP_LEDERER, LP_A_LIECHTENSTEIN, LP_CRENNEVILLE, LP_MURRAY, LP_P_HOMBURG, LP_WEISSENWOLF, LP_BIANCHI,
     LP_NOSTITZ, LP_HARDEGG, LP_WIMPFFEN, LP_GRETH, LP_MOHR, LP_HOHENLOHE, LP_MAYER,
     LP_GORCHAKOV, LP_EUGEN, LP_KLEIST, LP_PAHLEN, LP_PLATOV, LP_PISAREV, LP_CHOGLOKOV, LP_ROSEN, LP_UDOM, LP_PR_GUARD,
     LP_DEPRERADOVICH, LP_KRETOV, LP_DUKA, LP_SHEVICH,
     LP_BRAYER, LP_DELMAS, LP_RICARD, LP_COMPANS, LP_LAGRANGE, LP_FRIEDERICHS, LP_NORMANN, LP_GUILLEMINOT, LP_DURUTTE, LP_ZESCHAU,
     LP_LORGE, LP_FOURNIER, LP_DEFRANCE, LP_DOMBROWSKI,
     LP_ST_PRIEST, LP_OLSUFIEV, LP_KAPTSEVICH, LP_KORFF, LP_SACKEN, LP_VASILCHIKOV, LP_YORCK,
     LP_BULOW, LP_VORONTSOV, LP_VUICH, LP_HARPE, LP_WINTZ_CAV, LP_OROURKE,
     LP_STROGANOV, LP_KHOVANSKY, LP_LINDFORS, LP_PASKEVICH, LP_CHAPLITZ],
    TO_COME, alliances=(("Austrian", "Russian", "Prussian", "Swedish"),))


# ================================================================ Liebertwolkwitz, 14 October 1813

LW_WIKI = wiki("Battle of Liebertwolkwitz", "Battle_of_Liebertwolkwitz")
LW_FR_NOTE = ("As at Leipzig two days later, after German Wikipedia's order of battle there: there is none for Liebertwolkwitz "
              "itself. Wikipedia's account of the battle names the corps and divisions engaged.")
LW_AL_NOTE = ("As at Leipzig two days later, after Stephen Millar's allied order of battle there: there is none for "
              "Liebertwolkwitz itself. Wikipedia's account of the battle names the corps engaged.")


def at_liebert(f, summary):
    """A Leipzig force two days before, its source note saying so"""
    notes = [LW_FR_NOTE if n == LP_NOTE else LW_AL_NOTE if n == LP_AL_NOTE else n for n in f["notes"]]
    return again(f, f["id"].replace("leipzig-", "liebertwolkwitz-"), summary, notes)


LW_VICTOR = ("Victor's corps held Wachau under the allied cannonade from the Wachtberg. About two in the afternoon the "
             "Prussian and Russian cavalry broke through on either side of the French centre and rode as far as Wachau, "
             "where its fire drove them off.")
LW_LAURISTON = ("Lauriston's corps held Liebertwolkwitz. Klenau's Austrians took the village about midday; Murat's counter-attack "
                "at two took it back, and the French held it when the fighting died away in the evening.")
LW_MURAT = ("Part of the four thousand horse Murat held in reserve, thrown into the charges and counter-charges round Wachau "
            "and Güldengossa, which some fourteen thousand cavalry fought out through the afternoon; Murat himself was nearly taken.")
LW_KLENAU = ("Klenau's corps opened the attack on the allied right, taking Grosspösna, and about midday took Liebertwolkwitz. "
             "Murat's counter-attack at two drove it out again, and in the evening it fell back on Grosspösna.")

LW_PONIATOWSKI = at_liebert(LP_PONIATOWSKI,
    "The Poles held Markkleeberg and the line of the Pleisse on the French right. Pahlen's and Röder's cavalry charged them "
    "again and again and could not drive them out; Poniatowski's own attempts to break out of Markkleeberg failed as bloodily.")
LW_KELLERMANN = at_liebert(LP_KELLERMANN, "The two thousand Polish horse in Murat's reserve, which rode in the day's great cavalry fight.")
LW_DUBRETON = at_liebert(LP_DUBRETON, LW_VICTOR)
LW_DUFOUR = at_liebert(LP_DUFOUR, LW_VICTOR)
LW_VIAL = at_liebert(LP_VIAL, LW_VICTOR)
LW_ALBERT = at_liebert(LP_ALBERT, LW_LAURISTON)
LW_MAISON = at_liebert(LP_MAISON, "Lauriston's division east of Liebertwolkwitz, which the Austrians surrounded about eleven at Seifertshain, "
                                  "Holzhausen and the Kolmberg. " + LW_LAURISTON)
LW_ROCHAMBEAU = at_liebert(LP_ROCHAMBEAU, LW_LAURISTON)
LW_BERCKHEIM = at_liebert(LP_BERCKHEIM, LW_MURAT)
LW_MILHAUD = at_liebert(LP_MILHAUD, LW_MURAT)
LW_LHERITIER = at_liebert(LP_LHERITIER, LW_MURAT)

LW_EUGEN = at_liebert(LP_EUGEN, "Eugen's corps came up about noon and took post between Wachau and Güldengossa, under the cannonade from "
                                "the French guns on the Galgenberg.")
LW_GORCHAKOV = at_liebert(LP_GORCHAKOV, "One of the two Russian infantry corps under Wittgenstein's command that day, as the allies "
                                        "fed more and more troops in from the south.")
LW_PAHLEN = at_liebert(LP_PAHLEN, "Wittgenstein's reconnaissance in force was led by Pahlen's horse. With Röder's Prussians on the allied "
                                  "left it charged the Poles at Markkleeberg again and again without driving them out.")
LW_MOHR = at_liebert(LP_MOHR, LW_KLENAU)
LW_HOHENLOHE = at_liebert(LP_HOHENLOHE, LW_KLENAU)
LW_MAYER = at_liebert(LP_MAYER, LW_KLENAU)
LW_KLEIST = at_liebert(LP_KLEIST,
    "Kleist sent Prussian cavalry in south of Güldengossa at ten, and Röder's reserve cavalry advanced on Wachau and "
    "Markkleeberg. About two the Prussian and Russian horse broke through on either side of the French centre and pursued "
    "as far as Wachau; Murat's counter-attacks were broken by the Prussian guns on the Wachtberg.")

LIEBERTWOLKWITZ = battle(
    "liebertwolkwitz", "Liebertwolkwitz", "14 October 1813",
    "Two days before Leipzig, Schwarzenberg sent Wittgenstein forward to feel out the French line south of the city, held by "
    "Murat with Poniatowski's, Victor's and Lauriston's corps. Klenau's Austrians took Liebertwolkwitz and lost it again, "
    "while Pahlen's Russian and Röder's Prussian cavalry met Murat's on the open ground round Wachau and Güldengossa, "
    "charge and counter-charge through the afternoon, in what is often called the greatest cavalry battle of the wars. By "
    "evening both sides held what they had held in the morning; the same villages were fought for again on the 16th.",
    [LP_FR, LP_AL, LW_WIKI],
    [LW_PONIATOWSKI, LW_KELLERMANN, LW_DUBRETON, LW_DUFOUR, LW_VIAL, LW_ALBERT, LW_MAISON, LW_ROCHAMBEAU,
     LW_BERCKHEIM, LW_MILHAUD, LW_LHERITIER,
     LW_EUGEN, LW_GORCHAKOV, LW_PAHLEN, LW_MOHR, LW_HOHENLOHE, LW_MAYER, LW_KLEIST],
    [], alliances=(("Russian", "Prussian", "Austrian"),))


if __name__ == "__main__":
    write(LEIPZIG)
    write(LIEBERTWOLKWITZ)
