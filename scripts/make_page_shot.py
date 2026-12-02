# /// script
# requires-python = ">=3.10"
# ///
"""Takes the picture of the client page on Session 3's Part 3 slide: app/static/img/client-page.png.

    uv run scripts/make_page_shot.py
    uv run scripts/make_page_shot.py --at options --out <file.png>    (to check the page in another state:
                                                                       home, form, brief or options)

Copies the real page (kits/client-page/tools/client_page/) and the client cards into a temporary folder with
the reference studio workflow's client.json (instructor/solutions/dumbo-workflow/), adds one sample
project from the developer's card waiting at the approve_brief gate and an open studio, starts serve.py on it, and has Edge or
Chrome take a screenshot without a window. The DUMBO site's plan comes along, as it does in a student's folder.
`--at options` moves the sample on to the choose_option gate, with three options pictured by the slides' towers.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "kits" / "client-page" / "tools" / "client_page"
OUT = ROOT / "app" / "static" / "img" / "client-page.png"
PORT = 8797
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]

PROJECT = "20261208-1015-developer-river-tower"
REQUEST = {"client": "Dana Reyes, development director", "card": "developer", "workflow": "dumbo-workflow",
           "title": "River tower", "submitted": "2026-12-08T10:15:00", "by": "client",
           "limits": {"profit_on_cost": 20, "beyond_plot": 0},
           "answers": {"wish": "As many flats as the site will take, with river views from the upper floors, "
                               "and something people remember on the skyline. It has to make money.",
                       "floors_in_mind": 40, "matters_most": "On the skyline"}}
STATUS = {"stage": "brief", "message": "Waiting for your answer: Has the brief understood you, and are these the right limits?", "updated": "2026-12-08T10:21:00",
          "gate": {"id": "approve_brief", "round": 1, "question": "Has the brief understood you, and are these the right limits?",
                   "choices": [{"id": "yes", "label": "Yes, go ahead"}, {"id": "no", "label": "No, change it"}],
                   "comment": True}}
BRIEF = """# Brief: a river tower on Plymouth Street

**What you asked for:** as many flats as the site will take, river views from the upper floors, a building
people remember on the skyline, and a scheme that makes money.

**How we read it**

- *As many flats as the site will take*: the most floor area the plot allows. The lot is narrow (about 21 m
  in the middle), so height does most of the work.
- *River views from the upper floors*: towers tall enough to clear the warehouses between the plot and the river.
- *On the skyline*: at least one option well above the Clocktower, the tallest neighbour at 81 m.
- *It has to make money*: every option must reach 20 % profit on cost, with your own figures.

**Your limits**

| Limit | | Why | |
|---|---|---|---|
| Profit on cost | at least 20 % | Below that, the bank won't lend | you set this |
| Beyond the plot | at most 0 m | You own the plot, not the street | you set this |

