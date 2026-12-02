<!-- layout: split | where: app -->
<p class="kicker">Part 1 · A real site</p>

# Open data, the same layer names

<div class="cols" markdown="1">
<div markdown="1">

The site comes from New York's open data, downloaded once by a script.

Its layers have the **same names** as Session 2's made-up site: `Site::Plot`, `Site::Park`, `Site::River views`, `Site::Neighbours`.

The measures find their geometry by those names, so they work here **unchanged**.

</div>
<div data-widget="file" data-path="kits/dumbo/site/SOURCES.md" data-render="markdown" data-title="site/SOURCES.md"></div>
</div>

<!-- notes -->
New York publishes its city data openly, free to use without an account. The site comes from four sources: **building footprints** with each building's measured roof height (in feet, turned into metres), **MapPLUTO**, the city's map of tax lots (the plot and the park are lots), the city's map of **water** for the river, and **OpenStreetMap** for the line of the Manhattan Bridge, which isn't a building and so isn't in the footprints. A script in the course repository downloaded them once, turned longitude and latitude into metres from the middle of the plot, and wrote `dumbo.3dm`. `site/SOURCES.md`, on the right, lists every layer and where it came from.

The important choice is the layer names. The measures find their geometry by name, so a site that keeps the names works with every measure without a change. Layer names are part of a tool's contract, like its `in:` and `out:` names.

Open data has its own blind sides. The ground is drawn flat, buildings are simple blocks at their roof height, and the bridge's height is a guess. `SOURCES.md` says each one, as a contract's "What it can't tell you" does.
