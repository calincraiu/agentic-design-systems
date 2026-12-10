# Setup checklists

## Students: before Session 1 (send a week ahead)

- [ ] Install the **Claude desktop app** and sign in with your course account.
- [ ] Unzip the course folder somewhere normal, such as `Documents/ads-course`. Avoid Downloads, and avoid OneDrive or iCloud folders if you can.
- [ ] In the app, go to the **Code** tab and choose that folder.
- [ ] Type `/setup-course` and let it run. Read each command before you approve it. Then type `/start-course`: the course app should open in your browser. If anything fails, bring the error message to the session.

Don't make your own folder yet: we do that together. Session 1 doesn't need Rhino.

## Students: before Session 2 (send a week ahead)

- [ ] **Rhino 8 or 9** opens and Grasshopper starts (type `Grasshopper` in Rhino).
- [ ] **RhinoAI's MCP server** is connected to the Claude desktop app's Code tab. It comes with Rhino 9; on Rhino 8 it has to be installed. To check, open Rhino and ask Claude in the Code tab "Use list_slots to find my Rhino, then tell me what's open in it.": the reply should show a Rhino tool call, not a guess.
- [ ] **Ladybug Tools** is installed (its own installer). **On Rhino 9** there's one more step, because the installer only sets up Rhino 6 to 8 (see below).
- [ ] Unzip the **new course folder** in place of the old one, open it in the Code tab and run `/setup-course`.
- [ ] Bring your **Session 3 folder** (the one with your DUMBO workflow): you add today's kits to it at the start. Its Rhino step checks Rhino, Grasshopper and Ladybug. Bring any error message to the session.

### Ladybug on Rhino 9

Symptom: Ladybug components show "Failed to import ladybug… No module named ladybug.location". The libraries are in `~/ladybug_tools`, but Rhino 9's IronPython doesn't look there. With Rhino closed, run Ladybug's own command and point it at Rhino 9's settings file:

- Windows (PowerShell):
  ```
  & "$HOME\ladybug_tools\python\python.exe" -m ladybug_rhino set-python-search --settings-file "$env:APPDATA\McNeel\Rhinoceros\9.0\Plug-ins\IronPython (814d908a-e25c-493d-97e9-ee3861957f49)\settings\settings-Scheme__Default.xml"
  ```
- Mac: not yet tested. On a Mac the installer copies the libraries into each Rhino version's `scripts` folder (6 to 8 only), so copying them into Rhino 9's is the likely fix.

Then start Rhino again. To undo it, delete that settings file.

## Students: before Session 3 (send a week ahead)

- [ ] Everything from Session 2 still works: Rhino 8 or 9, the Rhino MCP in the Code tab, Ladybug.
- [ ] Unzip the **new course folder** in place of the old one, open it in the Code tab and run `/setup-course`.
- [ ] Bring your **Session 3 folder** (the one with your DUMBO workflow): you add today's kits to it at the start. It checks the new tools too.
- [ ] Ask Claude, in the Code tab: "Do you have a pdf skill?" Note the answer. Nothing to install: the course works either way.
- [ ] Bring your own folder from Session 2 if you have it. If you don't (or it's incomplete), that's fine: a new empty folder works, and the first task brings every tool and skill you need.

## Students: before Session 4 (send a week ahead)

- [ ] Unzip the **new course folder** in place of the old one, open it in the Code tab and run `/setup-course`.
- [ ] Bring your **Session 3 folder** (the one with your DUMBO workflow): you add today's kits to it at the start.
- [ ] Rhino isn't needed: most of the session's problems are solved with Python tools. Bring it if you'd like to use it: with it you can add today's two steps to your own Session 3 workflow (without it, the Python tower does the same), and the build's take-away includes the Grasshopper runner.
- [ ] Optional, for pictures: make a free account on huggingface.co, then in a terminal run `uvx --from huggingface_hub hf auth login` once, and sign in when it opens your browser (or paste a "Read" token from Settings › Access Tokens). Without an account you still get a few renders a day.

## Instructor: make the student copy

Commit first: the zip contains only what's committed. Then:

```
uv run scripts/package.py
```

It writes `dist/ads-course.zip`. `.gitattributes` leaves out `instructor/`, `tests/`, `packaging/` and `scripts/`, and the files in `packaging/student/` replace `CLAUDE.md` and `.claude/settings.json` (no edits allowed in the course folder). Your `runs/` isn't committed, so it isn't included.

For later sessions, make a new zip. Students delete their old course folder and unzip the new one in its place. Their own folder isn't touched.

## Instructor: dry run before distributing

From the zip, on **Windows and a Mac**, in the desktop app's Code tab, ideally with no VS Code or Git installed:

