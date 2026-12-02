# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The studio's doorbell: waits until a client needs something, then says what to do.

    uv run tools/client_page/wait.py              (waits up to 100 seconds)

It looks at projects/ every 2 seconds and stops at the first of these, oldest first:
  - start:    a request with no status.json yet (nobody has started it)
  - continue: the client has answered the open question (decisions/<gate>-<round>.json exists)
  - resume:   a request from the page whose work stopped between two questions (no question open, not done,
              untouched for 2 minutes): the studio was closed, or something was missing, such as Rhino
It prints the project, the workflow it names and what to do. If nothing comes, it says so: run it again.
While it waits it writes projects/.studio.json, so the client page knows the studio is open.

Everything it knows is on disk, so the studio can be closed and opened again without losing anything.
Plumbing: you don't need to read this to use it.
"""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serve import STUDIO, now, open_gate, read_json, rounds, workflow_of, workflows, write_json  # noqa: E402

RESUME_AFTER = 120  # seconds without a change before unfinished work counts as stopped


def jobs(folder, clock=None):
    """Everything waiting for the studio, most urgent first: [(kind, project, workflow, detail), ...]."""
    clock = clock or time.time()
    built = workflows(folder)
    urgent, stopped = [], []
    for request_file in (Path(folder) / "projects").glob("*/request.json"):
        path = request_file.parent
        request = read_json(request_file, {}) or {}
        spec = workflow_of(built, request)
        if not spec:
            continue  # the workflow it names isn't in this folder
        status_file = path / "status.json"
        status = read_json(status_file, None)
        if status is None:
            urgent.append((str(request.get("submitted", "")), ("start", path.name, spec["workflow"], "")))
            continue
        gate = status.get("gate")
        if gate and gate.get("id"):
            if not open_gate(path):  # asked, and this round is answered
                answer = dict(rounds(path, gate["id"])).get(gate.get("round", 1), {})
                comment = f' Comment: "{answer["comment"]}"' if answer.get("comment") else ""
                detail = f"The client answered {gate['id']} (round {gate.get('round', 1)}): {answer.get('choice')}.{comment}"
                urgent.append((str(answer.get("time", "")), ("continue", path.name, spec["workflow"], detail)))
        elif status.get("stage") != "done" and request.get("by") == "client" \
                and clock - status_file.stat().st_mtime > RESUME_AFTER:  # a run from the chat stays the designer's
            stopped.append((status_file.stat().st_mtime, ("resume", path.name, spec["workflow"],
                                                          f"It stopped at: {status.get('message', '')}")))
    first = lambda pair: pair[0]  # noqa: E731  oldest first; ties keep the folder order
    return [job for _, job in sorted(urgent, key=first)] + [job for _, job in sorted(stopped, key=first)]


WHAT_TO_DO = {
    "start": "Run {w} for this project from step 1, until its first gate.",
    "continue": "Run {w} for this project from \"Continuing after a gate\", until its next gate or the end.",
    "resume": "Run {w} for this project from where its files show it stopped, until its next gate or the end.",
}


def main():
    parser = argparse.ArgumentParser(description="Wait until a client needs something.")
    parser.add_argument("--seconds", type=int, default=100, help="How long to wait (default 100).")
    parser.add_argument("--folder", default=".", help="The folder whose projects/ to watch (default: this one).")
    args = parser.parse_args()
    folder = Path(args.folder).resolve()
    beat = folder / "projects" / STUDIO
    end = time.time() + args.seconds
    while True:
        found = jobs(folder)
        if found:
            kind, project, workflow, detail = found[0]
            write_json(beat, {"state": "working", "project": project, "time": now()})
            print(f"Next: {kind} projects/{project}")
            print(f"Workflow: /{workflow} (.claude/skills/{workflow}/SKILL.md)")
            if detail:
                print(detail)
            print(WHAT_TO_DO[kind].format(w=f"/{workflow}"))
            if len(found) > 1:
                print(f"After that, {len(found) - 1} more waiting.")
            print("Then run wait.py again.")
            return
        write_json(beat, {"state": "waiting", "project": None, "time": now()})
        if time.time() >= end:
            print("Nothing yet. Run wait.py again.")
            return
        time.sleep(2)


if __name__ == "__main__":
    main()
