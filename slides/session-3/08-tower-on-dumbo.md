<!-- layout: task | where: code-yours | time: 25 min -->
<p class="kicker">Part 1 · A real site · your turn</p>

# A tower and a measure, on the real site

1. **Take** the four kits (below). The tower tool is replaced with a newer one.
2. In Rhino, **File › Open** `site/dumbo.3dm`.
3. **New session:** ask for a 30-floor tower with rounded corners, lined up with the street, on a 4-floor podium.
4. **Ask** `park_sun` to measure it, with the inputs in the last row of its contract. **Open** the receipt: which city's sun did it use?
5. **Measure again** with New York's sun, and compare.

<div data-widget="takeaway" data-kit="gh,measures,site,dumbo" data-replace=".claude/skills/grasshopper/SKILL.md,tools/tower/tower.gh,tools/tower/tower.md,tools/terraces/terraces.md"></div>

> **You're done when** a tower with a podium stands on the DUMBO site and `park_sun` has measured it with New York's sun.

<!-- notes -->
#### What you're building
A tower on the real site, measured by one of the course's measures. Everything comes from the kits, so it works in your Session 2 folder or in a new empty one.

#### Steps
1. **Take** the `gh`, `measures`, `site` and `dumbo` kits with the prompt on the slide. *Files you already have are skipped. If you have an older tower tool, it moves to `old/tools/tower/`: the new one has five more inputs and gives the same results as before when they're left at 0 (and `fit` at false). An older `grasshopper` skill moves to `old/` too: the new one uses the Rhino you already have open.*
2. **Open** `site/dumbo.3dm` with File › Open. *Not Import: the file is in metres.*
3. **Start** a new session and ask in plain words, e.g. *"Put a 30-floor tower on the DUMBO plot: rounded corners, lined up with Plymouth Street, on a 4-floor podium."* Claude reads the contract and should give the tower `plot = layer:Site::Plot`, `corners`, `rotation` and `podium_floors`.
    - If the podium is a 30 × 30 m square: Claude left out `plot`. Ask it to use the site's plot.
    - If `beyond_plot_m` isn't 0: the tower reaches past the lot, on the west side into the building next door. Ask for a narrower one (17 m fits), or for `fit = true`.
4. **Ask** *"Measure how much of the park's sun that tower takes, with park_sun, using the inputs in the 'Use it in a skill' row of its contract."* Then open the `park_sun` receipt in `runs/` and find `location`.
    - If Claude says, before running it, that the site is in New York: it read the site file. Ask it to run London anyway, so you have both numbers.
5. **Ask** for the same measure with `city = New York`, and compare `sun_lost_percent` in the two receipts.

#### Background
The tower tool's new inputs are in its contract, `tools/tower/tower.md`: `corners` (0 sharp, 1 as round as possible), `rotation` (turns the whole tower; `-3` lines it up with Plymouth Street, which runs 3° off east–west), `podium_floors` (a base that fills the plot's outline, with the tower on top), and `fit` with `setback` (below). It also reports `far`, the **floor area ratio**: floor area divided by plot area, the usual measure of how much is built on a plot.

`park_sun`'s contract gives `London` as the default city, and its "Use it in a skill" row repeats it, because the measures were made for Session 2's site. Nothing broke: the first number is simply about the wrong sky, and the receipt's `location` line is the only place it shows. It matters: on 21 March the sun at noon is about 38° high in London and 49° in New York, so the same tower casts a much shorter shadow here. A 30-floor, 17 × 24 m tower with `corners = 0.5` on a 4-floor podium takes 6.06 % of the park's sun with London's sun, and 3.37 % with New York's. A default is part of a contract too: read it before you trust a number.

If you wrote a `tower-check` in Session 2 with sun measures in it, its rows say `city = London` as well. Change them to `New York` yourself; the skill forbids Claude to change it.

On this site the default 20 × 20 m tower already pokes 1 m past the plot: the lot is narrower than the made-up one in Session 2, and real lots are rarely squares. Its west side is a **party wall**, a wall shared with the building next door, the 81 m Clocktower, so on that side "past the plot" means inside someone else's building. The tower tool builds whatever it's given, but with `fit = true` it cuts each floor back to the plot, and `setback` (in metres) keeps it that far from the plot's edge. It reports the floor area it cut off as `clipped_m2`, so you can see what fitting cost: the default tower loses 141.5 m².
