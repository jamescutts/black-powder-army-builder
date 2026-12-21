"""
Writes the British Civil Wars' battles (src/data/battles/<id>.json): pages with their commanders, accounts and
pictures, and the armies that fought them on the lists in Pike & Shotte's To Kill a King, each army on the list for
its own army and year (the Earl of Essex's, the Early Royalist, the New Model Army's...).

Each battalia is one of the army's wings or lines as Wikipedia's account and order of battle give them, under the man
who led it there. A foot regiment or brigade is a pike block with its two sleeves of musketeers, a regiment of horse
or a few hundred troopers a unit of horse, at the scale each force's notes give. Dates, commanders, strengths and
results are from each battle's Wikipedia article (strengths.ts and results.ts); summaries are our own words. Battles
without forces yet are in planned.ts.

    python3 scripts/forces/british_civil_wars.py
"""

import json
from pathlib import Path

import regimental_flags

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "british-civil-wars"
C = "https://commons.wikimedia.org/wiki/File:"

PARLIAMENT = "/flags/parliament.svg"
ROYAL = "/flags/royal-standard-england-1603.svg"
COVENANT = "/flags/covenanter.svg"
ROYAL_SCOTS = "/flags/royal-banner-scotland.svg"
CONFEDERATE = "/flags/confederate-ireland.svg"
COMMONWEALTH = "/flags/commonwealth-1649.svg"

INF = "Infantry/Artillery Commander, Command Rating 8"
CAV = "Cavalry Commander, Command Rating 8"
ROLLED = "Random Command Rating: 7 on a 1, 8 on 2-5, 9 on a 6"


def u(unit, name=None, *options):
    d = {"unit": unit}
    if name:
        d["name"] = name
    if options:
        d["options"] = list(options)
    return d


def regiment(pike, musket, name, pike_opts=(), musket_opts=(), sleeves=2):
    """A foot regiment or brigade: its pikes, and a sleeve of musketeers on either side"""
    return [u(pike, f"{name}, pikes", *pike_opts),
            *[u(musket, f"{name}, musketeers" + (f" ({i + 1})" if sleeves > 1 else ""), *musket_opts)
              for i in range(sleeves)]]


def battalia(prefix, name, commander, variant, units):
    return {"type": f"{prefix}-battalia", "name": name, "commander": {"variant": variant, "name": commander},
            "units": units}


def force(fid, nation, name, side, summary, scale, general, battalias, period=None, flag=None, notes=(),
          missing=()):
    """`general` is (unit, variant, name) of the overall commander"""
    d = {"id": fid, "nationId": nation, "name": name, "side": side}
    if period:
        d["period"] = period
    if flag:
        d["flag"] = flag
    d["summary"] = summary
    d["notes"] = [
        "Each battalia is a wing or line of the army as Wikipedia gives them, under the man who led it there. " + scale,
        "Battalia commanders the book names have its ratings; the rest are its Infantry or Cavalry Commanders.",
        *notes]
    if missing:
        d["missing"] = [{"name": n, "reason": r} for n, r in missing]
    d["command"] = [{"unit": general[0], "variant": general[1], "name": general[2]}]
    d["brigades"] = battalias
    return d


def art(src, title, artist, date, page, **kw):
    return {k: v for k, v in {"src": src, "title": title, "artist": artist, "date": date, "page": page, **kw}.items()
            if v is not None}


def wiki(title):
    return {"label": f"{title} (Wikipedia)", "url": "https://en.wikipedia.org/wiki/" + title.replace(" ", "_")}


def battle(bid, name, date, wiki_titles, picture, sides, summary, forces):
    return {"id": bid, "name": name, "date": date, "campaign": CAMPAIGN, **({"art": picture} if picture else {}),
            "sides": {k: {"commander": v} for k, v in sides.items()},
            "summary": summary, "sources": [wiki(t) for t in wiki_titles], "forces": forces}


R, P, A = "Royalist", "Parliamentarian", "Allied"


# ─── Edgehill, 23 October 1642 ────────────────────────────────────────────────────────────────────────────────

def edgehill():
    k = "tker"
    royalist = force(
        "edgehill-royalist", "early-royalist", "The King's Army", R,
        "The army Charles raised by commission of array in the summer of 1642, marching on London from Shrewsbury. "
        "Its horse, gentlemen and their servants under Rupert, was the better; its foot, many of them armed with "
        "little but clubs, stood in five brigades in the Swedish fashion. Both wings of horse swept the enemy away "
        "and rode on after them, leaving the foot to fight it out alone in the centre, where the Earl of Lindsey "
        "fell and the royal standard was lost and won back.",
        "A brigade of foot (about 2,000 men) is a pike block with its two sleeves of musketeers, a regiment of horse "
        "a unit of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "The right wing of horse", "Prince Rupert", "Prince Rupert (Command Rating 9)", [
            u(f"{k}-lifeguard", "The King's Lifeguard of Horse"),
            u(f"{k}-cavalry", "The Prince of Wales's Regiment"),
            u(f"{k}-cavalry", "Prince Rupert's Regiment"),
            u(f"{k}-cavalry", "Prince Maurice's Regiment"),
            u(f"{k}-cavalry", "Sir John Byron's Regiment"),
            u(f"{k}-dragoons", "Usher's Dragoons"),
        ]),
         battalia(k, "The foot, front line", "Sir Jacob Astley", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Charles Gerard's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Richard Feilding's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Henry Wentworth's brigade"),
             u(f"{k}-light-gun", "The field pieces"),
         ]),
         battalia(k, "The foot, second line", "Sir Nicholas Byron", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "John Belasyse's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Nicholas Byron's brigade, with the Lifeguard of Foot",
                       pike_opts=("kings-guard-pike",)),
             u(f"{k}-commanded", "Colonel Legge's Firelocks", "firelocks-commanded"),
             u(f"{k}-heavy-gun", "The heavy guns"),
         ]),
         battalia(k, "The left wing of horse", "Lord Wilmot", CAV, [
             u(f"{k}-cavalry", "Lord Wilmot's Regiment"),
             u(f"{k}-cavalry", "Lord Grandison's Regiment"),
             u(f"{k}-cavalry", "The Earl of Carnarvon's Regiment"),
             u(f"{k}-cavalry", "Lord Digby's Regiment"),
             u(f"{k}-cavalry", "Sir Thomas Aston's Regiment"),
             u(f"{k}-dragoons", "Edward Grey's Dragoons"),
             u(f"{k}-dragoons", "The King's Lifeguard of Dragoons"),
         ])],
        flag=ROYAL,
        notes=["The order of battle is from a draft on Wikipedia drawn from Peter Young's: Sir Nicholas Byron's "
               "brigade held the King's Regiment of Foot and the Lord General's, the Earl of Lindsey's, whose "
               "pikes are the King's Guard here.",
               "Lindsey resigned the command of the foot that morning when Ruthven's Swedish order was preferred to "
               "his, and fought at the head of his regiment; Astley led the foot in the battle.",
               "Arthur Aston commanded the dragoons on the left, under Wilmot."])
    k = "tkes"
    parliament = force(
        "edgehill-parliamentarian", "essex", "The Earl of Essex's Army", P,
        "Parliament's army, raised in London and the south that summer, with better-armed foot than the king's and "
        "horse still drilled to fire from the saddle. Its wings broke at the first charge, one troop changing sides "
        "as it began; but Balfour's and Stapleton's regiments, held back behind the foot, charged into the Royalist "
        "brigades, overran their guns and all but took the king's standard for good.",
        "A brigade of foot (about 2,000 men) is a pike block with its two sleeves of musketeers, a regiment of horse "
        "or a few hundred troopers a unit of horse.",
        (f"{k}-overall", "The Earl of Essex (Command Rating 8)", "Earl of Essex"),
        [battalia(k, "The left wing", "Sir James Ramsay", CAV, [
            u(f"{k}-horse", "Ramsay's troops of horse (1)"),
            u(f"{k}-horse", "Ramsay's troops of horse (2)"),
            u(f"{k}-commanded", "The musketeers behind the hedge", "large-commanded"),
            u(f"{k}-light-gun", "The guns on the left"),
        ]),
         battalia(k, "Meldrum's and Ballard's brigades", "Sir John Meldrum", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Sir John Meldrum's brigade (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir John Meldrum's brigade (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Thomas Ballard's brigade"),
             u(f"{k}-medium-gun", "The guns in the centre"),
         ]),
         battalia(k, "Charles Essex's brigade", "Colonel Charles Essex", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Charles Essex's brigade (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Charles Essex's brigade (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "William Fairfax's Regiment"),
             u(f"{k}-light-gun", "Field pieces"),
         ]),
         battalia(k, "The horse behind the foot", "Sir William Balfour", CAV, [
             u(f"{k}-lifeguard", "The Earl of Essex's Lifeguard"),
             u(f"{k}-horse", "Sir William Balfour's Regiment"),
             u(f"{k}-horse", "Sir Philip Stapleton's Regiment"),
         ]),
         battalia(k, "The right wing", "Lord Feilding", CAV, [
             u(f"{k}-horse", "Lord Feilding's horse"),
             u(f"{k}-dragoons", "The dragoons on the right (1)"),
             u(f"{k}-dragoons", "The dragoons on the right (2)"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Wikipedia names Essex's brigades but not their regiments; Meldrum's and Charles Essex's brigades, "
               "in the front line, are two pike blocks each, Ballard's, behind Meldrum's, one.",
               "Stapleton commanded the Earl's Lifeguard, which fought with his and Balfour's regiments."],
        missing=[("Cromwell's troop", "Cromwell's troop, in Balfour's regiment, possibly arrived only late in "
                                      "the battle")])
    return battle(
        "edgehill", "Edgehill", "23 October 1642", ["Battle of Edgehill"],
        art("/art/landseer-eve-of-edgehill-960.jpg", "The Eve of the Battle of Edge Hill, 1642", "Charles Landseer",
            "1845", C + "Charles_Landseer_-_The_Eve_of_the_Battle_of_Edge_Hill,_1642_-_Google_Art_Project.jpg"),
        {R: "Charles I", P: "Earl of Essex"},
        "Marching from Shrewsbury on London, the king's army found the Earl of Essex's close behind it, and drew up "
        "on the Edgehill escarpment on a Sunday morning. Essex would not attack uphill, so in the afternoon the "
        "Royalists came down. Rupert's horse on the right charged, Ramsay's troopers fired once and fled, and "
        "Wilmot's did the same on the left; both Royalist wings galloped on to Kineton and the baggage. In the "
        "centre Balfour's and Stapleton's horse, which no one had beaten, charged into the Royalist foot with "
        "Essex's infantry behind them. The Earl of Lindsey was mortally wounded, Sir Edmund Verney killed holding "
        "the standard, and the king nearly taken before Rupert's men drifted back. Darkness ended a drawn battle; "
        "Essex fell back to Warwick, leaving the road to London open, and the war that both had hoped one battle "
        "would settle went on.",
        [royalist, parliament])


# ─── Marston Moor, 2 July 1644 ────────────────────────────────────────────────────────────────────────────────

def marston_moor():
    k = "tkwm"
    rupert = force(
        "marston-moor-rupert", "welsh-marches", "Prince Rupert's Army", R,
        "The army Rupert brought over the Pennines to relieve York: his own regiments of horse and foot, Byron's "
        "small army from Cheshire and North Wales, regiments back from Ireland and new Lancashire levies. Caught "
        "at supper when the allies attacked at seven in the evening, its right wing of horse was broken by "
        "Cromwell's, and its foot, after driving back the allied centre, were taken in the rear.",
        "A regiment or brigade of foot (about 1,500 men) is a pike block with its two sleeves of musketeers, and "
        "about 500 horse a unit of horse.",
        ("tkwm-overall", "Prince Rupert (Command Rating 9)", "Prince Rupert"),
        [battalia(k, "The right wing, first line", "Lord Byron", "Lord Byron (Command Rating 8)", [
            u(f"{k}-cavalry", "Lord Byron's and Colonel Trevor's Regiments"),
            u(f"{k}-cavalry", "Sir John Urry's and Sir William Vaughan's Regiments"),
            u(f"{k}-commanded", "The musketeers between the horse"),
            u(f"{k}-dragoons", "Colonel Washington's Dragoons"),
        ]),
         battalia(k, "The right wing, second line", "Lord Molyneux", CAV, [
             u(f"{k}-cavalry", "Prince Rupert's Regiment of Horse"),
             u(f"{k}-cavalry", "Lord Molyneux's and Sir Thomas Tyldesley's Regiments"),
             u(f"{k}-cavalry", "Thomas Leveson's Regiment"),
         ]),
         battalia(k, "Napier's brigade, at the ditch", "Lieutenant Colonel Robert Napier", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Prince Rupert's and Lord Byron's Regiments",
                       pike_opts=("ruperts-own-pike",)),
             u(f"{k}-commanded", "The forlorn hope along the ditch"),
             u(f"{k}-light-gun", "The guns at the ditch"),
         ]),
         battalia(k, "The foot of Rupert's army", "Henry Tillier", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Warren's, Erneley's and Gibson's Regiments, from Ireland"),
             *regiment(f"{k}-pike", f"{k}-musket", "Tillier's, Broughton's and Ellice's Regiments"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir John Girlington's and Henry Cheator's Regiments"),
             *regiment(f"{k}-levy-pike", f"{k}-levy-musket", "Tyldesley's and Chisenall's Lancashire Regiments"),
             u(f"{k}-medium-gun", "The guns in the centre"),
         ]),
         battalia(k, "Rupert's reserve", "Sir John Urry", CAV, [
             u(f"{k}-lifeguard", "Prince Rupert's Lifeguard"),
             u(f"{k}-cavalry", "The reserve of horse"),
         ])],
        period="rupert", flag=ROYAL,
        notes=["Rupert led his reserve of 600 horse himself; it is a battalia of its own here, under Urry, his "
               "Sergeant Major General of Horse, for Rupert to join.",
               "The regiments of each body of foot are those Wikipedia's order of battle groups together."])
    k = "tkno"
    newcastle = force(
        "marston-moor-newcastle", "northern-royalist", "The Marquess of Newcastle's Army", R,
        "Newcastle's Northern Horse under Goring, who had broken out of York and joined Rupert in Lancashire, and "
        "his foot from the York garrison, late onto the field. Goring's wing routed the allied right, but was "
        "broken in its turn by Cromwell's; at the end some of Newcastle's foot, the Whitecoats, made a last stand "
        "in a ditched enclosure, usually said to be White Sike Close, and died almost to a man.",
        "A body of foot (about 1,500 men) is a pike block with its two sleeves of musketeers, and about 500 horse "
        "a unit of horse.",
        ("tkno-overall", ROLLED, "Marquess of Newcastle"),
        [battalia(k, "The left wing, first line", "Lord Goring", CAV, [
            u(f"{k}-cavalry", "Sir Richard Dacre's Brigade"),
            u(f"{k}-cavalry", "Sir Edward Widdrington's Brigade"),
            u(f"{k}-cavalry", "The Derbyshire Horse"),
            u(f"{k}-commanded", "The musketeers between the horse"),
        ]),
         battalia(k, "The left wing, second line", "Sir Charles Lucas", CAV, [
             u(f"{k}-cavalry", "Sir Charles Lucas's Brigade"),
             u(f"{k}-cavalry", "Colonel Tuke's and Colonel Carnaby's Regiments"),
         ]),
         battalia(k, "Blakiston's brigade", "Sir William Blakiston", CAV, [
             u(f"{k}-cavalry", "Sir William Blakiston's Brigade"),
         ]),
         battalia(k, "Newcastle's foot", "Sir Francis Mackworth", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Whitecoats", pike_opts=("valiant-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The other York regiments"),
         ])],
        period="1644", flag=ROYAL,
        notes=["Lord Eythin, Newcastle's lieutenant general, commanded the Royalist centre; Newcastle, who held no "
               "command in the battle, fought in the ranks of a troop of gentlemen volunteers. He is the army's "
               "commander here, and rolls.",
               "Newcastle's foot were seven small divisions of many weak regiments; Newcastle's own Whitecoats, who "
               "fought to the last, are Valiant."])
    k = "tksc"
    scots = force(
        "marston-moor-scots", "scots-covenanter", "The Army of the Solemn League and Covenant", A,
        "The Scots army that crossed into England in January under the Earl of Leven, 11,000 foot in nineteen "
        "regiments, its horse on small Scots 'nags'. Its foot in the centre were driven back and several "
        "regiments ran, but Lumsden's and Crawford-Lindsay's held, and David Leslie's horse, behind Cromwell's, "
        "helped break Rupert's right wing.",
        "Two regiments of foot (a brigade, about 1,500 men) are a pike block with its two sleeves of musketeers, "
        "and about 500 horse a unit of horse.",
        ("tksc-overall", "Lord Leven (Command Rating 9)", "Earl of Leven"),
        [battalia(k, "Horse behind Cromwell", "Sir David Leslie", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-cavalry", "David Leslie's and the Earl of Balcarres's Regiments"),
            u(f"{k}-cavalry", "Lord Kirkcudbright's Regiment"),
            u(f"{k}-dragoons", "Colonel Fraser's Dragoons"),
        ]),
         battalia(k, "The vanguard", "William Baillie", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Crawford-Lindsay's brigade", pike_opts=("reliable-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Alexander Hamilton's brigade"),
             u(f"{k}-heavy-gun", "Hamilton's guns"),
         ]),
         battalia(k, "The main battle", "Sir James Lumsden", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Loudon's brigade", pike_opts=("reliable-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Cassillis's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Dunfermline's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Livingstone's brigade"),
             u(f"{k}-medium-gun", "The guns of the main battle"),
         ]),
         battalia(k, "The rear", "Viscount Dudhope", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Viscount Dudhope's brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Sinclair's and the Galloway Regiments"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Teviotdale and East Lothian Regiments"),
         ]),
         battalia(k, "Horse with Fairfax", "Earl of Eglinton", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "The Earl of Eglinton's Regiment"),
             u(f"{k}-lancers", "The Earl of Leven's Regiment, under Lord Balgonie"),
             u(f"{k}-cavalry", "The Earl of Dalhousie's Regiment"),
         ])],
        period="england", flag=COVENANT,
        notes=["Leven, the allies' commander in chief, drew up the whole army. Some accounts have him flee the field "
               "when the right wing and centre broke, as did Manchester, who came back; others say he stayed.",
               "The rear's brigades are Peter Young's reconstruction, as Wikipedia gives it; Lumsden's own plan is "
               "too damaged to read.",
               "Crawford-Lindsay's and Lord Loudon's (Lumsden's) brigades, which stood when the others ran, are "
               "Reliable."])
    k = "tkea"
    eastern = force(
        "marston-moor-eastern-association", "eastern-association", "The Army of the Eastern Association", A,
        "The Earl of Manchester's army from the eastern counties: the best horse in England under Oliver Cromwell, "
        "with his own double regiment of Ironsides, and foot under Lawrence Crawford. Cromwell's wing broke "
        "Byron's, was held by Rupert's reserve, then swung round behind the Royalist army to rout Goring's "
        "victorious horse in its turn.",
        "A regiment or brigade of foot (about 1,300 men) is a pike block with its two sleeves of musketeers, and "
        "about 500 horse a unit of horse.",
        ("tkea-overall", ROLLED, "Earl of Manchester"),
        [battalia(k, "The left wing of horse", "Oliver Cromwell", "Oliver Cromwell (Command Rating 9)", [
            u(f"{k}-ironsides", "Cromwell's Regiment (1)"),
            u(f"{k}-ironsides", "Cromwell's Regiment (2)"),
            u(f"{k}-horse", "The Earl of Manchester's Regiment"),
            u(f"{k}-horse", "Vermuyden's Regiment"),
            u(f"{k}-horse", "Fleetwood's Regiment"),
            u(f"{k}-commanded", "The musketeers between the horse"),
            u(f"{k}-dragoons", "Lilburne's Dragoons"),
        ]),
         battalia(k, "The foot", "Lawrence Crawford", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Manchester's Regiment", pike_opts=("large-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Crawford's and Hobart's Regiments"),
             *regiment(f"{k}-pike", f"{k}-musket", "Russell's, Montagu's and Pickering's Regiments"),
             u(f"{k}-light-gun", "The Association's guns"),
         ])],
        flag=PARLIAMENT,
        notes=["Cromwell's regiment of fourteen troops is two units of Ironsides; Manchester's foot regiment of "
               "eighteen companies is a Large pike block."])
    k = "tkfn"
    fairfax = force(
        "marston-moor-fairfax", "fairfax-northern", "Lord Fairfax's Army", A,
        "The Yorkshire army of Lord Fairfax and his son Sir Thomas, many of them new recruits. Sir Thomas's horse "
        "on the right had to come at Goring's down a narrow lane and over the ditch; his own charge broke through, "
        "but the rest were routed, and he took the field sign from his hat and rode alone through the Royalist "
        "army to find Cromwell.",
        "A body of foot (about 1,000 men, from many weak regiments) is a pike block with its two sleeves of "
        "musketeers, and about 500 horse a unit of horse.",
        ("tkfn-overall", ROLLED, "Lord Fairfax"),
        [battalia(k, "The right wing, first line", "Sir Thomas Fairfax", CAV, [
            u(f"{k}-horse", "Sir Thomas Fairfax's Regiment"),
            u(f"{k}-horse", "Lord Fairfax's and Charles Fairfax's Regiments"),
            u(f"{k}-commanded", "The musketeers between the horse"),
            u(f"{k}-dragoons", "Morgan's Dragoons"),
        ]),
         battalia(k, "The right wing, second line", "John Lambert", CAV, [
             u(f"{k}-horse", "Lambert's and Bethell's Regiments"),
             u(f"{k}-horse", "Copley's, Boynton's, Norcliff's and Dodding's Regiments"),
         ]),
         battalia(k, "Fairfax's foot", "Lord Fairfax's foot", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Fairfax's brigade, in the front line"),
             *regiment(f"{k}-pike", f"{k}-musket", "The main body of Fairfax's foot"),
             u(f"{k}-light-gun", "Fairfax's guns"),
         ])],
        flag=PARLIAMENT,
        notes=["Sir Thomas Fairfax, the list's overall commander, commanded only the right wing here; his father "
               "commanded the army, and rolls.",
               "Wikipedia doesn't know who led Fairfax's foot, or where most of it stood: the brigade it names "
               "in the centre of the front line, the rest perhaps in the third line."])
    return battle(
        "marston-moor", "Marston Moor", "2 July 1644", ["Battle of Marston Moor",
                                                        "Battle of Marston Moor order of battle"],
        art("/art/cooper-marston-moor-960.jpg", "Marston Moor", "Abraham Cooper", "1819",
            C + "Abraham_Cooper_(1787-1868)_-_Marston_Moor_-_PRSMG_,_P909_-_Harris_Museum.jpg"),
        {R: "Prince Rupert", A: "Earl of Leven"},
        "The armies of the Scots Covenanters, the Eastern Association and the Fairfaxes were besieging York when "
        "Prince Rupert came over the Pennines, outmarched them and relieved it. Joined by the Marquess of "
        "Newcastle's army from the city, he offered battle on the moor west of York the next day, but the York "
        "foot were late, and by evening Rupert thought it too late to fight. At seven, in a thunderstorm, the "
        "allies attacked down the slope. On their left Cromwell's horse, with David Leslie's Scots behind them, "
        "broke Byron's wing; on their right Goring routed Fairfax's horse, and in the centre six Scots regiments "
        "and all of Fairfax's foot ran, and Manchester, and perhaps Leven, left the field. But the Scots in the middle held, and Cromwell "
        "brought his horse round behind the Royalist army to beat Goring's. Newcastle's Whitecoats died where they "
        "stood. Some 4,000 Royalists were killed, York surrendered within the month, and the north was lost to the "
        "king.",
        [rupert, newcastle, scots, eastern, fairfax])


# ─── Naseby, 14 June 1645 ─────────────────────────────────────────────────────────────────────────────────────

