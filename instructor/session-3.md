# Session 3: instructor notes

**Aim.** Students can build a **workflow** for someone else: a skill that runs tools and skills in a fixed order (steps), leaves a file for the next step (hand-offs), and stops where the client decides (gates). Then they can put a page in front of it, with a studio session behind it that runs the workflow whenever the client acts. By the end, their folder holds the Session 2 chain on a real site, their studio's workflow skill (`dumbo-workflow` and its `client.json`) made with `/workflow-builder`, one project run to a report for a card's client, and a client page that a partner has used, as a card's client or as someone new, without anyone typing in the chat.

**The thread.** Sessions 1 and 2: the student was the client. Today someone else is, and they never see Claude. The three parts answer three questions:

> Does my chain work on a real site? (Part 1) → Can I make it serve someone else? (Part 2) → Can they use it without me in the chat? (Part 3)

The lens throughout is **contracts**. Layer names let the measures move to a new site unchanged (Part 1). Tool contracts are what the workflow builder puts on the shelf (Part 2). `projects/README.md` is what lets the page and the workflow work together without ever talking (Part 3).

**The slide notes are for students.** Everything meant only for you is below.

## Before the session

- [ ] Students received the **before Session 3** list in `setup-checklist.md`. It's the Session 2 setup, plus checking for a `pdf` skill. Nothing from their Session 2 folder is needed: slide 8's take-away brings every tool and skill, so a student who missed Session 2 (or never filled in `tower-check`) can start from an empty folder.
- [ ] **New course zip** (`uv run scripts/package.py`): the `dumbo`, `workflow` and `client-page` kits and the updated tower are in it.
- [ ] **Your demo folder for Part 2.** Start from an empty folder. Take the `gh`, `measures`, `site` and `dumbo` kits (slide 8's take-away), the `tool-spec` kit (for `/tool-builder`), and from the `workflow` kit **only** `clients/`, `projects/README.md` and `tools/appraisal.md` (`tools/grasshopper/snapshot.py` comes with `gh`). Leave `appraisal.py` out: you build it live. Keep `instructor/solutions/dumbo-workflow/SKILL.md` to hand as the fallback.
- [ ] **Rehearse the demo once, end to end**, with a colleague as the developer. Note how long the three options take to build and measure. Then rehearse the Part 3 seat swap: copy `instructor/solutions/dumbo-workflow/` (its `SKILL.md` and `client.json`) to `.claude/skills/dumbo-workflow/` in your demo folder if you didn't build one live, run `/client-page`, and play the client from a second browser window: once from a card, once as "Someone else" with no limits (to see the brief suggest some). Answer "no" to the brief once, to see round 2.
- [ ] **Prepared runs, as a fallback.** Keep one finished project folder (`projects/<project>/` with brief, images, `options.json` and report) from the rehearsal. If Rhino or the room is slow, show that instead of waiting.
- [ ] **The `pdf` skill.** In the desktop Code tab, ask "Do you have a pdf skill?". If not, the workflows still work: the pack is the report alone. Note the answer for the room.
- [ ] **The `dumbo.3dm` file**: open it once in Rhino 8 and 9. Check that the named views (Aerial, From the river, From the park) are in the Named Views panel **and that restoring each one frames the site**. An earlier build wrote them without cameras; `make_gh.py` now checks this when it writes the file.

## Run-sheet (about 4 h)

| Time | Slides | Activity | Where |
|---|---|---|---|
| 0:00–0:15 | 1–4 | Title; where it ends (the client page); "Who's the client now?"; today's system | App |
| 0:15–0:30 | 5–7 | **Part 1** section; the DUMBO site, step by step; open data, the same layer names | App |
| 0:30–0:55 | 8 | Take `gh` + `measures` + `site` + `dumbo`; a tower with the new options; `park_sun` measures it with London's sun; measure again with New York's | Their folder + Rhino |
| 0:55–1:15 | 9–13 | Same tower, wrong sky; **Part 2** section; the three client cards; which tower is right (the widget); what makes a workflow | App |
| 1:15–1:55 | 14 | **Demo: you build the developer workflow live** | Your folder + Rhino |
| 1:55–2:00 | 15 | `/workflow-builder` asks, you decide | App |
| 2:00–2:35 | 16 | **Pairs: `/workflow-builder` for their studio, and one run for a card** | Their folder + Rhino |
| 2:35–2:50 | | Break (runs can keep going) | |
| 2:50–3:10 | 17–19 | **Part 3** section; the contract becomes the form; demo of the studio and the developer's page, and one live change | App + your folder |
| 3:10–3:40 | 20 | **Pairs: `/client-page` opens the studio, swap seats, one change** | Their folder + browser |
| 3:40–3:55 | 21 | Crit | App + their pages |
| 3:55–4:00 | 22–23 | The system, and the take-home; end | App |

**If you're behind:**
- Cut 19's demo: show your page in passing at the start of 20.
- Slide 12 can be two minutes: one guess, then "Show the verdicts", then the podium switch.
- In the demo, show the gap and open the contract, then copy `appraisal.py` from the `workflow` kit ("here's one I made earlier") instead of building it.
- Let pairs finish their Part 2 run during the break.

Keep 16 (their workflow) and 20 (the seat swap): they are the authorship and the payoff.

## Slide by slide

| # | Slide | Do / say | Watch for |
|---|---|---|---|
| 1 | Title | The picture is the real site from the East River, with the tower they build first. Leave it at that. | |
| 2 | Where it ends | The real page, at the last gate. "By four o'clock a client will choose a tower on a page like this, and nobody will type in a chat." Point at A's FAIL: the page shows a failing option too. Don't explain the parts yet. | |
| 3 | Who's the client? | Starts on Sessions 1–2. Ask: "In Sessions 1 and 2, who read the report?" (They did.) Press `→`: "Today the person who reads it can't open a skill. You wrote the process, and you're not in the conversation." | |
| 4 | Today | Press `→` three times: one part each. "Each part answers one question" (the thread above). Come back to this map at each section. | |
| 5 | Part 1 | The map, Part 1 lit. Read the lead line; move on. | |
| 6 | DUMBO | Press `→` four times: park, river, neighbours, bridge. Point at the L-shaped plot: "narrower than the square you had. Real lots aren't squares." | |
| 7 | Open data, same layer names | Press `→` twice. On step 3: "same layer names as Session 2's site, so the measures work unchanged. Layer names are part of a contract." Open `SOURCES.md` only if asked. | |
| 8 | A tower and a measure | Walk the room. When a few have run `park_sun`, ask the room: "Which city's sun did it use?" Let them find `location = London` in the receipt. | The take-away moved an old tower to `old/`: expected. A 30 × 30 m podium means `plot` was left out. `beyond_plot_m` of about 1 on a 20 m wide tower: it reaches into the Clocktower; the lot is narrow, 17 m fits, or ask for `fit = true`. Claude noticing New York before running: fine, have them run London too. Students with a filled-in `tower-check` from Session 2: its sun rows say London too; they change them themselves (the skill forbids Claude to). |
| 9 | Same tower, wrong sky | Starts on London. Ask who found `location = London` in their receipt. Press `→` for New York: 6.06 % against 3.37 %. "Nothing crashed. A default is part of the contract: read it." | Students who already ran New York first: fine, the slide is the reason. |
| 10 | Part 2 | The map, Part 2 lit. "Same site, same tools: who is it for?" | |
| 11 | Three clients | Press `→` three times, one client each, and read their quote. Then read across the rows: different decisions, different limits on the same numbers (park sun: 3 % for the planner, 2 % for the neighbours). Don't give the tower numbers: that is the next slide. | |
| 12 | Which tower? | The pictures and verdicts start hidden. Ask the room for each client's range of floors ("developer: from how many? planner: up to how many?"), write two or three guesses down, then press **Show the verdicts** and move the slider from 8 to 40. Let them find that no plain tower pleases all three. Then ask for a *different idea*, not a different height, and tick the podium: 16 floors on it passes every card. | The neighbours fail every plain tower on the roof limit (no roof garden): that's the point, not a bug. 20 floors on the podium fails the neighbours' park limit at 2.02 %: two decimals matter against a 2 % limit. |
| 13 | What makes it a workflow | Starts on the steps. Press `→` three times: hand-offs, gates, the summary. Stop on the gates: "Everything between two gates is the agent's. Choosing where the gates go is a design decision." | |
| 14 | **Demo**: the developer, on your shelf | In your demo folder (see Before the session), unscripted. Say out loud what you're doing at each of the five moves (press `→` as you reach each one; the slide stays up beside your folder). Ask Claude to show the shelf and map the developer card onto it *before* writing anything, and let it find that nothing measures money. Then `/tool-builder` on `tools/appraisal.md` (2–3 min, runs 5 test cases). Write the workflow with Claude, with gates `approve_brief` and `choose_option`. Say out loud that the developer's 20 % goes in as a preset, not into the skill: the skill lists what a client *can* set a limit on, so the same workflow will serve the planner or a stranger. Run it with a student typing the developer's words and answering at the gates. **Fix at least one thing live** (likely: which named view, what happens on "no"). | Claude computing money itself before the tool exists: point it out ("this is the gap"). The run taking long: talk through the brief while it builds; show your prepared project if needed. |
| 15 | `/workflow-builder` | Starts on a question with choices. Press `→` twice: your answer, then the two files it writes. "Everything I just did, in order, is now a skill. It asks you the decisions; you make them." Say "quick start" for the cards: the word students will see on the page. Ask everyone to check: "Do you have a pdf skill?" | |
| 16 | Build your workflow | One workflow per pair, for any client; pairs then try it on different cards: aim for all three in the room. Walk the room during the builder's questions: check they read the limit menu and the presets before keeping them. During the run, check the brief stopped at a gate. | The builder stops and names a kit: the pair skipped slide 8's take-away; take it now. Answering a gate in the chat without saying the client gave it: Claude may refuse to write a decision. Fine: the rule is working. A workflow that runs past a gate: have Claude fix that step, then rerun. Nothing passes (planner, neighbours): say it's a finding. The developer's run passes everything: ask what the developer *isn't* told. |
| 17 | Part 3 | The map, Part 3 lit. "The two sides never talk. They share a folder. And this time nobody relays: a studio runs the workflow." | |
| 18 | Contract → form | Starts on step 1. Press `→` twice. On step 1: "the page refuses 81 floors the same way the runner refuses it." | |
| 19 | **Demo**: the studio | `/client-page` in your demo folder: it names the workflow and the limits a client can set, checks Rhino, starts the page. First press `→` four times through the loop (30 seconds), then put the chat and the browser side by side. Send a request from the browser as the developer, **take your hands off the keyboard**, and let the room watch the studio pick it up (`wait.py`'s "Next: start ...") and the page follow it. Answer the brief gate in the browser. Then, in a second session, ask Claude for one visible change (a chart of floor area against park sun from `options.json`) and reload. | Allow `run_python` for the session at the first prompt, or every Rhino call waits for a click. Port taken: 8791. Point at **Someone else** on the form: one workflow, any client. |
| 20 | Swap seats | The partner moves to the browser; nobody touches the chat. Walk the room asking clients: "What can you decide here? What can't you?" Ask designers what they're doing (watching, clicking allow) and what they'd want to check before the client sees it. | "Studio closed" on the page: the studio session ended its turn or was stopped; run `/client-page` again, and it carries on from the files. The studio asking a question in the chat: it shouldn't; answer it, and note which workflow step made it ask. The page says "isn't open any more": the client pressed twice, or the workflow moved on. Reload. Encourage at least one client in the room to be **Someone else** (a hotel, a school): their brief's suggested limits are the interesting crit material. A client who sets no limits and writes vague words gets options with no PASS/FAIL: that is right, and a good question for the crit. |
| 21 | Crit | Two or three pairs, both questions. Press `→` once after the first answer (the gates) and once after the second (what the agent chose), then a third time for the three remedies. Push on the second: the stance, the strategies and the brief's reading of the client's words were all the agent's choices, inside the skill, and with the studio no designer saw them before the client. | |
| 22 | The system | The whole map, the same as slide 4, now built. The take-home is an unexpected request: it tests the workflow's questions and gates. | |
| 23 | End | | |

## What to expect

Measured with the kits in Rhino 9 on `dumbo.3dm`, with `city = New York` and `context = layer:Site::Neighbours`, with towers lined up with the street (`rotation = -3`), on `plot = layer:Site::Plot`:

**A 17 × 24 m tower** (about the widest that fits the lot):

| Floors | Height | Floor area | Profit on cost | Park sun lost | Neighbours' sun lost |
|---|---|---|---|---|---|
| 8 | 28 m | 3,264 m² | (loss) | 0 % | 0.7 % |
| 12 | 42 m | 4,896 m² | (loss) | 0.49 % | 1.36 % |
| 16 | 56 m | 6,528 m² | 1.5 % | 1.14 % | 2.1 % |
| 20 | 70 m | 8,160 m² | 13.2 % | 1.74 % | 2.94 % |
| 24 | 84 m | 9,792 m² | 22.6 % | 2.28 % | 4.14 % |
| 28 | 98 m | 11,424 m² | 30.3 % | 2.83 % | 5.23 % |
| 32 | 112 m | 13,056 m² | 36.7 % | 3.36 % | 5.67 % |
| 40 | 140 m | 16,320 m² | 46.9 % | 4.35 % | 5.79 % |

**What it means for each client:**
- **The developer** needs about 9,300 m² (about 23 floors) for 20 % profit on cost.
- **The planner** allows up to about 24 floors. Their neighbours' limit (5 %) binds before the park's (3 %).
- **The neighbours'** sun limits allow about 20 floors (park under 2 %, neighbours under 3 %), but their roof limit (at least 200 m²) fails every plain tower.

So the developer and planner overlap only around 24 floors, and a plain tower can't satisfy both the neighbours and the developer. A podium is the different idea: **16 floors on a 2-floor podium** (10,040 m², 63 m) loses 1.45 % of the park's sun and 2.77 % of the neighbours', has a 1,348 m² roof, and makes 23.8 % profit on cost. It passes every limit on all three cards. Slide 12's widget shows these rows, from `app/static/data/dumbo-towers.json`.

**Other shapes:**

| Tower | Floor area | Height | FAR | Park sun lost | Neighbours' sun lost | Largest terrace | Profit on cost |
|---|---|---|---|---|---|---|---|
| 30 floors on a 4-floor podium | 19,264 m² | 119 m | 10.97 | 3.7 % | 6.3 % | 1,348 m² | 53.9 % |
| 14 floors on a 6-floor podium | 16,248 m² | 70 m | 9.25 | 2.68 % | 3.84 % | 1,348 m² | 46.7 % |
| 20 floors on an 8-floor podium, `corners = 0.5`, 17 × 26 m | 22,579 m² | 98 m | 12.86 | 4.26 % | 6.52 % | 1,330 m² | 60.1 % |
| 55 floors, `twist = 60`, `taper = 0.85`, `corners = 0.6`, 17 × 22 m | 16,587 m² | 192.5 m | 9.45 | 4.39 % | 4.42 % | 1 m² | 47.6 % |

All of these are inside the plot (`beyond_plot_m = 0`) except the twisted one (0.95 m, into the Clocktower); with `fit = true` it stays inside.

**Other numbers worth knowing:**
- The default 20 × 20 m tower pokes 1.04 m beyond the plot, into the Clocktower (about 470 m³ of overlap). `fit = true` cuts it back: 141.5 m² off, `beyond_plot_m = 0`.
- The Clocktower's footprint used to overlap the plot by 33 m² (two surveys); `make_gh.py` now trims it at the lot line, so a podium meets it along a shared wall. The sun numbers here were measured after that change (December 2026).
- The 80-floor tower takes only 5.08 % of the park's sun. The New York sun is higher than London's, and the park (7,583 m²) is big.
- With London's sun (slide 8, first run; shown on slide 9), slide 8's tower (30 floors, 17 × 24 m, `corners = 0.5`, on a 4-floor podium) takes 6.06 % of the park's sun; with New York's, 3.37 %. The 24-floor tower takes 4.59 % of the park's sun instead of 2.28 %, and 4.01 % of the neighbours' instead of 4.14 %. The surprise isn't a crash: it's numbers about the wrong sky, which could fail (or pass) a limit for the wrong reason.

**Timings:**

| Run | Time |
|---|---|
| Tower | under a second |
| `park_sun`, `neighbours_sun` | about 6 s each |
| `river_view` | under a second |
| `terraces` | under a second |

A workflow run with three options and three measures each is about 12 tool runs, each asking for permission in Rhino: 10–15 minutes including Claude's writing.

## Likely problems

- **The named views are missing**, so `snapshot.py` says it used the Perspective view as it was. The site was imported, not opened: File › Open `site/dumbo.3dm`.
- **A picture shows the wrong tower, or sun maps and other options.** The workflow called `snapshot.py` without `run=`, so it photographed whatever was showing (the runner hides only older runs of the *same* tool, so the measures' sun maps and terraces stay on). The workflow's step 4 gives the option's label as `run=`: check the student's skill says so, or run `/workflow-builder` again.
- **The client page shows no site plan.** The folder has no `site/plan.svg`: the `dumbo` kit wasn't copied in, or is from before this change. Copy `site/plan.svg` from the course folder's `kits/dumbo/`.
- **`appraisal.py` prompts for permission.** It shouldn't: `uv run tools/*` is allowed in the kits' `settings.json`. If the student's folder has an older `settings.json` from Session 1, that's the difference; allow it.
- **`/client-page` finds no workflow, or the page says "The studio has no workflow yet".** The workflow has no `client.json` next to its `SKILL.md`: it was written by hand, or by the builder from before this change. Run `/workflow-builder` again.
- **The studio ignores a request.** Its `request.json` names a `workflow` that isn't in this folder (a project copied from another pair). Copy that pair's `.claude/skills/<name>/` too, or send the request again from the page.
- **The page doesn't ask after a gate.** The workflow wrote `status.json` by hand instead of with `tools/project.py gate`, or not at all. Ask Claude (in another session) to fix that step of the workflow to use `project.py`.
- **The studio does the same job twice.** The workflow step ended without moving `status.json` on, so `wait.py` offers the job again. Same fix: the step must end with `project.py gate` or `project.py status`.
- **The studio stops by itself** (the page says "Studio closed" though the session is open). Claude ended its turn instead of running `wait.py` again. Type "carry on with the studio" or run `/client-page` again. Nothing is lost.
- **A long studio session gets slow.** Each run adds to its context. Between pairs or after a few runs, stop it and run `/client-page` in a new session.
- **Two pages on one computer** (two pairs sharing a laptop): the second gets port 8791.
- **Mac: a snapshot fails to save.** `snapshot.py` falls back to Rhino's `ViewCaptureToFile` command. Untested on a Mac: check it in the dry run.
