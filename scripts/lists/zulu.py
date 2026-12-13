"""Writes Zulu! (Black Powder, the Anglo-Zulu War of 1879) army lists as nation JSON.

The book has no army lists and no points: it rates the troops afresh for each of its six scenarios (Isandlwana,
Rorke's Drift, Nyezane, Hlobane, Khambula and Gingindlovu, pp. 14-85). So these lists are built from those
scenarios' stat tables: each unit is the troop type as the book most often rates it, and the ratings it gives the
same troops in other battles are upgrades and downgrades. They are `noPoints` lists with no shares, as the book sets
none: the builder counts units and leaves the make-up of the army to the players and their scenario.

Two lists, as the book fields two sides: the British and Colonial forces (redcoats, the Naval Brigade, mounted
infantry, colonial volunteer horse and Boer burghers, the Natal Native Contingent, and Prince Hamu's renegade Zulus)
and the Zulu Kingdom. The commanders the book rates in its Black Powder forces are the famous generals.

Run from the repository root:  python3 scripts/lists/zulu.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from last_argument_of_kings import ART, CAV, INF, Army, famous, rated  # noqa: E402
from zulu_portraits import PORTRAITS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/supplements/zulu/nations"

RIFLE, CARBINE = "Breech-loading Rifle", "Breech-loading Carbine"
MUSKET = "Smoothbore Musket"
SPEAR = "Spear and firearm"
REG_INF, IRR_INF, REG_CAV, IRR_CAV = "Regular Infantry", "Irregular Infantry", "Regular Cavalry", "Irregular Cavalry"
FOOT_ART = "Artillery"

SKIRMISH = "Skirmish"
ASSEGAI = 'Assegai: range 6"'
FIREARMS = 'Firearms (trade muskets and captured rifles, counted as smoothbore muskets): range 18", 1 shot'
DISMOUNT = "May dismount and fight on foot, and remount, as a single move with a specific order"

COMMON_NOTES = [
    "Zulu! has no army lists or points: it rates the troops afresh for each of its six battles. These lists are "
    "built from those scenarios' stat tables, each unit as the book most often rates it, so the builder counts "
    "units, not points.",
    "The book sets no shares or brigade organisation: any brigade may take any of the list's units, in any number. "
    "Build to a scenario, or agree the forces with your opponent.",
    "Upgrades and downgrades are the other ratings the book gives the same troops in its battles: pick those that "
    "suit the battle, as the author does.",
    "Each famous general's Staff Rating is the one the book gives him in its scenarios' Black Powder forces.",
]

# Zulu! Special Rules (p. 13) and the rules the scenarios share, paraphrased
PERIOD_RULES = [
    "Unit sizes (p. 13): the forces were of such different sizes that the book treats units as standard or Small, as "
    "suits the battle. Standard units should all have about the same frontage, and Small units no less than half "
    "of it.",
    "One on one (p. 13): hand-to-hand is fought one unit against one: when a Zulu unit charges, line the units up "
    "so that one Zulu unit fights one British unit, not two against one.",
]

BRITISH_RULES = [
    "Ready! Aim! Fire! (p. 13): a line of regular British infantry charged by a Zulu warband from more than two "
    "moves away may deliver two volleys of closing fire: the first once the Zulus have moved once (take any Break "
    "test), the second as usual once they're in contact.",
    "Mounted troops who skirmish (Hlobane, p. 63) may dismount and fight on foot, and remount, moving and "
    "dismounting or remounting as a single move, but only with an order to do so.",
]

ZULU_RULES = [
    "Firearms: every Zulu regiment carried some guns, mostly poor trade muskets and some captured rifles. In most "
    "battles the book lets up to half the Zulu units have firearms (range 18\") and gives the rest assegais (range "
    "6\"); at Rorke's Drift, Khambula and Gingindlovu every unit has some, counted as smoothbore muskets with a range "
    "of 18\" and 1 shot.",
]


def slug(text):
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-")


class Zulu(Army):
    """A Last Argument of Kings army with this book's notes and rules in place of that book's"""

    def build(self, blurb, flags, group, notes=(), special_rules=()):
        nation = super().build(blurb, flags, group, notes, special_rules)
        nation["notes"] = COMMON_NOTES + list(notes) + self.notes
        nation["specialRules"] = list(special_rules) + PERIOD_RULES
        if group is None:
            del nation["group"]
        return nation


def morale(save, label=None):
    """A better or worse Morale save than the unit's own, e.g. morale(3) on a 4+ unit"""
    return {"label": label or f"Morale {save}+", "id": f"morale-{save}", "add": [], "group": "morale",
            "morale": save}


