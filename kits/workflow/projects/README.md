# Projects: one folder per client request

Each request a client makes gets a folder here, `projects/<project>/`. The workflow skill (Claude) and the client page (`tools/client_page/`, from Part 3) never talk to each other directly. They only read and write these files. This page is the contract between them: if both keep to it, either one can be changed without breaking the other.

`<project>` is the date, the time, the client and a few words: `20261208-1015-developer-river-tower`. Letters, numbers and dashes only.

## Who writes what

Each file has **one** writer. The other side only reads it.

| File | Written by | When |
|---|---|---|
| `request.json` | the page (or Claude, if the client's words came by email or chat) | When the client asks |
| `status.json` | Claude | At every step: what's happening, and whether the client must decide something |
| `brief.md` | Claude | After reading the request |
| `options.json` | Claude | After building and measuring the options |
| `images/<name>.png` | Claude, with `tools/grasshopper/snapshot.py` | Straight after each option is built |
| `decisions/<gate>.json` | the page (or Claude, only if the designer says the client decided by other means) | When the client answers a question |
| `report.md`, `pack.pdf` | Claude | At the end |

## The files

**`request.json`**: what the client asked.
```json
{"client": "developer", "title": "River tower", "submitted": "2026-12-08T10:15:00", "by": "client",
 "answers": {"wish": "As many flats as the site will take...", "floors_in_mind": 40}}
```
`answers` holds whatever the request form asked: its names come from the workflow skill's **Request** section.

**`status.json`**: where the work is, and the open question if there is one.
```json
{"stage": "brief", "message": "The brief is ready for you to check.", "updated": "2026-12-08T10:21:00",
 "gate": {"id": "approve_brief", "question": "Has the brief understood you?",
          "choices": [{"id": "yes", "label": "Yes, go ahead"}, {"id": "no", "label": "No, change it"}],
          "comment": true}}
```
`stage` is one of `request`, `brief`, `options`, `report`, `done`. `gate` is `null` when nobody is waiting for the client. `comment: true` means the client may add a sentence with their answer.

**`decisions/<gate>.json`**: the client's answer to one gate. One file per gate; once written, it is not changed.
```json
{"gate": "approve_brief", "choice": "yes", "comment": "Keep it under 40 floors.", "by": "client",
 "time": "2026-12-08T10:30:00"}
```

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
  "images": ["images/A-from-the-river.png"]}]
```
Every `value` is copied from the receipt it names, never worked out. Results without a `limit` are shown but not judged. A Python tool's result (such as `appraisal.py`) names the command instead of a receipt: `"receipt": "uv run tools/appraisal.py --gfa 14400"`.

**`brief.md`** and **`report.md`** are plain Markdown, written for the client: no jargon, no file names.
