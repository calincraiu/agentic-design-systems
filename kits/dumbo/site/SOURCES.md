# The DUMBO site: what's in it, and where it came from

A real plot in DUMBO, Brooklyn, New York: the two tax lots at **96 Plymouth Street** and **26 Washington Street** (Brooklyn block 27). Across Plymouth Street to the north is the Main Street section of **Brooklyn Bridge Park**, and beyond it the **East River** and the Manhattan skyline. The Manhattan Bridge passes just to the east.

Open `dumbo.3dm` with **File › Open**, not Import: it is in metres, and importing it into a millimetre file scales it up 1000 times.

## Layers

| Layer | What's on it |
|---|---|
| `Site::Plot` | The plot's outline: the two lots joined, 1,756 m², about 37 × 67 m, L-shaped and only about 21–24 m wide in the middle. Its centre is the origin (0, 0) |
| `Site::Park` | The park lot (77 Plymouth Street, NYC Parks), flat, 7,583 m² |
| `Site::River` | The East River, flat, as far as the site goes |
| `Site::River views` | Seven points on the river, 1.6 m above the water (eye height on a boat) |
| `Site::Neighbours` | The 7 buildings whose middle is within 80 m of the plot's centre, at their measured roof heights (6 to 81 m; the tallest is the Clocktower at 1 Main Street) |
| `Site::Context` | 47 buildings further away, up to 260 m from the plot. Drawn for the picture; give them to a measure as context if you want them to cast shadows too |
| `Site::Bridge` | The Manhattan Bridge's deck, **approximate** (see below) |

Named views (in Rhino's Named Views panel, or `-_NamedView _Restore`): **Aerial**, **From the river**, **From the park**. `tools/grasshopper/snapshot.py` also takes a **Plan**, looking straight down on the plot and the park.

`plan.svg` is the same site on plan, drawn from the same data, for the client page to show before anyone has asked for anything.

## Things to know

- **North is +y**, true north, as on the Session 2 site. The streets here are not quite north-south: the lot is turned about 3° clockwise. `rotation = -3` lines a tower up with Plymouth Street.
- **The ground is flat** at height 0. In reality it slopes gently towards the river (a few metres).
- **What stands on the plot today has been removed**, so the tower has room. In reality the lots hold a 4-storey and a 7-storey loft building.
- **Buildings are simple blocks**: each footprint is raised to its measured roof height. Setbacks, roof structures and courtyards are not modelled.
- **Lots and buildings come from different surveys**, so their outlines disagree by a metre or so where they meet. Where a building's footprint overlapped the plot, it was trimmed at the lot line: 33 m² off the Clocktower, in the plot's north-west corner. The plot and the Clocktower now share a wall, as they do in reality.
- **The bridge is approximate.** It isn't a building, so it isn't in the building data. Its centreline is from OpenStreetMap; the deck is drawn 36.6 m wide (120 ft), from 32 to 42 m above the ground. Its towers and cables are not modelled.

## Sources

Retrieved on 1 December 2026 by `scripts/make_site_nyc.py` (in the course repository), which turned longitude and latitude into metres from the plot's centre (40.703564° N, 73.989828° W).

| What | Dataset | Publisher |
|---|---|---|
| Buildings and roof heights | Building Footprints (`5zhs-2jue`): `height_roof`, in feet, converted to metres | NYC Office of Technology and Innovation, via NYC Open Data |
| Plot and park lots | MapPLUTO (tax lots): lots 3000270020, 3000270040 (plot) and 3000160001 (park) | NYC Department of City Planning |
| River | NYC Planimetric Database: Hydrography (`pjs3-c3z5`) | NYC Office of Technology and Innovation, via NYC Open Data |
| Bridge centreline | Way 46179210 | © OpenStreetMap contributors, under the Open Database Licence |

NYC Open Data is free to use under the City of New York's Terms of Use: <https://www.nyc.gov/main/terms-of-use>. OpenStreetMap: <https://www.openstreetmap.org/copyright>.