SMALL = {"label": "Small", "id": "small", "add": [], "group": "size", "size": "small"}


def unit(a, key, name, cat, kind, arm, h2h, sh, mor, sta, special=(), up=(), *, small=True, hidden=False):
    """A unit with its upgrades; a morale() upgrade becomes a statBonus against the unit's own save. Units the book
    fields at standard size may be Small (p. 13); it fields none Large"""
    a.add(key, name, cat, kind, arm, h2h, sh, mor, sta, special, hidden=hidden)
    for o in up:
        if isinstance(o, dict) and "morale" in o:
            o = dict(o)
            o["statBonus"] = {**o.get("statBonus", {}), "morale": o.pop("morale") - mor}
        a.upgrade(key, o)
    if small and cat != ART and "Small" not in special:
        a.upgrade(key, SMALL)


def command(a, chief, brigade):
    a.command(
        [rated("Average Commander", 8), rated("Excellent Commander", 9), rated("Poor Commander", 7),
         rated("Idiot Commander", 6), *chief],
        [rated("Average Commander", 8), rated("Excellent Commander", 9), rated("Poor Commander", 7),
         rated("Idiot Commander", 6), *brigade],
    )


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


# ─── The British and Colonial forces ──────────────────────────────────────────────────────────────────────────

WOOD = famous("Colonel Evelyn Wood", 10, [
    "Commands Wood's Irregulars at Hlobane, where the book rates him 10; he held the laager at Khambula the next day",
])
BULLER = famous("Brevet-Colonel Redvers Buller", 10, [
    "Leads the mounted force, Bullerforce, off the Hlobane plateau",
])
PEARSON = famous("Colonel Charles Pearson", 8, [
    "Commands No. 1 Column at Nyezane",
])
CHARD = famous("Lieutenant John Chard, Royal Engineers", 10, [
    "Inspiring Commander: every British unit within 6\" of him shoots with an extra shot and fights with an extra "
    "attack (Rorke's Drift)",
    "With Bromhead, commands as an equal: either may order any unit, but a unit takes orders from only one "
    "commander a turn, and one that fails an order from one can't be ordered by the other",
])
BROMHEAD = famous("Lieutenant Gonville Bromhead, 24th Regiment", 10, [
    "Inspiring Commander: every British unit within 6\" of him shoots with an extra shot and fights with an extra "
    "attack (Rorke's Drift)",
    "With Chard, commands as an equal: either may order any unit, but a unit takes orders from only one commander "
    "a turn, and one that fails an order from one can't be ordered by the other",
])
RUSSELL = famous("Lieutenant-Colonel Cecil Russell", 8, [
    "Commands Russellforce at Hlobane: mounted infantry, the Natal Native Horse, a rocket battery and Wood's "
    "Irregulars",
])
UYS = famous("Piet Uys", 8, [
    "Leads the Burgher Force, the Boer volunteers who rode with Buller at Hlobane",
])
HAMU = famous("Prince Hamu kaNzibe", 8, [
    "Commands the renegade Zulus who came over to the British. His war is his own: at Hlobane the British are a "
    "convenient ally against his half-brother Cetshwayo, no more",
])
LAW = famous("Lieutenant-Colonel Francis Law", 7, [
    "Commands the Advance Division at Gingindlovu",
])
PEMBERTON = famous("Lieutenant-Colonel Wykeham Pemberton, 60th Rifles", 7, [
    "Commands the Rear Division at Gingindlovu",
])
BARROW = famous("Major Percy Barrow, 19th Hussars", 7, [
    "Commands the Mounted Brigade at Gingindlovu",
])


