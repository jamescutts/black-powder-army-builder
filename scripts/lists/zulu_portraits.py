"""Portraits of the Anglo-Zulu War's commanders, for Zulu!

Public-domain photographs, paintings and engravings from Wikimedia Commons, each cut to the head and served from
public/portraits at 250px, as awi_portraits.py does (`crop`: the head's centre across and down, and the square's
side, as fractions of the picture's width and height). Three of the 24th's officers come from one page of The
Illustrated London News, so each of theirs is named for him. Run this file to fetch any that aren't there yet:

    python3 scripts/lists/zulu_portraits.py

There are none on Commons of Charles Pearson, Piet Uys, Hamu kaNzibe, Mehlokazulu kaSihayo, Mnyamana Buthelezi,
Godide kaNdlela or Mbilini waMswati, nor of most of the company and battalion commanders.
"""

import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import awi_portraits  # noqa: E402
from awi_portraits import PUBLIC, fetch, local_name  # noqa: E402

BRITISH, ZULU = ["zulu-british"], ["zulu-kingdom"]
ILN = "The Zulu War; Officers of the 24th Regiment Killed at Isandula.jpg"

PORTRAITS = {}
FILES = {}
# Each general with the side he fought for, so the builder finds him by name only on that side's lists
ZULU_GENERALS = {}


def general(key, sides, file, title, artist, date, crop, width=None):
    name = local_name(file, crop)
    if file == ILN:
        name = name.replace("-head-250.", f"-{key}-head-250.")
    FILES[key] = (file, crop, width, name)
    PORTRAITS[key] = {"src": "/portraits/" + name, "title": title, "artist": artist,
                      "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(file.replace(" ", "_")),
                      "focus": "50% 50%", **({"date": date} if date else {})}
    ZULU_GENERALS[key] = sides


general("chelmsford", BRITISH, "Portrait of Frederic Thesiger, Lord Chelmsford.jpg", "Lord Chelmsford",
        "Lock & Whitfield", "c. 1877–1882", (0.50, 0.30, 0.36))
general("wood", BRITISH, "Sir Evelyn Wood, by Herbert Rose Barraud.jpg", "Evelyn Wood", "Herbert Rose Barraud",
        "late 1880s", (0.47, 0.26, 0.35))
general("buller", BRITISH, "General Sir Redvers Henry Buller (1839-1908) c.1882.jpg", "Redvers Buller",
        "unknown photographer", "c. 1882", (0.47, 0.30, 0.60))
general("pulleine", BRITISH, ILN, "Henry Pulleine", "The Illustrated London News", "1879", (0.322, 0.198, 0.16), 1920)
general("mostyn", BRITISH, ILN, "William Mostyn", "The Illustrated London News", "1879", (0.678, 0.20, 0.16), 1920)
general("cavaye", BRITISH, ILN, "Charles Cavaye", "The Illustrated London News", "1879", (0.333, 0.75, 0.16), 1920)
general("chard", BRITISH, "John Chard.jpg", "John Chard", "Lock & Whitfield", "1881", (0.52, 0.25, 0.58))
general("bromhead", BRITISH, "Lieutenant Gonville Bromhead.jpg", "Gonville Bromhead", "unknown engraver", None,
        (0.47, 0.24, 0.60))
general("russell", BRITISH, "Major John Cecil Russell 1874.jpg", "Cecil Russell", "unknown photographer", "1874",
        (0.50, 0.27, 0.22))
general("glyn", BRITISH, "Richard Thomas Glyn.jpg", "Richard Glyn", "unknown photographer", "c. 1879",
        (0.50, 0.33, 0.60))
general("drury_lowe", BRITISH, "Sir Drury Curzon Drury-Lowe, negative, 1883 (by Alexander Bassano; NPG x96561).png",
        "Drury Drury-Lowe", "Alexander Bassano", "1883", (0.50, 0.37, 0.50))
general("marshall", BRITISH, "General Marshall 001.jpg", "Frederick Marshall", "unknown artist", "1893",
        (0.41, 0.29, 0.60))
general("leet", BRITISH, "Knox Leet.jpg", "William Knox Leet", "unknown engraver", "1888", (0.43, 0.28, 0.45))
general("moriarty", BRITISH, "David B. Moriarty.jpg", "David Moriarty", "unknown photographer", "before 1879",
        (0.42, 0.37, 0.85))
general("dabulamanzi", ZULU, "Dabulamanzi, crop.jpg", "Dabulamanzi kaMpande", "W. I. Mosses", "1879",
        (0.48, 0.36, 0.60))
general("ntshingwayo", ZULU, "Nthsingwayo kaMahole.jpg", "Ntshingwayo kaMahole", "unknown photographer", "1879",
        (0.565, 0.30, 0.17))


def key_for(name):
    """The portrait of the general a force or side names, if exactly one fits his surname and first initial"""
    return awi_portraits.key_for(name, PORTRAITS)


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for key, (file, crop, width, name) in FILES.items():
        out = PUBLIC / name
        if out.exists():
            continue
        fetch(file, out, crop, width)
        print("fetched", out.name)
        time.sleep(6)
