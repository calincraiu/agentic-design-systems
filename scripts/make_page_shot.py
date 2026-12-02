# /// script
# requires-python = ">=3.10"
# ///
"""Takes the picture of the client page on Session 3's Part 3 slide: app/static/img/client-page.png.

    uv run scripts/make_page_shot.py

Copies the real page (kits/client-page/tools/client_page/) into a temporary folder with the reference
page.json (instructor/solutions/developer-workflow/), adds one sample developer project waiting at the
approve_brief gate, starts serve.py on it, and has Edge or Chrome take a screenshot without a window.
"""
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
REQUEST = {"client": "developer", "title": "River tower", "submitted": "2026-12-08T10:15:00", "by": "client",
           "answers": {"wish": "As many flats as the site will take, with river views from the upper floors, "
                               "and something people remember on the skyline. It has to make money.",
                       "floors_in_mind": 40, "matters_most": "River views"}}
STATUS = {"stage": "brief", "message": "The brief is ready for you to check.", "updated": "2026-12-08T10:21:00",
          "gate": {"id": "approve_brief", "question": "Has the brief understood you?",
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

**What we'll show you:** three options, each with a picture from the river, its floor area, number of flats,
height and profit on cost.
"""


def main():
    browser = next((b for b in BROWSERS if Path(b).exists()), None)
    if not browser:
        sys.exit("No Edge or Chrome found: install one, or take the screenshot by hand.")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:  # the browser may still hold its profile
        folder = Path(tmp)
        page = folder / "tools" / "client_page"
        page.mkdir(parents=True)
        for name in ("serve.py", "page.html"):
            shutil.copy(PAGE / name, page / name)
        shutil.copy(ROOT / "instructor" / "solutions" / "developer-workflow" / "page.json", page / "page.json")
        project = folder / "projects" / PROJECT
        project.mkdir(parents=True)
        (project / "request.json").write_text(json.dumps(REQUEST, indent=2), encoding="utf-8")
        (project / "status.json").write_text(json.dumps(STATUS, indent=2), encoding="utf-8")
        (project / "brief.md").write_text(BRIEF, encoding="utf-8")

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
            OUT.unlink(missing_ok=True)
            for mode in ("--headless=new", "--headless=old"):  # some Edge builds write nothing in the new mode
                subprocess.run([browser, mode, "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                                f"--user-data-dir={folder / 'browser'}", "--virtual-time-budget=3000",
                                "--window-size=1280,860", f"--screenshot={OUT}", url + "#" + PROJECT],
                               timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                for _ in range(50):
                    if OUT.exists():
                        break
                    time.sleep(0.1)
                if OUT.exists():
                    break
        finally:
            server.terminate()
            server.wait(timeout=10)
    if not OUT.exists():
        sys.exit(f"The browser saved no screenshot: try another browser ({browser} was used).")
    print("wrote", OUT.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
