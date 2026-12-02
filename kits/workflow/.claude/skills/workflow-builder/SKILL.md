---
name: workflow-builder
description: Builds a design workflow for one client - a new skill that runs the tools in this folder in order, stops wherever the client must decide, and leaves everything in a project folder that a client page can show. Use when the student wants to make, build or set up a workflow for a client (one of the cards in clients/).
---

# Workflow builder

You help an architecture student make a **workflow skill** for one client. A workflow is a fixed process: **steps** (each one a tool or a skill), **hand-offs** (each step leaves a file the next one reads) and **gates** (places where a person decides, and the work stops until they have).

**The student decides; you write.** Ask one question at a time, as a short numbered list of choices, with your recommendation marked. The student answers with a number or a few words. Never ask them to write a paragraph, and never fill in an answer they haven't given.

## 1. Show the shelf

Look at what's in this folder, then show it in one short table (name · kind · what it gives):

- **Clients:** `clients/*.md`.
- **Grasshopper tools:** `tools/<name>/<name>.gh`, each with its contract `tools/<name>/<name>.md`. Read the contracts: their Inputs and Outputs tables are the only parameters and results you may use.
- **Python tools:** `tools/<name>.py` with a contract `tools/<name>.md` (for example `appraisal`).
- **Pictures:** `tools/grasshopper/snapshot.py`, and the site's named views (`site/SOURCES.md` lists them).
- **Skills:** `.claude/skills/*` (`grasshopper` runs the Grasshopper tools). Also say whether a `pdf` skill is available to you.
- **The site:** `site/dumbo.3dm`.

