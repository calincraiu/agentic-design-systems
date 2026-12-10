<!-- layout: task | where: code-yours | time: 10 min | pairs -->
<p class="kicker">Part 2 · Pictures out · your turn (optional)</p>

# Run it yourself

1. **Take** the `render` kit (below), in your Session 3 folder.
2. **Ask** Claude to render a snapshot: a prompt, and *keep every building's shape*.
3. **Open** the render and its receipt in `runs/`.
4. **Again** with another seed, and compare.

> **You need** the internet and nothing else: no account for a few renders a day, and no payment ever.

<div data-widget="takeaway" data-kit="render"></div>

<!-- notes -->
#### What you're building
Nothing new: you run the `render` tool on one of your own pictures, then once more with another seed, and compare the two with the massing.

#### Steps
1. **Take** the `render` kit with the prompt on the slide, in your Session 3 folder (or any folder). *It adds `tools/render.py` and its contract, `tools/render.md`.*
2. **Find** a picture to render: a snapshot from Session 3 (`projects/<project>/images/`), a screenshot of a Rhino viewport, or any PNG or JPG.
3. **Ask** Claude: *"Render projects/my-project/images/A-aerial.png with tools/render.py: a photograph at dusk, brick and glass facades. Keep every building's shape and height exactly."* Use your own file's name. *The first run takes about a minute longer: `uv` downloads the one library the tool needs.*
    - If it says the Space is busy or queued: wait a minute and ask again. It's shared by everyone using it.
    - If it says you've used today's free quota: sign in (below), or try again tomorrow.
    - If it says the Space has changed or can't be found: tell Claude; the contract says how to give another Space with `--space`.
4. **Open** the PNG in `runs/` and its receipt (the JSON file with the same name). Find the seed.
5. **Ask** for the same render with another seed, and put the two beside your massing: what did each one add?

#### Background
Prerequisites: an internet connection, and nothing to install or pay for. `render.py` uses a free Space on Hugging Face (FLUX.1 Kontext). Without an account you get a few renders a day, counted per internet connection, so a whole room on one network may run out sooner.

For more, make a **free** Hugging Face account (huggingface.co, sign up with an email; no card). Then, once, in a terminal (not the Code tab's chat) run `uvx --from huggingface_hub hf auth login` and sign in when it opens your browser. If it asks for a token instead: on huggingface.co, Settings › Access Tokens › Create new token, type "Read", and paste it into the terminal. The login is saved on your computer, and `render.py` uses it by itself: about five minutes of GPU time a day, roughly ten renders.

Never paste a token into the chat. Anything in the chat is sent to the model and saved in the session; a token is a password.

Your picture is uploaded to a public service. Use course massings and your own work, not a client's confidential drawings.
