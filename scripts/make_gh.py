"""Builds the course's Grasshopper definitions (.gh) from code, so they can be rebuilt.

Runs inside Rhino (8 or 9), not with uv. Through the Rhino MCP server's run_python:

    import runpy
    runpy.run_path(r"<repo>/scripts/make_gh.py")["main"]()

or open it in Rhino's ScriptEditor and run it. Writes into kits/, next to each tool's contract, and
the instructor's reference daylit into instructor/solutions/ (students build their own in class).
Only GH1 components that Rhino 8 also has.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Canvas:
    """A small helper for placing and wiring objects on a new GH1 document."""

    def __init__(self):
        import Rhino
        Rhino.RhinoApp.GetPlugInObject("Grasshopper")
        import Grasshopper
        import System
        self.gh, self.System = Grasshopper, System
        self.doc = Grasshopper.Kernel.GH_Document()

    def _place(self, obj, x, y, nick=None):
        if nick:
            obj.NickName = nick
        obj.CreateAttributes()
        obj.Attributes.Pivot = self.System.Drawing.PointF(x, y)
        self.doc.AddObject(obj, False)
        return obj

    def component(self, name, x, y, where=None):
        """Place a component by name. `where` ("Maths" or "Maths > Operators") picks between components
        that share a name (Addition, Rotate...)."""
        for proxy in self.gh.Instances.ComponentServer.ObjectProxies:
            d = proxy.Desc
            if d.Name != name or proxy.Obsolete or (where and f"{d.Category} > {d.SubCategory}".find(where) != 0):
                continue
            obj = proxy.CreateInstance()
            if hasattr(obj, "Params"):
                return self._place(obj, x, y)
        raise KeyError(f"No Grasshopper component called {name}" + (f" in {where}" if where else ""))

    def constant(self, param, *values):
        """Give an input fixed value(s), replacing any default it came with."""
        param.PersistentData.Clear()
        for v in values:
            if param.Type.IsInterface:  # takes any kind of value (Maths operators, Ladybug's inputs)
                goo = self.gh.Kernel.GH_Convert.ToGoo(v)
            else:  # takes its own value type only
                goo = self.System.Activator.CreateInstance(param.Type)
                if not goo.CastFrom(v):
                    raise ValueError(f"{param.Name} can't take {v!r}")
            param.PersistentData.Append(goo)

    def output(self, nick, source, x, y, panel=False):
        """A named output: a Panel (shows its value on the canvas) or a plain parameter."""
        if panel:
            out = self.panel(nick, x, y)
        else:
            out = self._place(self.gh.Kernel.Parameters.Param_Geometry(), x, y, nick)
        out.AddSource(source)
        return out

    def slider(self, nick, low, value, high, x, y, decimals=0):
        s = self.gh.Kernel.Special.GH_NumberSlider()
        acc = self.gh.GUI.Base.GH_SliderAccuracy
        s.Slider.Type = acc.Float if decimals else acc.Integer
        s.Slider.DecimalPlaces = decimals
        s.Slider.Minimum, s.Slider.Maximum = self.System.Decimal(low), self.System.Decimal(high)
        s.SetSliderValue(self.System.Decimal(value))
        return self._place(s, x, y, nick)

    def toggle(self, nick, value, x, y):
        t = self.gh.Kernel.Special.GH_BooleanToggle()
        t.Value = value
        return self._place(t, x, y, nick)

    def panel(self, nick, x, y):
        p = self.gh.Kernel.Special.GH_Panel()
        p.UserText = ""
        return self._place(p, x, y, nick)

    def choice(self, nick, items, x, y, selected=0):
        """A Value List (a dropdown): [(name, text value), ...]. The runner only accepts these names."""
        special = self.gh.Kernel.Special
        v = special.GH_ValueList()
        v.ListItems.Clear()
        for name, value in items:
            v.ListItems.Add(special.GH_ValueListItem(name, f'"{value}"'))
        v.ListMode = special.GH_ValueListMode.DropDown
        v.SelectItem(selected)
        return self._place(v, x, y, nick)

    def geometry(self, nick, x, y):
        return self._place(self.gh.Kernel.Parameters.Param_Geometry(), x, y, nick)

    def note(self, text, x, y, size=20):
        s = self.gh.Kernel.Special.GH_Scribble()
        s.Text = text
        s.Font = self.System.Drawing.Font("Arial", size)
        return self._place(s, x, y)

    def group(self, name, objects, rgb):
        g = self.gh.Kernel.Special.GH_Group()
        g.NickName = name
        g.Colour = self.System.Drawing.Color.FromArgb(120, *rgb)
        for o in objects:
            g.AddObject(o.InstanceGuid)
        return self._place(g, 0, 0)

    def wire(self, source, target):
        target.AddSource(source)

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if not self.gh.Kernel.GH_DocumentIO(self.doc).SaveQuiet(str(path)):
            raise IOError(f"Could not save {path}")
        print("wrote", path.relative_to(ROOT).as_posix())


INPUTS, OUTPUTS = (120, 200, 255), (255, 210, 120)  # blue-ish and orange-ish groups


def make_sum():
    """sum: two numbers in, their sum out. The Grasshopper version of Session 1's add tool.

    Students build this by hand in class (slide 7); this is the reference copy, in its own kit."""
    c = Canvas()
    c.note("sum: adds two numbers", 40, 20)
    a = c.slider("in:a", 0, 1, 1000, 40, 100, decimals=2)
    b = c.slider("in:b", 0, 2, 1000, 40, 150, decimals=2)
    add = c.component("Addition", 330, 125)
    c.wire(a, add.Params.Input[0])
    c.wire(b, add.Params.Input[1])
    out = c.panel("out:sum", 470, 110)
    c.wire(add.Params.Output[0], out)
    c.group("Inputs", [a, b], INPUTS)
    c.group("Outputs", [out], OUTPUTS)
    c.save(ROOT / "kits" / "sum" / "tools" / "sum" / "sum.gh")


def make_tower():
    """tower: Session 1's tower, rebuilt in Grasshopper, with more options from Session 3.

    With corners, rotation, podium_floors, setback at 0 and fit false it must match build() in
    kits/tower/tools/tower/tower.py.
    For each floor, t runs from 0 (ground) to 1 (top). A width x depth rectangle centred on the
    origin (its corners rounded by `corners`) is scaled by 1 + (taper - 1) t, rotated by rotation +
    twist t, and moved by lean t towards lean_dir and up by floor number x floor height. Each outline
    is extruded one floor up. A podium (the plot's outline, podium_floors high) goes underneath.
    With fit, each tower floor is clipped to the plot, set back from its edge by `setback`.
    """
    c = Canvas()
    M, U, V, T = "Maths > Operators", "Maths > Util", "Vector > Vector", "Transform > Euclidean"
    c.note("tower: the Session 1 tower, in Grasshopper", 40, 0, 24)
    sl = {}
    for i, (nick, low, value, high, decimals) in enumerate([
            ("floors", 1, 12, 80, 0), ("floor_height", 2.8, 3.5, 6.0, 2), ("width", 6, 20, 60, 1),
            ("depth", 6, 20, 60, 1), ("twist", -360, 0, 360, 0), ("taper", 0.2, 1.0, 2.0, 2),
            ("lean", 0, 0, 40, 1), ("lean_dir", 0, 0, 360, 0),
            ("corners", 0, 0, 1, 2), ("rotation", -180, 0, 180, 0), ("podium_floors", 0, 0, 20, 0),
            ("setback", 0, 0, 10, 1)]):
        sl[nick] = c.slider("in:" + nick, low, value, high, 40, 80 + 50 * i, decimals)
    fit = c.toggle("in:fit", False, 40, 700)
    inputs_group = list(sl.values()) + [fit]  # the plot joins this group below

    # t for each floor: a range from 0 to 1 in (floors - 1) steps; z: a series that starts on the podium
    x = 380
    steps = c.component("Subtraction", x, 80, M)
    c.wire(sl["floors"], steps.Params.Input[0]); c.constant(steps.Params.Input[1], 1)
    t = c.component("Range", x + 140, 80)
    c.wire(steps.Params.Output[0], t.Params.Input[1])
    t_out = t.Params.Output[0]
    base = c.component("Multiplication", x, 160, M)  # the podium's height: where the tower starts
    c.wire(sl["podium_floors"], base.Params.Input[0]); c.wire(sl["floor_height"], base.Params.Input[1])
    z = c.component("Series", x + 140, 160)
    c.wire(base.Params.Output[0], z.Params.Input[0])
    c.wire(sl["floor_height"], z.Params.Input[1]); c.wire(sl["floors"], z.Params.Input[2])
    c.group("1 · Each floor: t from 0 (ground) to 1 (top), and its height z", [steps, t, base, z], (200, 200, 200))

    # scale = 1 + (taper - 1) t ; angle = twist t ; lean offset = lean t, towards lean_dir
    y = 280
    tm1 = c.component("Subtraction", x, y, M)
    c.wire(sl["taper"], tm1.Params.Input[0]); c.constant(tm1.Params.Input[1], 1)
    tt = c.component("Multiplication", x + 140, y, M)
    c.wire(tm1.Params.Output[0], tt.Params.Input[0]); c.wire(t_out, tt.Params.Input[1])
    scale = c.component("Addition", x + 280, y, M)
    c.constant(scale.Params.Input[0], 1); c.wire(tt.Params.Output[0], scale.Params.Input[1])
    tw = c.component("Multiplication", x, y + 80, M)
    c.wire(sl["twist"], tw.Params.Input[0]); c.wire(t_out, tw.Params.Input[1])
    turn = c.component("Addition", x + 70, y + 120, M)  # the whole tower's rotation, plus its twist so far
    c.wire(sl["rotation"], turn.Params.Input[0]); c.wire(tw.Params.Output[0], turn.Params.Input[1])
    angle = c.component("Radians", x + 140, y + 80)
    c.wire(turn.Params.Output[0], angle.Params.Input[0])
    ln = c.component("Multiplication", x, y + 160, M)
    c.wire(sl["lean"], ln.Params.Input[0]); c.wire(t_out, ln.Params.Input[1])
    heading = c.component("Radians", x, y + 240)
    c.wire(sl["lean_dir"], heading.Params.Input[0])
    sin, cos = c.component("Sine", x + 140, y + 220), c.component("Cosine", x + 140, y + 270)
    c.wire(heading.Params.Output[0], sin.Params.Input[0]); c.wire(heading.Params.Output[0], cos.Params.Input[0])
    dx, dy = c.component("Multiplication", x + 280, y + 180, M), c.component("Multiplication", x + 280, y + 250, M)
    for d, trig in ((dx, sin), (dy, cos)):
        c.wire(ln.Params.Output[0], d.Params.Input[0]); c.wire(trig.Params.Output[0], d.Params.Input[1])
    move_by = c.component("Vector XYZ", x + 420, y + 200, V)  # sideways only: each floor is lifted after fitting
    c.wire(dx.Params.Output[0], move_by.Params.Input[0]); c.wire(dy.Params.Output[0], move_by.Params.Input[1])
    c.group("2 · How much each floor is scaled, turned and shifted", [tm1, tt, scale, tw, turn, angle, ln, heading, sin,
                                                                    cos, dx, dy, move_by], (200, 200, 200))

    import Rhino
    g = Rhino.Geometry
    plot = c._place(c.gh.Kernel.Parameters.Param_Curve(), 40, 760, "in:plot")
    c.constant(plot, g.Rectangle3d(g.Plane.WorldXY, g.Point3d(-15, -15, 0), g.Point3d(15, 15, 0)).ToNurbsCurve())

    # the ground-floor rectangle, centred on the origin, its corners rounded; then scale, rotate, move
    x2, y2 = 960, 80
    parts = []
    domains = []
    for i, key in enumerate(("width", "depth")):
        half = c.component("Division", x2, y2 + 90 * i, M)
        c.wire(sl[key], half.Params.Input[0]); c.constant(half.Params.Input[1], 2)
        neg = c.component("Negative", x2 + 120, y2 + 90 * i + 20, M)
        c.wire(half.Params.Output[0], neg.Params.Input[0])
        dom = c.component("Construct Domain", x2 + 240, y2 + 90 * i)
        c.wire(neg.Params.Output[0], dom.Params.Input[0]); c.wire(half.Params.Output[0], dom.Params.Input[1])
        parts += [half, neg, dom]
        domains.append(dom)
    short = c.component("Minimum", x2, y2 + 200, U)  # corner radius = corners x half the shorter side
    c.wire(sl["width"], short.Params.Input[0]); c.wire(sl["depth"], short.Params.Input[1])
    rounded = c.component("Multiplication", x2 + 120, y2 + 200, M)
    c.wire(short.Params.Output[0], rounded.Params.Input[0]); c.wire(sl["corners"], rounded.Params.Input[1])
    radius = c.component("Division", x2 + 240, y2 + 200, M)
    c.wire(rounded.Params.Output[0], radius.Params.Input[0]); c.constant(radius.Params.Input[1], 2)
    parts += [short, rounded, radius]
    rect = c.component("Rectangle", x2 + 380, y2 + 40, "Curve")
    c.wire(domains[0].Params.Output[0], rect.Params.Input[1]); c.wire(domains[1].Params.Output[0], rect.Params.Input[2])
    c.wire(radius.Params.Output[0], rect.Params.Input[3])
    scaled = c.component("Scale", x2 + 520, y2 + 140, "Transform")
    c.wire(rect.Params.Output[0], scaled.Params.Input[0]); c.wire(scale.Params.Output[0], scaled.Params.Input[2])
    turned = c.component("Rotate", x2 + 660, y2 + 140, T)
    c.wire(scaled.Params.Output[0], turned.Params.Input[0]); c.wire(angle.Params.Output[0], turned.Params.Input[1])
    shifted = c.component("Move", x2 + 800, y2 + 140, T)
    c.wire(turned.Params.Output[0], shifted.Params.Input[0]); c.wire(move_by.Params.Output[0], shifted.Params.Input[1])

    # fit: each floor clipped to the plot set back by `setback` (the plot itself when the setback is 0); a floor
    # may become several pieces (the plot isn't a rectangle) or none. Then every floor is lifted to its height.
    xf, yf = 380, 700
    inward = c.component("Negative", xf, yf, M)  # the plot runs anticlockwise: a negative offset goes inwards
    c.wire(sl["setback"], inward.Params.Input[0])
    inset = c.component("Offset Curve", xf + 120, yf, "Curve > Util")
    c.wire(plot, inset.Params.Input[0]); c.wire(inward.Params.Output[0], inset.Params.Input[1])
    c.constant(inset.Params.Input[3], 1)  # sharp corners: a polygon stays a polygon
    set_back = c.component("Larger Than", xf, yf + 90, M)
    c.wire(sl["setback"], set_back.Params.Input[0]); c.constant(set_back.Params.Input[1], 0)
    allowed = c.component("Stream Filter", xf + 240, yf + 40, "Sets > Tree")
    c.wire(set_back.Params.Output[0], allowed.Params.Input[0])
    c.wire(plot, allowed.Params.Input[1]); c.wire(inset.Params.Output[0], allowed.Params.Input[2])
    one_each = c.component("Graft Tree", xf + 360, yf + 120, "Sets > Tree")
    c.wire(shifted.Params.Output[0], one_each.Params.Input[0])
    clipped = c.component("Region Intersection", xf + 480, yf + 60, "Intersect")
    c.wire(one_each.Params.Output[0], clipped.Params.Input[0]); c.wire(allowed.Params.Output[0], clipped.Params.Input[1])
    fitted = c.component("Stream Filter", xf + 620, yf + 100, "Sets > Tree")
    c.wire(fit, fitted.Params.Input[0])
    c.wire(one_each.Params.Output[0], fitted.Params.Input[1]); c.wire(clipped.Params.Output[0], fitted.Params.Input[2])
    z_each = c.component("Graft Tree", xf + 620, yf + 200, "Sets > Tree")
    c.wire(z.Params.Output[0], z_each.Params.Input[0])
    rise = c.component("Unit Z", xf + 740, yf + 200, V)
    c.wire(z_each.Params.Output[0], rise.Params.Input[0])
    placed = c.component("Move", xf + 860, yf + 120, T)
    c.wire(fitted.Params.Output[0], placed.Params.Input[0]); c.wire(rise.Params.Output[0], placed.Params.Input[1])
    c.group("Fit: each floor clipped to the plot, set back by `setback` (when fit is true), then lifted",
            [inward, inset, set_back, allowed, one_each, clipped, fitted, z_each, rise, placed], (200, 200, 200))

    # the podium: the plot's outline, one copy per podium floor (none when podium_floors is 0), under the tower
    xp, yp = 380, 560
    levels = c.component("Maximum", xp, yp, U)  # at least 1, so the series is never empty
    c.wire(sl["podium_floors"], levels.Params.Input[0]); c.constant(levels.Params.Input[1], 1)
    pz = c.component("Series", xp + 120, yp)
    c.constant(pz.Params.Input[0], 0)
    c.wire(sl["floor_height"], pz.Params.Input[1]); c.wire(levels.Params.Output[0], pz.Params.Input[2])
    lift = c.component("Unit Z", xp + 240, yp, V)
    c.wire(pz.Params.Output[0], lift.Params.Input[0])
    stack = c.component("Move", xp + 360, yp, T)
    c.wire(plot, stack.Params.Input[0]); c.wire(lift.Params.Output[0], stack.Params.Input[1])
    has_podium = c.component("Larger Than", xp + 240, yp + 90, M)
    c.wire(sl["podium_floors"], has_podium.Params.Input[0]); c.constant(has_podium.Params.Input[1], 0)
    podium = c.component("Cull Pattern", xp + 480, yp + 30, "Sets > Sequence")
    c.wire(stack.Params.Output[0], podium.Params.Input[0]); c.wire(has_podium.Params.Output[0], podium.Params.Input[1])
    c.group("Podium: the plot's outline, once per podium floor", [levels, pz, lift, stack, has_podium, podium],
            (200, 200, 200))

    every = c.component("Merge", x2 + 940, y2 + 140, "Sets > Tree")  # podium floors first, then the tower's
    c.wire(podium.Params.Output[0], every.Params.Input[0]); c.wire(placed.Params.Output[0], every.Params.Input[1])
    for p in (every.Params.Input[0], every.Params.Input[1]):
        p.DataMapping = c.gh.Kernel.GH_DataMapping.Flatten
    floors_out = every.Params.Output[0]
    up = c.component("Unit Z", x2 + 660, y2 + 300, V)
    c.wire(sl["floor_height"], up.Params.Input[0])
    solid = c.component("Extrude", x2 + 800, y2 + 300, "Surface")
    c.wire(floors_out, solid.Params.Input[0]); c.wire(up.Params.Output[0], solid.Params.Input[1])
    capped = c.component("Cap Holes", x2 + 940, y2 + 300, "Surface")
    c.wire(solid.Params.Output[0], capped.Params.Input[0])
    area = c.component("Area", x2 + 940, y2 + 420, "Surface")
    c.wire(floors_out, area.Params.Input[0])
    gfa = c.component("Mass Addition", x2 + 1080, y2 + 420, M)
    c.wire(area.Params.Output[0], gfa.Params.Input[0])
    starts = c.component("End Points", x2 + 800, y2 + 520, "Curve > Analysis")  # height = the highest floor's + 1
    c.wire(floors_out, starts.Params.Input[0])
    levels_z = c.component("Deconstruct", x2 + 880, y2 + 520, "Vector > Point")
    c.wire(starts.Params.Output[0], levels_z.Params.Input[0])
    top = c.component("Bounds", x2 + 940, y2 + 520, "Maths > Domain")
    c.wire(levels_z.Params.Output[2], top.Params.Input[0])
    top_z = c.component("Deconstruct Domain", x2 + 1000, y2 + 520, "Maths > Domain")
    c.wire(top.Params.Output[0], top_z.Params.Input[0])
    height = c.component("Addition", x2 + 1080, y2 + 520, M)
    c.wire(top_z.Params.Output[1], height.Params.Input[0]); c.wire(sl["floor_height"], height.Params.Input[1])
    for p in (starts.Params.Input[0], levels_z.Params.Input[0], top.Params.Input[0]):
        p.DataMapping = c.gh.Kernel.GH_DataMapping.Flatten
    plot_area = c.component("Area", x2 + 940, y2 + 600, "Surface")
    c.wire(plot, plot_area.Params.Input[0])
    plot_m2 = c.component("Mass Addition", x2 + 1080, y2 + 600, M)
    c.wire(plot_area.Params.Output[0], plot_m2.Params.Input[0])
    podium_m2 = c.component("Multiplication", x2 + 1180, y2 + 660, M)
    c.wire(plot_m2.Params.Output[0], podium_m2.Params.Input[0]); c.wire(sl["podium_floors"], podium_m2.Params.Input[1])
    far = c.component("Division", x2 + 1180, y2 + 480, M)  # floor area ratio: floor area / plot area
    c.wire(gfa.Params.Output[0], far.Params.Input[0]); c.wire(plot_m2.Params.Output[0], far.Params.Input[1])
    # clipped: the tower's floor area before fitting minus after (0 when fit is off)
    before = c.component("Area", x2 + 940, y2 + 680, "Surface")
    c.wire(shifted.Params.Output[0], before.Params.Input[0])
    before_m2 = c.component("Mass Addition", x2 + 1080, y2 + 680, M)
    c.wire(before.Params.Output[0], before_m2.Params.Input[0])
    after = c.component("Area", x2 + 940, y2 + 740, "Surface")
    c.wire(placed.Params.Output[0], after.Params.Input[0])
    after_any = c.component("Merge", x2 + 1020, y2 + 740, "Sets > Tree")  # add a 0, so no floors left gives 0
    c.wire(after.Params.Output[0], after_any.Params.Input[0]); c.constant(after_any.Params.Input[1], 0.0)
    for p in (after.Params.Input[0], after_any.Params.Input[0]):
        p.DataMapping = c.gh.Kernel.GH_DataMapping.Flatten
    after_m2 = c.component("Mass Addition", x2 + 1080, y2 + 740, M)
    c.wire(after_any.Params.Output[0], after_m2.Params.Input[0])
    clipped_m2 = c.component("Subtraction", x2 + 1180, y2 + 710, M)
    c.wire(before_m2.Params.Output[0], clipped_m2.Params.Input[0]); c.wire(after_m2.Params.Output[0], clipped_m2.Params.Input[1])
    cents = c.component("Multiplication", x2 + 1180, y2 + 780, M)  # to 0.01 m2, so 'nothing clipped' reads 0
    c.wire(clipped_m2.Params.Output[0], cents.Params.Input[0]); c.constant(cents.Params.Input[1], 100)
    whole = c.component("Round", x2 + 1260, y2 + 780, U)
    c.wire(cents.Params.Output[0], whole.Params.Input[0])
    not_below = c.component("Maximum", x2 + 1340, y2 + 780, U)
    c.wire(whole.Params.Output[0], not_below.Params.Input[0]); c.constant(not_below.Params.Input[1], 0)
    clipped_out = c.component("Division", x2 + 1420, y2 + 780, M)
    c.wire(not_below.Params.Output[0], clipped_out.Params.Input[0]); c.constant(clipped_out.Params.Input[1], 100)
    c.group("3 · Each floor's outline, and a block one floor high", parts + [
        rect, scaled, turned, shifted, every, up, solid, capped, area, gfa, starts, levels_z, top, top_z, height,
        plot_area, plot_m2, podium_m2, far, before, before_m2, after, after_any, after_m2, clipped_m2, cents, whole, not_below,
        clipped_out],
        (200, 200, 200))

    # beyond the plot: for every point on a tower floor's outline that lies outside the plot, its distance to
    # the plot's edge; the largest. Points every 1/64 of the outline, plus its corners (the podium is the plot).
    x3, y3 = 960, 900
    spread = c.component("Divide Curve", x3 - 120, y3, "Curve > Division")
    c.wire(placed.Params.Output[0], spread.Params.Input[0]); c.constant(spread.Params.Input[1], 64)
    spread.Params.Input[0].DataMapping = c.gh.Kernel.GH_DataMapping.Flatten
    c.constant(spread.Params.Input[2], True)
    kinks = c.component("Discontinuity", x3 - 120, y3 + 90, "Curve > Analysis")
    c.wire(placed.Params.Output[0], kinks.Params.Input[0]); c.constant(kinks.Params.Input[1], 1)
    kinks.Params.Input[0].DataMapping = c.gh.Kernel.GH_DataMapping.Flatten
    corners = c.component("Merge", x3, y3, "Sets > Tree")
    c.wire(spread.Params.Output[0], corners.Params.Input[0]); c.wire(kinks.Params.Output[0], corners.Params.Input[1])
    flat3d = c.component("Flatten Tree", x3 + 60, y3, "Sets > Tree")
    c.wire(corners.Params.Output[0], flat3d.Params.Input[0])
    xyz = c.component("Deconstruct", x3 + 120, y3 + 120, "Vector > Point")
    c.wire(flat3d.Params.Output[0], xyz.Params.Input[0])
    flat = c.component("Construct Point", x3 + 180, y3 + 120, "Vector > Point")  # the corner dropped to the ground
    c.wire(xyz.Params.Output[0], flat.Params.Input[0]); c.wire(xyz.Params.Output[1], flat.Params.Input[1])
    inside = c.component("Point In Curve", x3 + 240, y3 - 40, "Curve")
    c.wire(flat.Params.Output[0], inside.Params.Input[0]); c.wire(plot, inside.Params.Input[1])
    outside = c.component("Smaller Than", x3 + 380, y3 - 40, "Maths")  # Point In Curve: 0 outside, 1 on, 2 inside
    c.wire(inside.Params.Output[0], outside.Params.Input[0]); c.constant(outside.Params.Input[1], 1)
    edge = c.component("Curve Closest Point", x3 + 240, y3 + 60, "Curve")
    c.wire(flat.Params.Output[0], edge.Params.Input[0]); c.wire(plot, edge.Params.Input[1])
    keep = c.component("Dispatch", x3 + 520, y3, "Sets > List")
    c.wire(edge.Params.Output[2], keep.Params.Input[0]); c.wire(outside.Params.Output[0], keep.Params.Input[1])
    none = c.component("Merge", x3 + 640, y3, "Sets > Tree")  # add a 0, so a tower inside the plot gives 0
    c.wire(keep.Params.Output[0], none.Params.Input[0]); c.constant(none.Params.Input[1], 0.0)
    order = c.component("Sort List", x3 + 760, y3, "Sets > List")
    c.wire(none.Params.Output[0], order.Params.Input[0])
    furthest = c.component("List Item", x3 + 880, y3, "Sets > List")
    c.wire(order.Params.Output[0], furthest.Params.Input[0]); c.constant(furthest.Params.Input[1], -1)
    c.group("4 · How far any floor reaches beyond the plot (0 if the tower stays inside)",
            [spread, kinks, corners, flat3d, xyz, flat, inside, outside, edge, keep, none, order, furthest],
            (200, 200, 200))
    c.group("Inputs: the tower parameters, and the plot", inputs_group + [plot], INPUTS)

    ox = x2 + 1360
    outs = [c.output("out:floors", floors_out, ox, y2 + 140),
            c.output("out:mass", capped.Params.Output[0], ox, y2 + 300),
            c.output("out:gfa_m2", gfa.Params.Output[0], ox, y2 + 400, panel=True),
            c.output("out:height_m", height.Params.Output[0], ox, y2 + 480, panel=True),
            c.output("out:far", far.Params.Output[0], ox, y2 + 560, panel=True),
            c.output("out:plot_m2", plot_m2.Params.Output[0], ox, y2 + 640, panel=True),
            c.output("out:podium_m2", podium_m2.Params.Output[0], ox, y2 + 720, panel=True),
            c.output("out:clipped_m2", clipped_out.Params.Output[0], ox, y2 + 880, panel=True),
            c.output("out:beyond_plot_m", furthest.Params.Output[0], ox, y2 + 960, panel=True)]
    c.group("Outputs", outs, OUTPUTS)
    c.save(ROOT / "kits" / "site" / "tools" / "tower" / "tower.gh")


# Cities for sun measures: name; latitude; longitude; time zone (standard time, hours from UTC).
# Ladybug can't look a city up by name, so the list is on the canvas. Add a city by adding a line.
CITIES = [
    ("London", 51.51, -0.13, 0), ("Paris", 48.86, 2.35, 1), ("Berlin", 52.52, 13.40, 1),
    ("Copenhagen", 55.68, 12.57, 1), ("Rotterdam", 51.92, 4.48, 1), ("Vienna", 48.21, 16.37, 1),
    ("Milan", 45.46, 9.19, 1), ("Barcelona", 41.39, 2.17, 1), ("Bucharest", 44.43, 26.10, 2),
    ("Athens", 37.98, 23.73, 2), ("New York", 40.71, -74.01, -5), ("Singapore", 1.35, 103.82, 8),
    ("Sydney", -33.87, 151.21, 10),
]


def make_sun_lost(tool, target, context, note):
    """A sun measure: hours of direct sun on `target` on 21 March, and how much of it the tower takes away.

    Runs Ladybug twice: with the tower (and any context) casting shadows, and without the tower (an empty
    plot). The UK's BRE guide (BR 209) treats keeping less than 0.8 times the former sunlight (a loss of
    more than 20%) as a noticeable loss.
    """
    c = Canvas()
    LB = "Ladybug"
    c.note(note, 40, 0, 24)
    tower = c.geometry("in:tower", 40, 80)
    others = [c.geometry("in:context", 40, 130)] if context else []
    park = c.geometry("in:" + target, 40, 180)
    city = c.choice("in:city", [(n, f"{n};{lat};{lon};{tz}") for n, lat, lon, tz in CITIES], 40, 240)
    c.group("Inputs", [tower, *others, park, city], INPUTS)

    split = c.component("Text Split", 260, 240)
    c.wire(city, split.Params.Input[0]); c.constant(split.Params.Input[1], ";")
    parts = []
    for i in range(4):
        item = c.component("List Item", 400, 200 + 60 * i, "Sets > List")
        c.wire(split.Params.Output[0], item.Params.Input[0]); c.constant(item.Params.Input[1], i)
        parts.append(item)
    where = c.component("LB Construct Location", 560, 240, LB)
    for item, nick in zip(parts, ("_name_", "_latitude_", "_longitude_", "_time_zone_")):
        c.wire(item.Params.Output[0], next(p for p in where.Params.Input if p.NickName == nick))
    day = c.component("LB Analysis Period", 560, 400, LB)
    for nick, value in (("_start_month_", 3), ("_start_day_", 21), ("_end_month_", 3), ("_end_day_", 21), ("_timestep_", 4)):
        c.constant(next(p for p in day.Params.Input if p.NickName == nick), value)
    sun = c.component("LB SunPath", 760, 300, LB)
    c.wire(where.Params.Output[0], next(p for p in sun.Params.Input if p.NickName == "_location"))
    c.wire(next(p for p in day.Params.Output if p.NickName == "hoys"), next(p for p in sun.Params.Input if p.NickName == "hoys_"))
    c.group("1 · Where and when: the sun's positions every 15 minutes on 21 March", [split, *parts, where, day, sun],
            (200, 200, 200))

    def sun_hours(y, casting, title):
        """Direct sun hours at points 2 m apart on the target, with `casting` throwing shadows; and their average."""
        hours = c.component("LB Direct Sun Hours", 960, y, LB)
        inp = {p.NickName: p for p in hours.Params.Input}
        c.wire(next(p for p in sun.Params.Output if p.NickName == "vectors"), inp["_vectors"])
        c.constant(inp["_timestep_"], 4)
        c.wire(park, inp["_geometry"])
        for source in casting:
            c.wire(source, inp["context_"])
        c.constant(inp["_grid_size"], 2.0)
        c.constant(inp["_run"], True)
        mean = c.component("Average", 1160, y + 40)
        c.wire(next(p for p in hours.Params.Output if p.NickName == "results"), mean.Params.Input[0])
        c.group(title, [hours, mean], (200, 200, 200))
        return hours, mean

    with_tower, mean = sun_hours(80, [tower, *others], f"2 · Sun on the {target} with the tower")
    _, empty = sun_hours(380, others, f"3 · Sun on the {target} with an empty plot")
    lost = c.component("Subtraction", 1320, 260, "Maths > Operators")
    c.wire(empty.Params.Output[0], lost.Params.Input[0]); c.wire(mean.Params.Output[0], lost.Params.Input[1])
    ratio = c.component("Division", 1460, 260, "Maths > Operators")
    c.wire(lost.Params.Output[0], ratio.Params.Input[0]); c.wire(empty.Params.Output[0], ratio.Params.Input[1])
    percent = c.component("Multiplication", 1600, 260, "Maths > Operators")
    c.wire(ratio.Params.Output[0], percent.Params.Input[0]); c.constant(percent.Params.Input[1], 100)
    c.group("4 · Sun lost = (empty plot − with tower) ÷ empty plot", [lost, ratio, percent], (200, 200, 200))

    mesh = next(p for p in with_tower.Params.Output if p.NickName == "mesh")
    outs = [c.output("out:sun_hours", mean.Params.Output[0], 1800, 60, panel=True),
            c.output("out:sun_hours_empty_plot", empty.Params.Output[0], 1800, 150, panel=True),
            c.output("out:sun_lost_percent", percent.Params.Output[0], 1800, 240, panel=True),
            c.output("out:sun_map", mesh, 1800, 340),
            c.output("out:location", where.Params.Output[0], 1800, 400, panel=True)]
    c.group("Outputs", outs, OUTPUTS)
    c.save(ROOT / "kits" / "measures" / "tools" / tool / f"{tool}.gh")


def make_park_sun():
    make_sun_lost("park_sun", "park", True, "park_sun: sun on the park on 21 March (Ladybug)")


def make_river_view():
    """river_view: how much of the tower people on the river see (Ladybug's Visibility Percent).

    Each point 2 m apart on the tower's surface gets the share of viewpoints that can see it, with the
    neighbours (and the tower itself) in the way. Seen area = that share, averaged, x the surface area.
    """
    c = Canvas()
    LB = "Ladybug"
    c.note("river_view: how much of the tower people on the river see (Ladybug)", 40, 0, 24)
    tower, context, views = c.geometry("in:tower", 40, 80), c.geometry("in:context", 40, 130), c.geometry("in:viewpoints", 40, 180)
    c.group("Inputs", [tower, context, views], INPUTS)
    seen = c.component("LB Visibility Percent", 300, 80, LB)
    inp = {p.NickName: p for p in seen.Params.Input}
    c.wire(views, inp["_view_points"]); c.wire(tower, inp["_geometry"]); c.wire(context, inp["context_"])
    c.constant(inp["_grid_size"], 2.0)
    c.constant(inp["_run"], True)
    out = {p.NickName: p for p in seen.Params.Output}
    share = c.component("Average", 520, 60)
    c.wire(out["results"], share.Params.Input[0])
    surface = c.component("Area", 520, 160, "Surface")
    c.wire(out["mesh"], surface.Params.Input[0])
    product = c.component("Multiplication", 660, 100, "Maths > Operators")
    c.wire(share.Params.Output[0], product.Params.Input[0]); c.wire(surface.Params.Output[0], product.Params.Input[1])
    area = c.component("Division", 800, 100, "Maths > Operators")
    c.wire(product.Params.Output[0], area.Params.Input[0]); c.constant(area.Params.Input[1], 100)
    c.group("1 · For each point on the tower: the % of viewpoints that see it. Seen area = average % × surface",
            [seen, share, surface, product, area], (200, 200, 200))
    outs = [c.output("out:seen_m2", area.Params.Output[0], 980, 60, panel=True),
            c.output("out:view_map", out["mesh"], 980, 160)]
    c.group("Outputs", outs, OUTPUTS)
    c.save(ROOT / "kits" / "measures" / "tools" / "river_view" / "river_view.gh")


def make_terraces():
    """terraces: the open roof each floor leaves where the floor above steps back or turns.

    Floor outlines sorted bottom to top; for each floor, its outline minus the one above it (Region
    Difference, on that floor's plane). Built-in components only.
    """
    c = Canvas()
    L, M = "Sets > List", "Maths > Operators"
    c.note("terraces: open roof left where the floor above steps back", 40, 0, 24)
    floors = c.geometry("in:floors", 40, 80)
    c.group("Inputs", [floors], INPUTS)
    area = c.component("Area", 200, 80, "Surface")
    c.wire(floors, area.Params.Input[0])
    xyz = c.component("Deconstruct", 330, 100, "Vector > Point")
    c.wire(area.Params.Output[1], xyz.Params.Input[0])
    order = c.component("Sort List", 460, 80, L)
    c.wire(xyz.Params.Output[2], order.Params.Input[0]); c.wire(floors, order.Params.Input[1])
    below, below_z = c.component("Cull Index", 600, 40, "Sets > Sequence"), c.component("Cull Index", 600, 160, "Sets > Sequence")
    for cull, source in ((below, order.Params.Output[1]), (below_z, order.Params.Output[0])):
        c.wire(source, cull.Params.Input[0]); c.constant(cull.Params.Input[1], -1); c.constant(cull.Params.Input[2], True)
    above = c.component("Shift List", 600, 100, L)
    c.wire(order.Params.Output[1], above.Params.Input[0]); c.constant(above.Params.Input[1], 1); c.constant(above.Params.Input[2], False)
    origin = c.component("Construct Point", 740, 160, "Vector > Point")
    c.wire(below_z.Params.Output[0], origin.Params.Input[2])
    plane = c.component("XY Plane", 860, 160, "Vector > Plane")
    c.wire(origin.Params.Output[0], plane.Params.Input[0])
    c.group("1 · Floors from bottom to top: each floor (except the top) with the floor above it",
            [area, xyz, order, below, below_z, above, origin, plane], (200, 200, 200))
    grafted = []
    for i, source in enumerate((below.Params.Output[0], above.Params.Output[0], plane.Params.Output[0])):
        g = c.component("Graft Tree", 1000, 40 + 60 * i, "Sets > Tree")
        c.wire(source, g.Params.Input[0])
        grafted.append(g)
    terrace = c.component("Region Difference", 1140, 80, "Intersect")
    for g, inp in zip(grafted, terrace.Params.Input):
        c.wire(g.Params.Output[0], inp)
    shapes = c.component("Boundary Surfaces", 1280, 40, "Surface")
    c.wire(terrace.Params.Output[0], shapes.Params.Input[0])
    each = c.component("Area", 1400, 40, "Surface")  # of the surfaces: a ring-shaped terrace keeps its hole
    c.wire(shapes.Params.Output[0], each.Params.Input[0])
    flat = c.component("Flatten Tree", 1520, 40, "Sets > Tree")
    c.wire(each.Params.Output[0], flat.Params.Input[0])
    none = c.component("Merge", 1640, 80, "Sets > Tree")  # add a 0, so a tower with no terraces gives 0
    c.wire(flat.Params.Output[0], none.Params.Input[0]); c.constant(none.Params.Input[1], 0.0)
    total = c.component("Mass Addition", 1760, 40, M)
    c.wire(none.Params.Output[0], total.Params.Input[0])
    sizes = c.component("Sort List", 1760, 140, L)
    c.wire(none.Params.Output[0], sizes.Params.Input[0])
    largest = c.component("List Item", 1880, 140, L)
    c.wire(sizes.Params.Output[0], largest.Params.Input[0]); c.constant(largest.Params.Input[1], -1)
    c.group("2 · Terrace = a floor minus the floor above it. Add them up, and find the largest",
            [*grafted, terrace, shapes, each, flat, none, total, sizes, largest], (200, 200, 200))
    outs = [c.output("out:terrace_m2", total.Params.Output[0], 2040, 60, panel=True),
            c.output("out:largest_terrace_m2", largest.Params.Output[0], 2040, 150, panel=True),
            c.output("out:terraces", shapes.Params.Output[0], 2040, 240)]
    c.group("Outputs", outs, OUTPUTS)
    c.save(ROOT / "kits" / "measures" / "tools" / "terraces" / "terraces.gh")


def make_daylit():
    """daylit: the share of a tower's floor area within `depth` metres of the facade.

    The instructor's reference for slide 13, where students build it by hand: the same components, in
    the same order. Each floor outline is offset inward by depth (a negative distance: the tower's outlines
    run anticlockwise); what's left inside is the dark core. A floor narrower than 2 x depth has no core:
    Offset Curve gives nothing and warns, so a 0 is merged in to make the sum 0 rather than empty.
    """
    c = Canvas()
    M = "Maths > Operators"
    c.note("daylit: how much of each floor is near a window", 40, 0, 24)
    floors = c._place(c.gh.Kernel.Parameters.Param_Curve(), 40, 80, "in:floors")
    depth = c.slider("in:depth", 3, 7, 12, 40, 160, decimals=1)
    c.group("Inputs", [floors, depth], INPUTS)
    neg = c.component("Negative", 300, 160, M)
    c.wire(depth, neg.Params.Input[0])
    core = c.component("Offset Curve", 420, 100, "Curve > Util")
    c.wire(floors, core.Params.Input[0]); c.wire(neg.Params.Output[0], core.Params.Input[1])
    core_area = c.component("Area", 560, 100, "Surface")
    c.wire(core.Params.Output[0], core_area.Params.Input[0])
    zero = c.component("Merge", 680, 100, "Sets > Tree")  # add a 0, so a tower with no dark core gives 0
    c.wire(core_area.Params.Output[0], zero.Params.Input[0]); c.constant(zero.Params.Input[1], 0.0)
    dark = c.component("Mass Addition", 800, 100, M)
    c.wire(zero.Params.Output[0], dark.Params.Input[0])
    dark.Params.Input[0].DataMapping = c.gh.Kernel.GH_DataMapping.Flatten  # Offset Curve gives one branch per floor
    c.group("1 · The dark core: each floor offset inward by depth, its area added up", [neg, core, core_area, zero, dark],
            (200, 200, 200))
    floor_area = c.component("Area", 560, 260, "Surface")
    c.wire(floors, floor_area.Params.Input[0])
    total = c.component("Mass Addition", 800, 260, M)
    c.wire(floor_area.Params.Output[0], total.Params.Input[0])
    c.group("2 · All the floor area", [floor_area, total], (200, 200, 200))
    share = c.component("Expression", 960, 180, "Maths > Script")
    share.Expression = "100*(1-y/x)"
    c.wire(total.Params.Output[0], share.Params.Input[0]); c.wire(dark.Params.Output[0], share.Params.Input[1])
    outs = [c.output("out:daylit_percent", share.Params.Output[0], 1120, 160, panel=True),
            c.output("out:dark_m2", dark.Params.Output[0], 1120, 60, panel=True)]
    c.group("Outputs", outs, OUTPUTS)
    c.save(ROOT / "instructor" / "solutions" / "daylit" / "daylit.gh")


def make_neighbours_sun():
    """The neighbours are measured and also block their own sun, so they need no separate context."""
    make_sun_lost("neighbours_sun", "neighbours", False, "neighbours_sun: sun on the neighbouring buildings on 21 March (Ladybug)")


# The site: Session 1's wish, "a 30 x 30 m plot next to a park, noticed from the river". Metres, north = +y.
SITE = {
    "Plot": {"rectangle": (-15, -15, 15, 15)},
    "Park": {"surface": (-45, 27, 45, 87)},  # across a 12 m street, north of the plot: the tower's shadow falls on it
    "River": {"surface": (-160, 110, 160, 150)},
    "River views": {"points": [(x, 130, 1.6) for x in range(-120, 121, 40)]},  # eye height, mid-river
    "Neighbours": {"boxes": [(-45, -15, -21, 15, 18), (21, -15, 45, 15, 24), (-45, -55, 45, -27, 15),
                             (-95, 27, -57, 87, 21), (57, 27, 95, 87, 18)]},
}
SITE_COLOURS = {"Plot": (200, 40, 40), "Park": (90, 160, 80), "River": (70, 130, 200), "River views": (30, 80, 160),
                "Neighbours": (150, 150, 150)}


def write_site(layers, path, views=()):
    """Write a site file: layers {name: (colour, [geometry])} under a parent layer "Site", in metres, saved for
    Rhino 8 and 9. `views`: named views [(name, camera location, target, lens mm)], so every picture is framed
    the same way."""
    import Rhino
    import System
    g = Rhino.Geometry
    model = Rhino.FileIO.File3dm()
    model.Settings.ModelUnitSystem = Rhino.UnitSystem.Meters
    model.Settings.ModelAbsoluteTolerance = 0.001
    parent = Rhino.DocObjects.Layer()
    parent.Name = "Site"
    model.AllLayers.Add(parent)
    parent_id = model.AllLayers.FindName("Site", System.Guid.Empty).Id
    for name, (colour, things) in layers.items():
        layer = Rhino.DocObjects.Layer()
        layer.Name, layer.ParentLayerId = name, parent_id
        layer.Color = System.Drawing.Color.FromArgb(*colour)
        model.AllLayers.Add(layer)
        attributes = Rhino.DocObjects.ObjectAttributes()
        attributes.LayerIndex = model.AllLayers.FindName(name, parent_id).Index
        for thing in things:
            if isinstance(thing, g.Point3d):
                model.Objects.AddPoint(thing, attributes)
            elif isinstance(thing, g.Curve):
                model.Objects.AddCurve(thing, attributes)
            else:
                model.Objects.AddBrep(thing, attributes)
    if views:  # a named view can only be made from a real viewport: borrow the open Rhino's, then put it back
        doc = Rhino.RhinoDoc.ActiveDoc
        port = doc.Views.ActiveView.ActiveViewport
        name_before = port.Name
        port.PushViewProjection()
        for name, eye, target, lens in views:
            port.ChangeToPerspectiveProjection(True, float(lens))
            port.SetCameraLocations(g.Point3d(*target), g.Point3d(*eye))
            port.CameraUp = g.Vector3d.ZAxis
            index = doc.NamedViews.Add(name, port.Id)
            model.AllNamedViews.Add(doc.NamedViews[index])
            doc.NamedViews.Delete(index)
        port.PopViewProjection()
        port.Name = name_before
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not model.Write(str(path), 8):
        raise IOError(f"Could not write {path}")
    # A named view borrowed from a viewport that wasn't the right one is written with no camera (it happened once,
    # through the MCP): read the file back and check each view's camera is where it was asked to be.
    written = {v.Name: v.Viewport.CameraLocation for v in Rhino.FileIO.File3dm.Read(str(path)).AllNamedViews}
    for name, eye, _, _ in views:
        if name not in written or written[name].DistanceTo(g.Point3d(*eye)) > 0.01:
            raise IOError(f"{path}: the named view '{name}' was written without its camera. Run this in Rhino "
                          f"with a document open and a Perspective view.")
    print("wrote", path.relative_to(ROOT).as_posix() if ROOT in path.parents else path)


def make_site():
    """site.3dm: plot, park, river, viewpoints on the river and neighbouring blocks."""
    import Rhino
    g = Rhino.Geometry
    layers = {}
    for name, things in SITE.items():
        made = []
        for kind, value in things.items():
            if kind == "rectangle":
                x0, y0, x1, y1 = value
                made.append(g.Rectangle3d(g.Plane.WorldXY, g.Point3d(x0, y0, 0), g.Point3d(x1, y1, 0)).ToNurbsCurve())
            elif kind == "surface":
                x0, y0, x1, y1 = value
                surface = g.PlaneSurface(g.Plane.WorldXY, g.Interval(x0, x1), g.Interval(y0, y1))
                made.append(g.Brep.CreateFromSurface(surface))
            elif kind == "points":
                made += [g.Point3d(*p) for p in value]
            elif kind == "boxes":
                made += [g.Box(g.Plane.WorldXY, g.Interval(x0, x1), g.Interval(y0, y1), g.Interval(0, h)).ToBrep()
                         for x0, y0, x1, y1, h in value]
        layers[name] = (SITE_COLOURS[name], made)
    write_site(layers, ROOT / "kits" / "site" / "site" / "site.3dm")


DUMBO_COLOURS = dict(SITE_COLOURS, Context=(205, 205, 205), Bridge=(120, 110, 100))
DUMBO_VIEWS = [("Aerial", (-210, 290, 210), (0, 20, 30), 35),  # from above the river, to the north-west
               ("From the river", (-60, 330, 1.6), (0, 0, 45), 35),  # a passenger on the East River ferry
               ("From the park", (-20, 120, 1.6), (0, 0, 40), 24)]  # on the lawn, looking back at the plot


def make_dumbo(path=None):
    """dumbo.3dm: Session 3's real site in Brooklyn, from scripts/data/dumbo.json (made by make_site_nyc.py).
    Same layer names as site.3dm, so the measures work on it unchanged; plus Context (buildings further away,
    for the picture and for sun studies that want them) and Bridge (the Manhattan Bridge's deck, approximate)."""
    import json
    import Rhino
    g = Rhino.Geometry
    site = json.loads((ROOT / "scripts" / "data" / "dumbo.json").read_text(encoding="utf-8"))

    def outline(ring, z=0.0):
        points = [g.Point3d(x, y, z) for x, y in ring]
        curve = g.PolylineCurve(points + points[:1])
        if curve.ClosedCurveOrientation(g.Vector3d.ZAxis) != g.CurveOrientation.CounterClockwise:
            curve.Reverse()
        return curve

    def flat(ring):
        return g.Brep.CreatePlanarBreps(outline(ring), 0.001)[0]

    def block(ring, bottom, top):
        surface = g.Surface.CreateExtrusion(outline(ring, bottom), g.Vector3d(0, 0, top - bottom))
        return surface.ToBrep().CapPlanarHoles(0.001)

    joined = g.Curve.CreateBooleanUnion([outline(r) for r in site["plot"]], 0.01)
    if len(joined) != 1:
        raise ValueError(f"The plot's lots didn't join into one outline ({len(joined)} pieces)")
    plot = joined[0]
    plot.RemoveShortSegments(0.05)
    simple = plot.Simplify(g.CurveSimplifyOptions.All, 0.01, 0.1)
    plot = simple or plot
    if plot.ClosedCurveOrientation(g.Vector3d.ZAxis) != g.CurveOrientation.CounterClockwise:
        plot.Reverse()
    def off_the_plot(ring):
        """The building's outline, trimmed where it overlaps the plot. Lots and footprints come from different
        surveys and disagree by a metre or so; the lot line wins, so the plot and the building share a wall."""
        curve = outline(ring)
        if not g.Curve.PlanarCurveCollision(curve, plot, g.Plane.WorldXY, 0.01):
            return curve, 0.0
        pieces = g.Curve.CreateBooleanDifference(curve, plot, 0.01)
        if not pieces:
            return curve, 0.0
        kept = max(pieces, key=lambda p: g.AreaMassProperties.Compute(p).Area)
        return kept, g.AreaMassProperties.Compute(curve).Area - g.AreaMassProperties.Compute(kept).Area

    def block_from(curve, top):
        surface = g.Surface.CreateExtrusion(curve, g.Vector3d(0, 0, top))
        return surface.ToBrep().CapPlanarHoles(0.001)

    buildings = {"neighbours": [], "context": []}
    for b in site["buildings"]:
        curve, removed = off_the_plot(b["ring"])
        if removed > 0.01:
            print(f"trimmed {removed:.1f} m2 off a {b['height']:.0f} m {b['kind'][:-1]} (BIN {b.get('bin')}) at the lot line")
        made = block_from(curve, b["height"])
        if made:
            buildings[b["kind"]].append(made)
    bridge = site["bridge"]
    layers = {
        "Plot": [plot],
        "Park": [flat(r) for r in site["park"]],
        "River": [flat(r) for r in site["river"]],
        "River views": [g.Point3d(*p) for p in site["river_views"]],
        "Neighbours": buildings["neighbours"],
        "Context": buildings["context"],
        "Bridge": [block(bridge["ring"], bridge["bottom"], bridge["top"])],
    }
    write_site({k: (DUMBO_COLOURS[k], v) for k, v in layers.items()},
               path or ROOT / "kits" / "dumbo" / "site" / "dumbo.3dm", DUMBO_VIEWS)
    a = g.AreaMassProperties.Compute(plot)
    box = plot.GetBoundingBox(True)
    print(f"plot {a.Area:.1f} m2, centre ({a.Centroid.X:.2f}, {a.Centroid.Y:.2f}), {box.Max.X - box.Min.X:.1f} x "
          f"{box.Max.Y - box.Min.Y:.1f} m; {len(buildings['neighbours'])} neighbours, {len(buildings['context'])} "
          f"context")


def main():
    make_sum()
    make_tower()
    make_site()
    make_dumbo()
    make_park_sun()
    make_neighbours_sun()
    make_river_view()
    make_terraces()
    make_daylit()


if __name__ == "__main__":
    main()
