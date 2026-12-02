# Tower: Session 1's tower, built in Grasshopper on a site

## Who asks, and why
Anyone exploring a tower for the plot in an open site file: `site/site.3dm` (Session 2's 30 × 30 m plot) or `site/dumbo.3dm` (Session 3's real lot in Brooklyn). Its first eight numbers are the same as `tower.py`'s and build the same tower, but in Rhino, next to the park and the river, where other tools can measure it. Five more, added in Session 3, round the corners, turn the whole tower, put a podium under it, and keep every floor inside the plot.

## Inputs

| On the canvas | Unit | Allowed range | Default | Meaning |
|---|---|---|---|---|
| `in:floors` | | 1 to 80, whole | 12 | Number of storeys of the tower, above the podium |
| `in:floor_height` | m | 2.8 to 6, 2 decimals | 3.5 | Floor-to-floor height, the podium's too |
| `in:width` | m | 6 to 60, 1 decimal | 20 | Ground floor size east-west (before any rotation) |
| `in:depth` | m | 6 to 60, 1 decimal | 20 | Ground floor size north-south (before any rotation) |
| `in:twist` | deg | −360 to 360, whole | 0 | Rotation from the ground floor to the top floor (positive = anticlockwise from above) |
| `in:taper` | × | 0.2 to 2, 2 decimals | 1 | Top floor size relative to the ground floor |
| `in:lean` | m | 0 to 40, 1 decimal | 0 | How far the top floor is shifted sideways |
| `in:lean_dir` | deg | 0 to 360, whole | 0 | Compass direction of the lean (0 = north, 90 = east) |
| `in:corners` | | 0 to 1, 2 decimals | 0 | How round the corners are: 0 = sharp, 1 = as round as they can be (a circle if width = depth) |
| `in:rotation` | deg | −180 to 180, whole | 0 | Turns the whole tower on plan (positive = anticlockwise from above), e.g. to line it up with the street |
| `in:podium_floors` | | 0 to 20, whole | 0 | Storeys of a podium that fills the whole plot, under the tower. 0 = no podium |
| `in:fit` | | true or false | false | Keep every tower floor inside the plot: cut off whatever reaches beyond it (minus the setback). false = build the tower as designed, wherever it reaches |
| `in:setback` | m | 0 to 10, 1 decimal | 0 | With `fit`: how far the tower stays back from the plot's edge. Does nothing when `fit` is false |
| `in:plot` | | a closed curve, e.g. `layer:Site::Plot` | a 30 × 30 m square | The plot boundary, running anticlockwise. **Give it on any site but `site.3dm`**: the podium is this curve |

## What it does
For each tower floor, *t* runs from 0 (its lowest floor) to 1 (its top floor).