def naseby():
    k = "tklo"
    royalist = force(
        "naseby-royalist", "late-oxford", "The King's Army", R,
        "The king's field army in the summer of 1645, outnumbered nearly two to one: veteran foot in three tertias "
        "under Astley, Rupert's and Maurice's horse on the right and the Northern Horse on the left. Rupert's charge "
        "broke Ireton's wing and went on to the baggage; the foot drove Skippon's first line back; but Langdale's "
        "horse were routed, and the infantry were surrounded and surrendered.",
        "A tertia or regiment of foot (about 1,000 men) is a pike block with its two sleeves of musketeers, and "
        "about 400 horse a unit of horse.",
        ("tklo-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "The right wing", "Prince Rupert", "Prince Rupert (Command Rating 9)", [
            u(f"{k}-cavalry", "Prince Rupert's and Prince Maurice's Lifeguards", "steady-cavalry"),
            u(f"{k}-cavalry", "Prince Rupert's Regiment"),
            u(f"{k}-cavalry", "The Queen's Regiment"),
            u(f"{k}-cavalry", "Prince Maurice's Regiment"),
            u(f"{k}-cavalry", "The Earl of Northampton's Regiment"),
            u(f"{k}-cavalry", "Sir William Vaughan's Regiment"),
        ]),
         battalia(k, "The centre", "Lord Astley", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Sir George Lisle's Tertia"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Henry Bard's Tertia"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Bernard Astley's Tertia"),
             u(f"{k}-cavalry", "Colonel Howard's Regiment of Horse"),
             u(f"{k}-light-gun", "The field guns"),
         ]),
         battalia(k, "The left wing", "Sir Marmaduke Langdale", CAV, [
             u(f"{k}-cavalry", "The Northern Horse (1)"),
             u(f"{k}-cavalry", "The Northern Horse (2)"),
             u(f"{k}-cavalry", "The Northern Horse (3)"),
             u(f"{k}-cavalry", "The Northern Horse (4)"),
             u(f"{k}-cavalry", "Sir Horatio Cary's Regiment"),
         ]),
         battalia(k, "The reserve", "Lord Bernard Stuart", CAV, [
             u(f"{k}-cavalry", "The King's Lifeguard of Horse", "kings-guard-cavalry"),
             *regiment(f"{k}-pike", f"{k}-musket", "The King's Regiment of Foot", pike_opts=("kings-guard-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Prince Rupert's Regiment of Foot, the Bluecoats",
                       pike_opts=("steady-pike",)),
         ])],
        flag=ROYAL,
        notes=["Prince Maurice commanded the right wing, but Rupert, the army's general, led its charge; he is its "
               "commander here, his brother's regiment in his line.",
               "The king led the reserve himself; Lord Bernard Stuart, who commanded the Lifeguard, is its battalia "
               "commander, for the king to join.",
               "Rupert's Bluecoats, who beat off the New Model horse until they were overwhelmed, are Steady."])
    k = "tknm"
    nma = force(
        "naseby-new-model", "new-model-army", "The New Model Army", P,
        "Parliament's new army, two months old: the best of Essex's, Waller's and Manchester's armies under Sir "
        "Thomas Fairfax, its foot filled up with pressed men, its horse the best in England. Ireton's wing was "
        "broken and Skippon wounded as his first line gave way, but Cromwell's horse on the right routed the "
        "Northern Horse and, keeping their order, turned on the Royalist foot with Okey's dragoons coming in on "
        "the other side.",
        "A regiment of foot (about 1,000 men) is a pike block with its two sleeves of musketeers, and about 500 "
        "horse a unit of horse.",
        ("tknm-overall", "Sir Thomas Fairfax (Command Rating 9)", "Sir Thomas Fairfax"),
        [battalia(k, "Okey's Dragoons, on the left flank", "John Okey", "John Okey (Command Rating 8)", [
            u(f"{k}-dragoons", "Colonel Okey's Regiment of Dragoons", "large-dragoons"),
        ]),
         battalia(k, "The left wing", "Henry Ireton", CAV, [
             u(f"{k}-horse", "Colonel Butler's Regiment"),
             u(f"{k}-horse", "Colonel Vermuyden's Regiment"),
             u(f"{k}-horse", "Commissary General Ireton's Regiment"),
             u(f"{k}-horse", "Colonel Rich's Regiment"),
             u(f"{k}-ironsides", "Colonel Fleetwood's Regiment"),
             u(f"{k}-horse", "The Eastern Association Horse"),
         ]),
         battalia(k, "The centre, first line", "Philip Skippon", "Philip Skippon (Command Rating 8)", [
             *regiment(f"{k}-pike", f"{k}-musket", "Skippon's Regiment"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Sir Hardress Waller's Regiment"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Pickering's Regiment"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Montagu's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Thomas Fairfax's Regiment"),
             u(f"{k}-commanded", "The forlorn hope"),
             u(f"{k}-medium-gun", "The artillery"),
         ]),
         battalia(k, "The centre, second line", "Colonel Rainsborough", INF, [
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Pride's and Hammond's Regiments"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Rainsborough's Regiment"),
         ]),
         battalia(k, "The right wing", "Oliver Cromwell", "Oliver Cromwell (Command Rating 9)", [
             u(f"{k}-ironsides", "Colonel Whalley's Regiment"),
             u(f"{k}-ironsides", "Sir Thomas Fairfax's Regiment"),
             u(f"{k}-horse", "Sir Robert Pye's Regiment"),
             u(f"{k}-horse", "Colonel Rossiter's Regiment"),
             u(f"{k}-horse", "Colonel Sheffield's Regiment"),
             u(f"{k}-horse", "Colonel Fiennes's Regiment"),
             u(f"{k}-horse", "The Suffolk Horse"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Whalley's, Fairfax's and Fleetwood's regiments of horse came from Cromwell's own Ironsides, and are "
               "Ironsides here.",
               "Skippon's and Fairfax's regiments, the army's veterans, have the list's two units of Veteran "
               "Pikemen; the rest are newly raised, as many of their men had been pressed that spring.",
               "Wikipedia doesn't say who led the second line: Rainsborough, whose regiment was in it, is ours."],
        missing=[("Pride's reserve", "a third line behind the foot, Pride's own regiment's reserve, too small to "
                                     "show")])
    return battle(
        "naseby", "Naseby", "14 June 1645", ["Battle of Naseby", "Battle of Naseby order of battle"],
        art("/art/charles-i-and-rupert-before-naseby-960.jpg", "King Charles I and Prince Rupert before the Battle of Naseby", "unknown artist", "19th century", C + "King_Charles_I_and_Prince_Rupert_before_the_Battle_of_Naseby.jpg"),
        {R: "Charles I", P: "Sir Thomas Fairfax"},
        "In the spring of 1645 Parliament put its armies together as the New Model, under Sir Thomas Fairfax with "
        "Cromwell as his general of horse. The king, having stormed Leicester, turned back towards Oxford and was "
        "caught near Naseby. Though outnumbered, the Royalists attacked. Rupert's horse on the right broke Ireton's "
        "and rode off to the baggage at Naseby, and the veteran Royalist foot pushed back Skippon's line, wounding "
        "Skippon. But on the other wing Cromwell's horse routed Langdale's Northern Horse, and with Okey's dragoons "
        "on the other flank the Royalist foot were surrounded; when the king moved to lead his reserve to their "
        "help, a courtier turned his horse aside and the reserve went with him. The king lost his foot, over 4,500 of them "
        "taken, his guns, his baggage and his letters, and with them the war.",
        [royalist, nma])


# ─── Stratton, 16 May 1643 ────────────────────────────────────────────────────────────────────────────────────

def stratton():
    k = "tkco"
    cornish = force(
        "stratton-royalist", "cornish-1643", "Hopton's Cornish Army", R,
        "The Cornish army, 2,400 foot and 500 horse, outnumbered two to one and short of powder. Hopton split his "
        "foot into four columns of 600 men and two guns each and sent them up the hill from four sides at dawn, "
        "keeping the horse in reserve. After eight hours' fighting, and a crisis when Chudleigh's pikes knocked "
        "Grenville over, they met at the top.",
        "Each column of 600 foot is a Cornish pike block and its musketeers, and the horse one unit.",
        (f"{k}-overall", "Lord Hopton (Command Rating 9)", "Sir Ralph Hopton"),
        [battalia(k, "Hopton's column, from the south-east", "Under Hopton himself", INF, [
            u(f"{k}-pike", "Hopton's column, pikes"), u(f"{k}-musket", "Hopton's column, musketeers"),
            u(f"{k}-light-gun", "Hopton's two guns"),
        ]),
         battalia(k, "Bassett's column, from the north-west", "Sir Francis Bassett", INF, [
             u(f"{k}-pike", "Bassett's column, pikes"), u(f"{k}-musket", "Bassett's column, musketeers"),
         ]),
         battalia(k, "Grenville's column, from the south-west", "Sir Bevil Grenville",
                  "Sir Bevil Grenville (Command Rating 8)", [
             u(f"{k}-pike", "Grenville's column, pikes"),
             u(f"{k}-musket", "Sir John Berkeley's musketeers"),
             u(f"{k}-medium-gun", "Grenville's two guns"),
         ]),
         battalia(k, "Slanning's column, from the south-west", "Sir Nicholas Slanning", INF, [
             u(f"{k}-pike", "Slanning's column, pikes"), u(f"{k}-musket", "Slanning's column, musketeers"),
         ]),
         battalia(k, "The horse, in reserve", "The horse's commander", "Cavalry Commander, Command Rating 7 (not the Oxford Horse)", [
             u(f"{k}-local-horse", "The Cornish horse"),
         ])],
        flag=ROYAL,
        notes=["Hopton led the first column himself; its battalia commander stands for him, for Hopton to give it "
               "orders as the army's commander.",
               "Each column had two guns, but the list allows the army only two pieces: the other columns' guns "
               "are left out.",
               "Berkeley's musketeers, who turned Chudleigh's charge back, are the musketeers of Grenville's column."],
        missing=[("Six more guns", "the list allows the Cornish army two artillery pieces")])
    k = "tkwa"
    stamford = force(
        "stratton-parliamentarian", "waller", "The Earl of Stamford's Army", P,
        "Parliament's army of the west, raised by stripping the garrisons of Devon and Somerset: 5,400 foot and "
        "thirteen guns along the top of the hill, but only 200 horse, the rest sent off to raid Bodmin under Sir "
        "George Chudleigh. Its pikes under his son James nearly broke the Cornish; then it gave way, leaving 1,700 "
        "prisoners and its guns.",
        "A body of about 1,100 foot is a pike block with its two sleeves of musketeers, and the horse one unit.",
        (f"{k}-overall", ROLLED, "Earl of Stamford"),
        [battalia(k, "The line on the hilltop", "Under Stamford himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Devon regiments (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Devon regiments (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Somerset regiments"),
            u(f"{k}-medium-gun", "The guns on the hill"),
        ]),
         battalia(k, "Chudleigh's foot", "Major-General James Chudleigh", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Chudleigh's pikes and their shot"),
             *regiment(f"{k}-pike", f"{k}-musket", "The garrison companies"),
             u(f"{k}-horse", "The horse left with the army"),
             u(f"{k}-light-gun", "More guns on the hill"),
         ])],
        period="1643", flag=PARLIAMENT,
        notes=["The book has no list for Stamford's army of the west; it is on the list for Waller's, raised in the "
               "same counties later that year.",
               "Wikipedia names only Stamford and Chudleigh; how the regiments stood along the hill is ours."],
        missing=[("Sir George Chudleigh's horse", "most of the army's horse, away raiding Bodmin")])
    return battle(
        "stratton", "Stratton", "16 May 1643", ["Battle of Stratton"], None,
        {R: "Sir Ralph Hopton", P: "Earl of Stamford"},
        "In the spring of 1643 the Earl of Stamford gathered every man Parliament had in Devon and marched into "
        "Cornwall, hoping to crush Sir Ralph Hopton's Cornish army before it could join the king's forces coming "
        "from the east. Hopton, with less than half his numbers, found him camped on a long hill above Stratton "
        "and attacked at five in the morning in four columns, from four sides at once. The fighting went on for "
        "eight hours; the Cornish ran short of powder, and a charge of pikes led by Major-General James Chudleigh "
        "nearly broke Grenville's men, until Berkeley's musketeers drove it back. By four in the afternoon the "
        "Cornish had reached the top, and Stamford's army fled. Chudleigh, taken prisoner, changed sides, and "
        "within days Hopton held most of Devon.",
        [cornish, stamford])


# ─── Adwalton Moor, 30 June 1643 ──────────────────────────────────────────────────────────────────────────────

def adwalton_moor():
    k = "tkno"
    newcastle = force(
        "adwalton-moor-royalist", "northern-royalist", "The Earl of Newcastle's Army", R,
        "The Royalist army of the north, marching on Bradford with an artillery train that included two "
        "demi-cannon. Pushed back to its guns by the Parliamentarian foot, it was close to giving up the field when "
        "a body of its pikemen drove back the enemy left and its horse went round that flank.",
        "A body of about 1,300 foot is a pike block with its musketeers, and about 600 horse a unit of horse.",
        (f"{k}-overall", ROLLED, "Earl of Newcastle"),
        [battalia(k, "The horse on the right", "The right wing's commander", CAV, [
            u(f"{k}-cavalry", "The northern horse (1)"),
            u(f"{k}-cavalry", "The northern horse (2)"),
        ]),
         battalia(k, "The foot", "The foot's commander", INF, [
             u(f"{k}-pike", "The pikemen who turned the battle", "large-pike"), u(f"{k}-musket", "Their musketeers"),
             u(f"{k}-pike", "The northern foot (1), pikes"), u(f"{k}-musket", "The northern foot (1), musketeers"),
             u(f"{k}-pike", "The northern foot (2), pikes"), u(f"{k}-musket", "The northern foot (2), musketeers"),
             u(f"{k}-heavy-gun", "The demi-cannon"),
         ]),
         battalia(k, "The horse on the left", "The left wing's commander", CAV, [
             u(f"{k}-cavalry", "The northern horse (3)"),
             u(f"{k}-cavalry", "The northern horse (4)"),
             u(f"{k}-cavalry", "The northern horse (5)"),
         ])],
        period="1643", flag=ROYAL,
        notes=["Wikipedia names no Royalist commander but Newcastle: the wings and their leaders are ours, as is "
               "which wing went round the Parliamentarian left."])
    k = "tkfn"
    fairfax = force(
        "adwalton-moor-parliamentarian", "fairfax-northern", "Lord Fairfax's Army", P,
        "The Fairfaxes' Yorkshire army, 7,500 men with the countrymen who came out with them, marching out of "
        "Bradford to fight in the open. Its foot pushed the Royalists back across the enclosures to their guns, "
        "until Gifford's wing broke and Sir Thomas, cut off on the right, had to fall back to the south.",
        "A body of about 1,500 foot is a pike block with its two sleeves of musketeers, and about 500 horse a unit "
        "of horse.",
        (f"{k}-overall", ROLLED, "Lord Fairfax"),
        [battalia(k, "The right wing", "Sir Thomas Fairfax", CAV, [
            u(f"{k}-horse", "Sir Thomas Fairfax's horse"),
            *regiment(f"{k}-pike", f"{k}-musket", "The foot of the right wing"),
        ]),
         battalia(k, "The centre", "Under Lord Fairfax himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Fairfax's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Fairfax's foot (2)"),
             u(f"{k}-cudgellers", "The countrymen", "large-cudgellers"),
             u(f"{k}-light-gun", "The guns"),
         ]),
         battalia(k, "The left wing", "Major General Gifford", CAV, [
             u(f"{k}-horse", "Gifford's troopers (1)"),
             u(f"{k}-horse", "Gifford's troopers (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The foot of the left wing"),
         ])],
        flag=PARLIAMENT,
        notes=["Lord Fairfax commanded the centre himself; its battalia commander stands for him, for him to give "
               "it orders as the army's commander.",
               "The countrymen who came out with the army, armed with whatever they had, are a unit of Cudgellers."])
    return battle(
        "adwalton-moor", "Adwalton Moor", "30 June 1643", ["Battle of Adwalton Moor"], None,
        {R: "Earl of Newcastle", P: "Lord Fairfax"},
        "In the summer of 1643 the Earl of Newcastle marched on Bradford, the Fairfaxes' last stronghold in the "
        "West Riding, and Lord Fairfax, rather than be shut up in an unfortified town, went out to meet him. The "
        "armies ran into each other on the old Roman road at Adwalton. Fighting from the cover of the enclosures, "
        "the Parliamentarian foot pushed the Royalists back to their guns on the open moor and came close to "
        "overrunning them, until a counter-charge of Royalist pikemen drove back their left and the Royalist horse "
        "rode round its flank. Gifford's wing broke, Sir Thomas Fairfax on the right was cut off, and the army "
        "streamed back to Bradford, which fell the next day. The Fairfaxes escaped to Hull, all that was left to "
        "Parliament in the north, and Parliament turned to the Scots for help.",
        [newcastle, fairfax])


# ─── Lansdown, 5 July 1643 ────────────────────────────────────────────────────────────────────────────────────

def lansdown():
    k = "tkco"
    royalist = force(
        "lansdown-royalist", "cornish-1643", "Hopton's Army", R,
        "The Cornish foot, joined in Somerset by Prince Maurice and the Marquess of Hertford with horse from "
        "Oxford. The horse were twice routed by Waller's, and as many as 1,400 fled; the Cornish foot went up the "
        "hill anyway, without orders, Grenville's pikemen at their head, while their musketeers worked round "
        "through the woods on either side.",
        "A Cornish regiment (about 800 foot) is a pike block with its musketeers, and about 500 horse a unit of "
        "horse.",
        (f"{k}-overall", "Lord Hopton (Command Rating 9)", "Sir Ralph Hopton"),
        [battalia(k, "Grenville's Cornish", "Sir Bevil Grenville", "Sir Bevil Grenville (Command Rating 8)", [
            u(f"{k}-pike", "Grenville's pikemen", "large-pike"), u(f"{k}-musket", "Grenville's musketeers"),
            u(f"{k}-pike", "The Cornish regiments (1), pikes"),
            u(f"{k}-musket", "The Cornish regiments (1), musketeers, in the woods"),
        ]),
         battalia(k, "The rest of the Cornish foot", "The foot's commander", INF, [
             u(f"{k}-pike", "The Cornish regiments (2), pikes"),
             u(f"{k}-musket", "The Cornish regiments (2), musketeers, in the woods"),
             u(f"{k}-pike", "The Cornish regiments (3), pikes"),
             u(f"{k}-musket", "The Cornish regiments (3), musketeers"),
             u(f"{k}-commanded", "The Oxford musketeers"),
             u(f"{k}-medium-gun", "The guns"),
         ]),
         battalia(k, "The horse from Oxford", "Prince Maurice", "Cavalry Commander, Command Rating 8 (Oxford Horse only)", [
             u(f"{k}-oxford-horse", "Prince Maurice's Regiment"),
             u(f"{k}-oxford-horse", "The Marquess of Hertford's horse (1)"),
             u(f"{k}-oxford-horse", "The Marquess of Hertford's horse (2)"),
         ]),
         battalia(k, "The Cornish horse and dragoons", "The horse's commander", "Cavalry Commander, Command Rating 7 (not the Oxford Horse)", [
             u(f"{k}-local-horse", "The Cornish horse"),
             u(f"{k}-dragoons", "The dragoons"),
             u(f"{k}-light-gun", "Light guns"),
         ])],
        flag=ROYAL,
        notes=["Hertford, the king's lieutenant general in the west, was nominally in command; Hopton commanded the "
               "Cornish, and is the army's commander here.",
               "Wikipedia gives the Royalists 2,000 horse, 4,000 foot, 300 dragoons and sixteen guns, of which the "
               "list allows the army two."])
    k = "tkwa"
    waller = force(
        "lansdown-parliamentarian", "waller", "Sir William Waller's Army", P,
        "The Western Association's army, strong in horse, with Sir Arthur Haselrig's armoured cuirassiers, behind "
        "breastworks at the north end of Lansdown Hill. Its horse twice routed the Royalist cavalry, but could not "
        "stop the Cornish foot; its own foot fell back to a wall across the hilltop and kept up their fire until "
        "dark, then slipped away, leaving their slow matches burning on the wall.",
        "A body of about 750 foot is a pike block with its two sleeves of musketeers, and about 500 horse a unit "
        "of horse.",
        (f"{k}-overall", "Sir William Waller (Command Rating 8)", "Sir William Waller"),
        [battalia(k, "Haselrig's horse", "Sir Arthur Haselrig", "Sir Arthur Haselrig (Command Rating 8)", [
            u(f"{k}-cuirassiers", "Haselrig's Lobsters"),
            u(f"{k}-horse", "Haselrig's horse"),
            u(f"{k}-dragoons", "Waller's dragoons"),
        ]),
         battalia(k, "The foot behind the breastworks", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (2)"),
             u(f"{k}-medium-gun", "The guns on the hill"),
         ]),
         battalia(k, "The rest of the horse", "The horse's commander", CAV, [
             u(f"{k}-horse", "Waller's horse (1)"),
             u(f"{k}-horse", "Waller's horse (2)"),
             u(f"{k}-horse", "Waller's horse (3)"),
         ])],
        period="1643", flag=PARLIAMENT,
        notes=["Wikipedia names no Parliamentarian commander but Waller; Haselrig, his second, leads the "
               "cuirassiers of his own regiment, the rest of the commanders are ours."])
    return battle(
        "lansdown", "Lansdown", "5 July 1643", ["Battle of Lansdowne"],
        art("/art/gardiner-hoptons-march-1643-map-960.jpg", "Hopton's march through Somerset to Lansdown and Roundway Down", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "236_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_(11287825793).jpg"),
        {R: "Sir Ralph Hopton", P: "Sir William Waller"},
        "After Stratton, Hopton's Cornish joined Prince Maurice and the Marquess of Hertford and marched east into "
        "Somerset, where Sir William Waller, Hopton's old friend, held Bath against them. Waller took up a strong "
        "position at the north end of Lansdown Hill, behind breastworks, and his horse twice routed the Royalist "
        "cavalry in the skirmishing below. But the Cornish foot went up the steep slope without waiting for "
        "orders, Sir Bevil Grenville leading his pikemen against the breastworks while musketeers worked round "
        "through the woods on either flank. Grenville was mortally wounded beating off a counter-charge of horse, "
        "but the Cornish took the crest. Waller's foot held a wall across the hilltop until dark, then slipped "
        "away to Bath. The next day an ammunition cart blew up beside Hopton, wounding and blinding him, and the "
        "Royalists, out of powder, fell back to Devizes.",
        [royalist, waller])


# ─── Roundway Down, 13 July 1643 ──────────────────────────────────────────────────────────────────────────────

def roundway_down():
    k = "tkeo"
    wilmot = force(
        "roundway-down-wilmot", "early-oxford", "Lord Wilmot's Horse", R,
        "The relief force from Oxford: 1,500 of the king's best horse under Lord Wilmot, with Prince Maurice's 300, "
        "who had ridden all night. They attacked as soon as they reached the down, caught Haselrig's cuirassiers "
        "in the open, and drove Waller's whole cavalry off the field, some of them over the edge of the Bloody "
        "Ditch, before coming back to turn Waller's own guns on his foot.",
        "About 350 horse are a unit of horse.",
        (f"{k}-overall", ROLLED, "Lord Wilmot"),
        [battalia(k, "The left brigade", "Prince Maurice", CAV, [
            u(f"{k}-cavalry", "Lord Wilmot's brigade (1)"),
            u(f"{k}-cavalry", "Lord Wilmot's brigade (2)"),
        ]),
         battalia(k, "The right brigade", "Sir John Byron", CAV, [
             u(f"{k}-cavalry", "Sir John Byron's brigade (1)"),
             u(f"{k}-cavalry", "Sir John Byron's brigade (2)"),
         ]),
         battalia(k, "The reserve", "Earl of Crawford", CAV, [
             u(f"{k}-cavalry", "The Earl of Crawford's brigade"),
         ])],
        flag=ROYAL,
        notes=["Wilmot commanded the whole force and led its left brigade himself. He is the army's commander "
               "here, and Prince Maurice, who rode with him, leads the left brigade."])
    k = "tkco"
    hopton = force(
        "roundway-down-hopton", "cornish-1643", "The Cornish Foot from Devizes", R,
        "Hopton's Cornish foot, 3,000 of them, besieged in Devizes since the retreat from Lansdown and short of "
        "everything. When Wilmot's guns signalled his coming, they marched out of the town onto the down behind "
        "Waller's foot, which was trying to withdraw in squares.",
        "A Cornish regiment (about 1,000 foot) is a pike block with its musketeers.",
        (f"{k}-overall", "Lord Hopton (Command Rating 9)", "Sir Ralph Hopton"),
        [battalia(k, "The Cornish foot", "The foot's commander", INF, [
            u(f"{k}-pike", "The Cornish regiments (1), pikes"), u(f"{k}-musket", "The Cornish regiments (1), musketeers"),
            u(f"{k}-pike", "The Cornish regiments (2), pikes"), u(f"{k}-musket", "The Cornish regiments (2), musketeers"),
            u(f"{k}-pike", "The Cornish regiments (3), pikes"), u(f"{k}-musket", "The Cornish regiments (3), musketeers"),
        ])],
        flag=ROYAL,
        notes=["The Cornish came up from Devizes in the rear of Waller's foot after Wilmot's horse had beaten "
               "his: bring them on late.",
               "Hopton, wounded and blinded by the explosion after Lansdown, was in Devizes; who led the Cornish "
               "out onto the down Wikipedia doesn't say."])
    k = "tkwa"
    waller = force(
        "roundway-down-parliamentarian", "waller", "Sir William Waller's Army", P,
        "Waller's army, 5,000 strong, with Haselrig's 'London Lobsters', drawn up on the down to meet the relief "
        "force: horse on the wings, foot and guns in the centre. Haselrig waited for the charge at the halt to "
        "fire his carbines, and was swept away; the foot, left alone, formed squares and began to withdraw, until "
        "their own guns were turned on them and they broke.",
        "A body of about 800 foot is a pike block with its two sleeves of musketeers, and about 350 horse a unit "
        "of horse.",
        (f"{k}-overall", "Sir William Waller (Command Rating 8)", "Sir William Waller"),
        [battalia(k, "The left wing of horse", "Under Waller himself", CAV, [
            u(f"{k}-horse", "Waller's horse (1)"),
            u(f"{k}-horse", "Waller's horse (2)"),
            u(f"{k}-horse", "Waller's horse (3)"),
            u(f"{k}-dragoons", "Waller's dragoons"),
        ]),
         battalia(k, "The foot and guns in the centre", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (3)"),
             u(f"{k}-medium-gun", "The guns"),
         ]),
         battalia(k, "The right wing of horse", "Sir Arthur Haselrig", "Sir Arthur Haselrig (Command Rating 8)", [
             u(f"{k}-cuirassiers", "Haselrig's Lobsters"),
             u(f"{k}-horse", "Haselrig's wing (1)"),
             u(f"{k}-horse", "Haselrig's wing (2)"),
         ])],
        period="1643", flag=PARLIAMENT,
        notes=["Waller commanded the left wing of horse himself; its battalia commander stands for him, for "
               "Waller to give it orders as the army's commander."])
    return battle(
        "roundway-down", "Roundway Down", "13 July 1643", ["Battle of Roundway Down"],
        art("/art/gardiner-hoptons-march-1643-map-960.jpg", "Hopton's march through Somerset to Lansdown and Roundway Down", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "236_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_(11287825793).jpg"),
        {R: "Lord Wilmot", P: "Sir William Waller"},
        "After Lansdown, Hopton's army, without most of its horse and short of powder, was shut up in Devizes by "
        "Waller, who stormed the town all day on 12 July without taking it. Prince Maurice had broken out with "
        "300 horse and ridden to Oxford, and came back with Lord Wilmot and 1,500 more, firing guns to tell Hopton "
        "they were coming. Waller marched up onto Roundway Down to meet them. Wilmot, though his men had ridden "
        "all night, attacked at once; Haselrig's cuirassiers, waiting at the halt to fire, were swept away, and "
        "Byron's and Crawford's brigades drove the rest of Waller's horse off the down, some over a steep drop "
        "known since as the Bloody Ditch. Waller's foot, with the Cornish coming up from Devizes behind them, "
        "formed squares and began to withdraw, until Byron's men came back and turned the captured guns on them. "
        "Parliament's army of the west was destroyed, and two weeks later Rupert took Bristol.",
        [wilmot, hopton, waller])


# ─── First Newbury, 20 September 1643 ─────────────────────────────────────────────────────────────────────────

