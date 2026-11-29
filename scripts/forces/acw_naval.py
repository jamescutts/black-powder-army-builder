"""
Writes the American Civil War's sea battles (src/data/battles/<battle-id>.json): fought between fleets, so they have
no forces here, and each is a card on the campaign's page linking out to it on Fleet Ledger.

    python3 scripts/forces/acw_naval.py && npm run check:forces

Summaries are our own words, from Wikipedia's articles on each battle.
"""

import json

from acw_1861 import ACW, OUT, wiki

FLEET_LEDGER = "https://fleet-ledger.shakosandsprues.com/wars/american-civil-war/battles/"


def art(src, title, artist, date, page):
    return {"src": src, "title": title, "artist": artist, "date": date, "page": page}


def sea_battle(id_, name, date, summary, article, art_):
    url = FLEET_LEDGER + id_
    return {
        "id": id_,
        "name": name,
        "date": date,
        "campaign": ACW,
        "art": art_,
        "summary": summary,
        "sources": [wiki(article, article.replace("_", " ")),
                    {"label": f"The Battle of {name} (Fleet Ledger)", "url": url}],
        "fleet": {"url": url},
        "forces": [],
    }


HAMPTON_ROADS = sea_battle(
    "hampton-roads", "Hampton Roads", "8–9 March 1862",
    "The Confederate ironclad Virginia, built on the burnt hull of the Merrimack, steamed out of Norfolk to break the "
    "blockade. On the first day the Union's wooden frigates could do nothing against her armour: she rammed and sank "
    "Cumberland and burned Congress, while Minnesota ran aground. That night the Union's own ironclad, Monitor, arrived, "
    "and next morning the two fought for four hours at close range without either doing the other real harm. Virginia "
    "went back to Norfolk, the blockade held, and every wooden navy in the world was out of date.",
    "Battle_of_Hampton_Roads",
    art("https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c4/Battle_of_Hampton_Roads_3g01752u_%28cropped%29.jpg/960px-Battle_of_Hampton_Roads_3g01752u_%28cropped%29.jpg",
        "Battle between the Monitor and Merrimac", "Kurz & Allison", "1889",
        "https://commons.wikimedia.org/wiki/File:Battle_of_Hampton_Roads_3g01752u_(cropped).jpg"),
)

FORTS_JACKSON_ST_PHILIP = sea_battle(
    "forts-jackson-st-philip", "Forts Jackson and St. Philip", "18–28 April 1862",
    "New Orleans, the South's largest city and port, was guarded by two forts on the Mississippi below it and a chain "
    "of hulks across the river. Porter's mortar schooners shelled Fort Jackson for six days without silencing it, so "
    "in the dark of 24 April Farragut took his fleet through a gap cut in the barrier and ran past both forts, through "
    "fire rafts and the Confederate river squadron, losing only one ship. New Orleans surrendered to his guns; the "
    "forts, cut off behind him, gave up when their garrisons mutinied.",
    "Battle_of_Forts_Jackson_and_St._Philip",
    art("https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f4/Naval_Triumph_on_the_Mississippi_below_New_Orleans_1862_lithographh76369k.jpg/960px-Naval_Triumph_on_the_Mississippi_below_New_Orleans_1862_lithographh76369k.jpg",
        "The Splendid Naval Triumph on the Mississippi, April 24th, 1862", "Currier & Ives", "1862",
        "https://commons.wikimedia.org/wiki/File:Naval_Triumph_on_the_Mississippi_below_New_Orleans_1862_lithographh76369k.jpg"),
)

MOBILE_BAY = sea_battle(
    "mobile-bay", "Mobile Bay", "5 August 1864",
    "Mobile was the last Confederate port on the Gulf still open east of the Mississippi. Farragut led his fleet in "
    "past Fort Morgan, the wooden ships lashed in pairs with the monitors between them and the fort. When the leading "
    "monitor Tecumseh struck a mine and went down in minutes, the line faltered under the fort's guns, until Farragut "
    "took his flagship Hartford on through the minefield. Inside the bay the ironclad Tennessee took on the whole "
    "Union fleet alone and was battered into surrender; the forts fell within the month, though the city held out.",
    "Battle_of_Mobile_Bay",
    art("https://thumb.wikimedia.org/wikipedia/commons/thumb/4/48/Bataille_de_la_baie_de_Mobile_par_Louis_Prang_%281824-1909%29.jpg/960px-Bataille_de_la_baie_de_Mobile_par_Louis_Prang_%281824-1909%29.jpg",
        "Battle of Mobile Bay", "Julian O. Davidson, published by Louis Prang", "1886",
        "https://commons.wikimedia.org/wiki/File:Bataille_de_la_baie_de_Mobile_par_Louis_Prang_(1824-1909).jpg"),
)

BATTLES = (HAMPTON_ROADS, FORTS_JACKSON_ST_PHILIP, MOBILE_BAY)

if __name__ == "__main__":
    for b in BATTLES:
        (OUT / f"{b['id']}.json").write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n")
        print(f"{b['name']}: on Fleet Ledger")
