<!-- layout: task | where: code-yours | time: 5 min -->
<p class="kicker">Before Part 1 · set up</p>

# Today's folder

1. **Open** a new empty folder in the Code tab.
2. **Take** the six kits (below): the rules, the renderer, and both towers.
3. **Open** `site/dumbo.3dm` in Rhino, if you have it.

<div data-widget="takeaway" data-kit="tower,gh,site,dumbo,regs,render" data-replace=".claude/skills/grasshopper/SKILL.md,.claude/skills/tower-designer/SKILL.md,.claude/skills/tower-in-rhino/SKILL.md"></div>

> **You're done when** Claude has listed what it copied, with `regs/` and `tools/render.py` in the list.

<!-- notes -->
#### What you're building
The folder for Parts 1 to 3. It holds everything the demonstrations use: the DUMBO plot, both towers, a small set of zoning documents with a skill that quotes them, and a tool that renders a picture. Nothing from earlier sessions is needed.

#### Steps
1. **Make** a new empty folder, e.g. `ads-session-4-demo`, and open it in the Code tab. *Part 4 starts in another new folder: this one is only for Parts 1 to 3.*
2. **Take** the `tower`, `gh`, `site`, `dumbo`, `regs` and `render` kits with the prompt on the slide.
    - If there is no `.claude` folder in the list: Claude skipped the hidden folder. Ask it to copy the kits again, including `.claude`.
3. **Check** the list Claude gives back: `regs/` (five documents and `SOURCES.md`), `.claude/skills/regs/`, `.claude/skills/tower-in-rhino/`, `tools/render.py` with its contract `tools/render.md`, and `tools/tower/tower.py` next to `tower.gh`.
4. **Open** `site/dumbo.3dm` in Rhino with File › Open (not Import: importing into a millimetre file scales the site and loses its named views).
    - If you don't have Rhino today: skip this step. Part 1 needs no Rhino, and "Your turn: both" (slide 23) has a route with the Python tower.

#### Background
`regs` brings the `regs` skill and extracts of New York's Zoning Resolution and a page on the historic district, for the DUMBO plot. `render` brings `tools/render.py`, the only course tool that needs the internet. `gh` brings the Grasshopper runner and `snapshot.py`, which saves a Rhino view as a PNG. `site` brings the Grasshopper tower and `tower-in-rhino`, which designs towers in Rhino; when the folder has `regs/`, it takes its limits from there, and it renders a variant when you ask. `dumbo` brings the plot itself. `tower` brings the Python tower from Session 1 and `tower-designer`, which need no Rhino.

If you take the kits into a folder you used before, files you already have are skipped, except the `grasshopper`, `tower-designer` and `tower-in-rhino` skills: an older copy moves to `old/`, and the new one takes its place.
