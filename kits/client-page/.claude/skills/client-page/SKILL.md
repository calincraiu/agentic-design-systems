---
name: client-page
description: Opens the studio - starts the client page (a small web page where anyone can send a request as a client, answer the workflow's questions and see the brief, the options and the report) and then runs the student's workflow by itself whenever a client sends something, until the student stops it. Use when the student wants a page, app, website or front end for their clients or workflows, or says to open the studio. Also for changing how the client page looks.
---

# Client page: the studio

The client never sees Claude, Rhino or a skill. They see a page, and nobody types in the chat while they use it. This session becomes the **studio**: it starts the page, then waits, and whenever a client sends a request or answers a question, it runs the studio's workflow for that request up to its next question. Then it waits again.

The page is already built: `tools/client_page/serve.py` serves `tools/client_page/page.html`. Its request form comes from the workflow's `client.json` (made by `/workflow-builder`), so anyone can be the client: they say who they are, or start from one of the cards in `clients/`, and set their own limits. The page and the workflow only read and write the files in `projects/README.md`.

## 1. Check

- Find the workflow: `.claude/skills/*/client.json`. Tell the student its name and the limits a client can set. If there is none, say they need one first (`/workflow-builder`), and stop. If there are several, the page asks the client which one.
- Find Rhino as the `grasshopper` skill's *Which Rhino* says (`list_slots`, then `get_context`). It must have `site/dumbo.3dm` open (the `Site` layers). If not, ask the student to open it (File › Open), and wait: this is the one time you ask.

## 2. Start the page

Run `uv run tools/client_page/serve.py --no-browser` **in the background** (it runs as long as this session). Wait for its line `Client page: http://127.0.0.1:8790`. If the port is taken, run it again with `--port 8791`. Then tell the student, in four short lines:

1. The address, to open in the browser. Whoever plays the client uses only the page.
2. Keep this session open: it is the studio. Closing it closes the page.
3. When Claude asks to use Rhino or a tool, choose to allow it for this session, so the studio can carry on.
4. To stop the studio, press Esc (or Stop) in this session.

## 3. Run the studio

Repeat, without ending your turn:

1. Run `uv run tools/client_page/wait.py` (in the foreground; it returns within 2 minutes).
2. If it says "Nothing yet", run it again.
3. If it names a project, do exactly what it says: run the workflow it names (its `SKILL.md`) for **that project**, from the step it names, until the workflow's next gate or its end. Then go back to 1.

While you work:

- **Never ask the student or the client anything in the chat.** The client answers only through the workflow's gates, on the page. Nobody reads this chat while the studio runs.
- **If something stops you** (Rhino closed, the site not open, a tool failing twice), write it for the page with `uv run tools/project.py status <project> <stage> "Paused: <what's wrong, in plain words>."`, say it in one line here for the designer, and go back to 1. `wait.py` brings the project back after 2 minutes.
- **One project at a time**, in the order `wait.py` gives. Only the workflow the request names.
- Before going back to 1, the project's `status.json` must have moved on (a new gate or stage), or `wait.py` will give you the same job again.
- Keep your messages here to one line per step. A studio may run for an hour.

## Changing the page

If the student asks to change how the page looks or what it shows, do it in a **different session** from the studio (the studio is busy waiting). Edit `tools/client_page/page.html` (it's theirs), one change at a time, and say which part you changed; a reload of the page shows it. Keep to the files in `projects/README.md`: if a change needs something the workflow doesn't write yet (say, a chart of floor area against sun), add it to the page from `options.json`, which already holds every result. Don't change `serve.py` or `wait.py` unless there is no other way, and say so first.

## Rules

- Never edit a workflow skill, its `client.json`, a tool, a contract or a client card from here.
- The page only shows what's in the project folder; it never computes a design result. A chart or a table on the page uses the values in `options.json`, which came from receipts.
- The page runs on this computer only (`127.0.0.1`). Don't make it reachable from other computers.
- Plain language. You are talking to architects, not programmers.