def newbury_1643():
    k = "tkeo"
    royalist = force(
        "newbury-1643-royalist", "early-oxford", "The King's Army", R,
        "The Oxford army, back from Gloucester, which had got across Essex's road to London at Newbury. Caught "
        "napping when Skippon took Round Hill, it spent the day in piecemeal attacks: Rupert's horse on Wash "
        "Common, Byron's horse and foot at Round Hill along a narrow lane lined with musketeers, Vavasour's brigade "
        "on the other flank. By nightfall it had taken the hill but was almost out of powder.",
        "A body of about 1,200 foot is a pike block with its two sleeves of musketeers, and about 800 horse a unit "
        "of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "The left wing, on Wash Common", "Prince Rupert", "Prince Rupert (Command Rating 9)", [
            u(f"{k}-cavalry", "Rupert's horse (1)"),
            u(f"{k}-cavalry", "Rupert's horse (2)"),
            u(f"{k}-cavalry", "Rupert's horse (3)"),
            u(f"{k}-cavalry", "Rupert's horse (4)"),
            u(f"{k}-cavalry", "Rupert's horse (5)"),
        ]),
         battalia(k, "The centre", "Sir John Byron", CAV, [
             u(f"{k}-cavalry", "Byron's horse (1)"),
             u(f"{k}-cavalry", "Byron's horse (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The three regiments that attacked Round Hill"),
             u(f"{k}-heavy-gun", "The battery of heavy guns"),
         ]),
         battalia(k, "Belasyse's and Gerard's foot", "Sir John Belasyse", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Belasyse's two regiments"),
             *regiment(f"{k}-pike", f"{k}-musket", "Charles Gerard's two regiments"),
             u(f"{k}-medium-gun", "Medium guns"),
         ]),
         battalia(k, "The right wing", "Sir William Vavasour", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Vavasour's brigade (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Vavasour's brigade (2)"),
             u(f"{k}-cavalry", "The horse with Vavasour"),
             u(f"{k}-light-gun", "Light guns"),
         ])],
        flag=ROYAL,
        notes=["Wikipedia gives the Royalists 7,500 foot and 7,000 horse, with six heavy, six medium and eight light "
               "guns.",
               "Gerard's two regiments were to push through the gap in Essex's line that the London Trained Bands "
               "closed."],
        missing=[("Lord Falkland", "the king's secretary of state, killed riding with Byron's horse")])
    k = "tkes"
    essex = force(
        "newbury-1643-parliamentarian", "essex", "The Earl of Essex's Army", P,
        "Essex's army on its way home from relieving Gloucester, stiffened by a brigade of the London Trained Bands. "
        "It advanced at dawn in three bodies of foot lined and flanked with horse, took Round Hill, and held "
        "against attack after attack all day; the Red and Blue Regiments of the Trained Bands stood in the open "
        "under the fire of eight heavy guns to close the gap between its wings.",
        "A body of about 1,200 foot is a pike block with its two sleeves of musketeers, and about 800 horse a unit "
        "of horse.",
        (f"{k}-overall", "The Earl of Essex (Command Rating 8)", "Earl of Essex"),
        [battalia(k, "The left wing of horse", "Sir Philip Stapleton", CAV, [
            u(f"{k}-lifeguard", "The Earl's Lifeguard"),
            u(f"{k}-horse", "Stapleton's brigade (1)"),
            u(f"{k}-horse", "Stapleton's brigade (2)"),
            u(f"{k}-horse", "Stapleton's brigade (3)"),
        ]),
         battalia(k, "The right wing", "Under Essex himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (2)"),
             u(f"{k}-horse", "The horse with Essex"),
             u(f"{k}-light-gun", "Light guns"),
         ]),
         battalia(k, "Round Hill", "Philip Skippon", "Philip Skippon (Command Rating 8)", [
             u(f"{k}-commanded", "Skippon's thousand musketeers on Round Hill", "large-commanded"),
             *regiment(f"{k}-pike", f"{k}-musket", "Skippon's foot"),
             *regiment(f"{k}-pike", f"{k}-musket", "Mainwaring's Regiment"),
             u(f"{k}-heavy-gun", "The two heavy guns"),
         ]),
         battalia(k, "The London Trained Bands", "Their commander", INF, [
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The Red Regiment"),
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The Blue Regiment"),
             u(f"{k}-light-gun", "More light guns"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Essex commanded the right wing himself; its battalia commander stands for him, for Essex to give "
               "it orders as the army's commander.",
               "Wikipedia gives Essex about 14,000 men, 6,000 of them horse and dragoons, with two heavy guns and "
               "about twenty light ones."])
    return battle(
        "newbury-1643", "First Newbury", "20 September 1643", ["First Battle of Newbury"],
        art("/art/death-of-falkland-at-newbury-960.jpg", "The Death of Falkland at Newbury, 1643", "unknown engraver",
            "c. 1873", C + "Death_of_Falkland_at_Newbury,_1643.jpg"),
        {R: "Charles I", P: "Earl of Essex"},
        "Having relieved Gloucester, the Earl of Essex marched for London, and the king's army raced him and got "
        "across his road at Newbury. Essex attacked at dawn, and Skippon's foot took Round Hill, which the "
        "Royalists had left unguarded, while Stapleton's horse cleared Wash Common. All day the Royalists attacked: "
        "Rupert's horse charged again and again on the common and broke Stapleton's brigade, and Byron's horse and "
        "foot fought their way up the lanes to retake Round Hill, Lord Falkland among the dead. The London Trained "
        "Bands stood in the open under heavy gunfire to hold the gap between Essex's wings. At nightfall, almost "
        "out of powder, the king's army drew off, and Essex marched on to London the next day.",
        [royalist, essex])


# ─── Cheriton, 29 March 1644 ──────────────────────────────────────────────────────────────────────────────────

def cheriton():
    k = "tkwe"
    royalist = force(
        "cheriton-royalist", "western-1644", "Hopton's and Forth's Army", R,
        "Hopton's army of the west, joined by a detachment of the Oxford army under the old Scots general the Earl "
        "of Forth. It won the first fight for Cheriton Wood; then Bard's regiment attacked without orders and was "
        "destroyed, and the horse, sent down narrow lanes to help, were beaten one body at a time.",
        "A body of about 1,000 foot is a pike block with its two sleeves of musketeers, and about 500 horse a unit "
        "of horse.",
        (f"{k}-overall", "Hopton and his second, Lord Forth: each a Random Command Rating, 7 on a 1, 8 on 2-5, 9 on a 6",
         "Lord Hopton and the Earl of Forth"),
        [battalia(k, "Appleyard's commanded musketeers", "Colonel Matthew Appleyard", INF, [
            u(f"{k}-commanded", "Appleyard's thousand musketeers", "standard-commanded"),
            u(f"{k}-light-gun", "The battery supporting them"),
        ]),
         battalia(k, "Hopton's foot", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Hopton's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Hopton's foot (2)"),
             u(f"{k}-medium-gun", "Hopton's guns"),
         ]),
         battalia(k, "Forth's foot from Oxford", "Sir Henry Bard", INF, [
             u(f"{k}-oxford-musket", "Sir Henry Bard's Regiment"),
             u(f"{k}-oxford-musket", "Forth's Oxford musketeers"),
         ]),
         battalia(k, "The right wing of horse", "Lord John Stewart", CAV, [
             u(f"{k}-cavalry", "The right wing (1)"),
             u(f"{k}-cavalry", "The right wing (2)"),
             u(f"{k}-cavalry", "The right wing (3)"),
         ]),
         battalia(k, "The left wing of horse", "Sir Edward Stawell", CAV, [
             u(f"{k}-cavalry", "Stawell's horse (1)", "not-gallopers-cavalry"),
             u(f"{k}-cavalry", "Stawell's horse (2)", "not-gallopers-cavalry"),
         ]),
         battalia(k, "Hopton's dragoons", "The dragoons' commander", CAV, [
             u(f"{k}-dragoons", "Hopton's dragoons"),
         ])],
        flag=ROYAL,
        notes=["The list fields Hopton and Forth together, each rolling his rating; Forth's Oxford troops and "
               "Hopton's own can't share a battalia.",
               "Lord John Stewart, killed leading the horse on the right, is its commander here; which wing was "
               "Forth's horse and which Hopton's is ours."])
    k = "tkwa"
    waller = force(
        "cheriton-parliamentarian", "waller", "Sir William Waller's Army", P,
        "Waller's Army of the Southern Association, 10,000 strong, with the City of London Brigade and horse lent by "
        "Essex under Balfour. It had begun to retreat, then turned back in the night; the Londoners lost Cheriton "
        "Wood, but Haselrig's horse destroyed Bard's regiment and beat the Royalist horse as it came out of the "
        "lanes, and in the evening the army took the wood back.",
        "A body of about 1,300 foot is a pike block with its sleeves of musketeers, and about 500 horse a unit of "
        "horse.",
        (f"{k}-overall", "Sir William Waller (Command Rating 8)", "Sir William Waller"),
        [battalia(k, "The left wing of horse", "Sir Arthur Haselrig", "Sir Arthur Haselrig (Command Rating 8)", [
            u(f"{k}-horse", "Haselrig's London Lobsters", "tough-fighters-horse"),
            u(f"{k}-horse", "The left wing (1)"),
            u(f"{k}-horse", "The left wing (2)"),
            u(f"{k}-horse", "The left wing (3)"),
        ]),
         battalia(k, "The City of London Brigade, in Cheriton Wood", "The brigade's commander", INF, [
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The London regiments (1)", pike_opts=("large-tb-pike",)),
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The London regiments (2)", pike_opts=("large-tb-pike",)),
         ]),
         battalia(k, "Waller's foot", "Under Waller himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot (2)", sleeves=3),
             u(f"{k}-commanded", "Commanded musketeers"),
             u(f"{k}-medium-gun", "The guns"),
         ]),
         battalia(k, "The right wing of horse", "Sir William Balfour", CAV, [
             u(f"{k}-horse", "Balfour's horse (1)"),
             u(f"{k}-horse", "Balfour's horse (2)"),
             u(f"{k}-horse", "Balfour's horse (3)"),
             u(f"{k}-dragoons", "Waller's dragoons"),
         ])],
        period="1644", flag=PARLIAMENT,
        notes=["Haselrig's cuirassiers had their armour still, but the list's 1644 army has no Cuirassiers: they "
               "are Tough Fighters.",
               "Balfour came up with the Parliamentarian horse before the battle; which wing he led, and who led "
               "the City brigade, are ours."])
    return battle(
        "cheriton", "Cheriton", "29 March 1644", ["Battle of Cheriton"],
        art("/art/gardiner-cheriton-map-960.jpg", "Position of the armies on the morning of the Battle of Cheriton", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "423_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_-_cropped.jpg", focus="50% 40%"),
        {R: "Lord Hopton and the Earl of Forth", P: "Sir William Waller"},
        "In the spring of 1644 Waller's army was ordered to slip past Hopton's and retake the west. Hopton, "
        "reinforced from Oxford by the Earl of Forth, got between Waller and London at Alresford, and the next "
        "evening reported him retreating. But Waller turned back in the night, and at dawn the City of London "
        "Brigade was in Cheriton Wood. Hopton's commanded musketeers drove the Londoners out of the wood, and Forth "
        "and Hopton meant to stand on the defensive; but Sir Henry Bard led his regiment out against Waller's "
        "horse without orders and it was cut to pieces by Haselrig's cuirassiers. The Royalist horse, sent down "
        "narrow lanes to rescue it, were beaten as they came out, one body after another. In the evening Waller "
        "took the wood back, and Hopton and Forth drew off to Basing House. The king's hopes of a war in the "
        "south-east were over.",
        [royalist, waller])


# ─── Cropredy Bridge, 29 June 1644 ────────────────────────────────────────────────────────────────────────────

def cropredy_bridge():
    k = "tkeo"
    royalist = force(
        "cropredy-bridge-royalist", "early-oxford", "The King's Army", R,
        "The king's Oxford army, marching north up the Cherwell with Waller shadowing it on the far bank. When it "
        "hurried on to cut off some horse joining Waller, its rearguard, the Earl of Cleveland's and the Earl of "
        "Northampton's brigades with some foot, was left behind; it was enough to throw back Waller's two attacks "
        "and take eleven of his guns.",
        "A body of about 1,300 foot is a pike block with its two sleeves of musketeers, and about 500 horse a unit "
        "of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "Cleveland's brigade", "Earl of Cleveland", CAV, [
            u(f"{k}-cavalry", "The Earl of Cleveland's brigade (1)"),
            u(f"{k}-cavalry", "The Earl of Cleveland's brigade (2)"),
            u(f"{k}-commanded", "The musketeers at Hay's Bridge"),
        ]),
         battalia(k, "Northampton's brigade", "Earl of Northampton", CAV, [
             u(f"{k}-cavalry", "The Earl of Northampton's brigade (1)"),
             u(f"{k}-cavalry", "The Earl of Northampton's brigade (2)"),
         ]),
         battalia(k, "The King's Lifeguard", "Lord Bernard Stuart", CAV, [
             u(f"{k}-cavalry", "The King's Lifeguard of Horse", "kings-guard-cavalry"),
             u(f"{k}-dragoons", "The dragoons sent to the bridge"),
         ]),
         battalia(k, "The main body", "Earl of Forth", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (3)"),
             u(f"{k}-cavalry", "The horse of the vanguard (1)"),
             u(f"{k}-cavalry", "The horse of the vanguard (2)"),
             u(f"{k}-medium-gun", "The guns"),
         ])],
        flag=ROYAL,
        notes=["The vanguard and main body had crossed Hay's Bridge, a mile and more ahead, when Waller attacked: "
               "only Cleveland's and Northampton's brigades and the musketeers stand to meet him, and the King's "
               "Lifeguard and the main body come back later.",
               "Forth, the Lord General, commanded under the king; who led the foot Wikipedia doesn't say."])
    k = "tkwa"
    waller = force(
        "cropredy-bridge-parliamentarian", "waller", "Sir William Waller's Army", P,
        "Waller's army, shadowing the king's from the high ground west of the Cherwell. Seeing the Royalist column "
        "open up, it attacked in two places: Middleton over Cropredy Bridge with two regiments of horse, nine "
        "companies of foot and the guns, Waller himself over Slat Mill Ford with 1,000 men. Both were thrown back, "
        "and only the two regiments of foot holding the bridge stopped the Royalists following them over.",
        "A body of about 1,300 foot is a pike block with its sleeves of musketeers, and about 500 horse a unit of "
        "horse.",
        (f"{k}-overall", "Sir William Waller (Command Rating 8)", "Sir William Waller"),
        [battalia(k, "Middleton's column, over the bridge", "Lieutenant General John Middleton", CAV, [
            u(f"{k}-horse", "Sir Arthur Haselrig's Regiment"),
            u(f"{k}-horse", "Colonel Vandruske's Regiment"),
            u(f"{k}-commanded", "Nine companies of foot", "large-commanded"),
            u(f"{k}-medium-gun", "The train, under Sir James Wemyss"),
        ]),
         battalia(k, "Waller's column, over Slat Mill Ford", "Under Waller himself", CAV, [
             u(f"{k}-horse", "Waller's horse at the ford"),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot at the ford"),
         ]),
         battalia(k, "The bridge guard", "Colonel Ralph Weldon", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel Weldon's Kentish Regiment"),
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The Tower Hamlets Trained Bands"),
         ]),
         battalia(k, "The rest of the army, on the high ground", "The reserve's commander", CAV, [
             u(f"{k}-horse", "Waller's horse (1)"),
             u(f"{k}-horse", "Waller's horse (2)"),
             u(f"{k}-horse", "Waller's horse (3)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Waller's foot", sleeves=3),
             u(f"{k}-light-gun", "Guns on the hill"),
         ])],
        period="1644", flag=PARLIAMENT,
        notes=["Waller led the column over the ford himself; its battalia commander stands for him, for Waller to "
               "give it orders as the army's commander.",
               "Only part of each army was engaged, as Wikipedia says; the rest of Waller's stands on the hill "
               "beyond the river."])
    return battle(
        "cropredy-bridge", "Cropredy Bridge", "29 June 1644", ["Battle of Cropredy Bridge"],
        art("/art/gardiner-cropredy-campaign-map-960.jpg", "Movements in the campaign of Cropredy Bridge", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "456_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_(11182868314).jpg"),
        {R: "Charles I", P: "Sir William Waller"},
        "With Rupert gone north, the king slipped out of Oxford between the armies of Essex and Waller, who "
        "quarrelled and split up, Essex going west and Waller following the king. At the end of June the two "
        "armies marched north up either bank of the Cherwell, in sight of each other. When the king hurried his "
        "van on to cut off reinforcements coming to Waller, a gap opened, and Waller sent Middleton over Cropredy "
        "Bridge to cut off the Royalist rear while he himself crossed Slat Mill Ford to the south. The Earl of "
        "Cleveland's brigade charged Middleton's column, and the Earl of Northampton's drove Waller back over the "
        "ford; with the King's Lifeguard come back to help, Cleveland charged again and drove Middleton back over "
        "the bridge, taking eleven guns. Waller's army, beaten and unpaid, melted away by desertion, and the king "
        "was free to follow Essex into Cornwall.",
        [royalist, waller])


# ─── Montrose's war, 1644-45 ──────────────────────────────────────────────────────────────────────────────────

CV = "Covenanter"
MONTROSE = "James Graham, Marquis of Montrose (Command Rating 10)"
MACCOLLA = "Alasdair MacColla (Command Rating 9)"
CAV7 = "Cavalry Commander, Command Rating 7"
HOME_NOTE = ("The Covenanters fighting at home are on the book's Home Front list, which makes half their horse "
             "and half their pike blocks Freshly Raised: which ones are ours.")


def tippermuir():
    k = "tkm4"
    royalist = force(
        "tippermuir-royalist", "montrose-1644", "Montrose's Army", R,
        "The army Montrose had found in Atholl a few days before: Alasdair MacColla's Irish Brigade, three "
        "regiments of veterans so short of powder that each man was said to have a single round, and Highland "
        "levies, some of whom had been called out to fight against him. Drawn up in a long thin line to outflank "
        "the enemy, it fired one volley and charged.",
        "An Irish regiment of about 600 is a pike block with its two units of musketeers, and about 400 "
        "Highlanders a unit of Clansmen.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The left", "Lord Kilpont", INF, [
            u(f"{k}-clansmen", "Lord Kilpont's Perthshire levies"),
            u(f"{k}-clansmen", "The MacDonalds of Keppoch"),
        ]),
         battalia(k, "The Irish Brigade, in the centre", "Alasdair MacColla", MACCOLLA, [
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "Thomas Laghtnan's Regiment"),
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "Manus O'Cahan's Regiment"),
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "James MacDonnell's Regiment"),
             u(f"{k}-bodyguard", "MacColla's Bodyguard"),
             u(f"{k}-clansmen", "The Badenoch men, behind the Irish"),
         ]),
         battalia(k, "The right", "Under Montrose himself", INF, [
             u(f"{k}-clansmen", "Patrick Graham of Inchbrakie's Regiment"),
             u(f"{k}-clansmen", "The Athollmen"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Montrose commanded the right himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "Wikipedia's order of battle has no Royalist horse, though its infobox gives Montrose 150: the "
               "army has none here."])
    k = "tksc"
    covenanter = force(
        "tippermuir-covenanter", "scots-covenanter", "Lord Elcho's Army", CV,
        "The army the Committee of Estates scraped together to hold Perth while its best troops were in England: "
        "two small regiments of inexperienced regulars, levies called out four days before, the Perth Trained "
        "Bands, and horse, the 'cream of the army', on the wings. Its skirmishers were driven in by the Irish, "
        "and the charge that followed broke the whole army.",
        "A regiment of about 500 foot is a pike block with its two units of musketeers, and about 200 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Lord Elcho"),
        [battalia(k, "The right wing of horse", "Under Elcho himself", CAV7, [
            u(f"{k}-cavalry", "Lord Drummond's Regiment of Horse", "raw-cavalry"),
            u(f"{k}-cavalry", "Lord Elcho's horse"),
        ]),
         battalia(k, "The foot in the centre", "Earl of Tullibardine", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Tullibardine's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Elcho's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Dundee and Forfarshire levies", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Perth Trained Bands", pike_opts=("raw-pike",)),
             u(f"{k}-light-gun", "The frame guns (1)"),
             u(f"{k}-light-gun", "The frame guns (2)"),
         ]),
         battalia(k, "The left wing of horse", "Sir James Scott of Rossie", CAV7, [
             u(f"{k}-cavalry", "Sir James Scott of Rossie's Regiment of Horse"),
             u(f"{k}-cavalry", "More horse of the left wing", "raw-cavalry"),
         ])],
        period="home", flag=COVENANT,
        notes=["Elcho commanded the right wing himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.", HOME_NOTE,
               "How big Elcho's army was is disputed: Royalist accounts give 7,000 foot and 800 horse, modern "
               "historians perhaps 2,000 foot and 400 horse. It is the smaller army here."])
    return battle(
        "tippermuir", "Tippermuir", "1 September 1644", ["Battle of Tippermuir"], None,
        {R: "Marquis of Montrose", CV: "Lord Elcho"},
        "In the summer of 1644 the Marquis of Montrose, come to raise Scotland for the king, met at Blair "
        "Atholl the 2,000 Irish soldiers the Earl of Antrim had sent over under Alasdair "
        "MacColla. With Highland levies gathered on the way, they marched on Perth. The Committee of Estates, its "
        "best troops in England with Leven, hastily raised an army under Lord Elcho to meet them on the open "
        "ground at Tippermuir. When Elcho's skirmishers came forward, the Irish drove them back and charged "
        "after them, and the Highlanders on either flank joined in; the Covenanter army broke almost at once and "
        "was cut down in the flight back to Perth, which opened its gates. It was the first of Montrose's "
        "victories.",
        [royalist, covenanter])


def aberdeen_1644():
    k = "tkm4"
    royalist = force(
        "aberdeen-1644-royalist", "montrose-1644", "Montrose's Army", R,
        "Montrose's army, now only 1,500 foot and 80 horse, the Highland levies having gone home with their "
        "plunder after Tippermuir. Drawn up in a long line under the ridge, it beat off the Covenanter horse on "
        "both wings, O'Cahan's men opening their ranks to let a troop through and shooting it in the back, before "
        "the Irish went up the slope.",
        "An Irish regiment of about 450 is a pike block with its two units of musketeers, and about 40 horse a "
        "small unit of horse.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The left wing", "Colonel James Hay", CAV7, [
            u(f"{k}-cavalry", "Sir Nathaniel Gordon's Horse"),
            u(f"{k}-irish-commanded", "Captain Mortimer's Irish musketeers"),
        ]),
         battalia(k, "The Irish in the centre", "Alasdair MacColla", MACCOLLA, [
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "Thomas Laghtnan's Regiment"),
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "Manus O'Cahan's Regiment"),
             u(f"{k}-irish-pike", "James MacDonnell's Regiment, pikes"),
             u(f"{k}-bodyguard", "MacColla's Bodyguard"),
         ]),
         battalia(k, "The right wing", "Sir William Rollo", CAV7, [
             u(f"{k}-cavalry", "Sir Thomas Ogilvie's Horse"),
             u(f"{k}-irish-musket", "James MacDonnell's Regiment, musketeers (1)"),
             u(f"{k}-irish-musket", "James MacDonnell's Regiment, musketeers (2)"),
             u(f"{k}-clansmen", "The MacDonalds of Keppoch"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["MacDonnell's regiment stood on the right with Rollo, but the list keeps the Irish pikes in one "
               "battalia: its pikes are with the others, and its musketeers with Rollo."])
    k = "tksc"
    covenanter = force(
        "aberdeen-1644-covenanter", "scots-covenanter", "Lord Burleigh's Army", CV,
        "The garrison of Aberdeen, 2,000 foot and 300 horse under Lord Balfour of Burleigh, drawn up on a steep "
        "ridge above the How Burn, with musketeers in the Justice Mills on its right. Its horse attacked on both "
        "wings and were beaten off; the Aberdeen militia broke before the Irish charge and fled into the town, and "
        "Burleigh's own Fife regiment, trying to get away to the south, was cut to pieces.",
        "A regiment of about 500 foot is a pike block with its two units of musketeers, and about 60 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Lord Balfour of Burleigh"),
        [battalia(k, "The fencible horse on the left", "Lord Fraser", CAV7, [
            u(f"{k}-cavalry", "Lord Fraser's fencibles", "raw-cavalry"),
            u(f"{k}-cavalry", "Lord Crichton's fencibles", "raw-cavalry"),
        ]),
         battalia(k, "The foot on the ridge", "Under Burleigh himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Balfour of Burleigh's Fife Regiment", musket_opts=("standard-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Forbes' Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Aberdeen Militia", pike_opts=("raw-pike",)),
             u(f"{k}-musket", "The Aberdeenshire Fencibles"),
             u(f"{k}-light-gun", "The field guns"),
         ]),
         battalia(k, "The regular horse on the right", "Sir William Forbes of Craigievar", CAV7, [
             u(f"{k}-cavalry", "Sir William Forbes of Craigievar's troop"),
             u(f"{k}-cavalry", "Captain Alexander Keith's troop"),
             u(f"{k}-cavalry", "Lord Lewis Gordon's troop", "raw-cavalry"),
             u(f"{k}-commanded", "The musketeers in the Justice Mills"),
         ])],
        period="home", flag=COVENANT,
        notes=["Burleigh commanded the foot himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.", HOME_NOTE])
    return battle(
        "aberdeen-1644", "Aberdeen", "13 September 1644", ["Battle of Aberdeen (1644)"],
        art("/art/gardiner-aberdeen-1644-map-960.jpg", "The Battle of Aberdeen", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "Map_of_the_Battle_of_Aberdeen,_1644.jpg"),
        {R: "Marquis of Montrose", CV: "Lord Balfour of Burleigh"},
        "After Tippermuir most of Montrose's Highlanders went home, and with his Irish and a few horse he marched "
        "north-east on Aberdeen, held for the Covenant by Lord Balfour of Burleigh. Montrose sent a drummer under "
        "a flag of truce to demand the town's surrender; on his way back the drummer was shot dead by a trooper, "
        "and Montrose, enraged, promised his men the sack of the town. Burleigh's men held a strong ridge above "
        "the How Burn, but their horse were beaten off on both wings, and after a long firefight at the top of "
        "the ridge the Irish charge broke the Aberdeen militia. The Royalists followed the fugitives into the "
        "town, and for days killed and plundered there, a sack that turned much of the north-east against "
        "Montrose.",
        [royalist, covenanter])