1. Draw a width × depth rectangle centred on the middle of the plot (the origin of the site file). Round its corners with a radius of corners × half the shorter side.
2. Scale it by 1 + (taper − 1) × *t*.
3. Turn it by rotation + twist × *t* degrees.
4. Shift it by lean × *t* towards `lean_dir`.
5. If `fit` is true: cut the outline down to the part inside the plot, shrunk inwards by `setback` on every side. A floor can become several pieces (the plot isn't a rectangle), or none: a floor wholly outside is left out.
6. Lift each outline to (podium floors + floor number) × floor height.
7. The podium: one copy of the plot's outline for each podium floor, from the ground up.
8. Extrude each outline, podium and tower, one floor height up: one block per floor.
9. Floor area = all the outlines' areas added up, podium included. Height = the top of the highest floor left. Floor area ratio = floor area ÷ plot area. Clipped = the tower's floor area before step 5 minus after it.
10. Beyond the plot: for every point of a tower floor's outline (its corners, and 64 points along it) that lies outside the plot, seen from above, its distance to the plot's edge. The largest one; 0 if the whole tower stays inside. The podium is the plot, so it never counts.

## Outputs

| On the canvas | Unit | Meaning |
|---|---|---|
| `out:floors` | | The floor outlines, podium first, baked to `runs::tower::<run>::floors` |
| `out:mass` | | One block per floor, baked to `runs::tower::<run>::mass` |
| `out:gfa_m2` | m² | Gross floor area, podium included |
| `out:height_m` | m | Height to the roof of the highest floor left |
| `out:far` | | Floor area ratio: floor area ÷ plot area |
| `out:plot_m2` | m² | The plot's area |
| `out:podium_m2` | m² | The podium's floor area (0 = no podium) |
| `out:clipped_m2` | m² | Floor area that `fit` cut off to keep the tower inside the plot (0 = nothing, or `fit` is false) |
| `out:beyond_plot_m` | m | How far any tower floor reaches beyond the plot, seen from above (0 = inside) |

## Test cases
With `corners`, `rotation`, `podium_floors` and `setback` left at 0 and `fit` false, the same inputs given to `tower.py` give the same results (floor areas within 0.01 m²: `tower.py` rounds its corners to 0.1 mm). The rest are worked out by hand: a floor with rounded corners has area width × depth − (4 − π) × radius². All on the default 30 × 30 m plot.

| Inputs | Expected output |
|---|---|
| none (all defaults) | `gfa_m2 = 4800`, `height_m = 42`, `far = 5.33`, `beyond_plot_m = 0` |
| `floors = 30, floor_height = 3.2, width = 24, depth = 18, twist = 90, taper = 0.6, lean = 8, lean_dir = 45` | `gfa_m2 = 8479.12`, `height_m = 96` |
| `floors = 1, width = 10, depth = 12` | `gfa_m2 = 120`, `height_m = 3.5` |
| `floors = 40, width = 15.5, depth = 33.3, twist = -200, taper = 1.8, lean = 40, lean_dir = 200` | `gfa_m2 = 41623.75`, `height_m = 140`, `beyond_plot_m = 55.52` |
| `floors = 30, lean = 20, lean_dir = 180` | `beyond_plot_m = 15` (the top floor's south edge is 15 m past the plot) |
| `width = 34` | `beyond_plot_m = 2` (2 m over on each side) |
| `corners = 0.5` | `gfa_m2 = 4542.48` (radius 5 m: 400 − 0.86 × 25 = 378.54 m² a floor) |
| `floors = 1, width = 10, depth = 12, corners = 1` | `gfa_m2 = 98.54` (radius 5 m) |
| `width = 20, depth = 20, corners = 1` | `gfa_m2 = 3769.91` (a cylinder: 12 × π × 10²) |
| `width = 34, depth = 34, corners = 0.9` | `beyond_plot_m = 2` (the flat sides are 2 m over; the rounded corners are not) |
| `rotation = 30` | `gfa_m2 = 4800` (turning doesn't change the area) |
| `floors = 1, width = 40, depth = 10, rotation = 45` | `beyond_plot_m = 2.68` |
| `podium_floors = 2` | `gfa_m2 = 6600`, `height_m = 49`, `podium_m2 = 1800`, `far = 7.33` |
| `fit = true, width = 34` | `gfa_m2 = 7200`, `clipped_m2 = 960`, `beyond_plot_m = 0` (cut to 30 × 20 m: 80 m² off each floor) |
| `fit = true, setback = 2` | `gfa_m2 = 4800`, `clipped_m2 = 0` (the 20 × 20 m floors fit inside 26 × 26 m) |
| `fit = true, setback = 5, width = 24, depth = 24` | `gfa_m2 = 4800`, `clipped_m2 = 2112` (cut to 20 × 20 m) |
| `fit = true, floors = 20, width = 10, depth = 10, lean = 40, lean_dir = 90` | `height_m = 35`, `clipped_m2 = 1236.84` (the top 10 floors are wholly outside, so they are left out) |
| `floors = 81` | refused: outside 1 to 80 |

## What it can't tell you
Anything about the park, the river or the neighbours: it builds the tower, it doesn't judge it. That's what measures are for. Whether reaching beyond the plot is allowed: it says how far, not whether that's acceptable over a street. `fit` keeps the tower in by cutting floors, not by redesigning them: a twisted tower gets flat sides where it meets the edge, and `clipped_m2` says what that cost. Whether the floor area is usable: a podium that fills the plot is deep and dark in the middle, and floor area counts it all the same.
