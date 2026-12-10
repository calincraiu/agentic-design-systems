<!-- layout: task | where: code-yours | time: 15 min | pairs -->
<p class="kicker">Part 3 · Both · your turn (optional)</p>

# Your turn: both

1. **Add** the `regs` step before your brief's limits.
2. **Add** the render step after the pictures, labelled as a render.
3. **Run** it once as a client, and read the brief's sources.
4. **No workflow?** Do the same with `tower.py` (notes).

> **You're done when** a brief cites a rule with its file and section, and a render sits next to the massing it came from.

<!-- notes -->
#### What you're building
The two steps from the demonstration, in your own folder from slide 4. Route A adds them to your Session 3 workflow, in Rhino. Route B runs them by hand with the Python tower and needs no Rhino.

#### Steps
**Route A: your workflow** (your Session 3 folder, Rhino open with `site/dumbo.3dm`)
1. **Ask**, in a new session: *"Add one step to my dumbo-workflow skill: before the brief's Limits table, use the regs skill to find every rule that limits a building on the plot, and add each as a limit with its quote and source."* Use your workflow's own name.
2. **Ask**: *"Add one more step: after the snapshots, render each option from the river with tools/render.py, save it in the project's images/, and put it in the report labelled as a render, next to its massing."*
3. **Run** the workflow once, as a client (on the client page, or by asking in the chat). Open `brief.md` and find each rule's file and section, then `report.md` and the renders.
    - If a limit has no file and section next to it: ask *"Where in regs/ does that number come from?"* A number without a source came from memory.
    - If the floor area limit is worked out from 1,756 m²: point Claude at `regs/SOURCES.md`, which says zoning counts the recorded 1,604 m².
    - If the Space is busy or your quota is used up: see "Run it yourself" (slide 19).

**Route B: no workflow, no Rhino** (any folder from slide 4)
1. **Ask**, in a new session: *"Look up in regs/ the maximum height and floor area on the DUMBO plot. Then design a tower with tools/tower/tower.py that meets them, on a 32x50 plot, with each limit cited in the brief."* Claude asks its three questions first; answer them.
2. **Render** one variant: *"Render the image of tower A with tools/render.py: a photograph at dusk, brick and glass facades. Keep the building's shape and height exactly."* Open the render in `runs/` next to the tower's `image.png`.

#### Background
Both towers live in `tools/tower/`. `tower.gh` stands on the real plot in `dumbo.3dm` and reports `height_m`, `gfa_m2` and `far`. Its `far` divides by the drawn outline, 1,756 m², so compare `gfa_m2` with the zoning limit of about 9,660 m² rather than `far` with 6.02. `tower.py` runs in a second and needs no Rhino, but its plot is a rectangle: 32 × 50 m is 1,600 m², close to the lot's recorded area, and nothing like its shape. `tower-designer`, the Python tower's skill, marks a limit from `regs/` as "regs", with its file and section.

`snapshot.py`, in the `gh` kit, saves a Rhino view as a PNG; that is the picture route A gives `render.py`. Route B gives it the tower tool's own drawing.

Neither tower checks setbacks or the historic district. Ask Claude what wasn't checked, and expect it to say so.
