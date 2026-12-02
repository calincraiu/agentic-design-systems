# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Writes a project's hand-off files that must have an exact shape: the request (when the client's words came
by chat), status.json, its open question (a gate) and the client's answers. A workflow calls it; nobody needs
to read it. The files and who writes each one: projects/README.md.

    uv run tools/project.py new --card developer --title "River tower" --answer wish="As many flats as..." --answer floors_in_mind=40
    uv run tools/project.py new --who "A hotel operator" --answer wish="..." --limit park_sun=2
    uv run tools/project.py status <project> options "Building option B (2 of 3)."
    uv run tools/project.py gate <project> approve_brief         (opens the question; then the workflow stops)
    uv run tools/project.py answer <project> approve_brief       (the client's answer, or "no answer yet")
    uv run tools/project.py decide <project> approve_brief yes --comment "..."   (only when the client answered by other means)

The questions and choices of each gate come from the studio's workflow's client.json
(.claude/skills/<workflow>/client.json), so the client page can always show them. A request from a card (--card)
takes who the client is and their limits from that card's preset in client.json. Answering a question again (after a "no") is a new round:
decisions/approve_brief-1.json, then decisions/approve_brief-2.json.

Plumbing: you don't need to read this to use it.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

FOLDER = Path.cwd()
STAGES = ("request", "brief", "options", "report", "done")
GATE_STAGE = {"approve_brief": "brief", "choose_option": "options", "approve_pack": "report"}
SLUG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,80}$")


def now():
    return datetime.now().isoformat(timespec="seconds")


def read_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def write_json(path, data):
    """Write the whole file at once (a temporary file, then a rename), so the page never reads half of it."""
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


def workflow_named(folder, name=None):
    """The workflow's client.json (written by /workflow-builder): the one named, or the only one. None if not found."""
    found = {}
    for spec in sorted(Path(folder).glob(".claude/skills/*/client.json")):
        data = read_json(spec, None)
        if isinstance(data, dict):
            found[spec.parent.name] = dict(data, workflow=spec.parent.name)
    if name:
        return found.get(name)
    return next(iter(found.values())) if len(found) == 1 else None


def project_path(folder, project):
    path = Path(folder) / "projects" / str(project)
    if not SLUG.match(str(project)) or not (path / "request.json").exists():
        sys.exit(f"No project '{project}' in projects/ (it needs a request.json).")
    return path


def set_status(path, stage, message, gate=None):
    if stage not in STAGES:
        sys.exit(f"The stage must be one of: {', '.join(STAGES)}.")
    write_json(path / "status.json", {"stage": stage, "message": message, "updated": now(), "gate": gate})


def make_gate(folder, path, gate_id):
    """The gate as status.json holds it: the question and choices from client.json, and its round."""
    name = (read_json(path / "request.json", {}) or {}).get("workflow")
    spec = workflow_named(folder, name)
    if not spec:
        sys.exit(f"No workflow '{name or '?'}' here: its .claude/skills/<workflow>/client.json is missing.")
    gate = next((g for g in spec.get("gates", []) if g.get("id") == gate_id), None)
    if not gate:
        sys.exit(f"'{gate_id}' isn't one of the gates in {spec['workflow']}/client.json.")
    choices = gate.get("choices")
    if choices == "options":  # one choice per option, labelled as in options.json
        options = read_json(path / "options.json", []) or []
        if not options:
            sys.exit("Write options.json before opening this gate: its choices are the options.")
        choices = [{"id": o["id"], "label": o.get("label") or o["id"]} for o in options]
    done = rounds(path, gate_id)
    return {"id": gate_id, "round": (done[-1][0] + 1) if done else 1, "question": gate["question"],
            "choices": choices, "comment": bool(gate.get("comment", True))}


