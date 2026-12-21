"""The British Civil Wars regiments' own flags, as the BCW Project's regimental wiki describes them
(https://wiki.bcw-project.org.uk), drawn by us from those descriptions (see regiment_flag_svg.py) rather than
copied from its illustrations.

Only regiments whose flag colour the wiki gives with some confidence are here: where it writes "Green?" or
"Red or Green", the regiment has none. Where the colour is known but not the design, an English foot colour is
drawn with the St George's cross in the canton that nearly all of them had, and its description says so.

UNITS says which units in our historical forces carry each one, by battle, the unit's name (less ", pikes" or
", musketeers (n)") and whether it is foot, horse or dragoons.
"""

import json
from pathlib import Path

from regiment_flag_svg import svg

ROOT = Path(__file__).resolve().parents[2]
WIKI = "https://wiki.bcw-project.org.uk"
NO_DESIGN = "the design isn't recorded, so it's drawn with the St George's cross in the canton most English colours had"

FLAGS = {
    # ── Parliament's foot ────────────────────────────────────────────────────────────────────────────────────
    "london-red": dict(
        regiment="The Red Regiment of the London Trained Bands", page="/trained-band/london/red-regiment",
        colours="Red, with white piles wavy, as the regiment carried in April 1642 and September 1643",
        spec=dict(field="red", devices=[("flame", "white", 1)])),
    "london-blue": dict(
        regiment="The Blue Regiment of the London Trained Bands", page="/trained-band/london/blue-regiment",
        colours="Blue, with white plates (roundels), as the regiment carried in April 1642 and September 1643",
        spec=dict(field="blue", devices=[("roundel", "white", 3)])),
    "tower-hamlets-foot": dict(
        regiment="The Tower Hamlets Regiment of the London Trained Bands", page="/trained-band/london/tower-hamlets-regiment",
        colours="Red, with white plates and the motto IEHOVA PROVIDEBIT, as carried until 1647",
        spec=dict(field="red", devices=[("roundel", "white", 2)])),
    "kings-lifeguard-foot": dict(
        regiment="The King's Lifeguard Regiment of Foot", page="/royalist/foot-regiments/kings-lifeguard",
        colours="Red, with a large St George's cross right across rather than the usual small one in the canton; the "
                "colonel's bore a crown, DIEU ET MON DROIT and a gold lion, the captains' crowned Tudor roses",
        spec=dict(field="red", canton=None, fimbriation="white", cross="red")),
    "essex-foot": dict(
        regiment="The Earl of Essex's Regiment of Foot", page="/parliamentarian/foot-regiments/earl-of-essex",
        colours="Orange, the Earl's colour, with white stars: the colours issued to the regiment in November 1644 were "
                "orange with white five-pointed stars, and orange colours with white stars were taken at First Newbury",
        spec=dict(field="orange", devices=[("star", "white", 2)])),
    "gell-foot": dict(
        regiment="Sir John Gell's Regiment of Foot", page="/parliamentarian/foot-regiments/sir-john-gell",
        colours="Golden yellow with five blue stars, after a colour of the regiment's that survives in the National "
                "Army Museum",
        spec=dict(field="yellow", devices=[("star", "blue", 5)])),
    "waller-foot": dict(
        regiment="Sir William Waller's Regiment of Foot", page="/parliamentarian/foot-regiments/sir-william-waller",
        colours=f"Blue; {NO_DESIGN}", spec=dict(field="blue")),
    "weldon-foot": dict(
        regiment="Colonel Ralph Weldon's Regiment of Foot", page="/parliamentarian/foot-regiments/col.ralph-weldon",
        colours=f"Crimson; {NO_DESIGN}", spec=dict(field="crimson")),
    "birch-foot": dict(
        regiment="Colonel John Birch's Regiment of Foot", page="/parliamentarian/foot-regiments/john-birch",
        colours=f"Yellow; {NO_DESIGN}", spec=dict(field="yellow")),
    "montagu-foot": dict(
        regiment="Colonel Edward Montagu's Regiment of Foot", page="/new-model-army/foot-regiments/edward-montagu",
        colours=f"Blue, bought in April 1645 and seen at Basing House that October; {NO_DESIGN}", spec=dict(field="blue")),
    "pickering-foot": dict(
        regiment="Colonel John Pickering's Regiment of Foot", page="/new-model-army/foot-regiments/john-pickering",
        colours=f"Blue, bought in April 1645 and seen at Basing House that October; {NO_DESIGN}", spec=dict(field="blue")),
    "hardress-waller-foot": dict(
        regiment="Sir Hardress Waller's Regiment of Foot", page="/new-model-army/foot-regiments/sir-hardress-waller",
        colours=f"Black: it was called 'the black regiment' at Basing House in October 1645, almost certainly for its "
                f"colours; {NO_DESIGN}", spec=dict(field="black")),
    "rainsborough-foot": dict(
        regiment="Colonel Thomas Rainsborough's Regiment of Foot", page="/new-model-army/foot-regiments/thomas-rainsborough",
        colours="Yellow, as recorded in 1646; a sketch of 1647 shows its captains' colours differenced by stars, of a "
                "colour not recorded, so they're left off here", spec=dict(field="yellow")),
    # ── The King's foot ──────────────────────────────────────────────────────────────────────────────────────
    "hopton-foot": dict(
        regiment="Lord Hopton's Regiment of Foot", page="/royalist/foot-regiments/lord-hopton",
        colours="Red with white five-pointed stars, as Richard Symonds saw them in April 1644",
        spec=dict(field="red", devices=[("star", "white", 2)])),
    "gerard-foot": dict(
        regiment="Charles Gerard's Regiment of Foot", page="/royalist/foot-regiments/col.-charles-gerard-oxford",
        colours="Gyronny of blue and 'fillemot', a dead-leaf gold, with a gold laurel wreath, as Symonds saw it in "
                "April 1644", spec=dict(kind="gyronny", field=("blue", "fillemot"), devices=[("ring", "gold", 1)])),
    "wise-foot": dict(
        regiment="Colonel Matthew Wise's Regiment of Foot", page="/royalist/foot-regiments/matthew-wise",
        colours=f"Black, almost certainly, at Langport, where it and Slaughter's, with white colours, fired on each "
                f"other by mistake; {NO_DESIGN}", spec=dict(field="black")),
    "slaughter-foot": dict(
        regiment="Colonel William Slaughter's Regiment of Foot", page="/royalist/foot-regiments/william-slaughter",
        colours=f"White, probably, at Langport, where it and Wise's, with black colours, fired on each other by "
                f"mistake; {NO_DESIGN}", spec=dict(field="white")),
    # ── The Scots' foot: a saltire right across the field ─────────────────────────────────────────────────────
    "pitscottie-foot": dict(
        regiment="Colin Pitscottie's Regiment of Foot", page="/covenanter/foot-regiments/colin-pitscottie",
        colours="Yellow with a black saltire, from colours taken at Dunbar and thought to be the regiment's",
        spec=dict(kind="scots", field="yellow", saltire="black")),
    "crawford-lindsay-foot": dict(
        regiment="The Earl of Crawford-Lindsay's Regiment of Foot",
        page="/covenanter/foot-regiments/earl-of-crawford-lindsay-for-service-in-england",
        colours="Blue with a yellow saltire, as carried in 1644", spec=dict(kind="scots", field="blue", saltire="yellow")),
    "innes-foot": dict(
        regiment="Sir John Innes' Regiment of Foot", page="/covenanter/foot-regiments/john-innes",
        colours="Red with a white saltire, from colours taken in the Dunbar campaign and thought to be the regiment's",
        spec=dict(kind="scots", field="red", saltire="white")),
    "balfour-of-burleigh-foot": dict(
        regiment="Lord Balfour of Burleigh's Regiment of Foot", page="/covenanter/foot-regiments/lord-balfour-of-burleigh",
        colours="Black with a white saltire, as taken in the Dunbar campaign of 1650",
        spec=dict(kind="scots", field="black", saltire="white")),
    "argyll-foot": dict(
        regiment="The Marquis of Argyll's Highland Regiment of Foot",
        page="/covenanter/foot-regiments/marquis-of-argyll-s-highland-regiment",
        colours="Black with a yellow saltire, as taken on the Preston campaign in 1648",
        spec=dict(kind="scots", field="black", saltire="yellow")),
    "aberdeenshire-foot": dict(
        regiment="The Aberdeenshire levies", page="/covenanter/foot-regiments/sir-alexander-fraser-of-philorth",
        colours="Green with a yellow saltire, the Aberdeenshire levies' own, recorded for 1640, 1645 and 1650",
        spec=dict(kind="scots", field="green", saltire="yellow")),
    # ── Parliament's horse: cornets ──────────────────────────────────────────────────────────────────────────
    "fairfax-horse": dict(
        regiment="Sir Thomas Fairfax's Regiment of Horse", page="/parliamentarian/horse-regiments/sir-thomas-fairfax",
        colours="Blue: Fairfax's cornet was blue, and plain blue in the New Model Army", spec=dict(kind="cornet", field="blue")),
    "butler-horse": dict(
        regiment="Colonel John Butler's Regiment of Horse", page="/new-model-army/horse-regiments/john-butler",
        colours="Green, as the regiment's cornets were under Hesilrige before and Horton after",
        spec=dict(kind="cornet", field="green")),
    "ireton-horse": dict(
        regiment="Colonel Henry Ireton's Regiment of Horse", page="/new-model-army/horse-regiments/henry-ireton",
        colours="Red", spec=dict(kind="cornet", field="red")),
    "sheffield-horse": dict(
        regiment="Colonel Thomas Sheffield's Regiment of Horse", page="/new-model-army/horse-regiments/thomas-sheffield",
        colours="Red", spec=dict(kind="cornet", field="red")),
    "john-fiennes-horse": dict(
        regiment="Colonel John Fiennes' Regiment of Horse", page="/parliamentarian/horse-regiments/col.-john-fiennes",
        colours="Blue, fringed white and blue, as his own cornet was", spec=dict(kind="cornet", field="blue", border="white")),
    "nathaniel-fiennes-horse": dict(
        regiment="Colonel Nathaniel Fiennes' Regiment of Horse", page="/parliamentarian/horse-regiments/col.-nathaniel-fiennes",
        colours="Orange, as his own cornet was", spec=dict(kind="cornet", field="orange")),
    "balfour-horse": dict(
        regiment="Sir William Balfour's Regiment of Horse", page="/parliamentarian/horse-regiments/sir-william-balfour",
        colours="Red", spec=dict(kind="cornet", field="red")),
    "brereton-horse": dict(
        regiment="Sir William Brereton's Regiment of Horse", page="/parliamentarian/horse-regiments/sir-william-brereton",
        colours="Black, sown with gold stars and fringed black and silver, as his own cornet was",
        spec=dict(kind="cornet", field="black", border="silver", devices=[("star", "gold", 6)])),
    "waller-horse": dict(
        regiment="Sir William Waller's Regiment of Horse", page="/parliamentarian/horse-regiments/sir-william-waller",
        colours="Yellow, as the regiment's cornets came to be", spec=dict(kind="cornet", field="yellow")),
    "waller-dragoons": dict(
        regiment="Sir William Waller's Regiment of Dragoons", page="/parliamentarian/dragoon-regiments/sir-william-waller",
        colours="Yellow, the troops' guidons differenced by one to five black plates (cannon balls): two for Captain "
                "John Clerke's troop", spec=dict(kind="guidon", field="yellow", devices=[("roundel", "black", 2)])),
    "essex-lifeguard": dict(
        regiment="The Earl of Essex's Lifeguard of Horse", page="/parliamentarian/horse-regiments/earl-of-essex-s-lifeguard",
        colours="Orange-tawny, with his motto VIRTUTIS COMES INVIDIA on a white scroll",
        spec=dict(kind="cornet", field="orange", devices=[("scroll", "white", 1)])),
    "manchester-horse": dict(
        regiment="The Earl of Manchester's Regiment of Horse", page="/parliamentarian/horse-regiments/earl-of-manchester",
        colours="Green, fringed green and yellow, with the motto TRUTH AND PEACE, as the Earl's own cornet was; his "
                "troops' were of several colours", spec=dict(kind="cornet", field="green", border="yellow", devices=[("scroll", "yellow", 1)])),
    "hesilrige-horse": dict(
        regiment="Sir Arthur Hesilrige's Regiment of Horse", page="/parliamentarian/horse-regiments/sir-arthur-hesilrigge",
        colours="Green, as the regiment's cornets were; Sir Arthur's own showed an anchor fixed in the clouds and the "
                "motto ONLY IN HEAVEN", spec=dict(kind="cornet", field="green")),
    "fleetwood-horse": dict(
        regiment="Colonel Charles Fleetwood's Regiment of Horse", page="/new-model-army/horse-regiments/charles-fleetwood",
        colours="Blue, fringed blue and yellow, as his cornet was in the Eastern Association, with an arm wielding a "
                "sword from a cloud and the motto GOD IS MY STRENGTH", spec=dict(kind="cornet", field="blue", border="yellow")),
    "kings-lifeguard-horse": dict(
        regiment="The King's Lifeguard Regiment of Horse", page="/royalist/horse-regiments/kings-lifeguard",
        colours="Red, with extra-wide gold fringing, a crown and the royal cipher, as a cornet that was probably theirs "
                "and was taken by Essex's army between 1642 and 1644", spec=dict(kind="cornet", field="red", border="gold")),
    "queens-horse": dict(
        regiment="The Queen's Regiment of Horse", page="/royalist/horse-regiments/the-queen",
        colours="Blue, sown with gold fleurs-de-lis: a cornet like this with Henrietta Maria's monogram, fringed blue "
                "and gold, was taken at Naseby", spec=dict(kind="cornet", field="blue", border="gold", devices=[("fleur", "gold", 4)])),
    "montrose-horse": dict(
        regiment="The Marquis of Montrose's Troop of Horse", page="/scots-royalist/horse-regiments/marquis-of-montrose",
        colours="White, with a gold laurel and the motto MAGNIS, AUT EXCIDAM AUSIS, as Blount recorded it",
        spec=dict(kind="cornet", field="white", devices=[("laurel", "gold", 1)])),
    # ── The King's horse ─────────────────────────────────────────────────────────────────────────────────────
    "northampton-horse": dict(
        regiment="The Earl of Northampton's Regiment of Horse", page="/royalist/horse-regiments/earl-of-northampton",
        colours="Blue, fringed blue and white", spec=dict(kind="cornet", field="blue", border="white")),
    "maurice-horse": dict(
        regiment="Prince Maurice's Regiment of Horse", page="/royalist/horse-regiments/prince-maurice",
        colours="Red: Symonds saw seven red cornets, their designs not noted", spec=dict(kind="cornet", field="red")),
    "aston-horse": dict(
        regiment="Sir Arthur Aston's Regiment of Horse", page="/royalist/horse-regiments/sir-arthur-aston",
        colours="Black, fringed black and white, the troops' cornets differenced by white crosses potent, as Symonds "
                "saw them in April 1644", spec=dict(kind="cornet", field="black", border="white", devices=[("cross", "white", 1)])),
    "charles-gerard-horse": dict(
        regiment="Charles Gerard's Regiment of Horse", page="/royalist/horse-regiments/sir-charles-gerard",
        colours="Red, as his own cornet was, with a globe and the motto 'at all that's round'",
        spec=dict(kind="cornet", field="red")),
    "stawell-horse": dict(
        regiment="Sir Edward Stawell's Regiment of Horse", page="/royalist/horse-regiments/sir-edward-stawell",
        colours="White, as carried in 1644", spec=dict(kind="cornet", field="white")),
    "cary-horse": dict(
        regiment="Sir Horatio Cary's Regiment of Horse", page="/royalist/horse-regiments/sir-horatio-cary",
        colours="Red, as Symonds saw them in April 1644, the colonel's showing a fox pulling a roundhead by the ears "
                "with the motto 'come out you cuckold'", spec=dict(kind="cornet", field="red")),
    # ── The Scots' horse ─────────────────────────────────────────────────────────────────────────────────────
    "strachan-horse": dict(
        regiment="Colonel Archibald Strachan's Regiment of Horse", page="/covenanter/horse-regiments/archibald-strachan",
        colours="Red, fringed red and white, with a sword and a gold star, as Captain Govan's troop's cornet was",
        spec=dict(kind="cornet", field="red", border="white", devices=[("star", "gold", 1)])),
}

