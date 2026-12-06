"""Writes Death and the Landsknecht (Pike & Shotte's Great Italian Wars supplement, 1494-1530s) army lists.

Eleven lists (pages 38-65): the Italian States, Venice at home and overseas, France, Spain, the Swiss, the Germans
(the Emperor's armies and the princes' and cities'), the German Peasants, and three from beyond Italy, the English
and Scots of 1513 and the Ottoman Turks. Each gives an overall commander (Command Rating rolled before the battle),
Infantry/Artillery and Cavalry Commanders (or one of either), a table of Horse, Foot and Ordnance with their limits
and upgrades, and the dramatis personae. Where a list's units depend on the state, the years or the theatre (the
Italian States, Spain before and after 1519, the German Emperor or princes, the English in France or at home),
it's one list with a period to choose.

The book's pike blocks may also be grouped into a massed-pike keil on the table: that's a formation, not a unit, so
the builder only explains it. Upgrades that change a unit's weapons or stats (crossbows for arquebuses, lances for
javelins) are priced as the book prices them; the builder doesn't change the stats they change.

Flags (public/flags): the French fleurs-de-lis, the Burgundian saltire, St George, the Scottish lion and the Ottoman
crescent are reused; the Florentine lily, Milan's biscione, the lily halved with the papal keys, the pales of Aragon for Naples, Venice's ducal cap, the Swiss cross, the Imperial eagle and the peasants'
Bundschuh are drawn for the site.

Run from the repository root:  python3 scripts/lists/death_and_the_landsknecht.py
"""

from pike_shotte import FOOT, GUN, HORSE, ORDNANCE, ROOT, Army as _Army, up, write

SUPPLEMENT = ROOT / "src/data/supplements/death-and-the-landsknecht"
OUT = SUPPLEMENT / "nations"

FLAGS = {
    "italy": "/flags/florence-lily.svg",
    "milan": "/flags/milan-biscione.svg",
    "papal": "/flags/florence-papal.svg",
    "naples": "/flags/aragon-naples.svg",
    "venice": "/flags/venice-corno.svg",
    "france": "/flags/france-bourbon.svg",
    "spain": "/flags/spain-burgundy.svg",
    "swiss": "/flags/swiss-confederacy.svg",
    "empire": "/flags/reichsadler.svg",
    "peasants": "/flags/bundschuh.svg",
    "england": "/flags/england.svg",
    "scotland": "/flags/royal-banner-scotland.svg",
    "ottoman": "/flags/ottoman-empire.svg",
}

# ─── Commanders ─────────────────────────────────────────────────────────────────────────────────────

OVERALL = (40, "Random Command Rating: 7 on a 1, 8 on 2-5, 9 on a 6", 8)
INFANTRY = ("Infantry/Artillery Commander, Command Rating 8", 8, 40)
CAVALRY = ("Cavalry Commander, Command Rating 7", 7, 20)
EITHER = ("Infantry/Cavalry/Artillery Commander, Command Rating 8", 8, 40)


def Army(nid, name, prefix, commanders=(INFANTRY, CAVALRY), **more):
    note = ("An Infantry/Artillery or a Cavalry Commander: pick which as his rating" if len(commanders) > 1
            else "Leads infantry, cavalry or artillery")
    return _Army(nid, name, prefix, OVERALL, list(commanders), commander_note=note, **more)


COMMON_NOTES = [
    "A Pike & Shotte army has no set battalia: each battalia commander leads whatever Horse, Foot and Ordnance you "
    "give him, so the builder lets every battalia take any number of each, and checks the book's limits across the "
    "army.",
    "The overall commander's Command Rating is rolled before the battle; the builder counts him at the rating he's "
    "most likely to roll.",
    "The dramatis personae may lead the army or a battalia: pick one as the overall commander's or a battalia "
    "commander's rating. They cost what the book prices them at, in place of the commander's points.",
    "Upgrades that change a unit's weapons or stats (arquebuses for crossbows, lances for javelins) are priced as the "
    "book prices them; the builder doesn't change the unit's stats.",
]
OPTIONAL_UNITS = ("The book's optional halberdiers, dismounted men-at-arms and infantry skirmishers (page 37), used "
                  "only where the players agree, aren't in the builder.")

# ─── Dramatis personae: (name, Command Rating, points, rules[, more fields]) ────────────────────────────

VOLPE = ("'Il Grande Volpe'", 9, 70, [
    "For the Glory of my Current Employer!: once a game, every unit of a battalia he joins may become Eager and "
    "take a free move."])
UOMO = ("'Il Grande Uomo di Scienza'", 8, 50, ["Experienced Gunner: guns he joins may re-roll a miss once a game."])
ALVIANO = ("Bartolomeo d'Alviano", 9, 70, [
    "Follow me Lads!: a battalia he joins may make a free move; a unit he leads in combat gains Tough Fighters."])
FOIX = ("Gaston de Foix, Duc de Nemours", 9, 70, [
    "Follow me!: a unit of gendarmes he leads becomes Rash, and every other unit Eager."])
DE_LA_POLE = ("Richard de la Pole, 'The White Rose'", 8, 55, [
    "Leads by Example: once a game, a unit he joins gains Brave."])
CORDOBA = ("Gonzalo Fernández de Córdoba", 10, 80, [
    "Viva Santiago!: a Spanish infantry unit he joins gains +1 Morale, and adds 2 to the result of any combat he "
    "fights with it."], {"periods": ["naples"]})
FRUNDSBERG = ("Georg von Frundsberg", 9, 70, [
    "Alte Hase (Old Hare): landsknecht units within 12\" of him gain Tough Fighters."], {"periods": ["imperial"]})
WINKELRIED = ("Arnold Winkelried", 9, 50, [
    "Tough Fighter: a unit he fights with in the front rank may re-roll one failed hand-to-hand attack each turn."])
MAXIMILIAN = ("Emperor Maximilian I", 9, 70, [
    "The Last Knight: a pike block he joins becomes Brave and Steady, and gains 1 Stamina."], {"periods": ["imperial"]})
GOTZ = ("Götz von Berlichingen", 8, 50, ["Stubborn: a unit he joins gains Stubborn."])
MUNTZER = ("Thomas Müntzer", 9, 70, [
    "For Freedom!: a battalia he leads may make a free move; a unit he leads in combat gains Stubborn."])
