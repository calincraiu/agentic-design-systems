<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · Knowledge in</p>

# Find, read, cite

<div data-widget="figure" data-name="find-read-cite" data-start="0" data-ghost></div>

<!-- notes -->
Claude knows a lot about zoning from training, but nobody can check where any of it came from: which city, which year, whether it was ever right. A number you can't trace can't go in a brief.

The fix is old and simple: put the documents in the folder and make the agent quote them. The `regs` kit's skill does it in three steps. **Find** the files that could apply, by the question's words and the place's facts (a district, a lot number). **Read** them in full. **Cite** every rule with its exact words, its file and its section, and list what it searched for and didn't find. If no document covers something, the answer is "not found in regs/", never a guess.

In a folder this small, Claude can open every file, so its "find" is reading the file names and headings and opening the ones that could apply. With a whole code it would use a search like the one you just tried.
