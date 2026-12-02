<!-- layout: task | where: code-yours | time: 35 min | pairs -->
<p class="kicker">Part 2 · A workflow for a client · your turn</p>

# Build a workflow for your client

1. **Take** the `workflow` kit (below).
2. **Pick** a client card with your partner: a different one from the pair next to you.
3. **New session:** run `/workflow-builder`, and answer its questions together.
4. **New session:** run your workflow, e.g. `/planner-workflow`, and paste the client's words from their card.
5. At each gate, **answer** as the client: tell Claude the answer and that the client gave it.

<div data-widget="takeaway" data-kit="workflow"></div>

> **You're done when** `projects/` has a folder with a brief, three options with pictures, and a report, and the run stopped at every gate.

<!-- notes -->
#### What you're building
A workflow skill for one client, made by answering `workflow-builder`'s questions, and one run of it from the client's words to a report. In Part 3 the client gets a page; this run uses the chat instead.

#### Steps
1. **Take** the `workflow` kit with the prompt on the slide.
2. **Read** your client's card in `clients/` together: their words, what they decide, their limits.
3. **Start** a new session in your folder (Rhino open, with `dumbo.3dm`) and run `/workflow-builder`. Answer with the choice numbers. *Recommended choices are marked; the client's card is the best guide.*
    - If it stops and names a kit: that tool, skill or site isn't in your folder. Take the kit from the Part 1 task's slide, then run `/workflow-builder` again.
    - It offers a PDF in the pack only if your Claude has a `pdf` skill. Without one, the pack is the report alone.
    - When it shows the limits, keep the client's unless you can say why a number should change.
4. **Read** the summary it shows, then the skill it wrote in `.claude/skills/<name>/SKILL.md`. *Find the gates: each one ends with "stop".*
5. **Start** a new session and run your workflow: `/<name>`. Paste the client's words from the card, saying they came by email.
6. **Answer** at each gate as the client, e.g. *"The client approved the brief."* Claude writes the decision with `"by": "designer"`.
    - If Claude carries on past a gate without asking: that's a bug in the skill. Tell Claude, and have it fix the gate's step.
7. **Open** `projects/<project>/`: the brief, `options.json`, the pictures in `images/`, and the report.

#### Background
The builder's first table is your **shelf**, and none of it was written for a workflow. Each piece works in one because its contract says what goes in and what comes out:

- **Grasshopper tools**: the tower and the measures (`park_sun`, `neighbours_sun`, `river_view`, `terraces`, and `daylit` if you built it in Session 2).
- **Python tools**: `appraisal.py` turns floor area into the developer's money, from their own assumptions. `snapshot.py` saves a picture of Rhino from one of the site's named views, so every option is shown from the same place.
- **Skills**: `grasshopper` (how to run a Grasshopper tool) and `workflow-builder`.
- **Made by others**: Ladybug, inside the sun measures; RhinoAI's MCP server, which connects Claude to Rhino; and, if your Claude has it, Anthropic's ready-made `pdf` skill, which turns a report into a PDF.
- **The site**, `site/dumbo.3dm`, from New York's open data.

A run takes 10 to 15 minutes: three towers, each measured by two to four tools, each run asking for permission in Rhino. Read the brief while the options build. Everything the workflow writes follows `projects/README.md`, so the page in Part 3 can show it without any change to the workflow.

The planner's and the neighbours' limits are hard to meet on this site. If no option passes, the report should say so plainly. That's a finding for the client, not a bug: the workflow's rules forbid loosening a limit to make an option pass.
