<!-- layout: diagram | where: app -->
<p class="kicker">Part 2 · A workflow for a client</p>

# /workflow-builder asks, you decide

<div data-widget="figure" data-name="builder" data-start="1" data-ghost></div>

<!-- notes -->
The demo's method is a fixed process, so it can be written down as a skill: `workflow-builder`, in the `workflow` kit. A way of making things can be a skill, not only a way of doing them. It shows you the shelf in your own folder, then asks seven questions, one at a time, each with numbered choices and a recommended one: what every client answers up front, where they decide, what a client can set a limit on, which pictures, which design stance, what goes in the pack, and the name. You answer with a number or a letter.

From your answers it writes two files. `.claude/skills/dumbo-workflow/SKILL.md` (or the name you chose) is the workflow: its steps, its gates, and a Measures table with no numbers in it. `client.json`, next to it, is what the client page reads: the request form's questions, the limits a client may set, each gate's question and choices worded for the client, and one **quick start** per client card (`presets` in the file), so a client can fill in a card's words and limits with one press. Then it checks: every gate stops, every tool exists, every limit names a real output. If a tool, a skill or the site it needs is missing from your folder, it stops and names the kit to take.

The builder doesn't ask which client. The process is yours and stays the same for everyone; who the client is, their words and their limits come with each request. The decisions in the workflow are still yours; the builder makes sure none are forgotten and that the result keeps to the hand-off contract.