# (battles, unit name, foot/horse/dragoons, flag)
UNITS = [
    (("lostwithiel", "newbury-1643", "newbury-1644"), "Essex's foot (1)", "foot", "essex-foot"),
    (("lostwithiel", "newbury-1643", "newbury-1644"), "Essex's foot (2)", "foot", "essex-foot"),
    (("lostwithiel", "newbury-1644"), "Essex's foot (3)", "foot", "essex-foot"),
    (("lostwithiel",), "Essex's foot (4)", "foot", "essex-foot"),
    (("hopton-heath",), "Sir John Gell's foot", "foot", "gell-foot"),
    (("cheriton", "lansdown", "roundway-down"), "Waller's foot (1)", "foot", "waller-foot"),
    (("cheriton", "lansdown", "roundway-down"), "Waller's foot (2)", "foot", "waller-foot"),
    (("cropredy-bridge",), "Waller's foot", "foot", "waller-foot"),
    (("cropredy-bridge",), "Waller's foot at the ford", "foot", "waller-foot"),
    (("cropredy-bridge",), "Colonel Weldon's Kentish Regiment", "foot", "weldon-foot"),
    (("stow-on-the-wold",), "Birch's foot", "foot", "birch-foot"),
    (("naseby",), "Montagu's Regiment", "foot", "montagu-foot"),
    (("naseby",), "Pickering's Regiment", "foot", "pickering-foot"),
    (("naseby",), "Sir Hardress Waller's Regiment", "foot", "hardress-waller-foot"),
    (("naseby",), "Rainsborough's Regiment", "foot", "rainsborough-foot"),
    (("langport",), "Rainsborough's musketeers (1)", "foot", "rainsborough-foot"),
    (("langport",), "Rainsborough's musketeers (2)", "foot", "rainsborough-foot"),
    (("langport",), "Rainsborough's musketeers (3)", "foot", "rainsborough-foot"),
    (("cheriton",), "Hopton's foot (1)", "foot", "hopton-foot"),
    (("cheriton",), "Hopton's foot (2)", "foot", "hopton-foot"),
    (("edgehill",), "Charles Gerard's brigade", "foot", "gerard-foot"),
    (("newbury-1643",), "Charles Gerard's two regiments", "foot", "gerard-foot"),
    (("langport",), "Colonel Wise's Welsh Regiment", "foot", "wise-foot"),
    (("langport",), "Colonel Slaughter's Welsh Regiment", "foot", "slaughter-foot"),
    (("dunbar-1650",), "Colin Pitscottie's brigade", "foot", "pitscottie-foot"),
    (("marston-moor",), "The Earl of Crawford-Lindsay's brigade", "foot", "crawford-lindsay-foot"),
    (("kilsyth",), "The Earl of Crawford-Lindsay's Regiment", "foot", "crawford-lindsay-foot"),
    (("dunbar-1650",), "John Innes' brigade", "foot", "innes-foot"),
    (("aberdeen-1644",), "Lord Balfour of Burleigh's Fife Regiment", "foot", "balfour-of-burleigh-foot"),
    (("inverlochy", "kilsyth"), "The Marquess of Argyll's Regiment", "foot", "argyll-foot"),
    (("aberdeen-1644",), "Lord Forbes' Regiment", "foot", "aberdeenshire-foot"),
    (("adwalton-moor",), "Sir Thomas Fairfax's horse", "horse", "fairfax-horse"),
    (("winceby",), "Sir Thomas Fairfax's horse (1)", "horse", "fairfax-horse"),
    (("winceby",), "Sir Thomas Fairfax's horse (2)", "horse", "fairfax-horse"),
    (("winceby",), "Sir Thomas Fairfax's horse (3)", "horse", "fairfax-horse"),
    (("nantwich",), "Sir Thomas Fairfax's own troop", "horse", "fairfax-horse"),
    (("marston-moor", "naseby"), "Sir Thomas Fairfax's Regiment", "horse", "fairfax-horse"),
    (("langport",), "Major Bethel's division of Fairfax's Regiment", "horse", "fairfax-horse"),
    (("naseby",), "Colonel Butler's Regiment", "horse", "butler-horse"),
    (("naseby",), "Commissary General Ireton's Regiment", "horse", "ireton-horse"),
    (("naseby",), "Colonel Sheffield's Regiment", "horse", "sheffield-horse"),
    (("naseby",), "Colonel Fiennes's Regiment", "horse", "john-fiennes-horse"),
    (("powick-bridge",), "Nathaniel Fiennes's troops", "horse", "nathaniel-fiennes-horse"),
    (("bristol-1643",), "Fiennes's horse", "horse", "nathaniel-fiennes-horse"),
    (("edgehill",), "Sir William Balfour's Regiment", "horse", "balfour-horse"),
    (("cheriton", "newbury-1644"), "Balfour's horse (1)", "horse", "balfour-horse"),
    (("cheriton", "newbury-1644"), "Balfour's horse (2)", "horse", "balfour-horse"),
    (("cheriton", "newbury-1644"), "Balfour's horse (3)", "horse", "balfour-horse"),
    (("newbury-1644",), "Balfour's horse (4)", "horse", "balfour-horse"),
    (("hopton-heath",), "Brereton's horse", "horse", "brereton-horse"),
    (("cropredy-bridge", "lansdown", "roundway-down"), "Waller's horse (1)", "horse", "waller-horse"),
    (("cropredy-bridge", "lansdown", "roundway-down"), "Waller's horse (2)", "horse", "waller-horse"),
    (("cropredy-bridge", "lansdown", "roundway-down"), "Waller's horse (3)", "horse", "waller-horse"),
    (("cropredy-bridge",), "Waller's horse at the ford", "horse", "waller-horse"),
    (("cheriton", "lansdown", "roundway-down"), "Waller's dragoons", "dragoons", "waller-dragoons"),
    (("edgehill",), "The Earl of Essex's Lifeguard", "horse", "essex-lifeguard"),
    (("marston-moor",), "The Earl of Manchester's Regiment", "horse", "manchester-horse"),
    (("naseby",), "The Earl of Northampton's Regiment", "horse", "northampton-horse"),
    (("cropredy-bridge",), "The Earl of Northampton's brigade (1)", "horse", "northampton-horse"),
    (("cropredy-bridge",), "The Earl of Northampton's brigade (2)", "horse", "northampton-horse"),
    (("hopton-heath",), "Northampton's horse (1)", "horse", "northampton-horse"),
    (("hopton-heath",), "Northampton's horse (2)", "horse", "northampton-horse"),
    (("edgehill", "naseby", "lansdown"), "Prince Maurice's Regiment", "horse", "maurice-horse"),
    (("newbury-1644", "lostwithiel"), "Maurice's horse", "horse", "maurice-horse"),
    (("bristol-1643",), "Colonel Arthur Aston's Regiment", "horse", "aston-horse"),
    (("rowton-heath",), "Lord Gerard's brigade", "horse", "charles-gerard-horse"),
    (("cheriton",), "Stawell's horse (1)", "horse", "stawell-horse"),
    (("cheriton",), "Stawell's horse (2)", "horse", "stawell-horse"),
    (("naseby",), "Sir Horatio Cary's Regiment", "horse", "cary-horse"),
    (("dunbar-1650",), "Strachan's horse (1)", "horse", "strachan-horse"),
    (("dunbar-1650",), "Strachan's horse (2)", "horse", "strachan-horse"),
    (("dunbar-1650",), "Strachan's lancers", "horse", "strachan-horse"),
    (("newbury-1643",), "The Red Regiment", "foot", "london-red"),
    (("newbury-1643",), "The Blue Regiment", "foot", "london-blue"),
    (("cropredy-bridge",), "The Tower Hamlets Trained Bands", "foot", "tower-hamlets-foot"),
    (("naseby",), "The King's Regiment of Foot", "foot", "kings-lifeguard-foot"),
    (("aberdeen-1644",), "The Aberdeenshire Fencibles", "foot", "aberdeenshire-foot"),
    (("lansdown", "roundway-down"), "Haselrig's Lobsters", "horse", "hesilrige-horse"),
    (("lansdown",), "Haselrig's horse", "horse", "hesilrige-horse"),
    (("cheriton",), "Haselrig's London Lobsters", "horse", "hesilrige-horse"),
    (("cropredy-bridge",), "Sir Arthur Haselrig's Regiment", "horse", "hesilrige-horse"),
    (("marston-moor",), "Fleetwood's Regiment", "horse", "fleetwood-horse"),
    (("edgehill", "cropredy-bridge", "naseby"), "The King's Lifeguard of Horse", "horse", "kings-lifeguard-horse"),
    (("lostwithiel", "rowton-heath"), "The King's Life Guard", "horse", "kings-lifeguard-horse"),
    (("naseby",), "The Queen's Regiment", "horse", "queens-horse"),
    (("newbury-1644",), "The Queen's Regiment of horse", "horse", "queens-horse"),
    (("philiphaugh",), "Montrose's troop of horse", "horse", "montrose-horse"),
]


