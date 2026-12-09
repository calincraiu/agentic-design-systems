# Session 4: instructor notes

**Aim.** Students see two things that plug into a workflow, one at a time and then together: documents it must quote (retrieval, RAG) and pictures a model makes (image generation), and why the two pull in opposite directions. Then, in pairs, they climb the whole ladder again from scratch, on a problem drawn from a hat: context, tools from contracts, a measure with a limit and a reason, a workflow with gates, a run by another pair, and a system card. **Formative, not marked.**

**The thread.** Session 3's crit asked what the agent decides between the gates, unseen. Parts 1 to 3 answer with one claim: *retrieval makes the agent easier to check; generation makes the output harder to check.* Part 4 asks the course's first question, "how would you know?", of something they built themselves.

**The slide notes are for students.** Everything meant only for you is below.

## Before the session

- [ ] Students received the **before Session 4** list in `setup-checklist.md`. No Rhino needed; a Hugging Face account is optional.
- [ ] **New course zip** (`uv run scripts/package.py`): the `regs`, `render` and `system` kits, and the Theme cards page.
- [ ] **Your demo folder for Parts 1 to 3**: a copy of your Session 3 demo folder (or `instructor/solutions/dumbo-workflow/` with the kits from Session 3's slide 8 and the `workflow` kit), with `dumbo.3dm` open in Rhino. Add the `regs` kit and the `render` kit. Don't change the workflow yet: you add one step in Part 1, one in Part 2, and run both in Part 3.
- [ ] **Sign in to Hugging Face** on the demo machine (`uvx hf auth login`) and render one picture the day before, to check the Space still answers and how long it takes (36 s on 6 December 2026, signed out). If it has changed, see the setup checklist.
- [ ] **Rehearse the regs demo** once: the narrow question and the miss (below) depend on how you ask.
- [ ] **Build one card from scratch yourself**, in an empty folder with only the `gh` and `system` kits, following slide 21's steps, to know how long it takes (aim: a run within an hour) and where pairs will stall.
- [ ] **Fallbacks:** `app/static/img/dumbo-river-render.png` is a real render (prompt on slide 13's notes, seed 7) if the Space is down. Keep your from-scratch folder to show a stuck pair what a contract and a gate look like.

## Run-sheet (about 4 h)

| Time | Slides | Activity | Where |
|---|---|---|---|
| 0:00–0:10 | 1–3 | Title (the render: ask what's wrong with it); the ladder, all built; today's four parts | App |
| 0:10–0:50 | 4–11 | **Part 1: knowledge in.** Memory or open book; the shelf and the desk; **the room searches** (widget); find, read, cite; **demo**: the brief with zoning; the miss; by meaning, not words | App + your folder |
| 0:50–1:15 | 12–15 | **Part 2: pictures out.** The render; **demo**: render the options, then ask where the render belongs; other computers | App + your folder |
| 1:15–1:25 | 16–17 | **Part 3: both.** **Demo**: one run with both steps; easier to check, harder to check | Your folder |
| 1:25–1:35 | | Break | |
| 1:35–1:40 | 18–20 | **Part 4** section; the hat; **the draw**: you roll once per pair on the projector | App |
| 1:40–3:10 | 21 | **Pairs build from scratch** (check-in at about 2:25) | Their folder |
| 3:10–3:30 | 22 | **Swap**: another pair is the client | Their neighbours' folder |
| 3:30–3:45 | 23 | **System card** | Their folder |
| 3:45–4:00 | 24–25 | Crit; end | App |

**If you're behind:**
- Slide 11 in one sentence: "real search matches by meaning; that's where local models fit."
- Show the render on slide 13 instead of rendering live on 14.
- Part 3: describe the two steps on the figure instead of running them.
- Shorten the swap to one gate (`approve_brief`, with one "no"). The system card can be done after class: it takes 10 minutes.

Keep 7 (the room searches), 21 (the build) and 22 (the swap).

## Slide by slide

| # | Slide | Do / say | Watch for |
|---|---|---|---|
| 1 | Title | Ask the room what's wrong with the picture before saying it's a render. Answer: the top is flat, the podium changed, the neighbours are invented. | |
| 2 | Ladder | "You've built every step once. Today, once more, from nothing." | |
| 3 | Today | Four parts. Say Part 4 isn't marked: it's for them. | |
| 4 | Part 1 section | "Every limit in Session 3 came from a card. Real ones come from documents." | |
| 5 | Memory or open book | Press `→` twice. Ask Chat, live, "What's the maximum building height on 96 Plymouth Street, Brooklyn?" if you want a real from-memory answer to compare. | |
| 6 | Shelf and desk | Press `→` three times. Stop on step 3: "a page left on the shelf doesn't exist for the model." | |
| 7 | **The room searches** | Press the four questions in order. On the first, point at the historic district at 0. On the fourth, open *Behind the scenes*: "permission" didn't match "permits". Then take two or three questions from the room. | Questions with no shared word give an empty desk: that's the point of slide 11. |
| 8 | Find, read, cite | Press `→` three times (find, read, cite). Leave step 4 for slide 10. "That's what the `regs` skill makes Claude do, in your folder." | |
| 9 | **Demo**: the brief with zoning | In your demo folder, ask Claude to add one step to the workflow: before the brief's Limits table, use the `regs` skill to find every rule that limits a building on the plot, and add each as a limit with its source. Run it as the developer. The brief should cite ZR 23-22 (FAR 6.02) and 23-432 (125 ft). Then: "Session 3's winning tower is 63 m. Zoning allows 38.1." And the FAR: the lot record says 1,604 m², so about 9,660 m²; the tower had 10,040. | Claude using the drawn 1,756 m² for FAR: point at `regs/SOURCES.md`, which says zoning counts the record. Claude finding the historic district unprompted: good, it read the whole folder; slide 10 says why that won't always happen. |
| 10 | The miss | In a **new session**, ask only: "What's the maximum building height on the plot, according to zoning?" The skill answers 125 ft, cited; its "didn't search / other files" lines may mention the landmarks file. Go back to slide 8 and press `→` for step 4. | The narrow question still finds the historic district: "here it did, because the folder is tiny and the skill tells it to look; with a full code it wouldn't. You saw the search miss it on slide 7." |
| 11 | By meaning | Press `→` three times. Two minutes. Ollama as "a model on your laptop, for documents that can't leave the office". No install. | |
| 12 | Part 2 section | "The other direction: the design goes out, a picture comes back." | |
| 13 | A render | Read the prompt aloud ("keep every shape"), then ask what changed. | |
| 14 | **Demo**: should the client see it? | In the demo folder, ask Claude to add a step after the snapshots: render each option from the river with `tools/render.py`, saved to the project's `images/`, labelled as a render in the report. Run it on one option (36 s). Ask the room the slide's three questions; write their choice into the skill. | The Space queueing for minutes: show slide 13's picture and move on. |
| 15 | Other computers | Point at the cards that will name a service. "A service is called by a tool, with a contract; the output says where and when." | |
| 16 | Part 3 section | "Both steps are already in the skill." | |
| 17 | **Demo**: both | Run the workflow once as the developer, with both steps: the brief cites zoning, the report shows renders labelled beside the massing. Press `→` three times on the figure as you point at each. End on the sentence. | If the run is slow, show the brief and one render from slides 9 and 14's runs. |
| 18 | Part 4 section | "Every step, once more, from nothing." | |
| 19 | The hat | Read the twelve titles. Tell them the cards are on the Theme cards page in their course app. | |
| 20 | **The draw** | Roll once per pair: say the pair's names, press Roll, read the card's title from slide 19. Keep the list on the board; a repeat rolls again. | |
| 21 | **Build** | Walk the room. In the first 15 minutes, check every pair has a `CLAUDE.md` and is writing a contract **before** any tool. At about 2:25, check: a tool passing its test cases, and a workflow with gates. | Pairs in their Session 3 folder: move them to a new one. A pair making Claude invent a code value ("the ramp gradient is 1:12"): ask where it's from, and to put the document in `regs/` or the number in a made-up file. A free service down: a made-up file and move on. Pairs wanting Grasshopper: allowed (`gh` kit), but warn it takes longer. A pair finished early: second run with a different client, or add `regs` or `render`. |
| 22 | **Swap** | Pairs move computers. The owners don't type. | The visiting pair asks for something the system can't do: good. It should say so, not improvise. |
| 23 | **System card** | Back to their own computers. | The skill grading or praising: it shouldn't. Tell them to have it remove that. |
| 24 | Crit | Two or three pairs. Push on "which number would you question" and on "judged by eye". | |
| 25 | End | The ladder. Keep their folders. | |

## What to expect

**The zoning numbers** (read on zr.planning.nyc.gov, 6 December 2026; extracts in `kits/regs/regs/`):

| | Value | Source |
|---|---|---|
| Zoning district (both lots) | C6-2A | MapPLUTO 26v3 |
| Residential equivalent | R8A | ZR 34-112 |
| Maximum residential FAR | 6.02 (7.20 with qualifying affordable or senior housing) | ZR 23-22 |
| Base height | 60 to 95 ft (105 with affordable housing) | ZR 23-432 |
| Maximum building height | 125 ft = 38.1 m (145 ft = 44.2 m) | ZR 23-432 |
| Setback above the base | 10 ft on a wide street, 15 ft on a narrow one | ZR 23-433 |
| Lot area (record) | 5,383 + 11,882 = 17,265 ft² ≈ 1,604 m² | MapPLUTO |
| Maximum floor area | ≈ 9,660 m² (≈ 11,550 m² with affordable housing) | 6.02 × 1,604 |
| Historic district | DUMBO Historic District (LPC, 18 December 2007) | MapPLUTO, LPC |

Session 3's tower that passed every card (16 floors on a 2-floor podium, 63 m, 10,040 m²) fails both. A plain tower at 38 m is about 10 floors at the tower tool's 3.5 m. That's the demo's point: none of the clients asked, so the workflow never checked.

**Not verified:** the Landmarks Law's own wording (the Administrative Code site refused automated reading) and C6-2A's commercial FAR. The landmarks file quotes the LPC's summary instead, and `regs/SOURCES.md` says so.

**The render:** 36 s, signed out, at 28 steps. The free tier is about 5 GPU-minutes a day with an account (Hugging Face's ZeroGPU documentation), fewer without. Signed-out students in one room may share a quota by IP address: expect "quota" refusals if many render at once.

**The retrieve widget** (slide 7), measured on the `regs` kit's 29 passages: "What height may we build on the plot?" puts the 23-432 intro, the R8A table and 35-632 on the desk, and the historic district scores 0. "Is the plot in a historic district?" puts three landmarks passages on the desk. "Do we need permission to build here?" gets the landmarks page first, but only on the word "needs" (and 23-433 on "here"): keyword luck, the point of slide 11. `tests/test_app.py` pins the first two.

**The build:** from scratch, a first run in 50 to 70 minutes is typical for one Python generator and one measure. Pairs who choose Grasshopper or a busy service take longer.

## Likely problems

- **A pair asks Claude for "the whole system" in one prompt.** It works, but they skip the decisions. Ask them to delete it and go step by step: context, one contract with test cases, the tool, then the workflow.
- **A tool's test case fails and Claude changes the expected value.** Ask the pair which is right, by hand, and tell Claude.
- **No gate stops.** The skill says "ask the client" without "stop". Have them ask Claude to make each gate step end with stop and wait.
- **`/system-card` isn't found.** The `system` kit wasn't copied, or was copied without its hidden `.claude` folder. Take it again with slide 21's prompt.
- **render.py says the quota is used up.** Sign in (`uvx hf auth login`), or wait. The fallback image is in the deck.
- **render.py says the Space didn't answer.** It may be waking up: try again in a minute. If it keeps failing, the Space may have changed: `--space` takes another.
- **Overpass doesn't answer.** Common. Measure the street from a map and put it in a made-up file.
- **The swap's visiting pair can't find the workflow.** It's in `.claude/skills/<name>/`; `/` in the chat lists the skills.
