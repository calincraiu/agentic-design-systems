"""Makes Session 3's pictures of towers on the DUMBO site, with the kits' own tower tool and snapshot.

Runs inside Rhino (8 or 9), not with uv. Through the Rhino MCP server's run_python:

    import runpy
    runpy.run_path(r"<repo>/scripts/make_dumbo_images.py")["main"](__rhino_doc__)

`main` loads kits/dumbo/site/dumbo.3dm into the document it is given (metres, layers, named views), so it
works in a new, empty document: opening a file through the MCP closes the MCP's own document. Each tower
is built with kits/gh's runner (no receipts are written into the repo) and photographed with the workflow
kit's snapshot.py into app/static/img/<name>.png. The towers are the ones Session 3's slides name; each was
checked against its client's limits with the measures (numbers in instructor/session-3.md).
"""
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KITS = ROOT / "kits"
IMG = ROOT / "app" / "static" / "img"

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
