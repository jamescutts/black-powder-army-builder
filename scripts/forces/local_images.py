"""Points a battle's pictures at the site's own copies, as npm run localise:images does

localise-images.mjs copies Wikimedia portraits into public/portraits and paintings into public/art and
rewrites the JSON to match. The generators still name the Wikimedia files, so this applies the same
renaming on the way out, where the copy is already in public/, so regenerating a battle keeps its pictures.
"""

import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlparse

PUBLIC = Path(__file__).resolve().parents[2] / "public"
# The width localise-images.mjs takes of a full-size original (its WIDTH)
WIDTH = {"portraits": 250, "art": 960}


def file_name(src):
    """The file name localise-images.mjs gives a Wikimedia URL (its fileName)"""
    parts = urlparse(src).path.split("/")
    # A thumbnail's path ends .../<file>/<width>px-<file>; the width keeps two sizes apart
    thumb = "thumb" in parts
    original = unquote(parts[-2] if thumb else parts[-1])
    width = re.match(r"^(\d+)px-", parts[-1]).group(1) if thumb else None
    ext = Path(parts[-1] if thumb else original).suffix.lower().replace(".jpeg", ".jpg")
    stem = unicodedata.normalize("NFKD", Path(original).stem)
    stem = re.sub(r"[̀-ͯ]", "", stem).lower()
    stem = re.sub(r"[^a-z0-9]+", "-", stem).strip("-")
    return f"{stem}-{width}{ext}" if width else f"{stem}{ext}"


def thumb_of(src, width):
    """A full-size original's thumbnail at a width, as localise-images.mjs fetches it (its thumbOf)"""
    m = re.match(r"^https://(?:upload|thumb)\.wikimedia\.org/wikipedia/commons/(\w/\w\w)/([^/]+)$", src)
    if not m:
        return None
    served = "" if Path(m[2]).suffix.lower() in (".jpg", ".jpeg", ".png", ".gif") else ".jpg"
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{m[1]}/{m[2]}/{width}px-{m[2]}{served}"


def _walk(node, folder=None):
    if isinstance(node, list):
        for item in node:
            _walk(item, folder)
    elif isinstance(node, dict):
        src = node.get("src")
        if folder and isinstance(src, str) and re.match(r"https://(?:upload|thumb)\.wikimedia\.org/", src):
            # An original narrower than the folder's width was copied whole, a wider one at that width
            thumb = thumb_of(src, WIDTH[folder])
            for url in filter(None, (src, thumb)):
                local = f"{folder}/{file_name(url)}"
                if (PUBLIC / local).exists():
                    node["src"] = f"/{local}"
                    break
        for key, value in node.items():
            _walk(value, {"portrait": "portraits", "art": "art"}.get(key, folder))


def localise(battle):
    """Swaps each portrait's and painting's Wikimedia URL for its copy in public/, where there is one"""
    _walk(battle)
    return battle
