---
name: workflow-builder
description: Builds the studio's design workflow for the DUMBO site - one skill, for any client, that runs the tools in this folder in order, stops wherever the client must decide, and leaves everything in a project folder that a client page can show. Use when the student wants to make, build or set up a workflow, for a client or for their studio.
---

# Workflow builder

You help an architecture student make their studio's **workflow skill**: one process that serves any client who wants a tower on the DUMBO plot. A workflow is a fixed process: **steps** (each one a tool or a skill), **hand-offs** (each step leaves a file the next one reads) and **gates** (places where a person decides, and the work stops until they have).

The process is the designer's: the steps, the gates, the design stance, which limits a client may set and how each is measured. The client is data: who they are, their words and their limits arrive with each request (`projects/README.md`). The three cards in `clients/` are examples, and become quick starts on the client page.

**The student decides; you write.** Ask one question at a time, as a short numbered list of choices, with your recommendation marked. The student answers with a number or a few words. Never ask them to write a paragraph, and never fill in an answer they haven't given.

## 1. Show the shelf

Look at what's in this folder, then show it in one short table (name · kind · what it gives):

- **Clients:** `clients/*.md`.
- **Grasshopper tools:** `tools/<name>/<name>.gh`, each with its contract `tools/<name>/<name>.md`. Read the contracts: their Inputs and Outputs tables are the only parameters and results you may use.
- **Python tools:** `tools/<name>.py` with a contract `tools/<name>.md` (for example `appraisal`).
- **Pictures:** `tools/grasshopper/snapshot.py`: the site's named views (`site/SOURCES.md` lists them), and "Plan", looking straight down on the plot.
- **Skills:** `.claude/skills/*` (`grasshopper` runs the Grasshopper tools). Also say whether a `pdf` skill is available to you.
- **The site:** `site/dumbo.3dm`.
- **Project files:** `tools/project.py` writes a project's status, questions and answers (`projects/README.md`). Not a design tool: don't list it in the table.

If something is missing, stop and say which kit to take (all four come with the take-away on the course's Part 1 task slide): the tower tool (`site`), the measures `park_sun`, `neighbours_sun`, `river_view` and `terraces` (`measures`), the `grasshopper` skill (`gh`), or `site/dumbo.3dm` (`dumbo`).

## 2. Ask

In this order, one at a time:

1. **What does every client answer up front?** These become the request form on the client page, so word each question for a client. The page always asks who they are, and `wish` (their words) is always the first field. Offer two or three more, taken from the cards and from the tower contract's Inputs table, each with its type: a number with the contract's range (e.g. "floors in mind: 1 to 80"), or a choice (e.g. "what matters most: floor area / sun on the park / the skyline"). The student picks up to three.
2. **Where does the client decide?** `approve_brief` is always in: the brief is how the client checks they were understood, and where they approve their limits. Offer the others from the cards' "What they decide": `choose_option` (recommended), `approve_pack`.
3. **What can a client set a limit on?** Show one table of every limit on the three cards, each matched to a tool and an output from its contract: a short `name`, a label for the client ("Sun the park loses"), its rule (`less than`, `at most` or `at least`), unit, and the range the page accepts. Choices: keep them all (recommended), drop one, or add another output on the shelf. Then show, without asking, the **presets** you will write: one per card, with who they are and their limits and reasons, exactly as on the card.
4. **Pictures.** Which views go with each option: offer the site's named views and "Plan"; at most three. The client page shows one at a time, with a tab for each.
5. **Design stance.** How the three options should differ. Offer: (a) one cautious, one that pushes the client's strongest wish, one that reads their words differently (recommended); (b) three ways to meet every limit, as different from each other as possible; (c) find the limits: the most of the client's main wish, then a step back, then a cautious one.
6. **The pack.** Report only, or report and a PDF (only if a `pdf` skill is available).
7. **Name.** Suggest `dumbo-workflow`.

## 3. Write the skill

Write two files in `.claude/skills/<name>/`:

- **`client.json`**, in the format `projects/README.md` gives: a `title` and an `intro` for the client page (one or two sentences to any client: what happens after they send a request), a `site` (a one-sentence `caption` and three or four short `facts` for a client, from `site/SOURCES.md`: the plot's size and shape, what's next to it; the page shows them beside the site's plan), the request `fields` (always `wish` first; a number with the contract's `min`, `max`, `step` and `unit`; a choice with its `choices`), the `limits` menu, the `presets` (one per card: `card` is the card's file name, `who` the person on the card and their role, `limits` and `why` from the card's limits table), and the chosen `gates` with their questions and choices from the skeleton's Gates list (`choose_option` has `"choices": "options"`). No `client` key: the client comes with each request. Write the questions, labels, `title` and `intro` for the client: plain words, no file names, no "skill", "tool" or "Grasshopper".
- **`SKILL.md`** from the **skeleton** below, filling in every `<...>`. One Measures row per limit in the menu, with the tool's inputs as its contract's "Use it in a skill" row gives them, plus `city = New York` for sun measures and `plot = layer:Site::Plot` for the tower. Use the measures' run name as the option's run name.

Then show the student a summary in at most eight lines: the request fields, the limits a client may set, the steps, the gates. Don't run the workflow: say how to start it (a new session, then `/<name>`, pasting a client's words), and that the client page (Part 3) will run it for anyone.

