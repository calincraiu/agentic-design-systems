---
name: developer-workflow
description: Runs Dana Reyes's (the developer's) design workflow on the DUMBO site, from their request to a report, stopping wherever they must decide. Use when the student says to run, start or continue the developer workflow, or a new request from the developer is in projects/.
---

# Developer workflow

For Dana Reyes, the developer (`clients/developer.md`). The site is `site/dumbo.3dm`: Rhino must have it open (File › Open). Before any other Rhino call, find that Rhino as the `grasshopper` skill's *Which Rhino* says (`list_slots`, then pass its `slot` on every call, snapshots included). If the Rhino context shows no `Site` layers, ask the student to open it, and wait.

Everything for one request goes in `projects/<project>/`, in the files and formats `projects/README.md` gives. **Update `status.json` at every step**, so the client page always shows where the work is.

## Request

The client page's form asks for these. `request.json` holds the answers under the same names.

| Name | Question for the client | Type |
|---|---|---|
| `wish` | What would you like here? In your own words. | text |
| `floors_in_mind` | How many floors do you have in mind? | number from 1 to 80 (whole) |
| `matters_most` | What matters most to you? | one of: Most flats, River views, On the skyline |

## Steps

1. **Find the request.** The newest folder in `projects/` that has a `request.json` and no `report.md`. If there is none and the student pastes the client's words, make the folder and write `request.json` yourself, with `"by": "designer"`. Write `status.json`: stage `request`.
2. **Write the brief** at `projects/<project>/brief.md`: the client's words, how you read each one (→ which tool input or limit it touches), and your assumptions. Write it for the client: no file names or jargon.
3. **Gate `approve_brief`.** Set `status.json` to stage `brief`, with the gate from the Gates table. Tell the student "Waiting for the client on approve_brief" and **stop**.
4. **Build three options**, following the design stance. For each: say the strategy in one line, run the tower tool through the `grasshopper` skill with `plot = layer:Site::Plot` and a label "A: <few words>", then **straight away** take the pictures below with `tools/grasshopper/snapshot.py`, saved as `projects/<project>/images/<id>-<view>.png`. (The runner shows only the newest run, so a picture taken later shows the wrong tower.)
5. **Measure each option** with every row of the Limits table, through the `grasshopper` skill (or `uv run` for a Python tool), labelled with the option's run name. Rows whose tool is the tower itself (`beyond_plot_m`) need no new run: their values are in the option's tower receipt. Also show, without a limit: floor area, height and the number of flats.
6. **Write `options.json`**: every value copied from its receipt, with the limit and PASS or FAIL. Set `status.json` to stage `options`.
7. **Gate `choose_option`.** Set `status.json`'s gate to the Gates table's `choose_option`, with one choice per option. Tell the student "Waiting for the client on choose_option" and **stop**.
8. **Write the report** at `projects/<project>/report.md`, for the client: the option they chose, a table of its results against their limits, two or three sentences on the trade-offs against the other two, and what was **judged by eye**, said plainly as judgement, not measurement. Make `projects/<project>/pack.pdf` from the report and the pictures with the `pdf` skill, if it is available; if not, say so.
9. Set `status.json` to stage `done`, with no gate.

**Continuing after a gate:** when the student says to go on, read `projects/<project>/decisions/<gate>.json`. If it isn't there, say the client hasn't answered yet, and wait. If the client said no, or added a comment, act on it (rewrite the brief, revise one option) and ask again through the same gate.

## Gates

| Gate | Question for the client | Choices |
|---|---|---|
| `approve_brief` | Has the brief understood you? | `yes`: Yes, go ahead · `no`: No, change it |
| `choose_option` | Which option should go forward? | `A`, `B`, `C` (the options' labels) |

## Limits

| Tool | Inputs | Output | Limit | Why |
|---|---|---|---|---|
| `tools/appraisal.py` | `--gfa` = the option's `gfa_m2`; the other inputs as their defaults (the developer's numbers) | Profit on cost | at least 20 % | Below that, the bank won't lend |
| `tools/tower/tower.gh` | the option itself | `beyond_plot_m` | 0 | They own the plot, not the street |

## Pictures

"From the river", "Aerial" (named views in `site/dumbo.3dm`).

## Design stance

One cautious option, one that pushes the client's strongest wish (their `matters_most` answer), and one that reads their words in a different way. Three strategies, not three sizes of one idea.

## Judged by eye

"A building people remember: on the skyline from Manhattan." No tool measures memorability. Say what you see in the pictures from the river, and call it a judgement.

## Rules

- Every number comes from a tool's receipt or output. Never work one out yourself.
- Never change a limit, a tool, a contract or the site. If no option can meet a limit, say so: that is a finding for the client, not a bug.
- At a gate, stop. Only write a decision file yourself if the student says the client decided by other means, and then with `"by": "designer"`.
- Use only the tower contract's parameters, within their ranges. If the runner refuses a value, don't nudge it: say so.
- Plain language for the client: they are not designers or programmers.
