<!-- layout: outline | where: app -->
<p class="kicker">Today</p>

# Session 3 in four steps

1. **A real site.** DUMBO, Brooklyn: the tower and the measures on New York's open data.
2. **A workflow for a client.** Watch one built, then build your own.
3. **Make it a product.** A page for the client, and a swap of seats.
4. **Crit.** What the client decided, and what they never saw.

<!-- notes -->
Part 1 puts the tower and the measures on a real plot. The site comes from New York City's open data, with every neighbouring building at its measured height. The tower tool has three new options for it: rounded corners, a turn to line up with the street, and a podium. The measures work there without a single change, because the site keeps the layer names they look for.

Part 2 builds a **workflow**: a skill that runs several tools and skills in a fixed order, for one client, and stops wherever the client has to decide. It starts with a demonstration, one workflow built live, mistakes included. Then you build one for a different client with `workflow-builder`, a skill that asks you the decisions and writes the workflow.

Part 3 adds a **client page**: a small website on your computer where the client sends a request, approves the brief, picks an option and reads the report. The page and the workflow never talk to each other directly; they share a folder of files. Your partner plays the client on it while you run the workflow behind it.
