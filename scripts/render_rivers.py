"""Draw the rivers category's maps: the river in blue on a fixed map of the
country, with a few cities and the neighbouring countries named, and no
other labels.

Usage, from the repository root:

    uv run --python 3.13 --with cartopy --with matplotlib --with requests \
        python scripts/render_rivers.py [RIVER ...]

Writes static/rivers/<slug>.png for every river (or the ones named).

Data:
- The river's course: its OpenStreetMap waterway relation (main stream
  only), or a few loose ways where there is no relation. Ids live in
  <package>/categories/river_sources.json; a river not there yet is looked
  up through its English Wikipedia article's Wikidata entry (P402).
  Geometry is fetched from the OpenStreetMap API and kept in
  ~/.cache/memi-rivers. Map data © OpenStreetMap contributors, ODbL: the
  rivers category credits it in its footer.
- Land, lakes, borders and country names: Natural Earth (public domain).

The same script, with its own settings below, draws memi slovensko's rivers.
"""

import json
import os
import re
import sys
import time
import unicodedata

import cartopy.crs as ccrs
import cartopy.io.shapereader as shp
import matplotlib
import requests
import shapely
from PIL import Image
from shapely.geometry import LineString, box
from shapely.ops import polylabel, unary_union

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

# --- This edition ---------------------------------------------------------
from memi_pt.categories.rivers import RIVERS, WIKIPEDIA  # noqa: E402

PACKAGE = "memi_pt"
HOME = "PRT"  # Natural Earth ADM0_A3 of the country the game is about
NAME_FIELD = "NAME_PT"  # country names in the game's language
CENTRE = (-8.0, 39.65)  # lon, lat
SPAN = 740_000  # metres across the square map
NAMES = {}  # country names Natural Earth lacks, by ADM0_A3
CITIES = {  # a few places to read the map by; none shares a river's name
    "Lisboa": (-9.139, 38.722),
    "Porto": (-8.629, 41.158),
    "Coimbra": (-8.410, 40.203),
    "Faro": (-7.932, 37.019),
    "Braga": (-8.427, 41.545),
    "Évora": (-7.914, 38.571),
    "Bragança": (-6.757, 41.806),
    "Castelo Branco": (-7.493, 39.822),
}
# ---------------------------------------------------------------------------

SOURCES = os.path.join(ROOT, PACKAGE, "categories", "river_sources.json")
OUT_DIR = os.path.join(ROOT, "static", "rivers")
CACHE = os.path.expanduser("~/.cache/memi-rivers")
HEADERS = {"User-Agent": "memi-rivers/1.0 (educational game map renderer)"}

SEA = "#cfe3ef"
LAND = "#f4ecd8"  # the home country
ABROAD = "#e7e1d1"  # its neighbours, a shade back
BORDER = "#b9ab8c"
LABEL = "#7d705a"
CITY = "#3d3528"
RIVER = "#1f6fd1"
SIZE = 900


def river_slug(river):
    s = unicodedata.normalize("NFKD", river).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _get(url, **params):
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=120)
            if r.status_code == 200:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(5 * (attempt + 1))
    sys.exit(f"Could not fetch {url} {params}")


def resolve(sources, river):
    """The river's Wikidata and OpenStreetMap ids, looked up once and kept."""
    if river in sources:
        return sources[river]
    q = _get(
        "https://en.wikipedia.org/w/api.php",
        action="query",
        format="json",
        prop="pageprops",
        ppprop="wikibase_item",
        redirects=1,
        titles=WIKIPEDIA.get(river, river),
    )["query"]
    qid = next(iter(q["pages"].values())).get("pageprops", {}).get("wikibase_item")
    osm = None
    if qid:
        claims = _get(
            "https://www.wikidata.org/w/api.php",
            action="wbgetentities",
            ids=qid,
            props="claims",
            format="json",
        )["entities"][qid].get("claims", {})
        if claims.get("P402"):
            osm = int(claims["P402"][0]["mainsnak"]["datavalue"]["value"])
    sources[river] = {"wikidata": qid, "osm": osm}
    print(f"  {river}: {qid}, relation {osm}")
    return sources[river]


