<!-- layout: diagram | where: code-yours -->
<p class="kicker">Part 3 · Both · demo</p>

# Easier to check, harder to check

<div data-widget="figure" data-name="in-out" data-start="0"></div>

<!-- notes -->
The DUMBO workflow with both steps: before the brief's Limits table, the `regs` skill looks up every rule that limits a building on the plot and adds it as a limit, with its quote and source; after the snapshots, `render.py` makes a render of each option, which goes in the report labelled as a render, beside the massing it came from. Nothing else in the workflow changes: one step reads from `regs/` and writes into the brief, the other reads a snapshot and writes a picture.

The two pull in opposite directions. Retrieval narrows what the agent may say: every limit carries a quote and a source that a person can check, and a missing document shows up as "not found". Generation adds what nobody asked for: windows, trees, a different top, all looking equally real.

The question from Session 1, how you'd know whether any of this is good, has one answer for each. For retrieval: read the citation, and ask what wasn't searched. For generation: put the measured picture next to the made one, and decide in the workflow where a client may see it. Both are choices you write into a skill.
