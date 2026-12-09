<!-- layout: stage | where: app -->
<p class="kicker">Part 2 · Pictures out</p>

# A render, from the massing

<div data-widget="contact" data-images="dumbo-river,dumbo-river-render" class="map"></div>

<!-- notes -->
On the left, a snapshot of Session 3's tower from the river, taken by `snapshot.py`. On the right, the same picture after `render.py` sent it to an image model with the prompt *"Turn this white massing model into a photograph at dusk: brick and glass facades, warm lit windows, the river in front. Keep every building's shape and height exactly."* It took 36 seconds.

The model runs on someone else's computer: a **Space** on Hugging Face, a free public page with a model behind it (FLUX.1 Kontext, an image-editing model). `render.py` sends it the picture and the prompt, and writes a receipt with the Space, the prompt and the seed, the random number the model started from. The same picture, prompt and seed give nearly the same render; a different seed gives a different one. Without signing in you get a few renders a day; a free Hugging Face account gives about five minutes of its computers a day, roughly ten renders.

Compare the two. The tower's rounded top is flat, the podium is a different block, the neighbours are other buildings, and the prompt said to keep every shape. An image model makes a picture that looks right, not one that is right.
