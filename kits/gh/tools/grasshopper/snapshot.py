"""Saves a picture of one option in the Rhino model to a file, framed by one of the site's named views. Runs inside
Rhino, sent through the Rhino MCP's run_python exactly like the runner:

    import runpy
    snapshot = runpy.run_path(r"<this folder>/tools/grasshopper/snapshot.py")
    snapshot["save"](r"<this folder>/projects/<project>/images/A-aerial.png", __rhino_doc__, view="Aerial",
                     run="A: cautious")

`view` is a named view saved in the site file (dumbo.3dm has "Aerial", "From the river" and "From the park"), or
"Plan": looking straight down on the plot and the park.

`run` is the label the tower was run with. While the picture is taken, that tower is the only thing under runs::
that shows: other options, the measures' sun maps and terraces are hidden, and so are the river viewpoints. The
tower is drawn in one colour, in Shaded, so every picture looks alike. Afterwards everything is put back as it
was, so the picture can be taken at any time after the option is built.
"""
import re
from pathlib import Path

HIGHLIGHT = (214, 112, 64)  # the option's colour in every picture
HIDDEN = ("Site::River views",)  # measuring points, not part of the picture
CROP = {"From the river": 0.85}  # the view is at eye height on the water: the bottom of the picture is all river


def safe_name(text):
    """The runner's rule for turning a label into a layer name (kits/gh/tools/grasshopper/runner.py)."""
    return re.sub(r"[^A-Za-z0-9_-]+", "-", str(text)).strip("-")[:40] or "run"


def layers_to_show(paths, run, tool="tower"):
    """Which layers must be visible for a picture of one run: {layer path: True or False}, for the layers that
    matter. The run's own layers (and their parents) on; every other run of every tool off; the river viewpoints
    off. Layers that aren't runs (the site) are left out: they stay as they are."""
    keep = f"runs::{safe_name(tool)}::{safe_name(run)}"
    wanted = {}
    for path in paths:
        if path in HIDDEN:
            wanted[path] = False
        elif path in ("runs", f"runs::{safe_name(tool)}"):
            wanted[path] = True  # a hidden parent hides everything in it
        elif path.startswith("runs::") and path.count("::") >= 2:
            wanted[path] = path == keep or path.startswith(keep + "::")
    return wanted


# Inside Rhino ------------------------------------------------------------------


def _layers(rhino_doc):
    return {layer.FullPath: layer for layer in rhino_doc.Layers if not layer.IsDeleted}


def _plan(rhino_doc, port):
    """Look straight down on the plot and the park, north up. Returns False if the file has neither."""
    import Rhino
    g = Rhino.Geometry
    box = g.BoundingBox.Empty
    for path in ("Site::Plot", "Site::Park"):
        index = rhino_doc.Layers.FindByFullPath(path, -1)
        for obj in (rhino_doc.Objects.FindByLayer(rhino_doc.Layers[index]) or []) if index >= 0 else []:
            box.Union(obj.Geometry.GetBoundingBox(True))
    if not box.IsValid:
        return False
    box.Inflate(25.0, 25.0, 0.0)  # a margin, so the streets around the plot show
    centre = box.Center
    port.ChangeToParallelProjection(True)
    port.SetCameraLocations(g.Point3d(centre.X, centre.Y, 0), g.Point3d(centre.X, centre.Y, 1000))
    port.CameraUp = g.Vector3d.YAxis  # after the camera is placed, or Rhino picks its own "up"
    port.ZoomBoundingBox(box)
    return True


def _grasshopper_previews(off):
    """Turn off the preview of any open Grasshopper document (a canvas left open draws into the picture).
    Returns what to put back."""
    try:
        import Grasshopper
        server = Grasshopper.Instances.DocumentServer
        documents = list(server) if server is not None else []
    except Exception:  # Grasshopper not loaded: nothing draws
        return []
    before = [(d, d.PreviewMode) for d in documents]
    if off:
        for d, _ in before:
            d.PreviewMode = Grasshopper.Kernel.GH_PreviewMode.Disabled
    return before


def _crop(png, keep):
    """Keep the top `keep` share of a picture. Returns False where System.Drawing can't (Rhino for Mac)."""
    try:
        import System
        # read through memory, so the file isn't held open while it is written over
        full = System.Drawing.Bitmap(System.IO.MemoryStream(System.IO.File.ReadAllBytes(png)))
        top = full.Clone(System.Drawing.Rectangle(0, 0, full.Width, int(full.Height * keep)), full.PixelFormat)
        full.Dispose()
        top.Save(png, System.Drawing.Imaging.ImageFormat.Png)
        top.Dispose()
        return True
    except Exception:
        return False


