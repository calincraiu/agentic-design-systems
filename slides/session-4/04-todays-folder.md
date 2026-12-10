<!-- layout: task | where: code-yours | time: 5 min -->
<p class="kicker">Before Part 1 · set up</p>

# Today's folder

1. **Open** your Session 3 folder in the Code tab, or a new empty folder if you don't have it.
2. **Take** the six kits (below): the rules, the renderer, and both towers.
3. **Check** that `regs/` and `tools/render.py` are there.

<div data-widget="takeaway" data-kit="tower,gh,site,dumbo,regs,render" data-replace=".claude/skills/grasshopper/SKILL.md,.claude/skills/tower-designer/SKILL.md"></div>

> **You're done when** Claude has listed what it copied, with `regs/` and `tools/render.py` in the list.

<!-- notes -->
#### What you're building
The folder you use for Parts 1 to 3. The demonstrations add two steps to Session 3's DUMBO workflow, one that looks rules up in documents and one that renders a picture. With your own workflow in this folder, you can add the same steps to yours.

#### Steps
1. **Open** your Session 3 folder in the Code tab: the one with `.claude/skills/dumbo-workflow/` (or your own workflow's name) and `site/dumbo.3dm`. *Your workflow is there, so you can follow the demonstrations step for step.*
    - If you don't have it, or don't have Rhino today: make a new empty folder, e.g. `ads-session-4-demo`, and open that. You'll use the Python tower instead of a workflow ("Your turn: both", slide 23).
2. **Take** the `tower`, `gh`, `site`, `dumbo`, `regs` and `render` kits with the prompt on the slide. *Files you already have are skipped. If your copy of the `grasshopper` or `tower-designer` skill is older, it moves to `old/`: the new ones can save a Rhino view as a picture, and cite a limit from `regs/`.*
    - If there is no `.claude` folder in the list: Claude skipped the hidden folder. Ask it to copy the kits again, including `.claude`.
3. **Check** the list Claude gives back: `regs/` (five documents and `SOURCES.md`), `.claude/skills/regs/`, `tools/render.py` with its contract `tools/render.md`, and `tools/tower/tower.py` next to `tower.gh`.

#### Background
`regs` brings the `regs` skill and a small set of documents for the DUMBO plot: extracts of New York's Zoning Resolution and a page on the historic district. `render` brings `tools/render.py`, the only course tool that needs the internet. `gh`, `site` and `dumbo` bring the Grasshopper tower, the runner, `snapshot.py` (which saves a Rhino view as a PNG) and the site, so they change nothing in a Session 3 folder. `tower` brings the Python tower from Session 1, which needs no Rhino.
