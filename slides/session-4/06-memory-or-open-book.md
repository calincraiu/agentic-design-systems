<!-- layout: diagram | where: app -->
<p class="kicker">Part 1 · Knowledge in</p>

# From memory, or open book

<div data-widget="figure" data-name="open-book" data-start="0" data-ghost></div>

<!-- notes -->
Ask a model what height zoning allows on the plot, and it answers from what it learned in training: text from many cities and many years, mixed together, with no way to say which page a number came from. It may be right. Nobody can check.

The other way is an open-book exam. Before the model answers, the app puts the relevant pages in front of it, and the model answers from those pages, quoting them. That's **RAG**, retrieval-augmented generation: the answer is generated from text retrieved for the question. The model is the same; what changes is what it reads, and that the answer can point at its page.
