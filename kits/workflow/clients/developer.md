# Client: the developer

*A made-up client for the course. The firm and the person are invented; the site is real.*

**Dana Reyes**, development director at a small Brooklyn developer. They bought the two lots on Plymouth Street and Washington Street for $45 million, and they need a tower that pays for them.

## In their words
> "We want as many flats as the site will take, with river views from the upper floors, and a building people remember: on the skyline from Manhattan, not another brick box. But it has to make money, and we need to know early if a scheme doesn't."

## What they decide
- Whether the brief has understood them, before anything is built.
- Which option goes forward.

## What they want to see
- Three options, each with a picture from the river.
- For each: floor area, number of flats, height, and the money (from `tools/appraisal.py`).
- A short report they can forward to their investors.

## Their numbers
These are the developer's own assumptions. `tools/appraisal.py` uses them as its defaults.

| Assumption | Value |
|---|---|
| Land (already paid) | $45,000,000 |
| Building cost | $6,500 per m² of floor area |
| Sale price | $17,000 per m² sellable |
| Sellable share of floor area (efficiency) | 0.8 |
| Average flat | 80 m² |

## Their limits
| What | Limit | Why |
|---|---|---|
| Profit on cost (`appraisal.py`) | at least 20 % | Below that, the bank won't lend |
| `beyond_plot_m` (tower tool) | 0 | They own the plot, not the street |