def british():
    a = Zulu("zulu-british", "The British and Colonial Forces", "zub-")
    command(a, [WOOD, BULLER, PEARSON, CHARD], [WOOD, BULLER, RUSSELL, UYS, HAMU, LAW, PEMBERTON, BARROW, CHARD, BROMHEAD])

    # Imperial infantry
    unit(a, "line", "British Line Infantry and Highlanders", INF, REG_INF, RIFLE, 6, 4, 4, 3, ["Steady", "Stubborn"])
    unit(a, "rorkes-drift", "Rorke's Drift Defenders", INF, REG_INF, RIFLE, 6, 3, 4, 3, [
        "Steady", "Stubborn",
        "Rats in a trap: ignore every Break test result short of Broken, as there is nowhere to run",
        "Victoria Cross: after a mêlée in which the unit loses no casualties, a 6 on a die wins one of its men the VC",
    ], small=False)
    unit(a, "naval-brigade", "Naval Brigade and Royal Marines", INF, REG_INF, RIFLE, 4, 3, 4, 2, ["Stubborn", "Small"])
    unit(a, "engineers", "Royal Engineers", INF, REG_INF, RIFLE, 4, 2, 3, 2, ["Stubborn", "Small"])
    unit(a, "mounted-infantry", "Mounted Infantry", CAV, REG_CAV, RIFLE, 4, 2, 4, 2, ["Stubborn", "Small"],
         ["Marauders", {"label": "Skirmishers (Hlobane)", "id": "skirmish", "add": [SKIRMISH, DISMOUNT]}])

    # Colonial volunteers and burghers
    unit(a, "volunteer-horse", "Colonial Volunteer Horse and Burghers", CAV, IRR_CAV, CARBINE, 4, 2, 4, 2,
         [SKIRMISH, "Stubborn", "Small", "Marauders", DISMOUNT],
         [{"label": "Natal Hussars (Nyezane)", "id": "natal-hussars", "add": [], "statBonus": {"handToHand": -1},
           "removeSpecial": [SKIRMISH, "Stubborn", "Marauders", DISMOUNT]}])
    unit(a, "woods-irregulars", "Wood's Irregulars", CAV, IRR_CAV, CARBINE, 4, 3, 4, 3,
         [SKIRMISH, "Marauders", DISMOUNT])

    # Natal's native troops
    unit(a, "nnc", "Natal Native Contingent", INF, IRR_INF, MUSKET, 6, 3, 5, 3, [],
         [{"label": "Breech-loading rifles (Nyezane)", "id": "rifles", "add": ["Breech-loading rifles"]}])
    unit(a, "pioneers", "Natal Native Pioneers", INF, IRR_INF, RIFLE, 4, 2, 3, 2, ["Stubborn", "Small"])
    unit(a, "native-horse", "Natal Native Horse and Scouts", CAV, IRR_CAV, "Breech-loading Carbine and Spear",
         3, 1, 4, 2, ["Small"],
         [{"label": "As at Hlobane", "id": "hlobane", "add": [SKIRMISH, "Stubborn", "Marauders", DISMOUNT],
           "statBonus": {"handToHand": 1, "shooting": 1}}])

    # Allies
    unit(a, "renegade-zulus", "Hamu's Renegade Zulus", INF, IRR_INF, SPEAR, 6, 1, 4, 3,
         ["Stubborn", "Bloodthirsty", FIREARMS])

    # Guns
    unit(a, "seven-pounder", "7-pounder Mountain Gun (Royal Artillery or Naval Brigade)", ART, FOOT_ART,
         "7-pounder RML", 1, "3-2-1", 4, 1, ["Steady"], [morale(3, "Morale 3+ (Khambula)")])
    unit(a, "nine-pounder", "9-pounder Field Gun", ART, FOOT_ART, "9-pounder RML", 1, "3-2-1", 4, 1, ["Stubborn"])
    unit(a, "gatling", "Gatling Gun", ART, FOOT_ART, "Gatling Gun", 1, "Special", 4, 1, ["Stubborn"])
    unit(a, "rockets", "Rocket Battery", ART, FOOT_ART, "Rockets", 1, "Special", 4, 1, [],
         ["Stubborn"])

    return a.build(
        "Lord Chelmsford's invasion force of 1879: companies of redcoats with their Martini-Henrys, the Naval "
        "Brigade with its Gatling and rockets, mounted infantry, the colonial volunteer horse and Piet Uys's "
        "burghers, the Natal Native Contingent and Prince Hamu's renegade Zulus, from Isandlwana and Rorke's Drift "
        "to Hlobane, Khambula and Gingindlovu.",
        ["/flags/britain.svg"], None,
        notes=[
            "From the British stat tables in the book's six scenarios. The infantry are companies, most often "
            "6/4/4+/3 Steady and Stubborn with breech-loading rifles.",
            "Rorke's Drift Defenders are the book's squads of the 24th at the mission station: four models each, "
            "rated as standard units but shooting 3, \"deliberately so\". The scenario's rules for fighting in "
            "the buildings and setting the roofs alight are the book's (pp. 32-35).",
            "Naval Brigade and Royal Marines are the book's small detachments at Gingindlovu, where the 57th's "
            "advance company is rated the same.",
            "Mounted Infantry fought as cavalry at Hlobane and Gingindlovu; at Nyezane the book fields them "
            "dismounted, as Small infantry 3/2/4+/2, Stubborn.",
            "Colonial Volunteer Horse and Burghers are the Frontier Light Horse, the Transvaal Rangers, the Border "
            "Lancers, Baker's Horse, the Kaffrarian Vanguard and Piet Uys's Burgher Force, as the book rates them at "
            "Hlobane. The Natal Hussars at Nyezane were 3/2/4+/2, Small, with none of the other rules.",
            "Wood's Irregulars are rated as mounted skirmishers at Hlobane, as the book gives them, though they "
            "were Zulu and Swazi auxiliaries on foot.",
            "The Natal Native Contingent carried few firearms: the book arms them with smoothbore muskets at "
            "Gingindlovu and breech-loading rifles at Nyezane. At Rorke's Drift it lets them fight only in close "
            "order, base to base.",
            "Hamu's Renegade Zulus are the Zulus who came over to the British with Prince Hamu kaNzibe, as at "
            "Hlobane.",
            "Gatling guns and rockets shoot as Special in every table, the book giving no more: use the core "
            "rules' or your own rules for them. At Khambula the book lets the guns fire only on a 5 or 6 each stage, "
            "and never indirectly.",
            "Lord Chelmsford commands at Gingindlovu but the book gives him no Staff Rating, as no one plays him: "
            "use a rated Commander-in-Chief.",
        ],
        special_rules=BRITISH_RULES,
    )