JAMES = ("King James IV of Scotland", 9, 70, [
    "Lead by Example: he joins the front rank of the largest, best keil, which becomes Stubborn and Valiant."])
BORTHWICK = ("Robert Borthwick, Master Gunner", 9, 50, [
    "Leads a battalia of medium and heavy guns, which must work alongside the Lowland foot.",
    "Steady Aim: each gun under his command may re-roll a miss once a game."])
HOME = ("Alexander Home, 3rd Lord Home", 8, 50, [
    "Wylde Charge: Border Horse or Highlanders under his command add 1 to their combat result."])

# ─── Unit profiles: (name, category, type, armament, hand-to-hand, shooting, morale, stamina, special, points) ─


def horse(name, kind, arm, h, s, m, st, special, pts):
    return (name, HORSE, kind, arm, h, s, m, st, list(special), pts)


def foot(name, kind, arm, h, s, m, st, special, pts):
    return (name, FOOT, kind, arm, h, s, m, st, list(special), pts)


def pikes(name, h, s, special, pts, m="4+"):
    return foot(name, "Infantry Pike Block", "Pike", h, s, m, 4, special, pts)


GUNS = {
    "light-gun": ("Light Gun", ORDNANCE, "Ordnance", "Light Cannon", *GUN, [], 17),
    "medium-gun": ("Medium Gun", ORDNANCE, "Ordnance", "Medium Cannon", *GUN, [], 21),
    "heavy-gun": ("Heavy Gun", ORDNANCE, "Ordnance", "Heavy Cannon", *GUN, [], 25),
    "mortar": ("Siege Artillery", ORDNANCE, "Ordnance", "Mortar", 1, 2, "5+", 2, [], 25),
}
WAR_CART = ("War Cart", ORDNANCE, "Mobile Obstacle", "Light Cannon", 1, 3, "5+", 2, ["Small", "War Cart"], 40)

FAMIGLIA = horse("Famiglia di Casa", "Heavy Cavalry", "Lance, Mace, Sword", 9, None, "3+", 4,
                 ["Heavy Cavalry D3", "Elite 4+"], 62)
ITALIAN_MAA = horse("Italian Men-at-Arms", "Heavy Cavalry", "Lance, Sword", 8, None, "4+", 4, ["Heavy Cavalry +1"], 48)
ITALIAN_LH = horse("Italian Light Horse", "Light Horse", "Crossbow", 6, 1, "5+", 3, ["Mercenary"], 31)
MOUNTED_XBOW = horse("Mounted Crossbowmen/Arquebusiers", "Light Cavalry", "Crossbow", 6, 1, "5+", 3, [], 34)
STRADIOTS = horse("Stradiots", "Light Cavalry Skirmishers", "Javelin, Sword, Shield", 6, 1, "5+", 3,
                  ["Fire and Evade"], 35)
ITALIAN_ARQ = foot("Italian Arquebusiers", "Infantry Battle Line", "Arquebus", 3, 2, "5+", 4, ["Mercenary"], 26)
MILITIA = foot("Militia", "Infantry Battle Line", "Halberd, Shield", 6, None, "4+", 4,
               ["Double-Handed Infantry Arms", "Militia"], 33)
MILITIA_XBOW = foot("Militia Crossbowmen/Arquebusiers", "Infantry Battle Line", "Crossbow", 3, 2, "5+", 3,
                    ["Crossbows", "Militia"], 24)
SKIRMISHING_MILITIA = foot("Skirmishing Militia", "Infantry Skirmishers", "Bow", 2, 1, "5+", 3, ["Militia"], 21)
MERC_PIKES = pikes("Mercenary Pikemen", 6, None, ["Hedgehog", "Mercenary"], 31)
LANDSKNECHT_PIKES = pikes("Landsknecht or other Mercenary Pikemen", 6, 1, ["Hedgehog", "Mercenary"], 32)
LANDSKNECHT_ARQ = foot("Landsknecht or other Mercenary Arquebusiers", "Infantry Battle Line", "Arquebus", 3, 2, "5+", 4,
                       ["Mercenary"], 26)

# ─── Upgrades, as the lists word them ──────────────────────────────────────────────────────────────


def rule(name, cost, limit=None, **more):
    """An upgrade that gives the unit a special rule of the same name, e.g. Eager +3"""
    oid = "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    return up(oid, name, cost, limit, add=[name], **more)


ARQUEBUSES = lambda limit=None: up("arquebuses", "Arquebuses instead of crossbows (free)", 0, limit,
                                   remove=["Crossbows"], group="weapon")
NOT_MERCENARY = up("not-mercenary", "Not Mercenary (state-retained)", 3, remove=["Mercenary"])
MERCENARY = up("mercenary", "Mercenary (contracted)", -3, add=["Mercenary"])
RELIABLE_MILITIA = up("reliable", "Reliable in place of Militia", 7, add=["Reliable"], remove=["Militia"])
SWORD_AND_BUCKLER = up("sword-buckler", "Sword and buckler men (Reliable units only)", 4, 2, add=["Swordsmen"])
ARMOURED = rule("Armoured Front Ranks", 3)
EAGER = rule("Eager", 3)
STUBBORN = rule("Stubborn", 5)
TOUGH = rule("Tough Fighters", 1)
ARQ_FORWARD = rule("Arquebusiers Forward!", 1)
SWORDS_FORWARD = rule("Swordsmen Forward!", 2)
BAD_WAR = rule("Bad War", 0)
BLOOD_FLAG = rule("Blood Flag", 2)
FIRE_AND_EVADE = rule("Fire and Evade", 2)
SKIRMISH = up("skirmish", "Skirmish (free)", 0, add=["Skirmish"])


def stradiot_weapons(bows=1):
    return [up("lances", "Lances instead of javelins (Shooting 0)", -1, group="weapon"),
            up("bows", "Bows instead of javelins", bows, group="weapon")]


# A landsknecht pike block's upgrades, in Spain's and Germany's lists (France's has fewer)
LANDSKNECHT_UPGRADES = [EAGER, ARMOURED, STUBBORN, TOUGH, ARQ_FORWARD, SWORDS_FORWARD, BAD_WAR, BLOOD_FLAG,
                        up("not-mercenary", "Not Mercenary (landsknechts)", 3, remove=["Mercenary"])]


