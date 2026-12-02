<!-- layout: outline | where: code-yours -->
<p class="kicker">Part 2 · Demo</p>

# Watch one being built: the developer

1. **Read** the client's card.
2. **Map** each wish onto the shelf.
3. **Find** the gap, and **fill** it with a tool.
4. **Write** the steps, the gates and the limits.
5. **Run** it as the client, and **fix** what broke.

<!-- notes -->
This is one way of building a workflow, and the order matters.

**Read the card** for three things: what the client says (their words, to be interpreted), what they decide (the gates), and what they'll judge by (the limits).

**Map each wish onto the shelf.** The **shelf** is everything in your folder a workflow can use: the tools with their contracts, the skills, and the site. "As many flats as the site will take" touches the tower's floor area. "River views from the upper floors" touches height and the picture from the river. "Make money" touches… nothing on the shelf yet. Asking Claude to do this mapping out loud, before writing anything, is the quickest way to see what's missing.

**Find the gap, and fill it with a tool, not with words.** Without an appraisal tool, Claude would work out the money itself, differently every time. The demo builds `appraisal.py` from a contract with `/tool-builder` (the Session 1 skill that writes a Python tool from a contract and runs its test cases). The contract, `tools/appraisal.md` in the `workflow` kit, says where each number comes from.

**Write the steps, gates and limits** into a skill, with every hand-off file named. The developer's limits don't go into the skill as fixed numbers: the skill lists what a client *can* set a limit on, and the developer's 20 % profit on cost arrives with their request. That way the same skill serves the planner, the neighbours, or a client nobody wrote a card for. **Run it as the client**: someone else types the developer's words and answers at the gates. The first run always shows something the skill didn't say, such as which named view to photograph, or what to do when the client says no to the brief. Each fix goes into the skill, so the next run doesn't need it.
