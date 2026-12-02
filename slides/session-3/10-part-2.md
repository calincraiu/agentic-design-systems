<!-- layout: section | where: app -->
<p class="kicker">Part 2 · A workflow for a client</p>

# One process, any client

<p class="lead">A workflow runs the same steps for every request, and stops where the client decides.</p>

<div data-widget="figure" data-name="chain-client" data-ghost data-start="0" data-focus="2" class="map"></div>

<!-- notes -->
A designer working for several clients runs the same steps each time (read the request, write a brief, build options, measure them, report), with each client's own limits and decisions. The `tower-in-rhino` skill from Session 2 is a small version of this: listen, ask, brief, three variants, check, report. It was written for you as the client, so it asks its questions in the chat. A workflow for someone else has to do the same things without the client ever being in the chat, and it leaves everything in a project folder, `projects/`, where the client page will find it in Part 3.
