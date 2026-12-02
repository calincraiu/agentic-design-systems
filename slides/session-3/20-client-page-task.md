<!-- layout: task | where: code-yours | time: 30 min | pairs -->
<p class="kicker">Part 3 · Make it a product · your turn</p>

# Swap seats: one opens the studio, one is the client

1. **Take** the `client-page` kit (below).
2. **New session:** run `/client-page`, and open the page it gives you in your browser.
3. **Swap seats.** The client uses only the page: a new request, as a card's client or as someone new, then every answer.
4. The designer **watches** the studio work and allows Rhino when Claude asks. Nobody types in the chat.
5. **Together:** in a second session, ask Claude for one change to the page that your client would want.

<div data-widget="takeaway" data-kit="client-page"></div>

> **You're done when** the client approved a brief and chose an option on the page, without anyone typing in the chat, and the page shows your change.

<!-- notes -->
#### What you're building
A studio for any client: a page where a client says who they are, sends a request with their own limits and answers your workflow's questions, and a Claude session behind it that runs the workflow whenever they do. Your partner plays the client and never touches the chat; neither do you.

#### Steps
1. **Take** the `client-page` kit with the prompt on the slide.
2. **Open** Rhino with `site/dumbo.3dm` (File › Open), if it isn't open already.
3. **Run** `/client-page` in a new session. It lists which clients have a workflow, checks Rhino, starts the page and gives you its address. **Open** it in your browser. Leave this session alone from now on: it is the studio.
    - If the port is taken: Claude starts it again on 8791.
    - If it says there's no workflow: run `/workflow-builder` first (Part 2's slide).
4. **Swap seats.** The client presses **New request**. Either they press a card (the developer, the planner, the neighbours), which fills in who they are, their words and their limits, or **Someone else**, and say who they are (a hotel operator, a school, a museum). Then they change the words and limits as they like, answer the other questions, and press **Send**.
    - The limits are optional. A client who sets none gets a brief that may suggest some from their words, to approve with the brief.
5. **Wait** for the brief. The page shows what the studio is doing; after about a minute it asks the client whether the brief has understood them.
    - If Claude asks to use Rhino or a tool: the designer allows it for this session. That's the only click in the studio.
    - If the page says the studio is closed: the studio session stopped (it was closed, or Esc was pressed). Run `/client-page` again: it picks up where the files say the work is.
6. **Answer** on the page (client). Read the brief's limits table: which limits are yours, and which are suggested? Try **No, change it** once, with a comment: the studio revises the brief and the page asks again. Then approve it.
7. **Choose** an option once the three are built and measured (10 to 15 minutes; read the brief meanwhile).
8. **Ask** for one change to the page, in a **second** session, e.g. *"On the client page, show each option's pass or fail as a coloured bar"* or *"Use our studio's colours."* Reload the page.

#### Background
The studio repeats one command: `uv run tools/client_page/wait.py`, which looks at `projects/` every 2 seconds for a request nobody has started or an answer nobody has acted on, and says which project and which workflow. While it waits it writes `projects/.studio.json`; that is how the page knows the studio is open. The page and the workflows still never talk: both only read and write the files in `projects/README.md`.

Nothing sits between the agent and the client any more. Between two gates, everything the client sees (the brief, the options, the report) goes to the page as soon as Claude writes it, and nobody checks it first. That is a design decision, and the crit asks about it.

The page only answers on `127.0.0.1`, your own computer.
