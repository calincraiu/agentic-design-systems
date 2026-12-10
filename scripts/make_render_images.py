"""Session 4's three renders of the same picture with three seeds: app/static/img/dumbo-render-seed-<n>.png.

  uv run scripts/make_render_images.py

Runs the render kit's own tool (kits/render/tools/render.py) on app/static/img/dumbo-river.png, with the prompt
on slide 'A render, from the massing', seeds 1 to 3. It needs the internet and uses the free Space's quota
(about 40 s each), so the pictures are committed and this is only how to make them again. Receipts go to runs/.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "kits" / "render" / "tools" / "render.py"
IMG = ROOT / "app" / "static" / "img"
PROMPT = ("Turn this white massing model into a photograph at dusk: brick and glass facades, warm lit windows, "
          "the river in front. Keep every building's shape and height exactly.")

for seed in (1, 2, 3):
    out = IMG / f"dumbo-render-seed-{seed}.png"
    print(f"Seed {seed} -> {out.relative_to(ROOT)}", flush=True)
    subprocess.run(["uv", "run", "-q", str(TOOL), "--image", str(IMG / "dumbo-river.png"), "--prompt", PROMPT,
                    "--seed", str(seed), "--label", f"seed {seed}", "--out", str(out)], cwd=ROOT, check=True)
print("Done.", file=sys.stderr)
