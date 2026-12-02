<!-- layout: task | where: code-yours | time: 30 min | pairs -->
<p class="kicker">Part 3 · Make it a product · your turn</p>

# Swap seats: one designs, one is the client

1. **Take** the `client-page` kit (below).
2. **New session:** run `/client-page` for your workflow, and open the page in your browser.
3. **Swap seats.** The client sends a request on the page, using the card's words.
4. The designer **runs** the workflow in a new session, and says *"continue"* after each answer on the page.
5. **Together:** ask Claude for one change to the page that your client would want.

<div data-widget="takeaway" data-kit="client-page"></div>

> **You're done when** the client approved a brief and chose an option on the page, and the page shows your change.

<!-- notes -->
#### What you're building
A page for your client, in front of the workflow you built in Part 2, used by a real person: your partner plays the client and never touches the chat.

#### Steps
1. **Take** the `client-page` kit with the prompt on the slide.
2. **Run** `/client-page` in a new session. It reads your workflow, writes `tools/client_page/page.json`, starts the page and gives you its address. **Open** it in your browser.
    - If the port is taken: Claude starts it again on 8791.
3. **Swap seats.** The client presses **New request**, gives it a name, and answers the questions in their own words, using the card.
4. **Run** your workflow in a new session, e.g. `/planner-workflow`. It finds the request, writes the brief and stops. *The page now shows the brief and a question.*
5. **Answer** on the page (client), then tell Claude *"continue"* (designer). Repeat at each gate.
    - If Claude says the client hasn't answered yet: the client hasn't pressed a button. Nothing is lost; answer, then say continue.
    - If the client says no to the brief, with a comment: the workflow rewrites the brief and asks again.
6. **Ask** for one change to the page, in a session of its own, e.g. *"On the client page, show each option's pass or fail as a coloured bar"* or *"Use our studio's colours."* Reload the page.

#### Background
The server keeps nothing in memory: everything is in `projects/`, so stopping it and starting it again loses nothing. Stop it by asking Claude, or by closing the session it runs in.

This is how many products start: the client gets a real page, and a person works behind it. Nothing runs Claude when the client presses a button; the designer still starts each step. Making the page start the workflow by itself raises new questions, such as who answers the permission prompts in Rhino, and who checks the work before the client sees it.

The page only answers on `127.0.0.1`, your own computer.
