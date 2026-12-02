<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · A real site</p>

# A new site, the same layer names

<div data-widget="figure" data-name="layers" data-start="1" data-ghost></div>

<details><summary>Where each layer came from: <code>site/SOURCES.md</code></summary>
<div data-widget="file" data-path="kits/dumbo/site/SOURCES.md" data-render="markdown" data-title="site/SOURCES.md"></div>
</details>

<!-- notes -->
New York publishes its city data openly, free to use without an account. The site comes from four sources: **building footprints** with each building's measured roof height (in feet, turned into metres), **MapPLUTO**, the city's map of tax lots (the plot and the park are lots), the city's map of **water** for the river, and **OpenStreetMap** for the line of the Manhattan Bridge, which isn't a building and so isn't in the footprints. A script in the course repository downloaded them once, turned longitude and latitude into metres from the middle of the plot, and wrote `dumbo.3dm`.

The important choice is the layer names. The measures find their geometry by name (`Site::Plot`, `Site::Park`, `Site::River views`, `Site::Neighbours`), so a site that keeps the names works with every measure without a change. Layer names are part of a tool's contract, like its `in:` and `out:` names.

Open data has its own blind sides. The ground is drawn flat, buildings are simple blocks at their roof height, and the bridge's height is a guess. `SOURCES.md` says each one, as a contract's "What it can't tell you" does.
