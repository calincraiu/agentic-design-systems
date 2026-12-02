# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The client page: a small web server for your client, on this computer only.

    uv run tools/client_page/serve.py              (then open http://127.0.0.1:8790)
    uv run tools/client_page/serve.py --port 8791 --no-browser

It shows page.html (next to this file), configured by page.json, and lets the client:
  - send a request: writes projects/<project>/request.json
  - answer an open question (a gate): writes projects/<project>/decisions/<gate>.json
and shows whatever the workflow has written in the project folder. It never runs Claude or any tool:
the designer does that. The files and who writes each one: projects/README.md.

Plumbing: you don't need to read this to use it. Everything it knows is on disk, so stopping and starting
it loses nothing.
"""
import argparse
import json
import os
import re
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent
SLUG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,80}$")
FILES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".pdf": "application/pdf"}
DEFAULT_PAGE = {"title": "Design studies", "client": "client", "client_name": "", "intro": "",
                "fields": [{"name": "wish", "question": "What would you like here? In your own words.",
                            "type": "text"}]}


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


def project_dir(folder, project):
    if not SLUG.match(project or ""):
        return None
    path = Path(folder) / "projects" / project
    return path if path.is_dir() else None


def list_projects(folder):
    found = []
    for path in sorted((Path(folder) / "projects").glob("*/request.json"), reverse=True):
        request, status = read_json(path, {}), read_json(path.parent / "status.json", {})
        found.append({"project": path.parent.name, "title": request.get("title", path.parent.name),
                      "client": request.get("client"), "submitted": request.get("submitted"),
                      "stage": status.get("stage", "request"), "waiting": bool(open_gate(path.parent))})
    return found


def open_gate(path):
    """The gate the client must answer now, or None."""
    gate = (read_json(path / "status.json", {}) or {}).get("gate")
    if not gate or not gate.get("id") or (path / "decisions" / f"{gate['id']}.json").exists():
        return None
    return gate


def project_state(folder, project):
    path = project_dir(folder, project)
    if not path:
        return None
    text = {name: (path / name).read_text(encoding="utf-8") if (path / name).exists() else None
            for name in ("brief.md", "report.md")}
    images = sorted(p.relative_to(path).as_posix() for p in path.glob("images/*") if p.suffix.lower() in FILES)
    files = [p for p in path.rglob("*") if p.is_file()]
    return {"project": project,
            "request": read_json(path / "request.json", {}),
            "status": read_json(path / "status.json", {"stage": "request", "gate": None,
                                                         "message": "Waiting for the designer to start."}),
            "open_gate": open_gate(path),
            "decisions": {p.stem: read_json(p, {}) for p in sorted(path.glob("decisions/*.json"))},
            "brief": text["brief.md"], "report": text["report.md"],
            "options": read_json(path / "options.json", []),
            "images": images, "pack": (path / "pack.pdf").exists(),
            "version": max((p.stat().st_mtime for p in files), default=0)}


def write_request(folder, client, title, answers, when=None):
    """A new request from the client. Returns (status code, reply)."""
    if not isinstance(answers, dict) or not str(answers.get("wish", "")).strip():
        return 400, {"error": "Please say what you would like (the first question)."}
    title = str(title or "").strip() or "Request"
    when = when or datetime.now()
    slug = make_slug(client, title, when)
    path, n = Path(folder) / "projects" / slug, 2
    while path.exists():
        path, n = Path(folder) / "projects" / f"{slug}-{n}", n + 1
    write_json(path / "request.json", {"client": client, "title": title, "answers": answers,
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
    if choice not in [c.get("id") for c in open_now.get("choices", [])]:
        return 400, {"error": f"'{choice}' isn't one of the choices."}
    write_json(path / "decisions" / f"{gate}.json", {"gate": gate, "choice": choice, "comment": str(comment or ""),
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

    def page(self):
        config = read_json(HERE / "page.json", None) or DEFAULT_PAGE
        return dict(DEFAULT_PAGE, **config)

    def do_GET(self):
        parts = [unquote(p) for p in urlparse(self.path).path.strip("/").split("/") if p]
        if not parts:
            return self.reply(200, (HERE / "page.html").read_bytes(), "text/html; charset=utf-8")
        if parts == ["page.json"]:
            return self.reply(200, self.page())
        if parts == ["api", "projects"]:
            return self.reply(200, list_projects(self.folder))
        if len(parts) == 3 and parts[:2] == ["api", "projects"]:
            state = project_state(self.folder, parts[2])
            return self.reply(200, state) if state else self.reply(404, {"error": "No such project."})
        if len(parts) >= 3 and parts[0] == "files":
            base = project_dir(self.folder, parts[1])
            target = (base / Path(*parts[2:])).resolve() if base else None
            if target and target.is_relative_to(base.resolve()) and target.is_file() \
                    and target.suffix.lower() in FILES:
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
            return self.reply(*write_request(self.folder, self.page()["client"], body.get("title"), body.get("answers")))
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
