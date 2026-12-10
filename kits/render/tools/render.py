# /// script
# requires-python = ">=3.11"
# dependencies = ["gradio_client>=1.3"]
# ///
"""A tool: turns a picture (a massing, a sketch) into a render, on someone else's computer.

It sends the picture and a prompt to a free image model on Hugging Face (a "Space"),
saves what comes back, and writes a receipt saying exactly what was asked. Built from
tools/render.md. The only course tool that needs the internet.
"""
import argparse
import json
import random
import shutil
import sys
from datetime import datetime
from pathlib import Path

SPACE = "black-forest-labs/FLUX.1-Kontext-Dev"

parser = argparse.ArgumentParser(description="Turn a picture into a render with a free image model on Hugging Face.")
parser.add_argument("--image", required=True, help="The picture to start from (.png or .jpg).")
parser.add_argument("--prompt", required=True, help="What to make of it, in words.")
parser.add_argument("--seed", type=int, help="0 to 2147483647. The same seed and prompt give (nearly) the same render. Default: a random one, written in the receipt.")
parser.add_argument("--steps", type=int, default=28, help="Model steps, 10 to 40 (default 28). Fewer is faster and rougher.")
parser.add_argument("--label", default="render", help="A few words for the file names (default 'render').")
parser.add_argument("--out", help="Where to save the render (default runs/<time>_render_<label>.png).")
parser.add_argument("--space", default=SPACE, help=f"The Hugging Face Space to use (default {SPACE}).")
args = parser.parse_args()

image = Path(args.image)
if not image.is_file() or image.suffix.lower() not in (".png", ".jpg", ".jpeg"):
    parser.error(f"no .png or .jpg picture at {image}")
if not args.prompt.strip():
    parser.error("the prompt is empty")
if args.seed is not None and not 0 <= args.seed <= 2147483647:
    parser.error("seed must be between 0 and 2147483647")
if not 10 <= args.steps <= 40:
    parser.error("steps must be between 10 and 40")

seed = args.seed if args.seed is not None else random.randint(0, 2147483647)
stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
label = "".join(c if c.isalnum() else "-" for c in args.label.lower()).strip("-") or "render"
runs = Path("runs")
runs.mkdir(exist_ok=True)
out = Path(args.out) if args.out else runs / f"{stamp}_render_{label}.png"

from gradio_client import Client, handle_file  # here, so --help works without it

print(f"Asking {args.space} (it may queue for a minute)...", flush=True)
try:
    client = Client(args.space, verbose=False)  # uses your Hugging Face login, if you have one
    result, used_seed = client.predict(input_image=handle_file(str(image)), prompt=args.prompt, seed=seed,
                                       randomize_seed=False, guidance_scale=2.5, steps=args.steps, api_name="/infer")
except Exception as e:  # the Space is asleep, busy, changed, or your free GPU time ran out
    text = str(e)
    if "quota" in text.lower():
        sys.exit("Refused: today's free GPU time on Hugging Face is used up. Sign in (uvx --from huggingface_hub hf auth login) "
                 "for more, or try again tomorrow.\n" + text)
    sys.exit(f"Refused: {args.space} didn't answer ({type(e).__name__}). It may be asleep, busy or changed. "
             f"Try again in a minute, or another Space with --space.\n{text}")

out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(result["path"] if isinstance(result, dict) else result, out)

receipt = runs / f"{stamp}_render_{label}.json"
receipt.write_text(json.dumps({
    "tool": "render", "time": stamp, "space": args.space, "image": str(image), "prompt": args.prompt,
    "seed": int(used_seed), "steps": args.steps, "render": str(out),
    "note": "Made by an image model. Nothing in it is measured.",
}, indent=2), encoding="utf-8")

print(f"Render: {out}")
print(f"Seed: {int(used_seed)}")
print(f"Receipt: {receipt}")
