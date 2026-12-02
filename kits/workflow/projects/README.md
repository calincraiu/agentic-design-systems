# Projects: one folder per client request

Each request a client makes gets a folder here, `projects/<project>/`. The workflow skill (Claude) and the client page (`tools/client_page/`, from Part 3) never talk to each other directly. They only read and write these files. This page is the contract between them: if both keep to it, either one can be changed without breaking the other.

`<project>` is the date, the time, the client (their card, or who they said they are) and a few words: `20261208-1015-developer-river-tower`. Letters, numbers and dashes only.

## Who writes what

Each file has **one** writer. The other side only reads it.

| File | Written by | When |
|---|---|---|
| `request.json` | the page (or Claude with `tools/project.py new`, if the client's words came by email or chat) | When the client asks |
| `status.json` | Claude, with `tools/project.py status` and `tools/project.py gate` | At every step: what's happening, and whether the client must decide something |
| `brief.md` | Claude | After reading the request |
| `options.json` | Claude | After building and measuring the options |
| `images/<id>-<view>.png` | Claude, with `tools/grasshopper/snapshot.py` | After each option is built |
| `decisions/<gate>-<round>.json` | the page (or Claude with `tools/project.py decide`, only if the designer says the client decided by other means) | When the client answers a question |
| `report.md`, `pack.pdf` | Claude | At the end |

Two more files sit outside the project folders. The workflow's **`client.json`** (`.claude/skills/<workflow>/client.json`, written by `/workflow-builder`) holds what the page asks every client: the request form's questions, the limits a client may set, the cards' presets, and each gate's question and choices. **`projects/.studio.json`** is written by `tools/client_page/wait.py` while the studio is open (Part 3), so the page can tell the client whether anyone is there to do the work.

Claude never writes `status.json` or a decision by hand: `tools/project.py` writes them, so their shape is always the one below.

## The files

**`request.json`**: who asked, and what.
```json
{"client": "Dana Reyes, development director", "card": "developer", "workflow": "dumbo-workflow",
 "title": "River tower", "submitted": "2026-12-08T10:15:00", "by": "client",
 "answers": {"wish": "As many flats as the site will take...", "floors_in_mind": 40},
 "limits": {"profit_on_cost": 20, "beyond_plot": 0}}
```
`client` is who the client said they are, in their words: anyone, not only the cards. `card` is the card in `clients/` they started from, or `null`. `workflow` is the workflow that runs it (the skill's folder name). `answers` holds whatever the request form asked: its names are the `fields` in the workflow's `client.json`. `limits` holds only the limits the client set, by their names in `client.json`; the brief repeats them, and may suggest others for the client to approve.

**`status.json`**: where the work is, and the open question if there is one.
```json
{"stage": "brief", "message": "Waiting for your answer: Has the brief understood you?", "updated": "2026-12-08T10:21:00",
 "gate": {"id": "approve_brief", "round": 1, "question": "Has the brief understood you?",
          "choices": [{"id": "yes", "label": "Yes, go ahead"}, {"id": "no", "label": "No, change it"}],
          "comment": true}}
```
`stage` is one of `request`, `brief`, `options`, `report`, `done`. `message` is one line for the client, such as "Building option B (2 of 3)." `gate` is `null` when nobody is waiting for the client. `comment: true` means the client may add a sentence with their answer. `round` counts how often this gate has been asked: after a "no", the workflow revises and asks again, as round 2.

**`decisions/<gate>-<round>.json`**: the client's answer to one round of one gate, e.g. `decisions/approve_brief-1.json`. Once written, it is not changed: a second answer is a second round.
```json
{"gate": "approve_brief", "round": 1, "choice": "yes", "comment": "Keep it under 40 floors.", "by": "client",
 "time": "2026-12-08T10:30:00"}
```
A gate is open while `status.json` names it and its round has no decision file yet.

**`options.json`**: the options, with every number and where it came from.
```json
[{"id": "A", "label": "A: quiet slab", "idea": "One line: the strategy.",
  "inputs": {"floors": 24, "width": 20, "depth": 30, "rotation": -3, "plot": "layer:Site::Plot"},
  "run": "A-quiet-slab",
  "results": [
    {"name": "Floor area", "tool": "tower", "output": "gfa_m2", "value": 14400, "unit": "m²",
     "receipt": "runs/2026-12-08_102803_tower_A-quiet-slab.json"},
    {"name": "Park sun lost", "tool": "park_sun", "output": "sun_lost_percent", "value": 2.4, "unit": "%",
     "limit": "< 3", "pass": true, "receipt": "runs/2026-12-08_102911_park_sun_A-quiet-slab.json"}],
  "images": ["images/A-from-the-river.png", "images/A-plan.png"]}]
```
Every `value` is copied from the receipt it names, never worked out. The page names each picture's tab after the view in its file name (`A-from-the-river.png`: "From the river"). Results without a `limit` are shown but not judged. A Python tool's result (such as `appraisal.py`) names the command instead of a receipt: `"receipt": "uv run tools/appraisal.py --gfa 14400"`. The `choose_option` gate offers one choice per option, with its `id` and `label`.

**`brief.md`** and **`report.md`** are plain Markdown, written for the client: no jargon, no file names.

## `client.json`

Next to the workflow's `SKILL.md`. One workflow serves every client: the page shows the same form to anyone, from `fields` and `limits`, and `tools/project.py gate` copies a gate's question and choices from `gates` into `status.json`.
```json
{"title": "Plymouth Street: tower studies",
 "intro": "Tell us who you are and what you'd like on the plot. We'll write a short brief for you to check, then show you three options.",
 "site": {"caption": "An empty corner plot in DUMBO, Brooklyn, across the street from the park.",
          "facts": ["1,756 m², about 37 × 67 m", "Brooklyn Bridge Park to the north"]},
 "fields": [
   {"name": "wish", "question": "What would you like here? In your own words.", "type": "text"},
   {"name": "floors_in_mind", "question": "How many floors do you have in mind?", "type": "number", "min": 1, "max": 80, "step": 1, "unit": "floors"},
   {"name": "matters_most", "question": "What matters most to you?", "type": "choice", "choices": ["Floor area", "Sun on the park", "On the skyline"]}],
 "limits": [
   {"name": "profit_on_cost", "label": "Profit on cost", "rule": "at least", "unit": "%", "min": -100, "max": 100, "step": 1},
   {"name": "park_sun", "label": "Sun the park loses", "rule": "less than", "unit": "%", "min": 0, "max": 100, "step": 0.1}],
 "presets": [
   {"card": "developer", "who": "Dana Reyes, development director", "limits": {"profit_on_cost": 20},
    "why": {"profit_on_cost": "Below that, the bank won't lend"}}],
 "gates": [
   {"id": "approve_brief", "question": "Has the brief understood you?", "comment": true,
    "choices": [{"id": "yes", "label": "Yes, go ahead"}, {"id": "no", "label": "No, change it"}]},
   {"id": "choose_option", "question": "Which option should go forward?", "comment": true, "choices": "options"}]}
```
`site` is optional: the page shows its `caption` and `facts` beside the site's plan (`site/plan.svg`), before anyone has asked for anything. `limits` is the menu of limits a client may set: each `name` is a row of the workflow's **Measures** table, which says which tool and output measure it. `presets` are the cards in `clients/` (`developer`, `planner`, `community`): pressing one on the page fills in who they are, their words and their limits, with each limit's reason. `"choices": "options"` means one choice per option in `options.json`.