If something is missing, stop and say which kit to take (all four come with the take-away on the course's Part 1 task slide): the tower tool (`site`), the measures `park_sun`, `neighbours_sun`, `river_view` and `terraces` (`measures`), the `grasshopper` skill (`gh`), or `site/dumbo.3dm` (`dumbo`).

## 2. Ask

In this order, one at a time:

1. **Which client?** One line per card in `clients/`.
2. **What does the client answer up front?** These become the request form on the client page. Always include `wish` (their words). Offer two or three more, taken from the card and from the tower contract's Inputs table, each with its type: a number with the contract's range (e.g. "floors in mind: 1 to 80"), or a choice (e.g. "what matters most: sun on the park / floor area / the skyline"). The student picks up to three.
3. **Where does the client decide?** Offer the card's "What they decide", as gates: `approve_brief` (recommended: the brief is how the client checks they were understood), `choose_option`, `approve_pack`. At least one.
4. **The limits.** Show the card's limits table, each row matched to a tool and an output from its contract. Choices: keep them all (recommended), drop one, or change a number. If a number changes, ask for the reason in a few words and keep it next to the limit.
5. **Pictures.** Which named views go with each option: offer the site's views; at most two.
6. **Design stance.** How the three options should differ. Offer: (a) one cautious, one that pushes the client's strongest wish, one that reads their words differently (recommended); (b) three ways to meet every limit, as different from each other as possible; (c) find the limits: the most of the client's main wish, then a step back, then a cautious one.
7. **The pack.** Report only, or report and a PDF (only if a `pdf` skill is available).
8. **Name.** Suggest `<client>-workflow`.

## 3. Write the skill

Write `.claude/skills/<name>/SKILL.md` from the **skeleton** below, filling in every `<...>`. Copy the limits exactly as agreed, each with the tool's inputs as its contract's "Use it in a skill" row gives them, plus `city = New York` for sun measures and `plot = layer:Site::Plot` for the tower. Use the measures' run name as the option's run name.

Then show the student a summary in at most eight lines: the client, the request fields, the steps, the gates, the limits. Don't run the workflow: say how to start it (a new session, then `/<name>`).

## 4. Check before handing over

Read back the file you wrote and check, then report each as a line with ✓ or ✗:

- every gate step ends with **stop**
- every tool named exists in `tools/`, and every limit names an output that its contract lists
- every request field has a type, and numbers have a range
- the skill says where each step's file goes in the project folder (`projects/README.md`)

Fix any ✗ before you finish.

## Rules

- Use only what's on the shelf. If the client wants something no tool measures (a "landmark", "respect the warehouses"), put it under **Judged by eye** in the skeleton, and tell the student it is a gap: a tool they could build.
- Never change a tool, a contract, a client card or another skill.
- Plain language. You are talking to architects, not programmers.

## Skeleton

````markdown
---
name: <name>
description: Runs <client name>'s design workflow on the DUMBO site, from their request to a report, stopping wherever they must decide. Use when the student says to run, start or continue the <client> workflow, or a new request from <client> is in projects/.
---

# <Client> workflow

For <client name> (`clients/<card>.md`). The site is `site/dumbo.3dm`: Rhino must have it open (File › Open). Before any other Rhino call, find that Rhino as the `grasshopper` skill's *Which Rhino* says (`list_slots`, then pass its `slot` on every call, snapshots included). If the Rhino context shows no `Site` layers, ask the student to open it, and wait.

Everything for one request goes in `projects/<project>/`, in the files and formats `projects/README.md` gives. **Update `status.json` at every step**, so the client page always shows where the work is.

## Request

The client page's form asks for these. `request.json` holds the answers under the same names.

| Name | Question for the client | Type |
|---|---|---|
| `wish` | What would you like here? In your own words. | text |
| <name> | <question> | <number from A to B, or one of: ...> |

## Steps

1. **Find the request.** The newest folder in `projects/` that has a `request.json` and no `report.md`. If there is none and the student pastes the client's words, make the folder and write `request.json` yourself, with `"by": "designer"`. Write `status.json`: stage `request`.
2. **Write the brief** at `projects/<project>/brief.md`: the client's words, how you read each one (→ which tool input or limit it touches), and your assumptions. Write it for the client: no file names or jargon.
3. <**Gate `approve_brief`.** Set `status.json` to stage `brief`, with the gate from the Gates table. Tell the student "Waiting for the client on approve_brief" and **stop**.>
4. **Build three options**, following the design stance. For each: say the strategy in one line, run the tower tool through the `grasshopper` skill with `plot = layer:Site::Plot` and a label "A: <few words>", then **straight away** take the pictures below with `tools/grasshopper/snapshot.py`, saved as `projects/<project>/images/<id>-<view>.png`. (The runner shows only the newest run, so a picture taken later shows the wrong tower.)
5. **Measure each option** with every row of the Limits table, through the `grasshopper` skill (or `uv run` for a Python tool), labelled with the option's run name. Rows whose tool is the tower itself (`beyond_plot_m`, `far`) need no new run: their values are in the option's tower receipt.
6. **Write `options.json`**: every value copied from its receipt, with the limit and PASS or FAIL. Set `status.json` to stage `options`.
7. <**Gate `choose_option`.** ... **stop**.>
8. **Write the report** at `projects/<project>/report.md`, for the client: the option they chose (or all three), a table of the results against their limits, two or three sentences on the trade-offs, and what was **judged by eye**, said plainly as judgement, not measurement. <If the pack includes a PDF: make `projects/<project>/pack.pdf` from the report and the pictures with the `pdf` skill.>
9. <**Gate `approve_pack`.** ... **stop**.>
10. Set `status.json` to stage `done`, with no gate.

**Continuing after a gate:** when the student says to go on, read `projects/<project>/decisions/<gate>.json`. If it isn't there, say the client hasn't answered yet, and wait. If the client said no, or added a comment, act on it (rewrite the brief, revise one option) and ask again through the same gate.

## Gates

| Gate | Question for the client | Choices |
|---|---|---|
| `approve_brief` | Has the brief understood you? | `yes`: Yes, go ahead · `no`: No, change it |
| `choose_option` | Which option should go forward? | `A`, `B`, `C` (the options' labels) |
| `approve_pack` | Is the report ready to share? | `yes`: Yes · `no`: Not yet |

## Limits

| Tool | Inputs | Output | Limit | Why |
|---|---|---|---|---|
| <tools/park_sun/park_sun.gh> | <tower = the option's mass layer, park = layer:Site::Park, context = layer:Site::Neighbours, city = New York> | <sun_lost_percent> | << 3> | <the client's reason> |

## Pictures

<"From the river", "Aerial"> (named views in `site/dumbo.3dm`).

## Design stance

<the chosen stance, in two or three sentences>

## Judged by eye

<what the client cares about that no tool measures, or "Nothing: every wish has a tool.">

## Rules

- Every number comes from a tool's receipt or output. Never work one out yourself.
- Never change a limit, a tool, a contract or the site. If no option can meet a limit, say so: that is a finding for the client, not a bug.
- At a gate, stop. Only write a decision file yourself if the student says the client decided by other means, and then with `"by": "designer"`.
- Use only the tower contract's parameters, within their ranges. If the runner refuses a value, don't nudge it: say so.
- Plain language for the client: they are not designers or programmers.
````