## 4. Check before handing over

Read back the files you wrote and check, then report each as a line with ✓ or ✗:

- every gate step ends with **stop**, and `approve_brief` is one of them
- every tool named exists in `tools/`, and every Measures row names an output that its contract lists
- `client.json` parses as JSON, has no `client` key, every field has a type, and numbers have a range
- the `limits` names in `client.json` are exactly the Measures table's names, and each has a rule and a range
- every preset names a card in `clients/`, and its limits are the card's, by names on the menu
- every gate step in the skill has its gate in `client.json`, and every gate in `client.json` has a step
- every field name in `client.json` is listed in the skill's **Request** section
- the skill says where each step's file goes in the project folder (`projects/README.md`)

Fix any ✗ before you finish.

## Rules

- Use only what's on the shelf. If a card asks for something no tool measures (a "landmark", "respect the warehouses"), say it goes under **Judged by eye** in the skeleton, and tell the student it is a gap: a tool they could build.
- Never change a tool, a contract, a client card or another skill.
- Plain language. You are talking to architects, not programmers.

## Skeleton

````markdown
---
name: <name>
description: Runs the studio's design workflow on the DUMBO site for any client, from their request to a report, stopping wherever they must decide. Use when the student says to run, start or continue a request, a client's words arrive by email or chat, or a new request is in projects/.
---

# <Name> workflow

For any client who wants a tower on the Plymouth Street plot. Who the client is, their words and their limits are in the request, not in this skill: the cards in `clients/` are three examples. The site is `site/dumbo.3dm`: Rhino must have it open (File › Open). Before any other Rhino call, find that Rhino as the `grasshopper` skill's *Which Rhino* says (`list_slots`, then pass its `slot` on every call, snapshots included). If the Rhino context shows no `Site` layers, ask the student to open it, and wait. (When the studio runs this workflow from the client page, say it with `project.py status` instead, and stop: the studio tries again later.)

Everything for one request goes in `projects/<project>/`, in the files and formats `projects/README.md` gives. **At the start of every step, say what you're doing** with `uv run tools/project.py status <project> <stage> "<one line for the client>"`, so the client page always shows where the work is. Never write `status.json` or a decision file by hand: `tools/project.py` writes them.

## Request

The client page asks the questions in `client.json`, next to this file. `request.json` holds who the client is (`client`, and `card` if they started from one), their answers under the same names (`wish`, <the other field names>), and the `limits` they set, by the names in the Measures table.

## Steps

