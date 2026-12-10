<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · Knowledge in</p>

# The shelf and the desk

<div data-widget="figure" data-name="desk" data-start="0" data-ghost></div>

<!-- notes -->
A model reads everything it's given at once, in one go: your message, the files it opened, the results of its tools. That space is the **context window**, the desk in this picture. It's large (hundreds of pages for Claude), but a city's zoning resolution, a building code and an office's past projects together are larger, and the more you pile on, the more the model can overlook.

So the documents stay on the shelf, and for each question something picks the few pages that matter and puts them on the desk. That picking is **retrieval**, and it decides what the model can know. A page left on the shelf doesn't exist for the model: it can't quote it, and it doesn't know it's missing.
