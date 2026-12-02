---
name: client-page
description: Sets up the client page for one of the student's workflows - a small web page where their client sends a request, answers the workflow's questions (its gates) and sees the brief, the options and the report. Writes tools/client_page/page.json from the workflow skill, starts the page and says where to open it. Use when the student wants a page, app, website or front end for their client or workflow.
---

# Client page

The client never sees Claude, Rhino or a skill. They see a page. You connect the student's **workflow skill** to that page. The page is already built: `tools/client_page/serve.py` serves `tools/client_page/page.html`, and both only read and write the files described in `projects/README.md`. What changes from one workflow to the next is **`tools/client_page/page.json`**, and you write it.

## 1. Find the workflow

List the skills in `.claude/skills/` whose `SKILL.md` has a **Request** section (the ones `workflow-builder` made). If there's more than one, ask which, as a numbered list. If there's none, say the student needs a workflow first (`/workflow-builder`), and stop.

Read that skill, the client card it names (`clients/<card>.md`) and `projects/README.md`.

## 2. Write `tools/client_page/page.json`

```json
{
  "title": "<what the client would call this: e.g. 'Plymouth Street: tower options'>",
  "client": "<the card's short name: developer, planner or community>",
  "client_name": "<the person on the card>",
  "intro": "<one or two sentences to the client: what this page is for and what happens after they send a request>",
  "fields": [
    {"name": "wish", "question": "<the Request table's question>", "type": "text"},
    {"name": "<name>", "question": "<question>", "type": "number", "min": 1, "max": 80, "step": 1, "unit": "floors"},
    {"name": "<name>", "question": "<question>", "type": "choice", "choices": ["<a>", "<b>", "<c>"]}
  ]
}
```

- **One field per row of the workflow's Request table, with the same `name`**: that's how `request.json`'s answers reach the workflow.
- A number's `min`, `max` and `step` are the range in the Request table, which came from a tool's contract. The page won't accept anything outside it, the same way the runner refuses what a slider can't take.
- Write `intro` and the questions for the client: plain words, no file names, no "skill", "tool" or "Grasshopper".

Show the student the file in a few lines, and ask if anything should change.

## 3. Start the page

Run `uv run tools/client_page/serve.py --no-browser` **in the background** (it keeps running until stopped). Wait for its line `Client page: http://127.0.0.1:8790`, then tell the student to open that address in their browser. If the port is taken, run it again with `--port 8791`.

Then tell the student how the two sides meet, in four lines:

1. The client presses **New request** on the page and answers the questions.
2. The designer runs the workflow (`/<workflow name>` in a new session). It finds the request.
3. At each gate the workflow stops; the page asks the client the question.
4. When the client has answered, the designer tells the workflow to continue.

## Changing the page

If the student asks to change how the page looks or what it shows, edit `tools/client_page/page.html` (it's theirs), one change at a time, and say which part you changed. Keep to the files in `projects/README.md`: if a change needs something the workflow doesn't write yet (say, a chart of floor area against sun), add it to the page from `options.json`, which already holds every result. Don't change `serve.py` unless there is no other way, and say so first.

## Rules

- Never edit the workflow skill, a tool, a contract or a client card from here.
- The page only shows what's in the project folder; it never computes a design result. A chart or a table on the page uses the values in `options.json`, which came from receipts.
- The page runs on this computer only (`127.0.0.1`). Don't make it reachable from other computers.
- Plain language. You are talking to architects, not programmers.
