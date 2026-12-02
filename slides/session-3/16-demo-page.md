<!-- layout: outline | where: code-yours -->
<p class="kicker">Part 3 · Demo</p>

# The developer's page

1. `/client-page` writes `page.json` from the workflow.
2. The page starts, on this computer only.
3. A request from the page; the workflow finds it.
4. One change to the page, by asking Claude.

<!-- notes -->
The page itself is already built: `tools/client_page/page.html`, served by `tools/client_page/serve.py`, both in the `client-page` kit. What differs between workflows is `tools/client_page/page.json`: the page's title, a sentence for the client, and the request form's questions. `/client-page` writes it from your workflow's **Request** table, with each number's range taken from the contract it came from.

`serve.py` is a small web server that runs on your own computer at the address `127.0.0.1:8790`. `127.0.0.1` means this computer: nobody else can reach the page. That's right for a class. Putting a page like this on the internet for a real client is a different job, with accounts, security and hosting.

The page is a single file you can change by asking Claude, for example *"Add a chart of floor area against park sun lost to the client page."* Claude edits `page.html`, which is yours, and the chart uses the values already in `options.json`. Changing how something looks is cheap; changing what is true (a number, a limit) still goes through the workflow and its tools.
