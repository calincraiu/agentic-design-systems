<!-- layout: diagram | where: code-yours -->
<p class="kicker">Part 3 · Both · demo</p>

# Easier to check, harder to check

<div data-widget="figure" data-name="in-out" data-start="0"></div>

<!-- notes -->
The demonstration is one request, in a new session with `site/dumbo.3dm` open: *"Design a tower on the DUMBO plot for this client: 'As many flats as the site will take, river views from the upper floors, a building people remember.' Take every limit from regs/, and render the one you'd recommend from the river."*, with one more sentence for where the render goes, from Part 2. `tower-in-rhino` asks its three questions, then writes a brief whose Limits carry "regs" with a file and section, builds three variants and checks each one's height and floor area against them. It saves the recommended variant from the river and renders it, and the report shows the render beside its massing, labelled "Render by an image model: not measured". One step reads from `regs/` and writes into the brief; the other reads a snapshot and writes a picture. Nothing else in the run changes.

The two pull in opposite directions. Retrieval narrows what the agent may say: every limit carries a quote and a source that a person can check, and a missing document shows up as "not found". Generation adds what nobody asked for: windows, trees, a different top, all looking equally real.

The question from Session 1, how you'd know whether any of this is good, has one answer for each. For retrieval: read the citation, and ask what wasn't searched. For generation: put the measured picture next to the made one, and decide in the workflow where a client may see it. Both are choices you write into a skill.