def fetch(kind, oid):
    """A relation or way with its members' geometry, from the cache or the OSM API."""
    path = os.path.join(
        CACHE, f"{oid}.json" if kind == "relation" else f"way-{oid}.json"
    )
    if not os.path.exists(path):
        d = _get(f"https://api.openstreetmap.org/api/0.6/{kind}/{oid}/full.json")
        nodes = {e["id"]: e for e in d["elements"] if e["type"] == "node"}
        ways = {e["id"]: e for e in d["elements"] if e["type"] == "way"}

        def geometry(way):
            return [
                {"lon": nodes[n]["lon"], "lat": nodes[n]["lat"]}
                for n in way["nodes"]
                if n in nodes
            ]

        if kind == "way":
            main = dict(ways[oid], geometry=geometry(ways[oid]))
        else:
            main = next(
                e for e in d["elements"] if e["type"] == "relation" and e["id"] == oid
            )
            for m in main.get("members", []):
                if m["type"] == "way" and m["ref"] in ways:
                    m["geometry"] = geometry(ways[m["ref"]])
        os.makedirs(CACHE, exist_ok=True)
        with open(path, "w") as f:
            json.dump({"elements": [main]}, f)
        time.sleep(1.5)
    with open(path) as f:
        elements = json.load(f)["elements"]
    if kind == "way":
        return elements[0]
    return next(
        e
        for e in elements
        if e["type"] == "relation" and e.get("tags", {}).get("type") == "waterway"
    )


def course(sources, river):
    """The river's main stream as lines, or None when it has no known course."""
    src = resolve(sources, river)
    lines = []
    if src.get("osm"):
        for m in fetch("relation", src["osm"]).get("members", []):
            if (
                m["type"] == "way"
                and m.get("role") in ("main_stream", "", None)
                and m.get("geometry")
            ):
                lines.append([(p["lon"], p["lat"]) for p in m["geometry"] if p])
    for wid in src.get("osm_ways", []):
        lines.append([(p["lon"], p["lat"]) for p in fetch("way", wid)["geometry"]])
    lines = [LineString(pts) for pts in lines if len(pts) > 1]
    return unary_union(lines) if lines else None


def to_proj(proj, g):
    pc = ccrs.PlateCarree()
    return shapely.transform(
        g, lambda c: proj.transform_points(pc, c[:, 0], c[:, 1])[:, :2]
    )