def guns(a, *keys, per_battalia=None, mortars=None, periods=None):
    """The ordnance the list offers, at most `per_battalia` pieces in each battalia and `mortars` in the army"""
    for k in keys:
        a.add(k, GUNS[k], max=mortars if k == "mortar" else None, periods=(periods or {}).get(k))
    if per_battalia:
        a.ordnance_per_battalia(per_battalia, [k for k in keys if k != "mortar"], "artillery pieces")


def war_carts(a, periods=None):
    a.add("war-cart", WAR_CART, max=5, periods=periods)


# ─── The book's special rules (pages 26-35) ───────────────────────────────────────────────────────────

KEIL = ("Massed-pike keil: two or more pike blocks of one battalia may form a keil with a formation change, and "
        "move and fight as one: a free move if its order fails, +1 morale save against shooting and in combat, "
        "casualties spread across its blocks, but +1 to hit it. Keils and separate pike blocks can't be mixed in "
        "one army (page 27).")
ARMOURED_RULE = ("Armoured Front Ranks (+3): +1 morale save in the first round of combat, and against non-gunpowder "
                 "missiles from the front, until shaken or disordered.")
BAD_WAR_RULE = ("Bad War (free, if both players agree): Swiss and landsknecht pike and double-handed units re-roll "
                "every failed combat attack against each other.")
FORWARD_RULES = ("Arquebusiers Forward! (+1): the pike block gains Shooting 1 for closing fire. Swordsmen Forward! "
                 "(+2): an extra combat die, and -1 to the enemy's morale save, once a melee.")
BLOOD_FLAG_RULE = ("Blood Flag (+2, landsknechts and Swiss): Ferocious Charge on its first charge of the game, but "
                   "its target gains +1 to the combat result in that first round.")
COMPOSITE_RULE = ("Composite Formation: heavy cavalry backed by lighter horsemen in its rear ranks; it fights with "
                  "the heavy profile until shaken, disordered or at half its Stamina in casualties, and then with "
                  "the lighter one.")
WAR_CART_RULE = ("War carts: a light gun that gives only closing fire and counts as a minor obstacle that cavalry "
                 "can't cross; deployed once every other unit is placed.")
MERCENARY_NOTE = "No money, no Swiss: the book's mercenaries may desert if unpaid, as the Mercenary rule says."

# ─── The Italian States (pages 38-39) ──────────────────────────────────────────────────────────────


def italian():
    a = Army("italian-states", "Italian States", "dlit-", (INFANTRY,), famous=[VOLPE, UOMO], periods=[
        ("milan", "Milan", "", FLAGS["milan"]), ("florence", "Florence or the Papal States", "", FLAGS["papal"]),
        ("naples", "Naples or another state", "", FLAGS["naples"])])
    a.add("famiglia", FAMIGLIA, max={"milan": 2, ("florence", "naples"): 1})
    a.add("condottieri", horse("Condottieri Band and other Heavy Cavalry", "Heavy Cavalry", "Lance, Sword", 8, None,
                               "4+", 4, ["Heavy Cavalry +1"], 48), opts=[MERCENARY])
    a.add("light-horse", horse("Skirmishing Light Horse", "Light Cavalry Skirmishers", "Javelin, Sword, Shield", 6, 1,
                               "5+", 3, ["Fire and Evade"], 35))
    a.add("mounted-crossbows", horse("Mounted Crossbowmen/Arquebusiers", "Light Cavalry", "Crossbow", 6, 1, "5+", 3,
                                     ["Mercenary"], 31), opts=[ARQUEBUSES(), NOT_MERCENARY])
    a.add("militia", foot("Militia", "Infantry Battle Line", "Halberd, Spear, Sword", 6, None, "4+", 4,
                          ["Double-Handed Infantry Arms", "Militia"], 33), opts=[RELIABLE_MILITIA, SWORD_AND_BUCKLER])
    a.add("militia-crossbows", MILITIA_XBOW, opts=[ARQUEBUSES(), RELIABLE_MILITIA])
    a.add("skirmishers", SKIRMISHING_MILITIA, max=2)
    a.add("pikes", MERC_PIKES, large=(6, None), periods=["florence"],
          opts=[up("not-mercenary", "Not Mercenary (Florence)", 3, remove=["Mercenary"])])
    a.add("arquebusiers", ITALIAN_ARQ, name="Mercenary Arquebusiers")
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=2, mortars=1)
    return a.build(
        "The armies of Milan, Florence, Naples and the Papacy: condottieri men-at-arms and the dukes' household "
        "cavalry, massed handguns, and the Romagna's red-and-white pikemen.",
        [FLAGS["milan"], FLAGS["papal"], FLAGS["naples"]],
        ["Choose the state: Milan may field two units of Famiglia di Casa, the others one; only Florence and the "
         "Papal States may field mercenary pikemen.",
         "Up to two Reliable militia units may become sword and buckler men.",
         OPTIONAL_UNITS],
        [KEIL, MERCENARY_NOTE], COMMON_NOTES)


# ─── Venice (pages 40-41) and her overseas territories (42-43) ───────────────────────────────────────


def venetian():
    a = Army("venetian", "Venetian", "dlve-", famous=[ALVIANO])
    a.add("famiglia", FAMIGLIA, max=2)
    a.add("condottieri", horse("Condottieri Band and other Heavy Cavalry", "Heavy Cavalry", "Lance, Sword", 8, None,
                               "4+", 4, ["Heavy Cavalry +1", "Mercenary"], 45), opts=[NOT_MERCENARY])
    a.add("mounted-crossbows", MOUNTED_XBOW, opts=[ARQUEBUSES(), FIRE_AND_EVADE])
    a.add("stradiots", STRADIOTS, opts=[*stradiot_weapons(1), MERCENARY])
    a.add("pikes", MERC_PIKES, max=2, large=(6, None), opts=[ARMOURED, NOT_MERCENARY])
    a.add("arquebusiers", ITALIAN_ARQ, name="Mercenary Arquebusiers", max=2)
    a.add("militia", MILITIA, opts=[RELIABLE_MILITIA, SWORD_AND_BUCKLER, ARMOURED])
    a.add("militia-crossbows", MILITIA_XBOW, opts=[ARQUEBUSES(), RELIABLE_MILITIA])
    a.add("skirmishers", SKIRMISHING_MILITIA, cost=20, max=2)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=3, mortars=1)
    return a.build(
        "La Serenissima's army on the Terraferma: condottieri and the nobles' households, Albanian stradiots, "
        "Romagnol pikes and arquebus-armed militia.",
        [FLAGS["venice"]],
        ["Up to two Reliable militia units may become sword and buckler men.", OPTIONAL_UNITS],
        [KEIL, ARMOURED_RULE, MERCENARY_NOTE], COMMON_NOTES)