- [ ] `/setup-course` installs uv and runs both tools. Does the app need a restart to find uv?
- [ ] `/start-course` opens the course app. Does it keep running while you carry on talking in the session?
- [ ] The double-click launchers: `Start course.cmd` on Windows (SmartScreen?), `Start course.command` on a Mac (right-click → Open the first time).
- [ ] In the course folder, ask Claude to "edit kits/dice/tools/dice.py". It should refuse and point you to your own folder, and the edit should be denied.
- [ ] Every slide's widgets load: add (calculator and the in-your-head poll), dice, the fairness poll, the `tries` tally (slide 21), tower explorer, skill anatomy, context stepper, take-away, gallery.
- [ ] The look, on the projector you'll use: the fonts load offline, the contrast is readable in light and dark (`D`), and nothing is cut off at the projector's resolution.
- [ ] Keys: `→`/`←` step through diagram parts, `N` opens notes, `G` shows all slides, `?` (or the **Keys** button, top right) lists them all. The tower explorer's preview moves as you drag a slider.
- [ ] **Empty-folder walkthrough:** new folder → Code tab → write `CLAUDE.md` → copy in the add + dice kits by hand (slide 9: download the zip, unzip, drag `tools` and `.claude` across). Is the hidden `.claude` folder copied? Do `/add-up` and `/tie-breaker` appear in a new session?
- [ ] In that folder: "Roll two dice until you get a double" (slide 21), and the commentator line in `CLAUDE.md` (slide 29) in a new session.
- [ ] Permission prompts in the student's folder: `uv run tools/...` shouldn't prompt. On Windows without Git, check the PowerShell rules too.
- [ ] Tower kit: `/tower-designer` with a one-line wish (it should ask, then stop and wait), a stance skill, then `runs/gallery.html` in their folder. Does clicking it in a reply open the Browser pane, with images?
- [ ] Tool-spec kit (Session 2, but it ships in the zip): `/tool-builder` on `tools/stair_check.md`. It should build the tool and pass all four test cases.
- [ ] The tower wish (slide 3): paste it into a few fresh chats. Note what comes back: numbers, a name, any stated assumptions. You'll compare it with `/tower-designer` on slide 36.
- [ ] In-your-head poll (slide 13): ask Chat the long sum on the slide in a few fresh chats, then "How exactly did you work that out?". Does it get it right, or run code? If it is always right, use longer numbers or a column of 25 room areas.
- [ ] Fairness poll (slide 14): ask Chat the crit-order question in about ten fresh chats. Does it lean? If it barely does, add names or use a list in a meaningful order (most famous first).
- [ ] Add tool (slide 16): ask Chat "what is 1,5 + 2?" and note what it says.
- [ ] Optional, for the dice tool's notes (slide 18): ask Chat for 20 rolls of a die a few times and count back-to-back repeats (a fair die averages about 3). Note whether it runs code.
- [ ] `/course-tutor quiz me on session 1` asks sensible questions.

### Session 2 (Rhino)

On **Windows and a Mac**, and on **Rhino 8 and Rhino 9** (the kits are built in Rhino 9; nothing has been run on Rhino 8 or a Mac yet):

- [ ] `/setup-course` in the course folder: the Rhino step prints `sum = 3`, and a `location` line for London from `park_sun`.
- [ ] The Rhino MCP in the **desktop app's Code tab** (not only in VS Code): how a student connects it on each OS, and that it uses the Rhino they opened. Restart Rhino, then in a new session run a Grasshopper tool: no second Rhino should appear. Also check `list_slots` finds a freshly opened Rhino before anything else has been run in it.
- [ ] `kits/sum/tools/sum/sum.gh`, `kits/site/tools/tower/tower.gh`, the four measures and `instructor/solutions/daylit/daylit.gh` open in Grasshopper on Rhino 8, with no missing components.
- [ ] `site/site.3dm` opens in Rhino 8, in metres.
- [ ] In an empty folder with the `gh` kit: `sum.gh` built by hand following slide 7, then run by Claude from a new session (slide 9): a receipt for 12.5 + 30, a refusal for 2000 + 1.
- [ ] Add the `site` and `measures` kits: every test case in each contract (`tower.md`, `park_sun.md`, `neighbours_sun.md`, `river_view.md`, `terraces.md`) gives its expected output. Ask Claude: "run each tool's test cases from its contract".
- [ ] `daylit.gh` built by hand following slide 13's recipe on **Rhino 8**, then its test cases (`instructor/solutions/daylit/daylit.md`) run by Claude. Especially the 12 × 12 m tower: 100%, with "Curve offset failed". The recipe's "Number parameter, Set Number 0" into Merge: does it work as written on Rhino 8 and on a Mac?
- [ ] `tower-check` filled with the `park_sun` and `daylit` rows: `/tower-check` on a tower run gives a table of value, limit and PASS/FAIL, with receipts.
- [ ] `/tower-in-rhino` with the wish: three variants, each checked by `tower-check`, revised at most once, a report with a "judged by eye" line, and `tower-check` never edited.
- [ ] Ladybug on a Mac with Rhino 9: does the installer gap exist there too, and what fixes it?

