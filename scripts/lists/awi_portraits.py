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
    if crop:
        return name.replace("-250.", "-head-250.").rsplit(".", 1)[0] + ".jpg"
    return name if name.endswith(".jpg") else name.rsplit(".", 1)[0] + ".jpg"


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

# The brigade, wing and column commanders in the historical forces, and the sides' leaders who had none above:
# each with the side he fought for, so the builder finds him by name only on that side's lists (see AWI_GENERALS)
CROWN, REBELS = ["rebellion-crown", "ebr-british"], ["rebellion-rebels", "ebr-continental"]
AWI_GENERALS = {}


def general(key, sides, *args, **kwargs):
    add(key, *args, **kwargs)
    AWI_GENERALS[key] = sides


general("ten_broeck", REBELS, "Abraham Ten Broeck (1734-1810).jpg", "Abraham Ten Broeck", "John Roberts", "1796–1800",
        crop=(0.43, 0.30, 0.40))
general("de_peyster", CROWN, "Capt. De Peyster (NYPL Hades-257512-EM15436) (cropped).jpg", "Abraham de Peyster",
        "unknown engraver", None, "50% 22%")
general("hamilton", REBELS, "Alexander Hamilton (NPG).jpg", "Alexander Hamilton", "John Trumbull", "1806", "50% 22%")
general("leslie", CROWN, "General Alexander Leslie by Thomas Gainsborough.jpg", "Alexander Leslie",
        "Thomas Gainsborough", None, "50% 25%")
general("mcdougall", REBELS, "AlexanderMcdougall.jpg", "Alexander McDougall", "H. B. Hall", None, "50% 25%")
general("wayne", REBELS, "Anthony Wayne, uniform.jpg", "Anthony Wayne", "James Sharples", "c. 1795", "50% 22%")
general("st_clair", REBELS, "ArthurStClairOfficialPortrait-restored.jpg", "Arthur St Clair", "Charles Willson Peale",
        "1782–1784", "50% 22%")
general("donop", CROWN, "Carl Aemil Ulrich von Donop (1732-1777).jpg", "Carl von Donop", "unknown artist",
        crop=(0.50, 0.11, 0.32))
general("ohara", CROWN, "Gen. Charles O'Hara (NYPL b12349153-em6352) (cropped).jpg", "Charles O'Hara",
        "unknown engraver", crop=(0.50, 0.36, 0.62))
general("c_scott", REBELS, "Portrait of Charles Scott.jpg", "Charles Scott", "unknown artist", None, "50% 22%")
general("poor", REBELS, "Enoch Poor, General, American Revolutionary War.png", "Enoch Poor", "U. D. Tenney", "1873",
        "50% 22%")
general("marion", REBELS, "General Francis Marion (NYPL b13050113-421073).tiff", "Francis Marion", "unknown engraver",
        crop=(0.50, 0.27, 0.45))
general("f_smith", CROWN, "Francis Cotes (1726-1770) - Lieutenant Colonel Francis Smith (1723–1791), 10th Regiment of Foot, "
        "1764 - NAM. 1969-09-33 - National Army Museum.jpg", "Francis Smith", "Francis Cotes", "1764",
        crop=(0.55, 0.22, 0.30))
general("lossberg", CROWN, "Friedrich Wilhelm von Lossberg.jpg", "Friedrich Wilhelm von Lossberg", "unknown artist",
        None, "50% 22%")
general("knox", REBELS, "Charles Peale Polk - Henry Knox - NPG.73.11 - National Portrait Gallery.jpg", "Henry Knox",
        "Charles Peale Polk", "1783", "50% 25%")
general("huger", REBELS, "Isaac Huger.jpg", "Isaac Huger", "unknown artist", None, "50% 25%")
general("shelby", REBELS, "Isaac shelby.jpg", "Isaac Shelby", "Matthew Harris Jouett", "c. 1820", "50% 25%")
general("putnam", REBELS, "Israel putnam portrait.jpg", "Israel Putnam", "Fabronius", "1864", crop=(0.53, 0.20, 0.36))
general("ji_hamilton", CROWN, "James Hamilton.jpg", "James Inglis Hamilton", "Joshua Reynolds", "1756",
        crop=(0.47, 0.22, 0.36))
general("ewald", CROWN, "JohannvonEwald.jpg", "Johann Ewald", "C. A. Jensen, after H. J. Aldenrath", "1835",
        crop=(0.45, 0.30, 0.62))