def inverlochy():
    k = "tkm5"
    royalist = force(
        "inverlochy-royalist", "montrose-1645", "Montrose's Army", R,
        "Montrose's army after its winter march round the mountains, 36 miles in 36 hours through snow: the Irish "
        "Brigade, about 800 strong, Highland levies of the MacDonalds and Camerons, and fifty horse. Drawn up two "
        "lines deep on the slopes of Ben Nevis, the Irish on the wings and the clansmen in the centre, it charged "
        "down on Argyll's army at dawn.",
        "An Irish regiment of about 200 is a unit of musketeers, and about 250 clansmen a unit of Clansmen.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The Irish on the left", "Alasdair MacColla", MACCOLLA, [
            u(f"{k}-irish-pike", "Thomas Laghtnan's Regiment, pikes"),
            u(f"{k}-irish-musket", "Thomas Laghtnan's Regiment, musketeers"),
            u(f"{k}-irish-pike", "James McDonnell's Regiment, pikes", "small-irish-pike"),
            u(f"{k}-irish-musket", "James McDonnell's Regiment, musketeers", "small-irish-musket"),
            u(f"{k}-bodyguard", "MacColla's Bodyguard"),
        ]),
         battalia(k, "The clansmen in the centre", "Under Montrose himself", INF, [
             u(f"{k}-clansmen", "The MacDonalds"),
             u(f"{k}-clansmen", "The Camerons and other clans"),
             u(f"{k}-clansmen", "Patrick Graham of Inchbrakie's Regiment"),
             u(f"{k}-cavalry", "Sir Thomas Ogilvie's Horse, with the Royal Standard"),
         ]),
         battalia(k, "The Irish on the right", "Manus O'Cahan", INF, [
             u(f"{k}-irish-musket", "Manus O'Cahan's Regiment (1)", "small-irish-musket"),
             u(f"{k}-irish-musket", "Manus O'Cahan's Regiment (2)", "small-irish-musket"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Montrose commanded the clansmen in the centre himself; its battalia commander stands for him, for "
               "him to give it orders as the army's commander.",
               "The list keeps the Irish pikes in one battalia, so O'Cahan's regiment on the right is musketeers "
               "only, as the list allows."])
    k = "tksc"
    covenanter = force(
        "inverlochy-covenanter", "scots-covenanter", "The Marquess of Argyll's Army", CV,
        "Argyll's army, camped below Inverlochy Castle: his own regiment, eight companies of Lowland foot sent by "
        "Baillie, and a large levy of Campbell clansmen, many of them veterans of the wars in England and Ireland. "
        "Left by Argyll, who watched from his galley on the loch, under Campbell of Auchinbreck, it broke before "
        "the Royalist charge, and the Campbells were slaughtered as they fled.",
        "A regiment of about 500 foot is a pike block with its two units of musketeers, and about 330 clansmen "
        "a unit of Highlanders.",
        (f"{k}-overall", ROLLED, "Sir Duncan Campbell of Auchinbreck"),
        [battalia(k, "The left, at Inverlochy Castle", "The castle's commander", INF, [
            u(f"{k}-commanded", "The 200 musketeers in the castle"),
        ]),
         battalia(k, "The line", "Under Auchinbreck himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lt-Col Laghlan Roughe's Battalion", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Marquess of Argyll's Regiment", musket_opts=("standard-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Lt-Col John Cockburn's Battalion", pike_opts=("raw-pike",)),
         ]),
         battalia(k, "The reserve", "The lairds of Lochnell and Rarra", INF, [
             u(f"{k}-highlanders", "The Campbell levies (1)"),
             u(f"{k}-highlanders", "The Campbell levies (2)"),
             u(f"{k}-highlanders", "The Campbell levies (3)"),
             u(f"{k}-light-gun", "The two light guns"),
         ])],
        period="home", flag=COVENANT,
        notes=["Auchinbreck commanded the line himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "Argyll had hurt his arm in a fall and watched from his galley: he is not on the field.", HOME_NOTE])
    return battle(
        "inverlochy", "Inverlochy", "2 February 1645", ["Battle of Inverlochy (1645)"],
        art("/art/dy-cameron-inverlochy-960.jpg", "Inverlochy", "D. Y. Cameron", None, C + "Inverlochy_-_DPLA_-_10cab82e6c549fdf3ad1ac5c3f5fd0f8.jpg"),
        {R: "Marquis of Montrose", CV: "Sir Duncan Campbell of Auchinbreck"},
        "Over the winter of 1644 Montrose and MacColla burned and plundered the lands of Argyll himself, and at the end of "
        "January found themselves trapped in the Great Glen, with Seaforth's levies at Inverness to the north and "
        "Argyll's army at Inverlochy to the south. Montrose turned on Argyll by a flank march through the "
        "mountains, up Glen Roy and over the snow, and came out on the slopes of Ben Nevis above Inverlochy, "
        "where Argyll's men thought him thirty miles away. At dawn on Candlemas Day the Royalists charged; the "
        "Lowland foot on the flanks broke, then the centre, and the Campbells, with the loch behind them, were "
        "cut down in hundreds. Auchinbreck was killed, and Argyll escaped in his galley.",
        [royalist, covenanter])


def auldearn():
    k = "tkm5"
    royalist = force(
        "auldearn-royalist", "montrose-1645", "Montrose's Army", R,
        "Montrose's army, caught in camp at Auldearn by Urry's dawn advance and warned only by Covenanters "
        "clearing their muskets. MacColla held the enclosures in front of the village with the Royal Standard "
        "flying, to draw Urry on, while the rest of the army waited in a hollow on his left: two Irish regiments, "
        "Gordon foot and Lord Aboyne's Gordon horse.",
        "About 250 foot or 100 horse are a unit.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "MacColla's men in the enclosures", "Alasdair MacColla", MACCOLLA, [
            u(f"{k}-irish-pike", "MacColla's Irish regiment, pikes"),
            u(f"{k}-irish-musket", "MacColla's Irish regiment, musketeers"),
            u(f"{k}-bodyguard", "MacColla's Bodyguard"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Gordon foot with MacColla", sleeves=1),
        ]),
         battalia(k, "The main body, in the hollow", "Under Montrose himself", INF, [
             u(f"{k}-irish-musket", "The Irish regiments in the hollow"),
             u(f"{k}-musket", "The Gordon foot in the hollow"),
             u(f"{k}-clansmen", "The clansmen in the hollow"),
         ]),
         battalia(k, "The Gordon horse", "Lord Lewis Gordon", "Lord Lewis Gordon (Command Rating 9)", [
             u(f"{k}-gordon-horse", "Lord Aboyne's horse"),
             u(f"{k}-gordon-horse", "Lord Lewis Gordon's horse"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Montrose commanded the main body himself; its battalia commander stands for him, for him to give "
               "it orders as the army's commander.",
               "Lord Aboyne led the Gordon horse with his younger brother Lord Lewis Gordon, who is its commander "
               "here, as the book has him."])
    k = "tksc"
    covenanter = force(
        "auldearn-covenanter", "scots-covenanter", "Sir John Urry's Army", CV,
        "The northern army, four regular regiments of foot with the Mackenzies under the Earl of Seaforth, the "
        "Earl of Sutherland's levies and other local men, and 400 horse. It marched through the night to catch "
        "Montrose at dawn, leaving its guns behind, and threw its regulars at MacColla's enclosures; the Gordon "
        "horse came out of the hollow on their flank, and they were destroyed. Only the MacLennans, Seaforth's "
        "standard bearers, stood their ground, and were cut down.",
        "A regiment of about 600 foot is a pike block with its two units of musketeers, about 300 levies a unit "
        "of Highlanders, and about 100 horse a unit of horse.",
        (f"{k}-overall", ROLLED, "Sir John Urry"),
        [battalia(k, "The four regular regiments", "Sir Mungo Campbell of Lawers", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Lawers' Regiment"),
            *regiment(f"{k}-pike", f"{k}-musket", "Loudoun's Regiment"),
            *regiment(f"{k}-pike", f"{k}-musket", "Lothian's Regiment", pike_opts=("raw-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "Buchanan's Regiment", pike_opts=("raw-pike",)),
        ]),
         battalia(k, "The horse", "The horse's commander", CAV7, [
             u(f"{k}-cavalry", "The troop sent round the flank"),
             u(f"{k}-cavalry", "The rest of the horse (1)"),
             u(f"{k}-cavalry", "The rest of the horse (2)", "raw-cavalry"),
             u(f"{k}-cavalry", "The rest of the horse (3)", "raw-cavalry"),
         ]),
         battalia(k, "The levies, in reserve", "Earl of Seaforth", INF, [
             u(f"{k}-highlanders", "The Mackenzies"),
             u(f"{k}-highlanders", "The MacLennans, the Bannermen of Kintail"),
             u(f"{k}-highlanders", "The Earl of Sutherland's levies"),
             u(f"{k}-highlanders", "The other local levies (1)"),
             u(f"{k}-highlanders", "The other local levies (2)"),
         ])],
        period="home", flag=COVENANT,
        notes=["Lawers, killed at the head of his regiment, leads the four regular regiments here; Wikipedia "
               "names no commander for the horse.", HOME_NOTE],
        missing=[("The guns", "left behind to keep the night march quiet")])
    return battle(
        "auldearn", "Auldearn", "9 May 1645", ["Battle of Auldearn"],
        art("/art/gardiner-auldearn-map-960.jpg", "The Battle of Auldearn", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "219_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_-_cropped.jpg", focus="50% 45%"),
        {R: "Marquis of Montrose", CV: "Sir John Urry"},
        "In the spring of 1645 two Covenanter armies took the field against Montrose, Baillie's in the south and "
        "Sir John Urry's in the north. Hearing that Montrose was camped at the hamlet of Auldearn, Urry marched "
        "through the night to surprise him, but some of his men fired their muskets to clear damp powder and gave "
        "the alarm. Montrose put MacColla in the enclosures in front of the village with the Royal Standard, to "
        "make Urry think the whole army was there, and hid the rest in a hollow on his left. Urry's regulars "
        "attacked MacColla, who counter-attacked too soon and was driven back; then Montrose sent in the Gordon "
        "horse, telling them the MacDonalds were winning all the glory, and the Covenanter regiments, attacked "
        "from all sides, broke. The levies fled, and half the forces against Montrose were destroyed.",
        [royalist, covenanter])


def alford():
    k = "tkm5"
    royalist = force(
        "alford-royalist", "montrose-1645", "Montrose's Army", R,
        "Montrose's army without MacColla, who was away recruiting: the Irish under Manus O'Cahan, now fewer than "
        "the Scots, the Gordons' Strathbogie Regiment and other Lowland and Highland foot, and the Gordon horse "
        "on both wings, each with Irish musketeers. Hidden on the reverse slope above the Don, it waited for "
        "Baillie to get across the ford before attacking.",
        "About 300 foot or 150 horse are a unit.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The left wing", "Viscount Aboyne", CAV7, [
            u(f"{k}-cavalry", "Viscount Aboyne's Regiment of Horse (1)"),
            u(f"{k}-cavalry", "Viscount Aboyne's Regiment of Horse (2)"),
            u(f"{k}-irish-musket", "O'Cahan's Irish musketeers"),
        ]),
         battalia(k, "The foot in the centre", "Manus O'Cahan", INF, [
             u(f"{k}-irish-pike", "The Irish Brigade, pikes"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Strathbogie Regiment", ("strathbogie-pike",),
                       ("strathbogie-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Col. William Gordon of Monymore's Regiment", sleeves=1),
             u(f"{k}-clansmen", "Col. James Farquharson of Inverey's Regiment"),
             u(f"{k}-clansmen", "The MacDonells of Glengarry"),
         ]),
         battalia(k, "The right wing", "Lord Gordon", CAV7, [
             u(f"{k}-gordon-horse", "Lord Gordon's Regiment of Horse"),
             u(f"{k}-irish-musket", "Thomas Laghtnan's Regiment"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Aboyne's horse are Cavalry, not Gordon Horse: the list keeps its Gordon Horse in one battalia, "
               "and the Gordon horse fought on both wings.",
               "Lord Gordon, killed leading the charge on the right, has a Cavalry Commander's rating; the book's "
               "Lord Lewis Gordon is his younger brother."])
    k = "tksc"
    covenanter = force(
        "alford-covenanter", "scots-covenanter", "General Baillie's Army", CV,
        "Baillie's army, five regiments of foot, up to a thousand of them local men pressed in just before the "
        "battle, and some 400 horse under the Earl of Balcarres. It was crossing the Don when Montrose attacked: "
        "its horse were routed, and its foot, stretched three ranks deep to cover the flanks, were taken in the "
        "rear by the Gordon horse and broke, losing three-quarters of their number in the flight.",
        "A regiment of about 450 foot is a pike block with its two units of musketeers, and about 80 horse a unit "
        "of horse.",
        (f"{k}-overall", ROLLED, "William Baillie"),
        [battalia(k, "Balcarres' horse", "Earl of Balcarres", CAV7, [
            u(f"{k}-cavalry", "The Earl of Balcarres' Horse"),
            u(f"{k}-cavalry", "Sir William Forbes of Craigievar's Horse", "raw-cavalry"),
            u(f"{k}-cavalry", "John Forbes of Leslie's Horse", "raw-cavalry"),
        ]),
         battalia(k, "The foot", "Under Baillie himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lord Elcho's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Cassilis' Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Callendar's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Glencairn's Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Lanark's Regiment", pike_opts=("raw-pike",)),
         ]),
         battalia(k, "Halkett's horse", "Sir James Halkett", CAV7, [
             u(f"{k}-cavalry", "Sir James Halkett's Horse"),
             u(f"{k}-cavalry", "The Master of Forbes' Horse", "raw-cavalry"),
         ])],
        period="home", flag=COVENANT,
        notes=["Baillie commanded the foot himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.", HOME_NOTE])
    return battle(
        "alford", "Alford", "2 July 1645", ["Battle of Alford"],
        art("/art/gardiner-alford-map-960.jpg", "The Battle of Alford", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "288_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_-_cropped.jpg", focus="50% 55%"),
        {R: "Marquis of Montrose", CV: "William Baillie"},
        "After Auldearn, Baillie followed Montrose through the north-east until, weakened when the Committee "
        "of Estates took 1,200 of his best foot for a second army, he found the Royalists drawn up on high ground above the River Don at Alford. Most of "
        "Montrose's men were hidden on the reverse slope, and Baillie, who perhaps thought he faced only a "
        "rearguard, or was pressed into fighting by the Earl of Balcarres, began to cross the ford. When "
        "Balcarres' horse were over, Lord Gordon's horse attacked them, and with Laghtnan's Irish musketeers "
        "drove them off, while Aboyne routed the rest of the Covenanter horse on the other wing. Baillie's foot, "
        "stretched thin, fought hard until the Gordon horse came back on their flank and rear; they broke, and "
        "were cut down in the pursuit. Lord Gordon was killed, the only great loss on the Royalist side.",
        [royalist, covenanter])


def kilsyth():
    k = "tkm5"
    royalist = force(
        "kilsyth-royalist", "montrose-1645", "Montrose's Army", R,
        "The strongest army Montrose ever led, reinforced by Aboyne's horse and with MacColla back from "
        "recruiting in the west: around 3,000 foot, Irish, Gordon Lowlanders, Athollmen and the western clans, "
        "and up to 600 horse, camped in a hollow by Kilsyth. When the Covenanters began to march across its front "
        "and the fighting broke out unordered, it charged the column.",
        "About 300 foot or 150 horse are a unit.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The western clans, on the left", "The clans' commander", INF, [
            u(f"{k}-clansmen", "The MacLeans in the cottages"),
            u(f"{k}-clansmen", "The MacDonells of Glengarry"),
            u(f"{k}-clansmen", "The other western clans (1)"),
            u(f"{k}-clansmen", "The other western clans (2)"),
        ]),
         battalia(k, "The Irish Brigade", "Alasdair MacColla", MACCOLLA, [
             *regiment(f"{k}-irish-pike", f"{k}-irish-musket", "The Irish Brigade"),
             u(f"{k}-bodyguard", "MacColla's Lifeguard"),
         ]),
         battalia(k, "The Lowland and Atholl foot", "Under Montrose himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Strathbogie Regiment", ("strathbogie-pike",),
                       ("strathbogie-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Col. William Gordon of Monymore's Regiment", sleeves=1),
             u(f"{k}-clansmen", "Col. Patrick Graham of Inchbrakie's Regiment"),
             u(f"{k}-clansmen", "Col. James Farquharson of Inverey's Regiment"),
         ]),
         battalia(k, "The horse", "Viscount Aboyne", CAV7, [
             u(f"{k}-gordon-horse", "Col. Nathaniel Gordon's Regiment"),
             u(f"{k}-gordon-horse", "Viscount Aboyne's Regiment"),
             u(f"{k}-mounted-irish", "Captain John Mortimer's Irish dragoons"),
         ]),
         battalia(k, "Airlie's horse", "Earl of Airlie", CAV7, [
             u(f"{k}-cavalry", "The Earl of Airlie's Regiment"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Montrose kept the Lowland and Atholl foot under his own hand; its battalia commander stands for "
               "him, for him to give it orders as the army's commander.",
               "Airlie's regiment was not a Gordon regiment: it is Cavalry, under the Earl of Airlie himself."],
        missing=[("Viscount Aboyne's Regiment of Dragoons", "the list has no dragoons for Montrose")])
    k = "tksc"
    covenanter = force(
        "kilsyth-covenanter", "scots-covenanter", "General Baillie's Army", CV,
        "Baillie's new army: four regiments of regulars, a battalion made from the remains of three veteran "
        "regiments beaten at Alford and Auldearn, three newly raised regiments of Fife levies who had already "
        "tried to desert, and 800 horse. Overruled by the Committee of Estates, Baillie marched it across the "
        "Royalist front to cut off Montrose's retreat; the column was attacked on the march and destroyed, "
        "perhaps three-quarters of it killed.",
        "A regiment of about 450 foot is a pike block with its two units of musketeers, and about 400 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "William Baillie"),
        [battalia(k, "The horse at the head of the column", "Earl of Balcarres", CAV7, [
            u(f"{k}-cavalry", "The Earl of Balcarres' Regiment"),
            u(f"{k}-cavalry", "Col. Harie Barclay's Regiment", "raw-cavalry"),
        ]),
         battalia(k, "The regulars", "Under Baillie himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Marquess of Argyll's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Crawford-Lindsay's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "Col. Robert Home's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Lauderdale's Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Lt-Col. John Kennedy's Battalion"),
         ]),
         battalia(k, "The Fife levies, at the rear of the column", "The levies' commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Col. James Arnot of Ferny's Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Col. John Henderson of Fordell's Regiment", pike_opts=("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Thomas Morton of Cambo's Regiment", pike_opts=("raw-pike",)),
         ])],
        period="home", flag=COVENANT,
        notes=["Baillie commanded the regulars himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The list makes half the pike blocks Freshly Raised: the three Fife regiments were, and the fourth "
               "is Lauderdale's here, which is our choice.",
               "Baillie's orders had to be approved by the Committee of Estates, who rode with the army: it was "
               "they who ordered the flank march."])
    return battle(
        "kilsyth", "Kilsyth", "15 August 1645", ["Battle of Kilsyth"],
        art("/art/attack-on-montroses-cavalry-kilsyth-960.jpg", "The attack on Montrose's cavalry at Kilsyth", "C. R., in James Grant's British Battles on Land and Sea", "1873", C + "The_attack_on_Montrose's_cavalry.jpg"),
        {R: "Marquis of Montrose", CV: "William Baillie"},
        "With MacColla back from the west and Aboyne's horse returned, Montrose came south over the Forth in "
        "August 1645 to strike at Baillie's army before the Earl of Lanark's levies could join it. Baillie caught "
        "up with him camped in a hollow by Kilsyth and took the high ground above, meaning to wait for Lanark; "
        "but the Committee of Estates riding with him, afraid Montrose would escape, ordered him to march round "
        "the Royalist flank. As the column moved off, fighting broke out along it without orders, Covenanter foot "
        "attacking MacLeans in some cottages and their horse the Royalist horse. Montrose sent in his horse and "
        "Highlanders, then all his foot, and Baillie's army, caught in column, broke and was cut down. For a few "
        "weeks Montrose was master of Scotland, but Naseby had already been lost.",
        [royalist, covenanter])


def philiphaugh():
    k = "tkm5"
    royalist = force(
        "philiphaugh-royalist", "montrose-1645", "Montrose's Army", R,
        "What was left of Montrose's army after the Highlanders and the Gordons had gone home: 500 or 600 Irish "
        "musketeers, a small troop of horse and a few Border recruits, camped at Philiphaugh behind ditches and "
        "hedges lined with musketeers, while Montrose and his officers lodged in Selkirk. The Irish beat off two "
        "attacks before Leslie's flanking wing came in behind them.",
        "About 150 Irish foot are a unit, and about 100 horse a unit of horse.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The Irish behind the hedges", "Manus O'Cahan", INF, [
            u(f"{k}-irish-pike", "The Irish Brigade, pikes", "small-irish-pike"),
            u(f"{k}-irish-musket", "Manus O'Cahan's Regiment (1)"),
            u(f"{k}-irish-musket", "Manus O'Cahan's Regiment (2)"),
            u(f"{k}-irish-commanded", "The musketeers lining the hedges"),
        ]),
         battalia(k, "The horse", "Earl of Crawford", CAV7, [
             u(f"{k}-cavalry", "Montrose's troop of horse"),
             u(f"{k}-lowland-horse", "The Border gentry"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["Montrose was in Selkirk with his officers when the attack began, and reached the field to find "
               "his army in confusion: he should arrive late.",
               "The Earl of Crawford, just made Montrose's Lieutenant General of Horse, commands the horse."])
    k = "tksc"
    covenanter = force(
        "philiphaugh-covenanter", "scots-covenanter", "Sir David Leslie's Army", CV,
        "The horse of Leven's army in England, brought home by David Leslie after Kilsyth with foot from the "
        "garrisons of Newcastle and Berwick: 6,000 horse and dragoons and 1,000 foot. Coming up the valley in the "
        "morning mist, it split in two, one wing attacking the Royalist camp head on and the other going round "
        "its flank.",
        "About 750 horse are a unit of horse, and the foot a pike block with its two units of musketeers.",
        (f"{k}-overall", ROLLED, "Sir David Leslie"),
        [battalia(k, "The wing that attacked head on", "Under Leslie himself", CAV7, [
            u(f"{k}-cavalry", "Leslie's horse (1)", "carbines-cavalry"),
            u(f"{k}-cavalry", "Leslie's horse (2)"),
            u(f"{k}-lancers", "Leslie's lancers"),
            *regiment(f"{k}-pike", f"{k}-musket", "The foot from Newcastle and Berwick", ("reliable-pike",)),
        ]),
         battalia(k, "The flanking wing", "The wing's commander", CAV7, [
             u(f"{k}-cavalry", "The flanking horse (1)"),
             u(f"{k}-cavalry", "The flanking horse (2)"),
             u(f"{k}-cavalry", "The flanking horse (3)"),
             u(f"{k}-lancers", "The flanking lancers"),
             u(f"{k}-dragoons", "The dragoons"),
         ])],
        period="england", flag=COVENANT,
        notes=["Leslie's troopers came from the Scots army in England, so the army is on the book's England list.",
               "Wikipedia has Montrose charge 2,000 Covenanter dragoons; the list allows one unit of dragoons, so "
               "the rest are horse here."])
    return battle(
        "philiphaugh", "Philiphaugh", "13 September 1645", ["Battle of Philiphaugh"],
        art("/art/cattermole-retreat-of-montrose-960.jpg", "The Retreat of Montrose", "George Cattermole", "1852", C + "The_retreat_of_Montrose_(G._Cattermole).jpg"),
        {R: "Marquis of Montrose", CV: "Sir David Leslie"},
        "After Kilsyth Montrose's army melted away: MacColla went west to fight the Campbells, the Highlanders "
        "went home, and the Gordons left in a quarrel. With barely 500 Irish musketeers and a few horse, Montrose "
        "marched for the Borders, hoping for recruits who never came. Meanwhile Sir David Leslie had brought the "
        "horse of Leven's army back from England. On a misty morning he came up the valley of the Ettrick to "
        "Philiphaugh, where the Royalists were camped while Montrose and his officers slept in Selkirk. The Irish "
        "held their hedges against two attacks until Leslie's second wing came round their flank. Montrose "
        "charged with a hundred horse, then was persuaded to cut his way out; the Irish who surrendered on "
        "promise of quarter were massacred with the camp followers. Montrose's year of victories was over.",
        [royalist, covenanter])


# ─── The smaller battles of 1642-44 ───────────────────────────────────────────────────────────────────────────

def powick_bridge():
    k = "tker"
    royalist = force(
        "powick-bridge-royalist", "early-royalist", "Prince Rupert's Horse", R,
        "Rupert's thousand mounted men, sent to cover the convoy of Oxford plate at Worcester, roughly half of "
        "them horse and half dragoons. They were resting in Wick Field, many with their armour off, when the "
        "Parliamentarians came up the lane; the dragoons lined the hedges and fired into them at point-blank "
        "range, and Rupert charged before they could form.",
        "About 250 horse or dragoons are a unit.",
        (f"{k}-overall", "Prince Rupert (Command Rating 9)", "Prince Rupert"),
        [battalia(k, "The horse in Wick Field", "Under Rupert himself", CAV, [
            u(f"{k}-cavalry", "Prince Rupert's horse"),
            u(f"{k}-cavalry", "Prince Maurice's and Wilmot's horse"),
        ]),
         battalia(k, "The dragoons at the hedges", "The dragoons' commander", INF, [
             u(f"{k}-commanded", "The dismounted dragoons in the hedges (1)"),
             u(f"{k}-commanded", "The dismounted dragoons in the hedges (2)"),
         ])],
        flag=ROYAL,
        notes=["Rupert commanded the horse himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The dragoons fought on foot from the hedges: they are the list's Commanded Shot and Dismounted "
               "Dragoons.",
               "Prince Maurice and Henry Wilmot were both wounded in the charge; which troops they led Wikipedia "
               "doesn't say."])
    k = "tkes"
    parliament = force(
        "powick-bridge-parliamentarian", "essex", "Colonel Brown's Detachment", P,
        "About a thousand mounted men sent ahead by Essex to take the Oxford plate: ten troops of horse and five "
        "companies of dragoons. Without scouts out, they rode up a lane only three horses wide into Wick Field; "
        "Sandys's troop in front was shot up by the dragoons and routed by Rupert's charge, Fiennes's men held "
        "their fire as they had been taught and were swept away too, and the dragoons, stuck in the lane behind, "
        "could only hold the bridge for the retreat.",
        "About 250 horse or dragoons are a unit.",
        (f"{k}-overall", ROLLED, "Colonel John Brown"),
        [battalia(k, "The leading troops", "Colonel Edwin Sandys", CAV, [
            u(f"{k}-horse", "Sandys's troops"),
            u(f"{k}-horse", "Nathaniel Fiennes's troops"),
        ]),
         battalia(k, "The rest of the detachment", "Under Brown himself", CAV, [
             u(f"{k}-horse", "The other troops of horse"),
             u(f"{k}-dragoons", "The five companies of dragoons"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Brown led the rest of the detachment behind Sandys; its battalia commander stands for him, for "
               "him to give it orders as the army's commander.",
               "Wikipedia says only that the Parliamentarians had ten troops of horse and five companies of "
               "dragoons; how they divided is ours. The dragoons were stuck in the lane: bring them on last."])
    return battle(
        "powick-bridge", "Powick Bridge", "23 September 1642", ["Battle of Powick Bridge"], None,
        {R: "Prince Rupert", P: "Colonel John Brown"},
        "In September 1642 Sir John Byron's regiment, escorting a convoy of plate given by the University of Oxford "
        "to the king's war chest, took refuge in Worcester. Essex sent Colonel John Brown with a thousand horse and "
        "dragoons to seize it. They waited at Powick, south of the city, not knowing that Prince Rupert had arrived "
        "with a thousand more and was resting his men in a field across the Teme. When Brown advanced, Colonel "
        "Sandys's troop came up a narrow lane into the field and was met by the fire of dragoons lining the "
        "hedges; Rupert charged before the Parliamentarians could form, and they fled, Sandys mortally wounded. The "
        "fugitives' tales of Rupert's men behind them panicked even Essex's Lifeguard. It was the first fight "
        "between the two sides' main field armies.",
        [royalist, parliament])


def braddock_down():
    k = "tkco"
    royalist = force(
        "braddock-down-royalist", "cornish-1643", "Sir Ralph Hopton's Army", R,
        "The Cornish army, newly supplied from three Parliamentarian ships driven into Falmouth by a storm. It "
        "had more foot than Ruthven and two light guns, which Hopton kept hidden for two hours of long-range "
        "musketry; then he brought them out and sent Grenville's Cornish foot to charge.",
        "A Cornish regiment of about 900 foot is a pike block with its musketeers, and about 300 horse a unit of "
        "horse.",
        (f"{k}-overall", "Lord Hopton (Command Rating 9)", "Sir Ralph Hopton"),
        [battalia(k, "Grenville's Cornish foot", "Sir Bevil Grenville", "Sir Bevil Grenville (Command Rating 8)", [
            u(f"{k}-pike", "Grenville's regiment, pikes"), u(f"{k}-musket", "Grenville's regiment, musketeers"),
            u(f"{k}-pike", "The Cornish regiments (1), pikes"), u(f"{k}-musket", "The Cornish regiments (1), musketeers"),
        ]),
         battalia(k, "The rest of the foot and the guns", "The foot's commander", INF, [
             u(f"{k}-pike", "The Cornish regiments (2), pikes"), u(f"{k}-musket", "The Cornish regiments (2), musketeers"),
             u(f"{k}-pike", "The Cornish regiments (3), pikes"), u(f"{k}-musket", "The Cornish regiments (3), musketeers"),
             u(f"{k}-light-gun", "A light gun, kept hidden (1)"),
             u(f"{k}-light-gun", "A light gun, kept hidden (2)"),
         ]),
         battalia(k, "The horse and dragoons", "The horse's commander", "Cavalry Commander, Command Rating 7 (not the Oxford Horse)", [
             u(f"{k}-local-horse", "The Cornish horse"),
             u(f"{k}-dragoons", "The dragoon vanguard"),
         ])],
        flag=ROYAL,
        notes=["Hopton kept his two light guns hidden for the first two hours: keep them off the table until "
               "he attacks."])
    k = "tkwa"
    parliament = force(
        "braddock-down-parliamentarian", "waller", "Colonel Ruthven's Army", P,
        "Parliament's army from Plymouth under the Scots colonel William Ruthven, who would not wait for the Earl "
        "of Stamford's reinforcements and marched out to fight what he took for Hopton's stragglers. Stronger in "
        "horse but drawn from newly raised and untried men, its foot fired one volley at the Cornish and ran, and "
        "1,500 were taken in the pursuit through Liskeard.",
        "A body of about 1,000 foot is a pike block with its two sleeves of musketeers, and about 300 horse a unit "
        "of horse.",
        (f"{k}-overall", ROLLED, "William Ruthven"),
        [battalia(k, "The foot", "Under Ruthven himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Plymouth foot (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Plymouth foot (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Plymouth foot (3)"),
        ]),
         battalia(k, "The horse", "The horse's commander", CAV, [
             u(f"{k}-horse", "Ruthven's horse (1)"),
             u(f"{k}-horse", "Ruthven's horse (2)"),
             u(f"{k}-horse", "Ruthven's horse (3)"),
             u(f"{k}-dragoons", "Ruthven's dragoons"),
         ])],
        period="1643", flag=PARLIAMENT,
        notes=["Ruthven commanded the foot himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The book has no list for Parliament's Plymouth forces; they are on the list for Waller's army of "
               "the west, raised from the same counties later in 1643.",
               "The foot were newly raised and fled after one volley: players may want to make them less steady "
               "than the list allows."])
    return battle(
        "braddock-down", "Braddock Down", "19 January 1643", ["Battle of Braddock Down"], None,
        {R: "Sir Ralph Hopton", P: "William Ruthven"},
        "In January 1643 Sir Ralph Hopton, held back from Devon by Parliament's forces at Plymouth, fell back "
        "across Bodmin Moor, where his luck turned: three Parliamentarian ships, driven into Falmouth by a storm, "
        "gave him food and powder. Colonel William Ruthven, eager for a quick victory, marched out from Plymouth "
        "without waiting for the Earl of Stamford's reinforcements and drew up on Braddock Down, thinking he faced "
        "only Hopton's stragglers. For two hours the armies traded musket fire at long range, while Hopton kept "
        "his two light guns hidden; then he sent Sir Bevil Grenville's Cornish foot charging in. Ruthven's raw "
        "men fired one volley and fled, and 1,500 of them were taken in the pursuit. Cornwall was safe for the "
        "king.",
        [royalist, parliament])


def hopton_heath():
    k = "tkeo"
    royalist = force(
        "hopton-heath-royalist", "early-oxford", "The Earl of Northampton's Force", R,
        "The force the king sent to take Staffordshire, joined at Tamworth by Henry Hastings: 800 horse and 300 "
        "dragoons, with a few guns including a great 29-pounder called Roaring Meg. Hastings's dragoons pushed "
        "back the Parliamentarian flanks, but three charges of horse against the foot in the centre were "
        "beaten off, and Northampton, unhorsed in the second, was killed after refusing quarter.",
        "About 270 horse or 150 dragoons are a unit.",
        (f"{k}-overall", ROLLED, "Earl of Northampton"),
        [battalia(k, "The horse", "Under Northampton himself", CAV, [
            u(f"{k}-cavalry", "Northampton's horse (1)"),
            u(f"{k}-cavalry", "Northampton's horse (2)"),
        ]),
         battalia(k, "Byron's horse", "Sir Thomas Byron", CAV, [
             u(f"{k}-cavalry", "Sir Thomas Byron's horse"),
             u(f"{k}-heavy-gun", "Roaring Meg"),
         ]),
         battalia(k, "Hastings's dragoons", "Henry Hastings", CAV, [
             u(f"{k}-dragoons", "Hastings's dragoons (1)"),
             u(f"{k}-dragoons", "Hastings's dragoons (2)"),
         ])],
        flag=ROYAL,
        notes=["Northampton led the first two charges himself; his battalia commander stands for him, for him "
               "to give it orders as the army's commander. Sir Thomas Byron led the third.",
               "Which horse each of them led, Wikipedia doesn't say."])
    k = "tkes"
    parliament = force(
        "hopton-heath-parliamentarian", "essex", "Gell's and Brereton's Forces", P,
        "The Parliamentarian forces of Derbyshire under Sir John Gell and Cheshire under Sir William Brereton, "
        "come to take Stafford: 700 foot, 400 horse and 300 dragoons, on a ridge on the north-east side of the "
        "heath. Their foot stood against three charges and then pushed the Royalists back, but they left the "
        "field at dusk and eight guns behind them.",
        "About 350 foot are a pike block with its two sleeves of musketeers, and about 200 horse or 150 dragoons "
        "a unit.",
        (f"{k}-overall", ROLLED, "Sir John Gell"),
        [battalia(k, "Gell's Derbyshire men", "Under Gell himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Sir John Gell's foot"),
            u(f"{k}-horse", "Gell's horse"),
            u(f"{k}-dragoons", "Gell's dragoons"),
            u(f"{k}-light-gun", "The guns"),
        ]),
         battalia(k, "Brereton's Cheshire men", "Sir William Brereton", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Brereton's foot"),
             u(f"{k}-horse", "Brereton's horse"),
             u(f"{k}-dragoons", "Brereton's dragoons"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Gell commanded his own Derbyshire men; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The book has no list for the Midland Parliamentarians; they are on the list for Essex's army.",
               "Brereton reached the heath at two in the afternoon, after Gell: both were in line when the "
               "Royalists arrived an hour later."])
    return battle(
        "hopton-heath", "Hopton Heath", "19 March 1643", ["Battle of Hopton Heath"],
        art("/art/cattermole-battle-of-hopton-heath-960.jpg", "The Battle of Hopton Heath", "J. T. Willmore, after George Cattermole", "1852", C + "Battle_of_Hopton_Heath.png"),
        {R: "Earl of Northampton", P: "Sir John Gell and Sir William Brereton"},
        "In March 1643 Sir John Gell and Sir William Brereton joined forces to take Stafford, while the king sent "
        "the Earl of Northampton to hold Staffordshire, joining Henry Hastings's men at Tamworth on the way. The "
        "Parliamentarians took a ridge on Hopton Heath, north-east of the town, and the Royalists came out to "
        "meet them in the afternoon. Hastings's dragoons pushed back the Parliamentarian flanks and the "
        "Royalist guns, among them the great Roaring Meg, did most of the damage; but Northampton's two charges "
        "against the centre were beaten off, and in the second he was thrown from his horse and killed after "
        "refusing quarter. A third charge under Sir Thomas Byron failed too, and Brereton's foot pushed the "
        "Royalists back. At dusk the Parliamentarians left the field. Both sides claimed the victory, but "
        "Stafford stayed in Royalist hands.",
        [royalist, parliament])


def chalgrove_field():
    k = "tkeo"
    royalist = force(
        "chalgrove-field-royalist", "early-oxford", "Prince Rupert's Raiding Force", R,
        "The force Rupert put together in a few hours to raid Essex's quarters: 1,200 horse, 350 dragoons and "
        "500 foot. On its way home from Chinnor with prisoners and plunder it was caught at Chalgrove by the "
        "Parliamentarian horse; the foot were sent on to hold the bridge, the dragoons under Lord Wentworth "
        "lined a great hedge, and Rupert turned and charged, allegedly leaping the hedge himself.",
        "About 300 horse or 175 dragoons are a unit.",
        (f"{k}-overall", "Prince Rupert (Command Rating 9)", "Prince Rupert"),
        [battalia(k, "Rupert's horse", "Under Rupert himself", CAV, [
            u(f"{k}-cavalry", "Prince Rupert's Regiment"),
            u(f"{k}-cavalry", "Rupert's horse (2)"),
            u(f"{k}-cavalry", "Rupert's horse (3)"),
            u(f"{k}-cavalry", "Rupert's horse (4)"),
        ]),
         battalia(k, "The dragoons at the Great Hedge", "Lord Wentworth", CAV, [
             u(f"{k}-dragoons", "Wentworth's dragoons (1)"),
             u(f"{k}-dragoons", "Wentworth's dragoons (2)"),
         ])],
        flag=ROYAL,
        notes=["Rupert commanded the horse himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "Wikipedia names William Legge among Rupert's officers, but not what he led."],
        missing=[("Sir Henry Lunsford's 500 foot", "sent on ahead to secure Chiselhampton bridge")])
    k = "tkes"
    parliament = force(
        "chalgrove-field-parliamentarian", "essex", "The Pursuit from Thame", P,
        "The Parliamentarians who rode after Rupert from Thame: three troops under Major Gunter and John "
        "Hampden that had kept in touch with the raiders, and Colonel Dalbier's 100 dragoons, about 300 men in "
        "all. They fired across the hedge and held for a while against Rupert's charge, then broke; Gunter was "
        "killed and Hampden mortally wounded. Sir Philip Stapleton's 700 came up when it was over.",
        "About 100 horse or dragoons are a unit.",
        (f"{k}-overall", ROLLED, "John Hampden"),
        [battalia(k, "The troops in contact", "Major John Gunter", CAV, [
            u(f"{k}-horse", "Major Gunter's troop"),
            u(f"{k}-horse", "The other two troops"),
            u(f"{k}-dragoons", "Colonel Dalbier's dragoons"),
        ]),
         battalia(k, "Stapleton's force from Thame", "Sir Philip Stapleton", CAV, [
             u(f"{k}-horse", "Stapleton's ad hoc troops (1)"),
             u(f"{k}-horse", "Stapleton's ad hoc troops (2)"),
             u(f"{k}-horse", "Stapleton's ad hoc troops (3)"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Hampden, who held no command here, rode with Gunter's troops; as the man the battle is "
               "remembered for, he is the force's commander.",
               "Stapleton arrived when the fighting was over, as most accounts have it: bring his battalia on "
               "late, or leave it off."])
    return battle(
        "chalgrove-field", "Chalgrove Field", "18 June 1643", ["Battle of Chalgrove Field"],
        art("/art/paget-hampden-mortally-wounded-at-chalgrove-960.jpg", "Hampden mortally wounded at Chalgrove", "Henry Marriott Paget", "c. 1909", C + "Henry_Marriott_Paget_-_Hampden_mortally_wounded_at_Chalgrove.jpg", focus="50% 35%"),
        {R: "Prince Rupert", P: "John Hampden"},
        "In June 1643 Essex's army lay around Thame, its quarters spread out. When a Scots officer, Sir John "
        "Urry, deserted to the king with news of a convoy from London and of Essex's positions, Prince Rupert left "
        "Oxford that afternoon with 2,000 men, surprised the unguarded Parliamentarian quarters at Chinnor at dawn and "
        "turned for home with prisoners and plunder. Parliamentarian horse followed him, with John Hampden among "
        "them, and at Chalgrove Rupert stopped to fight, posting Lord Wentworth's dragoons along a great hedge "
        "and forming his horse in the field. When Colonel Dalbier's dragoons fired on them, Rupert charged, "
        "allegedly leaping the hedge, and the outnumbered Parliamentarians broke. Hampden, twice wounded in the "
        "shoulder, died six days later, and Parliament lost one of its leaders.",
        [royalist, parliament])


def winceby():
    k = "tkno"
    royalist = force(
        "winceby-royalist", "northern-royalist", "Sir William Widdrington's Force", R,
        "The horse and dragoons Newcastle sent from Lincoln under Sir William Widdrington to relieve "
        "Bolingbroke Castle, between 2,500 and 3,000 of them. Its dragoons, dismounted, fired a second volley "
        "into Cromwell's charge; but Savile's division, taken in the flank by Fairfax as it counter-attacked, "
        "fled when an order to about face was heard as an order to retreat, and the rest went after it.",
        "About 400 horse or dragoons are a unit.",
        (f"{k}-overall", ROLLED, "Sir William Widdrington"),
        [battalia(k, "The left", "Sir William Savile", CAV, [
            u(f"{k}-cavalry", "Sir William Savile's division (1)"),
            u(f"{k}-cavalry", "Sir William Savile's division (2)"),
        ]),
         battalia(k, "The centre", "Under Widdrington himself", CAV, [
             u(f"{k}-cavalry", "Widdrington's horse"),
             u(f"{k}-cavalry", "Sir Ingram Hopton's horse"),
             u(f"{k}-commanded", "The dismounted dragoons"),
         ]),
         battalia(k, "The right", "Sir John Henderson", CAV, [
             u(f"{k}-cavalry", "Sir John Henderson's horse (1)"),
             u(f"{k}-cavalry", "Sir John Henderson's horse (2)"),
         ])],
        period="1643", flag=ROYAL,
        notes=["Widdrington commanded the centre himself; its battalia commander stands for him, for him to give "
               "it orders as the army's commander.",
               "The dragoons who fought on foot are the list's Commanded Shotte; Henderson's command of the right "
               "is ours, from his place among the Royalist commanders."])
    k = "tkea"
    parliament = force(
        "winceby-parliamentarian", "eastern-association", "The Earl of Manchester's Army", P,
        "The Eastern Association's horse under Cromwell, with Sir Thomas Fairfax's Yorkshire horse ferried over "
        "from Hull, marching to meet the Royalists with Manchester's foot following behind. Cromwell led the "
        "charge, had his horse shot under him, and came back on a fresh one to take the Royalists in the flank; "
        "Fairfax's horse broke Savile's. The foot never caught up.",
        "About 400 horse are a unit.",
        (f"{k}-overall", ROLLED, "Earl of Manchester"),
        [battalia(k, "Cromwell's horse", "Oliver Cromwell", "Oliver Cromwell (Command Rating 9)", [
            u(f"{k}-ironsides", "Cromwell's own regiment"),
            u(f"{k}-horse", "The Association horse (1)"),
            u(f"{k}-horse", "The Association horse (2)"),
            u(f"{k}-horse", "The Association horse (3)"),
        ]),
         battalia(k, "Fairfax's horse", "Sir Thomas Fairfax", CAV, [
             u(f"{k}-horse", "Sir Thomas Fairfax's horse (1)"),
             u(f"{k}-horse", "Sir Thomas Fairfax's horse (2)"),
             u(f"{k}-horse", "Sir Thomas Fairfax's horse (3)"),
         ]),
         battalia(k, "The foot, following", "Under Manchester himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (2)"),
         ])],
        flag=PARLIAMENT,
        notes=["Manchester came on with the foot; its battalia commander stands for him, for him to give it "
               "orders as the army's commander. The foot moved slower than the horse and never reached the "
               "fight: bring them on late, or leave them off.",
               "Fairfax's Yorkshire horse were not the Association's, but fought in its army: they are "
               "Association Horse here."])
    return battle(
        "winceby", "Winceby", "11 October 1643", ["Battle of Winceby"], None,
        {R: "Sir William Widdrington", P: "Earl of Manchester"},
        "In the autumn of 1643 the Earl of Manchester's Eastern Association army, joined by Sir Thomas Fairfax's "
        "horse from besieged Hull, laid siege to Bolingbroke Castle in Lincolnshire, and the Earl of Newcastle "
        "sent Sir William Widdrington with his horse and dragoons to relieve it. The two forces, about equal in "
        "numbers and all horse, met at Winceby. Cromwell drew the Royalists off a good position with a feigned "
        "retreat, then charged; the Royalist dragoons' second volley shot his horse from under him, but he found "
        "another and came back. Sir William Savile's Royalist division counter-attacked Cromwell's flank and was "
        "itself taken in the flank by Fairfax; mistaking an order to face about for an order to retreat, it fled, "
        "and the rest followed, many caught against a gate at Horncastle. Lincolnshire was secured for "
        "Parliament.",
        [royalist, parliament])


def nantwich():
    k = "tkwm"
    royalist = force(
        "nantwich-royalist", "welsh-marches", "Lord Byron's Army", R,
        "Byron's army besieging Nantwich, its core regiments just back from Ireland. When a thaw flooded the "
        "Weaver it was split in two: the foot and guns at Acton under Colonel Richard Gibson, four regiments in "
        "line with a fifth facing the town, and Byron with 1,800 horse on the far bank, who had to ride round by "
        "another bridge and never broke through to them.",
        "A regiment of about 400 foot is a pike block with its two sleeves of musketeers, and about 450 horse a "
        "unit of horse.",
        (f"{k}-overall", "Lord Byron (Command Rating 8)", "Lord Byron"),
        [battalia(k, "Gibson's foot at Acton", "Colonel Richard Gibson", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Gibson's Regiment", ("tough-fighters-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "Sir Michael Erneley's Regiment", ("tough-fighters-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Henry Warren's Regiment, under George Monck",
                      ("tough-fighters-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "Sir Robert Byron's Regiment"),
            u(f"{k}-medium-gun", "The guns in Acton churchyard"),
        ]),
         battalia(k, "Facing the town", "Sir Fulk Hunke", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Fulk Hunke's Regiment"),
         ]),
         battalia(k, "Byron's horse, across the Weaver", "Under Byron himself", CAV, [
             u(f"{k}-cavalry", "Byron's horse (1)"),
             u(f"{k}-cavalry", "Byron's horse (2)"),
             u(f"{k}-cavalry", "Byron's horse (3)"),
             u(f"{k}-cavalry", "Byron's horse (4)"),
         ])],
        period="byron", flag=ROYAL,
        notes=["Byron and his horse were cut off on the east bank by the flood, and came up behind Fairfax from "
               "the direction of Minshull Vernon: bring them on from Fairfax's left rear, late.",
               "Gibson's, Erneley's and Warren's regiments had come back from Ireland: they have the list's "
               "Tough Fighters. Monck commanded Warren's regiment and was taken prisoner."])
    k = "tkfn"
    parliament = force(
        "nantwich-parliamentarian", "fairfax-northern", "Sir Thomas Fairfax's Army", P,
        "The relief force Sir Thomas Fairfax brought over the Pennines in winter and gathered at Manchester with "
        "Sir William Brereton: 1,800 horse, 500 dragoons, 2,500 foot so ragged that Fairfax reportedly wept to "
        "see them, and some hundreds of cudgellers. It attacked Gibson's line in the rain while two regiments "
        "held off Byron, and Sir George Booth's garrison sallied out of Nantwich into the Royalist rear.",
        "A regiment of about 500 foot is a pike block with its two sleeves of musketeers, and about 450 horse a "
        "unit of horse.",
        (f"{k}-overall", "Sir Thomas Fairfax (Command Rating 8)", "Sir Thomas Fairfax"),
        [battalia(k, "The main body, against Gibson", "Sir William Brereton", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Lancashire foot"),
            *regiment(f"{k}-pike", f"{k}-musket", "Brereton's Cheshire foot"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Manchester foot"),
            u(f"{k}-cudgellers", "The cudgellers", "large-cudgellers"),
            u(f"{k}-dragoons", "The dragoons"),
        ]),
         battalia(k, "The horse that turned the Royalist right", "Colonel William Fairfax", CAV, [
             u(f"{k}-horse", "William Fairfax's horse (1)"),
             u(f"{k}-horse", "William Fairfax's horse (2)"),
             u(f"{k}-horse", "William Fairfax's horse (3)"),
         ]),
         battalia(k, "The rearguard, facing Byron", "Under Fairfax himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The two regiments facing Byron (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The two regiments facing Byron (2)"),
             u(f"{k}-horse", "Sir Thomas Fairfax's own troop"),
         ]),
         battalia(k, "The garrison of Nantwich", "Sir George Booth", INF, [
             u(f"{k}-commanded", "Booth's 600 musketeers"),
         ])],
        flag=PARLIAMENT,
        notes=["Fairfax stayed with the rearguard facing Byron; its battalia commander stands for him, for him "
               "to give it orders as the army's commander. That Brereton led the main body is ours, as are the "
               "names of the foot: Wikipedia names none of Fairfax's regiments.",
               "Booth's musketeers sallied from the town behind the Royalist line: bring them on from there."])
    return battle(
        "nantwich", "Nantwich", "25 January 1644", ["Battle of Nantwich"], None,
        {R: "Lord Byron", P: "Sir Thomas Fairfax"},
        "In the winter of 1643 the king brought regiments home from Ireland to build an army in the north-west, "
        "and Lord Byron led them against Sir William Brereton's Cheshire Parliamentarians, laying siege to "
        "Nantwich. Sir Thomas Fairfax crossed the Pennines in the snow to relieve it. On the eve of his arrival a "
        "sudden thaw flooded the Weaver and swept away the bridge, leaving Byron and his horse on the far bank "
        "from his foot at Acton. Fairfax left two regiments to hold off Byron and attacked the Royalist foot under "
        "Colonel Gibson in the rain. His horse turned their right, Warren's regiment broke in the centre, and "
        "Sir George Booth sallied from the town to take the Royalist guns in Acton churchyard. By evening the "
        "Royalist foot were gone, 1,500 of them prisoners, Colonel George Monck among them, and the king's plan "
        "for a northern army from Ireland was over.",
        [royalist, parliament])


def newbury_1644():
    k = "tklo"
    royalist = force(
        "newbury-1644-royalist", "late-oxford", "The King's Army", R,
        "The Oxford army back from its victory at Lostwithiel, 5,000 foot and 3,500 horse, holding a triangle of "
        "strong points around Newbury while it waited for Rupert. At Speen, Prince Maurice's western troops, "
        "caught foraging, lost the village and their guns to Waller's flank march; the Queen's Regiment and "
        "Blagge's musketeers in the hedges stopped Balfour, Goring's charge threw back Cromwell, and Astley's foot "
        "held Shaw House against Manchester.",
        "A tertia of about 800 foot is a pike block with its two sleeves of musketeers, and about 500 horse a unit "
        "of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "Prince Maurice at Speen", "Prince Maurice", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Maurice's western foot"),
            u(f"{k}-cavalry", "Maurice's horse"),
            u(f"{k}-medium-gun", "The guns at Speen, some taken at Lostwithiel"),
        ]),
         battalia(k, "Lord Astley at Shaw House", "Lord Astley", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Bernard Astley's tertia"),
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel George Lisle's tertia"),
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel Thomas Blagge's tertia"),
         ]),
         battalia(k, "East of Speen", "Colonel Thomas Blagge", INF, [
             u(f"{k}-commanded", "Blagge's musketeers lining the hedges"),
             u(f"{k}-cavalry", "The Queen's Regiment of horse"),
             u(f"{k}-cavalry", "The Earl of Cleveland's brigade"),
         ]),
         battalia(k, "The horse in reserve", "Lord Goring", CAV, [
             u(f"{k}-cavalry", "Goring's brigade", "gallopers-cavalry"),
             u(f"{k}-cavalry", "Lord Wentworth's brigade", "gallopers-cavalry"),
             u(f"{k}-cavalry", "Sir Humphrey Bennett's brigade"),
         ]),
         battalia(k, "The artillery", "Lord Hopton", INF, [
             u(f"{k}-medium-gun", "The army's guns (1)"),
             u(f"{k}-light-gun", "The army's guns (2)"),
         ])],
        flag=ROYAL,
        notes=["The Earl of Brentford was Lord General under the king, and Lord Hopton commanded the artillery.",
               "Cleveland's brigade is with the Queen's Regiment east of Speen, where Balfour beat it; Blagge led "
               "a tertia at Shaw House and the musketeers in the hedges, so his tertia is under Astley here."],
        missing=[("Prince Rupert and the Earl of Northampton", "away in Gloucestershire and at Banbury, rejoining "
                  "the king only after the battle")])
    k = "tkes"
    waller = force(
        "newbury-1644-waller", "essex", "Sir William Waller's Flanking Column", P,
        "The 12,000 men Waller took on a long march round the Royalist position to fall on Speen from the west: "
        "Essex's foot under Skippon, rebuilt after their surrender at Lostwithiel, a brigade of the London "
        "Trained Bands, Balfour's horse and most of the rest. They stormed Speen and took its guns, but Balfour "
        "was checked east of the village and the light failed.",
        "A body of about 1,000 foot is a pike block with its sleeves of musketeers, and about 600 horse a unit of "
        "horse.",
        (f"{k}-overall", ROLLED, "Sir William Waller"),
        [battalia(k, "The foot in the centre", "Philip Skippon", "Philip Skippon (Command Rating 8)", [
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (1)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (2)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (3)", sleeves=3),
            u(f"{k}-medium-gun", "Waller's guns"),
        ]),
         battalia(k, "The London Trained Bands", "Their commander", INF, [
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The London brigade (1)"),
             *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The London brigade (2)"),
         ]),
         battalia(k, "The right wing of horse", "Sir William Balfour", CAV, [
             u(f"{k}-horse", "Balfour's horse (1)"),
             u(f"{k}-horse", "Balfour's horse (2)"),
             u(f"{k}-horse", "Balfour's horse (3)"),
             u(f"{k}-horse", "Balfour's horse (4)"),
         ])],
        period="late", flag=PARLIAMENT,
        notes=["Essex, taken ill, was not on the field; Waller commanded the flanking column, which is on the list "
               "for Essex's army since most of it was his.",
               "Cromwell's Eastern Association horse, on the column's left, are a force of their own."])
    k = "tkea"
    cromwell = force(
        "newbury-1644-cromwell", "eastern-association", "Cromwell's Horse", P,
        "The Eastern Association horse on the left of Waller's column. Uncharacteristically slow into action, "
        "Cromwell's wing was thrown back by Goring's charge.",
        "About 600 horse are a unit.",
        (f"{k}-overall", "Oliver Cromwell (Command Rating 9)", "Oliver Cromwell"),
        [battalia(k, "The left wing of horse", "Under Cromwell himself", CAV, [
            u(f"{k}-ironsides", "Cromwell's own regiment"),
            u(f"{k}-horse", "The Association horse (1)"),
            u(f"{k}-horse", "The Association horse (2)"),
            u(f"{k}-horse", "The Association horse (3)"),
        ])],
        flag=PARLIAMENT,
        notes=["Cromwell's wing marched with Waller's column; it is a force of its own because it was the "
               "Eastern Association's, on the list for Manchester's army."])
    manchester = force(
        "newbury-1644-manchester", "eastern-association", "The Earl of Manchester's Army", P,
        "Manchester's Eastern Association foot, 7,000 of them, left east of Newbury to pin the Royalists at Shaw "
        "House and attack in earnest when they heard Waller's guns. Manchester said he never heard them, and "
        "attacked only just before dark; he was beaten back.",
        "A body of about 1,200 foot is a pike block with its two sleeves of musketeers.",
        (f"{k}-overall", ROLLED, "Earl of Manchester"),
        [battalia(k, "The attack on Shaw House", "Under Manchester himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (3)"),
        ]),
         battalia(k, "The rest of the foot", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (4)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Manchester's foot (5)"),
             u(f"{k}-heavy-gun", "The battery on Clay Hill"),
         ])],
        flag=PARLIAMENT,
        notes=["Manchester led the attack on Shaw House himself; its battalia commander stands for him, for him "
               "to give it orders as the army's commander.",
               "Manchester was to attack when he heard Waller's guns, and attacked only just before dark: hold "
               "him back until late in the game."])
    return battle(
        "newbury-1644", "Second Newbury", "27 October 1644", ["Second Battle of Newbury"],
        art("/art/gardiner-second-newbury-map-960.jpg", "The Second Battle of Newbury, 1644", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "The_second_battle_of_Newbury,_1644_-_map.jpg", focus="50% 50%"),
        {R: "Charles I", P: "Sir William Waller and the Earl of Manchester"},
        "After his victory at Lostwithiel the king marched back east, and at Newbury found three Parliamentarian "
        "armies, Essex's, Waller's and Manchester's, gathered to stop him. He held a triangle of strong points, "
        "Donnington Castle, Shaw House and the village of Speen, and waited for Rupert. With Essex ill, Waller and "
        "Manchester split their forces: Manchester was to pin Shaw House while Waller took 12,000 men on a long "
        "march round to attack Speen from the west, and to attack in earnest when he heard Waller's guns. "
        "Waller's men stormed Speen in the afternoon and drove off Prince Maurice's horse, but were held east of "
        "the village, and Goring threw back Cromwell's wing. Manchester attacked Shaw House only at dusk and was "
        "beaten off. In the night the king slipped away north, and the quarrel among Parliament's generals that "
        "followed led to the New Model Army.",
        [royalist, waller, cromwell, manchester])


