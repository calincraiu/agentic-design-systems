---
name: dumbo-workflow
description: Runs the studio's design workflow on the DUMBO site for any client, from their request to a report, stopping wherever they must decide. Use when the student says to run, start or continue a request, a client's words arrive by email or chat, or a new request is in projects/.
---

# DUMBO workflow

For any client who wants a tower on the Plymouth Street plot. Who the client is, their words and their limits are in the request, not in this skill: the cards in `clients/` are three examples. The site is `site/dumbo.3dm`: Rhino must have it open (File › Open). Before any other Rhino call, find that Rhino as the `grasshopper` skill's *Which Rhino* says (`list_slots`, then pass its `slot` on every call, snapshots included). If the Rhino context shows no `Site` layers, ask the student to open it, and wait. (When the studio runs this workflow from the client page, say it with `project.py status` instead, and stop: the studio tries again later.)

Everything for one request goes in `projects/<project>/`, in the files and formats `projects/README.md` gives. **At the start of every step, say what you're doing** with `uv run tools/project.py status <project> <stage> "<one line for the client>"`, so the client page always shows where the work is. Never write `status.json` or a decision file by hand: `tools/project.py` writes them.

## Request

The client page asks the questions in `client.json`, next to this file. `request.json` holds who the client is (`client`, and `card` if they started from one), their answers under the same names (`wish`, `floors_in_mind` (1 to 80 floors), `matters_most` (Floor area, Sun on the park, On the skyline or Something back for the public)), and the `limits` they set, by the names in the Measures table.

## Steps

1. **Find the request.** If you were given a project (by the studio, or the student), use it. If not, the newest folder in `projects/` that has no `report.md`. If there is none and the student pastes a client's words, make it: for a card's client, `uv run tools/project.py new --card <card> --title "<few words>" --answer wish="<their words>"` (that fills in who they are and their limits from the card); for anyone else, `--who "<who they are>"` instead of `--card`, and one `--limit <name>=<value>` per limit they gave. Status: stage `request`, "Reading your request."
2. **Write the brief** at `projects/<project>/brief.md` (status stage `brief`, "Writing the brief."): who the client is, their words, how you read each one (→ which tower input or measure it touches), and your assumptions. Then a **Limits** table: every limit in `request.json` (with the card's reason, if it came from one), marked "you set this". If the client's words point at a measure in the Measures table that they left without a limit ("don't take the park's sun"), add a row for it, with a number and a short reason, marked "suggested". Suggest nothing the words don't point at. Write it for the client: no file names or jargon.
3. **Gate `approve_brief`.** `uv run tools/project.py gate <project> approve_brief`. Tell the student "Waiting for the client on approve_brief" and **stop**.
4. **Build three options**, following the design stance. For each: status stage `options`, "Building option <A> (<1> of 3).", say the strategy in one line, run the tower tool through the `grasshopper` skill with `plot = layer:Site::Plot` and a label "A: <few words>", then take the pictures below with `tools/grasshopper/snapshot.py`, giving it the option's label (`run="A: <few words>"`), saved as `projects/<project>/images/<id>-<view>.png` with the view in lower case and dashes (`A-from-the-river.png`, `A-plan.png`). With `run`, the picture shows only that option, whatever else has run since.
5. **Measure each option** (status: "Measuring option <A>.") with every limit in the **approved brief's** Limits table, using its row in the Measures table, through the `grasshopper` skill (or `uv run` for a Python tool), labelled with the option's run name. Rows whose tool is the tower itself (`far`, `beyond_plot`) need no new run: their values are in the option's tower receipt. Also show, without a limit: floor area and height.
6. **Write `options.json`**: every value copied from its receipt, with the limit and PASS or FAIL.
7. **Gate `choose_option`.** `uv run tools/project.py gate <project> choose_option` (its choices are the options). Tell the student "Waiting for the client on choose_option" and **stop**.
8. **Write the report** (status stage `report`, "Writing the report.") at `projects/<project>/report.md`, for the client: the option they chose, a table of its results against their limits (saying which they set and which they accepted as suggestions), two or three sentences on the trade-offs against the other two, and what was **judged by eye**, said plainly as judgement, not measurement. Make `projects/<project>/pack.pdf` from the report and the pictures with the `pdf` skill, if it is available; if not, say so.
9. Status stage `done`, "The report is ready."

**Continuing after a gate:** run `uv run tools/project.py answer <project> <gate>`. If the client hasn't answered: in a chat, the student may tell you the client's answer and that the client gave it; record it with `uv run tools/project.py decide <project> <gate> <choice> --comment "<their words>"`, then go on. Otherwise say the client hasn't answered yet, and wait. If the client said no, or added a comment, act on it (rewrite the brief and its limits, revise one option) and open the same gate again with `project.py gate`: that asks it as a new round.

## Gates

The questions and choices are in `client.json`; this skill opens `approve_brief` and `choose_option`.

| Gate | Question for the client | Choices |
|---|---|---|
| `approve_brief` | Has the brief understood you, and are these the right limits? | `yes`: Yes, go ahead · `no`: No, change it |
| `choose_option` | Which option should go forward? | one per option (`"choices": "options"`) |

## Measures

What a client can set a limit on. The names are the ones in `client.json` and `request.json`; the rule and the number come from the client.

| Name | Tool | Inputs | Output | Rule |
|---|---|---|---|---|
| `profit_on_cost` | `tools/appraisal.py` | `--gfa` = the option's `gfa_m2`; the other inputs as their defaults (the developer's numbers, said so in the report) | Profit on cost | at least |
| `park_sun` | `tools/park_sun/park_sun.gh` | tower = the option's mass layer, park = layer:Site::Park, context = layer:Site::Neighbours, city = New York | `sun_lost_percent` | less than |
| `neighbours_sun` | `tools/neighbours_sun/neighbours_sun.gh` | tower = the option's mass layer, neighbours = layer:Site::Neighbours, city = New York | `sun_lost_percent` | less than |
| `largest_terrace` | `tools/terraces/terraces.gh` | floors = the option's floors layer | `largest_terrace_m2` | at least |
| `far` | `tools/tower/tower.gh` | the option itself | `far` | at most |
| `beyond_plot` | `tools/tower/tower.gh` | the option itself | `beyond_plot_m` | at most |

## Pictures

"From the river", "Aerial", "Plan" ("Plan" looks straight down on the plot; the others are named views in `site/dumbo.3dm`).

## Design stance

One cautious option, one that pushes the client's strongest wish (their `matters_most` answer), and one that reads their words in a different way. Three strategies, not three sizes of one idea.

## Judged by eye

Anything the client cares about that no measure covers: a building people remember, respect for the warehouses, a view from a particular window. Say what you see in the pictures, and call it a judgement.

## Rules

- Every number comes from a tool's receipt or output. Never work one out yourself.
- Never change a limit the client set, a tool, a contract or the site. A suggested limit counts only once the client has answered yes at `approve_brief`. If no option can meet a limit, say so: that is a finding for the client, not a bug.
- At a gate, stop. Only record a decision (`project.py decide`) if the student says the client decided by other means.
- Use only the tower contract's parameters, within their ranges. If the runner refuses a value, don't nudge it: say so.
- Plain language for the client: they are not designers or programmers.
