<!-- layout: diagram | where: app -->
<p class="kicker">Today</p>

# What you build, in three parts

<div data-widget="figure" data-name="chain-client" data-start="0" data-ghost></div>

<!-- notes -->
Part 1 puts the tower and the measures on a real plot. The site comes from New York City's open data, with every neighbouring building at its measured height. The tower tool has three new options for it: rounded corners, a turn to line up with the street, and a podium. The measures work there without a single change, because the site keeps the layer names they look for.

Part 2 builds a **workflow**: a skill that runs several tools in a fixed order, for whoever the client is, and stops wherever the client has to decide. It starts with a demonstration, one workflow built live from one client's card, mistakes included. Then you build your own with `workflow-builder`, a skill that asks you the decisions and writes the workflow, and try it on a client.

Part 3 adds the **client page**: anyone can be the client, send a request, approve the brief, pick an option and read the report. The page and the workflow never talk to each other directly; they share a folder of files. Your partner plays the client while you run the studio behind it.

The session ends with a crit: what the client decided, and what the agent decided that they never saw. This diagram comes back at the start of each part, with that part lit.
