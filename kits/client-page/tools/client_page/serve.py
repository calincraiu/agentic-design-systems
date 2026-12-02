# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The client page: a small web server for your clients, on this computer only.

    uv run tools/client_page/serve.py              (then open http://127.0.0.1:8790)
    uv run tools/client_page/serve.py --port 8791 --no-browser

It shows page.html (next to this file) and lets a client, whoever they are:
  - say who they are (or start from one of the cards in clients/, which fills in their words and limits)
  - send a request, with the questions and the limits in the studio's workflow's client.json: writes
    projects/<project>/request.json
  - answer an open question (a gate): writes projects/<project>/decisions/<gate>-<round>.json
and shows whatever the workflow has written in the project folder, and whether the studio (the Claude session
that runs the workflows, started by /client-page) is open. It never runs Claude or any tool: the studio does
that, when wait.py tells it there is something to do. The files and who writes each one: projects/README.md.

Plumbing: you don't need to read this to use it. Everything it knows is on disk, so stopping and starting
it loses nothing.
"""
import argparse
import json
import os
import re
import time
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent
SLUG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,80}$")
FILES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
         ".pdf": "application/pdf"}
SITE_PLANS = ("plan.svg", "plan.png")  # in site/: the plan the page shows before anyone has asked for anything
STUDIO = ".studio.json"  # written by wait.py: is the studio waiting, working, or closed?
WAITING_FRESH = 20  # seconds: wait.py writes it every 2 s while it waits
WORKING_FRESH = 45 * 60  # a workflow step (three options, built and measured) takes up to about 15 minutes


def now():
    return datetime.now().isoformat(timespec="seconds")


def read_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):  # missing, or half-written: try again on the next poll
        return default


def write_json(path, data):
    """Write the whole file at once (a temporary file, then a rename), so a reader never sees half of it."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(temporary, path)


def make_slug(client, title, when=None):
    """20261208-1015-developer-river-tower"""
    when = when or datetime.now()
    words = re.sub(r"[^a-z0-9]+", "-", f"{client} {title}".lower()).strip("-")[:40].strip("-")
    return f"{when:%Y%m%d-%H%M}-{words or 'request'}"


# --- The studio's workflow (its client.json) and the client cards ---

def workflows(folder):
    """{workflow name: its client.json}, from .claude/skills/*/client.json (written by /workflow-builder)."""
    found = {}
    for spec in sorted(Path(folder).glob(".claude/skills/*/client.json")):
        data = read_json(spec, None)
        if isinstance(data, dict) and data.get("fields"):
            found[spec.parent.name] = dict(data, workflow=spec.parent.name)
    return found


def workflow_of(found, request):
    """The workflow a request names, or the only one there is."""
    name = (request or {}).get("workflow")
    if name:
        return found.get(name)
    return next(iter(found.values())) if len(found) == 1 else None


def read_card(path):
    """The few things the page shows from a client card: who it is, and their words."""
    text = Path(path).read_text(encoding="utf-8")
    title = re.search(r"^# Client:\s*(.+)$", text, re.M)
    name = re.search(r"^\*\*(.+?)\*\*", text, re.M)
    words = re.search(r"^## In their words\s*\n((?:>.*\n?)+)", text, re.M)
    quote = " ".join(line.lstrip(">").strip() for line in words[1].splitlines()).strip().strip('"“”') if words else ""
    return {"card": Path(path).stem, "label": title[1].strip() if title else Path(path).stem,
            "client_name": name[1].strip() if name else "", "words": quote}


def cards(folder):
    return {p.stem: read_card(p) for p in sorted((Path(folder) / "clients").glob("*.md"))}


def site_plan(folder):
    """The site's plan, as the page asks for it ("/site/plan.svg"), or None if site/ has none."""
    found = next((name for name in SITE_PLANS if (Path(folder) / "site" / name).is_file()), None)
    return f"/site/{found}" if found else None


def studio_info(folder):
    """What the page needs to make a request form: the workflows, the cards, the site's plan, and whether the
    studio is open."""
    return {"workflows": [{k: spec.get(k) for k in ("workflow", "title", "intro", "site", "fields", "limits",
                                                    "presets")}
                          for spec in workflows(folder).values()],
            "cards": list(cards(folder).values()), "site_plan": site_plan(folder), "studio": studio_state(folder)}


# --- Projects ---

def project_dir(folder, project):
    if not SLUG.match(project or ""):
        return None
    path = Path(folder) / "projects" / project
    return path if path.is_dir() else None


def rounds(path, gate):
    """The answered rounds of one gate, in order: [(1, decision), (2, decision), ...]."""
    found = []
    for file in (path / "decisions").glob(f"{gate}-*.json"):
        number = file.stem[len(gate) + 1:]
        if number.isdigit():
            found.append((int(number), read_json(file, {})))
    return sorted(found, key=lambda pair: pair[0])


def open_gate(path):
    """The question the client must answer now, or None (no question, or this round is answered)."""
    gate = (read_json(path / "status.json", {}) or {}).get("gate")
    if not gate or not gate.get("id"):
        return None
    if (path / "decisions" / f"{gate['id']}-{gate.get('round', 1)}.json").exists():
        return None
    return gate


def studio_state(folder, clock=None):
    """{"open": True or False, "state": "waiting" or "working", "project": ...} from wait.py's heartbeat."""
    path = Path(folder) / "projects" / STUDIO
    beat = read_json(path, None)
    if not isinstance(beat, dict):
        return {"open": False, "state": None, "project": None}
    age = (clock or time.time()) - path.stat().st_mtime
    fresh = age < (WORKING_FRESH if beat.get("state") == "working" else WAITING_FRESH)
    return {"open": fresh, "state": beat.get("state"), "project": beat.get("project")}


def list_projects(folder):
    found = []
    for path in sorted((Path(folder) / "projects").glob("*/request.json"), reverse=True):
        request, status = read_json(path, {}) or {}, read_json(path.parent / "status.json", {}) or {}
        found.append({"project": path.parent.name, "title": request.get("title", path.parent.name),
                      "client": request.get("client"), "card": request.get("card"),
                      "submitted": request.get("submitted"), "stage": status.get("stage", "request"),
                      "waiting": bool(open_gate(path.parent))})
    return found


def project_state(folder, project):
    path = project_dir(folder, project)
    if not path:
        return None
    text = {name: (path / name).read_text(encoding="utf-8") if (path / name).exists() else None
            for name in ("brief.md", "report.md")}
    images = sorted(p.relative_to(path).as_posix() for p in path.glob("images/*") if p.suffix.lower() in FILES)
    files = [p for p in path.rglob("*") if p.is_file()]
    status = read_json(path / "status.json", None)
    history = sorted((read_json(p, {}) or {} for p in path.glob("decisions/*.json")), key=lambda d: str(d.get("time")))
    latest = {}
    for d in history:  # the newest answer to each gate
        latest[d.get("gate")] = d
    request = read_json(path / "request.json", {}) or {}
    asked = (status or {}).get("gate")
    spec = workflow_of(workflows(folder), request) or {}
    return {"project": project, "request": request,
            "form": {k: spec.get(k) for k in ("workflow", "title", "fields", "limits")},
            "status": status, "open_gate": open_gate(path),
            "answered": bool(asked and asked.get("id") and not open_gate(path)),
            "decisions": latest, "history": history,
            "brief": text["brief.md"], "report": text["report.md"],
            "options": read_json(path / "options.json", []), "images": images,
            "pack": (path / "pack.pdf").exists(), "studio": studio_state(folder),
            "version": max((p.stat().st_mtime for p in files), default=0)}


def check_answers(fields, answers):
    """The page's own check, again here: a number in its range, a choice from its list. Returns (clean, error)."""
    if not isinstance(answers, dict):
        return None, "No answers."
    clean = {}
    for f in fields or []:
        value = answers.get(f.get("name"))
        if value is None or str(value).strip() == "":
            continue
        if f.get("type") == "number":
            try:
                number = float(value)
            except (TypeError, ValueError):
                return None, f"“{f['question']}” needs a number."
            low, high, step = f.get("min"), f.get("max"), f.get("step")
            if (low is not None and number < low) or (high is not None and number > high):
                return None, f"“{f['question']}”: from {low} to {high}."
            if step and float(step).is_integer() and not number.is_integer():
                return None, f"“{f['question']}”: a whole number, please."
            clean[f["name"]] = int(number) if number.is_integer() else number
        elif f.get("type") == "choice":
            if value not in (f.get("choices") or []):
                return None, f"“{f['question']}”: pick one of the choices."
            clean[f["name"]] = value
        else:
            clean[f["name"]] = str(value).strip()[:4000]
    if not clean.get("wish"):
        return None, "Please say what you would like (the first question)."
    return clean, None


def check_limits(menu, limits):
    """The client's limits: each one on the workflow's menu, a number in its range. Returns (clean, error)."""
    if limits is None:
        return {}, None
    if not isinstance(limits, dict):
        return None, "No limits."
    known, clean = {m.get("name"): m for m in menu or []}, {}
    for name, value in limits.items():
        if value is None or str(value).strip() == "":
            continue
        m = known.get(name)
        if not m:
            return None, f"'{name}' isn't one of the limits this studio measures."
        try:
            number = float(value)
        except (TypeError, ValueError):
            return None, f"“{m.get('label', name)}” needs a number."
        low, high = m.get("min"), m.get("max")
        if (low is not None and number < low) or (high is not None and number > high):
            return None, f"“{m.get('label', name)}”: from {low} to {high}."
        clean[name] = int(number) if number.is_integer() else number
    return clean, None


def served_file(base, parts):
    """A picture or PDF under `base`, from the parts of its address, or None: nothing outside `base`, and only the
    kinds of file in FILES."""
    if not base or not parts:
        return None
    base = Path(base).resolve()
    target = (base / Path(*parts)).resolve()
    if target.is_relative_to(base) and target.is_file() and target.suffix.lower() in FILES:
        return target
    return None


def write_request(folder, workflow, who, card, title, answers, limits=None, when=None):
    """A new request from a client, whoever they are. Returns (status code, reply)."""
    spec = workflow_of(workflows(folder), {"workflow": workflow})
    if not spec:
        return 409, {"error": "The studio has no workflow yet: the designer makes one with /workflow-builder."}
    who = " ".join(str(who or "").split())[:120]
    if not who:
        return 400, {"error": "Please say who you are."}
    card = str(card or "").strip() or None
    if card and card not in cards(folder):
        return 400, {"error": f"There's no card '{card}'."}
    clean, error = check_answers(spec.get("fields") or [{"name": "wish", "type": "text"}], answers)
    if error:
        return 400, {"error": error}
    chosen, error = check_limits(spec.get("limits"), limits)
    if error:
        return 400, {"error": error}
    title = str(title or "").strip()[:80] or " ".join(clean["wish"].split()[:4])
    when = when or datetime.now()
    slug = make_slug(card or who, title, when)
    path, n = Path(folder) / "projects" / slug, 2
    while path.exists():
        path, n = Path(folder) / "projects" / f"{slug}-{n}", n + 1
    write_json(path / "request.json", {"client": who, "card": card, "workflow": spec["workflow"], "title": title,
                                       "answers": clean, "limits": chosen,
                                       "submitted": when.isoformat(timespec="seconds"), "by": "client"})
    return 201, {"project": path.name}


def write_decision(folder, project, gate, choice, comment=""):
    """The client's answer to the open gate. Returns (status code, reply)."""
    path = project_dir(folder, project)
    if not path:
        return 404, {"error": "No such project."}
    open_now = open_gate(path)
    if not open_now or open_now.get("id") != gate:
        return 409, {"error": "That question isn't open any more. The page will refresh."}
    if choice not in [c.get("id") for c in open_now.get("choices", []) if isinstance(c, dict)]:
        return 400, {"error": f"'{choice}' isn't one of the choices."}
    number = open_now.get("round", 1)
    write_json(path / "decisions" / f"{gate}-{number}.json",
               {"gate": gate, "round": number, "choice": choice, "comment": str(comment or "")[:2000],
                "by": "client", "time": now()})
    return 201, {"ok": True}


class Handler(BaseHTTPRequestHandler):
    folder = Path.cwd()

    def log_message(self, *args):  # quiet: one line per request is noise in a terminal
        pass

    def reply(self, code, body, kind="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parts = [unquote(p) for p in urlparse(self.path).path.strip("/").split("/") if p]
        if not parts:
            return self.reply(200, (HERE / "page.html").read_bytes(), "text/html; charset=utf-8")
        if parts == ["api", "studio"]:
            return self.reply(200, studio_info(self.folder))
        if parts == ["api", "projects"]:
            return self.reply(200, list_projects(self.folder))
        if len(parts) == 3 and parts[:2] == ["api", "projects"]:
            state = project_state(self.folder, parts[2])
            return self.reply(200, state) if state else self.reply(404, {"error": "No such project."})
        target = None
        if len(parts) >= 3 and parts[0] == "files":
            target = served_file(project_dir(self.folder, parts[1]), parts[2:])
        elif len(parts) >= 2 and parts[0] == "site":
            target = served_file(self.folder / "site", parts[1:])
        if target:
            return self.reply(200, target.read_bytes(), FILES[target.suffix.lower()])
        return self.reply(404, {"error": "Not found."})

    def do_POST(self):
        parts = [unquote(p) for p in urlparse(self.path).path.strip("/").split("/") if p]
        length = int(self.headers.get("Content-Length") or 0)
        if length > 64_000:
            return self.reply(413, {"error": "Too long."})
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            return self.reply(400, {"error": "Not JSON."})
        if parts == ["api", "projects"]:
            return self.reply(*write_request(self.folder, body.get("workflow"), body.get("client"), body.get("card"),
                                             body.get("title"), body.get("answers"), body.get("limits")))
        if len(parts) == 4 and parts[:2] == ["api", "projects"] and parts[3] == "decisions":
            return self.reply(*write_decision(self.folder, parts[2], body.get("gate"), body.get("choice"),
                                              body.get("comment")))
        return self.reply(404, {"error": "Not found."})


def main():
    parser = argparse.ArgumentParser(description="The client page, on this computer only.")
    parser.add_argument("--port", type=int, default=8790, help="Port (default 8790).")
    parser.add_argument("--folder", default=".", help="The folder whose projects/ to show (default: this one).")
    parser.add_argument("--no-browser", action="store_true", help="Don't open the browser.")
    args = parser.parse_args()
    Handler.folder = Path(args.folder).resolve()
    (Handler.folder / "projects").mkdir(exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}"
    print(f"Client page: {url}  (showing {Handler.folder / 'projects'}; press Ctrl+C to stop)", flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
