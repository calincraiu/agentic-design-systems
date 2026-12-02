<!-- layout: diagram | where: app -->
<p class="kicker">Part 3 · Make it a product</p>

# What you wrote becomes what they see

<div data-widget="figure" data-name="form" data-start="1" data-ghost></div>

<!-- notes -->
A client page is mostly a translation of files you already have.

A contract's input becomes a **form field**. `in:floors` takes 1 to 80 whole floors, so the field "How many floors do you have in mind?" accepts 1 to 80 and nothing else: the page refuses what the slider would refuse, before Claude ever sees it. The fields are in the workflow's `client.json`, which `/workflow-builder` wrote from your answers. So are the limits a client may set: each becomes a row under **Your limits**, with a tick box and a number, and the page refuses a number outside the range the same way.

A workflow's gate becomes a **question with buttons**. The workflow opens the question in `status.json` (with `tools/project.py gate`) and stops; the page shows it; the client presses a button; the page writes the answer into `decisions/<gate>-<round>.json`. The page only accepts an answer to the gate that is open, and only once. If the client says no, the workflow revises and asks the same gate again, as round 2.

The project folder becomes **the page**: the brief, the options with their pictures and results, and the report, all read from the files the workflow wrote. The page computes nothing. Every number on it came from a receipt.

The page and the workflow never talk to each other. Each one only reads and writes the files in `projects/README.md`. That contract is what lets you change either side (a different workflow, a restyled page) without breaking the other, and what lets one page serve every client: the request carries who the client is and their limits, so the same workflow runs for a card's client or for someone nobody wrote a card for.
