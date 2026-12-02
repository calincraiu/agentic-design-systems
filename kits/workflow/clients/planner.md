# Client: the planner

*A made-up client for the course. The person and their guidance are invented; the site is real. Real New York zoning for this block is different.*

**Sam Okafor**, a city planner. A developer has asked what could be built on the Plymouth Street lots. Before any application, Sam wants to test, independently, what the site can take without harming the park.

## In their words
> "Brooklyn Bridge Park is one of the most used open spaces in the borough. Whatever goes here must not take its sun, must sit within its own lot, and must respect the old warehouses around it. Show me what is possible within those rules: I'm not designing it, I'm setting the envelope."

## What they decide
- Whether the brief reads the guidance correctly, before anything is built.
- Which option becomes the reference envelope.
- Whether the report can be shared with the community board.

## What they want to see
- Three options that test the limits differently: one cautious, one that pushes height, one that pushes bulk.
- For each: the measures below with PASS or FAIL, height, floor area, floor area ratio, and pictures from the park and from the river.
- Plain statements of what wasn't measured.

## Their limits
The planner's draft guidance for this lot (invented for the course).

| What | Limit | Why |
|---|---|---|
| `sun_lost_percent` (`park_sun`, city New York, context `Site::Neighbours`) | less than 3 | The park's lawns are the reason people come |
| `sun_lost_percent` (`neighbours_sun`, city New York) | less than 5 | The lofts around it are homes |
| `beyond_plot_m` (tower tool) | 0 | Nothing over the street |
| `far` (tower tool) | at most 12 | The draft density for the block |