general("rall", CROWN, "Col. Rahl from Trumbull's Battle of Trenton (NYPL b12349149-em5598).jpg", "Johann Rall",
        "after John Trumbull", crop=(0.45, 0.42, 0.60))
general("acland", CROWN, "Joshua Reynolds (1723-1792) - Colonel John Dyke Acland (1746–1778), MP - 922316 - "
        "National Trust.jpg", "John Dyke Acland", "Joshua Reynolds", "1769", crop=(0.56, 0.20, 0.30))
general("cadwalader", REBELS, "Charles Willson Peale, American - Portrait of John and Elizabeth Lloyd Cadwalader and "
        "their Daughter Anne - Google Art Project.jpg", "John Cadwalader", "Charles Willson Peale", "1772",
        crop=(0.63, 0.21, 0.24))
general("je_howard", REBELS, "John Eager Howard.jpg", "John Eager Howard", "Rembrandt Peale", "1825", "50% 22%")
general("jf_mercer", REBELS, "Gov. John Francis Mercer - Robert Field 1803.jpg", "John Francis Mercer", "Robert Field",
        "1803", "50% 25%")
general("simcoe", CROWN, "Portrait of Sir John Graves Simcoe (cropped).jpg", "John Graves Simcoe",
        "Jean-Laurent Mosnier", "1791", "50% 20%")
general("maitland", CROWN, "Colonel the Honourable John Maitland.jpg", "John Maitland", "Joshua Reynolds", None,
        "50% 22%")
general("jm_scott", REBELS, "John Morin Scott (American Revolution brigadier general).jpg", "John Morin Scott",
        "unknown artist", "c. 1777", "50% 22%")
general("stark", REBELS, "General John Stark - Ulysses Tenney, c1790 (Manchester Hist Assoc MHA 316) crop.jpg",
        "John Stark", "Ulysses Dow Tenney", "c. 1790", "50% 22%")
general("sullivan", REBELS, "Major General John Sullivan.jpg", "John Sullivan", "A. Tenney", None, "50% 22%")
general("spencer", REBELS, "Joseph Spencer, major-general of the Continental troops.jpg", "Joseph Spencer",
        "unknown artist", None, "50% 25%")
general("heister", CROWN, "Philipp Leopold von Heister.jpg", "Leopold von Heister", "Johann Werner Kobold", "1776",
        "50% 22%")
general("gist", REBELS, "Portrait of Mordecai Gist.jpg", "Mordecai Gist", "Charles Willson Peale", "1774", "50% 22%")
general("o_williams", REBELS, "Otho Holland Williams.jpg", "Otho Holland Williams", "Charles Willson Peale", "1784",
        "50% 20%")
general("ferguson", CROWN, "Patrick Ferguson.jpg", "Patrick Ferguson", "unknown artist", "1774–1777",
        crop=(0.50, 0.37, 0.62))
general("sargent", REBELS, "Paul Dudley Sargent.jpg", "Paul Dudley Sargent", "Winthrop Sargent", None, "50% 25%")
general("r_butler", REBELS, "Richard butler.jpg", "Richard Butler", "John Trumbull", "1790", crop=(0.50, 0.33, 0.50))
general("caswell", REBELS, "Richard Caswell (governor).jpg", "Richard Caswell", "unknown artist", None, "50% 20%")
general("pigot", CROWN, "RobertPigotByFrancisCotes.jpg", "Robert Pigot", "Francis Cotes", "1765",
        crop=(0.50, 0.19, 0.30))
general("elbert", REBELS, "Samuel-elbert 001.webp", "Samuel Elbert", "unknown artist", crop=(0.50, 0.38, 0.55))
general("fraser", CROWN, "Simon Fraser3.jpg", "Simon Fraser", "unknown engraver", crop=(0.50, 0.33, 0.60))
general("musgrave", CROWN, "Sir Thomas Musgrave, 7th Baronet (cropped).jpg", "Thomas Musgrave",
        "Georg Siegmund Facius", "1797", crop=(0.48, 0.22, 0.42))
general("sumter", REBELS, "ThomasSumterByRembrandtPeale.jpg", "Thomas Sumter", "Rembrandt Peale", "c. 1796", "50% 25%")
general("knyphausen", CROWN, "Wilhelm von Knyphausen.jpg", "Wilhelm von Knyphausen", "unknown engraver",
        crop=(0.47, 0.23, 0.50))
