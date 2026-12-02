<!-- layout: task | where: code-yours | time: 35 min | pairs -->
<p class="kicker">Part 2 · A workflow for a client · your turn</p>

# Build your studio's workflow

1. **Take** the `workflow` kit (below).
2. **New session:** run `/workflow-builder`, and answer its questions together.
3. **Pick** a client card to try it on: a different one from the pair next to you.
4. **New session:** run your workflow, e.g. `/dumbo-workflow`, and paste that client's words from their card.
5. At each gate, **answer** as the client: tell Claude the answer and that the client gave it.

<div data-widget="takeaway" data-kit="workflow"></div>

> **You're done when** `projects/` has a folder with a brief, three options with pictures, and a report, and the run stopped at every gate.

<!-- notes -->
#### What you're building
Your studio's workflow skill, made by answering `workflow-builder`'s questions, and one run of it for one client, from their words to a report. The workflow works for any client: who they are and their limits come with each request. In Part 3 the client gets a page; this run uses the chat instead.

#### Steps
1. **Take** the `workflow` kit with the prompt on the slide.
2. **Read** the three cards in `clients/` together: their words, what they decide, their limits. *Your workflow has to serve all three, and clients nobody wrote a card for.*
3. **Start** a new session in your folder (Rhino open, with `dumbo.3dm`) and run `/workflow-builder`. Answer with the choice numbers. *Recommended choices are marked; the cards are the best guide.*
    - If it stops and names a kit: that tool, skill or site isn't in your folder. Take the kit from the Part 1 task's slide, then run `/workflow-builder` again.
    - It offers a PDF in the pack only if your Claude has a `pdf` skill. Without one, the pack is the report alone.
    - When it shows what a client can set a limit on, keep every measure the cards use unless you can say why one shouldn't be offered.
4. **Read** the summary it shows, then the skill it wrote in `.claude/skills/<name>/SKILL.md`. *Find the gates: each one ends with "stop". Find the Measures table: it has no numbers in it, because the numbers are the client's.*
5. **Pick** a card to try it on, a different one from the pair next to you. **Start** a new session and run your workflow: `/<name>`. Paste the client's words from the card, saying they came by email from, say, the planner. *Claude makes the request with that card's limits.*
6. **Answer** at each gate as the client, e.g. *"The client approved the brief."* Claude records the answer with `tools/project.py decide`, marked as given to the designer.
    - If Claude carries on past a gate without asking: that's a bug in the skill. Tell Claude, and have it fix the gate's step.
7. **Open** `projects/<project>/`: the brief, `options.json`, the pictures in `images/`, and the report.

#### Background
The builder's first table is your **shelf**, and none of it was written for a workflow. Each piece works in one because its contract says what goes in and what comes out:

- **Grasshopper tools**: the tower and the measures (`park_sun`, `neighbours_sun`, `river_view`, `terraces`, and `daylit` if you built it in Session 2).
- **Python tools**: `appraisal.py` turns floor area into the developer's money, from their own assumptions. `snapshot.py` saves a picture of one option from one of the site's named views (or a plan), with everything else hidden, so every option is shown from the same place and nothing else gets in. `project.py` isn't a design tool: it writes the project's status, questions and answers in the exact shape the client page reads.
- **Skills**: `grasshopper` (how to run a Grasshopper tool) and `workflow-builder`.
- **Made by others**: Ladybug, inside the sun measures; RhinoAI's MCP server, which connects Claude to Rhino; and, if your Claude has it, Anthropic's ready-made `pdf` skill, which turns a report into a PDF.
- **The site**, `site/dumbo.3dm`, from New York's open data.

A run takes 10 to 15 minutes: three towers, each measured by two to four tools, each run asking for permission in Rhino. Read the brief while the options build. Besides the skill, the builder writes `client.json` next to it: the request form's questions, the limits a client may set, one preset per card, and each gate's question and choices, worded for the client. The brief repeats the client's limits back to them, and may suggest one their words point at ("don't take the park's sun"), marked as a suggestion; approving the brief approves the limits. Everything the workflow writes follows `projects/README.md`, so the page in Part 3 can show it without any change to the workflow.

The planner's and the neighbours' limits are hard to meet on this site. If no option passes, the report should say so plainly. That's a finding for the client, not a bug: the workflow's rules forbid loosening a limit to make an option pass.
