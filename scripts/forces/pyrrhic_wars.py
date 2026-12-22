"""
Writes the Pyrrhic Wars' battles (src/data/battles/<id>.json): pages with their commanders, accounts and pictures,
and the armies that fought them on the lists in Hail Caesar's The Pyrrhic Wars: Pyrrhus in Italy, in Sicily and,
back in Greece, his late army; the Romans, Carthaginians and Antigonids against him.

The ancient writers give numbers for some armies and the order of battle for one (Dionysius at Asculum), rarely
more, so the units are ours: about one to so many men, as each battle's notes say, in the proportions the lists
ask for. Dates, commanders, strengths and results are from each battle's Wikipedia article (strengths.ts and
results.ts); summaries are our own words.

    python3 scripts/forces/pyrrhic_wars.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "pyrrhic-wars"
C = "https://commons.wikimedia.org/wiki/File:"

ITALY, ROME, SICILY, CARTHAGE = "pyrrhus-in-italy", "republican-roman", "sicilian-pyrrhic", "carthaginian"
LATE, ANTIGONID, GREEKS = "late-pyrrhic", "antigonid", "magna-graecia"
DIVISION = {ITALY: "pi-division", ROME: "rr-division", SICILY: "sp-division", CARTHAGE: "ca-division",
            LATE: "lp-division", ANTIGONID: "an-division", GREEKS: "mg-division"}
COMMANDER = "Commander (Leadership 8)"
GENERAL = "General (Leadership 9)"
PYRRHUS = "Pyrrhus of Epirus (Leadership 10)"
STRATEGOS = "Mercenary Strategos (Leadership 9)"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def many(n, unit, name, *options):
    return [u(unit, f"{name} ({i + 1})" if n > 1 else name, *options) for i in range(n)]


def legion(name):
    """A Roman legion as the list has it: hastati and principes in pairs to each unit of triarii, with its velites"""
    return [*many(2, "rr-hastati", f"{name}: hastati"), *many(2, "rr-principes", f"{name}: principes"),
            u("rr-triarii", f"{name}: triarii"), u("rr-skirmishers", f"{name}: velites")]


def division(nation, name, commander, units, variant=COMMANDER):
    return {"type": DIVISION[nation], "name": name, "commander": {"variant": variant, "name": commander},
            "units": units}


def force(fid, nation, name, side, summary, scale, divisions, general=0, notes=(), missing=(), flag=None):
    d = {"id": fid, "nationId": nation, "name": name, "side": side, **({"flag": flag} if flag else {}),
         "summary": summary,
         "notes": [f"Built on The Pyrrhic Wars' {LIST_NAMES[nation]} list. The units are ours, in the shares the "
                   f"list asks for: one stands for about {scale} men, a small one for half as many.", *notes]}
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["brigades"] = divisions
    if general:
        d["generalBrigade"] = general
    return d


LIST_NAMES = {ITALY: "Pyrrhus in Italy", ROME: "Republican Roman", SICILY: "Sicilian Pyrrhic",
              CARTHAGE: "Carthaginian", LATE: "Late Pyrrhic", ANTIGONID: "Antigonid", GREEKS: "Magna Graecia"}


def art(src, title, artist, date, page, **kw):
    return {k: v for k, v in {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}.items()
            if v is not None}


def wiki(title):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")}


def battle(bid, name, date, wiki_titles, picture, sides, summary, forces, alliances=None):
    titles = [wiki_titles] if isinstance(wiki_titles, str) else wiki_titles
    d = {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": picture} if picture else {}),
         "sides": {k: {"commander": v} for k, v in sides.items()},
         "summary": summary, "sources": [wiki(t) for t in titles], "forces": forces}
    if alliances:
        d["alliances"] = alliances
    return d


E, R, CA, AN, SP, AR = "Epirote", "Roman", "Carthaginian", "Antigonid", "Spartan", "Argive"


# ─── Heraclea, 280 BC ─────────────────────────────────────────────────────────────────────────────────────────

def heraclea():
    epirote = force(
        "heraclea-epirote", ITALY, "Pyrrhus's Army", E,
        "The army Pyrrhus brought over from Epirus, with the Macedonians lent by Ptolemy Keraunos, Thessalian horse, "
        "Rhodian slingers and twenty elephants, and the Tarentines he had drilled into a phalanx. His Italian allies "
        "had not yet come. He led his horse against the Romans as they crossed the Siris; the phalanx and the "
        "legions pushed each other back and forth seven times, until he loosed the elephants on the Roman flank and "
        "sent the Thessalians in after them.",
        "1,750",
        [division(ITALY, "The king's horse", "Pyrrhus", [
            u("pi-heavy-cavalry", "The agema"),
            u("pi-medium-cavalry", "The Epirote horse"),
            u("pi-thessalian-cavalry", "The Thessalian horse"),
            u("pi-tarentine-light-cavalry", "Tarentine horse"),
        ], PYRRHUS),
         division(ITALY, "The phalanx", "Leonnatus the Macedonian", [
             u("pi-macedonian-veterans", "Keraunos's Macedonians"),
             u("pi-epirote-veterans", "The Chaonians"),
             *many(3, "pi-phalangites", "The Epirote phalanx"),
         ]),
         division(ITALY, "The Greeks of Italy", "Milon", [
             *many(2, "pi-tarentines", "The Tarentine phalanx"),
             u("pi-hoplites", "Greek mercenaries", "peloponnesians"),
             u("pi-citizen-hoplites", "Hoplites of Heraclea, Thurii and Metapontum"),
             u("pi-greek-light", "Greek light infantry"),
             u("pi-slingers", "Rhodian slingers"),
             u("pi-archers", "The archers"),
         ]),
         division(ITALY, "The elephants", "Megacles", [
             *many(2, "pi-elephants", "The elephants"),
             u("pi-thessalian-cavalry", "The Thessalian horse of the reserve"),
             u("pi-thessalian-light-cavalry", "Thessalian light horse"),
         ])],
        notes=["Plutarch names Leonnatus, who warned Pyrrhus of the Roman horseman riding for him, and Megacles, "
               "who wore the king's armour and was killed in it; Milon held Tarentum for him. Where each led is ours.",
               "Keep the elephants and the Thessalians of the reserve back until the phalanx and the legions are "
               "locked together, as Pyrrhus did."])
    roman = force(
        "heraclea-roman", ROME, "Laevinus's Army", R,
        "The consul Laevinus's army, sent to Tarentum while the rest of Rome's eight legions watched the Samnites and "
        "Etruscans. It forced the crossing of the Siris at dawn, its horse driving in Pyrrhus's outposts, and held "
        "the phalanx seven times; but its horses had never seen elephants, and when they bolted the legions were "
        "broken from the flank and fell back across the river.",
        "1,750",
        [division(ROME, "The allies on the left", "The prefect of the left", [
            *many(4, "rr-italians", "Allied Italians of the left"),
            u("rr-cavalry", "Roman horse"),
            u("rr-italian-light-cavalry", "Allied light horse"),
        ]),
         division(ROME, "The first legion", "Publius Valerius Laevinus", legion("First legion")),
         division(ROME, "The second legion", "A tribune of the second legion", legion("Second legion")),
         division(ROME, "The allies on the right", "The prefect of the right", [
             *many(4, "rr-italians", "Allied Italians of the right"),
             u("rr-cavalry", "Roman horse", "equites"),
             u("rr-italian-light-cavalry", "Allied light horse"),
         ])],
        general=1,
        notes=["A consul's army was two Roman legions and as many allies, its horse on the wings: so it is here, its "
               "commanders other than Laevinus unnamed."])
    return battle(
        "heraclea", "Heraclea", "280 BC", "Battle of Heraclea",
        art("/art/guerber-pyrrhus-elephants-960.jpg", "Pyrrhus and his Elephants", "unknown artist", "1896",
            C + "Pyrrhus_and_his_Elephants.gif"),
        {E: "Pyrrhus", R: "Publius Valerius Laevinus"},
        "Tarentum, at war with Rome, called in Pyrrhus of Epirus, the most celebrated soldier of his age. He landed in "
        "the spring of 280 BC, and the consul Laevinus marched south to meet him before his Italian allies could "
        "join him. Pyrrhus waited on the far bank of the Siris, between Pandosia and Heraclea; the Romans crossed at "
        "dawn. Seven times the phalanx and the legions drove each other back, and at one point a rumour that Pyrrhus "
        "had fallen nearly broke his army, until he rode bareheaded along the line. Then he sent in his elephants, "
        "beasts no Roman had ever seen. The Roman horse bolted, the Thessalians followed, and the legions fell back "
        "over the river. Rome lost some 7,000 dead, but Pyrrhus lost about 4,000 men he could not replace.",
        [epirote, roman])


# ─── Asculum, 279 BC ──────────────────────────────────────────────────────────────────────────────────────────

def asculum():
    epirote = force(
        "asculum-epirote", ITALY, "Pyrrhus's Army", E,
        "Pyrrhus's army with its Italian allies come in, drawn up as Dionysius gives it: the Epirote and Ambracian "
        "phalanx, the white-shielded Tarentines and the Bruttians and Lucanians on the right; the Thesprotians, "
        "Chaonians and the Greek mercenaries in the centre; the Samnites on the left; the horse on both wings, the "
        "light troops and elephants behind them, and his agema of picked horse kept back to help wherever the line "
        "was hard pressed.",
        "2,500",
        [division(ITALY, "The right", "An Epirote officer", [
            *many(2, "pi-phalangites", "The Epirote and Ambracian phalanx"),
            u("pi-tarentines", "The white-shielded Tarentines"),
            u("pi-lucanians", "The Bruttians"),
            u("pi-lucanians", "The Lucanians"),
            u("pi-slingers", "Slingers"),
        ]),
         division(ITALY, "The centre", "Pyrrhus", [
             u("pi-macedonian-veterans", "The Macedonians"),
             u("pi-epirote-veterans", "The Chaonians"),
             u("pi-phalangites", "The Thesprotians"),
             u("pi-hoplites", "Aetolian and Acarnanian mercenaries"),
             u("pi-greek-light", "Athamanian mercenaries", "aetolians"),
             u("pi-heavy-cavalry", "The agema"),
             u("pi-archers", "Archers"),
         ], PYRRHUS),
         division(ITALY, "The left", "A Samnite general", [
             *many(3, "pi-samnites", "The Samnites", "samnite-pila"),
             u("pi-italians", "The Samnite heavy foot"),
             u("pi-lucanian-skirmishers", "Samnite skirmishers"),
         ]),
         division(ITALY, "The horse of the right", "A Thessalian officer", [
             u("pi-thessalian-cavalry", "The Thessalian horse"),
             u("pi-apulian-cavalry", "Samnite and Bruttian horse"),
             u("pi-tarentine-light-cavalry", "Tarentine horse"),
             u("pi-elephants", "The elephants of the right"),
             u("pi-lucanian-light", "Light troops of the right"),
         ]),
         division(ITALY, "The horse of the left", "An Ambracian officer", [
             u("pi-medium-cavalry", "Ambracian and Macedonian horse"),
             u("pi-apulian-cavalry", "Lucanian horse"),
             u("pi-tarentine-light-cavalry", "Tarentine and mercenary horse"),
             u("pi-elephants", "The elephants of the left"),
             u("pi-greek-light", "Light troops of the left"),
         ])],
        general=1,
        notes=["Dionysius gives the whole line but none of its commanders: Pyrrhus is in the centre with his agema, "
               "and the rest are ours.",
               "The elephants and light troops stand behind the wings, on higher ground, as Dionysius has them."])
    roman = force(
        "asculum-roman", ROME, "The Consuls' Army", R,
        "Both consuls' armies together: four Roman legions, each with an allied legion of Latins, Volsci, Campanians "
        "and other allies mingled into its line, the horse on the wings, and 300 wagons fitted with spikes, fire and "
        "grapnels to meet the elephants. On the first day it held the broken ground by the river; on the second, "
        "drawn onto the level, it was broken by the elephants, while the Daunians from Arpi fell on Pyrrhus's camp "
        "and burned it.",
        "2,500",
        [division(ROME, "The first legion", "Publius Decius Mus", [
            *legion("First legion"),
            *many(2, "rr-italians", "Its allied legion"),
            u("rr-cavalry", "Roman horse of the right", "equites"),
            u("rr-cavalry", "Allied horse of the right"),
        ], GENERAL),
         division(ROME, "The third legion", "A tribune of the third legion", [
             *legion("Third legion"),
             *many(2, "rr-italians", "Its allied legion"),
         ]),
         division(ROME, "The fourth legion", "A tribune of the fourth legion", [
             *legion("Fourth legion"),
             u("rr-campanians", "Campanians of its allied legion"),
             u("rr-italians", "Its allied legion"),
         ]),
         division(ROME, "The second legion", "Publius Sulpicius Saverrio", [
             *legion("Second legion"),
             *many(2, "rr-italians", "Its allied legion"),
             u("rr-cavalry", "Roman horse of the left"),
             u("rr-cavalry", "Allied horse of the left"),
         ]),
         division(ROME, "The Daunians from Arpi", "A Daunian chief", [
             *many(2, "rr-italians", "Daunian foot"),
             *many(2, "rr-italian-light-cavalry", "Daunian horse"),
         ])],
        notes=["Dionysius has the first and third legions on the right, facing the Epirote phalanx and the "
               "Tarentines, the fourth in the centre and the second on the left. Which consul led where is ours.",
               "The anti-elephant wagons have no place in the list; let the velites with them count as so many "
               "skirmishers. The Daunians came on Pyrrhus's camp by chance, along the road to his rear: bring them "
               "on there, behind the Epirote line, later in the day."],
        missing=[("The anti-elephant wagons", "300 wagons with spikes, braziers and grapnels, which the list has "
                                              "no unit for")])
    return battle(
        "asculum", "Asculum", "279 BC", "Battle of Asculum",
        art("/art/leutemann-battle-of-asculum-960.jpg", "The Battle of Asculum", "Heinrich Leutemann", "c. 1880",
            C + "Heinrich_Leutemann_-_The_Battle_of_Asculum_279_BC_(engraving).jpg"),
        {E: "Pyrrhus", R: "Publius Decius Mus"},
        "Rome refused Pyrrhus's terms, and the next summer he marched into Apulia, where both consuls met him near "
        "Asculum with some 40,000 men on each side, or 70,000 foot and 8,000 horse if Dionysius is right. The Romans "
        "brought wagons armed against the elephants. On the first day they fought by a river in wooded, broken "
        "country where the phalanx could not keep its order; on the second Pyrrhus seized the rough ground first and "
        "fought them on the level. The legions hacked at the pikes until the elephants broke through, while the "
        "Daunians of Arpi stumbled on his camp and burned it. Pyrrhus held the field, wounded, with 3,505 dead by "
        "his own count. Another such victory, Plutarch has him say, and we are ruined.",
        [epirote, roman])


# ─── Lilybaeum, 277–276 BC ────────────────────────────────────────────────────────────────────────────────────

def lilybaeum():
    epirote = force(
        "lilybaeum-epirote", SICILY, "Pyrrhus's Army in Sicily", E,
        "The army that had swept the Carthaginians from Sicily, its Epirote core joined by the Syracusans and the "
        "other Sicilian Greeks and by the mercenaries they paid for, with engines brought up against the walls. For "
        "two months it assaulted Lilybaeum, and could not take a city fed and reinforced from the sea.",
        "1,500",
        [division(SICILY, "The Epirotes", "Pyrrhus", [
            u("sp-macedonian-veterans", "The Macedonians"),
            u("sp-epirote-veterans", "The Chaonians"),
            *many(2, "sp-phalangites", "The Epirote phalanx"),
            u("sp-elephants", "The elephants"),
            u("sp-archers", "Archers"),
        ], PYRRHUS),
         division(SICILY, "The Syracusans", "Sosistratus", [
             *many(2, "sp-syracusans", "Syracusan hoplites"),
             u("sp-citizen-hoplites", "Hoplites of Acragas and the other cities"),
             u("sp-italian-light", "Sicilian light infantry"),
             u("sp-slingers", "Slingers"),
         ]),
         division(SICILY, "The mercenaries", "Thoenon", [
             *many(2, "sp-hoplites", "Greek mercenaries", "peloponnesians"),
             u("sp-italians", "Mamertine and Campanian mercenaries"),
             u("sp-italian-light", "Samnite mercenaries", "samnites"),
             u("sp-italian-light", "Italian light infantry"),
         ]),
         division(SICILY, "The siege train", "An engineer", [
             u("sp-onagers", "The stone-throwers"),
             u("sp-gastraphetes", "The belly-bows"),
             *many(2, "sp-italian-light", "Workmen and their guard"),
         ])],
        notes=["Sosistratus and Thoenon, who had held Syracuse against the Carthaginians, brought the city over to "
               "Pyrrhus; here they lead the Sicilian Greeks and the mercenaries. Pyrrhus had Thoenon put to death "
               "the next year.",
               "A siege: the Carthaginians stand behind Lilybaeum's walls, and the Greeks must take them."])
    carthaginian = force(
        "lilybaeum-carthaginian", CARTHAGE, "The Garrison of Lilybaeum", CA,
        "Carthage's last hold in Sicily, its citizens and the Libyans of its garrison reinforced from Africa by sea, "
        "with corn, a large force of mercenaries, and engines and missiles enough to make the walls too costly to "
        "storm.",
        "1,500",
        [division(CARTHAGE, "The garrison", "The commander of Lilybaeum", [
            *many(2, "ca-citizens", "Carthaginian citizens"),
            *many(2, "ca-libyans", "Libyan spearmen"),
            u("ca-slingers", "Balearic slingers"),
        ], STRATEGOS),
         division(CARTHAGE, "The relief from Africa", "A Carthaginian officer", [
             *many(2, "ca-libyans", "Libyans from Africa"),
             u("ca-hoplites", "Greek mercenaries"),
             u("ca-scutarii", "Spanish mercenaries"),
             u("ca-archers", "Sardinian skirmishers"),
         ]),
         division(CARTHAGE, "The mercenaries", "A mercenary captain", [
             *many(2, "ca-islanders", "Corsicans and Sardinians"),
             u("ca-ligurians", "Ligurians"),
             u("ca-celtiberians", "Celtiberians"),
             u("ca-skirmishers", "Skirmishers"),
         ])],
        notes=["No source names the city's commander. Diodorus says the Carthaginians brought over many soldiers and "
               "engines of war by sea; the list has no artillery, so the walls themselves must stand for them."],
        missing=[("The engines on the walls", "the stone-throwers and bolt-shooters brought from Carthage, which "
                                               "the list has no unit for")])
    return battle(
        "lilybaeum", "Siege of Lilybaeum", "277–276 BC", "Siege of Lilybaeum (c. 277 BC)", None,
        {E: "Pyrrhus", CA: "unknown"},
        "From Tarentum Pyrrhus crossed to Sicily, called in by the Greek cities against Carthage. He relieved "
        "Syracuse, was proclaimed king of Sicily, and in a single campaign took the Carthaginian towns one after "
        "another, even Eryx, their strongest fortress. Only Lilybaeum, on the island's western cape, held out, fed "
        "and reinforced from the sea. Carthage offered him all of Sicily but that city, money and ships; the Sicilian "
        "Greeks would have none of it, and Pyrrhus laid siege. For two months his assaults failed against its walls "
        "and engines, and he gave it up, planning instead to build a fleet and carry the war to Africa. The levies "
        "of men and money that called for turned the Sicilians against him, and in 276 BC he went back to Italy.",
        [epirote, carthaginian])


# ─── Beneventum, 275 BC ───────────────────────────────────────────────────────────────────────────────────────

def beneventum():
    epirote = force(
        "beneventum-epirote", ITALY, "Pyrrhus's Army", E,
        "The half of his army Pyrrhus led against Curius, the rest sent to hold off the other consul in Lucania. Few "
        "Samnites came in; his Epirotes and Tarentines marched all night by goat-paths through the woods to fall on "
        "the Roman camp, lost their way and their torches, and came down from the heights at dawn in full view, "
        "worn out.",
        "1,500",
        [division(ITALY, "The king's division", "Pyrrhus", [
            u("pi-heavy-cavalry", "The agema"),
            u("pi-medium-cavalry", "The Epirote horse"),
            u("pi-epirote-veterans", "The Chaonians"),
            *many(2, "pi-phalangites", "The Epirote phalanx"),
            u("pi-archers", "Archers"),
        ], PYRRHUS),
         division(ITALY, "The phalanx", "Milon", [
             u("pi-phalangites", "The Epirote phalanx"),
             *many(2, "pi-tarentines", "The Tarentine phalanx"),
             u("pi-hoplites", "Greek mercenaries"),
             u("pi-slingers", "Slingers"),
         ]),
         division(ITALY, "The vanguard", "Helenus, the king's son", [
             u("pi-elephants", "The elephants"),
             u("pi-greek-light", "Greek light infantry"),
             u("pi-lucanian-light", "Lucanian and Bruttian light infantry"),
             u("pi-samnites", "The few Samnites"),
             u("pi-tarentine-light-cavalry", "Tarentine horse"),
         ])],
        notes=["The night march has tired the whole army: give its units a lower Stamina, or let the Romans move "
               "first, as you please.",
               "Helenus, who stayed to hold Tarentum after the battle, leads the vanguard here; Milon, its other "
               "commander, the phalanx."])
    roman = force(
        "beneventum-roman", ROME, "Curius's Army", R,
        "The consul Manius Curius Dentatus's army, encamped near Maleventum and waiting for his colleague. It came "
        "out and fell on Pyrrhus's tired vanguard, took some of his elephants, and followed him down onto the level; "
        "when the elephants drove it back to its camp, the guards on the rampart came down and turned them with "
        "javelins back through Pyrrhus's ranks.",
        "1,500",
        [division(ROME, "The first legion", "Manius Curius Dentatus", legion("First legion"), GENERAL),
         division(ROME, "The second legion", "A tribune of the second legion", legion("Second legion")),
         division(ROME, "The allies", "The prefect of the allies", [
             *many(3, "rr-italians", "The allies"),
             u("rr-levy-light", "The camp guard"),
             u("rr-cavalry", "Roman horse"),
             u("rr-italian-light-cavalry", "Allied light horse"),
         ])],
        general=0,
        notes=["The camp guard stand on the rampart until the elephants come near it, as Plutarch tells."])
    return battle(
        "beneventum", "Beneventum", "275 BC", "Battle of Beneventum (275 BC)", None,
        {R: "Manius Curius Dentatus", E: "Pyrrhus"},
        "In three years away in Sicily Pyrrhus's Italian allies had been beaten again and again, and when he came back "
        "few of the Samnites would join him. He split his army, sending half to hold off the consul Lentulus in "
        "Lucania, and with the rest marched by night against Manius Curius, encamped near Maleventum, hoping to fall "
        "on him before the consuls could join. The march went astray through woods and crags; at dawn his tired men "
        "came down the heights in full view. Curius fell on the vanguard and took some elephants, then fought on the "
        "plain; driven back to his camp by the elephants, his men turned them with javelins, and a wounded calf "
        "set the herd stampeding through Pyrrhus's ranks. Pyrrhus fell back to Tarentum and sailed for Epirus.",
        [roman, epirote])


# ─── The Aous, 274 BC ─────────────────────────────────────────────────────────────────────────────────────────

def aous():
    epirote = force(
        "aous-epirote", LATE, "Pyrrhus's Army", E,
        "The 8,000 foot and 500 horse Pyrrhus brought home from Italy, with the Gallic mercenaries he hired for a raid "
        "into Macedon and the Macedonian soldiers who had already come over to him. In the narrows of the Aous it "
        "fell on Antigonus's rearguard, overcame his Gauls and took his elephants, then offered the Macedonian "
        "phalanx terms.",
        "1,000",
        [division(LATE, "The king's division", "Pyrrhus", [
            u("lp-heavy-cavalry", "The agema"),
            *many(2, "lp-phalangites", "The Epirote phalanx", "veterans"),
            u("lp-hoplites", "Greek mercenaries"),
            u("lp-archers", "Archers"),
        ], PYRRHUS),
         division(LATE, "The Gauls", "A Gallic chief", [
             *many(3, "lp-galatians", "Gallic mercenaries"),
             u("lp-thureophoroi", "Aetolian mercenaries"),
         ]),
         division(LATE, "The rest of the foot", "Ptolemy, the king's son", [
             u("lp-phalangites", "Macedonians come over to Pyrrhus"),
             u("lp-thureophoroi", "Acarnanian mercenaries"),
             u("lp-peltasts", "Epirote light infantry"),
             u("lp-illyrians", "Illyrians"),
             u("lp-elephants", "The elephants"),
         ])],
        notes=["The phalanx is the veterans of Italy, with the Veterans upgrade."])
    antigonid = force(
        "aous-antigonid", ANTIGONID, "Antigonus's Army", AN,
        "The army of Antigonus Gonatas, king of Macedon for three years, marching to meet the invader. Caught strung "
        "out in a narrow gorge, its rearguard was destroyed and the Gauls guarding its elephants fought to the last; "
        "the phalanx, seeing the elephants taken, went over to Pyrrhus, and Antigonus escaped only by hiding who he "
        "was.",
        "1,000",
        [division(ANTIGONID, "The rearguard", "A Macedonian officer", [
            u("an-thureophoroi", "Thracian thureophoroi"),
            u("an-peltasts", "Peltasts"),
            u("an-thracians", "Thracians with the rhomphaia"),
            u("an-illyrians", "Illyrians"),
            u("an-light-cavalry", "Thracian horse"),
            u("an-skirmishers", "Skirmishers"),
        ]),
         division(ANTIGONID, "The Gauls and the elephants", "A Gallic chief", [
             *many(4, "an-galatians", "The Gallic guard of the elephants"),
             u("an-elephants", "The elephants"),
         ]),
         division(ANTIGONID, "The phalanx", "Antigonus Gonatas", [
             u("an-phalangites", "The peltastoi", "peltastoi"),
             *many(2, "an-phalangites", "The Macedonian phalanx"),
             u("an-hoplites", "Greek hoplites"),
             u("an-heavy-cavalry", "The Companions"),
         ], GENERAL)],
        general=2,
        notes=["Plutarch tells that the Gauls guarding the elephants fought to the last; let them, and the elephants, "
               "be taken when their division breaks, and the phalanx test its morale as soon as they are."])
    return battle(
        "aous", "Aous", "274 BC", "Battle of the Aous (274 BC)", None,
        {E: "Pyrrhus", AN: "Antigonus II Gonatas"},
        "Pyrrhus came home from Italy with little money and some 8,000 foot and 500 horse, and, with Gallic "
        "mercenaries, invaded Macedon, where Antigonus Gonatas had made himself king while he was away. What began as "
        "a raid grew as Macedonian towns opened their gates and 2,000 of Antigonus's soldiers came over. Antigonus "
        "marched against him and was caught in a narrow gorge by the Aous. Pyrrhus destroyed his rearguard, and after "
        "a hard fight the Gauls guarding his elephants surrendered them; the Macedonian phalanx then went over to "
        "Pyrrhus. Antigonus fled to the coast, and Pyrrhus was king of Macedon again, until his Gauls plundered the "
        "royal tombs at Aegae.",
        [epirote, antigonid])


# ─── Sparta, 272 BC ───────────────────────────────────────────────────────────────────────────────────────────

def late_army(fid, summary, notes, missing=()):
    return force(
        fid, LATE, "Pyrrhus's Army", E, summary, "1,700",
        [division(LATE, "The king's division", "Pyrrhus", [
            u("lp-heavy-cavalry", "The king's companions"),
            *many(2, "lp-phalangites", "The Epirote phalanx"),
            u("lp-hoplites", "Greek mercenaries"),
        ], PYRRHUS),
         division(LATE, "The Gauls and the Chaonians", "Ptolemy, the king's son", [
             *many(3, "lp-galatians", "The Gauls"),
             u("lp-phalangites", "The picked Chaonians", "veterans"),
         ]),
         division(LATE, "The Molossians", "A Molossian officer", [
             u("lp-medium-cavalry", "The Molossian horse"),
             u("lp-thureophoroi", "Aetolian thureophoroi"),
             u("lp-peltasts", "Peltasts"),
             u("lp-illyrians", "Illyrians"),
         ]),
         division(LATE, "The elephants", "Helenus, the king's son", [
             *many(2, "lp-elephants", "The elephants"),
             *many(2, "lp-galatians", "Gauls with the elephants"),
         ])],
        notes=notes, missing=missing)


def sparta():
    epirote = late_army(
        "sparta-epirote",
        "The army Pyrrhus raised from his Epirote garrisons, his Gallic mercenaries and the men he had brought back "
        "from Italy: 25,000 foot, 2,000 horse and 24 elephants, invited into the Peloponnese by the Spartan exile "
        "Cleonymus. It camped before Sparta for the night rather than turn the Gauls loose in the dark, and woke to "
        "find a trench across its path.",
        ["Ptolemy led the Gauls and Chaonians round the end of the trench on the first day; Pyrrhus himself rode "
         "over it with his companions on the second, and was thrown when his horse was speared. Helenus, his younger "
         "son, has the elephants, which the trench and the buried wagons kept out of the fight."])
    spartan = force(
        "sparta-spartan", GREEKS, "The Defenders of Sparta", SP,
        "The few left in Sparta with the king away in Crete: young men, perioikoi and helots under the crown prince "
        "Acrotatus, with women and old men digging the trench and carrying missiles to them. On the second day "
        "Antigonus's mercenaries came from Corinth under Ameinias the Phocian, and then King Areus with 2,000 men "
        "back from Crete.",
        "500",
        [division(GREEKS, "The trench", "Acrotatus", [
            *many(2, "mg-citizen-hoplites", "Spartan youths"),
            u("mg-levied-citizens", "The perioikoi"),
            u("mg-light-infantry", "Helots"),
            u("mg-skirmishers", "Old men and women with missiles"),
        ]),
         division(GREEKS, "Antigonus's mercenaries", "Ameinias the Phocian", [
             *many(2, "mg-hoplites", "Mercenary hoplites"),
             u("mg-light-infantry", "Mercenary light infantry"),
             u("mg-medium-cavalry", "Mercenary horse"),
         ]),
         division(GREEKS, "The army from Crete", "Areus I", [
             u("mg-tyrant-guard", "The Spartiates"),
             *many(2, "mg-citizen-hoplites", "Spartan hoplites"),
             u("mg-light-infantry-small", "Light infantry"),
             u("mg-archers", "Cretan archers"),
         ])],
        general=2, flag="/flags/sparta-lambda.svg",
        notes=["The book has no list for Sparta: it is built on Magna Graecia's, the nearest, for the Greek cities "
               "of Italy, which fought in the same way. The Spartiates are its Tyrant Guard.",
               "The defenders were few, so their units stand for fewer men than Pyrrhus's. Only Acrotatus's division "
               "is there at the start, behind its trench with wagons sunk at either end; Ameinias's and Areus's come "
               "on later, Areus's last."],
        missing=[("The trench", "800 feet long, six deep and nine wide, with wagons buried at either end against "
                                "the elephants: lay it out across the table")])
    return battle(
        "sparta", "Sparta", "272 BC", "Siege of Sparta",
        art("/art/topino-lebrun-siege-of-sparta-960.jpg", "The Siege of Sparta by Pyrrhus", "François Topino-Lebrun",
            "1799–1800", C + "The-Siege-Of-Sparta-By-Pyrrhus-319-272-Bc-1799-1800.jpg"),
        {E: "Pyrrhus", SP: "Areus I"},
        "Master of most of Macedon, Pyrrhus turned south when the Spartan exile Cleonymus asked him to put him on the "
        "throne. Sparta's king Areus was away in Crete with most of its army, and Pyrrhus, arriving in the evening, "
        "put off his attack to the morning. In the night the Spartans, women and old men among them, dug a trench "
        "across his path with wagons sunk at either end. On the first day Pyrrhus's son Ptolemy led the Gauls round "
        "the wagons, but Acrotatus took them in the rear and drove them back into the trench; on the second Pyrrhus "
        "himself got over it and into the city, until his horse was speared under him. Then Antigonus's mercenaries "
        "and Areus came in, and Pyrrhus gave up the siege. Ptolemy was killed in the retreat.",
        [epirote, spartan])


# ─── Argos, 272 BC ────────────────────────────────────────────────────────────────────────────────────────────

def argos():
    epirote = late_army(
        "argos-epirote",
        "The same army, a little worn, led into Argos at night through a gate opened by Pyrrhus's friend Aristeas. The "
        "Gauls got into the market place, but the elephants had to have their towers taken off to pass the gate, "
        "and by dawn the city was full of enemies. Pyrrhus sent for Helenus to break down the wall for a way out; "
        "the messenger got it wrong, and Helenus marched in with the rest of the elephants as Pyrrhus was marching "
        "out.",
        ["The Gauls and Pyrrhus start in the market place, the elephants at the gate; Helenus's division comes in "
         "through the gate later, into the backs of its own men, as it did.",
         "Pyrrhus dies if his division breaks, or if he fights in a melee and is hit: one Argive woman's tile was "
         "enough."])
    antigonid = force(
        "argos-antigonid", ANTIGONID, "Antigonus's Army", AN,
        "Antigonus Gonatas's army, camped on the hills north of Argos, which had promised to keep out of the city. "
        "Called in by the Argives in the night, it sent a force into the streets, and its soldiers fell on Pyrrhus's "
        "men as they tried to get out at dawn; one of them, Zopyrus, cut off the head of the stunned king.",
        "1,700",
        [division(ANTIGONID, "The relief", "Halcyoneus, the king's son", [
            u("an-phalangites", "The peltastoi", "peltastoi"),
            u("an-thureophoroi", "Thureophoroi"),
            u("an-galatians", "Gallic mercenaries"),
            u("an-peltasts", "Peltasts"),
        ]),
         division(ANTIGONID, "The king's army", "Antigonus Gonatas", [
             *many(2, "an-phalangites", "The Macedonian phalanx"),
             u("an-hoplites", "Greek hoplites"),
             u("an-heavy-cavalry", "The Companions"),
         ], GENERAL)],
        general=1,
        notes=["Halcyoneus brought Pyrrhus's head to his father; he leads the men sent into the city. Antigonus's own "
               "division comes on last."])
    argive = force(
        "argos-argive", GREEKS, "The Argives and Spartans", AR,
        "Argos's citizens, roused in the night when Pyrrhus's men were found in the market place, who seized the "
        "strong points of the city and sent for help; with them Areus's 1,000 Spartans and Cretans, admitted by "
        "Aristippus's faction, who had harried Pyrrhus all the way from Laconia.",
        "1,000",
        [division(GREEKS, "The Argives", "Aristippus", [
            *many(2, "mg-citizen-hoplites", "Argive hoplites"),
            u("mg-levied-citizens", "The citizens of Argos"),
            u("mg-light-infantry", "Argive light infantry"),
            u("mg-skirmishers", "Townsfolk on the rooftops"),
        ]),
         division(GREEKS, "Areus's Spartans", "Areus I", [
             u("mg-tyrant-guard", "The Spartiates"),
             u("mg-citizen-hoplites", "Spartan hoplites"),
             u("mg-light-infantry-small", "Light infantry"),
             u("mg-light-infantry-small", "Cretan light infantry"),
             u("mg-archers", "Cretan archers"),
         ])],
        flag="/flags/argos-alpha.svg",
        notes=["The book has no list for Argos or Sparta: both are built on Magna Graecia's, for the Greek cities of "
               "Italy, which fought in the same way. The Spartiates are its Tyrant Guard; the flag is the Argive "
               "alpha from the city's coins."])
    return battle(
        "argos", "Argos", "272 BC", "Battle of Argos",
        art("/art/death-of-pyrrhus-abbott-960.jpg", "Death of Pyrrhus", "unknown artist", "1901",
            C + "Death_of_Pyrrhus.jpg"),
        {E: "Pyrrhus", AN: "Antigonus II Gonatas", AR: "Aristippus"},
        "Harried out of Laconia by the Spartans, Pyrrhus was called to Argos by Aristeas, an enemy of the city's "
        "pro-Macedonian leader Aristippus, and found Antigonus already camped outside. Both kings promised the "
        "Argives to stay out. That night Aristeas opened a gate and Pyrrhus marched in; his Gauls took the market "
        "place, but his elephants stuck in the gateway, and the Argives raised the alarm and called in Antigonus and "
        "Areus. At dawn Pyrrhus tried to get out, but his son Helenus, misunderstanding an order, marched in through "
        "the same gate. In the crush, as Pyrrhus turned on an Argive who had wounded him, the man's mother threw a "
        "roof tile from her house that knocked him from his horse, and a Macedonian soldier cut off his head.",
        [epirote, antigonid, argive],
        alliances=[[AN, AR]])


BATTLES = [heraclea, asculum, lilybaeum, beneventum, aous, sparta, argos]

if __name__ == "__main__":
    for make in BATTLES:
        b = make()
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
        print("wrote", b["id"])