def venetian_overseas():
    a = Army("venetian-overseas", "Venetian Overseas Territories", "dlvo-")
    a.add("cavalleria", horse("Cavalleria Leggier and Elmeti", "Heavy Cavalry", "Lance, Sword", 8, None, "4+", 4,
                              ["Heavy Cavalry +1"], 48), max=1)
    a.add("stradiots", STRADIOTS, name="Stradiots and other Light Cavalry", opts=stradiot_weapons(1))
    a.add("mounted-crossbows", MOUNTED_XBOW, opts=[ARQUEBUSES(), FIRE_AND_EVADE])
    a.add("militia", MILITIA, name="City Militia",
          opts=[RELIABLE_MILITIA, up("scapoli", "Scapoli marines, sword and buckler (Reliable units only)", 4, 2,
                                     add=["Swordsmen"]), ARMOURED])
    a.add("militia-crossbows", MILITIA_XBOW, name="City Militia and Mercenaries", opts=[ARQUEBUSES(), RELIABLE_MILITIA])
    a.add("skirmishers", SKIRMISHING_MILITIA, max=2)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=2, mortars=1)
    return a.build(
        "Venice's garrisons against the Turks, from Dalmatia to Crete and Cyprus: stradiots, city militia and the "
        "Scapoli marines of her fleet.",
        [FLAGS["venice"]],
        ["Up to two Reliable militia units may become Scapoli marines, sword and buckler men.", OPTIONAL_UNITS],
        [ARMOURED_RULE], COMMON_NOTES)


# ─── France (pages 44-47) ─────────────────────────────────────────────────────────────────────────


def french():
    a = Army("french-italian-wars", "French", "dlfr-", famous=[FOIX, DE_LA_POLE])
    a.add("gendarmes", horse("Gendarmes d'Ordonnance", "Heavy Horse", "Lance, Mace, Sword", 9, None, "3+", 4,
                             ["Heavy Cavalry D3", "Elite 4+"], 64), max=4,
          opts=[up("composite", "Composite Formation (no Archers d'Ordonnance in the army)", -8,
                   add=["Composite Formation"])])
    a.add("archers", horse("Archers d'Ordonnance", "Heavy Horse", "Lance, Sword", 8, None, "3+", 4,
                           ["Heavy Cavalry +1", "Lancers"], 57), max=4)
    a.add("light-horse", horse("French Light Horse", "Horse", "Crossbow", 7, 1, "4+", 3, [], 40),
          opts=[ARQUEBUSES(), SKIRMISH])
    a.add("pikes", pikes("French Pikemen", 5, 1, ["Hedgehog", "Militia"], 31), large=(6, None),
          opts=[EAGER, up("not-militia", "Not Militia", 3, remove=["Militia"]),
                rule("Reliable", 4), ARMOURED, ARQ_FORWARD, SWORDS_FORWARD])
    a.add("infantry", foot("French Infantry", "Infantry Battle Line", "Crossbow", 3, 2, "5+", 4, ["Militia"], 28),
          max=4, opts=[ARQUEBUSES(), up("not-militia", "Not Militia", 3, remove=["Militia"]), rule("Reliable", 4)])
    a.add("swiss-pikes", pikes("Swiss Pikemen", 7, 1, ["Hedgehog", "Ferocious Charge", "Elite 4+"], 45),
          large=(6, None), opts=[EAGER, ARMOURED])
    a.add("swiss-crossbows", foot("Swiss Crossbowmen or Arquebusiers", "Infantry Battle Line", "Crossbow", 4, 2, "4+",
                                  3, [], 32), opts=[ARQUEBUSES()])
    a.per(["swiss-crossbows"], ["swiss-pikes"], 1, "unit of Swiss pikemen", "Swiss Crossbowmen or Arquebusiers")
    a.add("italian-men-at-arms", ITALIAN_MAA, opts=[MERCENARY])
    a.add("italian-light-horse", ITALIAN_LH, opts=[ARQUEBUSES(), NOT_MERCENARY])
    a.add("stradiots", STRADIOTS, opts=[*stradiot_weapons(2), MERCENARY])
    a.add("italian-arquebusiers", ITALIAN_ARQ, opts=[NOT_MERCENARY])
    a.add("landsknecht-pikes", LANDSKNECHT_PIKES, large=(6, None),
          opts=[EAGER, ARMOURED, STUBBORN, TOUGH,
                up("not-mercenary", "Not Mercenary (landsknechts)", 3, remove=["Mercenary"])])
    a.add("landsknecht-arquebusiers", LANDSKNECHT_ARQ, opts=[NOT_MERCENARY])
    a.per(["landsknecht-arquebusiers"], ["landsknecht-pikes"], 1, "unit of mercenary pikemen",
          "Landsknecht or other Mercenary Arquebusiers")
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=3, mortars=2)
    return a.build(
        "The armies of Charles VIII, Louis XII and Francis I: the gendarmes of the Compagnies d'Ordonnance, the best "
        "heavy cavalry in Europe, with Swiss and landsknecht pike hired to stand beside them.",
        [FLAGS["france"]],
        ["Command: all the gendarmes fight together under the overall commander; French and Swiss pike each in "
         "their own battalia; landsknechts and mercenaries may share one with Italian arquebusiers; Italian light "
         "horse and stradiots fight together.",
         "If any gendarmes take the Composite Formation, the army can't have Archers d'Ordonnance.",
         "French infantry: up to four with crossbows or two with arquebuses if no French pike are fielded, and only "
         "one with arquebuses if the French pike form a keil. The builder checks four at most.",
         "One unit of Swiss crossbowmen or arquebusiers per unit of Swiss pike, and one landsknecht arquebusier unit "
         "per mercenary pike block; only one of either if their pike form a keil.",
         OPTIONAL_UNITS],
        [KEIL, ARMOURED_RULE, FORWARD_RULES, COMPOSITE_RULE, MERCENARY_NOTE], COMMON_NOTES)


