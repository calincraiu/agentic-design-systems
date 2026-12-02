"""Makes Session 3's pictures of towers on the DUMBO site, with the kits' own tower tool and snapshot.

Runs inside Rhino (8 or 9), not with uv. Through the Rhino MCP server's run_python:

    import runpy
    runpy.run_path(r"<repo>/scripts/make_dumbo_images.py")["main"](__rhino_doc__)

`main` loads kits/dumbo/site/dumbo.3dm into the document it is given (metres, layers, named views), so it
works in a new, empty document: opening a file through the MCP closes the MCP's own document. Each tower
is built with kits/gh's runner (no receipts are written into the repo) and photographed with the workflow
kit's snapshot.py into app/static/img/<name>.png. The towers are the ones Session 3's slides name; each was
checked against its client's limits with the measures (numbers in instructor/session-3.md).

`series` makes the data behind Session 3's "Which tower is right?" slide (the `clients` widget): a 17 x 24 m
tower at 8 to 40 floors, with and without a 2-floor podium. Each is built, photographed from the river
(app/static/img/floors-NN[-podium].png), measured with the measures kit's park_sun, neighbours_sun and
terraces (New York's sun), and priced with the workflow kit's appraisal.py. Everything goes into
app/static/data/dumbo-towers.json, with the three client cards' limits:

    runpy.run_path(r"<repo>/scripts/make_dumbo_images.py")["series"](__rhino_doc__)
"""
import contextlib
import io
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KITS = ROOT / "kits"
IMG = ROOT / "app" / "static" / "img"
DATA = ROOT / "app" / "static" / "data" / "dumbo-towers.json"

# name: (view, tower inputs). All 17 x 24 m, lined up with Plymouth Street, on the site's plot.
BASE = {"plot": "layer:Site::Plot", "rotation": -3, "width": 17, "depth": 24}
PICTURES = {
    "dumbo-river": ("From the river", {"floors": 30, "corners": 0.5, "podium_floors": 4}),       # slide 6's tower
    "developer-40-floors-on-a-podium": ("From the river", {"floors": 40, "corners": 0.5, "podium_floors": 4}),
    "planner-24-floors": ("From the river", {"floors": 24}),
    "neighbours-16-floors-on-a-podium": ("From the river", {"floors": 16, "podium_floors": 2}),
}


def load_site(doc):
    """What File > Open gives a student, added to `doc`: metres, the Site layers, the objects, the named views."""
    import Rhino
    if any(layer.FullPath == "Site::Plot" for layer in doc.Layers if not layer.IsDeleted):
        return
    source = Rhino.FileIO.File3dm.Read(str(KITS / "dumbo" / "site" / "dumbo.3dm"))
    doc.AdjustModelUnitSystem(Rhino.UnitSystem.Meters, False)
    index = {}
    for layer in sorted(source.AllLayers, key=lambda l: l.FullPath.count("::")):  # parents first
        new = Rhino.DocObjects.Layer()
        new.Name, new.Color, new.IsVisible = layer.Name, layer.Color, layer.IsVisible
        if str(layer.ParentLayerId) in index:
            new.ParentLayerId = doc.Layers[index[str(layer.ParentLayerId)]].Id
        index[str(layer.Id)] = doc.Layers.Add(new)
    for obj in source.Objects:
        attributes = obj.Attributes.Duplicate()
        attributes.LayerIndex = index[str(source.AllLayers.FindIndex(obj.Attributes.LayerIndex).Id)]
        doc.Objects.Add(obj.Geometry, attributes)
    for view in source.AllNamedViews:
        doc.NamedViews.Add(view)


def main(doc, only=None):
    runner = runpy.run_path(str(KITS / "gh" / "tools" / "grasshopper" / "runner.py"))
    snapshot = runpy.run_path(str(KITS / "workflow" / "tools" / "grasshopper" / "snapshot.py"))
    load_site(doc)
    for name, (view, inputs) in PICTURES.items():
        if only and name not in only:
            continue
        label = "img-" + name
        runner["run"](str(KITS / "site" / "tools" / "tower" / "tower.gh"), {**BASE, **inputs}, doc,
                      label=label, receipt=False)
        # run=: only this tower shows, in the kit's highlight colour; "From the river" is cropped to the top 85%
        snapshot["save"](str(IMG / f"{name}.png"), doc, view=view, run=label)


