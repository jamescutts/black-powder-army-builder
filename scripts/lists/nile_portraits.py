"""Portraits of the commanders in Blood on the Nile's battles (scripts/forces/nile.py)

Public-domain paintings, prints and photographs from Wikimedia Commons, served from public/portraits at 250px as
the American War of Independence's are (see scripts/lists/awi_portraits.py, whose helpers these use): a full-length
picture is cut to the head (`crop`: the head's centre across and down, and the square's side, as fractions of the
picture's width and height). Run this file to fetch any that aren't there yet:

    python3 scripts/lists/nile_portraits.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import awi_portraits  # noqa: E402

FILES, PORTRAITS = {}, {}


def add(key, file, title, artist, date=None, focus="50% 20%", crop=None):
    FILES[key] = (file, crop)
    PORTRAITS[key] = awi_portraits.portrait(file, title, artist, date, "50% 50%" if crop else focus, crop)


# Titled with the name the builder finds each by: "William Hicks, Hicks Pasha" is Hicks, not Pasha
add("wolseley", "Garnet Joseph Wolseley, 1st Viscount Wolseley by Paul Albert Besnard.jpg", "Garnet Wolseley",
    "Paul-Albert Besnard", "1880", crop=(0.54, 0.17, 0.26))
add("urabi", "Ahmed Orabi 1882.png", "Ahmed Urabi", "unknown engraver", "1882", "50% 30%")
add("hicks", "William Hicks Pasha.jpg", "William Hicks, Hicks Pasha", "unknown engraver", "1884", "50% 26%")
add("mahdi", "Muhammad Ahmad al-Mahdi.jpg", "Muhammad Ahmad, the Mahdi", "unknown engraver", None, "50% 30%")
add("gordon", "Charles George Gordon by Julia Abercromby.jpg", "Charles Gordon", "Julia Abercromby", None,
    "50% 30%")
add("baker", "Valentine baker pasha.jpg", "Valentine Baker, Baker Pasha", "unknown engraver", "c. 1880", "50% 24%")
add("graham", "Warinegyptsoudan0304archuoft 0395.png", "Gerald Graham", "unknown engraver", "c. 1886",
    crop=(0.47, 0.30, 0.58))
add("stewart", "Frank Holl (1845-1888) - Major General Sir Herbert Stewart (1843–1885), KCB - 20550 - Defence "
    "Academy of the United Kingdom.jpg", "Sir Herbert Stewart", "Frank Holl", "1886", crop=(0.49, 0.19, 0.42))
add("macdonald", "Hector MacDonald (1853–1903) in uniform, 1899.png", "Hector Macdonald", "Elliott & Fry", "1899",
    crop=(0.52, 0.18, 0.40))
add("kitchener", "Hubert von Herkomer 1890 - Lord Kitchener portrait.jpg", "Herbert Kitchener",
    "Hubert von Herkomer", "1890", crop=(0.48, 0.17, 0.36))
add("khalifa", "Abdallahi ibn Muhammad, 1846-1899.jpg", "Abdallahi ibn Muhammad, the Khalifa", "unknown engraver",
    "c. 1899", "50% 30%")


def key_for(name):
    return awi_portraits.key_for(name, PORTRAITS)


if __name__ == "__main__":
    import time
    awi_portraits.PUBLIC.mkdir(parents=True, exist_ok=True)
    for key, (file, crop) in FILES.items():
        out = awi_portraits.PUBLIC / PORTRAITS[key]["src"].rsplit("/", 1)[1]
        if out.exists():
            continue
        awi_portraits.fetch(file, out, crop)
        print("fetched", out.name)
        time.sleep(6)
