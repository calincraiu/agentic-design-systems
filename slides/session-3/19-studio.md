<!-- layout: outline | where: code-yours -->
<p class="kicker">Part 3 · Demo</p>

# The studio and the page

1. `/client-page` opens the studio: the page starts, on this computer only.
2. A request from the page, as the developer. Nobody touches the chat.
3. The studio runs the workflow, and stops at its gate. The page asks.
4. One change to the page, by asking Claude in another session.

<!-- notes -->
The page is already built: `tools/client_page/page.html`, served by `tools/client_page/serve.py`, both in the `client-page` kit. Its request form comes from your workflow's `client.json`, so anyone can be the client: they say who they are, or press one of the cards in `clients/` to fill in that client's words and limits.

`/client-page` turns its session into the **studio**. It starts the page, then repeats one command, `uv run tools/client_page/wait.py`, which waits up to 100 seconds for a client to need something: a new request, or an answer at a gate. When one comes, the studio runs the workflow for that project, up to the next gate, and goes back to waiting. The page shows whether the studio is open, working, or closed. Everything is in `projects/`, so closing the studio and opening it again loses nothing: it carries on from the files.

`serve.py` is a small web server that runs on your own computer at the address `127.0.0.1:8790`. `127.0.0.1` means this computer: nobody else can reach the page. That's right for a class. Putting a page like this on the internet for a real client is a different job, with accounts, security and hosting.

The page is a single file you can change by asking Claude, for example *"Add a chart of floor area against park sun lost to the client page."* Do it in a second session, since the studio is busy waiting. Claude edits `page.html`, which is yours, and the chart uses the values already in `options.json`. Changing how something looks is cheap; changing what is true (a number, a limit) still goes through the workflow and its tools.