**What we'll show you:** three options, each with a picture from the river, its floor area, number of flats,
height and profit on cost.
"""
IMG = ROOT / "app" / "static" / "img"
OPTIONS = [  # (id, label, idea, picture, floors, area, height, profit): real towers, measured with the kits' tools
    ("A", "A: quiet slab", "Twenty floors, lined up with Plymouth Street: the plainest block the lot takes.",
     "floors-20.png", 20, 8160.0, 70.0, 13.2),
    ("B", "B: river landmark", "Forty floors on a four-storey podium, its corners rounded so it reads slim from the river.",
     "developer-40-floors-on-a-podium.png", 40, 22724.1, 154.0, 60.4),
    ("C", "C: stepped terraces", "Sixteen floors on a two-storey podium: lower, with a public roof on the podium.",
     "neighbours-16-floors-on-a-podium.png", 16, 10040.2, 63.0, 23.8),
]


def sample_options(project):
    """Move the sample project on to the choose_option gate: three options, each with two pictures."""
    images = project / "images"
    images.mkdir()
    found = []
    for id, label, idea, picture, floors, area, height, profit in OPTIONS:
        shutil.copy(IMG / picture, images / f"{id}-from-the-river.png")
        shutil.copy(IMG / "dumbo-river.png", images / f"{id}-aerial.png")
        found.append({"id": id, "label": label, "idea": idea, "run": label.replace(": ", "-").replace(" ", "-"),
                      "inputs": {"floors": floors},
                      "results": [{"name": "Floor area", "value": area, "unit": "m²"},
                                  {"name": "Height", "value": height, "unit": "m"},
                                  {"name": "Profit on cost", "value": profit, "unit": "%", "limit": "≥ 20",
                                   "pass": profit >= 20},
                                  {"name": "Beyond the plot", "value": 0, "unit": "m", "limit": "≤ 0", "pass": True}],
                      "images": [f"images/{id}-from-the-river.png", f"images/{id}-aerial.png"]})
    (project / "options.json").write_text(json.dumps(found, indent=2, ensure_ascii=False), encoding="utf-8")
    (project / "decisions").mkdir()
    (project / "decisions" / "approve_brief-1.json").write_text(json.dumps(
        {"gate": "approve_brief", "round": 1, "choice": "yes", "comment": "", "by": "client",
         "time": "2026-12-08T10:30:00"}), encoding="utf-8")
    status = {"stage": "options", "message": "Waiting for your answer: Which option should go forward?",
              "updated": "2026-12-08T10:52:00",
              "gate": {"id": "choose_option", "round": 1, "question": "Which option should go forward?",
                       "choices": [{"id": o["id"], "label": o["label"]} for o in found], "comment": True}}
    (project / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Take a picture of the client page.")
    parser.add_argument("--at", choices=("home", "form", "brief", "options"), default="brief",
                        help="Which state of the page to take (default: brief, the slide's).")
    parser.add_argument("--out", type=Path, default=OUT, help="Where to save it (default: the slide's picture).")
    parser.add_argument("--height", type=int, default=860, help="Window height in pixels (default 860).")
    args = parser.parse_args()
    out = args.out.resolve()
    browser = next((b for b in BROWSERS if Path(b).exists()), None)
    if not browser:
        sys.exit("No Edge or Chrome found: install one, or take the screenshot by hand.")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:  # the browser may still hold its profile
        folder = Path(tmp)
        page = folder / "tools" / "client_page"
        page.mkdir(parents=True)
        for name in ("serve.py", "page.html"):
            shutil.copy(PAGE / name, page / name)
        skill = folder / ".claude" / "skills" / "dumbo-workflow"
        skill.mkdir(parents=True)
        shutil.copy(ROOT / "instructor" / "solutions" / "dumbo-workflow" / "client.json", skill / "client.json")
        shutil.copytree(ROOT / "kits" / "workflow" / "clients", folder / "clients")
        project = folder / "projects" / PROJECT
        project.mkdir(parents=True)
        (project / "request.json").write_text(json.dumps(REQUEST, indent=2), encoding="utf-8")
        (project / "status.json").write_text(json.dumps(STATUS, indent=2), encoding="utf-8")
        (project / "brief.md").write_text(BRIEF, encoding="utf-8")
        if args.at == "options":
            sample_options(project)
        shutil.copytree(ROOT / "kits" / "dumbo" / "site", folder / "site",
                        ignore=shutil.ignore_patterns("*.3dm"))  # the plan and its notes: the page needs no 3dm
        (folder / "projects" / ".studio.json").write_text(json.dumps({"state": "waiting"}), encoding="utf-8")

        server = subprocess.Popen([sys.executable, str(page / "serve.py"), "--port", str(PORT), "--no-browser",
                                   "--folder", str(folder)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            url = f"http://127.0.0.1:{PORT}/"
            for _ in range(50):
                try:
                    urllib.request.urlopen(url, timeout=1)
                    break
                except OSError:
                    time.sleep(0.1)
            out.unlink(missing_ok=True)
            anchor = {"home": "", "form": "#new"}.get(args.at, "#" + PROJECT)
            for mode in ("--headless=new", "--headless=old"):  # some Edge builds write nothing in the new mode
                subprocess.run([browser, mode, "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                                f"--user-data-dir={folder / 'browser'}", "--virtual-time-budget=3000",
                                f"--window-size=1280,{args.height}", f"--screenshot={out}", url + anchor],
                               timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                for _ in range(50):
                    if out.exists():
                        break
                    time.sleep(0.1)
                if out.exists():
                    break
        finally:
            server.terminate()
            server.wait(timeout=10)
    if not out.exists():
        sys.exit(f"The browser saved no screenshot: try another browser ({browser} was used).")
    print("wrote", out.relative_to(ROOT).as_posix() if ROOT in out.parents else out)


if __name__ == "__main__":
    main()
