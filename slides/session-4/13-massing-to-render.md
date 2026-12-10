<!-- layout: diagram | where: app -->
<p class="kicker">Part 2 · Pictures out</p>

# From massing to render

<div data-widget="figure" data-name="render-pipeline" data-start="0"></div>

<!-- notes -->
A render takes five steps, and only the first two happen in Rhino. The tower tool builds the massing on the DUMBO site, and `snapshot.py` saves the view from the river as a PNG, the same way every time. Then `render.py`, a Python tool in the `render` kit, uploads three things to a **Space** on huggingface.co: the picture, a **prompt** (the sentence saying what the render should look like) and a **seed** (a number, explained on the next slide).

A Space is a free public web page with a model behind it, running on Hugging Face's computers. This one runs FLUX.1 Kontext, an image-editing model by Black Forest Labs: it takes a picture and an instruction and returns an edited picture. Many people share its graphics cards (GPUs), so your request waits in a queue, then the model works for 28 steps. The whole round trip took 36 to 40 seconds in our tests.

The render comes back to your computer and is saved in `runs/`, beside a receipt (a small JSON file) that records the Space, the prompt and the seed, so anyone can see how the picture was made and make it again.

Step 3 is the one to notice: your picture leaves your computer and goes to a public service. That's fine for a course massing; it may not be for a client's confidential drawings.