# ─── The Zulu Kingdom ─────────────────────────────────────────────────────────────────────────────────────────

GODIDE = famous("Godide kaNdlela", 8, [
    "Commands the impi that met Pearson's column at Nyezane",
])
DABULAMANZI = famous("Prince Dabulamanzi kaMpande", 7, [
    "Cetshwayo's half-brother, who led the reserve against Rorke's Drift and the uMbonambi at Gingindlovu",
])
MEHLOKAZULU = famous("Mehlokazulu kaSihayo", 8, [
    "Commands the main Zulu impi at Hlobane; the book rates him 7 leading the uDloko at Rorke's Drift",
])
MNYAMANA = famous("Mnyamana Buthelezi", 8, [
    "Commands the abaQulusi at Hlobane",
])
ZIBHEBHU = famous("Zibhebhu kaMaphitha", 7, ["Leads the uThulwana at Rorke's Drift"])
SITHOLE = famous("Sithole", 7, ["Leads the iNdlondlo at Rorke's Drift"])
MBETE = famous("Mbete", 7, ["Leads the iNdluyengwe at Rorke's Drift"])
MBILWANE = famous("Chief Mbilwane kaMahlanganisa", 7, ["Leads the uMcijo at Gingindlovu"])
MASEGWANE = famous("Chief Masegwane kaSopigwasi", 7, ["Leads the uMhlanga at Gingindlovu"])
SIGCWELEGCWELE = famous("Chief Sigcwelegcwele kaMhlekehleke", 7, [
    "Leads the uThulwana and iNgobamakhosi at Gingindlovu",
])