# ─── Newburn, Bristol, Gloucester, Lostwithiel, Langport, Rowton Heath, Stow ──────────────────────────────────

E = "English"


def newburn():
    k = "tkcb"
    scots = force(
        "newburn-covenanter", "scots-covenanter-1639", "General Leslie's Army", CV,
        "The Covenanters' army of the Second Bishops' War, some 20,000 strong, led by veterans of the German wars. "
        "At Newburn its artillery commander Alexander Hamilton placed his guns on the high ground north of the "
        "Tyne, where they could fire down on the English defences around the ford while being almost out of "
        "reach; when they had smashed them, the army crossed at low tide.",
        "A regiment of about 1,200 foot is a pike block with its two sleeves of musketeers, and about 300 horse a "
        "unit of horse.",
        (f"{k}-overall", "Lord Leven (Command Rating 9)", "Alexander Leslie"),
        [battalia(k, "Hamilton's batteries on the high ground", "Alexander Hamilton", INF, [
            u(f"{k}-heavy-gun", "Hamilton's guns (1)"),
            u(f"{k}-heavy-gun", "Hamilton's guns (2)"),
            u(f"{k}-medium-gun", "Hamilton's guns (3)"),
            u(f"{k}-commanded", "Musketeers covering the guns"),
        ]),
         battalia(k, "The horse at the ford", "The horse's commander", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "The 300 horse who first tried the ford"),
             u(f"{k}-cavalry", "The Scots horse (2)"),
             u(f"{k}-cavalry", "The Scots horse (3)"),
         ]),
         battalia(k, "The foot", "Under Leslie himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Covenanter foot (1)", ("tough-fighters-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The Covenanter foot (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Covenanter foot (3)"),
         ])],
        flag=COVENANT,
        notes=["Leslie, made Earl of Leven only in 1641, commanded the foot himself; its battalia commander stands "
               "for him, for him to give it orders as the army's commander.",
               "Only part of the Scots army was needed at the ford; Montrose, named among its commanders, had led "
               "its horse over the Tweed."])
    k = "tken"
    english = force(
        "newburn-english", "english-1639", "Lord Conway's Army", E,
        "The part of the king's northern army that Lord Conway could bring to Newburn: 1,000 horse and 2,000 "
        "foot, joined next morning by 2,000 more under Sir Jacob Astley, many of them pressed men from the south, "
        "unpaid and unwilling. Dug in around the ford with only eight light guns, the rest of the artillery "
        "being at Hexham, the foot left their works under the Scots bombardment; the horse charged, did well, and "
        "were driven back.",
        "A body of about 1,000 foot is a pike block with its two sleeves of musketeers, and about 330 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Viscount Conway"),
        [battalia(k, "Lunsford's foot in the works at the ford", "Colonel Thomas Lunsford", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Lunsford's foot (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "Lunsford's foot (2)"),
            u(f"{k}-commanded", "The musketeers in the sconces"),
            u(f"{k}-light-gun", "The eight light guns (1)"),
            u(f"{k}-light-gun", "The eight light guns (2)"),
        ]),
         battalia(k, "Astley's foot", "Sir Jacob Astley", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Astley's foot (1)", ("trained-pike",), ("trained-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Astley's foot (2)"),
         ]),
         battalia(k, "The horse", "Henry Wilmot", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cuirassiers", "The cuirassiers"),
             u(f"{k}-cavalry", "Wilmot's horse (1)"),
             u(f"{k}-cavalry", "Wilmot's horse (2)"),
         ])],
        flag=ROYAL,
        notes=["Wikipedia names Wilmot as the commander of the horse, taken prisoner in the counter-attack; the "
               "rest of their places are ours.",
               "Up to half the commissioned foot may lose Freshly Raised: Astley's first body has, as the men he "
               "had trained."])
    return battle(
        "newburn", "Newburn", "28 August 1640", ["Battle of Newburn"],
        art("/art/passage-of-newburn-ford-960.jpg", "The Passage of Newburn Ford", "in James Grant's British Battles on Land and Sea", "1873", C + "Passage_of_Newburn_Ford.jpg"),
        {CV: "Alexander Leslie", E: "Viscount Conway"},
        "In the Second Bishops' War the Covenanters struck first: in August 1640 Alexander Leslie led some 20,000 "
        "men over the Tweed and marched on Newcastle, the source of London's coal. Lord Conway, commanding the "
        "king's poorly paid and mutinous levies in the north, had too few men to hold both the town and the river, "
        "and with his artillery left at Hexham he tried to stop the Scots at the ford at Newburn. Leslie's gunner "
        "Alexander Hamilton put his guns on the heights above the river, where they pounded the English works "
        "below; after a first attempt by the Scots horse was beaten back, the English foot abandoned their "
        "positions, and the horse's counter-attack, though it began well, was driven off. Conway's army retreated "
        "south, the Scots took Newcastle, and the king, unable to pay for another war, had to call the Long "
        "Parliament.",
        [scots, english])


