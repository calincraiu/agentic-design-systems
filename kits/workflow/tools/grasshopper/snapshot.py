"""Saves a picture of the Rhino model to a file, framed by one of the site's named views. Runs inside Rhino,
sent through the Rhino MCP's run_python exactly like the runner:

    import runpy
    snapshot = runpy.run_path(r"<this folder>/tools/grasshopper/snapshot.py")
    snapshot["save"](r"<this folder>/projects/<project>/images/<name>.png", __rhino_doc__, view="Aerial")

`view` is a named view saved in the site file (dumbo.3dm has "Aerial", "From the river" and "From the park").
If the file has no view by that name, the picture is the Perspective view as it is, and it says so.
Only the newest run of each tool is visible (the runner hides older ones), so take a picture right after a run.
"""
from pathlib import Path


def save(png_path, rhino_doc, view="Aerial", width=1200, height=800):
    import Rhino
    path = Path(png_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    views = list(rhino_doc.Views.GetViewList(True, False))
    target = next((v for v in views if v.ActiveViewport.IsPerspectiveProjection), None) or rhino_doc.Views.ActiveView
    index = rhino_doc.NamedViews.FindByName(view)
    if index >= 0:  # copy the named view's camera (restoring it would rename the viewport)
        saved = rhino_doc.NamedViews[index].Viewport
        port = target.ActiveViewport
        port.ChangeToPerspectiveProjection(True, saved.Camera35mmLensLength)
        port.SetCameraLocations(saved.TargetPoint, saved.CameraLocation)
        port.CameraUp = Rhino.Geometry.Vector3d.ZAxis
        framed = f"the named view '{view}'"
    else:
        framed = f"the {target.ActiveViewport.Name} view as it was (this file has no named view called '{view}')"
    target.Redraw()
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
    if not path.exists():
        print(f"No picture saved: Rhino could not write {path}")
        return None
    print(f"Picture: {path.as_posix()} ({width} x {height}, {framed})")
    return path.as_posix()
