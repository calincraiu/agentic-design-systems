# Render: a picture made from a picture

## Who asks, and why
A designer who wants a client to *feel* an option, not only read its numbers. It takes a picture you already have (a massing from `snapshot.py`, a sketch, a plan) and asks an image model to make it look like a photograph or an illustration. The model runs on someone else's computer: a free Hugging Face **Space**, a public web page with a model behind it.

## Inputs

| Name | Unit | Allowed range | Default | Meaning |
|---|---|---|---|---|
| `--image` | | a `.png` or `.jpg` file | (required) | The picture to start from |
| `--prompt` | | any words, not empty | (required) | What to make of it, e.g. "a photograph at dusk, brick and glass, keep every building's shape" |
| `--seed` | | 0 to 2,147,483,647 | a random one | The model's dice roll. The same picture, prompt and seed give (nearly) the same render |
| `--steps` | | 10 to 40 | 28 | How long the model works on it. Fewer is faster and rougher |
| `--label` | | a few words | `render` | Goes into the file names |
| `--out` | | a file path | `runs/<time>_render_<label>.png` | Where to save the render, e.g. `projects/<project>/images/A-render.png` |
| `--space` | | a Hugging Face Space | `black-forest-labs/FLUX.1-Kontext-Dev` | Which free model to ask |

## What it does
1. Checks the inputs, and picks a seed if none was given.
2. Sends the picture, the prompt, the seed and the steps to the Space, and waits (queues of a minute are normal).
3. Saves the picture that comes back.
4. Writes a receipt in `runs/`: the Space, the picture, the prompt, the seed, the steps and where the render went.

## Output
```
Asking black-forest-labs/FLUX.1-Kontext-Dev (it may queue for a minute)...
Render: runs/2026-12-06_181756_render_test.png
Seed: 7
Receipt: runs/2026-12-06_181756_render_test.json
```

## It refuses when
- There is no `.png` or `.jpg` at `--image`, or the prompt is empty.
- The seed or steps are out of range.
- The Space doesn't answer (asleep, busy, changed), or today's free GPU time is used up. Without signing in you get a few renders a day; with a free Hugging Face account (`uvx --from huggingface_hub hf auth login`, once) about five GPU minutes a day, roughly ten renders. The tool never asks for, or stores, a key: the login stays on your computer.

## Test cases

| Inputs | Expected output |
|---|---|
| `--image site.png --prompt "dusk photograph"` (a picture that exists) | a `.png` in `runs/`, a receipt with a seed, "Render:" and "Seed:" lines |
| the same, with `--seed 7`, twice | two renders that look nearly the same, both receipts with seed 7 |
| the same, with no `--seed`, twice | two different renders, with different seeds in their receipts |
| `--image nope.png --prompt x` | refuses: no picture at nope.png |
| `--image site.png --prompt "x" --steps 80` | refuses: steps must be between 10 and 40 |

## What it can't tell you
Anything measured. A render is the model's guess at what the picture *might* look like: it can change heights, add windows, trees and people, drop a podium or swap a neighbour, whatever the prompt says about keeping the shapes. Use it to show mood, never as evidence; label it as a render wherever a client sees it, next to the massing it came from. The Space can change or disappear; the receipt says which one made each picture.