def save(png_path, rhino_doc, view="Aerial", run=None, tool="tower", width=1200, height=800, crop=None):
    import Rhino
    path = Path(png_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    layers = _layers(rhino_doc)
    if run is not None:
        keep = f"runs::{safe_name(tool)}::{safe_name(run)}"
        if keep not in layers:
            ran = sorted(p.split("::")[2] for p in layers if p.startswith(f"runs::{safe_name(tool)}::")
                         and p.count("::") == 2)
            print(f"No picture saved: there is no layer {keep}, so no {tool} run labelled '{run}'. "
                  f"Runs there are: {', '.join(ran) or 'none'}")
            return None

    views = list(rhino_doc.Views.GetViewList(True, False))
    target = next((v for v in views if v.ActiveViewport.IsPerspectiveProjection), None) or rhino_doc.Views.ActiveView
    port = target.ActiveViewport
    name_before, mode_before = port.Name, port.DisplayMode

    # Set the scene: only this run, one colour, Shaded, no Grasshopper previews. All of it is put back below.
    shown = {p: layers[p].IsVisible for p in layers}
    colours = {}
    if run is not None:
        for p, visible in layers_to_show(layers, run, tool).items():
            if layers[p].IsVisible != visible:
                layers[p].IsVisible = visible
                layers[p].CommitChanges()
        import System
        for p, layer in layers.items():
            if p == keep or p.startswith(keep + "::"):
                colours[p] = layer.Color
                layer.Color = System.Drawing.Color.FromArgb(*HIGHLIGHT)
                layer.CommitChanges()
    previews = _grasshopper_previews(off=True)
    shaded = Rhino.Display.DisplayModeDescription.GetDisplayMode(Rhino.Display.DisplayModeDescription.ShadedId)
    camera_before = Rhino.DocObjects.ViewportInfo(port)  # a copy: projection, camera and lens
    target_before = port.CameraTarget  # what the view orbits around: not in the copy
    try:
        if shaded is not None:
            port.DisplayMode = shaded
        index = rhino_doc.NamedViews.FindByName(view)
        if index >= 0:  # copy the named view's camera (restoring it would rename the viewport)
            saved = rhino_doc.NamedViews[index].Viewport
            port.ChangeToPerspectiveProjection(True, saved.Camera35mmLensLength)
            port.SetCameraLocations(saved.TargetPoint, saved.CameraLocation)
            port.Camera35mmLensLength = saved.Camera35mmLensLength  # the call above keeps the viewport's own lens
            port.CameraUp = Rhino.Geometry.Vector3d.ZAxis
            framed = f"the named view '{view}'"
        elif view.lower() == "plan" and _plan(rhino_doc, port):
            framed = "a plan of the plot and the park"
        else:
            framed = f"the {name_before} view as it was (this file has no named view called '{view}')"
        target.Redraw()
        Rhino.RhinoApp.Wait()  # let Rhino draw the view in Shaded: a capture uses what was last drawn
        try:  # Windows, and anywhere System.Drawing can write a PNG
            import System
            capture = Rhino.Display.ViewCapture()
            capture.Width, capture.Height = width, height
            capture.ScaleScreenItems, capture.DrawAxes, capture.DrawGrid, capture.DrawGridAxes = False, False, False, False
            bitmap = capture.CaptureToBitmap(target)
            bitmap.Save(str(path), System.Drawing.Imaging.ImageFormat.Png)
        except Exception:  # Rhino for Mac: Rhino's own command does the same
            rhino_doc.Views.ActiveView = target
            Rhino.RhinoApp.RunScript(f'-_ViewCaptureToFile "{path}" _Width={width} _Height={height} '
                                     f'_DrawGrid=_No _DrawWorldAxes=_No _DrawCPlaneAxes=_No _Enter', False)
    finally:
        port.SetViewProjection(camera_before, True)  # the student's view, as it was
        port.SetCameraTarget(target_before, False)
        port.Name = name_before
        port.DisplayMode = mode_before
        for d, mode in previews:
            d.PreviewMode = mode
        for p, colour in colours.items():
            layers[p].Color = colour
            layers[p].CommitChanges()
        for p, visible in shown.items():
            if layers[p].IsVisible != visible:
                layers[p].IsVisible = visible
                layers[p].CommitChanges()
        rhino_doc.Views.Redraw()

    if not path.exists():
        print(f"No picture saved: Rhino could not write {path}")
        return None
    keep_share = CROP.get(view, 1.0) if crop is None else crop
    cropped = ""
    if keep_share < 1:
        cropped = f", top {keep_share:.0%} kept" if _crop(str(path), keep_share) else ", not cropped (no System.Drawing here)"
    showing = f"only the {tool} run '{run}'" if run is not None else \
        "whatever was showing (give run= to show only one option)"
    print(f"Picture: {path.as_posix()} ({width} x {height}{cropped}, {framed}; {showing})")
    return path.as_posix()
