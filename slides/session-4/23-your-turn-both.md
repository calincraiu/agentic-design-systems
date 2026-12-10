<!-- layout: task | where: code-yours | time: 15 min | pairs -->
<p class="kicker">Part 3 · Both · your turn (optional)</p>

# Your turn: both

1. **Ask** for a tower on the DUMBO plot, with every limit from `regs/`.
2. **Ask** for a render of the one Claude recommends.
3. **Read** the brief's sources, then the render beside its massing.
4. **No Rhino?** The same with `tower.py` (notes).

> **You're done when** a brief cites a rule with its file and section, and a render sits next to the massing it came from.

<!-- notes -->
#### What you're building
The demonstration's run, in your folder from slide 4, for a client of your own. Route A uses `tower-in-rhino` on the real plot, in Rhino. Route B uses the Python tower and needs no Rhino.

#### Steps
**Route A: in Rhino** (Rhino open with `site/dumbo.3dm`)
1. **Ask**, in a new session: *"Design a tower on the DUMBO plot for this client: '<their words>'. Take every limit from regs/, and render the one you'd recommend from the river, labelled as a render beside its massing."* Give the client's words yourself: a developer, a neighbour, a school, anyone.
2. **Answer** its three questions.
3. **Read** the brief in `briefs/`: each limit marked "regs" has a file and section. Then the report, with the render beside its massing.
    - If a limit has no file and section next to it: ask *"Where in regs/ does that number come from?"* A number without a source came from memory.
    - If the floor area limit is worked out from 1,756 m²: point Claude at `regs/SOURCES.md`, which says zoning counts the recorded 1,604 m².
    - If the Space is busy or your quota is used up: see "Run it yourself" (slide 19).

**Route B: no Rhino**
1. **Ask**, in a new session: *"Design a tower for this client with tools/tower/tower.py on a 32x50 plot: '<their words>'. Take every limit from regs/."* `tower-designer` asks its three questions first; answer them.
2. **Render** one variant: *"Render tower A's image with tools/render.py: a photograph at dusk, brick and glass facades. Keep the building's shape and height exactly."* Open the render in `runs/` next to the tower's `image.png`.

#### Background
Both towers live in `tools/tower/`. `tower.gh` stands on the real plot in `dumbo.3dm` and reports `height_m`, `gfa_m2` and `far`. Its `far` divides by the drawn outline, 1,756 m², so a limit from `regs/` is checked on `gfa_m2` (about 9,660 m²) rather than `far` (6.02). `tower.py` runs in a second and needs no Rhino, but its plot is a rectangle: 32 × 50 m is 1,600 m², close to the lot's recorded area, and nothing like its shape. Both skills mark a limit from `regs/` as "regs", with its file and section.

`snapshot.py`, in the `gh` kit, saves a Rhino view as a PNG: that is the picture route A gives `render.py`, with the river and the neighbours in it. Route B gives it the tower tool's own drawing, a tower alone on white, so the model invents the whole setting.

Neither tower checks setbacks or the historic district. Ask Claude what wasn't checked, and expect it to say so.