general("stirling", REBELS, "Gen. Lord Stirling (NYPL Hades-254300-EM13320) (cropped).tiff",
        "William Alexander, Lord Stirling", "unknown engraver", None, "50% 22%")
general("w_douglas", REBELS, "Colonel William Douglas.jpg", "William Douglas", "unknown engraver",
        crop=(0.47, 0.18, 0.45))
general("erskine", CROWN, "Sir William Erskine, 1st Bt.jpg", "William Erskine", "Samuel William Reynolds", "1800",
        "50% 22%")
general("grayson", REBELS, "William Grayson (1740-1790).jpg", "William Grayson", "unknown artist",
        crop=(0.50, 0.36, 0.80))
general("phillips", CROWN, "Portrait of William Phillips by Francis Cotes (cropped).jpg", "William Phillips",
        "Francis Cotes", "1764", crop=(0.48, 0.17, 0.32))
general("smallwood", REBELS, "General William Smallwood SC-000580.jpg", "William Smallwood", "Robert Edge Pine",
        "1785–1788", "50% 22%")
general("w_washington", REBELS, "William Washington (cropped).jpg", "William Washington", "Charles Willson Peale",
        "1784", "50% 22%")
# Titled as the forces name them, as that's how the builder finds them: "Major the Earl of Balcarres", "Colonel Lord
# Rawdon"
general("balcarres", CROWN, "Oberst Alexander Lindsay - Earl of Balcarres.jpg", "The Earl of Balcarres",
        "unknown engraver", "c. 1825", crop=(0.42, 0.20, 0.48))
general("rawdon", CROWN, "Francis Rawdon, first Marquis of Hastings (NYPL Hades-287529-1253565).jpg", "Lord Rawdon",
        "unknown engraver", "1792", crop=(0.59, 0.16, 0.26))

RANKS = {"general", "major", "brigadier", "brigadiers", "lieutenant", "colonel", "captain", "en", "second", "sir",
         "the", "lord", "earl", "of", "baron", "comte", "generals", "commandant", "chief", "brevet", "prince"}
PARTICLES = {"von", "de", "du", "van"}


def _key(name):
    """A name as its surname and first initial, ranks and particles aside: "Brigadier-General John Stark" → stark, j"""
    import unicodedata
    name = unicodedata.normalize("NFKD", name.split(",")[0]).encode("ascii", "ignore").decode().lower()
    words = [w for w in name.replace("-", " ").replace(".", "").replace("'", "").split()
             if w not in RANKS and w not in PARTICLES]
    return (words[-1], words[0][0] if len(words) > 1 else "") if words else None


def key_for(name, portraits=None):
    """The portrait of the general a force or side names, if exactly one fits his surname and first initial"""
    k = _key(name) if name else None
    if not k:
        return None
    found = [key for key, p in (PORTRAITS if portraits is None else portraits).items()
             if (pk := _key(p["title"])) and pk[0] == k[0] and (not k[1] or not pk[1] or pk[1] == k[1])]
    return found[0] if len(found) == 1 else None


def fetch(file, out, crop=None, width=None):
    """Saves a Commons file at out as a 250px JPEG: whole, or the square `crop` cuts from it (from `width`px
    across, 500 if not given; wider for a face that's small in a picture of several)"""
    url = ("https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(file.replace(" ", "_"))
           + f"?width={width or (500 if crop else 250)}")
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "black-powder-army-builder image copier"})).read()
    with tempfile.NamedTemporaryFile() as tmp:
        tmp.write(data)
        tmp.flush()
        if crop:
            # The head, as a square, at 250px
            fx, fy, side = crop
            w, h = map(int, subprocess.check_output(["magick", "identify", "-format", "%w %h", tmp.name + "[0]"]).split())
            s = int(side * w)
            x, y = max(0, int(fx * w - s / 2)), max(0, int(fy * h - s * 0.45))
            ops = ["-crop", f"{s}x{s}+{x}+{y}", "+repage", "-resize", "250x250"]
        else:
            ops = ["-resize", "250x>"]
        subprocess.run(["magick", tmp.name + "[0]", "-colorspace", "sRGB", *ops, "-strip", "-quality", "88",
                        str(out)], check=True)


if __name__ == "__main__":
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for key, (file, crop) in FILES.items():
        out = PUBLIC / PORTRAITS[key]["src"].rsplit("/", 1)[1]
        if out.exists():
            continue
        fetch(file, out, crop)
        print("fetched", out.name)
        time.sleep(6)
