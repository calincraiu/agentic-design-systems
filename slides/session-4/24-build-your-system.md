<!-- layout: task | where: code-yours | time: 90 min | pairs -->
<p class="kicker">Part 4 · Your own system · your turn</p>

# Build your system

1. **New folder**, open in the Code tab; **take** the kits (below).
2. **Context:** paste your card, and have Claude write a short `CLAUDE.md`.
3. **Tools:** for each one, a contract with test cases first, then the tool.
4. **Workflow:** a skill with a measure, the client's limit, and gates that stop.
5. **Run** it with the client's words, fix one thing, run again.

<div data-widget="takeaway" data-kit="gh,system"></div>

> **You're done when** one run went from the client's words to a report, stopping at every gate, and every number in it came from a tool.

<!-- notes -->
#### What you're building
A small design system for the client on your card, made by talking to Claude: the studio's context (`CLAUDE.md`), one to three tools built from contracts, a measure with the client's limit and a reason, and a workflow skill that runs them and stops where the client decides. Aim for a first run that works within the hour, then improve it.

#### Steps
1. **Make** a new folder for the pair, e.g. `ads-session-4`, open it in the Code tab, and **take** the `gh` and `system` kits with the prompt on the slide. *`gh` brings the Grasshopper runner and its tool template, in case your problem suits a Grasshopper tool. `system` brings the `system-card` skill for the end.*
2. **Paste** your card from the Theme cards page and ask: *"We're a studio working for this client. Write a short CLAUDE.md: who we work for, the units, where our numbers come from (say which are made up), and that every number must come from a tool."* Read it and correct anything wrong.
3. **Choose** two or three numbers that would show whether a design is good for this client (the card suggests some), and which one carries the client's **limit**. Ask Claude to offer you a number for it with a reason, and pick one.
4. **Ask** for the first tool's contract before any code: *"Write a contract for a tool that …, in tools/<name>.md, with inputs and ranges, the rule step by step, the output lines, when it refuses, and three test cases worked out by hand."* Check one test case with a calculator. Then: *"Build the tool to match the contract, and run every test case."*
    - If a test fails: decide together whether the tool or the contract is wrong. Don't let Claude change the expected value to make it pass.
    - If the numbers need data you don't have: ask Claude for a small file of plausible numbers, `data/<name>.csv`, whose first line says it's made up. Or use a free service from Part 2's list; the contract names it.
    - If the tool suits Grasshopper: the contract goes in `tools/<name>/<name>.md` from `tools/grasshopper/TEMPLATE.md`, and the `grasshopper` skill runs it. Build the canvas yourself, as in Session 2.
5. **Repeat** for the tool that makes options (the design generator), if it's a separate tool.
6. **Ask** for the workflow: *"Write a workflow skill, .claude/skills/<theme>-workflow/SKILL.md: request → brief → three options → measure each with our tools → report, all files in projects/<project>/. Gates that stop: approve_brief, and <one more>."* **Find** the gates in the skill: each must say stop.
7. **Run** it in a new session with `/<theme>-workflow` and the client's words. **Answer** at each gate as the client.
    - If it carries on past a gate: tell Claude, and have it fix that step.
8. **Open** `projects/<project>/`, **fix** one thing the run showed, and run once more.

#### Background
These are the steps of Sessions 1 to 3, without a builder skill to ask the questions for you: the context (Session 1), tools from contracts (Sessions 1 and 2), a measure with a limit and a reason (Session 2), a workflow with gates (Session 3). Keep it small: three options, two or three measures, at most three new tools.

Made-up numbers are allowed, in a file whose first line says so, and the brief and report should say which numbers are made up. A system that runs on honest made-up data is a better result than one that hides where its numbers came from. The `regs` and `render` kits from Parts 1 and 2 work in your folder too, if your card suits them.

There's no client page today: gates are answered in the chat, and the workflow should record each answer in the project folder.