def bristol_1643():
    k = "tkeo"
    rupert = force(
        "bristol-1643-rupert", "early-oxford", "Prince Rupert's Army", R,
        "The Oxford army's foot that stormed Bristol from the north, three brigades and dragoons. Grandison's "
        "brigade was beaten back from Prior's Hill Fort and Grandison killed, and Belasyse's at Colston's Mount; "
        "but Wentworth's brigade, with Washington's dragoons, found dead ground between two forts, pulled down the "
        "wall with halberds and partisans, and broke into the city.",
        "A brigade of about 1,000 foot is a pike block with its two sleeves of musketeers, and about 600 horse a "
        "unit of horse.",
        (f"{k}-overall", "Prince Rupert (Command Rating 9)", "Prince Rupert"),
        [battalia(k, "Grandison's brigade, at Prior's Hill Fort", "Viscount Grandison", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Grandison's brigade"),
            u(f"{k}-heavy-gun", "The battery facing Prior's Hill Fort"),
        ]),
         battalia(k, "Belasyse's brigade, at Colston's Mount", "Sir John Belasyse", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Belasyse's brigade"),
         ]),
         battalia(k, "Wentworth's brigade, between the forts", "Colonel Henry Wentworth", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Wentworth's brigade"),
             u(f"{k}-storming", "The party that pulled down the wall", "grenades-storming"),
             u(f"{k}-dragoons", "Colonel Henry Washington's dragoons"),
         ]),
         battalia(k, "The horse", "The horse's commander", CAV, [
             u(f"{k}-cavalry", "Colonel Arthur Aston's Regiment"),
             u(f"{k}-cavalry", "The Oxford horse (2)"),
             u(f"{k}-cavalry", "The Oxford horse (3)"),
         ])],
        flag=ROYAL,
        notes=["Rupert rallied Belasyse's men himself, and had his horse killed under him.",
               "Wikipedia gives the Royalists 4,500 horse; the horse here followed Wentworth's brigade into the "
               "city, and the rest stood by."])
    k = "tkco"
    cornish = force(
        "bristol-1643-cornish", "cornish-1643", "Prince Maurice's Cornish", R,
        "The Cornish foot, facing the stronger southern defences, who would have preferred a formal siege. They "
        "attacked at three in the morning, before the signal, in three columns, rolling carts into the ditch to "
        "fill it; it was too deep, and they were driven back with heavy loss, all three column commanders "
        "killed.",
        "Each column is a Cornish pike block with its musketeers.",
        (f"{k}-overall", ROLLED, "Prince Maurice"),
        [battalia(k, "Slanning's column", "Sir Nicholas Slanning", INF, [
            u(f"{k}-pike", "Slanning's column, pikes"), u(f"{k}-musket", "Slanning's column, musketeers"),
            u(f"{k}-storming", "Slanning's men with faggots and ladders", "small-storming"),
        ]),
         battalia(k, "Trevanion's column", "John Trevanion", INF, [
             u(f"{k}-pike", "Trevanion's column, pikes"), u(f"{k}-musket", "Trevanion's column, musketeers"),
             u(f"{k}-storming", "Trevanion's men with faggots and ladders", "small-storming"),
         ]),
         battalia(k, "Buck's column", "Colonel Brutus Buck", INF, [
             u(f"{k}-pike", "Buck's column, pikes"), u(f"{k}-musket", "Buck's column, musketeers"),
             u(f"{k}-medium-gun", "The Cornish guns"),
         ])],
        flag=ROYAL,
        notes=["Hopton, still recovering from the explosion after Lansdown, was not in command: Prince Maurice "
               "led the Cornish, and rolls for his rating.",
               "Rupert sent for the Cornish to reinforce the northern attack late in the day."])
    k = "tkwa"
    garrison = force(
        "bristol-1643-parliamentarian", "waller", "The Garrison of Bristol", P,
        "Bristol's garrison under Colonel Nathaniel Fiennes, 1,500 foot and 300 horse with some poorly armed town "
        "militia, far too few for its five miles of walls and forts. They beat off the Cornish and two of the "
        "northern brigades; when Wentworth's men broke in, Fiennes's horse charged them and shied away from their "
        "fire-pikes, and after two hours' fighting at the Frome Gate Fiennes asked for terms.",
        "About 300 foot or 300 horse are a unit.",
        (f"{k}-overall", ROLLED, "Nathaniel Fiennes"),
        [battalia(k, "The northern forts", "The forts' commander", INF, [
            u(f"{k}-commanded", "The garrison of Prior's Hill Fort"),
            u(f"{k}-commanded", "The garrison of Brandon Hill and Windmill Hill"),
            u(f"{k}-heavy-gun", "The guns of the forts"),
        ]),
         battalia(k, "The inner defences", "The inner defences' commander", INF, [
             u(f"{k}-commanded", "The defenders of the Essex Work and the Frome Gate"),
             u(f"{k}-siege", "The great guns on the walls"),
         ]),
         battalia(k, "The southern defences", "The defences' commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Fiennes's foot"),
             *regiment(f"{k}-pike", f"{k}-musket", "The town militia", sleeves=1),
             u(f"{k}-medium-gun", "The guns facing the Cornish"),
         ]),
         battalia(k, "The horse", "Under Fiennes himself", CAV, [
             u(f"{k}-horse", "Fiennes's horse"),
         ])],
        period="1643", flag=PARLIAMENT,
        notes=["Fiennes led his horse against Wentworth's men himself; its battalia commander stands for him, for "
               "him to give it orders as the army's commander.",
               "Bristol had been the base of Waller's army, and its garrison is on his list. Wikipedia gives it "
               "a hundred guns: the forts' and walls' guns stand for them."])
    return battle(
        "bristol-1643", "Storming of Bristol", "23–26 July 1643", ["Storming of Bristol"],
        art("/art/cattermole-storming-of-bristol-960.jpg", "Prince Rupert at the Storming of Bristol, 1643", "George Cattermole", "1852", C + "Storming_of_Bristol,_1643_(G._Cattermole).jpg"),
        {R: "Prince Rupert", P: "Nathaniel Fiennes"},
        "After Roundway Down had destroyed Waller's army, Bristol, the second city of the kingdom, was left with a "
        "garrison of fewer than 2,000 men under Nathaniel Fiennes. Prince Rupert brought the Oxford army's foot "
        "from the north and Prince Maurice the Cornish from the south, and against the wishes of the Cornish "
        "officers Rupert insisted on an assault. The Cornish attacked too early and were thrown back from the "
        "southern wall with heavy loss, Slanning and Trevanion among the dead; in the north Grandison's and "
        "Belasyse's brigades were repulsed too. But Colonel Wentworth's brigade broke in between two forts, and "
        "after hard fighting in the streets Fiennes surrendered that evening. The king had his port and the "
        "west, at the price of some of his best foot.",
        [rupert, cornish, garrison])


def gloucester_1643():
    k = "tkeo"
    royalist = force(
        "gloucester-1643-royalist", "early-oxford", "The King's Army", R,
        "The army the king brought to Gloucester after Bristol, some 6,000 foot and 2,500 horse, expecting the "
        "city to surrender. Lord Forth's men dug in to the south, Astley's to the east and Vavasour's Welsh and "
        "Herefordshire forces to the north; their guns ran out of powder before they could make a breach, and "
        "their miners were still at work when Essex came.",
        "A body of about 1,200 foot is a pike block with its two sleeves of musketeers, and about 600 horse a "
        "unit of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "Lord Forth's leaguer, south of the city", "Earl of Forth", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot at Gaudy Green (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot at Gaudy Green (2)"),
            u(f"{k}-siege", "The larger guns on Gaudy Green"),
        ]),
         battalia(k, "Astley's lines, east of the city", "Sir Jacob Astley", "Infantry/Artillery Commander, Command Rating 8", [
             *regiment(f"{k}-pike", f"{k}-musket", "Astley's foot"),
             u(f"{k}-medium-gun", "The two 6-pounders opposite the east gate"),
         ]),
         battalia(k, "Vavasour's forces at Kingsholm", "Sir William Vavasour", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Vavasour's Herefordshire and Worcester foot"),
             u(f"{k}-commanded", "The 450 musketeers from Bristol"),
             u(f"{k}-medium-gun", "Vavasour's four guns"),
         ]),
         battalia(k, "The horse", "The horse's commander", CAV, [
             u(f"{k}-cavalry", "The king's horse (1)"),
             u(f"{k}-cavalry", "The king's horse (2)"),
             u(f"{k}-cavalry", "The king's horse (3)"),
             u(f"{k}-cavalry", "The king's horse (4)"),
         ])],
        flag=ROYAL,
        notes=["Lord Forth had overall command of the siege; the king, who came and went, is the army's "
               "commander here.",
               "The siege had no battle: for a game, the garrison's sallies against the Royalist guns and "
               "trenches are the fighting there was."])
    k = "tkes"
    garrison = force(
        "gloucester-1643-parliamentarian", "essex", "The Garrison of Gloucester", P,
        "Colonel Edward Massey's garrison of about 1,500: the Earl of Stamford's regiment, the city's Town "
        "Regiment, a company of trained band, 100 dragoons and a troop of horse, with a dozen guns. It answered "
        "the king's summons insolently, burned its own suburbs, and spent the siege raiding the Royalist trenches "
        "and batteries.",
        "A regiment of about 600 foot is a pike block with its two sleeves of musketeers.",
        (f"{k}-overall", ROLLED, "Edward Massey"),
        [battalia(k, "The garrison", "Under Massey himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Earl of Stamford's Regiment"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Town Regiment"),
            *regiment(f"{k}-tb-pike", f"{k}-tb-musket", "The trained band company", sleeves=1),
            u(f"{k}-light-gun", "The city's guns (1)"),
            u(f"{k}-medium-gun", "The city's guns (2)"),
        ]),
         battalia(k, "The raiding parties", "The raids' commander", INF, [
             u(f"{k}-commanded", "Stamford's musketeers sallying from the north gate"),
             u(f"{k}-dragoons", "The hundred dragoons"),
             u(f"{k}-horse", "The troop of horse"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Massey led the garrison himself; its battalia commander stands for him, for him to give it orders "
               "as the army's commander.",
               "The book has no list for Massey's garrison; it is on the list for Essex's army, which relieved it.",
               "Essex's relief army of 15,000 ended the siege without a battle on 5 September."])
    return battle(
        "gloucester-1643", "Siege of Gloucester", "10 August – 5 September 1643", ["Siege of Gloucester"],
        art("/art/cope-train-bands-setting-out-to-relieve-gloucester-960.jpg", "Sketch for The Setting Out of the Train Bands from London to Raise the Siege of Gloucester", "Charles West Cope", None, C + "Charles_West_Cope_(1811-1890)_-_Sketch_for_'The_Setting_Out_of_the_Train_Bands_from_London_to_Raise_the_Siege_of_Gloucester'_-_WOA_6279_-_Parliamentary_Art_Collection.jpg"),
        {R: "Charles I", P: "Edward Massey"},
        "After taking Bristol the king turned on Gloucester, the last Parliamentarian stronghold in the Severn "
        "valley, expecting it to surrender. The garrison of 1,500 under Colonel Edward Massey refused, burned the "
        "suburbs, and was besieged by an army of 6,000 foot and 2,500 horse. The Royalist guns made a breach but "
        "ran short of powder, attempts to cross the moat were beaten back, and Massey's men raided the trenches "
        "again and again, disabling guns and taking prisoners. The Royalists turned to mining, but before the mine "
        "was ready the Earl of Essex marched from London with 15,000 men, including the London Trained Bands, and "
        "on 5 September the king raised the siege. The race back to London that followed ended at Newbury.",
        [royalist, garrison])


def lostwithiel():
    k = "tkeo"
    royalist = force(
        "lostwithiel-royalist", "early-oxford", "The King's Army", R,
        "The king's Oxford army, joined in Devon by Prince Maurice's western forces and in Cornwall by Sir Richard "
        "Grenville's Cornish, 12,000 foot and 7,000 horse, which had boxed Essex into the peninsula between "
        "Lostwithiel and Fowey. When Essex's foot began to retreat on 31 August, it followed them south through "
        "the hedged fields, and by evening had them surrounded at Castle Dore.",
        "A body of about 1,500 foot is a pike block with its two sleeves of musketeers, and about 700 horse a "
        "unit of horse.",
        (f"{k}-overall", "King Charles I (Command Rating 8)", "Charles I"),
        [battalia(k, "Grenville's Cornish, from the north", "Sir Richard Grenville", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Grenville's Cornish (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "Grenville's Cornish (2)"),
        ]),
         battalia(k, "The Oxford foot", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Oxford foot (3)"),
             u(f"{k}-medium-gun", "The guns"),
         ]),
         battalia(k, "Prince Maurice's western army", "Prince Maurice", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Maurice's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Maurice's foot (2)"),
             u(f"{k}-cavalry", "Maurice's horse"),
         ]),
         battalia(k, "The horse", "The horse's commander", CAV, [
             u(f"{k}-cavalry", "The King's Life Guard", "kings-guard-cavalry"),
             u(f"{k}-cavalry", "The Royalist horse (1)"),
             u(f"{k}-cavalry", "The Royalist horse (2)"),
             u(f"{k}-cavalry", "The Royalist horse (3)"),
         ])],
        flag=ROYAL,
        notes=["Grenville's Cornish of 1644 are on the Oxford army's list, as Maurice's western troops are: the "
               "book's Cornish list is for Hopton's army of 1643.",
               "Lord Goring, sent to St Blazey earlier, commanded the Royalist horse; Wikipedia doesn't say who "
               "led it on 31 August."])
    k = "tkes"
    essex = force(
        "lostwithiel-parliamentarian", "essex", "The Earl of Essex's Army", P,
        "Essex's army, led into Cornwall by the promise of support that never came and trapped there: 6,500 foot "
        "and, until Balfour broke out with them in the night, 3,000 horse. On 31 August its foot retreated south "
        "towards Fowey and the fleet, fighting rearguard actions in the hedged fields; Skippon counter-attacked at "
        "St Veep, the last of the horse charged at four o'clock, and by evening it was surrounded at Castle Dore. "
        "Essex got away, and Skippon surrendered the foot.",
        "A body of about 1,300 foot is a pike block with its sleeves of musketeers, and about 500 horse a unit of "
        "horse.",
        (f"{k}-overall", "The Earl of Essex (Command Rating 8)", "Earl of Essex"),
        [battalia(k, "The foot", "Philip Skippon", "Philip Skippon (Command Rating 8)", [
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (1)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (2)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (3)", sleeves=3),
            u(f"{k}-medium-gun", "The guns"),
        ]),
         battalia(k, "The rearguard", "The rearguard's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Essex's foot (4)", sleeves=3),
             u(f"{k}-commanded", "Musketeers lining the hedges"),
         ]),
         battalia(k, "The horse left behind", "Under Essex himself", CAV, [
             u(f"{k}-lifeguard", "The Earl's Lifeguard"),
             u(f"{k}-horse", "The last of the horse"),
         ])],
        period="late", flag=PARLIAMENT,
        notes=["Essex stayed with the remaining horse; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The second battle, 31 August to 2 September, is the one fought here."],
        missing=[("Sir William Balfour and 2,000 horse", "broke out through the Royalist lines to Plymouth the "
                  "night before")])
    return battle(
        "lostwithiel", "Lostwithiel", "21 August – 2 September 1644", ["Battle of Lostwithiel"],
        art("/art/gardiner-western-campaign-1644-map-960.jpg", "The Western Campaign: the King's and Essex's marches into Cornwall", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "503_of_'History_of_the_Great_Civil_War._1642-1649._(Sixth_series.)'_(11185122303).jpg"),
        {R: "Charles I", P: "Earl of Essex"},
        "In the summer of 1644, instead of following the king, the Earl of Essex marched west into Cornwall, "
        "persuaded by Lord Robartes that the county would rise for Parliament. It did not, and the king, fresh "
        "from beating Waller at Cropredy Bridge, followed him and joined Prince Maurice and Sir Richard Grenville. "
        "Essex fell back on Lostwithiel, hoping to be taken off by the fleet at Fowey, and was slowly surrounded; "
        "on 21 August the Royalists took the high ground around the town. On the night of 30 August Balfour broke "
        "out with the horse, and the next morning the foot began to retreat south, fighting through the hedged "
        "fields until they were surrounded at Castle Dore. Essex escaped, and on 2 September Skippon "
        "surrendered between 5,000 and 6,000 men, the worst defeat Parliament suffered in the war.",
        [royalist, essex])


def langport():
    k = "tklo"
    royalist = force(
        "langport-royalist", "late-oxford", "Lord Goring's Western Army", R,
        "Goring's army, the last the king had in the field after Naseby, holding a ridge east of Langport to "
        "cover the retreat of its guns and baggage. Two light guns covered the lane across the marshy valley, "
        "two raw Welsh regiments held its hedges, and three bodies of horse waited at the top; the rest of the "
        "army, 7,000 in all, had no part in the fight.",
        "A regiment of about 600 foot is a pike block with its two sleeves of musketeers, and about 500 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Lord Goring"),
        [battalia(k, "The Welsh foot in the hedges", "The foot's commander", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Wise's Welsh Regiment"),
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Slaughter's Welsh Regiment"),
            u(f"{k}-light-gun", "The two light guns covering the lane"),
        ]),
         battalia(k, "The horse on the ridge", "Under Goring himself", CAV, [
             u(f"{k}-cavalry", "Goring's Life Guard"),
             u(f"{k}-cavalry", "Goring's Regiment"),
             u(f"{k}-cavalry", "Sir Arthur Slingsby's Regiment"),
         ]),
         battalia(k, "The rest of the army", "The reserve's commander", CAV, [
             u(f"{k}-cavalry", "The western horse (1)"),
             u(f"{k}-cavalry", "The western horse (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The western foot"),
         ])],
        flag=ROYAL,
        notes=["The book has no list for Goring's army; it is on the Late Oxford list, the king's last army.",
               "Wise's and Slaughter's men were raw recruits: the list's Stubborn pikes and musketeers flatter "
               "them.",
               "Goring commanded the horse on the ridge himself; its battalia commander stands for him, for him "
               "to give it orders as the army's commander."],
        missing=[("George Porter's horse", "surprised and destroyed by Massey at Isle Abbots the night before")])
    k = "tknm"
    parliament = force(
        "langport-parliamentarian", "new-model-army", "The New Model Army", P,
        "Fairfax's New Model Army, 10,000 strong, fresh from Naseby. Its guns silenced Goring's two, Rainsborough's "
        "1,500 commanded musketeers cleared the Welsh from the hedges, and two divisions of what had been Cromwell's "
        "Ironsides rode up the lane four abreast and broke the Royalist horse at the top.",
        "About 500 horse or 500 musketeers are a unit, and a regiment of about 1,000 foot a pike block with its "
        "two sleeves of musketeers.",
        (f"{k}-overall", "Sir Thomas Fairfax (Command Rating 9)", "Sir Thomas Fairfax"),
        [battalia(k, "The horse that charged up the lane", "Oliver Cromwell", "Oliver Cromwell (Command Rating 9)", [
            u(f"{k}-ironsides", "Major Bethel's division of Fairfax's Regiment"),
            u(f"{k}-ironsides", "Major Desborough's division of Whalley's Regiment"),
            u(f"{k}-ironsides", "The horse following up the lane"),
        ]),
         battalia(k, "Rainsborough's commanded musketeers", "Colonel Thomas Rainsborough", INF, [
             u(f"{k}-commanded", "Rainsborough's musketeers (1)", "large-commanded"),
             u(f"{k}-commanded", "Rainsborough's musketeers (2)", "large-commanded"),
             u(f"{k}-commanded", "Rainsborough's musketeers (3)"),
         ]),
         battalia(k, "The foot and guns", "Under Fairfax himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The New Model foot (1)"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The New Model foot (2)"),
             u(f"{k}-medium-gun", "The guns that silenced Goring's"),
             u(f"{k}-medium-gun", "More guns"),
         ]),
         battalia(k, "The rest of the horse", "The horse's commander", CAV, [
             u(f"{k}-horse", "The New Model horse (1)"),
             u(f"{k}-horse", "The New Model horse (2)"),
             u(f"{k}-horse", "The New Model horse (3)"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Fairfax kept the foot and guns under his own hand; its battalia commander stands for him, for him "
               "to give it orders as the army's commander.",
               "Cromwell halted the horse at the top of the ridge to re-form before the pursuit."])
    return battle(
        "langport", "Langport", "10 July 1645", ["Battle of Langport"],
        art("/art/gardiner-langport-map-960.jpg", "The operations round Langport, 1645", "Edward Weller, in S. R. Gardiner's History of the Great Civil War", "1886", C + "Map_of_the_operations_round_Langport,_1645.jpg", focus="50% 50%"),
        {R: "Lord Goring", P: "Sir Thomas Fairfax"},
        "After Naseby the New Model Army marched west against Lord Goring's army, the last the king had in the "
        "field, which was besieging Taunton. Goring fell back along the River Yeo, and sent some of his horse "
        "towards Taunton under George Porter, who was surprised and routed. At Langport he took up a strong "
        "rearguard position on a ridge behind a marshy valley, crossed only by a single lane, with two guns "
        "covering it and Welsh foot in the hedges. Fairfax's guns silenced the Royalist guns, 1,500 commanded "
        "musketeers cleared the hedges, and then two divisions of horse charged up the lane four abreast, formed "
        "at the top and broke the Royalist horse. Goring's army dissolved in the flight, many of its men set upon "
        "by the local clubmen, and the west was open to Fairfax.",
        [royalist, parliament])


def rowton_heath():
    k = "tklo"
    langdale = force(
        "rowton-heath-langdale", "late-oxford", "Sir Marmaduke Langdale's Horse", R,
        "The king's horse, 3,000 of them outside Chester under Sir Marmaduke Langdale: his own Northern Horse, "
        "and Sir William Vaughan's brigade. Experienced but worn down and dispirited, they beat off Poyntz's first "
        "attack at Miller's Heath in the morning, then waited six hours for help from Chester that never came, "
        "and were broken at Rowton Heath with Parliamentarian musketeers firing into their rear.",
        "About 500 horse are a unit.",
        (f"{k}-overall", ROLLED, "Sir Marmaduke Langdale"),
        [battalia(k, "The Northern Horse", "Under Langdale himself", CAV, [
            u(f"{k}-cavalry", "The Northern Horse (1)", "gallopers-cavalry"),
            u(f"{k}-cavalry", "The Northern Horse (2)", "gallopers-cavalry"),
            u(f"{k}-dragoons", "The dragoons who lined the hedges at Miller's Heath"),
        ]),
         battalia(k, "Vaughan's brigade", "Sir William Vaughan", CAV, [
             u(f"{k}-cavalry", "Sir William Vaughan's brigade (1)"),
             u(f"{k}-cavalry", "Sir William Vaughan's brigade (2)"),
         ])],
        flag=ROYAL,
        notes=["Langdale commanded the Northern Horse himself; its battalia commander stands for him, for him to "
               "give it orders as the army's commander."])
    gerard = force(
        "rowton-heath-gerard", "late-oxford", "Lord Gerard's Sortie from Chester", R,
        "The force that went out of Chester to help Langdale: Lord Gerard's brigade, the King's Life Guard under "
        "Lord Bernard Stewart, and 500 foot. It was stopped on Hoole Heath by a smaller Parliamentarian "
        "detachment, Stewart was killed, and it never reached Langdale. The king watched from the walls.",
        "About 500 horse or foot are a unit.",
        (f"{k}-overall", ROLLED, "Lord Gerard"),
        [battalia(k, "Gerard's brigade", "Under Gerard himself", CAV, [
            u(f"{k}-cavalry", "Lord Gerard's brigade"),
            u(f"{k}-cavalry", "The King's Life Guard", "kings-guard-cavalry"),
        ]),
         battalia(k, "The foot from Chester", "The foot's commander", INF, [
             u(f"{k}-commanded", "The 500 foot", "large-commanded"),
         ])],
        flag=ROYAL,
        notes=["Gerard's sortie and Langdale's horse never met: fight its clash on Hoole Heath as a side action, "
               "or bring it on to Rowton Heath only if it gets past."])
    k = "tknm"
    parliament = force(
        "rowton-heath-parliamentarian", "new-model-army", "Sydnam Poyntz's Army", P,
        "The Northern Association's horse under Sydnam Poyntz, 3,000 of them, sent to follow the king, joined in "
        "the afternoon by 350 horse and 400 musketeers from the siege of Chester under Colonels Michael Jones and "
        "John Booth. Its musketeers opened the attack with a volley and then fired into the Royalist rear as "
        "Poyntz's horse went round their flanks.",
        "About 500 horse or 400 musketeers are a unit.",
        (f"{k}-overall", ROLLED, "Sydnam Poyntz"),
        [battalia(k, "Poyntz's horse", "Under Poyntz himself", CAV, [
            u(f"{k}-horse", "Poyntz's horse (1)"),
            u(f"{k}-horse", "Poyntz's horse (2)"),
            u(f"{k}-horse", "Poyntz's horse (3)"),
            u(f"{k}-horse", "Poyntz's horse (4)"),
            u(f"{k}-horse", "Poyntz's horse (5)"),
            u(f"{k}-horse", "Poyntz's horse (6)"),
        ]),
         battalia(k, "The force from the siege of Chester", "Colonel Michael Jones", CAV, [
             u(f"{k}-horse", "Jones's and Booth's horse"),
             u(f"{k}-commanded", "The 400 musketeers"),
         ]),
         battalia(k, "The detachment on Hoole Heath", "The detachment's commander", CAV, [
             u(f"{k}-horse", "The 200 horse sent against Gerard"),
             u(f"{k}-commanded", "The 200 foot sent against Gerard"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Poyntz's Northern Association horse are on the New Model Army's list, as the book has none for "
               "them.",
               "Jones and Booth came up in the afternoon: bring them on for the fight at Rowton Heath."])
    return battle(
        "rowton-heath", "Rowton Heath", "24 September 1645", ["Battle of Rowton Heath"], None,
        {R: "Sir Marmaduke Langdale", P: "Sydnam Poyntz"},
        "After Naseby the king tried to reach Montrose in Scotland, and in September turned instead to save "
        "Chester, his last port for Ireland, where the Parliamentarian besiegers had broken into the suburbs. He "
        "rode into the city with part of his horse, while Langdale with 3,000 more crossed the Dee to take the "
        "besiegers from behind. But Sydnam Poyntz's horse, which had been following the king, came up from "
        "Whitchurch. Langdale beat off his first attack at Miller's Heath in the morning and sent for help; none "
        "came for six hours, while the besiegers sent Poyntz horse and musketeers. A sortie from Chester was "
        "stopped on Hoole Heath, and in the afternoon Poyntz attacked Langdale at Rowton Heath, outflanked him, "
        "and broke him, with the musketeers firing into the Royalist rear. The king, who watched from the city "
        "walls, left Chester the next day.",
        [langdale, gerard, parliament])


def stow_on_the_wold():
    k = "tklo"
    royalist = force(
        "stow-on-the-wold-royalist", "late-oxford", "Lord Astley's Army", R,
        "The last Royalist field army, 3,000 men gathered from the garrisons of the West Midlands to relieve "
        "Oxford, more than half of them 'reformado' officers whose regiments no longer existed. Astley "
        "outmanoeuvred Morgan and got as far as Donnington, where, surrounded, he made his last stand on a low "
        "hill and fought a running retreat into the streets of Stow before it surrendered.",
        "About 750 foot are a pike block with its two sleeves of musketeers, and about 250 horse a unit of horse.",
        (f"{k}-overall", "Lord Jacob Astley (Command Rating 9)", "Lord Astley"),
        [battalia(k, "The foot on the hill", "Sir Charles Lucas", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The garrison foot (1)", ("tough-fighters-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "The garrison foot (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The garrison foot (3)"),
        ]),
         battalia(k, "The rearguard", "Richard Mustoe", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The rearguard's foot"),
             u(f"{k}-cavalry", "The horse (1)"),
             u(f"{k}-cavalry", "The horse (2)"),
         ])],
        flag=ROYAL,
        notes=["Sir Charles Lucas, taken with Astley, leads the foot here; Wikipedia gives him no command.",
               "The book's Tough Fighters stand for the reformado officers who filled the ranks."])
    k = "tknm"
    parliament = force(
        "stow-on-the-wold-parliamentarian", "new-model-army", "Morgan's, Birch's and Brereton's Forces", P,
        "The Parliamentarian garrisons that closed on Astley: Colonel Thomas Morgan's from Gloucester, Colonel "
        "John Birch's from Hereford, and Sir William Brereton's army, freed by the fall of Chester. Morgan "
        "attacked two hours before dawn with 200 firelocks and 400 horse and was twice beaten back; then Birch "
        "charged home in front, his horse shot under him, and the Royalist ring broke.",
        "About 400 horse or 400 foot are a unit, and a body of about 800 foot a pike block with its two sleeves "
        "of musketeers.",
        (f"{k}-overall", ROLLED, "Sir William Brereton"),
        [battalia(k, "Morgan's force, in the rear", "Colonel Thomas Morgan", CAV, [
            u(f"{k}-commanded", "Morgan's 200 firelocks", "firelocks-commanded"),
            u(f"{k}-horse", "Morgan's horse"),
        ]),
         battalia(k, "Birch's force, in front", "Colonel John Birch", CAV, [
             u(f"{k}-horse", "Birch's Regiment"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Birch's foot"),
         ]),
         battalia(k, "Brereton's army", "Under Brereton himself", INF, [
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Brereton's foot (1)"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "Brereton's foot (2)"),
         ])],
        period="early", flag=PARLIAMENT,
        notes=["Brereton commanded his own army; its battalia commander stands for him, for him to give it orders "
               "as the army's commander.",
               "The book has no list for Parliament's garrison forces of 1646; they are on the New Model Army's, "
               "their foot Newly Raised and Militia."],
        missing=[("Charles Fleetwood's dragoons", "waiting between Stow and Oxford, who cut down the Royalists "
                  "who broke through")])
    return battle(
        "stow-on-the-wold", "Stow-on-the-Wold", "21 March 1646", ["Battle of Stow-on-the-Wold"], None,
        {R: "Lord Astley", P: "Sir William Brereton"},
        "In the last winter of the war Lord Astley went round the garrisons of the West Midlands to raise an army "
        "to relieve Oxford, and by March 1646 had 3,000 men at Bridgnorth. With Morgan and Birch waiting in the "
        "Cotswolds and Brereton, freed by the fall of Chester, pressing behind, Astley feinted towards Brereton, "
        "then crossed the Avon and slipped past Morgan's flank towards Stow. Morgan harassed his rearguard until "
        "Birch and Brereton came up, and Astley made his last stand on a hill near Donnington. Attacked before "
        "dawn on 21 March, the Royalists twice beat Morgan back, but Birch charged home in front, and they fought "
        "a running retreat into Stow until they surrendered. Sitting on a drum, Astley told his captors that "
        "they had done their work and might go play, unless they fell out among themselves.",
        [royalist, parliament])


# ─── Ireland, 1646-49 ─────────────────────────────────────────────────────────────────────────────────────────

IC = "Confederate"


def benburb():
    k = "tkic"
    irish = force(
        "benburb-confederate", "irish-confederate", "Owen Roe O'Neill's Ulster Army", IC,
        "The Confederates' Ulster army, newly paid and armed with muskets and powder from the Papal Nuncio, "
        "5,000 strong, drawn up on a rise above the Blackwater with no guns at all. It held against Monro's horse, "
        "then advanced and pushed the tired Scots back into a loop of the river at push of pike, its longer pikes "
        "outreaching theirs, until Rory Maguire's foot fired a volley at point-blank range and fell on them with "
        "swords and long knives.",
        "A regiment of about 1,000 foot is a pike block with its two units of musketeers, and about 250 horse a "
        "unit of horse.",
        (f"{k}-overall", "Owen Roe O'Neill (Command Rating 9)", "Owen Roe O'Neill"),
        [battalia(k, "The foot that pushed the Scots back", "Under O'Neill himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Ulster foot (1)", ("reliable-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "The Ulster foot (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Ulster foot (3)"),
        ]),
         battalia(k, "Maguire's foot", "Rory Maguire", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Rory Maguire's foot (1)", ("reliable-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Rory Maguire's foot (2)"),
         ]),
         battalia(k, "The horse", "The horse's commander", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "The Ulster horse (1)"),
             u(f"{k}-cavalry", "The Ulster horse (2)"),
         ])],
        flag=CONFEDERATE,
        notes=["O'Neill commanded the main body of foot himself; its battalia commander stands for him, for him to "
               "give it orders as the army's commander.",
               "The Confederates had no guns at Benburb.",
               "Wikipedia gives no figure for O'Neill's horse; two units are ours."])
    k = "tkas"
    scots = force(
        "benburb-covenanter", "anglo-scots", "Major-General Monro's Army", CV,
        "The Scots army in Ulster with the settlers' regiments: ten regiments of foot, six Scots and four English "
        "or Anglo-Irish, 600 Ulster Protestant horse and six guns, worn out by a march of 24 kilometres to catch "
        "O'Neill. Drawn up with its back to the Blackwater, its guns did little and its horse could not break the "
        "Irish foot; then it was pushed back on itself and broke, and great numbers were cut down or drowned.",
        "A regiment of about 500 foot is a pike block with its two units of musketeers, and about 200 horse a "
        "unit of horse.",
        (f"{k}-overall", "Major-General Robert Monro (Command Rating 8)", "Robert Monro"),
        [battalia(k, "The Scots regiments", "Under Monro himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Scots regiments (1)", ("scots-pike",), ("scots-musket",)),
            *regiment(f"{k}-pike", f"{k}-musket", "The Scots regiments (2)", ("scots-pike",), ("scots-musket",)),
            *regiment(f"{k}-pike", f"{k}-musket", "The Scots regiments (3)", ("scots-pike",), ("scots-musket",)),
            u(f"{k}-medium-gun", "Monro's guns (1)"),
        ]),
         battalia(k, "The English and Anglo-Irish regiments", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The British regiments (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The British regiments (2)"),
             u(f"{k}-light-gun", "Monro's guns (2)"),
         ]),
         battalia(k, "The Ulster horse", "The horse's commander", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-lancers", "The Scots lancers"),
             u(f"{k}-cavalry", "The Ulster Protestant horse (1)"),
             u(f"{k}-cavalry", "The Ulster Protestant horse (2)"),
         ])],
        flag=COVENANT,
        notes=["Monro commanded the Scots regiments himself; its battalia commander stands for him, for him to "
               "give it orders as the army's commander.",
               "The list makes Scots units Bad War and Untested. Monro's men had marched 24 kilometres before the "
               "battle: players may want to begin them Shaken or tired.",
               "Monro had six guns; the list allows three pieces."],
        missing=[("Sir Robert Stewart's Laggan Army", "meant to join Monro, but nearly 30 kilometres away at "
                  "Clogher on the day")])
    return battle(
        "benburb", "Benburb", "5 June 1646", ["Battle of Benburb"],
        art("/art/battle-of-benburb-1877-960.jpg", "Owen Roe O'Neill's charge at Benburb", "in Thomas Clarke Luby's The Story of Ireland", "1877", C + "Painting_of_the_Battle_of_Benburb.jpg"),
        {IC: "Owen Roe O'Neill", CV: "Robert Monro"},
        "The Scots army sent to Ulster after the rising of 1641 had cleared the north-east but could get no "
        "further than mid-Ulster, held by Owen Roe O'Neill's Confederate army. In 1646 Robert Monro marched into "
        "Confederate country with 6,000 men, and O'Neill, a cautious general but just paid and armed by the Papal "
        "Nuncio, chose to fight. Monro forced a long march to catch him at Benburb and drew up with the Blackwater "
        "behind him. His guns and his horse made no impression on the Irish foot, who then advanced and pushed the "
        "exhausted Scots back into a loop of the river until their formation collapsed; a volley at point-blank "
        "range and a charge with swords broke them, and thousands were cut down or drowned. The Scots were never "
        "again a threat to the Confederates, but O'Neill did not follow up his victory.",
        [irish, scots])


