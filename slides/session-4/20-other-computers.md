<!-- layout: split | where: app -->
<p class="kicker">Part 2 · Pictures out</p>

# Other computers your tools can call

| Service | Gives | Key? |
|---|---|---|
| Open-Meteo | past and forecast weather, any place | none |
| PVGIS | a solar panel's yield, for a place and tilt | none |
| OpenStreetMap (Overpass) | streets, buildings, trees | none, often busy |
| City open data | lots, buildings, zoning (NYC, London, …) | usually none |
| Hugging Face Spaces | image and other models | free account |

<!-- notes -->
A tool doesn't have to work everything out itself: it can ask a service on the internet and turn the answer into a number. These five are free, and all but the last need no account. Several of today's problems name one.

A tool that calls a service is still a tool, with a contract, and two things change in it. The contract names the service and its address, and what to do when it doesn't answer (a free service can be slow, busy or gone: Overpass often is). The output says where the numbers came from and when, so a receipt can be checked later. That's the same rule as Part 1's: a number travels with its source.
