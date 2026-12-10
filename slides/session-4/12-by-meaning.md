<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · Knowledge in</p>

# Search by meaning, not by words

<div data-widget="figure" data-name="meaning-map" data-start="0" data-ghost></div>

<!-- notes -->
Keyword search misses a page that says "permits" when you asked about "permission". Most RAG systems search by meaning instead. A small model turns each passage into a list of a few hundred numbers, its **embedding**, so that passages that mean similar things get similar numbers. Picture each passage as a dot on a map where nearness means similar meaning (this map is drawn by hand; real ones have hundreds of directions, not two). The question gets its own dot, and the search fetches the passages nearest to it. "Do we need permission here?" lands next to the landmarks passage with no word in common.

The rest doesn't change: what's fetched goes on the desk, the answer quotes it, and anything not fetched doesn't exist for the model.

This is also the one place in this course where a **local model** makes sense. Tools such as Ollama run open models on your own computer: slower and less capable than Claude, but nothing leaves the machine. Embedding models are small, so an office whose documents may not be sent to another company can build its search index on its own computers.