def dungans_hill():
    k = "tkas"
    jones = force(
        "dungans-hill-parliamentarian", "anglo-scots", "Colonel Michael Jones's Army", P,
        "Parliament's army from Dublin, 5,000 foot and 1,500 horse, under a former cavalry officer of the English "
        "war. Coming back from relieving Trim, it caught Preston's army strung out in a lane and among tall wheat, "
        "drove off its horse, and then surrounded its foot in a walled field.",
        "A regiment of about 800 foot is a pike block with its two units of musketeers, and about 375 horse a "
        "unit of horse.",
        (f"{k}-overall", "Michael Jones (Command Rating 8)", "Michael Jones"),
        [battalia(k, "The horse", "Under Jones himself", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-cavalry", "Jones's horse (1)", "carbines-cavalry"),
            u(f"{k}-cavalry", "Jones's horse (2)"),
            u(f"{k}-cavalry", "Jones's horse (3)"),
            u(f"{k}-cavalry", "Jones's horse (4)"),
        ]),
         battalia(k, "The foot", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Dublin foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Dublin foot (2)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel Anthony Hungerford's Regiment"),
             u(f"{k}-commanded", "Commanded musketeers"),
         ])],
        flag=PARLIAMENT,
        notes=["Jones led his horse himself; its battalia commander stands for him, for him to give it orders as "
               "the army's commander.",
               "Parliament's Dublin army is on the book's Anglo-Scots list for the Protestant armies in Ireland."])
    k = "tkic"
    preston = force(
        "dungans-hill-confederate", "irish-confederate", "Thomas Preston's Leinster Army", IC,
        "The Confederates' Leinster army, 7,000 foot and 1,000 horse, trained to fight in tercios in the Spanish "
        "manner, under a general who had defended Leuven but had never handled horse in the field. Caught on its "
        "way to Dublin, its horse were trapped in a covered lane and fled, its foot were penned in a walled field "
        "and among wheat taller than a man; only the Highland redshanks broke out to the bog, and the rest were "
        "destroyed.",
        "A tercio of about 1,500 foot is a pike block with its two units of musketeers, and about 250 horse a "
        "unit of horse.",
        (f"{k}-overall", "Thomas Preston (Command Rating 8)", "Thomas Preston"),
        [battalia(k, "The foot in the walled field", "The foot's commander", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Leinster tercios (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Leinster tercios (2)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Leinster tercios (3)"),
            u(f"{k}-medium-gun", "Preston's guns"),
        ]),
         battalia(k, "The foot in the wheat", "The second line's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Leinster tercios (4)"),
             u(f"{k}-redshanks", "MacColla's Highland redshanks"),
         ]),
         battalia(k, "The horse in the lane", "The horse's commander", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "The Leinster horse (1)"),
             u(f"{k}-cavalry", "The Leinster horse (2)"),
             u(f"{k}-cavalry", "The Leinster horse (3)"),
             u(f"{k}-cavalry", "The Leinster horse (4)"),
         ])],
        flag=CONFEDERATE,
        notes=["The redshanks had been brought to Ireland by Alasdair MacColla, but Wikipedia doesn't put him at "
               "Dungan's Hill: they fight without him or his Bodyguard.",
               "Preston put his horse in a narrow lane and much of his foot in wheat over seven feet tall: lay "
               "out the table so they can see little and move less."])
    return battle(
        "dungans-hill", "Dungan's Hill", "8 August 1647", ["Battle of Dungan's Hill"], None,
        {P: "Michael Jones", IC: "Thomas Preston"},
        "By 1647 the Confederates held all Ireland but a few enclaves, and in August Thomas Preston's Leinster "
        "army moved against Dublin while its Parliamentarian garrison under Michael Jones was away relieving Trim. "
        "Jones turned back and caught Preston at Dungan's Hill, near Summerhill. Preston, a veteran of sieges "
        "rather than battles, sent his horse along a narrow lane where they were shot down without reply, and "
        "drew up much of his foot in wheat taller than a man. Jones's horse drove off the Irish cavalry, and the "
        "foot, left alone in a walled field, were surrounded. The Highland redshanks charged through and escaped "
        "to a bog, with Preston and 2,000 or 3,000 more; the rest, who perhaps tried to surrender, were cut down. "
        "Some 3,000 died, and the Leinster army was finished.",
        [jones, preston])


def rathmines():
    k = "tkas"
    jones = force(
        "rathmines-parliamentarian", "anglo-scots", "Colonel Michael Jones's Army", P,
        "The Commonwealth's garrison of Dublin, reinforced from Chester by four regiments under Robert Venables to "
        "4,000 foot and 1,200 horse, nearly all veterans. When Purcell's men came to occupy Baggotrath Castle in "
        "the night, Jones attacked them at dawn and kept going, sending his horse round the flanks of Ormond's "
        "army until it broke.",
        "A regiment of about 800 foot is a pike block with its two units of musketeers, and about 300 horse a "
        "unit of horse.",
        (f"{k}-overall", "Michael Jones (Command Rating 8)", "Michael Jones"),
        [battalia(k, "The foot", "Under Jones himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Dublin regiments (1)"),
            *regiment(f"{k}-pike", f"{k}-musket", "The Dublin regiments (2)"),
            u(f"{k}-commanded", "The party that retook Baggotrath"),
        ]),
         battalia(k, "Venables' regiments from Chester", "Colonel Robert Venables", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Venables' regiments (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Venables' regiments (2)"),
         ]),
         battalia(k, "The horse", "The horse's commander", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "The Dublin horse (1)", "carbines-cavalry"),
             u(f"{k}-cavalry", "The Dublin horse (2)"),
             u(f"{k}-cavalry", "The Dublin horse (3)"),
             u(f"{k}-cavalry", "The Dublin horse (4)"),
         ])],
        flag=COMMONWEALTH,
        notes=["Jones led the foot himself; its battalia commander stands for him, for him to give it orders as "
               "the army's commander.",
               "The Commonwealth's Dublin army is on the book's Anglo-Scots list for the Protestant armies in "
               "Ireland."])
    k = "tkor"
    ormond = force(
        "rathmines-royalist", "ormond", "The Marquess of Ormond's Army", R,
        "The army of Ormond's alliance, Royalists, Protestants of Munster and Confederate Catholics, over 11,000 "
        "men besieging Dublin, though of much poorer quality than Jones's. Purcell's 1,500 sent to Baggotrath "
        "took hours to get there and were scattered at dawn, Vaughan killed with them; then the left of the main "
        "army broke without firing a shot, and only Gifford's regiment stood for a while.",
        "A regiment of about 1,000 foot is a pike block with its two units of musketeers, and about 400 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Marquess of Ormond"),
        [battalia(k, "Purcell's men at Baggotrath", "Major-General Patrick Purcell", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Purcell's foot"),
            u(f"{k}-cavalry", "Vaughan's horse"),
        ]),
         battalia(k, "The left of the main army", "The left's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The alliance foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The alliance foot (2)"),
             u(f"{k}-tories", "Irish irregulars"),
         ]),
         battalia(k, "The main army", "Under Ormond himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel John Gifford's Regiment", ("tough-fighters-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The alliance foot (3)"),
             u(f"{k}-medium-gun", "The artillery train"),
             u(f"{k}-cavalry", "The alliance horse (1)"),
             u(f"{k}-cavalry", "The alliance horse (2)"),
         ]),
         battalia(k, "Armstrong's horse", "Sir Thomas Armstrong", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "Sir Thomas Armstrong's horse (1)"),
             u(f"{k}-cavalry", "Sir Thomas Armstrong's horse (2)"),
         ])],
        flag=ROYAL,
        notes=["Ormond commanded the main army himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "Sir William Vaughan, the list's named commander, was killed with Purcell's men; here his horse are "
               "under Purcell.",
               "Armstrong's horse covered Dillon's retreat to Drogheda."],
        missing=[("Viscount Dillon's 2,500", "investing Dublin from the north side of the Liffey")])
    return battle(
        "rathmines", "Rathmines", "2 August 1649", ["Battle of Rathmines"],
        art("/art/joyce-rathmines-map-960.jpg", "The Battle of Rathmines and Baggotrath, 1649", "Weston St. John Joyce", "1921", C + "Battle_of_Rathmines.jpg", focus="50% 40%"),
        {P: "Michael Jones", R: "Marquess of Ormond"},
        "In 1649 the Marquess of Ormond's alliance of Royalists and Confederates held most of Ireland, and in "
        "July it laid siege to Dublin, Parliament's last foothold, before Cromwell could land there. Michael Jones "
        "held the city with fewer than 3,000 men until Venables brought him four more regiments from Chester. "
        "Hurrying, Ormond sent Major-General Purcell in the night to occupy Baggotrath Castle, from which guns "
        "could command the harbour; Purcell was slow, and Jones attacked him at dawn, scattering his men and "
        "killing Sir William Vaughan. Jones kept going, sent his horse round Ormond's flanks and took the "
        "artillery train, and by midday Ormond's army had broken, the left without firing a shot. On 15 August "
        "Cromwell landed unopposed at Ringsend, and the conquest of Ireland began.",
        [jones, ormond])


def drogheda():
    k = "tknm"
    cromwell = force(
        "drogheda-parliamentarian", "new-model-army", "Cromwell's Army", P,
        "The army Cromwell brought to Ireland, about 12,000 men, with eleven heavy siege guns landed from the sea. "
        "Its batteries opened two breaches near St Mary's church, and at five in the afternoon of 11 September "
        "three regiments stormed them; the eastern attack was thrown back and had to be renewed with two more "
        "regiments over the bodies of the first.",
        "A regiment of about 1,000 foot is a pike block with its three units of musketeers.",
        (f"{k}-overall", "Oliver Cromwell (Command Rating 9)", "Oliver Cromwell"),
        [battalia(k, "The assault on the southern breach", "Colonel Castle", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Castle's Regiment", sleeves=3),
            u(f"{k}-storming", "The storming party at the south breach", "grenades-storming"),
        ]),
         battalia(k, "The assault on the eastern breach", "Colonel John Hewson", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The first wave", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "The second wave (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "The second wave (2)", sleeves=3),
             u(f"{k}-storming", "The storming party at the east breach"),
         ]),
         battalia(k, "The batteries by St Mary's church", "The artillery's commander", INF, [
             u(f"{k}-siege", "The eleven siege guns"),
             u(f"{k}-heavy-gun", "The battery's other guns"),
         ]),
         battalia(k, "The horse north of the Boyne", "The horse's commander", CAV, [
             u(f"{k}-horse", "The screen of horse"),
         ])],
        period="late", flag=COMMONWEALTH,
        notes=["Castle was killed at the southern breach. Hewson led the burning of St Peter's steeple; that he "
               "led the eastern attack is ours."])
    k = "tkor"
    garrison = force(
        "drogheda-royalist", "ormond", "The Garrison of Drogheda", R,
        "Drogheda's garrison under Sir Arthur Aston: 2,221 foot in four regiments, under Colonels Byrne and Wall, "
        "Sir Edmund Verney and Colonel Warren, and about 320 horse, short of powder and hoping for Ormond to come "
        "to their relief. They threw back the first attack on the eastern breach; at the southern breach they "
        "counter-attacked until Colonel Wall was killed.",
        "A regiment of about 550 foot is a pike block with its two units of musketeers, and about 160 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Sir Arthur Aston"),
        [battalia(k, "The southern breach", "Colonel Wall", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Wall's Regiment"),
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Byrne's Regiment"),
        ]),
         battalia(k, "The eastern breach", "Sir Edmund Verney", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Sir Edmund Verney's Regiment"),
             *regiment(f"{k}-pike", f"{k}-musket", "Colonel Warren's Regiment"),
         ]),
         battalia(k, "Millmount Fort", "Under Aston himself", INF, [
             u(f"{k}-commanded", "The men in Millmount Fort"),
             u(f"{k}-medium-gun", "The fort's guns"),
             u(f"{k}-cavalry", "The garrison horse (1)"),
             u(f"{k}-cavalry", "The garrison horse (2)"),
         ])],
        flag=ROYAL,
        notes=["Aston held Millmount Fort himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "Which breach each regiment held, beyond Wall's at the south, is ours."])
    return battle(
        "drogheda", "Siege of Drogheda", "3–11 September 1649", ["Siege of Drogheda"],
        art("/art/cromwell-besieges-drogheda-960.jpg", "Oliver Cromwell besieges Drogheda", "unknown engraver", "17th century", C + "Oliver_Cromwell_besieges_the_Drogheda_in_1649-1650.jpg"),
        {P: "Oliver Cromwell", R: "Sir Arthur Aston"},
        "Cromwell landed at Dublin in August 1649, and needing ports to supply his army through the winter, "
        "marched first on Drogheda, held for Ormond by Sir Arthur Aston with some 2,500 men. His siege guns came "
        "by sea, and by 10 September they had opened two breaches in the old walls near St Mary's church. Aston "
        "refused to surrender, hoping for relief. The next evening Cromwell's regiments stormed both breaches; "
        "the attack in the east was beaten back and renewed, and in the south the defenders gave way when "
        "Colonel Wall was killed. Enraged by his losses, Cromwell forbade his men to spare any in arms. About "
        "2,000 of the garrison were killed, Aston and his men in Millmount Fort after they had surrendered, and "
        "between 700 and 800 civilians with them.",
        [cromwell, garrison])


# ─── 1648-51 ──────────────────────────────────────────────────────────────────────────────────────────────────

SC = "Scottish"
ENGAGER_NOTE = ("The Scots are on the Scots Covenanter list's Engager option, for the armies raised for the Stuarts "
                "in 1648-51, which makes half the pike blocks Freshly Raised: which ones are ours.")


def st_fagans():
    k = "tkcl"
    royalist = force(
        "st-fagans-royalist", "clubmen", "Major-General Laugharne's Army", R,
        "The rising in South Wales led by Parliament's own former officers, Laugharne, Poyer and Powell, angry at "
        "being disbanded unpaid: some 7,500 foot and 500 horse, the core of them old Parliamentarian soldiers and "
        "up to half of them poorly armed and trained countrymen. Drawn up on a wooded ridge, it sent 500 foot "
        "across the stream to surprise Horton, who routed them, and then broke when Bethel's horse got round its "
        "left.",
        "A regiment of about 1,000 foot is a pike block with its musketeers, about 600 countrymen a unit of "
        "Clubmen, and the 500 horse one unit.",
        (f"{k}-overall", "Random Command Rating: 6 on a 1, 7 on 2-5, 8 on a 6", "Major-General Rowland Laugharne"),
        [battalia(k, "Laugharne's old soldiers", "Colonel John Poyer", "'Allied' Commander, Command Rating 9", [
            *regiment(f"{k}-allied-pike", f"{k}-allied-musket", "The old Parliamentarian regiments"),
            u(f"{k}-allied-horse", "Laugharne's horse"),
        ]),
         battalia(k, "The new foot", "Colonel Rice Powell", "Infantry/Artillery Commander, Command Rating 7", [
             u(f"{k}-pike", "The new levies, pikes"), u(f"{k}-musket", "The new levies, musketeers"),
             u(f"{k}-clubmen", "The 500 who crossed the Nant Dowlais"),
             u(f"{k}-clubmen", "The countrymen (1)"),
             u(f"{k}-clubmen", "The countrymen (2)"),
         ]),
         battalia(k, "The rest of the countrymen", "The levies' commander", "Infantry/Artillery Commander, Command Rating 7", [
             u(f"{k}-clubmen", "The countrymen (3)"),
             u(f"{k}-clubmen", "The countrymen (4)"),
             u(f"{k}-clubmen", "The countrymen (5)"),
         ])],
        flag=ROYAL,
        notes=["The book has no list for the Welsh rising of 1648; it is on the Clubmen list, whose 'Allied' "
               "regulars and ill-armed countrymen match Laugharne's army of former Parliamentarian soldiers and "
               "raw levies.",
               "Poyer and Powell were Laugharne's fellow leaders; which part of the army each led is ours."])
    k = "tknm"
    parliament = force(
        "st-fagans-parliamentarian", "new-model-army", "Colonel Horton's Brigade", P,
        "The New Model Army brigade Colonel Thomas Horton brought into South Wales, 3,000 veterans: 1,000 foot in "
        "the centre, and 900 horse and 800 dragoons split between Okey on the left and Barton on the right, with "
        "two small forlorn hopes in front. Its horse routed the first Royalist attack, Okey's dragoons pushed back "
        "both Royalist wings, and Major Bethel's horse charged their left and rear.",
        "A regiment of about 1,000 foot is a pike block with its three units of musketeers, and about 300 horse "
        "or 400 dragoons a unit.",
        (f"{k}-overall", ROLLED, "Colonel Thomas Horton"),
        [battalia(k, "The left wing", "Colonel John Okey", "John Okey (Command Rating 8)", [
            u(f"{k}-dragoons", "Okey's dragoons"),
            u(f"{k}-horse", "The horse of the left wing"),
        ]),
         battalia(k, "The foot in the centre", "Under Horton himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Horton's foot", sleeves=3),
             u(f"{k}-commanded", "The forlorn hope"),
         ]),
         battalia(k, "The right wing", "Nathaniel Barton", CAV, [
             u(f"{k}-ironsides", "Major Bethel's horse"),
             u(f"{k}-horse", "The horse of the right wing"),
             u(f"{k}-dragoons", "The dragoons of the right wing"),
         ])],
        period="late", flag=PARLIAMENT,
        notes=["Horton commanded the foot in the centre himself; its battalia commander stands for him, for him to "
               "give it orders as the army's commander."])
    return battle(
        "st-fagans", "St Fagans", "8 May 1648", ["Battle of St Fagans"], None,
        {R: "Rowland Laugharne", P: "Thomas Horton"},
        "In the spring of 1648 Parliament's own soldiers in South Wales, unpaid for months and fearing to be "
        "disbanded without their wages, rose under Colonel John Poyer and Major-General Rowland Laugharne and declared for the king, starting the "
        "Second Civil War. Laugharne gathered some 8,000 men and marched on Cardiff, where Colonel Thomas Horton's "
        "brigade of the New Model Army lay at St Fagans. Hearing that Cromwell was coming, Laugharne attacked "
        "first, but half his men were raw and ill-armed. His first attack across the stream was routed by "
        "Horton's horse; in the general fight that followed in the hedged fields, Okey's dragoons pushed back both "
        "Royalist wings, and Major Bethel's horse charged the Royalist left and rear. Laugharne's army broke, 3,000 "
        "of it taken prisoner, and the survivors fell back to Pembroke, which Cromwell besieged.",
        [royalist, parliament])


def colchester_1648():
    k = "tklo"
    royalist = force(
        "colchester-1648-royalist", "late-oxford", "The Earl of Norwich's Army", R,
        "The Royalists of the Kent and Essex risings, about 4,000 men under the Earl of Norwich with veterans of "
        "the first war, Sir Charles Lucas and Sir George Lisle, at their head. On 13 June they held the outskirts "
        "of Colchester in the orchards and hedges along the Maldon road, threw back Barkstead's foot three times, "
        "and then fell back inside the walls, where Lucas had guns and musketeers waiting at the gate and horse "
        "to charge after the volley.",
        "A body of about 700 foot is a pike block with its two sleeves of musketeers, and about 300 horse a unit "
        "of horse.",
        (f"{k}-overall", ROLLED, "Earl of Norwich"),
        [battalia(k, "The foot in the orchards and hedges", "Sir George Lisle", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Kentish foot", ("reliable-pike",)),
            *regiment(f"{k}-pike", f"{k}-musket", "The Essex regiment"),
            u(f"{k}-commanded", "Musketeers in the hedges"),
        ]),
         battalia(k, "The ambush at the gate", "Sir Charles Lucas", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lucas's foot"),
             u(f"{k}-commanded", "The musketeers covering the gate"),
             u(f"{k}-light-gun", "The guns at the gate"),
             u(f"{k}-cavalry", "Lucas's horse (1)"),
             u(f"{k}-cavalry", "Lucas's horse (2)"),
         ]),
         battalia(k, "The reserve", "Lord Capel", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The rest of the foot"),
             u(f"{k}-cavalry", "The rest of the horse"),
         ])],
        flag=ROYAL,
        notes=["The book has no list for the Royalists of 1648; they are on the Late Oxford list, as the king's "
               "last army in the first war, which Lucas and Lisle had fought in.",
               "The fight here is Fairfax's assault of 13 June; the siege that followed lasted until 28 August, "
               "when the starving town surrendered and Lucas and Lisle were shot."])
    k = "tknm"
    parliament = force(
        "colchester-1648-parliamentarian", "new-model-army", "Sir Thomas Fairfax's Army", P,
        "The New Model Army forces Fairfax brought on from Kent, joined outside Colchester by the Essex Trained "
        "Bands and Colonel John Barkstead's brigade from London: more than 5,000 experienced foot and over 1,000 "
        "horse. Fairfax attacked at once, as he had at Maidstone; Barkstead's men were thrown back three times, "
        "followed the Royalists through the gate into an ambush, and by midnight Fairfax had lost between 500 and "
        "1,000 men.",
        "A regiment of about 1,000 foot is a pike block with its three units of musketeers, and about 350 horse a "
        "unit of horse.",
        (f"{k}-overall", "Sir Thomas Fairfax (Command Rating 9)", "Sir Thomas Fairfax"),
        [battalia(k, "Barkstead's brigade", "Colonel John Barkstead", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Barkstead's brigade (1)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Barkstead's brigade (2)", sleeves=3),
            u(f"{k}-storming", "The men who followed through the gate"),
        ]),
         battalia(k, "Fairfax's foot from Kent", "Under Fairfax himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The New Model foot (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "The New Model foot (2)", sleeves=3),
             u(f"{k}-medium-gun", "The guns"),
         ]),
         battalia(k, "The Essex forces and the horse", "Sir Thomas Honywood", INF, [
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The Essex Trained Bands"),
             u(f"{k}-horse", "The horse (1)"),
             u(f"{k}-horse", "The horse (2)"),
             u(f"{k}-horse", "The horse (3)"),
         ])],
        period="late", flag=PARLIAMENT,
        notes=["Fairfax commanded the foot from Kent himself; its battalia commander stands for him, for him to "
               "give it orders as the army's commander."])
    return battle(
        "colchester-1648", "Siege of Colchester", "12 June – 28 August 1648", ["Siege of Colchester"],
        art("/art/cooper-lord-capel-at-colchester-960.jpg", "Lord Capel at the Siege of Colchester, 1648", "Abraham Cooper", None, C + "Lord_Cappell_at_the_Siege_of_Colchester_1648.jpg"),
        {R: "Earl of Norwich", P: "Sir Thomas Fairfax"},
        "In the Second Civil War, risings in Kent and Essex brought the Earl of Norwich, Sir Charles Lucas and Sir "
        "George Lisle to Colchester with some 4,000 men, meaning to raise East Anglia for the king. Fairfax, fresh "
        "from crushing the Kentish rising at Maidstone, followed and attacked at once on 13 June. The Royalists "
        "held the hedges and orchards outside the town against three assaults, then fell back inside, where Lucas "
        "had laid an ambush at the gate for Barkstead's men following them in; by midnight Fairfax had lost "
        "hundreds and called off the attack. He ringed the town with forts instead, and for eleven weeks soldiers "
        "and townspeople starved. When Colchester surrendered on 28 August, after the news of Preston, Lucas and "
        "Lisle were shot.",
        [royalist, parliament])


