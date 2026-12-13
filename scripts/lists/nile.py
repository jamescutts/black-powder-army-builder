"""Writes Blood on the Nile (Black Powder, Britain's wars in Egypt and the Sudan, 1882-1898) army lists as nation JSON.

The book has no army lists and no points: it rates the troops afresh for each of its seven scenarios (Tel-el-Kebir,
Shaikan, Khartoum, First and Second El Teb, Abu Klea and Omdurman, pp. 4-83). So these lists are built from those
scenarios' stat tables, as the Zulu! and Rebellion! lists are: each unit is the troop type as the book most often
rates it, and the ratings it gives the same troops in other battles are upgrades and downgrades. They are `noPoints`
lists with no shares, as the book sets none: the builder counts units and leaves the make-up of the army to the
players and their scenario.

Three lists, as the book fields three armies: the British (with Kitchener's Egyptian and Sudanese battalions of
1898), the Egyptian Army that fought for Urabi Pasha in 1882 and for the Khedive under Hicks, Baker and Gordon in
1883-1885, and the Mahdist ansar. The commanders the book rates by name in its Black Powder forces are the famous
generals.

Run from the repository root:  python3 scripts/lists/nile.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from last_argument_of_kings import ART, CAV, INF, Army, famous  # noqa: E402
from zulu import command, morale, unit  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src/data/supplements/blood-on-the-nile/nations"

RIFLE, CARBINE = "Breech-loading Rifle", "Breech-loading Carbine"
REG_INF, IRR_INF, REG_CAV, IRR_CAV = "Regular Infantry", "Irregular Infantry", "Regular Cavalry", "Irregular Cavalry"
FOOT_ART = "Artillery"
MG = "Machine-gun"

SKIRMISH = "Skirmish"
THROWN = "Thrown spears: the Shooting is for spears thrown at close range"

COMMON_NOTES = [
    "Blood on the Nile has no army lists or points: it rates the troops afresh for each of its seven battles. "
    "These lists are built from those scenarios' stat tables, each unit as the book most often rates it, so the "
    "builder counts units, not points.",
    "The book sets no shares or brigade organisation: any brigade may take any of the list's units, in any number. "
    "Build to a scenario, or agree the forces with your opponent.",
    "Upgrades and downgrades are the other ratings the book gives the same troops in its battles: pick those that "
    "suit the battle, as the author does.",
    "Each famous general's Staff Rating is the one the book gives him by name in its scenarios' Black Powder "
    "forces. Where it rates a side's other commanders as a body (Wolseley's brigadiers at Tel-el-Kebir are all 9, "
    "Baker's Egyptian officers at El Teb all 7), use the rated Commanders.",
]

# The rules the book's scenarios share, paraphrased
STEADY = "Steady: automatically passes the first Break test of the game"
STUBBORN = "Stubborn: re-rolls one failed Morale save"
PERIOD_RULES = [
    "Machine-guns (Gardner, Gatling, Maxim and Nordenfelt) shoot as Special in every table: use the core rules' "
    "machine-gun rules (Black Powder, pp. 82-83).",
]

BRITISH_RULES = [
    STEADY,
    STUBBORN,
    "Tough Fighters: re-rolls one missed combat attack",
    "Mounted infantry (Second El Teb, p. 57) take a whole turn to dismount or remount and form up.",
    "Machine-guns (Abu Klea, p. 69) may be moved by their crews as horse artillery, but only 12\" a move.",
]

EGYPTIAN_RULES = [
    STEADY,
    "Untested (First El Teb, p. 45): roll for the unit's Stamina when it takes its first casualty: 1 or less is 1, "
    "2-3 is 2, 4-6 is 3. Artillery deduct 2 from the roll.",
    "Heavy Cavalry +1: adds 1 to its combat rolls",
    "Ferocious Charge: re-rolls misses in combat after a charge",
    "Squares (Shaikan, p. 23): Egyptian infantry may form square against charging Mahdist spearmen as if charged by "
    "cavalry; each square moves separately, as a command of its own.",
    "Guns and handlers (Shaikan and First El Teb, pp. 23 and 45): guns and machine-guns move, limber and unlimber as "
    "horse artillery, but only 12\" a move. The crew not pulling them form a Tiny unit of handlers, which must stay "
    "within 3\" of its gun to pull it on; otherwise the gun can only be manhandled.",
]

MAHDIST_RULES = [
    "Fanatics: re-roll misses in combat after a charge, and the enemy they charge must take a Break test",
    "The Mahdist spearmen's Shooting is for thrown spears, at close range only.",
]


class Nile(Army):
    """A Last Argument of Kings army with this book's notes and rules in place of that book's"""

    def build(self, blurb, flags, group, notes=(), special_rules=()):
        nation = super().build(blurb, flags or ["-"], group, notes, special_rules)
        if not flags:
            # The ansar fought under the banners of their amirs, not a flag of the state's
            nation.pop("flagFile", None)
        nation["notes"] = COMMON_NOTES + list(notes) + self.notes
        nation["specialRules"] = list(special_rules) + PERIOD_RULES
        if group is None:
            del nation["group"]
        return nation


def write(nation):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{nation['id']}.json"
    path.write_text(json.dumps(nation, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


# ─── The British ──────────────────────────────────────────────────────────────────────────────────────────────

WOLSELEY = famous("General Sir Garnet Wolseley", 10, [
    "Commands the night march and the storm of Urabi's lines at Tel-el-Kebir",
])
GRAHAM = famous("Major-General Gerald Graham, VC", 9, [
    "Commands the army at Second El Teb, and a brigade at Tel-el-Kebir, where the book rates him 9 too",
])
BAKER_BRITISH = famous("Lieutenant-General Valentine Baker Pasha", 10, [
    "Rides with Graham at Second El Teb as an independent officer, back on the field where his gendarmerie broke",
    "Heroic leader (Second El Teb, p. 57): once in the game he may join a unit and lead it with a Follow Me order "
    "as a commander. In the first turn of each mêlée roll a die: 1, he is killed and the unit fights at -1 for the "
    "mêlée; 2, killed, -1 that turn; 3-4, no effect; 5, +1 that turn; 6, +1 for the mêlée",
])
STEWART = famous("Brigadier-General Sir Herbert Stewart", 9, [
    "Commands the Desert Column at Abu Klea; at Second El Teb he leads the cavalry, rated 8 as Graham's other "
    "brigadiers are",
])
MACDONALD = famous("Brigadier-General Hector Macdonald", 10, [
    "Commands the Egyptian Army's 1st Brigade, Egyptians and Sudanese, holding off the Khalifa's last attack at "
    "Omdurman",
])
WAUCHOPE = famous("Major-General Andrew Wauchope", 8, [
    "Commands the 1st British Brigade, marching to Macdonald's aid at Omdurman",
])


def british():
    a = Nile("nile-british", "The British Army in Egypt and the Sudan", "nlb-")
    command(a, [WOLSELEY, GRAHAM, STEWART, MACDONALD], [GRAHAM, BAKER_BRITISH, STEWART, MACDONALD, WAUCHOPE])

    # Infantry
    unit(a, "line", "British Line Infantry", INF, REG_INF, RIFLE, 6, 3, 4, 3, ["Steady"],
         [{"label": "Shooting 4 (Second El Teb)", "id": "shooting-4", "add": [], "statBonus": {"shooting": 1}},
          "Stubborn"])
    unit(a, "highlanders", "Highlanders", INF, REG_INF, RIFLE, 7, 3, 3, 3, ["Steady", "Tough Fighters"],
         [{"label": "As at Second El Teb (Shooting 4, Morale 4+, no Tough Fighters)", "id": "el-teb", "add": [],
           "statBonus": {"shooting": 1, "morale": 1}, "removeSpecial": ["Tough Fighters"]}])
    unit(a, "guards", "Foot Guards and the Guards Camel Regiment", INF, REG_INF, RIFLE, 6, 3, 3, 3,
         ["Steady", "Stubborn"],
         [{"label": "As at Abu Klea (Shooting 4, Morale 4+, not Stubborn)", "id": "abu-klea", "add": [],
           "statBonus": {"shooting": 1, "morale": 1}, "removeSpecial": ["Stubborn"]}])
    unit(a, "light-infantry", "Light Infantry and Rifles", INF, REG_INF, RIFLE, 4, 4, 4, 3, ["Steady"])
    unit(a, "mounted-infantry", "Mounted Infantry", INF, REG_INF, RIFLE, 4, 2, 5, 2, ["Small", "Steady"])
    unit(a, "egyptian-foot", "Egyptian and Sudanese Battalions (1898)", INF, REG_INF, RIFLE, 6, 3, 4, 3)

    # Cavalry
    unit(a, "hussars", "Hussars", CAV, REG_CAV, "Sabre and Breech-loading Carbine", 9, 1, 4, 3, [], ["Steady"])
    unit(a, "lancers", "Lancers", CAV, REG_CAV, "Lance and Breech-loading Carbine", 7, 2, 3, 3, ["Steady"])

    # Guns
    unit(a, "machine-gun", "Machine-gun (Gardner, Gatling or Maxim)", ART, MG, "Machine-gun", 1, "Special", 4, 1,
         ["Steady"],
         [{"label": "As at Second El Teb (Morale 3+, not Steady)", "id": "el-teb", "add": [],
           "statBonus": {"morale": -1}, "removeSpecial": ["Steady"]}])
    unit(a, "field-gun", "Field or Screw Gun", ART, FOOT_ART, "Field Gun", 1, "3-2-1", 4, 1, ["Steady"])

    return a.build(
        "Britain's soldiers on the Nile, from Wolseley's red-coated battalions storming Urabi's lines at "
        "Tel-el-Kebir in 1882, through Graham's squares at El Teb and the Camel Corps at Abu Klea, to the khaki "
        "army with its Lee-Metfords, Maxims and Egyptian and Sudanese battalions that Kitchener led to Omdurman "
        "in 1898.",
        ["/flags/britain.svg"], None,
        notes=[
            "From the British stat tables in the book's four British scenarios: Tel-el-Kebir, Second El Teb, Abu "
            "Klea and Omdurman. Line battalions, the Royal Marines among them, are most often 6/3/4+/3 Steady with "
            "breech-loading rifles; at Omdurman the book makes them Stubborn too.",
            "Highlanders are 7/3/3+/3 Steady and Tough Fighters at Tel-el-Kebir, and 7/4/4+/3 Steady at Second El "
            "Teb. At Omdurman the Seaforths and Camerons are rated as British line.",
            "Foot Guards are the Guards Brigade at Tel-el-Kebir. At Abu Klea the camel regiments fight dismounted "
            "in the square: the Guards Camel Regiment as Guards, 6/4/4+/3 Steady, and the Heavy and Mounted "
            "Infantry Camel Regiments and the Royal Sussex as line.",
            "Light Infantry and Rifles are the Duke of Cornwall's Light Infantry and the King's Royal Rifle Corps "
            "at Tel-el-Kebir. At Second El Teb the book rates the 60th Rifles as line.",
            "Mounted Infantry are the small company at Second El Teb, rated as infantry with their own rule for "
            "mounting and dismounting.",
            "Egyptian and Sudanese Battalions are the Egyptian Army that Kitchener rebuilt under British officers, "
            "as the book rates them at Omdurman, 6/3/4+/3. For the old Egyptian Army of the 1880s, use the Egyptian "
            "Army list.",
            "Hussars are the 10th and 19th at Second El Teb and Abu Klea, rated 9 in hand-to-hand with sabre and "
            "carbine; at Abu Klea the book makes them Steady. Lancers are the 21st at Omdurman. The Indian cavalry "
            "at Tel-el-Kebir stays off the table, and the book gives it no stats.",
            "The field gun is the Royal Artillery's gun at Abu Klea. At Tel-el-Kebir the British artillery stays "
            "off the table, and the book gives it no stats.",
            "The book gives no Staff Rating to Kitchener, Gordon or Burnaby: Burnaby rides as an independent "
            "officer at Second El Teb, and at Abu Klea the British may once re-roll any die after a combat begins, "
            "the 'Burnaby effect'.",
        ],
        special_rules=BRITISH_RULES,
    )


# ─── The Egyptian Army ────────────────────────────────────────────────────────────────────────────────────────

URABI = famous("Ahmed Urabi Pasha", 9, [
    "Commands the Egyptian nationalist army in its lines at Tel-el-Kebir",
])
HICKS = famous("Lieutenant-General William Hicks Pasha", 9, [
    "Commands the Khedive's expedition to Kordofan, destroyed at Shaikan",
])
BAKER = famous("Lieutenant-General Valentine Baker Pasha", 9, [
    "Commands the Egyptian gendarmerie and the Khedive's troops at First El Teb",
])
GILES = famous("Major G. D. Giles", 8, [
    "Commands Baker's cavalry at First El Teb",
])


def egyptians():
    a = Nile("nile-egyptian", "The Egyptian Army", "nle-")
    command(a, [URABI, HICKS, BAKER], [GILES])

    # Infantry
    unit(a, "infantry", "Egyptian Infantry", INF, REG_INF, RIFLE, 3, 2, 4, 3, [],
         ["Steady", morale(5, "Morale 5+ (Khartoum)")])
    unit(a, "sudanese", "Sudanese Infantry", INF, REG_INF, RIFLE, 3, 3, 4, 3, [],
         [{"label": "Hand-to-hand 4 (First El Teb)", "id": "h2h-4", "add": [], "statBonus": {"handToHand": 1}},
          "Steady",
          {"label": "Shooting 1 (Khartoum)", "id": "shooting-1", "add": [], "statBonus": {"shooting": -2}}])
    unit(a, "turkish", "Turkish Battalion", INF, REG_INF, RIFLE, 3, 3, 4, 3, ["Steady"])
    unit(a, "bazingers", "Zubair's Bazingers", INF, IRR_INF, RIFLE, 3, 3, 4, 3, ["Steady"])
    unit(a, "gendarmerie", "Gendarmerie", INF, REG_INF, RIFLE, 3, 3, 4, "Untested", ["Untested"])
    unit(a, "irregulars", "Bedouin and Shaiqia Infantry", INF, IRR_INF, RIFLE, 3, 3, 5, 3)
    unit(a, "bashi-bazouks", "Bashi-bazouks", INF, IRR_INF, RIFLE, 3, 2, 5, 2)
    unit(a, "levy", "Citizen Levy", INF, IRR_INF, RIFLE, 3, 3, 5, 2)
    unit(a, "handlers", "Gun Handlers", INF, REG_INF, RIFLE, 1, 1, 4, 1, ["Tiny"], small=False)

    # Cavalry
    unit(a, "circassians", "Turco-Circassian Heavy Cavalry", CAV, REG_CAV, "Sabre", 6, None, 3, 2,
         ["Heavy Cavalry +1", "Ferocious Charge", "Small"])
    unit(a, "cavalry", "Egyptian Regular Cavalry", CAV, REG_CAV, CARBINE, 6, 2, 4, 3, [SKIRMISH])
    unit(a, "bashi-bazouk-horse", "Bashi-bazouk Horse", CAV, IRR_CAV, CARBINE, 4, 2, 4, 3, [SKIRMISH])
    unit(a, "arab-horse", "Arab Horse", CAV, IRR_CAV, CARBINE, 4, 2, 5, 2, [SKIRMISH, "Small"])
    unit(a, "mounted-gendarmerie", "Mounted Gendarmerie", CAV, REG_CAV, CARBINE, 4, 2, 4, 2, ["Small", "Untested"])
    unit(a, "mounted-police", "European Mounted Police", CAV, REG_CAV, CARBINE, 4, 2, 4, 2, ["Small", "Steady"])

    # Guns
    unit(a, "field-gun", "Krupp Field Gun", ART, FOOT_ART, "Rifled field gun howitzer", 1, "3-2-1", 4, 1, [],
         ["Untested",
          {"label": "Turkish-officered (Tel-el-Kebir and Khartoum: Shooting 1-2-1, Morale 3+, Steady)",
           "id": "turkish", "add": [], "swapTo": {a.uid("field-gun"): a.uid("field-gun-turkish")}}])
    unit(a, "field-gun-turkish", "Krupp Field Gun (Turkish-officered)", ART, FOOT_ART, "Rifled field gun howitzer",
         1, "1-2-1", 3, 1, ["Steady"], hidden=True)
    unit(a, "machine-gun", "Machine-gun (Nordenfelt or Gardner)", ART, MG, "Machine-gun", 1, "Special", 3, 1)

    return a.build(
        "The Khedive's army, and Urabi Pasha's: the fellahin battalions, Sudanese and Turkish regulars, Bedouin, "
        "bashi-bazouks and Krupp guns that held the lines at Tel-el-Kebir against Wolseley in 1882, then marched to "
        "their destruction under Hicks at Shaikan and Baker at El Teb and fell with Gordon in Khartoum.",
        ["/flags/egypt-khedivate.svg"], None,
        notes=[
            "From the Egyptian stat tables in the book's four Egyptian scenarios: Tel-el-Kebir (Urabi's army), "
            "Shaikan (Hicks Pasha's expedition), First El Teb (Baker Pasha's gendarmerie and the Suakin garrison) "
            "and Khartoum (Gordon's garrison). Egyptian infantry are most often 3/2/4+/3, armed with Remington "
            "rolling-block rifles and the cavalry with the carbine.",
            "At Khartoum the book rates the garrison's Egyptians 3/2/5+/3 and its Sudanese 3/1/4+/3, both Steady, "
            "and fields them in companies of four models rated as full units.",
            "Sudanese Infantry are the Sudanese regiments at Tel-el-Kebir; at First El Teb the Massowah and Senhit "
            "Black Sudanese are 4/3/4+/3 Steady.",
            "Bedouin and Shaiqia Infantry are Urabi's Arab battalions at Tel-el-Kebir, whose poor morale reflects "
            "their unwillingness to fight, and the Shaiqia at Shaikan, rated the same.",
            "Gendarmerie are the Alexandria and Cairo Gendarmerie at First El Teb, whose Stamina is left to the "
            "Untested roll, no better than 3.",
            "Gun Handlers are the gun and machine-gun crews not pulling their pieces at Shaikan and First El Teb, a "
            "Tiny unit.",
            "The Krupp guns are 3-2-1, 4+ at Shaikan and First El Teb (where they are Untested). Urabi's guns at "
            "Tel-el-Kebir and Gordon's at Khartoum have Turkish officers and are Steady, but their gunners panic as "
            "the enemy close: 1-2-1, 3+, with Stamina 2 at Tel-el-Kebir.",
            "Bashi-bazouk Horse are 4/2/4+/3 at Shaikan and Small, Stamina 2, at First El Teb.",
            "The book gives no Staff Rating to Gordon, who stays in his palace at Khartoum, nor to the garrison's "
            "commanders: use the rated Commanders. Hicks's and Urabi's other officers are 8, Baker's Egyptian "
            "officers 7.",
        ],
        special_rules=EGYPTIAN_RULES,
    )


# ─── The Mahdists ─────────────────────────────────────────────────────────────────────────────────────────────

MAHDI = famous("Muhammad Ahmad, the Mahdi", 10, [
    "Leads the ansar that destroyed Hicks Pasha's army at Shaikan and stormed Khartoum",
])
ABDULLAH = famous("Abdullah ibn Ahmed", 9, [
    "Commands the Mahdist army that broke Baker Pasha's column at First El Teb",
])
MUSA = famous("Amir Musa wad Hilu", 8, [
    "Commands the Mahdists who charged the British square at Abu Klea, where he was killed",
])


def mahdists():
    a = Nile("nile-mahdist", "The Mahdist Army", "nlm-")
    command(a, [MAHDI, ABDULLAH, MUSA], [MUSA])

    # Infantry
    unit(a, "spearmen", "Mahdist Spearmen", INF, IRR_INF, "Spears", 6, 1, 4, 3, ["Warband", "Fanatics"])
    unit(a, "riflemen", "Mahdist Riflemen", INF, IRR_INF, RIFLE, 6, 2, 4, 3, ["Fanatics"], ["Warband"])
    unit(a, "skirmishers", "Mahdist Skirmishers", INF, IRR_INF, RIFLE, 6, 3, 4, 3, ["Warband", "Fanatics"])

    # Mounted
    unit(a, "camelry", "Arab Camelry", CAV, IRR_CAV, "Spears", 6, 1, 4, 3, [SKIRMISH])
    unit(a, "horse", "Mahdist Horse", CAV, IRR_CAV, "Spear", 6, None, 4, 2, ["Warband"])

    # Captured guns
    unit(a, "field-gun", "Mahdist Field Gun", ART, FOOT_ART, "Field Gun", 1, "1-2-0", 5, 1)
    unit(a, "gatling", "Mahdist Gatling Gun", ART, MG, "Gatling Gun", 1, "Special", 5, 1)

    return a.build(
        "The ansar of Muhammad Ahmad, the Mahdi, and of the Khalifa after him: the spearmen and swordsmen of the "
        "Baqqara, Beja and Hadendowa in their patched jibbehs under the black, red and green flags, with riflemen, "
        "camelry and horse and the guns taken from the Egyptians, who destroyed Hicks Pasha's army, broke the "
        "British square at Abu Klea and took Khartoum, and charged the Maxims at Omdurman.",
        [], None,
        notes=[
            "From the Mahdist stat tables in the book's seven scenarios. The spearmen are 6/1/4+/3, a Warband with "
            "Fanatics, in every one of them; the book fields them in units of 24 to 40 figures, and at Khartoum "
            "in huge banners of 60 and 120.",
            "Riflemen are 6/2/4+/3 Fanatics at Abu Klea and Warband too at Omdurman. At Abu Klea the matchlockmen "
            "fight in mixed units of six riflemen and twelve spearmen.",
            "Skirmishers are the riflemen of Osman Digna's earthworks at Second El Teb, 6/3/4+/3, Warband and "
            "Fanatics.",
            "Arab Camelry are the camel-riders at First El Teb; Mahdist Horse are the Berber horsemen at Abu Klea.",
            "The guns are the Krupps and Gatling the ansar took from the Egyptians, as the book rates them at Second "
            "El Teb: their field guns fire canister, 0 at long range.",
            "At Second El Teb the ansar fought as small bands, not tribes: the book has the Mahdist control roll "
            "taken stand by stand.",
            "The book rates all other Mahdist commanders 8, among them Uthman al-Din at Omdurman.",
        ],
        special_rules=MAHDIST_RULES,
    )


if __name__ == "__main__":
    for nation in (british(), egyptians(), mahdists()):
        write(nation)
