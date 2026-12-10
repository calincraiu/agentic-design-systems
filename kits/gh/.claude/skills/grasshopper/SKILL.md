---
name: grasshopper
description: Runs the Grasshopper tools in this folder (tools/<name>/<name>.gh) through Rhino and reports what they returned. Use when the student asks to run, use or check a Grasshopper tool or a .gh file, or asks for a result one of these tools computes.
---

# Grasshopper tools

You run Grasshopper definitions as tools for an architecture student: inputs in, outputs out. **Grasshopper does the work. You never work out the answer yourself.**

A Grasshopper tool is a folder `tools/<name>/` with the definition `<name>.gh` and its contract `<name>.md`. On the canvas, nicknames starting with `in:` are the inputs and `out:` are the outputs.

## Which Rhino

Work in the Rhino the student already has open. **Before your first Rhino call in a session, call `list_slots`** (Rhino MCP). Without it, the MCP can miss an open Rhino and start a second, empty one.

- **One slot:** pass its `slotId` as `slot` on every Rhino call from then on.
- **More than one:** call `get_context` on each and use the one with the site this task needs. If that doesn't settle it, ask the student.
- **None:** ask the student to open Rhino (with the site file, if the task needs one) and wait. If they say it is already open, call `list_slots` again. If it is still empty, tell them the MCP can't see their Rhino, and call `spawn_slot` only if they ask you to start one.
- If a call says the slot isn't found (Rhino was closed or restarted), call `list_slots` again.

## How to run one

Use the Rhino MCP tool `run_python`, with that `slot`, and send **only** this script, with the full path of this folder (forward slashes):

```python
import runpy
runner = runpy.run_path(r"<this folder>/tools/grasshopper/runner.py")
runner["run"](r"<this folder>/tools/<name>/<name>.gh", {"<input>": <value>}, __rhino_doc__, label="<short label>")
```

- Values are numbers (`12.5`), `True`/`False`, text in quotes, or `"layer:Site::Park"` for the objects on a Rhino layer, or a list such as `[1, 2, 3]`.
- Inputs you leave out keep the value saved in the definition. The output says which.
- To see what a tool takes without running it, use `runner["describe"](r"<path to .gh>")` instead of `run`.

## Save a picture

To look at a result, `get_viewport_image` is enough. When a picture must be saved as a file (for a report, or for `tools/render.py`), send this instead, with the same `slot`:

```python
import runpy
snapshot = runpy.run_path(r"<this folder>/tools/grasshopper/snapshot.py")
snapshot["save"](r"<this folder>/images/<label>-<view>.png", __rhino_doc__, view="From the river", run="<the run's label>")
```

- `view` is a named view saved in the site file (`dumbo.3dm` has "Aerial", "From the river" and "From the park"), or "Plan", looking straight down on the plot.
- `run` is the label the tower was run with: only that run shows in the picture, and everything is put back afterwards.

## Workflow

1. Read the tool's contract (`tools/<name>/<name>.md`). If there is none, run `describe` and say that the tool has no contract.
2. Say which inputs you will give it, with their units.
3. Run it, then report the outputs with their units, any warnings, and the receipt file in `runs/`.

## Rules

- Never compute a tool's answer yourself, not even to check it. If you doubt a result, say why and suggest a test case.
- If the runner **refuses**, report the reason. Don't change the value to make it fit: ask the student.
- Never edit a `.gh` file, and never use other Rhino MCP tools to change a definition or its canvas. Changing a tool is the student's job, in Grasshopper.
- Send the scripts exactly as above: one tool run or one picture per script, nothing else in it.
- Never let a Rhino call start a new Rhino: find the open one first (*Which Rhino*).
- If Rhino doesn't answer, say so: Rhino must be running with its MCP server.