def main():
    parser = argparse.ArgumentParser(description="Writes a project's status, gates and answers.")
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="A request that came by chat or email (the page writes its own).")
    new.add_argument("--card", default="", help="A card in clients/: who they are and their limits, from its preset.")
    new.add_argument("--who", default="", help="Who the client is, in a few words (if not a card, or to say more).")
    new.add_argument("--workflow", default="", help="Which workflow (default: the only one in this folder).")
    new.add_argument("--title", default="")
    new.add_argument("--answer", action="append", default=[], metavar="NAME=VALUE")
    new.add_argument("--limit", action="append", default=[], metavar="NAME=VALUE",
                     help="A limit the client set, by its name in client.json (overrides the card's).")
    status = sub.add_parser("status", help="Where the work is. Clears any open question.")
    status.add_argument("project")
    status.add_argument("stage", choices=STAGES)
    status.add_argument("message")
    gate = sub.add_parser("gate", help="Open a question for the client. Then the workflow stops.")
    gate.add_argument("project")
    gate.add_argument("gate")
    answer = sub.add_parser("answer", help="The client's answer to a gate, if they have given it.")
    answer.add_argument("project")
    answer.add_argument("gate")
    decide = sub.add_parser("decide", help="Record an answer the client gave by other means (chat, phone).")
    decide.add_argument("project")
    decide.add_argument("gate")
    decide.add_argument("choice")
    decide.add_argument("--comment", default="")
    args = parser.parse_args()

    if args.command == "new":
        spec = workflow_named(FOLDER, args.workflow or None)
        if not spec:
            sys.exit("Which workflow? Give --workflow <name> (a folder in .claude/skills/ with a client.json).")

        def pairs(given):
            found = {}
            for pair in given:
                name, _, value = (part.strip() for part in pair.partition("="))
                number = re.fullmatch(r"-?\d+(\.\d+)?", value)
                found[name] = (float(value) if number[1] else int(value)) if number else value
            return found

        answers, limits = pairs(args.answer), {}
        preset = next((p for p in spec.get("presets", []) if p.get("card") == args.card), None)
        if args.card and not preset:
            sys.exit(f"No preset for the card '{args.card}' in {spec['workflow']}/client.json.")
        if preset:
            limits.update(preset.get("limits", {}))
        limits.update(pairs(args.limit))
        menu = {m.get("name") for m in spec.get("limits", [])}
        if set(limits) - menu:
            sys.exit(f"Not a limit in client.json: {', '.join(sorted(set(limits) - menu))}. "
                     f"The limits are: {', '.join(sorted(menu))}.")
        who = args.who.strip() or (preset or {}).get("who", "")
        if not who:
            sys.exit("Say who the client is: --card <card> or --who \"...\"")
        if not str(answers.get("wish", "")).strip():
            sys.exit("Give the client's words: --answer wish=\"...\"")
        title = args.title.strip() or " ".join(str(answers["wish"]).split()[:4])
        slug = make_slug(args.card or who, title)
        path, n = FOLDER / "projects" / slug, 2
        while path.exists():
            path, n = FOLDER / "projects" / f"{slug}-{n}", n + 1
        write_json(path / "request.json", {"client": who, "card": args.card or None, "workflow": spec["workflow"],
                                           "title": title, "answers": answers, "limits": limits,
                                           "submitted": now(), "by": "designer"})
        set_status(path, "request", "Reading your request.")
        print(f"Project: {path.name}")
        return

    path = project_path(FOLDER, args.project)
    if args.command == "status":
        set_status(path, args.stage, args.message)
        print(f"{path.name}: {args.stage}. {args.message}")
    elif args.command == "gate":
        g = make_gate(FOLDER, path, args.gate)
        set_status(path, GATE_STAGE.get(args.gate, (read_json(path / "status.json", {}) or {}).get("stage", "brief")),
                   f"Waiting for your answer: {g['question']}", gate=g)
        print(f"Waiting for the client on {args.gate} (round {g['round']}). Stop here.")
    elif args.command == "answer":
        done = rounds(path, args.gate)
        asked = (read_json(path / "status.json", {}) or {}).get("gate") or {}
        if not done or (asked.get("id") == args.gate and done[-1][0] < asked.get("round", 1)):
            print(f"No answer yet to {args.gate}: the client hasn't answered.")
            return
        number, d = done[-1]
        comment = f' Comment: "{d["comment"]}"' if d.get("comment") else ""
        print(f"{args.gate}, round {number}: {d.get('choice')} (by {d.get('by')}, {d.get('time')}).{comment}")
    elif args.command == "decide":
        g = open_gate(path)
        if not g or g["id"] != args.gate:
            sys.exit(f"{args.gate} isn't the open question in {path.name}.")
        if args.choice not in [c["id"] for c in g["choices"]]:
            sys.exit(f"'{args.choice}' isn't one of: {', '.join(c['id'] for c in g['choices'])}.")
        write_json(path / "decisions" / f"{args.gate}-{g['round']}.json",
                   {"gate": args.gate, "round": g["round"], "choice": args.choice, "comment": args.comment,
                    "by": "designer", "time": now()})
        print(f"Recorded: {args.gate}, round {g['round']}: {args.choice} (by the designer).")


if __name__ == "__main__":
    main()