# ─── Spain (pages 48-50) ──────────────────────────────────────────────────────────────────────────


def spanish():
    a = Army("spanish-italian-wars", "Spanish", "dlsp-", famous=[CORDOBA, FRUNDSBERG], periods=[
        ("naples", "The Great Captain's wars", "1495-1518"), ("imperial", "Charles V's wars", "1519-1525")])
    a.add("men-at-arms", horse("Spanish Men-at-Arms", "Heavy Cavalry", "Lance, Sword", 8, None, "4+", 4,
                               ["Heavy Cavalry +1"], 48))
    a.add("jinetes", horse("Jinetes", "Light Cavalry Skirmishers", "Javelin, Sword, Shield", 6, 1, "5+", 3,
                           ["Fire and Evade"], 35))
    a.per(["men-at-arms"], ["jinetes"], 1, "unit of jinetes", "Spanish Men-at-Arms")
    a.add("colunela", foot("Colunela Foot", "Infantry Battle Line", "Pike", 8, 2, "4+", 5, ["Hedgehog", "Swordsmen"],
                           49), large=(8, None),
          opts=[EAGER, rule("Disciplined Shooting", 3), STUBBORN, rule("Superbly Drilled", 5), ARQ_FORWARD,
                rule("Sword & Buckler Men Forward!", 2), rule("Steady", 5)])
    a.add("arquebusiers", foot("Brigaded or Independent Arquebusier Companies", "Infantry Battle Line", "Arquebus",
                               3, 2, "5+", 3, [], 25), large=(8, 1),
          opts=[rule("Controlled Fire", 3, 1), rule("First Fire", 1), rule("Sharpshooters", 3)])
    a.per(["arquebusiers"], ["colunela"], 1, "two colunelas", "Arquebusier Companies", ratio=2)
    a.add("italian-men-at-arms", ITALIAN_MAA, opts=[MERCENARY])
    a.add("italian-light-horse", ITALIAN_LH, opts=[ARQUEBUSES()])
    a.add("italian-arquebusiers", ITALIAN_ARQ, max=2)
    a.add("landsknecht-pikes", LANDSKNECHT_PIKES, large=(6, None), periods=["imperial"], opts=LANDSKNECHT_UPGRADES)
    a.add("landsknecht-arquebusiers", LANDSKNECHT_ARQ, periods=["imperial"])
    a.per(["landsknecht-arquebusiers"], ["landsknecht-pikes"], 1, "unit of mercenary pikemen",
          "Landsknecht or other Mercenary Arquebusiers")
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=3, mortars=1)
    war_carts(a, periods=["naples"])
    return a.build(
        "Spain from the Great Captain's campaigns in Naples to Pavia: the colunelas of pike, sword-and-buckler men "
        "and arquebusiers that became the tercio, with jinetes, Italian allies and Imperial landsknechts.",
        [FLAGS["spain"]],
        ["Command: Spanish, German (landsknecht) and Italian units fight in their own battalias.",
         "Each unit of Spanish men-at-arms needs a unit of jinetes; one arquebusier company per two colunelas.",
         "Landsknechts only from 1519. War carts (up to five) only in battles of 1512, as at Ravenna; de Córdoba "
         "leads in the Great Captain's wars, Frundsberg in Charles V's.",
         "Only one arquebusier company may be Large, and one take Controlled Fire; only a company with Controlled "
         "Fire may take First Fire and Sharpshooters.",
         "A Spanish army may use prepared earthworks (page 35).",
         OPTIONAL_UNITS],
        [KEIL, FORWARD_RULES, BAD_WAR_RULE, BLOOD_FLAG_RULE,
         "Controlled Fire (+3): arquebusiers who haven't moved or fired may stop a charging pike block in its tracks, "
         "disordering it where it's hit.",
         "Disciplined Shooting (+3): cavalry charging the colunela get no charge bonuses, and the pike block doubles "
         "its combat dice; its arquebusier wings shoot and shelter in it.",
         WAR_CART_RULE, MERCENARY_NOTE], COMMON_NOTES)


# ─── The Swiss (pages 52-53) ──────────────────────────────────────────────────────────────────────


def swiss():
    a = Army("swiss-confederacy", "Swiss", "dlsw-", famous=[WINKELRIED])
    a.add("light-horse", horse("Swiss Light Horse", "Light Cavalry", "Crossbow", 7, 1, "4+", 3, ["Fire and Evade"], 35),
          max=2, opts=[ARQUEBUSES(), SKIRMISH])
    a.add("milanese", horse("Milanese Men-at-Arms", "Heavy Cavalry", "Lance, Sword", 6, None, "4+", 3,
                            ["Heavy Cavalry +1", "Lancers", "Small"], 45), max=2, standard=(6, None))
    a.add("pikes", pikes("Swiss Pikemen", 7, None, ["Elite 4+", "Hedgehog", "Ferocious Charge"], 44), large=(6, None),
          opts=[EAGER, ARMOURED, STUBBORN, TOUGH, ARQ_FORWARD, SWORDS_FORWARD, BAD_WAR, BLOOD_FLAG])
    a.add("halberdiers", foot("Swiss Halberdiers", "Infantry Battle Line", "Halberd", 6, None, "4+", 4,
                              ["Double-Handed Infantry Arms", "Elite 4+", "Ferocious Charge"], 45))
    a.add("crossbows", foot("Swiss Crossbowmen/Arquebusiers", "Infantry Battle Line", "Crossbow", 4, 2, "4+", 3, [], 32),
          opts=[ARQUEBUSES()])
    a.per(["halberdiers"], ["pikes"], 1, "pike block", "Swiss Halberdiers")
    a.per(["crossbows"], ["pikes"], 1, "pike block", "Swiss Crossbowmen/Arquebusiers")
    a.add("light-gun", GUNS["light-gun"], max=2)
    return a.build(
        "The Confederation's armies of the Swabian War and the wars for Milan: pike keils of the vorhut, "
        "gewaltshaufen and nachhut, screened by crossbowmen and halberdiers, and feared across Europe.",
        [FLAGS["swiss"]],
        ["Command: the army forms three battalias, the vorhut (vanguard), gewaltshaufen (main body) and nachhut "
         "(rearguard). The main body and rearguard each need at least two pike units with their missile and "
         "halberdier support; the vanguard may be halberdiers, missile troops, light horse and pike. Every unit of a "
         "battalia keeps within 6\" of the rest.",
         "A fourth battalia of Milanese allies may be formed, under a Milanese cavalry commander, with no Swiss in it "
         "and none of them in the Swiss battalias.",
         "One unit of halberdiers and one of crossbowmen or arquebusiers per pike block. If the pike form keils, at "
         "least half the halberdiers and two thirds of the missile troops go in the vorhut.",
         "Up to two light guns in the army."],
        [KEIL, ARMOURED_RULE, FORWARD_RULES, BAD_WAR_RULE, BLOOD_FLAG_RULE], COMMON_NOTES)