def preston_1648():
    k = "tklo"
    langdale = force(
        "preston-1648-langdale", "late-oxford", "Sir Marmaduke Langdale's English Royalists", R,
        "Langdale's corps of English Royalists from the north, marching ahead of the Scots: about 3,000 foot and "
        "700 horse near Preston. Its foot held a line of hedges and a deep brook on Ribbleton Moor for hours "
        "against Cromwell's attack, stopping a charge down the road with their pikes, while Hamilton led the Scots "
        "across the Ribble behind them; then, outflanked, they fell apart.",
        "A body of about 700 foot is a pike block with its two sleeves of musketeers, and about 350 horse a unit "
        "of horse.",
        (f"{k}-overall", ROLLED, "Sir Marmaduke Langdale"),
        [battalia(k, "The foot astride the road", "Under Langdale himself", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The pikemen who blocked the road"),
            *regiment(f"{k}-pike", f"{k}-musket", "Langdale's foot (2)"),
        ]),
         battalia(k, "The foot on the flanks", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Langdale's foot (3)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Langdale's foot (4)"),
             u(f"{k}-commanded", "The skirmishers behind the brook"),
         ]),
         battalia(k, "Langdale's horse", "The horse's commander", CAV, [
             u(f"{k}-cavalry", "Langdale's horse (1)"),
             u(f"{k}-cavalry", "Langdale's horse (2)"),
         ])],
        flag=ROYAL,
        notes=["Langdale commanded the foot astride the road himself; its battalia commander stands for him, for "
               "him to give it orders as the army's commander.",
               "The book has no list for the English Royalists of 1648; they are on the Late Oxford list. Their "
               "inexperienced musketeers often fired high: the list's Stubborn, First Fire musketeers flatter them.",
               "Langdale's horse were never engaged on 17 August."])
    k = "tksc"
    scots = force(
        "preston-1648-scots", "scots-covenanter", "The Duke of Hamilton's Scots", SC,
        "The Engagers' army that invaded England for the king, some 20,000 men, strung out on the march: Monro's "
        "corps and the guns far behind at Kirkby Lonsdale, most of the horse with Middleton foraging miles to the "
        "south. On 17 August Hamilton kept his foot crossing the Ribble while Langdale fought, sent a few lancers "
        "to help him, and left two brigades of foot and a rearguard of horse north of the bridge.",
        "A brigade of about 1,500 foot is a pike block with its two units of musketeers, and about 300 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Duke of Hamilton"),
        [battalia(k, "The lancers sent to Langdale", "The lancers' commander", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-lancers", "The Scots lancers"),
        ]),
         battalia(k, "The rearguard north of the Ribble", "Under Hamilton himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The rearguard brigade (1)", musket_opts=("standard-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "The rearguard brigade (2)", ("raw-pike",)),
             u(f"{k}-cavalry", "The rearguard of horse"),
             u(f"{k}-lancers", "More lancers of the rearguard"),
         ])],
        period="engager", flag=COVENANT,
        notes=["Hamilton stayed with the rearguard at the bridge; its battalia commander stands for him, for him to "
               "give it orders as the army's commander.",
               "Most of the Scots army was across the Ribble, with Middleton, or with Monro miles behind; only "
               "these took part on 17 August.", ENGAGER_NOTE],
        missing=[("Monro's corps and the Scots artillery", "at Kirkby Lonsdale, waiting for ammunition"),
                 ("The Earl of Middleton's horse", "dispersed foraging to the south")])
    k = "tknm"
    parliament = force(
        "preston-1648-parliamentarian", "new-model-army", "Cromwell's Army", P,
        "Cromwell's army, joined from Wales and the north with Lambert's, 9,000 of whom were engaged: five "
        "regiments of New Model foot, about 3,500 men, three on the right of the road and two on the left; a "
        "brigade of Lancashire militia; and the New Model horse, which charged down the road, worked round the "
        "Royalist left and finally broke through.",
        "A regiment of about 700 foot is a pike block with its three units of musketeers, and about 450 horse a "
        "unit of horse.",
        (f"{k}-overall", "Oliver Cromwell (Command Rating 9)", "Oliver Cromwell"),
        [battalia(k, "The foot right of the road", "The right's commander", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "New Model foot (1)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "New Model foot (2)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "New Model foot (3)", sleeves=3),
        ]),
         battalia(k, "The foot left of the road", "John Lambert", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "New Model foot (4)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Lambert's regiment", sleeves=3),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The Lancashire militia brigade", ("trained-new-pike",)),
         ]),
         battalia(k, "The horse", "Under Cromwell himself", CAV, [
             u(f"{k}-ironsides", "The advance guard's horse"),
             u(f"{k}-ironsides", "The regiments that charged down the road"),
             u(f"{k}-ironsides", "The two regiments that went round the right (1)"),
             u(f"{k}-ironsides", "The two regiments that went round the right (2)"),
             u(f"{k}-horse", "More horse"),
         ])],
        period="late", flag=PARLIAMENT,
        notes=["Cromwell led the horse himself; its battalia commander stands for him, for him to give it orders "
               "as the army's commander.",
               "The Lancashire militia went past the end of the Royalist line towards the bridge rather than "
               "turning on Langdale's flank.",
               "The fight is the first day, 17 August; the pursuit to Wigan and Warrington followed."])
    return battle(
        "preston-1648", "Preston", "17–19 August 1648", ["Battle of Preston (1648)"],
        art("/art/cattermole-battle-of-preston-960.jpg", "The Battle of Preston and Walton, August 17th 1648",
            "Charles Cattermole", "1877",
            C + "Charles_Cattermole_-_The_Battle_of_Preston_and_Walton_August_17th_1648_1877.jpg"),
        {R: "Sir Marmaduke Langdale", SC: "Duke of Hamilton", P: "Oliver Cromwell"},
        "In 1648 the Engagers, the Scots who had made a treaty with the captive king, sent an army under the Duke "
        "of Hamilton into England, joined by Sir Marmaduke Langdale's English Royalists. Cromwell, back from "
        "Wales, joined Lambert and came over the Pennines onto their flank. On 17 August the invaders were strung "
        "out along the road south: Langdale's corps north-east of Preston, the Scots foot crossing the Ribble, "
        "their horse foraging far ahead and Monro's corps far behind. Hamilton took Langdale's warnings for "
        "exaggeration. Langdale's men held the hedges on Ribbleton Moor for hours against Cromwell's attack, until "
        "the Parliamentarian horse broke the Scots rearguard and came round on their flank and rear. Preston fell "
        "that evening; in the pursuit that followed the Scots foot surrendered at Warrington, and Hamilton with the "
        "horse at Uttoxeter. The Second Civil War was decided.",
        [langdale, scots, parliament])


def carbisdale():
    k = "tkm5"
    royalist = force(
        "carbisdale-royalist", "montrose-1645", "Montrose's Last Army", R,
        "The army Montrose landed in the far north in 1650 for Charles II: 400 Danish and German mercenaries, "
        "800 raw levies from Orkney, mostly fishermen and farmers, and 40 horse, waiting at Carbisdale for "
        "the Mackenzies who never came. Told there was only one troop of horse before them, Montrose advanced "
        "without deploying; when Strachan charged, the mercenaries held and fired, the Orcadians fell back in "
        "disorder, and the army was destroyed.",
        "About 400 foot are a pike block with its two units of musketeers.",
        (f"{k}-overall", MONTROSE, "Marquis of Montrose"),
        [battalia(k, "The Danes and Germans", "The mercenaries' commander", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "The Danish and German mercenaries"),
        ]),
         battalia(k, "The Orcadians", "Sir John Urry", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Orkney levies (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The Orkney levies (2)"),
         ]),
         battalia(k, "The horse", "Major Lisle", CAV7, [
             u(f"{k}-lowland-horse", "Major Lisle's 40 horse"),
         ])],
        flag=ROYAL_SCOTS,
        notes=["The book has no list for Montrose's army of 1650; it is on his 1645 list, the Danes and Germans "
               "and the Orcadians as Scottish pike and shot, though the Orcadians were raw levies who broke at the "
               "first charge.",
               "Urry, who had fought against Montrose at Auldearn, was now with him and was taken at Carbisdale; "
               "his command of the Orcadians is ours."])
    k = "tksc"
    covenanter = force(
        "carbisdale-covenanter", "scots-covenanter", "Colonel Strachan's Force", CV,
        "The force Colonel Archibald Strachan led out from Tain: 220 veteran horse, 36 musketeers and a reserve "
        "of 400 Munro and Ross clansmen. Strachan hid most of his horse in the long broom at Wester Fearn, showed "
        "Montrose a single troop, and then charged with his own hundred, followed by Hacket's and Hutcheson's "
        "divisions and the musketeers.",
        "About 80 horse are a unit, and the 400 clansmen a unit of Highlanders.",
        (f"{k}-overall", ROLLED, "Archibald Strachan"),
        [battalia(k, "Strachan's division", "Under Strachan himself", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-cavalry", "Strachan's own hundred", "first-fire-cavalry"),
        ]),
         battalia(k, "The other two divisions", "General Hacket", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "Hacket's division"),
             u(f"{k}-cavalry", "Captain Hutcheson's division"),
         ]),
         battalia(k, "The musketeers and clansmen", "Colonel John Munro of Lemlair", INF, [
             u(f"{k}-commanded", "The 36 musketeers"),
             u(f"{k}-highlanders", "The Munros and Rosses"),
         ])],
        period="engager", flag=COVENANT,
        notes=["Strachan led the first division himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander.",
               "The force is on the list's Engager option for its years, 1648-51, though Strachan was of the "
               "Kirk party that had purged the Engagers; it has no pike blocks for the option's Freshly Raised "
               "rule to touch.",
               "Whether the Munros and Rosses joined the fighting is disputed."])
    return battle(
        "carbisdale", "Carbisdale", "27 April 1650", ["Battle of Carbisdale"],
        art("/art/gardiner-carbisdale-map-960.jpg", "The Battle of Carbisdale, April 1650", "F. S. Weller, in S. R. Gardiner's History of the Commonwealth and Protectorate", "1903", C + "Battle_of_Carbisdale,_April_1650_-_map.jpg"),
        {R: "Marquis of Montrose", CV: "Archibald Strachan"},
        "After the king's execution Montrose came back from exile for Charles II, and in the spring of 1650 "
        "landed in Caithness with Danish and German mercenaries and levies raised in Orkney, hoping the clans of "
        "the north would rise for him. They did not. Waiting at Carbisdale for the Mackenzies, he was found by "
        "Colonel Archibald Strachan's horse, who hid in the broom and showed his scouts a single troop. Montrose "
        "advanced carelessly; Strachan charged, the Orcadians broke and many drowned in the Kyle of Sutherland, and "
        "only the mercenaries stood. Montrose, wounded and his horse shot under him, escaped, but within days was handed over "
        "to his enemies, and on 21 May he was hanged in Edinburgh.",
        [royalist, covenanter])


def dunbar_1650():
    k = "tksc"
    scots = force(
        "dunbar-1650-scottish", "scots-covenanter", "David Leslie's Army", SC,
        "The Covenanters' army raised to defend Scotland and Charles II against the English invasion, purged of "
        "Engagers and full of new recruits. Having come down off Doon Hill, it lay along the Brox Burn in a wet "
        "night, its horse unsaddled and foraging and its musketeers' matches out, when Cromwell attacked at "
        "dawn: Montgomerie's horse were scattered, Lumsden's and Lawers' brigades fought hard, and then the army "
        "broke.",
        "A brigade of about 1,000 foot is a pike block with its two units of musketeers, and about 400 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "David Leslie"),
        [battalia(k, "The horse of the first line", "Robert Montgomerie", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-lancers", "Montgomerie's lancers (1)"),
            u(f"{k}-lancers", "Montgomerie's lancers (2)"),
            u(f"{k}-cavalry", "Montgomerie's horse"),
            u(f"{k}-light-gun", "The light guns with the horse"),
        ]),
         battalia(k, "The horse of the second line", "Archibald Strachan", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-lancers", "Strachan's lancers"),
             u(f"{k}-cavalry", "Strachan's horse (1)"),
             u(f"{k}-cavalry", "Strachan's horse (2)"),
             u(f"{k}-dragoons", "John Douglas's dragoons"),
         ]),
         battalia(k, "Lawers' and Lumsden's brigades, facing Brand's Mill", "James Lumsden", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "James Campbell of Lawers' brigade", musket_opts=("standard-musket",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Lumsden's brigade", ("raw-pike",)),
             u(f"{k}-medium-gun", "The Scots guns"),
         ]),
         battalia(k, "The foot of the centre and left", "James Holborne", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "John Innes' brigade"),
             *regiment(f"{k}-pike", f"{k}-musket", "Colin Pitscottie's brigade", ("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Holborne's brigade (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Holborne's brigade (2)", ("raw-pike",)),
         ]),
         battalia(k, "The horse on the far left", "William Stewart", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "William Stewart's horse"),
         ])],
        period="engager", flag=COVENANT,
        notes=["Montgomerie was probably not with his men when the attack came, and the Scots were surprised: "
               "players may want to begin the first line of horse unready.",
               "Wikipedia gives the Scots 32 guns: the guns here stand for them.", ENGAGER_NOTE])
    k = "tknm"
    english = force(
        "dunbar-1650-english", "new-model-army", "Cromwell's Army", E,
        "Cromwell's army, 11,000 men short of food and hemmed in at Dunbar, which spent the night moving into "
        "position for a dawn attack across the Brox Burn: Lambert's and Lilburne's cavalry brigades astride the "
        "road, Monck's foot to cross at Brand's Mill, Pride's lower down at Broxmouth, the guns on a spur, "
        "Overton's brigade facing the Scots centre, and Cromwell's own regiment in reserve.",
        "A regiment of about 800 foot is a pike block with its three units of musketeers, and about 600 horse a "
        "unit of horse.",
        (f"{k}-overall", "Oliver Cromwell (Command Rating 9)", "Oliver Cromwell"),
        [battalia(k, "Lambert's brigade of horse", "John Lambert", CAV, [
            u(f"{k}-ironsides", "Lambert's brigade (1)"),
            u(f"{k}-ironsides", "Lambert's brigade (2)"),
            u(f"{k}-ironsides", "Lambert's brigade (3)"),
        ]),
         battalia(k, "Lilburne's brigade of horse", "Robert Lilburne", CAV, [
             u(f"{k}-horse", "Lilburne's brigade (1)"),
             u(f"{k}-horse", "Lilburne's brigade (2)"),
             u(f"{k}-horse", "Lilburne's brigade (3)"),
         ]),
         battalia(k, "Monck's brigade, at Brand's Mill", "George Monck", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Monck's brigade (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Monck's brigade (2)", sleeves=3),
             u(f"{k}-medium-gun", "The field guns on the spur"),
         ]),
         battalia(k, "Pride's brigade, at Broxmouth", "Thomas Pride", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Pride's brigade (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Pride's brigade (2)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Pride's brigade (3)", sleeves=3),
         ]),
         battalia(k, "Overton's brigade, facing the Scots centre", "Robert Overton", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Overton's brigade (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Overton's brigade (2)", sleeves=3),
             u(f"{k}-dragoons", "The dragoon pickets along the burn"),
         ]),
         battalia(k, "The reserve", "Under Cromwell himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The Lord General's Regiment", sleeves=3),
             u(f"{k}-horse", "Cromwell's own horse"),
         ])],
        period="late", flag=COMMONWEALTH,
        notes=["Cromwell kept his own regiment in reserve; its battalia commander stands for him, for him to give "
               "it orders as the army's commander.",
               "The list keeps the Ironsides in one battalia, led by Cromwell if he's fielded; here they are "
               "Lambert's brigade, which led the attack, so Cromwell's own horse are ordinary horse."])
    return battle(
        "dunbar-1650", "Dunbar", "3 September 1650", ["Battle of Dunbar (1650)"],
        art("/art/gow-cromwell-at-dunbar-960.jpg", "Cromwell at Dunbar", "Andrew Carrick Gow", "1886",
            C + "Cromwell_at_Dunbar_Andrew_Carrick_Gow.jpg"),
        {SC: "David Leslie", E: "Oliver Cromwell"},
        "When the Scots proclaimed Charles II king, the Commonwealth sent Cromwell to invade Scotland. David "
        "Leslie kept his army behind the defences of Edinburgh and refused battle, until Cromwell, his men sick "
        "and hungry, fell back to Dunbar, where Leslie cut him off, blocking the road to England at the "
        "Cockburnspath defile and holding Doon Hill above the town. On 2 September the Scots came down off the hill to close in. That night, in "
        "wind and rain, Cromwell moved his army into position, and at dawn Lambert's horse crossed the Brox Burn "
        "and scattered the unready Scots cavalry while Monck's foot attacked at Brand's Mill. The Scots foot "
        "fought back hard until Pride's brigade and the English horse came round on their flank; then the army "
        "broke. Some 6,000 Scots were taken, and many of them died on the march south or in captivity at "
        "Durham.",
        [scots, english])


def inverkeithing():
    k = "tksc"
    scots = force(
        "inverkeithing-scottish", "scots-covenanter", "Major-General Holborne's Force", SC,
        "The Scots force sent to throw the English back into the Forth: three regiments of foot under James "
        "Holborne, 500 Highlanders under Hector Maclean of Duart, three regiments of horse under John Browne of "
        "Fordell with smaller mounted units, and much of the Burntisland garrison, over 4,000 in all. Its horse "
        "won the first clash on both flanks and were routed by the English reserves; its foot never engaged, and "
        "Duart's Highlanders and one regiment were wiped out.",
        "A regiment of about 800 foot is a pike block with its two units of musketeers, about 500 Highlanders a "
        "unit, and about 300 horse a unit of horse.",
        (f"{k}-overall", ROLLED, "James Holborne"),
        [battalia(k, "Browne's cavalry, on the right", "John Browne of Fordell", "Cavalry Commander, Command Rating 7", [
            u(f"{k}-lancers", "Browne's regiments (1)"),
            u(f"{k}-cavalry", "Browne's regiments (2)"),
            u(f"{k}-cavalry", "Browne's regiments (3)"),
        ]),
         battalia(k, "Holborne's foot, in the centre", "Under Holborne himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Holborne's regiments (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Holborne's regiments (2)", ("raw-pike",)),
             *regiment(f"{k}-pike", f"{k}-musket", "Holborne's regiments (3)", ("raw-pike",)),
         ]),
         battalia(k, "The left", "Sir Hector Maclean of Duart", INF, [
             u(f"{k}-highlanders", "Duart's Highlanders"),
             u(f"{k}-cavalry", "The smaller mounted units"),
         ])],
        period="engager", flag=COVENANT,
        notes=["Holborne commanded the foot himself; its battalia commander stands for him, for him to give it "
               "orders as the army's commander. He was court-martialled for not advancing them, and acquitted.",
               ENGAGER_NOTE])
    k = "tknm"
    english = force(
        "inverkeithing-english", "new-model-army", "Major-General Lambert's Force", E,
        "The force ferried across the Forth in flat-bottomed boats, landing first at North Queensferry under "
        "Overton and then commanded by Lambert: four regiments of foot and three of horse, about 4,000 men, a "
        "mixture of veterans and fresh troops. Lambert kept a reserve of horse, which routed the Scots cavalry on "
        "each flank after they had won the first clash.",
        "A regiment of about 800 foot is a pike block with its three units of musketeers, and about 400 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "John Lambert"),
        [battalia(k, "The horse on the right", "Colonel Robert Overton", CAV, [
            u(f"{k}-horse", "Overton's Regiment of Horse"),
            u(f"{k}-horse", "The horse of the right (2)"),
        ]),
         battalia(k, "The foot", "The foot's commander", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Daniel's Regiment of Foot", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "The Leith garrison", sleeves=3),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The newer foot (1)"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The newer foot (2)"),
         ]),
         battalia(k, "The horse on the left", "The left's commander", CAV, [
             u(f"{k}-horse", "The militia horse", ),
         ]),
         battalia(k, "The reserve of horse", "Under Lambert himself", CAV, [
             u(f"{k}-ironsides", "The reserve (1)"),
             u(f"{k}-ironsides", "The reserve (2)"),
         ])],
        period="late", flag=COMMONWEALTH,
        notes=["Lambert led the reserve of horse himself; its battalia commander stands for him, for him to give "
               "it orders as the army's commander. He found two spent bullets in his coat after the battle.",
               "The English had more horse on their right than their left; how the three regiments divided is "
               "ours."])
    return battle(
        "inverkeithing", "Inverkeithing", "20 July 1651", ["Battle of Inverkeithing"],
        art("/art/sir-hector-macleans-charge-inverkeithing-960.jpg", "Sir Hector Maclean's charge at Inverkeithing", "in James Grant's British Battles on Land and Sea", "1873", C + "Sir_Hector_MacLean's_charge.jpg"),
        {SC: "James Holborne", E: "John Lambert"},
        "After Dunbar the Scots held the line of the Forth at Stirling, and Cromwell could not get round them. In "
        "July 1651 the English crossed the Firth in flat-bottomed boats to North Queensferry, and over four days "
        "John Lambert brought some 4,000 men across. The Scots sent James Holborne with a force of about the same "
        "size. Each side thought itself outnumbered; Holborne began to withdraw, then turned to fight on the "
        "slopes of Castland Hill. After an hour and a half's standoff, with Scots reinforcements on the way, "
        "Lambert attacked. Browne's Scots horse routed the weaker English flank but had no reserve, and Lambert's "
        "reserves broke them in turn on both flanks; the Scots foot, never engaged, retreated, and Duart's "
        "Highlanders were wiped out. The English were across the Forth, and six weeks later Charles II and the Scots "
        "were beaten at Worcester.",
        [scots, english])


def worcester_1651():
    k = "tksc"
    royalist = force(
        "worcester-1651-royalist", "scots-covenanter", "King Charles II's Army", R,
        "The army Charles II led into England in 1651, nearly all Scots, with a few English Royalists who rallied "
        "to him: 16,000 men holding Worcester and the line of the Teme. Montgomery's men contested every hedge "
        "west of the Severn; then the king led one sortie against Red Hill and Hamilton another against Perry "
        "Wood, while Leslie's horse on Pitchcroft never moved, and in the end the Earl of Cleveland's English "
        "horse charged down the streets to let the king escape.",
        "A brigade of about 1,500 foot is a pike block with its two units of musketeers, and about 600 horse a "
        "unit of horse.",
        (f"{k}-overall", ROLLED, "Charles II"),
        [battalia(k, "Montgomery's men on the Teme", "Major General Robert Montgomery", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Montgomery's foot", ("halberds-pike",)),
            u(f"{k}-highlanders", "Colonel Keith's Highlanders at Powick Bridge"),
            u(f"{k}-commanded", "The musketeers in the Powick hedges"),
        ]),
         battalia(k, "The king's sortie from Sidbury Gate", "Under the king himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "The king's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "The king's foot (2)", ("raw-pike",)),
             u(f"{k}-medium-gun", "The guns of Fort Royal"),
         ]),
         battalia(k, "Hamilton's sortie from St Martin's Gate", "Duke of Hamilton", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Hamilton's foot (1)"),
             *regiment(f"{k}-pike", f"{k}-musket", "Hamilton's foot (2)", ("raw-pike",)),
         ]),
         battalia(k, "Leslie's horse on Pitchcroft", "David Leslie", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-lancers", "Leslie's lancers (1)"),
             u(f"{k}-lancers", "Leslie's lancers (2)"),
             u(f"{k}-cavalry", "Leslie's horse (1)"),
             u(f"{k}-cavalry", "Leslie's horse (2)"),
         ]),
         battalia(k, "The English horse", "Earl of Cleveland", "Cavalry Commander, Command Rating 7", [
             u(f"{k}-cavalry", "Lord Talbot's troop and the Midland Royalists"),
         ])],
        period="engager", flag=ROYAL_SCOTS,
        notes=["Charles II led the Sidbury sortie himself; its battalia commander stands for him, for him to give "
               "it orders as the army's commander.",
               "Leslie's horse were given no orders to support the sorties and did not move: keep them on "
               "Pitchcroft unless the king's player spends an order on them.",
               ENGAGER_NOTE])
    k = "tknm"
    parliament = force(
        "worcester-1651-parliamentarian", "new-model-army", "Cromwell's Army", P,
        "The Commonwealth's army, the New Model joined by militia from all over England, 28,000 men closing on "
        "Worcester from both sides of the Severn over pontoon bridges: Fleetwood forcing the Teme on the west, "
        "Deane at Powick Bridge, Lambert east of the city, and Cromwell moving brigades across the river to "
        "whichever side needed them. The Essex militia stormed Fort Royal and turned its guns on the town.",
        "A regiment of about 1,200 foot is a pike block with its three units of musketeers, and about 600 horse a "
        "unit of horse.",
        (f"{k}-overall", "Oliver Cromwell (Command Rating 9)", "Oliver Cromwell"),
        [battalia(k, "Fleetwood's wing, west of the Severn", "Charles Fleetwood", INF, [
            *regiment(f"{k}-pike", f"{k}-musket", "Fleetwood's foot (1)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Fleetwood's foot (2)", sleeves=3),
            *regiment(f"{k}-pike", f"{k}-musket", "Colonel Richard Deane's men at Powick Bridge", sleeves=3),
            u(f"{k}-horse", "Fleetwood's horse"),
        ]),
         battalia(k, "Lambert's wing, east of the city", "John Lambert", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Lambert's foot at Perry Wood", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Lambert's foot at Red Hill", sleeves=3),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The Essex militia", ("trained-new-pike",)),
             u(f"{k}-storming", "The storming party at Fort Royal"),
             u(f"{k}-horse", "Lambert's horse"),
         ]),
         battalia(k, "Cromwell's three brigades", "Under Cromwell himself", INF, [
             *regiment(f"{k}-pike", f"{k}-musket", "Cromwell's brigades (1)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Cromwell's brigades (2)", sleeves=3),
             *regiment(f"{k}-pike", f"{k}-musket", "Cromwell's brigades (3)", sleeves=3),
             u(f"{k}-ironsides", "Cromwell's horse", "large-ironsides"),
             u(f"{k}-ironsides", "More veteran horse"),
             u(f"{k}-siege", "The siege guns"),
         ]),
         battalia(k, "The militia", "The militia's commander", INF, [
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The county militia (1)"),
             *regiment(f"{k}-new-pike", f"{k}-new-musket", "The county militia (2)"),
             u(f"{k}-horse", "The militia horse"),
         ])],
        period="late", flag=COMMONWEALTH,
        notes=["Cromwell led his three brigades back and forth across the Severn; their battalia commander stands "
               "for him, for him to give it orders as the army's commander."],
        missing=[("Robert Lilburne's and Major Mercer's horse", "holding Bewdley Bridge on the Royalist line of "
                  "retreat")])
    return battle(
        "worcester-1651", "Worcester", "3 September 1651", ["Battle of Worcester"],
        art("/art/cromwell-at-worcester-english-school-960.jpg", "Oliver Cromwell at the Battle of Worcester",
            "English School", "17th century", C + "Oliver_Cromwell_Battle_of_Worcester.jpg"),
        {R: "Charles II", P: "Oliver Cromwell"},
        "With Cromwell across the Forth, Charles II led the Scots army south into England in August 1651, hoping "
        "the English Royalists would rise. Few did, and the king stopped at Worcester, where Cromwell's army, "
        "swollen by militia to nearly twice his strength, closed in from both banks of the Severn. On 3 September "
        "Fleetwood forced the Teme over pontoon bridges and the Royalists were pushed "
        "back hedge by hedge. Seeing Cromwell's men drawn to the west bank, the king led a sortie against Lambert "
        "on the east; it drove the Parliamentarians back for an hour, until Cromwell brought three brigades back "
        "across the river and the Royalists were routed into the city. The Essex militia stormed Fort Royal and "
        "turned its guns on the town, a charge of English horse down the streets let the king escape, and by "
        "nightfall the army was destroyed. Cromwell called it a crowning mercy; the wars were over.",
        [royalist, parliament])


BATTLES = [newburn, powick_bridge, edgehill, braddock_down, hopton_heath, stratton, chalgrove_field, adwalton_moor, lansdown, roundway_down, bristol_1643, gloucester_1643, newbury_1643, winceby, nantwich, cheriton, cropredy_bridge,
           marston_moor, lostwithiel, tippermuir, aberdeen_1644, inverlochy, auldearn, alford, kilsyth, philiphaugh, naseby, newbury_1644, langport, rowton_heath, stow_on_the_wold, benburb, dungans_hill, rathmines, drogheda,
           st_fagans, colchester_1648, preston_1648, carbisdale, dunbar_1650, inverkeithing, worcester_1651]


USED_FLAGS = set()


def write(b):
    regimental_flags.apply(b, USED_FLAGS)
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    for make in BATTLES:
        write(make())
    regimental_flags.write_flags()
    regimental_flags.check(USED_FLAGS)