def src(key):
    return f"/flags/regiments/{key}.svg"


def kind_of(unit_id):
    if "dragoon" in unit_id:
        return "dragoons"
    if any(w in unit_id for w in ("horse", "cavalry", "cuirass", "lancer", "ironside", "harquebus", "gallop", "lifeguard", "reiver")):
        return "horse"
    return "foot"


def base_name(name):
    for tail in (", pikes", ", musketeers"):
        if tail in name:
            return name[: name.index(tail)]
    return name


def apply(battle, used):
    """Puts each regiment's flag on its units in a battle's forces; `used` collects the UNITS entries that found one"""
    for force in battle["forces"]:
        for brigade in force["brigades"]:
            for unit in brigade.get("units", []):
                name = base_name(unit.get("name", ""))
                for i, (bids, uname, kind, key) in enumerate(UNITS):
                    if battle["id"] in bids and name == uname and kind_of(unit["unit"]) == kind:
                        unit["flag"] = src(key)
                        used.add((i, battle["id"]))


def write_flags():
    out = ROOT / "public/flags/regiments"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.svg"):
        f.unlink()
    for key, f in FLAGS.items():
        (out / f"{key}.svg").write_text(svg(f["spec"]))
    info = {src(k): dict(regiment=f["regiment"], colours=f["colours"], source=WIKI + f["page"]) for k, f in FLAGS.items()}
    (ROOT / "src/data/regimental-flags.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n")


def check(used):
    """Every UNITS entry should have found its unit in each of its battles"""
    missing = [(bid, uname) for i, (bids, uname, _, _) in enumerate(UNITS) for bid in bids if (i, bid) not in used]
    unused = set(FLAGS) - {key for *_, key in UNITS}
    if missing or unused:
        raise SystemExit(f"regimental flags: no unit for {missing}; flags with no units {sorted(unused)}")