# ─── The Germans (pages 54-57) ────────────────────────────────────────────────────────────────────


def german():
    a = Army("german-imperial", "German", "dlge-", (EITHER,), famous=[MAXIMILIAN, GOTZ], periods=[
        ("imperial", "The Emperor's army", ""), ("princes", "German princes and city states", "")])
    a.add("household-knights", horse("Household Knights", "Heavy Cavalry", "Lance, Mace, Sword", 9, None, "3+", 4,
                                     ["Heavy Cavalry D3", "Elite 4+"], 64), max=1)
    a.add("men-at-arms", horse("Men-at-Arms and Lesser Knights", "Heavy Cavalry", "Lance, Sword", 8, None, "4+", 4,
                               ["Heavy Cavalry +1"], 48), large=(6, None),
          opts=[up("composite", "Composite Formation (no locally raised horse in the army)", -8,
                   add=["Composite Formation"], sizeCost={"large": -10})])
    a.add("local-horse", horse("Locally Raised Horse", "Cavalry", "Spear, Sword", 6, 1, "5+", 3, [], 33))
    a.add("reiter", horse("Reiter", "Cavalry", "Spear, Pistol, Sword", 8, 1, "4+", 3, ["Fire and Evade"], 43),
          large=(8, None))
    a.add("light-horse", horse("Skirmishing Light Horse", "Light Cavalry Skirmishers", "Javelin, Sword, Shield", 6, 1,
                               "5+", 3, ["Fire and Evade"], 35))
    a.add("mercenary-light-horse", horse("Mercenary Light Horse", "Light Cavalry", "Crossbow", 6, 1, "5+", 3,
                                         ["Mercenary"], 31),
          opts=[ARQUEBUSES(), up("halbbuchsen", "Halbbüchsenschützen: heavily armoured handgunners (Hand-to-Hand 7, "
                                 "Stamina 4, Cavalry, may skirmish)", 9, 1)])
    a.add("landsknecht-pikes", LANDSKNECHT_PIKES, name="Landsknecht and other Mercenary Pikemen", large=(6, None),
          opts=LANDSKNECHT_UPGRADES)
    a.add("landsknecht-arquebusiers", LANDSKNECHT_ARQ, name="Landsknecht and other Mercenary Arquebusiers", cost=22,
          opts=[NOT_MERCENARY])
    a.per(["landsknecht-arquebusiers"], ["landsknecht-pikes"], 1, "unit of mercenary pikemen",
          "Landsknecht and other Mercenary Arquebusiers")
    a.add("city-militia", foot("City Militia", "Infantry Battle Line", "Halberds, Spears, Swords, Shields", 6, None,
                               "4+", 4, ["Double-Handed Infantry Arms", "Militia"], 33),
          periods=["princes"], opts=[RELIABLE_MILITIA])
    a.add("city-crossbows", foot("City Militia Crossbowmen/Arquebusiers", "Infantry Battle Line", "Crossbow", 3, 2,
                                 "5+", 3, ["Crossbows", "Militia"], 27), periods=["princes"],
          opts=[ARQUEBUSES(), RELIABLE_MILITIA])
    a.add("city-pikes", MERC_PIKES, name="City-hired Mercenary Pikemen", large=(6, None), periods=["princes"])
    a.add("italian-men-at-arms", ITALIAN_MAA, opts=[MERCENARY])
    a.add("italian-light-horse", ITALIAN_LH, opts=[ARQUEBUSES()])
    a.add("stradiots", STRADIOTS, special=["Fire and Evade", "Mercenary"], cost=32, opts=stradiot_weapons(2))
    a.add("italian-arquebusiers", ITALIAN_ARQ, max=2)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=2, mortars=1)
    return a.build(
        "The Holy Roman Empire under Maximilian I, and the armies of the German princes and cities: landsknechts, "
        "the Emperor's own answer to the Swiss, with knights, reiter and city militia.",
        [FLAGS["empire"]],
        ["Command: landsknechts fight in their own battalias, and so do Italian allies and mercenaries. The household "
         "knights (one unit) must be in the overall commander's battalia.",
         "City militia serve only the princes and city states, not the Emperor.",
         "If any men-at-arms take the Composite Formation (-8, or -10 if Large), the army can't have locally raised "
         "horse.",
         "Reiter only from the 1530s. One mercenary light horse unit may be Halbbüchsenschützen.",
         "One landsknecht arquebusier unit per mercenary pike block, or up to two if the pike form keils.",
         "Maximilian leads the Emperor's army; Götz von Berlichingen the princes' and cities'.",
         OPTIONAL_UNITS],
        [KEIL, ARMOURED_RULE, FORWARD_RULES, BAD_WAR_RULE, BLOOD_FLAG_RULE, COMPOSITE_RULE, MERCENARY_NOTE],
        COMMON_NOTES)


# ─── The German Peasants (pages 58-59) ────────────────────────────────────────────────────────────