class Base:
    """The map every river is drawn on: the same frame, land and labels."""

    def __init__(self):
        self.proj = ccrs.LambertAzimuthalEqualArea(
            central_longitude=CENTRE[0], central_latitude=CENTRE[1]
        )
        cx, cy = self.proj.transform_point(*CENTRE, ccrs.PlateCarree())
        self.ext = (cx - SPAN / 2, cx + SPAN / 2, cy - SPAN / 2, cy + SPAN / 2)
        self.view = box(self.ext[0], self.ext[2], self.ext[1], self.ext[3])
        self.per_px = SPAN / SIZE
        # Generously around the frame, in degrees, before projecting.
        region = box(CENTRE[0] - 12, CENTRE[1] - 8, CENTRE[0] + 12, CENTRE[1] + 8)
        self.countries = []
        for c in shp.Reader(
            shp.natural_earth("10m", "cultural", "admin_0_countries")
        ).records():
            if c.geometry.intersects(region):
                g = c.geometry.buffer(0).intersection(region)
                a = c.attributes
                self.countries.append(
                    (
                        NAMES.get(a["ADM0_A3"]) or a.get(NAME_FIELD) or a["NAME"],
                        a["ADM0_A3"] == HOME,
                        g,
                        to_proj(self.proj, g),
                    )
                )
        self.lakes = [
            lk.buffer(0).intersection(region)
            for lk in shp.Reader(
                shp.natural_earth("10m", "physical", "lakes")
            ).geometries()
            if lk.intersects(region)
        ]

    def draw(self, river, geom, out):
        proj, per_px, view = self.proj, self.per_px, self.view
        pc = ccrs.PlateCarree()
        pgeom = to_proj(proj, geom).intersection(view)
        fig = plt.figure(figsize=(SIZE / 100, SIZE / 100), dpi=100)
        ax = fig.add_axes([0, 0, 1, 1], projection=proj)
        ax.set_extent(self.ext, crs=proj)
        ax.set_facecolor(SEA)
        ax.spines["geo"].set_visible(False)
        for home in (False, True):
            ax.add_geometries(
                [g for _, h, g, _ in self.countries if h == home],
                pc,
                facecolor=LAND if home else ABROAD,
                edgecolor=BORDER,
                linewidth=1.2 if home else 0.9,
            )
        ax.add_geometries(self.lakes, pc, facecolor=SEA, edgecolor="none")
        for colour, width in (("white", 7), (RIVER, 3.8)):
            ax.add_geometries(
                [geom],
                pc,
                facecolor="none",
                edgecolor=colour,
                linewidth=width,
                capstyle="round",
                joinstyle="round",
            )

        placed = []
        river_edge = pgeom.buffer(per_px * 4)
        # Cities: a dot and the name beside it, on whichever side is clear.
        for name, (lon, lat) in CITIES.items():
            x, y = proj.transform_point(lon, lat, pc)
            fs = 16
            w, h = len(name) * fs * 0.6 * per_px, fs * 1.4 * per_px
            gap = per_px * 10
            # Right, left, above, below: the first side clear of the river.
            sides = [
                (x + gap, y, "left", "center"),
                (x - gap, y, "right", "center"),
                (x, y + gap, "center", "bottom"),
                (x, y - gap, "center", "top"),
            ]
            for tx, ty, ha, va in sides:
                x0 = {"left": tx, "right": tx - w, "center": tx - w / 2}[ha]
                y0 = {"center": ty - h / 2, "bottom": ty, "top": ty - h}[va]
                lab = box(x0, y0, x0 + w, y0 + h)
                if (
                    lab.within(view)
                    and not lab.intersects(river_edge)
                    and not any(lab.intersects(o) for o in placed)
                ):
                    break
            ax.plot(
                x,
                y,
                "o",
                transform=proj,
                markersize=7,
                color=CITY,
                markeredgecolor="white",
                zorder=6,
            )
            ax.text(
                tx,
                ty,
                name,
                transform=proj,
                ha=ha,
                va=va,
                fontsize=fs,
                color=CITY,
                zorder=6,
            )
            placed.append(lab)
            placed.append(
                box(x - per_px * 6, y - per_px * 6, x + per_px * 6, y + per_px * 6)
            )

        # Neighbouring countries' names, kept off the river and the cities.
        inner = view.buffer(-SPAN * 0.04)
        river_zone = pgeom.buffer(per_px * 10)
        for name, home, _, pg in self.countries:
            if home:
                continue
            vis = pg.buffer(0).intersection(inner)
            if vis.area < 0.01 * SPAN * SPAN:
                continue
            fs = 18
            w, h = len(name) * fs * 0.62 * per_px, fs * 1.5 * per_px
            free = vis.difference(river_zone)
            parts = [
                q
                for q in getattr(free, "geoms", [free])
                if q.geom_type == "Polygon" and not q.is_empty
            ]
            for q in sorted(parts, key=lambda q: -q.area):
                pt = polylabel(q, tolerance=per_px * 2)
                lab = box(pt.x - w / 2, pt.y - h / 2, pt.x + w / 2, pt.y + h / 2)
                if (
                    lab.within(view)
                    and not lab.intersects(river_edge)
                    and not any(lab.intersects(o) for o in placed)
                ):
                    placed.append(lab)
                    ax.text(
                        pt.x,
                        pt.y,
                        name,
                        transform=proj,
                        ha="center",
                        va="center",
                        fontsize=fs,
                        color=LABEL,
                        zorder=5,
                    )
                    break
        tmp = out + ".tmp.png"
        fig.savefig(tmp, dpi=100)
        plt.close(fig)
        # A small palette keeps each map near 50 KB.
        Image.open(tmp).convert("RGB").quantize(64).save(out, optimize=True)
        os.remove(tmp)


def main():
    with open(SOURCES) as f:
        sources = json.load(f)
    base = Base()
    os.makedirs(OUT_DIR, exist_ok=True)
    missing = []
    try:
        for river in sys.argv[1:] or RIVERS:
            geom = course(sources, river)
            if geom is None or geom.is_empty:
                missing.append(river)
                continue
            base.draw(river, geom, os.path.join(OUT_DIR, river_slug(river) + ".png"))
            print("drew", river)
    finally:
        with open(SOURCES, "w") as f:
            json.dump(sources, f, indent=1, ensure_ascii=False)
            f.write("\n")
    if missing:
        print("No OpenStreetMap course, left as before:", ", ".join(missing))


if __name__ == "__main__":
    main()
