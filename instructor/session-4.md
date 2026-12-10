# Session 4: instructor notes

**Aim.** Students see two things that plug into a design run, one at a time and then together: documents it must quote (retrieval, RAG) and pictures a model makes (image generation), and why the two pull in opposite directions. Then, in pairs, they climb the whole ladder again from scratch, on a problem drawn from a hat: context, tools from contracts, a measure with a limit and a reason, a workflow with gates, a run by another pair, and a system card. **Formative, not marked.**

**The thread.** Session 3's crit asked what the agent decides between the gates, unseen. Parts 1 to 3 answer with one claim: *retrieval makes the agent easier to check; generation makes the output harder to check.* Part 4 asks the course's first question, "how would you know?", of something they built themselves.

**The slide notes are for students.** Everything meant only for you is below.

## Before the session

- [ ] Students received the **before Session 4** list in `setup-checklist.md`. Rhino is optional (it's needed for slide 19's snapshot and route A on slide 23; without it, route B); a Hugging Face account is optional.
- [ ] **New course zip** (`uv run scripts/package.py`): the `regs`, `render` and `system` kits, and the Theme cards page.
- [ ] **Your demo folder for Parts 1 to 3**: a **new empty folder** (e.g. `ads-session-4-demo`), and Rhino running with its MCP server. Nothing from Session 3 is needed. **Don't** add the kits beforehand: you take them live on slide 4, with the room, then open `site/dumbo.3dm`.
- [ ] **Rehearse slide 22's request** once in a throwaway folder, to know how long it takes and what `tower-in-rhino` asks. Have answers ready for its three questions, e.g. "Housing for sale. A podium is fine. No limits beyond zoning."
- [ ] **Sign in to Hugging Face** on the demo machine (`uvx --from huggingface_hub hf auth login`) and render one picture the day before, to check the Space still answers and how long it takes (36 s on 6 December 2026, signed out). If it has changed, see the setup checklist.
- [ ] **Clear the draw record** from your last rehearsal: slide 29, Clear all, in the browser you'll present from.
- [ ] **Rehearse the regs demo** once: the narrow question and the miss (below) depend on how you ask.
- [ ] **Build one card from scratch yourself**, in an empty folder with only the `gh` and `system` kits, following slide 26's steps, to know how long it takes (aim: a run within an hour) and where pairs will stall.
- [ ] **Fallbacks:** `app/static/img/dumbo-river-render.png` is a real render (prompt on slide 17's notes, seed 7), and `dumbo-render-seed-1` to `-3.png` are three more (slide 16; remake them with `uv run scripts/make_render_images.py`) if the Space is down. Keep your from-scratch folder to show a stuck pair what a contract and a gate look like.

## Run-sheet (about 4 h)

| Time | Slides | Activity | Where |
|---|---|---|---|
| 0:00–0:15 | 1–4 | Title (the render: ask what's wrong with it); the ladder, all built; today's four parts; **today's folder** (take-away, live, 5 min) | App + your folder |
| 0:15–0:55 | 5–12 | **Part 1: knowledge in.** Memory or open book; the shelf and the desk; **the room searches** (widget); find, read, cite; **demo**: the brief with zoning; the miss; by meaning, not words | App + your folder |
| 0:55–1:25 | 13–20 | **Part 2: pictures out.** Massing to render (pipeline); how the model draws; three seeds; the render; **demo**: render the options, then ask where the render belongs; **run it yourself** (optional, 5–10 min); other computers | App + your folder |
| 1:25–1:35 | 21–23 | **Part 3: both.** **Demo**: one run with both steps; easier to check, harder to check; **your turn** (optional, or after class) | Your folder |
| 1:35–1:45 | | Break | |
| 1:45–1:50 | 24–25 | **Part 4** section; **the draw**: names, Roll, the pair chooses one of two cards | App |
| 1:50–3:15 | 26 | **Pairs build from scratch** (check-in at about 2:35) | Their folder |
| 3:15–3:35 | 27 | **Swap**: another pair is the client | Their neighbours' folder |
| 3:35–3:48 | 28 | **System card** | Their folder |
| 3:48–4:00 | 29–30 | Crit (with the draw record); end | App |

**If you're behind:**
- Slide 12 in one sentence: "real search matches by meaning; that's where local models fit."
- Skip slide 19 (run it yourself): it's optional, and the notes let students do it after class.
- Show the render on slide 17 instead of rendering live on 18.
- Part 3: describe the two steps on the figure instead of running them (or show your rehearsal's brief and render), and leave slide 23 for after class.
- Shorten the swap to one gate (`approve_brief`, with one "no"). The system card can be done after class: it takes 10 minutes.

Keep 4 (today's folder), 8 (the room searches), 26 (the build) and 27 (the swap).

## Slide by slide

| # | Slide | Do / say | Watch for |
|---|---|---|---|
| 1 | Title | Ask the room what's wrong with the picture before saying it's a render. Answer: the top is flat, the podium changed, the neighbours are invented. | |
| 2 | Ladder | "You've built every step once. Today, once more, from nothing." | |
| 3 | Today | Four parts. Say Part 4 isn't marked: it's for them. | |
| 4 | **Today's folder** | Do it live, in your new empty demo folder: Copy the take-away's prompt, paste it into a new session, and show the list: `regs/`, the `regs` skill, `tower-in-rhino`, `tools/render.py`, `tools/tower/tower.py`. Then open `site/dumbo.3dm` in Rhino (File › Open). "This is the folder all three demos run in. Make yours the same way." | Students without Rhino: Part 1 needs none; route B on slide 23. Files copied without the hidden `.claude` folder: no `regs` skill, so Claude answers zoning from memory. A student who used an old folder: older `grasshopper`, `tower-designer` or `tower-in-rhino` skills move to `old/`, as expected. |
| 5 | Part 1 section | "Every limit in Session 3 came from a card. Real ones come from documents." | |
| 6 | Memory or open book | Press `→` twice. Ask Chat, live, "What's the maximum building height on 96 Plymouth Street, Brooklyn?" if you want a real from-memory answer to compare. | |
| 7 | Shelf and desk | Press `→` three times. Stop on step 3: "a page left on the shelf doesn't exist for the model." | |
| 8 | **The room searches** | Press the four questions in order. On the first, point at the historic district at 0. On the fourth, open *Behind the scenes*: "permission" didn't match "permits". Then take two or three questions from the room. | Questions with no shared word give an empty desk: that's the point of slide 12. |
| 9 | Find, read, cite | Press `→` three times (find, read, cite). Leave step 4 for slide 11. "That's what the `regs` skill makes Claude do, in your folder." | |
| 10 | **Demo**: what zoning allows | In your demo folder, in a new session: *"What limits a building on the DUMBO plot? Use the regs skill."* The table should cite ZR 23-22 (FAR 6.02, through R8A in ZR 34-112) and 23-432 (125 ft), and end with what it didn't find. Then: "Session 3's winning tower is 63 m. Zoning allows 38.1." And the FAR: the lot record says 1,604 m², so about 9,660 m²; the tower had 10,040. | Claude using the drawn 1,756 m² for FAR: point at `regs/SOURCES.md`, which says zoning counts the record. Claude finding the historic district unprompted: good, it read the whole folder; slide 11 says why that won't always happen. |
| 11 | The miss | In a **new session**, ask only: "What's the maximum building height on the plot, according to zoning?" The skill answers 125 ft, cited; its "didn't search / other files" lines may mention the landmarks file. Go back to slide 9 and press `→` for step 4. | The narrow question still finds the historic district: "here it did, because the folder is tiny and the skill tells it to look; with a full code it wouldn't. You saw the search miss it on slide 8." |
| 12 | By meaning | Press `→` three times. Two minutes. Ollama as "a model on your laptop, for documents that can't leave the office". No install. | |
| 13 | Part 2 section | "The other direction: the design goes out, a picture comes back." | |
| 14 | Massing to render | Press `→` five times, one step each. Stop on 3: "this is where your picture leaves your computer." On 4: "a queue, because the computer is shared and free." | |
| 15 | How the model draws | Press `→` three times: the seed picks the noise; the steps, guided by picture and prompt; another seed, another render. Say it's a simplification. | Questions about how it "knows" what brick is: training on many captioned photos; leave it there. |
| 16 | Three seeds | Ask what changed between the three and what stayed. Answer: what the prompt left open changed; what the picture fixed stayed. | |
| 17 | A render | Read the prompt aloud ("keep every shape"), then ask what changed from the massing. | |
| 18 | **Demo**: should the client see it? | In the demo folder, in a new session: *"Put a tower on the DUMBO plot in Rhino: 16 floors of 17 × 24 m on a 2-floor podium."* Then: *"Save it from the river and render it with tools/render.py: a photograph at dusk, brick and glass. Keep every building's shape and height exactly."* (about 40 s). Show the snapshot and the render side by side: "a convincing picture of a tower zoning forbids". Ask the room the slide's three questions and note their answer for slide 22. | The tower built on a 30 × 30 square instead of the plot: Claude didn't give `plot = layer:Site::Plot` (the contract says to); ask it to. The Space queueing for minutes: show slide 17's picture and move on. |
| 19 | Run it yourself (optional) | Ten minutes, or skip and leave it for after class. Say: no account needed, never paste a token into the chat, no client drawings. | Many "quota" refusals at once: the room shares one internet address. Students who have an account can sign in (in a terminal); the rest watch a neighbour's. A student pasting a token into the chat: have them delete it on huggingface.co (Settings › Access Tokens) and make a new one. |
| 20 | Other computers | Point at the cards that will name a service. "A service is called by a tool, with a contract; the output says where and when." | |
| 21 | Part 3 section | "`tower-in-rhino` already knows both: it looks limits up when `regs/` is there, and renders when asked." Start slide 22's request now, in a new session, so it runs while you talk. | |
| 22 | **Demo**: both | The request (started on slide 21): *"Design a tower on the DUMBO plot for this client: 'As many flats as the site will take, river views from the upper floors, a building people remember.' Take every limit from regs/, and render the one you'd recommend from the river."*, plus the room's answer from slide 18 as one sentence (e.g. "Label it as a render, beside its massing."). Answer its three questions. Show the brief's "regs" limits, the variants checked against them, and the labelled render beside its massing. Press `→` three times on the figure as you point at each. End on the sentence. | `far` compared with 6.02: point at `regs/SOURCES.md` (`gfa_m2` against about 9,660 m²). Setbacks and the historic district missing from "not checked": ask what wasn't checked. If the run is slow, show your rehearsal's brief and render. |
| 23 | Your turn: both (optional) | Fifteen minutes, or leave it for after class. Route A (Rhino) repeats your demo with their own client's words; route B (`tower.py`, `tower-designer`) needs no Rhino. | A brief whose limits have no file and section: ask where the number came from. Many "quota" refusals: as on slide 19. |
| 24 | Part 4 section | "Every step, once more, from nothing." | |
| 25 | **The draw** | For each pair: type their names, press **Roll** (two free cards light up), read both aloud, and **click** the one they choose. A click on any free card also works, if a pair has a reason. A wrong click: the × on the card gives it back. Tell them the full cards are on the Theme cards page in their course app. | The record is saved in this browser only (localStorage): it survives changing slides, refreshing and restarting the app, but not another browser or a private window. Run the draw on the machine and browser you'll use for the crit. Before the session, clear last time's record (slide 29, Clear all). |
| 26 | **Build** | Walk the room. In the first 15 minutes, check every pair has a `CLAUDE.md` and is writing a contract **before** any tool. At about 2:35, check: a tool passing its test cases, and a workflow with gates. | Pairs in their Session 3 folder: move them to a new one. A pair making Claude invent a code value ("the ramp gradient is 1:12"): ask where it's from, and to put the document in `regs/` or the number in a made-up file. A free service down: a made-up file and move on. Pairs wanting Grasshopper: allowed (`gh` kit), but warn it takes longer. A pair finished early: second run with a different client, or add `regs` or `render`. |
| 27 | **Swap** | Pairs move computers. The owners don't type. | The visiting pair asks for something the system can't do: good. It should say so, not improvise. |
| 28 | **System card** | Back to their own computers. | The skill grading or praising: it shouldn't. Tell them to have it remove that. |
| 29 | Crit | The draw record is on the slide: call two or three pairs by name and card. Push on "which number would you question" and on "judged by eye". **Copy as text** keeps the list (paste it into your notes); **Clear all** empties it, after a confirm. | |
| 30 | End | The ladder. Keep their folders. | |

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

Session 3's tower that passed every card (16 floors on a 2-floor podium, 63 m, 10,040 m²) fails both. A plain tower at 38 m is about 10 floors at the tower tool's 3.5 m. That's the demo's point: none of the clients asked, so nothing checked it.

**Not verified:** the Landmarks Law's own wording (the Administrative Code site refused automated reading) and C6-2A's commercial FAR. The landmarks file quotes the LPC's summary instead, and `regs/SOURCES.md` says so.

**The render:** 36 to 40 s, signed out, at 28 steps (four renders, 6 and 10 December 2026). The free tier is about 5 GPU-minutes a day with an account (Hugging Face's ZeroGPU documentation), fewer without. Signed-out students in one room may share a quota by IP address: expect "quota" refusals if many render at once.

**The retrieve widget** (slide 8), measured on the `regs` kit's 29 passages: "What height may we build on the plot?" puts the 23-432 intro, the R8A table and 35-632 on the desk, and the historic district scores 0. "Is the plot in a historic district?" puts three landmarks passages on the desk. "Do we need permission to build here?" gets the landmarks page first, but only on the word "needs" (and 23-433 on "here"): keyword luck, the point of slide 12. `tests/test_app.py` pins the first two.

**The build:** from scratch, a first run in 50 to 70 minutes is typical for one Python generator and one measure. Pairs who choose Grasshopper or a busy service take longer.

## Likely problems

- **A pair asks Claude for "the whole system" in one prompt.** It works, but they skip the decisions. Ask them to delete it and go step by step: context, one contract with test cases, the tool, then the workflow.
- **A tool's test case fails and Claude changes the expected value.** Ask the pair which is right, by hand, and tell Claude.
- **No gate stops.** The skill says "ask the client" without "stop". Have them ask Claude to make each gate step end with stop and wait.
- **`/system-card` isn't found.** The `system` kit wasn't copied, or was copied without its hidden `.claude` folder. Take it again with slide 26's prompt.
- **render.py says the quota is used up.** Sign in (`uvx --from huggingface_hub hf auth login`), or wait. The fallback image is in the deck.
- **render.py says the Space didn't answer.** It may be waking up: try again in a minute. If it keeps failing, the Space may have changed: `--space` takes another.
- **Overpass doesn't answer.** Common. Measure the street from a map and put it in a made-up file.
- **The swap's visiting pair can't find the workflow.** It's in `.claude/skills/<name>/`; `/` in the chat lists the skills.