# The three cards' limits (kits/workflow/clients/*.md, "Their limits"). tests/test_app.py checks they match.
CLIENTS = [
    {"id": "developer", "name": "The developer", "who": "Dana Reyes", "colour": "accent", "limits": [
        {"what": "profit on cost", "metric": "profit_on_cost", "op": ">=", "value": 20, "unit": "%"},
        {"what": "inside the plot", "metric": "beyond_plot_m", "op": "<=", "value": 0, "unit": "m"}]},
    {"id": "planner", "name": "The planner", "who": "Sam Okafor", "colour": "blue", "limits": [
        {"what": "park sun lost", "metric": "park_sun_lost", "op": "<", "value": 3, "unit": "%"},
        {"what": "neighbours' sun lost", "metric": "neighbours_sun_lost", "op": "<", "value": 5, "unit": "%"},
        {"what": "inside the plot", "metric": "beyond_plot_m", "op": "<=", "value": 0, "unit": "m"},
        {"what": "floor area ratio", "metric": "far", "op": "<=", "value": 12, "unit": ""}]},
    {"id": "community", "name": "The neighbours", "who": "Ana Lindqvist", "colour": "pass", "limits": [
        {"what": "park sun lost", "metric": "park_sun_lost", "op": "<", "value": 2, "unit": "%"},
        {"what": "their own sun lost", "metric": "neighbours_sun_lost", "op": "<", "value": 3, "unit": "%"},
        {"what": "public roof garden", "metric": "largest_terrace_m2", "op": ">=", "value": 200, "unit": "m²"},
        {"what": "inside the plot", "metric": "beyond_plot_m", "op": "<=", "value": 0, "unit": "m"}]},
]
SERIES_FLOORS = [8, 12, 16, 20, 24, 28, 32, 36, 40]
SERIES_PODIUMS = [0, 2]


def _outputs(runner, gh, inputs, doc, label):
    """Run one Grasshopper tool with the kits' runner and return its outputs (the receipt it prints)."""
    caught = {}
    real = runner["run"].__globals__["summary"]
    runner["run"].__globals__["summary"] = lambda receipt: caught.update(receipt) or real(receipt)
    try:
        runner["run"](str(gh), inputs, doc, label=label, receipt=False)
    finally:
        runner["run"].__globals__["summary"] = real
    if "refused" in caught or caught.get("errors"):
        raise RuntimeError(f"{gh.name} {label}: {caught.get('refused') or caught.get('errors')}")
    return caught["outputs"]


def _profit_on_cost(gfa):
    """The workflow kit's appraisal.py, run as a student's Claude would run it, with its default assumptions."""
    out, argv = io.StringIO(), sys.argv
    sys.argv = ["appraisal.py", "--gfa", f"{gfa:.2f}"]
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_path(str(KITS / "workflow" / "tools" / "appraisal.py"), run_name="__main__")
    finally:
        sys.argv = argv
    line = next(l for l in out.getvalue().splitlines() if l.startswith("Profit on cost:"))
    return float(line.split(":")[1].replace("%", ""))


def series(doc, floors=None, podiums=None):
    runner = runpy.run_path(str(KITS / "gh" / "tools" / "grasshopper" / "runner.py"))
    snapshot = runpy.run_path(str(KITS / "workflow" / "tools" / "grasshopper" / "snapshot.py"))
    load_site(doc)
    measures = KITS / "measures" / "tools"
    rows = []
    for podium in podiums or SERIES_PODIUMS:
        for n in floors or SERIES_FLOORS:
            name = f"floors-{n:02d}" + ("-podium" if podium else "")
            label = "img-" + name
            tower = _outputs(runner, KITS / "site" / "tools" / "tower" / "tower.gh",
                             {**BASE, "floors": n, "podium_floors": podium}, doc, label)
            snapshot["save"](str(IMG / f"{name}.png"), doc, view="From the river", run=label)
            mass, outlines = f"layer:runs::tower::{label}::mass", f"layer:runs::tower::{label}::floors"
            park = _outputs(runner, measures / "park_sun" / "park_sun.gh", {"tower": mass, "park": "layer:Site::Park",
                            "context": "layer:Site::Neighbours", "city": "New York"}, doc, label + "-park")
            homes = _outputs(runner, measures / "neighbours_sun" / "neighbours_sun.gh", {"tower": mass,
                             "neighbours": "layer:Site::Neighbours", "city": "New York"}, doc, label + "-homes")
            roof = _outputs(runner, measures / "terraces" / "terraces.gh", {"floors": outlines}, doc, label + "-roof")
            gfa = float(tower["gfa_m2"])
            rows.append({"floors": n, "podium_floors": podium, "image": name,
                         "gfa_m2": round(gfa, 1), "height_m": round(float(tower["height_m"]), 1),
                         "far": round(float(tower["far"]), 2), "beyond_plot_m": round(float(tower["beyond_plot_m"]), 2),
                         "park_sun_lost": round(float(park["sun_lost_percent"]), 2),
                         "neighbours_sun_lost": round(float(homes["sun_lost_percent"]), 2),
                         "largest_terrace_m2": round(float(roof["largest_terrace_m2"]), 1),
                         "profit_on_cost": _profit_on_cost(gfa)})
            print(name, rows[-1])
    # Merge with rows made earlier, so the series can be made in parts (one run_python call each)
    if DATA.is_file():
        done = {r["image"] for r in rows}
        rows += [r for r in json.loads(DATA.read_text(encoding="utf-8"))["rows"] if r["image"] not in done]
    rows.sort(key=lambda r: (r["podium_floors"], r["floors"]))
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps({
        "about": "A 17 x 24 m tower lined up with Plymouth Street on the DUMBO plot, built with the tower tool, "
                 "measured with park_sun, neighbours_sun (New York's sun) and terraces, and priced with appraisal.py, "
                 "all in Rhino with the kits' own tools.",
        "tower": BASE, "clients": CLIENTS, "rows": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
