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

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "src" / "data" / "battles"
CAMPAIGN = "british-civil-wars"
C = "https://commons.wikimedia.org/wiki/File:"

PARLIAMENT = "/flags/parliament.svg"
ROYAL = "/flags/royal-standard-england-1603.svg"
COVENANT = "/flags/covenanter.svg"
ROYAL_SCOTS = "/flags/royal-banner-scotland.svg"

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
        "naseby", "Naseby", "14 June 1645", ["Battle of Naseby", "Battle of Naseby order of battle"], None,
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
        "lansdown", "Lansdown", "5 July 1643", ["Battle of Lansdowne"], None,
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
        "roundway-down", "Roundway Down", "13 July 1643", ["Battle of Roundway Down"], None,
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
        "cheriton", "Cheriton", "29 March 1644", ["Battle of Cheriton"], None,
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
        "cropredy-bridge", "Cropredy Bridge", "29 June 1644", ["Battle of Cropredy Bridge"], None,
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
        "aberdeen-1644", "Aberdeen", "13 September 1644", ["Battle of Aberdeen (1644)"], None,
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
        "inverlochy", "Inverlochy", "2 February 1645", ["Battle of Inverlochy (1645)"], None,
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
        "auldearn", "Auldearn", "9 May 1645", ["Battle of Auldearn"], None,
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
        "alford", "Alford", "2 July 1645", ["Battle of Alford"], None,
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
        "kilsyth", "Kilsyth", "15 August 1645", ["Battle of Kilsyth"], None,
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
        "philiphaugh", "Philiphaugh", "13 September 1645", ["Battle of Philiphaugh"], None,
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


BATTLES = [edgehill, stratton, adwalton_moor, lansdown, roundway_down, newbury_1643, cheriton, cropredy_bridge,
           marston_moor, tippermuir, aberdeen_1644, inverlochy, auldearn, alford, kilsyth, philiphaugh, naseby]


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    for make in BATTLES:
        write(make())
