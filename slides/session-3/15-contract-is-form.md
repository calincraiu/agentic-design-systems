<!-- layout: diagram | where: app -->
<p class="kicker">Part 3 · Make it a product</p>

# What you wrote becomes what they see

<div data-widget="figure" data-name="form" data-start="1"></div>

<!-- notes -->
A client page is mostly a translation of files you already have.

A contract's input becomes a **form field**. `in:floors` takes 1 to 80 whole floors, so the field "How many floors do you have in mind?" accepts 1 to 80 and nothing else: the page refuses what the slider would refuse, before Claude ever sees it.

A workflow's gate becomes a **question with buttons**. The workflow writes the open question into `status.json` and stops; the page shows it; the client presses a button; the page writes the answer into `decisions/<gate>.json`. The page only accepts an answer to the gate that is open, and only once.

The project folder becomes **the page**: the brief, the options with their pictures and results, and the report, all read from the files the workflow wrote. The page computes nothing. Every number on it came from a receipt.

The page and the workflow never talk to each other. Each one only reads and writes the files in `projects/README.md`. That contract is what lets you change either side (a different workflow, a restyled page) without breaking the other.