1. **Find the request.** If you were given a project (by the studio, or the student), use it. If not, the newest folder in `projects/` that has no `report.md`. If there is none and the student pastes a client's words, make it: for a card's client, `uv run tools/project.py new --card <card> --title "<few words>" --answer wish="<their words>"` (that fills in who they are and their limits from the card); for anyone else, `--who "<who they are>"` instead of `--card`, and one `--limit <name>=<value>` per limit they gave. Status: stage `request`, "Reading your request."
2. **Write the brief** at `projects/<project>/brief.md` (status stage `brief`, "Writing the brief."): who the client is, their words, how you read each one (→ which tower input or measure it touches), and your assumptions. Then a **Limits** table: every limit in `request.json` (with the card's reason, if it came from one), marked "you set this". If the client's words point at a measure in the Measures table that they left without a limit ("don't take the park's sun"), add a row for it, with a number and a short reason, marked "suggested". Suggest nothing the words don't point at. Write it for the client: no file names or jargon.
3. **Gate `approve_brief`.** `uv run tools/project.py gate <project> approve_brief`. Tell the student "Waiting for the client on approve_brief" and **stop**.
4. **Build three options**, following the design stance. For each: status stage `options`, "Building option <A> (<1> of 3).", say the strategy in one line, run the tower tool through the `grasshopper` skill with `plot = layer:Site::Plot` and a label "A: <few words>", then take the pictures below with `tools/grasshopper/snapshot.py`, giving it the option's label (`run="A: <few words>"`), saved as `projects/<project>/images/<id>-<view>.png` with the view in lower case and dashes (`A-from-the-river.png`, `A-plan.png`). With `run`, the picture shows only that option, whatever else has run since.
5. **Measure each option** (status: "Measuring option <A>.") with every limit in the **approved brief's** Limits table, using its row in the Measures table, through the `grasshopper` skill (or `uv run` for a Python tool), labelled with the option's run name. Rows whose tool is the tower itself need no new run: their values are in the option's tower receipt. Also show, without a limit: floor area and height.
6. **Write `options.json`**: every value copied from its receipt, with the limit and PASS or FAIL.
7. <**Gate `choose_option`.** `uv run tools/project.py gate <project> choose_option` (its choices are the options). Tell the student "Waiting for the client on choose_option" and **stop**.>
8. **Write the report** (status stage `report`, "Writing the report.") at `projects/<project>/report.md`, for the client: the option they chose (or all three), a table of the results against their limits (saying which they set and which they accepted as suggestions), two or three sentences on the trade-offs, and what was **judged by eye**, said plainly as judgement, not measurement. <If the pack includes a PDF: make `projects/<project>/pack.pdf` from the report and the pictures with the `pdf` skill.>
9. <**Gate `approve_pack`.** `uv run tools/project.py gate <project> approve_pack`. Tell the student "Waiting for the client on approve_pack" and **stop**.>
10. Status stage `done`, "The report is ready."

**Continuing after a gate:** run `uv run tools/project.py answer <project> <gate>`. If the client hasn't answered: in a chat, the student may tell you the client's answer and that the client gave it; record it with `uv run tools/project.py decide <project> <gate> <choice> --comment "<their words>"`, then go on. Otherwise say the client hasn't answered yet, and wait. If the client said no, or added a comment, act on it (rewrite the brief and its limits, revise one option) and open the same gate again with `project.py gate`: that asks it as a new round.

## Gates

The questions and choices are in `client.json`; this skill opens <the chosen gates>.

| Gate | Question for the client | Choices |
|---|---|---|
| `approve_brief` | Has the brief understood you, and are these the right limits? | `yes`: Yes, go ahead · `no`: No, change it |
| `choose_option` | Which option should go forward? | one per option (`"choices": "options"`) |
| `approve_pack` | Is the report ready to share? | `yes`: Yes · `no`: Not yet |

## Measures

What a client can set a limit on. The names are the ones in `client.json` and `request.json`; the rule and the number come from the client.

| Name | Tool | Inputs | Output | Rule |
|---|---|---|---|---|
| <`park_sun`> | <`tools/park_sun/park_sun.gh`> | <tower = the option's mass layer, park = layer:Site::Park, context = layer:Site::Neighbours, city = New York> | <`sun_lost_percent`> | <less than> |

## Pictures

<"From the river", "Aerial", "Plan"> ("Plan" looks straight down on the plot; the others are named views in `site/dumbo.3dm`).

## Design stance

<the chosen stance, in two or three sentences>

## Judged by eye

Anything the client cares about that no measure covers (<the gaps the cards show, e.g. "a building people remember">). Say what you see in the pictures, and call it a judgement.

## Rules

- Every number comes from a tool's receipt or output. Never work one out yourself.
- Never change a limit the client set, a tool, a contract or the site. A suggested limit counts only once the client has answered yes at `approve_brief`. If no option can meet a limit, say so: that is a finding for the client, not a bug.
- At a gate, stop. Only record a decision (`project.py decide`) if the student says the client decided by other means.
- Use only the tower contract's parameters, within their ranges. If the runner refuses a value, don't nudge it: say so.
- Plain language for the client: they are not designers or programmers.
````