def peasants():
    a = Army("german-peasants", "German Peasants", "dlgp-", (INFANTRY,), famous=[MUNTZER, GOTZ])
    a.add("horse", horse("Peasant Horse", "Cavalry", "Spear, Sword", 4, 1, "5+", 2, ["Small"], 25), max=1,
          standard=(6, None))
    a.add("pikes", MERC_PIKES, name="Mercenary Pikemen or Trained Peasants", opts=[NOT_MERCENARY])
    a.add("arquebusiers", foot("Mercenary Arquebusiers", "Infantry Battle Line", "Arquebus", 1, 1, "5+", 3,
                               ["Mercenary", "Small"], 19), max=1, standard=(8, None))
    a.add("crossbows", foot("Peasant Crossbowmen/Arquebusiers", "Infantry Battle Line", "Crossbow", 3, 2, "5+", 4,
                            ["Mercenary"], 28), max=3, opts=[ARQUEBUSES(1)])
    a.add("peasants", foot("Peasants with Mixed Weapons", "Warband Infantry", "Mixed", 2, 1, "6+", 2, ["Militia"], 12))
    guns(a, "light-gun", "medium-gun", per_battalia=1)
    war_carts(a)
    return a.build(
        "The Great Peasants' War of 1524-1525: rebels under the Bundschuh banner, with hired pikemen, crossbows, "
        "a few guns and their war carts against the princes. A 'fun' list, as the book says.",
        [FLAGS["peasants"]],
        ["The war carts (up to five) are immobile: deploy them once every other unit is placed.",
         "One crossbow unit may take arquebuses."],
        [WAR_CART_RULE], COMMON_NOTES)


# ─── England (pages 60-61) ────────────────────────────────────────────────────────────────────────


def english():
    a = Army("english-1513", "English", "dlen-", (EITHER,), periods=[
        ("france", "In France", "1513"), ("britain", "In Britain", "1513")])
    a.add("pensioners", horse("Gentlemen Pensioners and the King's Entourage", "Heavy Cavalry", "Lance, Mace, Sword",
                              7, None, "3+", 3, ["Heavy Cavalry D3", "Elite 4+", "Small"], 56), max=1,
          periods=["france"])
    a.add("burgundians", horse("Mercenary Burgundian Horse", "Heavy Cavalry", "Lance, Sword", 8, None, "4+", 4,
                               ["Heavy Cavalry +1", "Mercenary"], 45), max=1, periods=["france"])
    a.add("demi-lances", horse("Demi-lances", "Heavy Cavalry", "Lance, Sword", 6, None, "3+", 3,
                               ["Heavy Cavalry +1", "Small"], 44), max=2, standard=(6, 1))
    a.add("border-horse", horse("Border Staves, Reivers and other Light Horse", "Cavalry", "Spear, Sword, Shield", 7,
                                None, "4+", 3, [], 38), max=3,
          opts=[SKIRMISH, up("javelins", "Javelins (Shooting 1)", 1, group="weapon"),
                up("crossbows", "Crossbows (Shooting 1)", 2, 1, group="weapon")])
    a.add("landsknecht-pikes", MERC_PIKES, name="Landsknechts and other Mercenary Pikemen", large=(6, None),
          periods=["france"])
    a.add("landsknecht-arquebusiers", foot("Landsknechts and other Mercenary Arquebusiers", "Infantry Battle Line",
                                           "Arquebus", 2, 1, "5+", 3, ["Mercenary", "Small"], 20),
          standard=(8, 1), periods=["france"])
    a.per(["landsknecht-arquebusiers"], ["landsknecht-pikes"], 1, "mercenary pike block",
          "Landsknechts and other Mercenary Arquebusiers")
    a.add("gallowglass", foot("Enlisted Irish Gallowglass", "Infantry Battle Line", "Double-handed Axe, Javelins", 6,
                              1, "4+", 4, ["Double-Handed Infantry Arms", "Ferocious Charge", "Stubborn", "Mercenary"],
                              40), max=2, periods=["france"])
    a.add("bonnachts", foot("Bonnachts", "Infantry Battle Line", "Double-handed Axe, Javelins", 4, 1, "5+", 3,
                            ["Double-Handed Infantry Arms", "Mercenary"], 25), periods=["france"],
          opts=[up("sword-shield", "Sword and shield (Swordsmen)", 2, add=["Swordsmen"],
                   remove=["Double-Handed Infantry Arms"])])
    a.add("kern", foot("Enlisted Irish Kern", "Infantry Skirmishers", "Sword, Javelins", 4, 1, "5+", 3, ["Mercenary"],
                       22), periods=["france"])
    a.per(["bonnachts"], ["gallowglass"], 1, "unit of Gallowglass", "Bonnachts")
    a.per(["kern"], ["gallowglass"], 2, "unit of Gallowglass", "units of Enlisted Irish Kern")
    a.add("marines", foot("'Marines'", "Infantry Block", "Bills or Halberds", 6, None, "4+", 4,
                          ["Double-Handed Infantry Arms"], 36), max=2, periods=["britain"], opts=[ARMOURED])
    a.add("bill-and-bow", foot("Bill and Longbow", "Infantry Battle Line", "Bill, Longbow", 6, 2, "4+", 4,
                               ["Double-Handed Infantry Arms"], 40), opts=[ARMOURED])
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=2, mortars=1,
         periods={"heavy-gun": ["france"], "mortar": ["france"]})
    return a.build(
        "Henry VIII's armies of 1513: the invasion of France and the Battle of the Spurs, and Surrey's army that "
        "met the Scots at Flodden, mostly bill and longbow companies with the latest guns.",
        [FLAGS["england"]],
        ["Choose where the battle is: the Gentlemen Pensioners, Burgundian horse, landsknechts, the Irish, heavy guns "
         "and mortars fight only in France; Lord Howard's 'marines' from the fleet only in Britain.",
         "One mercenary arquebusier unit per mercenary pike block; one unit of Bonnachts and two of Irish Kern per "
         "unit of Gallowglass. One demi-lance unit may be standard-sized.",
         "Bill and Longbow are the book's combined companies; for separate billmen and bowmen use the Pike & Shotte "
         "rulebook (page 115)."],
        ["English longbowmen: a Bill and Longbow unit may re-roll one missed hit each Shooting phase.", ARMOURED_RULE],
        COMMON_NOTES)


# ─── Scotland (pages 62-63) ───────────────────────────────────────────────────────────────────────


