<!-- layout: diagram | where: app -->
<p class="kicker">Part 2 · Pictures out</p>

# How the model draws

<div data-widget="figure" data-name="noise-to-picture" data-start="0"></div>

<!-- notes -->
An image model like FLUX.1 Kontext doesn't paint the render stroke by stroke. It starts from a picture of pure random noise, and at each step it removes some of the noise, each time towards a picture that fits the prompt and looks like your input. After the last step (28 here) what's left is the render. Models that work this way are called **diffusion models**.

The **seed** is the number that picks the starting noise. The same input, prompt and seed give the same start, and so nearly the same render (the shared hardware can change a few pixels). A different seed starts from different noise and ends somewhere else: other windows, other materials, another sky. That's why `render.py` writes the seed in its receipt, and why you can ask for "the same, with seed 2" to see another version.

The figure is a simplification. The real model removes noise in a compressed version of the picture, not in its pixels, and the in-between steps don't look like a photo fading in. What it gets right: the start is random, the seed controls the randomness, and your picture and prompt steer every step. Nothing in this process measures anything.
