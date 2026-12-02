<!-- layout: diagram | where: app -->
<p class="kicker">Part 2 · A workflow for a client</p>

# What makes it a workflow

<div data-widget="figure" data-name="workflow" data-start="1" data-ghost></div>

<!-- notes -->
A **workflow** is a fixed process made of three kinds of part.

**Steps** do the work. Each is a tool (the tower, a measure, `appraisal.py`) or a skill (`grasshopper`, which runs the Grasshopper tools). They run in the same order for every request.

**Hand-offs** are files. Each step leaves a file the next step reads: the request, the brief, the receipts and pictures, the options with their results, the report. Because they're files, a step can be redone without redoing the others, anyone can open them and check them, and a new session (a fresh context window, as in Session 2) can pick the work up where it stopped.

**Gates** are where a person decides, and the work **stops** until they have. A gate has a question, a fixed set of answers, and a file where the answer is written down. Two gates are common: approving the brief (did we understand you?) and choosing an option. Everything between two gates is the agent's to do, inside the limits you set.

The format of every file is written down once, in `projects/README.md` in the `workflow` kit. That page is the contract between the workflow and anything that reads its files, including the client page in Part 3.
