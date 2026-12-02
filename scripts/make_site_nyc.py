# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Downloads Session 3's real site (DUMBO, Brooklyn) from New York City's open data, and writes it in
local metres to scripts/data/dumbo.json. make_gh.py's make_dumbo() then builds kits/dumbo/site/dumbo.3dm
from that file, inside Rhino.

    uv run scripts/make_site_nyc.py

Run it once; the JSON is committed, so the course never depends on these services staying up.
No account or key is needed. Sources and their terms are written to kits/dumbo/site/SOURCES.md.

The plot is two tax lots on Block 27: 96 Plymouth Street and 26 Washington Street. The park to the north,
across Plymouth Street, is the Main Street section of Brooklyn Bridge Park; the East River is beyond it.
Coordinates: metres east (x) and north (y) of the plot's centre, on a plane touching the Earth there
(a local tangent plane: under 2 cm off anywhere within 500 m). North is +y, as on the Session 2 site.
"""
import json
import math
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "scripts" / "data" / "dumbo.json"
SOURCES = ROOT / "kits" / "dumbo" / "site" / "SOURCES.md"

PLUTO = "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/MAPPLUTO/FeatureServer/0/query"
FOOTPRINTS = "https://data.cityofnewyork.us/resource/5zhs-2jue.geojson"
WATER = "https://data.cityofnewyork.us/resource/pjs3-c3z5.geojson"

PLOT_LOTS = [3000270020, 3000270040]  # 96 Plymouth St, 26 Washington St (Brooklyn block 27)
PARK_LOTS = [3000160001]  # 77 Plymouth St: Brooklyn Bridge Park, Main Street section (NYC Parks)
REACH = 260  # m from the plot's centre: how much of the neighbourhood comes along
NEIGHBOURS = 80  # m: buildings whose middle is this close are Site::Neighbours (measured); the rest are Context
RIVER_BOX = (-REACH, 100, REACH, 400)  # x0, y0, x1, y1: the part of the East River drawn as the river
VIEW_LINE = ((-200, 260), (200, 260))  # the river views: seven points between these, on the water
FEET = 0.3048
# The Manhattan Bridge isn't a building, so it isn't in the footprints. Its centreline, two points read from
# OpenStreetMap (way 46179210), and an approximate deck: 36.6 m (120 ft) wide, underside and top heights guessed.
BRIDGE = {"line": ((-73.986321, 40.699781), (-73.994674, 40.714813)), "width": 36.6, "bottom": 32, "top": 42}


def get(url, **query):
    request = urllib.request.Request(url + "?" + urllib.parse.urlencode(query),
                                     headers={"User-Agent": "course-site-builder"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


def rings(geometry):
    """The outer ring of each polygon (courtyards are ignored), as [(lon, lat), ...]."""
    polygons = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    return [p[0] for p in polygons]


class Plane:
    """WGS84 longitude and latitude to metres east and north of an origin."""

    def __init__(self, lon0, lat0):
        a, e2 = 6378137.0, 0.00669437999014
        s = math.sin(math.radians(lat0))
        self.lon0, self.lat0 = lon0, lat0
        self.m = math.radians(1) * a * (1 - e2) / (1 - e2 * s * s) ** 1.5  # metres per degree north
        self.n = math.radians(1) * a / math.sqrt(1 - e2 * s * s) * math.cos(math.radians(lat0))  # per degree east

    def xy(self, lon, lat):
        return ((lon - self.lon0) * self.n, (lat - self.lat0) * self.m)

    def lonlat(self, x, y):
        return (self.lon0 + x / self.n, self.lat0 + y / self.m)

    def ring(self, ring):
        points = [self.xy(lon, lat) for lon, lat in ring]
        if points[0] == points[-1]:
            points = points[:-1]
        return [(round(x, 2), round(y, 2)) for x, y in points]


def area(ring):
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1])) / 2


def centroid(ring):
    a = area(ring)
    cx = sum((x0 + x1) * (x0 * y1 - x1 * y0) for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]))
    cy = sum((y0 + y1) * (x0 * y1 - x1 * y0) for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]))
    return cx / (6 * a), cy / (6 * a)


def anticlockwise(ring):
    return ring if area(ring) > 0 else ring[::-1]


def inside(point, ring):
    x, y = point
    hit = False
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


def clip(ring, box):
    """The part of a polygon inside a box (Sutherland-Hodgman, one side of the box at a time)."""
    x0, y0, x1, y1 = box
    sides = [(lambda p: p[0] >= x0, 0, x0), (lambda p: p[0] <= x1, 0, x1),
             (lambda p: p[1] >= y0, 1, y0), (lambda p: p[1] <= y1, 1, y1)]
    for keep, axis, value in sides:
        points, ring = ring, []
        for a, b in zip(points, points[1:] + points[:1]):
            if keep(b):
                if not keep(a):
                    ring.append(cross(a, b, axis, value))
                ring.append(b)
            elif keep(a):
                ring.append(cross(a, b, axis, value))
        if not ring:
            return []
    return [(round(x, 2), round(y, 2)) for x, y in ring]


def cross(a, b, axis, value):
    t = (value - a[axis]) / (b[axis] - a[axis])
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def deck(plane):
    """The bridge deck's outline on plan: a strip along the centreline, cut to the site's reach."""
    (ax, ay), (bx, by) = (plane.xy(*p) for p in BRIDGE["line"])
    length = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / length, (by - ay) / length
    half = BRIDGE["width"] / 2
    ring = [(ax + uy * half, ay - ux * half), (bx + uy * half, by - ux * half),
            (bx - uy * half, by + ux * half), (ax - uy * half, ay + ux * half)]
    return anticlockwise(clip(ring, (-REACH, -REACH, REACH, REACH)))


def lots(bbls):
    where = "BBL IN (" + ",".join(str(b) for b in bbls) + ")"
    found = get(PLUTO, where=where, outFields="BBL,Address,LandUse", outSR=4326, f="geojson")["features"]
    if len(found) != len(bbls):
        raise SystemExit(f"Expected lots {bbls}, MapPLUTO returned {len(found)}")
    return found


def main():
    plot_lots = lots(PLOT_LOTS)
    # A first plane at the lots' first corner, then the real one at the plot's centre (area-weighted)
    first = rings(plot_lots[0]["geometry"])[0][0]
    rough = Plane(*first)
    parts = [anticlockwise(rough.ring(r)) for lot in plot_lots for r in rings(lot["geometry"])]
    total = sum(area(r) for r in parts)
    cx = sum(centroid(r)[0] * area(r) for r in parts) / total
    cy = sum(centroid(r)[1] * area(r) for r in parts) / total
    plane = Plane(*rough.lonlat(cx, cy))

    plot = [anticlockwise(plane.ring(r)) for lot in plot_lots for r in rings(lot["geometry"])]
    park = [anticlockwise(plane.ring(r)) for lot in lots(PARK_LOTS) for r in rings(lot["geometry"])]

    (w, s), (e, n) = plane.lonlat(-REACH, -REACH), plane.lonlat(REACH, REACH)
    box = f"{n},{w},{s},{e}"  # Socrata's within_box: north-west corner, then south-east
    window = f"'POLYGON(({w} {s}, {e} {s}, {e} {n}, {w} {n}, {w} {s}))'"

    buildings = []
    for f in get(FOOTPRINTS, **{"$where": f"within_box(the_geom,{box})", "$limit": 5000})["features"]:
        p = f["properties"]
        height = float(p.get("height_roof") or p.get("heightroof") or 0) * FEET
        if p.get("feature_code", p.get("feat_code")) != "2100" or height <= 0:
            continue  # 2100 = a building; the others are garages, sheds and structures under construction
        for r in rings(f["geometry"]):
            ring = anticlockwise(plane.ring(r))
            middle = centroid(ring)
            if any(inside(middle, lot) for lot in plot):
                continue  # what stands on the plot today makes way for the tower
            if max(abs(c) for c in middle) > REACH:
                continue
            kind = "neighbours" if math.hypot(*middle) <= NEIGHBOURS else "context"
            buildings.append({"bin": p.get("bin"), "height": round(height, 2), "kind": kind,
                              "year": p.get("construction_year"), "ring": ring})
    buildings.sort(key=lambda b: (b["kind"], str(b["bin"])))

    river = []
    for f in get(WATER, **{"$where": f"intersects(the_geom,{window})", "$limit": 500})["features"]:
        for r in rings(f["geometry"]):
            part = clip(anticlockwise(plane.ring(r)), RIVER_BOX)
            if len(part) >= 3 and area(part) > 100:
                river.append(part)

    (x0, y0), (x1, y1) = VIEW_LINE
    views = [(round(x0 + (x1 - x0) * i / 6, 2), round(y0 + (y1 - y0) * i / 6, 2), 1.6) for i in range(7)]
    dry = [v for v in views if not any(inside(v[:2], r) for r in river)]
    if dry:
        raise SystemExit(f"River views not on the water: {dry}. Move VIEW_LINE.")
    lon0, lat0 = plane.lon0, plane.lat0
    site = {
        "name": "DUMBO, Brooklyn: 96 Plymouth Street and 26 Washington Street",
        "origin": {"lon": round(lon0, 7), "lat": round(lat0, 7)},
        "retrieved": date.today().isoformat(),
        "units": "metres; x east, y north of the plot's centre",
        "plot": plot, "park": park, "river": river, "river_views": views,
        "bridge": {"ring": deck(plane), "bottom": BRIDGE["bottom"], "top": BRIDGE["top"]},
        "buildings": buildings,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(site, indent=1), encoding="utf-8")
    counts = {k: sum(1 for b in buildings if b["kind"] == k) for k in ("neighbours", "context")}
    print(f"wrote {OUT.relative_to(ROOT).as_posix()}: plot {sum(area(r) for r in plot):.0f} m2 in {len(plot)} lots, "
          f"park {sum(area(r) for r in park):.0f} m2, river {sum(area(r) for r in river):.0f} m2, {counts}")
    print(f"origin {lat0:.6f}, {lon0:.6f}")
    figure()
    plan()


FIGURE = ROOT / "slides" / "figures" / "dumbo.svg"


def figure():
    """slides/figures/dumbo.svg: the site on plan, north up, to scale, revealed in steps (plot, park, river,
    neighbours, bridge). Drawn from scripts/data/dumbo.json, so the slide and the 3dm always agree."""
    site = json.loads(OUT.read_text(encoding="utf-8"))
    scale, x0, y1 = 2.0, -300, 280  # 2 px per metre; the drawing shows x -300..300 m, y -80..280 m

    def pts(ring):
        return " ".join(f"{(x - x0) * scale:.1f},{(y1 - y) * scale:.1f}" for x, y in ring)

    def at(x, y):
        return f'x="{(x - x0) * scale:.0f}" y="{(y1 - y) * scale:.0f}"'

    def poly(ring, cls="", style=""):
        return f'<polygon {f"class={chr(34)}{cls}{chr(34)} " if cls else ""}points="{pts(ring)}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}/>'

    near = [b for b in site["buildings"] if b["kind"] == "neighbours"]
    far = [b for b in site["buildings"] if b["kind"] == "context"]
    views = "".join(f'<circle cx="{(x - x0) * scale:.1f}" cy="{(y1 - y) * scale:.1f}" r="6"/>'
                    for x, y, _ in site["river_views"])
    labels = "".join(f'<text class="small" {at(*centroid(b["ring"]))} text-anchor="middle" style="font-size:13px">'
                     f'{b["height"]:.0f} m</text>'
                     for b in near if b["height"] > 20)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 720" role="img" aria-label="Plan of the DUMBO site in Brooklyn, north up, drawn to scale. In the middle, the L-shaped plot, about 37 by 67 metres. Across Plymouth Street to the north, the park, about 7,600 square metres, and beyond it the East River with seven viewpoints on the water. Around the plot, old warehouse buildings at their measured heights, the tallest the Clocktower at 81 metres. The Manhattan Bridge passes to the east">
  <!-- Drawn by scripts/make_site_nyc.py from scripts/data/dumbo.json: 2 px per metre, origin = the plot's centre -->
  <defs><clipPath id="dumbo-frame"><rect x="0" y="0" width="1200" height="720"/></clipPath></defs>
  <g clip-path="url(#dumbo-frame)">
  <!-- 3 · the river (drawn first, so the park sits on it), and the viewpoints on the water -->
  <g data-step="3">
    {"".join(poly(r, "blue-fill", "fill-opacity:0.22") for r in site["river"])}
    <g style="fill:var(--blue)">{views}</g>
    <text {at(-280, 250)} style="fill:var(--blue)">East River</text>
    <text class="small" {at(-280, 232)}>7 viewpoints on the water, eye height</text>
  </g>
  <!-- 2 · the park -->
  <g data-step="2">
    {"".join(poly(r, "", "fill:var(--pass);fill-opacity:0.18;stroke:var(--pass);stroke-width:2") for r in site["park"])}
    <text {at(-30, 100)} text-anchor="middle" style="fill:var(--pass)">park</text>
    <text class="small" {at(-30, 82)} text-anchor="middle">Brooklyn Bridge Park</text>
  </g>
  <!-- 4 · the buildings: neighbours (measured) and context (further away), at their real heights -->
  <g data-step="4">
    {"".join(poly(b["ring"], "hair", "fill:var(--sunk);opacity:0.6") for b in far)}
    {"".join(poly(b["ring"], "hair", "fill:var(--sunk)") for b in near)}
    {labels}
  </g>
  <!-- 5 · the Manhattan Bridge's deck, approximate -->
  <g data-step="5">
    {poly(site["bridge"]["ring"], "dash", "fill:none;stroke:var(--ink);stroke-width:1.5")}
    <text class="small" {at(75, 180)}>Manhattan Bridge (deck, approx.)</text>
  </g>
  <!-- 1 · the plot -->
  <g data-step="1">
    {"".join(poly(r, "box-accent") for r in site["plot"])}
    <text class="accent-text" {at(1, -15)} text-anchor="middle" style="font-size:18px">plot</text>
    <text class="small" {at(-30, 38)} text-anchor="end">Plymouth St</text>
  </g>
  </g>
  <!-- always: north and a 50 m scale bar -->
  <g>
    <line class="ink" x1="1140" y1="690" x2="1140" y2="640"/><path class="ah-ink" d="M1140 628 L1132 646 L1148 646 Z"/>
    <text x="1140" y="618" text-anchor="middle">N</text>
    <line class="ink" x1="960" y1="700" x2="1060" y2="700"/>
    <line class="ink" x1="960" y1="692" x2="960" y2="708"/><line class="ink" x1="1060" y1="692" x2="1060" y2="708"/>
    <text class="small" x="1010" y="688" text-anchor="middle">50 m</text>
  </g>
</svg>
'''
    FIGURE.write_text(svg, encoding="utf-8")
    print(f"wrote {FIGURE.relative_to(ROOT).as_posix()}")


PLAN = ROOT / "kits" / "dumbo" / "site" / "plan.svg"


def plan():
    """kits/dumbo/site/plan.svg: the site on plan for the client page, before anyone has asked for anything.
    The same drawing as the slide figure, standalone (its styles inside, nothing revealed in steps), closer in,
    and labelled for a client: the plot's size, the street, the park, the river, the bridge, the tallest neighbour.
    The plot is drawn in snapshot.py's highlight colour, the colour each option's tower has in its pictures."""
    site = json.loads(OUT.read_text(encoding="utf-8"))
    scale, x0, x1, y0, y1 = 2.5, -160, 160, -80, 220  # 2.5 px per metre
    w, h = (x1 - x0) * scale, (y1 - y0) * scale

    def xy(x, y):
        return (x - x0) * scale, (y1 - y) * scale

    def pts(ring):
        return " ".join("%.1f,%.1f" % xy(x, y) for x, y in ring)

    def at(x, y):
        return 'x="%.0f" y="%.0f"' % xy(x, y)

    def poly(ring, style):
        return f'<polygon points="{pts(ring)}" style="{style}"/>'

    near = [b for b in site["buildings"] if b["kind"] == "neighbours"]
    far = [b for b in site["buildings"] if b["kind"] == "context"]
    tallest = max(near, key=lambda b: b["height"])
    plot_area = sum(abs(area(r)) for r in site["plot"])
    park_area = sum(abs(area(r)) for r in site["park"])
    tx, ty = centroid(tallest["ring"])
    heights = "".join(f'<text {at(*centroid(b["ring"]))} class="s" text-anchor="middle">{b["height"]:.0f} m</text>'
                      for b in near if b["height"] > 20 and b is not tallest)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="Plan of the plot on Plymouth Street, DUMBO, Brooklyn, north up, to scale. The L-shaped plot, {plot_area:,.0f} square metres, about 37 by 67 metres. Across Plymouth Street to the north, Brooklyn Bridge Park, and beyond it the East River. Around the plot, old warehouse buildings; the tallest, the Clocktower, is {tallest['height']:.0f} metres. The Manhattan Bridge passes to the east.">
  <!-- Drawn by plan() in scripts/make_site_nyc.py from scripts/data/dumbo.json: {scale} px per metre, origin = the plot's centre -->
  <style>
    text {{ font: 15px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: #3a3d42;
           paint-order: stroke; stroke: #f7f6f3; stroke-width: 4px; stroke-linejoin: round; }}
    .s {{ font-size: 12px; fill: #6a6f76; }}
    .big {{ font-size: 20px; font-weight: 650; fill: #b4562c; }}
  </style>
  <defs><clipPath id="frame"><rect width="{w:.0f}" height="{h:.0f}"/></clipPath></defs>
  <rect width="{w:.0f}" height="{h:.0f}" fill="#f7f6f3"/>
  <g clip-path="url(#frame)">
    {"".join(poly(r, "fill:#d3e3ef") for r in site["river"])}
    {"".join(poly(r, "fill:#dcebd3;stroke:#6f9a5f;stroke-width:1.5") for r in site["park"])}
    {"".join(poly(b["ring"], "fill:#e3e2df;stroke:#c9c7c2;stroke-width:0.8") for b in far)}
    {"".join(poly(b["ring"], "fill:#c9c7c2;stroke:#a9a7a2;stroke-width:0.8") for b in near)}
    {poly(site["bridge"]["ring"], "fill:none;stroke:#55514b;stroke-width:1.5;stroke-dasharray:7 5")}
    {"".join(poly(r, "fill:#d67040;fill-opacity:0.35;stroke:#b4562c;stroke-width:2.5") for r in site["plot"])}
  </g>
  <text {at(-150, 200)} style="fill:#3f6f93;font-size:17px">East River</text>
  <text {at(-13, 112)} text-anchor="middle" style="fill:#4d7a3f;font-size:17px">Brooklyn Bridge Park</text>
  <text {at(-13, 100)} text-anchor="middle" class="s">{park_area:,.0f} m² of lawns</text>
  <text {at(-60, 37)} text-anchor="end" class="s">Plymouth St</text>
  <text {at(18, 2)} class="big">The plot</text>
  <text {at(18, -6)} class="s">{plot_area:,.0f} m², about 37 × 67 m</text>
  <text {at(tx, ty + 2)} text-anchor="middle" class="s" style="fill:#3a3d42">Clocktower</text>
  <text {at(tx, ty - 4)} text-anchor="middle" class="s">{tallest["height"]:.0f} m</text>
  {heights}
  <text {at(95, 205)} class="s">Manhattan Bridge</text>
  <g transform="translate({w - 40:.0f} {h - 30:.0f})">
    <path d="M0 -60 L-8 -40 L8 -40 Z" fill="#3a3d42"/><line x1="0" y1="-40" x2="0" y2="0" stroke="#3a3d42" stroke-width="2"/>
    <text x="0" y="-66" text-anchor="middle">N</text>
  </g>
  <g transform="translate(24 {h - 24:.0f})" stroke="#3a3d42" stroke-width="2">
    <line x1="0" y1="0" x2="{50 * scale:.0f}" y2="0"/><line x1="0" y1="-7" x2="0" y2="7"/><line x1="{50 * scale:.0f}" y1="-7" x2="{50 * scale:.0f}" y2="7"/>
    <text x="{25 * scale:.0f}" y="-12" text-anchor="middle" class="s" stroke="none">50 m</text>
  </g>
</svg>
'''
    PLAN.write_bytes(svg.encode("utf-8"))
    print(f"wrote {PLAN.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    import sys
    if "--figure" in sys.argv:
        figure()
    elif "--plan" in sys.argv:
        plan()
    else:
        main()
