<!-- layout: stage | where: app -->
<p class="kicker">Part 2 · A workflow for a client</p>

# Which tower is right?

<div data-widget="clients" data-floors="24" data-guess></div>

<!-- notes -->
Every tower here is 17 × 24 m, about the widest that fits the lot, lined up with Plymouth Street, with 3.5 m floors. Each was built with the tower tool on `dumbo.3dm`, measured with `park_sun` and `neighbours_sun` (New York's sun) and `terraces`, and priced with `appraisal.py` using the developer's own assumptions. The widget only looks the results up: every number on it is a tool's output, and there is nothing in between the rows it shows.

Moving the slider, a plain tower never pleases all three:

- **The developer** needs about 23 floors or more for 20 % profit on cost: 20 floors make 13.2 %, 24 floors 22.6 %.
- **The planner** allows up to 24 floors. Their neighbours'-sun limit (under 5 %) fails at 28 floors (5.23 %) before their park limit (under 3 %) does (2.83 %).
- **The neighbours** never say yes to a plain tower, at any height: it has no roof for a public garden, and their roof limit is at least 200 m².

So the developer and the planner agree only around 24 floors, and the neighbours not at all. The podium switch is a different idea, not a different height: a 2-floor podium filling the plot gives a 1,348 m² roof. 16 floors on it pass every limit on all three cards: 1.45 % of the park's sun, 2.77 % of the neighbours', 23.8 % profit on cost. Four floors more (20 on the podium) and the neighbours' park limit fails at 2.02 %.

The same tower can be a success for one client and a failure for another. That isn't a flaw in the tools: each client's limits encode their view, and the trade-off between them is a human decision. A workflow's job is to show each client where they stand, honestly, including when nothing passes.

Every row is in `app/static/data/dumbo-towers.json` in the course folder, if you want to read the numbers as a table.
