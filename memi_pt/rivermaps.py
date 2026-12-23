"""Our own river maps, drawn by scripts/render_rivers.py."""

import os
import re
import unicodedata

RIVERS_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "rivers")


def river_slug(river):
    s = unicodedata.normalize("NFKD", river).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def get_river_map(river):
    """Our map of the river, or None when it has none."""
    name = river_slug(river)
    if os.path.exists(os.path.join(RIVERS_DIR, name + ".png")):
        return {"name": river, "image": f"/static/rivers/{name}.png"}
    return None
