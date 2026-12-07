"""Portraits of the American War of Independence's generals, for Rebellion! and Epic Battles: Revolution!

Public-domain paintings and prints from Wikimedia Commons, served from public/portraits at 250px under the name
scripts/localise-images.mjs gives a Commons thumbnail (see scripts/forces/local_images.py); `page` credits each.
A full-length portrait whose face would be lost in a small round crop is cut to the head here, from Commons' 500px
thumbnail, and served as <name>-head-250.jpg (`crop`: the head's centre across and down, and the square's side, as
fractions of the picture's width and height). Run this file to fetch any that aren't there yet:

    python3 scripts/lists/awi_portraits.py
"""

import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "forces"))
from commanders import thumb  # noqa: E402
from local_images import file_name  # noqa: E402

PUBLIC = Path(__file__).resolve().parents[2] / "public" / "portraits"


def local_name(file, crop=None):
    name = file_name(thumb(file))
    return name.replace("-250.", "-head-250.").rsplit(".", 1)[0] + ".jpg" if crop else name


def portrait(file, title, artist, date=None, focus="50% 20%", crop=None):
    p = {"src": "/portraits/" + local_name(file, crop), "title": title, "artist": artist,
         "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(file.replace(" ", "_")),
         "focus": focus}
    if date:
        p["date"] = date
    return p


FILES = {}


def add(key, file, title, artist, date=None, focus="50% 20%", crop=None):
    FILES[key] = (file, crop)
    PORTRAITS[key] = portrait(file, title, artist, date, "50% 50%" if crop else focus, crop)


PORTRAITS = {}
add("cornwallis", "Charles Cornwallis, 1st Marquess Cornwallis.png", "Charles, Earl Cornwallis", "Thomas Gainsborough",
    "1783", crop=(0.53, 0.25, 0.48))
add("howe", "WilliamHowe1777ColorMezzotint.jpeg", "Sir William Howe", "Richard Purcell", "1777",
    crop=(0.54, 0.21, 0.42))
add("tarleton", "Banastre-Tarleton-by-Joshua-Reynolds (cropped).jpg", "Banastre Tarleton", "Joshua Reynolds", "1782",
    crop=(0.50, 0.20, 0.42))
add("riedesel", "Portret Friedricha Adolpha Riedesel, barona Eisenbach.jpg", "Friedrich Adolf Riedesel",
    "Johann Heinrich Schröder", "c. 1795", "50% 34%")
add("gage", "Thomas Gage John Singleton Copley (cropped).jpeg", "Thomas Gage", "John Singleton Copley", "c. 1768",
    crop=(0.41, 0.255, 0.36))
add("carleton", "Guy Carleton.jpg", "Guy Carleton", "unknown artist", "c. 1760", "50% 18%")
add("burgoyne", "General John Burgoyne - Reynolds c. 1766.jpg", "John Burgoyne", "Joshua Reynolds", "c. 1766",
    crop=(0.54, 0.19, 0.36))
add("clinton", "Henry Clinton (British Army officer, born 1730).jpg", "Sir Henry Clinton", "Andrea Soldi", "1762",
    crop=(0.46, 0.18, 0.36))
add("washington", "Gilbert Stuart Williamstown Portrait of George Washington.jpg", "George Washington",
    "Gilbert Stuart", "1803", "50% 24%")
add("gates", "HoratioGatesByStuart crop.jpg", "Horatio Gates", "Gilbert Stuart", "1793-1794", "50% 20%")
add("morgan", "DanielMorgan.jpeg", "Daniel Morgan", "Charles Willson Peale", "c. 1794", "50% 36%")
add("lafayette", "Gilbert du Motier Marquis de Lafayette (cropped).jpg", "Marquis de Lafayette",
    "Joseph-Désiré Court", "1834", "50% 20%")
add("greene", "Nathanael Greene by John Trumbull 1792 (cropped).jpeg", "Nathanael Greene", "John Trumbull", "1792",
    "50% 30%")
add("arnold", "Benedict Arnold 1color (crop).jpg", "Benedict Arnold", "Thomas Hart", "1776", "50% 20%")
add("steuben", "Baron Steuben by Peale, 1780.jpg", "Baron von Steuben", "Charles Willson Peale", "1780", "50% 24%")
add("rochambeau", "Charles Willson Peale, Comte de Rochambeau.jpg", "Comte de Rochambeau", "Charles Willson Peale",
    "1782", "50% 30%")
add("lauzun", "Armand Louis de Gontaut (1747-1793), French nobleman.jpg", "Armand Louis de Gontaut, Duc de Lauzun",
    "Joseph-Désiré Court", "c. 1834", "50% 18%")


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for key, (file, crop) in FILES.items():
        out = PUBLIC / PORTRAITS[key]["src"].rsplit("/", 1)[1]
        if out.exists():
            continue
        url = thumb(file, 500 if crop else 250)
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "black-powder-army-builder image copier"})).read()
        if crop:
            # The head, as a square, at 250px
            fx, fy, side = crop
            with tempfile.NamedTemporaryFile(suffix=".jpg") as tmp:
                tmp.write(data)
                tmp.flush()
                w, h = map(int, subprocess.check_output(["magick", "identify", "-format", "%w %h", tmp.name]).split())
                s = int(side * w)
                x, y = max(0, int(fx * w - s / 2)), max(0, int(fy * h - s * 0.45))
                subprocess.run(["magick", tmp.name, "-crop", f"{s}x{s}+{x}+{y}", "+repage", "-resize", "250x250",
                                "-quality", "88", str(out)], check=True)
        else:
            out.write_bytes(data)
        print("fetched", out.name)
        time.sleep(6)