### Session 3 (a real site, workflows, the client page)

On **Windows and a Mac**, Rhino 8 and 9 (built and checked on Rhino 9 on Windows only):

- [ ] `/setup-course`: the appraisal line `Profit on cost: -14.3 %`, and the client page's server starting and stopping.
- [ ] `site/dumbo.3dm` opens with File › Open in Rhino 8, in metres, with three named views (Aerial, From the river, From the park).
- [ ] The updated `tools/tower/tower.gh` opens in Grasshopper on Rhino 8. Every test case in `tower.md` gives its expected output, old and new (corners, rotation, podium).
- [ ] The take-away prompt on slide 8 (`gh`, `measures`, `site`, `dumbo`) works in an **empty folder**, and in a Session 2 folder: there it moves an existing `tools/tower/` to `old/tools/tower/`, copies the new one, updates `terraces.md`, and leaves the student's `tower-check` alone.
- [ ] Restoring each of `dumbo.3dm`'s named views frames the site (the cameras are in the file, not only the names).
- [ ] On DUMBO: `park_sun`, `neighbours_sun` and `river_view` with `city = New York` give the numbers in `session-3.md` "What to expect".
- [ ] `tools/grasshopper/snapshot.py` saves a picture from each named view and "Plan", with `run=` a tower's label, on Windows **and on a Mac** (the Mac path falls back to `ViewCaptureToFile`, and doesn't crop "From the river": untested). Each picture shows only that tower, in the highlight colour, in Shaded, and afterwards the layers' visibility and colours are as they were.
- [ ] `/workflow-builder` once: the questions come one at a time, with choices; the skill it writes passes its own check (every gate stops, the Measures table matches `client.json`'s limits), and `client.json` is next to it with a preset for each of the three cards. Then one run in chat with `--card planner`, and one from the page as "Someone else".
- [ ] One full run of a generated workflow, from pasted words to a report; then one through the studio (`/client-page`), with a second browser window as the client, **without typing in the chat**: a request, a "no" to the brief (round 2 appears), a yes, an option.
- [ ] The studio in the **desktop app**, on Windows and a Mac: the server keeps running while the session loops on `wait.py`; the loop doesn't end its turn by itself over 30 minutes of waiting; "allow for this session" on `run_python` holds for the whole studio. Does the app's own browser pane open `127.0.0.1:8790`, or only the system browser?
- [ ] Two clients built in one folder (say the developer and the planner): requests from both are run by the right workflow, one after the other, and the page shows the second as queued.
- [ ] The `pdf` skill: available in the desktop Code tab on a course account? If so, a run with a PDF in the pack.

### Session 4 (what plugs in, your own system)

- [ ] `uv run tools/render.py` with a snapshot: signed in and not; the receipt has the Space, prompt and seed; a plain message when the Space is busy or the quota is used up. If `black-forest-labs/FLUX.1-Kontext-Dev` has changed its API (`/infer` with `input_image, prompt, seed, randomize_seed, guidance_scale, steps`), pick another image-editing Space and update `render.py`'s default and its contract.
- [ ] The `regs` kit in a copy of the reference DUMBO workflow folder: the brief's limits cite ZR 23-22 and 23-432; a narrow "what height?" answers 125 ft and lists what it didn't search. Re-read the extracts against zr.planning.nyc.gov, and check `regs/SOURCES.md`'s "not verified" line.
- [ ] Slide 4's take-away (`tower`, `gh`, `site`, `dumbo`, `regs`, `render`) in a **copy of a Session 3 folder** (only `regs/`, the `regs` skill, `render.py` and `tower.py` are added; an older `grasshopper` or `tower-designer` skill moves to `old/`) and in an **empty folder**. Then slide 23: route A (the workflow with both steps, in Rhino, `snapshot.py` "From the river" rendered) and route B (a `tower.py` tower whose brief cites ZR 23-432 and 23-22, its `image.png` rendered).
- [ ] Slide 8's search widget: the four preset questions give the results in `session-4.md` "What to expect", in the course app on a student's computer too.
- [ ] Slide 25's draw rolls two free cards, and the **Theme cards** page (`/p/themes`, linked from the index) shows all twelve cards.
- [ ] Slide 26's take-away (`gh`, `system`) in an **empty folder**: one card built from scratch with Claude, following the slide's steps, to a finished run in about an hour. Then `/system-card` on it.
- [ ] Open-Meteo, PVGIS and Overpass answer from the room's network (Overpass is often busy).

On your own machine, before releasing: `uv sync`, then `uv run pytest`. Rebuild the `.gh` files and the site after changing `scripts/make_gh.py`: in Rhino, through the MCP, `runpy.run_path(r"<repo>/scripts/make_gh.py")["main"]()`.