def zulus():
    a = Zulu("zulu-kingdom", "The Zulu Kingdom", "zuz-")
    command(a, [GODIDE, MEHLOKAZULU, MNYAMANA, DABULAMANZI],
            [GODIDE, MEHLOKAZULU, MNYAMANA, DABULAMANZI, ZIBHEBHU, SITHOLE, MBETE, MBILWANE, MASEGWANE,
             SIGCWELEGCWELE])

    up = [
        {"label": "Firearms (range 18\")", "id": "firearms", "add": [FIREARMS], "removeSpecial": [ASSEGAI],
         "excludes": ["khambula-warband"], "excludesReason": "The Khambula regiments already have firearms"},
        "Stubborn",
        morale(3, "Battle-fury (Morale 3+)"),
        morale(5, "Flagging (Morale 5+)"),
    ]
    unit(a, "warband", "Zulu Regiment", INF, IRR_INF, SPEAR, 6, 1, 4, 3, ["Warband", "Bloodthirsty", ASSEGAI],
         [*up, {"label": "As at Khambula (Shooting 2, Stamina 2)", "id": "khambula", "add": [],
                "swapTo": {a.uid("warband"): a.uid("warband-khambula")}}])
    unit(a, "warband-khambula", "Zulu Regiment (Khambula)", INF, IRR_INF, SPEAR, 6, 2, 4, 2,
         ["Warband", "Bloodthirsty", FIREARMS], small=False, hidden=True)
    unit(a, "abaqulusi", "abaQulusi", INF, IRR_INF, SPEAR, 6, 1, 4, 3, ["Warband", ASSEGAI],
         [{"label": "Skirmishers", "id": "skirmish", "add": [SKIRMISH], "removeSpecial": ["Warband"]},
          {"label": "Firearms (range 18\")", "id": "firearms", "add": [FIREARMS], "removeSpecial": [ASSEGAI]}])

    return a.build(
        "King Cetshwayo's amabutho: the age-regiments of the Zulu army in the chest and horns of the impi, with "
        "their stabbing assegais, shields and trade muskets, who overwhelmed the camp at Isandlwana, stormed the "
        "mission station at Rorke's Drift through the night and threw themselves on the laagers at Khambula and "
        "Gingindlovu.",
        ["/flags/zulu-shield.svg"], None,
        notes=[
            "From the Zulu stat tables in the book's six scenarios. A Zulu regiment is most often 6/1/4+/3, a "
            "Warband with Bloodthirsty; the book fields them about 32 figures strong in four ranks (p. 13).",
            "Zulu morale ran high at the start of a battle: at Rorke's Drift they are Morale 3+ for the first two "
            "turns, and at Khambula 3+ in the first stage and 5+ in the last. At Gingindlovu the book makes them "
            "Stubborn.",
            "At Khambula the book rates the regiments 6/2/4+/2, all with firearms.",
            "The abaQulusi are the royal homestead's people on Hlobane mountain, who preferred ambush and "
            "firepower: each unit is a Warband or Skirmishers, chosen at the start of the game.",
            "The commanders the book doesn't rate (Ntshingwayo kaMahole, Somopho kaZikhali, Mbilini waMswati) are "
            "left to the rated Commanders.",
        ],
        special_rules=ZULU_RULES,
    )


# Each famous general's portrait, where there is one (scripts/lists/zulu_portraits.py)
for general, key in ((WOOD, "wood"), (BULLER, "buller"), (CHARD, "chard"), (BROMHEAD, "bromhead"),
                     (RUSSELL, "russell"), (DABULAMANZI, "dabulamanzi")):
    general["portrait"] = PORTRAITS[key]


if __name__ == "__main__":
    for nation in (british(), zulus()):
        write(nation)