def scottish():
    a = Army("scottish-1513", "Scottish", "dlsc-", generals=[JAMES], leaders=[BORTHWICK, HOME])
    a.add("men-at-arms", horse("Men-at-Arms", "Heavy Cavalry", "Lance, Sword", 6, None, "3+", 3,
                               ["Heavy Cavalry +1", "Small"], 44), max=1)
    a.add("border-horse", horse("Border Horse", "Light Cavalry Skirmishers", "Javelin, Sword, Shield", 6, 1, "5+", 3,
                                ["Fire and Evade"], 35),
          opts=[up("crossbows", "Crossbows instead of javelins", 1, 2, group="weapon"),
                up("lances", "Lances instead of javelins (Shooting 0)", -1, 2, group="weapon")])
    a.add("pikes", pikes("Lowland Infantry", 6, None, ["Hedgehog"], 34), large=(6, None),
          opts=[up("freshly-raised", "Freshly Raised", -3, add=["Freshly Raised"], group="quality"),
                up("reliable", "Reliable", 4, add=["Reliable"], group="quality"), EAGER, ARMOURED])
    a.add("arquebusiers", foot("Scottish and Contracted Arquebusiers", "Infantry Battle Line", "Arquebus", 2, 1, "5+",
                               2, ["Small"], 19), standard=(8, 1))
    a.per(["arquebusiers"], ["pikes"], 1, "two pike blocks", "Scottish and Contracted Arquebusiers", ratio=2)
    a.add("highlanders", foot("Highland Levies", "Warband Infantry", "Mixed Hand Weapons, Bow", 6, 1, "5+", 3,
                              ["Clansman", "Eager", "Swordsman"], 34),
          opts=[rule("Terrifying Charge", 5, 1)])
    a.add("bowmen", foot("Highland Bowmen", "Foot Battle Line", "Bow", 3, 1, "5+", 3, [], 25), max=1)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", mortars=1)
    a.caps.append({"unitIds": [a.uid("medium-gun"), a.uid("heavy-gun")], "max": 4,
                   "label": "medium or heavy guns, in the overall commander's battalia"})
    return a.build(
        "James IV's army at Flodden, 1513: Lowland pike drilled in the Swiss manner by French captains, the "
        "Highland levies and Border horse, and the Master Gunner's great guns.",
        [FLAGS["scotland"]],
        ["The men-at-arms (one unit) only with the king as overall commander, as his retinue.",
         "Border horse, Highland levies and Highland bowmen fight only in battalias of their own kinds, each with at "
         "most one light gun; up to four other guns, all in the overall commander's battalia.",
         "One arquebusier unit per two pike blocks; one may be standard-sized. One unit of Highland levies may be "
         "Islesmen or Redshanks, with Terrifying Charge.",
         "Scottish keils have no embedded or attached arquebusiers."],
        [KEIL, ARMOURED_RULE], COMMON_NOTES)


# ─── The Ottoman Turks (pages 64-65) ──────────────────────────────────────────────────────────────


def ottoman():
    a = Army("ottoman-turkish", "Ottoman Turkish", "dlot-", (EITHER,))
    a.add("household", horse("Qapu Khalqi Household Cavalry", "Heavy Cavalry", "Lance, Mace, Sword, Bow", 9, 1, "3+",
                             4, ["Heavy Cavalry +1", "Elite 4+"], 62), max=3)
    a.add("sipahis", horse("Timariot Feudal Sipahis and Conullu", "Heavy Cavalry", "Lance, Mace, Sword, Bow", 7, 1,
                           "4+", 3, ["Heavy Cavalry +1"], 40))
    a.add("akincis", horse("Akincis and other Light Horse", "Light Cavalry Skirmishers", "Sword, Bow", 6, 1, "5+", 3,
                           [], 34),
          opts=[up("deli", "Lance as well (deli or Balkan volunteers, free)", 0),
                rule("Fanatics", 5, 2)])
    a.add("tartars", horse("Tartars and other Irregular Light Horse", "Light Cavalry Skirmishers", "Sword, Bow", 4, 1,
                           "6+", 3, ["Marauder"], 31))
    a.add("janissaries", foot("Janissaries", "Infantry Battle Line", "Bow, Sword", 5, 1, "4+", 3, ["Elite 4+"], 37),
          opts=[rule("Fanatics", 5), rule("Swordsmen", 4),
                up("arquebuses", "Arquebuses instead of bows (free)", 0, group="weapon"),
                up("double-handed", "Double-handed weapons (free)", 0, 1, add=["Double-Handed Infantry Arms"],
                   group="weapon")])
    a.add("azabs", foot("Azabs", "Infantry Battle Line", "Bow, Sword", 3, 1, "5+", 3, [], 25),
          opts=[up("arquebuses", "Arquebuses instead of bows (free)", 0, 3)])
    a.add("voynuks", foot("Balkan Voynuks and other Heavy Infantry", "Infantry Block", "Halberds and other Pole-arms",
                          6, None, "4+", 4, ["Double-Handed Infantry Arms"], 36), max=2)
    a.add("levies", foot("Massed Levies", "Warband Infantry", "Mixed", 2, 1, "6+", 2, ["Militia"], 12), large=(8, None))
    a.add("irregulars", foot("Irregular Infantry", "Infantry Skirmishers", "Bow, Sword", 3, 1, "5+", 3, [], 25))
    war_carts(a)
    guns(a, "light-gun", "medium-gun", "heavy-gun", "mortar", per_battalia=3, mortars=2)
    return a.build(
        "Suleiman the Magnificent's armies, France's allies against the Emperor: Janissaries and Sipahis at the "
        "core, with akincis, Tartars, Balkan voynuks and a great artillery train.",
        [FLAGS["ottoman"]],
        ["Command: Janissaries, Azabs and the cavalry fight in battalias of their own kind; up to three guns in "
         "each infantry battalia.",
         "Up to two units of deli volunteers may be Fanatics, and one unit of Janissaries take double-handed "
         "weapons; up to three units of Azabs may take arquebuses."],
        [WAR_CART_RULE], COMMON_NOTES)


SUPPLEMENT_JSON = {
    "id": "death-and-the-landsknecht",
    "ruleset": "pike-and-shotte",
    "name": "Death & the Landsknecht",
    "blurb": "Pike & Shotte supplement covering the Great Italian Wars, 1494-1530s: France, Spain, the Empire, the "
             "Swiss and the Italian states fight for Italy with pike keils, gendarmes and the first massed arquebuses.",
    "year": 1494,
    "link": {
        "label": "Death & the Landsknecht at Warlord Games",
        "url": "https://store.warlordgames.com/products/digital-death-the-landsknecht-pike-shotte-supplement-pdf",
    },
}


if __name__ == "__main__":
    write(SUPPLEMENT / "supplement.json", SUPPLEMENT_JSON)
    for n in [italian(), venetian(), venetian_overseas(), french(), spanish(), swiss(), german(), peasants(),
              english(), scottish(), ottoman()]:
        write(OUT / f"{n['id']}.json", n)
