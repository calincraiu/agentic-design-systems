# Client: the neighbours

*A made-up client for the course. The group and the person are invented; the site is real.*

**Ana Lindqvist**, for the Plymouth Street Neighbours, a residents' group in the lofts around the plot. They've heard a tower is coming. Rather than only object, they want to put forward what they could accept.

## In their words
> "We're not against a building, we're against losing the park's afternoon sun and our own light. If it's tall, give something back: a roof garden the public can use, looking over the river. Show us options we can take to the community board, and tell us honestly what each one costs us."

## What they decide
- Whether the brief has understood them, before anything is built.
- Which option they will support at the community board.

## What they want to see
- Three options, each with a picture from the park, at eye level.
- For each: how much sun the park and the neighbours lose, the size of the biggest terrace (a public roof garden), and height.
- A one-page summary in plain words: no jargon.

## Their limits
| What | Limit | Why |
|---|---|---|
| `sun_lost_percent` (`park_sun`, city New York, context `Site::Neighbours`) | less than 2 | The park's sun matters most |
| `sun_lost_percent` (`neighbours_sun`, city New York) | less than 3 | Their own windows |
| `largest_terrace_m2` (`terraces`) | at least 200 | A roof garden big enough for the public: a podium roof counts |
| `beyond_plot_m` (tower tool) | 0 | Nothing over the street |
