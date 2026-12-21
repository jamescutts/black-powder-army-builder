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


BATTLES = [edgehill, marston_moor, naseby]


def write(b):
    path = OUT / f"{b['id']}.json"
    path.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    for make in BATTLES:
        write(make())
