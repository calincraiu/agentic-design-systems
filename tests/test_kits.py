"""The kits must work on their own, copied into an empty folder with no pyproject."""
import shutil
import subprocess
import sys
from pathlib import Path

KITS = Path(__file__).resolve().parents[1] / "kits"


def run(folder, *args):
    return subprocess.run([sys.executable, *args], cwd=folder, capture_output=True, text=True, encoding="utf-8")


def test_kits_work_in_an_empty_folder(tmp_path, monkeypatch):
    monkeypatch.delenv("ADS_RUNS_DIR")
    for kit in KITS.iterdir():
        shutil.copytree(kit, tmp_path, dirs_exist_ok=True)
    assert run(tmp_path, "tools/dice.py", "--count", "2").returncode == 0
    added = run(tmp_path, "tools/add.py", "12.4", "18.75", "9.3", "22.05")
    assert added.returncode == 0 and "Total: 62.50" in added.stdout
    tower = run(tmp_path, "tools/tower/tower.py", "--floors", "6", "--label", "kit test")
    assert tower.returncode == 0, tower.stderr
    assert (tmp_path / "runs" / "gallery.html").exists()
    assert "Gallery: runs/gallery.html" in tower.stdout


def test_kit_settings_are_identical_so_copying_a_second_kit_is_harmless():
    settings = {(k / ".claude" / "settings.json").read_text(encoding="utf-8") for k in KITS.iterdir()}
    assert len(settings) == 1


def test_every_tool_declares_its_dependencies_inline():
    for tool in KITS.glob("*/tools/**/*.py"):
        if tool.name in ("drawing.py", "gallery.py", "runner.py", "snapshot.py"):  # plumbing; these two run in Rhino
            continue
        assert tool.read_text(encoding="utf-8").startswith("# /// script"), tool


def test_stair_check_passes_the_test_cases_in_its_own_contract(tmp_path):
    tool = KITS / "tool-spec" / "tools" / "stair_check.py"
    first = run(tmp_path, str(tool), "--floor-height", "3", "--run", "4.5").stdout
    assert "Risers: 18 x 166.7 mm" in first and "Treads: 17 x 264.7 mm" in first and "FAIL  Blondel 598.0" in first
    second = run(tmp_path, str(tool), "--floor-height", "3", "--run", "4.8").stdout
    assert "FAIL" not in second and "Pitch: 30.6 deg" in second
    third = run(tmp_path, str(tool), "--floor-height", "2.8", "--run", "3").stdout
    assert "Risers: 16 x 175.0 mm" in third and "FAIL  going 200.0" in third and "FAIL  Blondel 550.0" in third
    assert run(tmp_path, str(tool), "--floor-height", "9", "--run", "4").returncode == 2


# Grasshopper tools ------------------------------------------------------------
# The runner itself only works inside Rhino; its checks and receipts are plain Python.


def gh_runner():
    import importlib.util
    spec = importlib.util.spec_from_file_location("runner", KITS / "gh" / "tools" / "grasshopper" / "runner.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_runner_refuses_what_a_slider_would_silently_clamp_or_round():
    check = gh_runner().check_slider_value
    assert check("a", 12.5, 0, 1000, 2) is None
    assert check("a", 0.1, 0, 1000, 2) is None
    assert "outside 0 to 1" in check("a", 12.5, 0, 1, 3)
    assert "more than 2 decimal places" in check("a", 0.125, 0, 1000, 2)
    assert "whole number" in check("floors", 3.5, 1, 80, 0, "integer")
    assert "even" in check("n", 3, 0, 10, 0, "even")
    assert check("n", 3, 0, 10, 0, "odd") is None
    assert "must be a number" in check("a", "1,5", 0, 1000, 2)
    assert "must be a number" in check("a", True, 0, 1, 0)


def test_runner_finds_layers_the_student_folder_and_names_receipts(tmp_path):
    from datetime import datetime
    r = gh_runner()
    assert r.layer_ref("layer:Site::Park") == "Site::Park"
    assert r.layer_ref("Site::Park") is None and r.layer_ref(3) is None
    gh = tmp_path / "tools" / "sum" / "sum.gh"
    assert r.project_folder(gh) == tmp_path.resolve()
    now = datetime(2026, 11, 21, 9, 5, 7)
    first = r.receipt_path(tmp_path, "sum", "A: tall/thin", now)
    assert first.name == "2026-11-21_090507_sum_A-tall-thin.json"
    first.parent.mkdir()
    first.write_text("{}")
    assert r.receipt_path(tmp_path, "sum", "A: tall/thin", now).name.endswith("_2.json")
    assert r.plain("42.5") == 42.5 and r.plain("3") == 3 and r.plain("park") == "park"
    assert r.choose("city", "sydney", ["London", "Sydney"]) == (1, None)
    index, problem = r.choose("city", "Cluj", ["London", "Sydney"])
    assert index is None and "not one of its choices: London, Sydney" in problem
    assert r.number(12.0) == "12" and r.number(8479.117241) == "8479.12" and r.number(0.3) == "0.3"
    assert "in:park was given nothing" in r.plain_message("in:park", "Floating parameter in:park failed to collect data")
    assert r.plain_message("Avr", "Input parameter I failed to collect data") == "Avr: Input parameter I failed to collect data"


def test_runner_summary_reads_like_a_receipt():
    r = gh_runner()
    ok = {"tool": "sum", "file": "tools/sum/sum.gh", "units": "Meters", "receipt": "runs/x.json", "geometry": False,
          "inputs": {"a": {"value": 12.5, "given": True}, "b": {"value": 2, "given": False}},
          "outputs": {"sum": 14.5}, "warnings": [], "errors": []}
    text = r.summary(ok)
    assert "a = 12.5, b = 2 (default)" in text and "sum = 14.5" in text and "Receipt: runs/x.json" in text
    assert "Units" not in text
    refused = {"tool": "sum", "file": "tools/sum/sum.gh", "refused": ["a = 2000 is outside 0 to 1000"],
               "inputs_available": ["a", "b"]}
    assert "REFUSED" in r.summary(refused) and "Inputs it takes: a, b" in r.summary(refused)


def test_every_grasshopper_tool_has_a_contract_with_test_cases():
    tools = list(KITS.glob("*/tools/*/*.gh"))
    assert tools
    for gh in tools:
        contract = gh.with_suffix(".md")
        assert gh.parent.name == gh.stem, f"{gh}: a Grasshopper tool lives in tools/<name>/<name>.gh"
        assert contract.exists(), f"{gh} has no contract"
        text = contract.read_text(encoding="utf-8")
        assert "## Test cases" in text and "`in:" in text and "`out:" in text, contract


def test_the_grasshopper_tower_contract_matches_the_python_tower(tmp_path, monkeypatch):
    """tower.gh was checked against tower.py in Rhino with these cases; the contract must quote tower.py's numbers."""
    monkeypatch.delenv("ADS_RUNS_DIR", raising=False)
    contract = (KITS / "site" / "tools" / "tower" / "tower.md").read_text(encoding="utf-8")
    tool = KITS / "tower" / "tools" / "tower" / "tower.py"
    cases = [([], "4800", "42"),
             (["--floors", "30", "--floor-height", "3.2", "--width", "24", "--depth", "18", "--twist", "90",
               "--taper", "0.6", "--lean", "8", "--lean-dir", "45"], "8479.12", "96"),
             (["--floors", "1", "--width", "10", "--depth", "12"], "120", "3.5"),
             (["--floors", "40", "--width", "15.5", "--depth", "33.3", "--twist", "-200", "--taper", "1.8",
               "--lean", "40", "--lean-dir", "200"], "41623.7", "140")]
    for args, gfa, height in cases:
        out = run(tmp_path, str(tool), *args).stdout
        assert f"gfa_m2 = {gfa}" in out and f"height_m = {height} m" in out, (args, out)
        assert f"gfa_m2 = {gfa}" in contract and f"height_m = {height}`" in contract, args
    for args, beyond in (([], "0"), (cases[3][0], "55.52"), (["--floors", "30", "--lean", "20", "--lean-dir", "180"], "15"),
                         (["--width", "34"], "2")):
        out = run(tmp_path, str(tool), *args, "--plot", "30x30").stdout
        assert f"beyond_plot_m = {beyond}" in out and f"beyond_plot_m = {beyond}`" in contract, (args, out)


def test_every_measure_offers_a_row_for_tower_check_that_names_a_real_tool():
    import re
    skill = (KITS / "site" / ".claude" / "skills" / "tower-check" / "SKILL.md").read_text(encoding="utf-8")
    assert "## Measures" in skill and "| Measure | Inputs | Limit | Why this limit |" in skill
    measures = list((KITS / "measures" / "tools").glob("*/*.md"))
    assert len(measures) >= 4
    for contract in measures:
        text = contract.read_text(encoding="utf-8")
        assert "## Use it in a skill" in text and "`tower-check`" in text, contract
        row = re.search(r"`\| (tools/\S+\.gh) \|.*\| (\w+) *(<|>|<=|>=) *[\d.]+ \| \(your reason\) \|`", text)
        assert row, f"{contract}: no row to paste into tower-check's Measures table"
        assert (KITS / "measures" / row[1]).exists(), row[1]
        assert f"`out:{row[2]}`" in text, f"{contract}: the limit names {row[2]}, which isn't an output"


def test_the_design_skill_is_judged_by_the_students_tower_check():
    skill = (KITS / "site" / ".claude" / "skills" / "tower-in-rhino" / "SKILL.md").read_text(encoding="utf-8")
    assert "`tower-check`" in skill and "## Measures" not in skill


def test_no_kit_holds_a_tool_students_build_themselves():
    """Students build tools/sum and tools/daylit in their own folder: copying a kit must never overwrite them."""
    assert not (KITS / "gh" / "tools" / "sum").exists()
    assert (KITS / "sum" / "tools" / "sum" / "sum.gh").exists()  # the reference copy, a kit of its own
    assert not list(KITS.glob("*/tools/daylit"))

# Session 3 ---------------------------------------------------------------------


def test_the_tower_contract_quotes_the_session_3_cases_checked_in_rhino():
    """corners, rotation, podium_floors, fit and setback were checked in Rhino (Rhino 9) with these cases; at 0 (fit
    false) they change nothing."""
    contract = (KITS / "site" / "tools" / "tower" / "tower.md").read_text(encoding="utf-8")
    for name in ("`in:corners`", "`in:rotation`", "`in:podium_floors`", "`in:fit`", "`in:setback`", "`out:far`",
                 "`out:plot_m2`", "`out:podium_m2`", "`out:clipped_m2`"):
        assert name in contract, name
    for case, expected in [("`corners = 0.5`", "`gfa_m2 = 4542.48`"), ("corners = 1`", "`gfa_m2 = 98.54`"),
                           ("`width = 20, depth = 20, corners = 1`", "`gfa_m2 = 3769.91`"),
                           ("`width = 34, depth = 34, corners = 0.9`", "`beyond_plot_m = 2`"),
                           ("`rotation = 30`", "`gfa_m2 = 4800`"), ("rotation = 45`", "`beyond_plot_m = 2.68`"),
                           ("`podium_floors = 2`", "`podium_m2 = 1800`, `far = 7.33`"),
                           ("`fit = true, width = 34`", "`gfa_m2 = 7200`, `clipped_m2 = 960`, `beyond_plot_m = 0`"),
                           ("`fit = true, setback = 2`", "`clipped_m2 = 0`"),
                           ("`fit = true, setback = 5, width = 24, depth = 24`", "`clipped_m2 = 2112`"),
                           ("lean = 40, lean_dir = 90`", "`height_m = 35`, `clipped_m2 = 1236.84`")]:
        row = next((line for line in contract.splitlines() if case in line), "")
        assert expected in row, (case, row)


def test_appraisal_passes_its_contract_and_defaults_to_the_developers_numbers(tmp_path):
    tool = KITS / "workflow" / "tools" / "appraisal.py"
    contract = (KITS / "workflow" / "tools" / "appraisal.md").read_text(encoding="utf-8")
    card = (KITS / "workflow" / "clients" / "developer.md").read_text(encoding="utf-8")
    first = run(tmp_path, str(tool), "--gfa", "4800").stdout
    assert "Sellable area: 3840 m2" in first and "Flats: 48" in first and "Profit: $-10.9m" in first
    assert "Profit on cost: -14.3 %" in first
    assert "Profit on cost: 46.0 %" in run(tmp_path, str(tool), "--gfa", "16000").stdout
    third = run(tmp_path, str(tool), "--gfa", "20000", "--efficiency", "0.7").stdout
    assert "Flats: 175" in third and "Profit on cost: 36.0 %" in third
    assert "Profit on cost: 109.2 %" in run(tmp_path, str(tool), "--gfa", "4800", "--land-cost", "0").stdout
    assert run(tmp_path, str(tool), "--gfa", "5000", "--efficiency", "1.2").returncode == 2
    for figure in ("-14.3 %", "46.0 %", "36.0 %", "109.2 %"):
        assert figure in contract, figure
    for assumption in ("$45,000,000", "$6,500 per m²", "$17,000 per m²", "| 0.8 |", "| 80 m² |"):
        assert assumption in card, assumption
    code = tool.read_text(encoding="utf-8")
    for default in ("default=0.8", "default=80", "default=6500", "default=17000", "default=45_000_000"):
        assert default in code, default


PAGE = KITS / "client-page" / "tools" / "client_page"
REFERENCE = KITS.parent / "instructor" / "solutions" / "dumbo-workflow"


def load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def serve_module():
    return load(PAGE / "serve.py", "serve")


def studio_folder(tmp_path):
    """A student's folder after Part 3: the kits, and the reference studio workflow."""
    for kit in ("workflow", "client-page"):
        shutil.copytree(KITS / kit, tmp_path, dirs_exist_ok=True)
    skill = tmp_path / ".claude" / "skills" / "dumbo-workflow"
    skill.mkdir(parents=True)
    for name in ("SKILL.md", "client.json"):
        shutil.copy(REFERENCE / name, skill / name)
    return tmp_path


def send(s, folder, wish="Many flats", who="Dana Reyes", card="developer", title="x", limits=None, **answers):
    return s.write_request(folder, None, who, card, title, dict(answers, wish=wish), limits)


def test_anyone_can_send_a_request_with_their_own_limits(tmp_path):
    import json
    from datetime import datetime
    s = serve_module()
    empty = tmp_path / "empty"
    shutil.copytree(KITS / "client-page", empty)
    assert send(s, empty)[0] == 409  # no workflow yet: /workflow-builder first
    folder = studio_folder(tmp_path / "studio")
    info = s.studio_info(folder)
    assert [w["workflow"] for w in info["workflows"]] == ["dumbo-workflow"]
    cards = {c["card"]: c for c in info["cards"]}
    assert set(cards) == {"developer", "planner", "community"} and cards["planner"]["client_name"] == "Sam Okafor"
    assert cards["planner"]["words"].startswith("Brooklyn Bridge Park is one of")
    assert send(s, folder, who="  ")[0] == 400  # who are you?
    assert send(s, folder, card="mayor")[0] == 400  # not a card
    assert send(s, folder, wish="  ")[0] == 400
    assert send(s, folder, floors_in_mind=81)[0] == 400
    assert send(s, folder, floors_in_mind=4.5)[0] == 400
    assert send(s, folder, matters_most="Cheap")[0] == 400
    assert send(s, folder, limits={"beauty": 10})[0] == 400  # not a limit this studio measures
    assert send(s, folder, limits={"park_sun": 101})[0] == 400
    assert s.write_request(folder, "other-workflow", "Jo", None, "x", {"wish": "a"})[0] == 409
    assert s.make_slug("developer", "River tower!", datetime(2026, 12, 8, 10, 15)) == "20261208-1015-developer-river-tower"
    code, reply = send(s, folder, wish="A hotel with a public roof", who="Jo Park, hotel operator", card="", title="",
                       limits={"park_sun": "2.5", "far": ""}, floors_in_mind="40")
    assert code == 201 and reply["project"].endswith("-jo-park-hotel-operator-a-hotel-with-a")
    request = json.loads((folder / "projects" / reply["project"] / "request.json").read_text(encoding="utf-8"))
    assert request["answers"] == {"wish": "A hotel with a public roof", "floors_in_mind": 40} and request["by"] == "client"
    assert request["client"] == "Jo Park, hotel operator" and request["card"] is None
    assert request["workflow"] == "dumbo-workflow" and request["limits"] == {"park_sun": 2.5}
    state = s.project_state(folder, reply["project"])
    assert state["form"]["workflow"] == "dumbo-workflow" and s.list_projects(folder)[0]["client"] == "Jo Park, hotel operator"
    assert s.project_dir(folder, "..") is None and s.project_state(folder, "../x") is None


def test_a_gate_can_be_asked_again_after_a_no(tmp_path):
    import json
    s = serve_module()
    folder = studio_folder(tmp_path)
    project = send(s, folder, title="River tower")[1]["project"]
    path = folder / "projects" / project
    assert s.list_projects(folder)[0]["stage"] == "request" and not (path / "status.json").exists()
    assert s.write_decision(folder, project, "approve_brief", "yes")[0] == 409  # no gate open yet

    def ask(number):
        gate = {"id": "approve_brief", "round": number, "question": "?", "choices": [{"id": "yes"}, {"id": "no"}]}
        (path / "status.json").write_text(json.dumps({"stage": "brief", "gate": gate}), encoding="utf-8")

    ask(1)
    assert s.list_projects(folder)[0]["waiting"]
    assert s.write_decision(folder, project, "choose_option", "A")[0] == 409  # not the open gate
    assert s.write_decision(folder, project, "approve_brief", "maybe")[0] == 400
    assert s.write_decision(folder, project, "approve_brief", "no", "Lower, please")[0] == 201
    assert s.write_decision(folder, project, "approve_brief", "yes")[0] == 409  # answered once, for good
    state = s.project_state(folder, project)
    assert state["open_gate"] is None and state["answered"]
    ask(2)  # the workflow rewrote the brief and asks again
    assert s.project_state(folder, project)["open_gate"]["round"] == 2
    assert s.write_decision(folder, project, "approve_brief", "yes")[0] == 201
    state = s.project_state(folder, project)
    assert [d["choice"] for d in state["history"]] == ["no", "yes"] and state["decisions"]["approve_brief"]["round"] == 2


def test_the_studio_is_told_what_to_do_next_oldest_first(tmp_path):
    import json
    import os
    s = serve_module()
    wait = load(PAGE / "wait.py", "wait")
    folder = studio_folder(tmp_path)
    assert wait.jobs(folder) == [] and not s.studio_state(folder)["open"]
    first = send(s, folder, "a", title="One")[1]["project"]
    (folder / "projects" / first / "request.json").write_text(
        json.dumps({"client": "Dana", "workflow": "dumbo-workflow", "title": "One", "answers": {"wish": "a"},
                    "by": "client", "submitted": "2026-01-01T10:00:00"}), encoding="utf-8")
    second = send(s, folder, "b", who="Jo", card="", title="Two")[1]["project"]
    elsewhere = folder / "projects" / "20261208-1000-planner-x"
    elsewhere.mkdir()
    (elsewhere / "request.json").write_text(json.dumps({"client": "Sam", "workflow": "planner-workflow",
                                                        "answers": {"wish": "c"}}), encoding="utf-8")
    assert [(k, p) for k, p, *_ in wait.jobs(folder)] == [("start", first), ("start", second)]

    gate = {"id": "approve_brief", "round": 1, "question": "?", "choices": [{"id": "yes"}, {"id": "no"}]}
    (folder / "projects" / first / "status.json").write_text(json.dumps({"stage": "brief", "gate": gate}), encoding="utf-8")
    assert [p for _, p, *_ in wait.jobs(folder)] == [second]  # waiting for the client: nothing to do
    s.write_decision(folder, first, "approve_brief", "no", "Lower")
    kind, project, workflow, detail = next(j for j in wait.jobs(folder) if j[1] == first)
    assert (kind, project, workflow) == ("continue", first, "dumbo-workflow") and '"Lower"' in detail

    status = folder / "projects" / second / "status.json"
    status.write_text(json.dumps({"stage": "options", "message": "Building option B (2 of 3).", "gate": None}),
                      encoding="utf-8")
    assert [k for k, *_ in wait.jobs(folder)] == ["continue"]  # working on it, recently
    old = status.stat().st_mtime - 600
    os.utime(status, (old, old))
    assert [k for k, *_ in wait.jobs(folder)] == ["continue", "resume"]  # stopped: the studio closed mid-way

    out = run(folder, str(PAGE / "wait.py"), "--seconds", "0")
    assert out.returncode == 0, out.stderr
    assert f"Next: continue projects/{first}" in out.stdout and "/dumbo-workflow" in out.stdout
    assert s.studio_state(folder)["open"] and s.studio_state(folder)["project"] == first
    assert not s.studio_state(folder, clock=time_after_hours(1))["open"]


def time_after_hours(hours):
    import time
    return time.time() + hours * 3600


def test_project_py_writes_status_gates_and_answers_in_the_pages_shape(tmp_path):
    import json
    s = serve_module()
    folder = studio_folder(tmp_path)
    tool = str(folder / "tools" / "project.py")
    assert run(folder, tool, "new", "--answer", "wish=Many flats").returncode != 0  # who is it?
    assert run(folder, tool, "new", "--card", "mayor", "--answer", "wish=x").returncode != 0
    assert run(folder, tool, "new", "--who", "Jo", "--answer", "wish=x", "--limit", "beauty=3").returncode != 0
    made = run(folder, tool, "new", "--card", "planner", "--answer", "wish=Keep the park's sun", "--limit", "far=10")
    assert made.returncode == 0, made.stderr
    request = json.loads((folder / "projects" / made.stdout.split("Project: ")[1].strip() / "request.json")
                         .read_text(encoding="utf-8"))
    assert request["client"].startswith("Sam Okafor") and request["card"] == "planner"
    assert request["limits"] == {"park_sun": 3, "neighbours_sun": 5, "beyond_plot": 0, "far": 10}
    made = run(folder, tool, "new", "--card", "developer", "--answer", "wish=Many flats", "--answer", "floors_in_mind=40")
    assert made.returncode == 0, made.stderr
    project = made.stdout.split("Project: ")[1].strip()
    path = folder / "projects" / project
    request = json.loads((path / "request.json").read_text(encoding="utf-8"))
    assert request["answers"] == {"wish": "Many flats", "floors_in_mind": 40} and request["by"] == "designer"
    assert request["workflow"] == "dumbo-workflow" and request["limits"] == {"profit_on_cost": 20, "beyond_plot": 0}
    assert run(folder, tool, "status", project, "brief", "Writing the brief.").returncode == 0
    assert run(folder, tool, "status", project, "thinking", "x").returncode != 0
    assert run(folder, tool, "gate", project, "approve_pack").returncode != 0  # not one of this workflow's gates
    assert run(folder, tool, "gate", project, "choose_option").returncode != 0  # no options.json yet
    assert "round 1" in run(folder, tool, "gate", project, "approve_brief").stdout
    gate = s.open_gate(path)
    assert gate["choices"][0] == {"id": "yes", "label": "Yes, go ahead"} and gate["comment"]
    assert "No answer yet" in run(folder, tool, "answer", project, "approve_brief").stdout
    assert s.write_decision(folder, project, "approve_brief", "no", "Lower")[0] == 201  # the client, on the page
    assert '"Lower"' in run(folder, tool, "answer", project, "approve_brief").stdout
    assert "round 2" in run(folder, tool, "gate", project, "approve_brief").stdout
    assert "No answer yet" in run(folder, tool, "answer", project, "approve_brief").stdout
    assert run(folder, tool, "decide", project, "approve_brief", "maybe").returncode != 0
    assert run(folder, tool, "decide", project, "approve_brief", "yes").returncode == 0
    assert json.loads((path / "decisions" / "approve_brief-2.json").read_text(encoding="utf-8"))["by"] == "designer"
    (path / "options.json").write_text(json.dumps([{"id": "A", "label": "A: slab"}, {"id": "B"}]), encoding="utf-8")
    run(folder, tool, "gate", project, "choose_option")
    assert s.open_gate(path)["choices"] == [{"id": "A", "label": "A: slab"}, {"id": "B", "label": "B"}]
    assert s.write_decision(folder, project, "choose_option", "B")[0] == 201
    assert s.project_state(folder, project)["decisions"]["choose_option"]["choice"] == "B"


def test_the_workflow_and_the_page_agree_on_the_project_files():
    contract = (KITS / "workflow" / "projects" / "README.md").read_text(encoding="utf-8")
    builder = (KITS / "workflow" / ".claude" / "skills" / "workflow-builder" / "SKILL.md").read_text(encoding="utf-8")
    project = (KITS / "workflow" / "tools" / "project.py").read_text(encoding="utf-8")
    serve = (PAGE / "serve.py").read_text(encoding="utf-8")
    page = (PAGE / "page.html").read_text(encoding="utf-8")
    for name in ("request.json", "status.json", "decisions/", "options.json", "brief.md", "report.md", "pack.pdf",
                 "images/", "client.json", ".studio.json"):
        assert name in contract and name in serve, name
    for name in ("options.json", "brief.md", "report.md", "images/", "client.json", "tools/project.py"):
        assert name in builder, name
    for gate in ("approve_brief", "choose_option", "approve_pack"):
        assert gate in builder and gate in project, gate
    for function in ("def rounds(", "def open_gate(", "def make_slug("):  # one copy in each kit: the same code
        assert function in project and function in serve
        assert project.split(function)[1].split("\n\n\n")[0] == serve.split(function)[1].split("\n\n\n")[0], function
    assert "choose_option" in page  # the page marks the chosen option
    for key in ('"results"', '"limit"', '"pass"', '"receipt"', '"images"', '"round"', '"gates"', '"fields"',
                '"limits"', '"presets"', '"workflow"', '"card"'):
        assert key in contract, key


def test_the_reference_workflow_and_its_client_json_agree():
    import json
    import re
    skill = (REFERENCE / "SKILL.md").read_text(encoding="utf-8")
    spec = json.loads((REFERENCE / "client.json").read_text(encoding="utf-8"))
    request = skill.split("## Request")[1].split("\n## ")[0]
    assert "client" not in spec  # one workflow for every client: who it is comes with the request
    assert spec["fields"][0]["name"] == "wish"
    for field in spec["fields"]:
        assert f"`{field['name']}`" in request, field["name"]
        assert field["type"] in ("text", "number", "choice")
        assert field["type"] != "number" or {"min", "max"} <= set(field)
    opened = set(re.findall(r"project\.py gate <project> (\w+)", skill))
    assert opened == {g["id"] for g in spec["gates"]} and "approve_brief" in opened
    measures = skill.split("## Measures")[1].split("\n## ")[0]
    rows = dict(re.findall(r"^\| `(\w+)` \| `([^`]+)`", measures, re.M))
    menu = {m["name"]: m for m in spec["limits"]}
    assert set(rows) == set(menu)
    for name, tool in rows.items():
        assert any(KITS.glob(f"*/{tool}")), tool
        m = menu[name]
        assert m["rule"] in ("less than", "at most", "at least") and m["min"] < m["max"], name
    cards = {p.stem: p.read_text(encoding="utf-8") for p in (KITS / "workflow" / "clients").glob("*.md")}
    assert {p["card"] for p in spec["presets"]} == set(cards)
    for preset in spec["presets"]:
        assert preset["who"] and set(preset["limits"]) <= set(menu), preset["card"]
        for name, value in preset["limits"].items():  # each number is the one on the card
            assert menu[name]["min"] <= value <= menu[name]["max"]
            assert re.search(rf"\| (less than|at most|at least|) ?{value}\b", cards[preset["card"]].split("## Their limits")[1]), \
                (preset["card"], name)


def test_the_client_cards_limits_name_real_outputs():
    import re
    outputs = set()
    for contract in KITS.glob("*/tools/*/*.md"):
        outputs |= set(re.findall(r"`out:(\w+)`", contract.read_text(encoding="utf-8")))
    for card in (KITS / "workflow" / "clients").glob("*.md"):
        limits = card.read_text(encoding="utf-8").split("## Their limits")[1]
        for row in re.findall(r"^\| (.+?) \|", limits, re.M)[2:]:
            name = re.match(r"`(\w+)`", row)
            assert (name and name[1] in outputs) or "appraisal.py" in row, (card.name, row)


def test_the_dumbo_site_data_is_sane():
    import json
    site = json.loads((KITS.parent / "scripts" / "data" / "dumbo.json").read_text(encoding="utf-8"))

    def area(ring):
        return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1])) / 2

    def moment(ring, i):  # area x centroid, along x (i = 0) or y (i = 1)
        return sum((p[i] + q[i]) * (p[0] * q[1] - q[0] * p[1]) for p, q in zip(ring, ring[1:] + ring[:1])) / 6

    plot = site["plot"]
    assert all(area(r) > 0 for r in plot + site["park"] + site["river"])  # anticlockwise, as daylit needs
    total = sum(area(r) for r in plot)
    cx, cy = (sum(moment(r, i) for r in plot) / total for i in (0, 1))
    assert 1700 < total < 1800 and abs(cx) < 0.5 and abs(cy) < 0.5  # the plot's centre is the origin
    xs = [x for r in plot for x, _ in r]
    ys = [y for r in plot for _, y in r]
    assert 35 < max(xs) - min(xs) < 40 and 64 < max(ys) - min(ys) < 69
    assert 5000 < sum(area(r) for r in site["park"]) < 10000
    kinds = [b["kind"] for b in site["buildings"]]
    assert 4 <= kinds.count("neighbours") <= 12 and all(b["height"] > 0 for b in site["buildings"])
    assert len(site["river_views"]) == 7
    sources = (KITS / "dumbo" / "site" / "SOURCES.md").read_text(encoding="utf-8")
    assert "5zhs-2jue" in sources and "MapPLUTO" in sources and "OpenStreetMap" in sources
    assert (KITS / "dumbo" / "site" / "dumbo.3dm").exists()


def test_a_file_in_two_kits_is_the_same_file():
    """Copying a second kit must never quietly change a file the first one brought."""
    seen = {}
    for path in KITS.glob("*/**/*"):
        if path.is_file() and "__pycache__" not in path.parts:
            rel = Path(*path.relative_to(KITS).parts[1:])  # its path inside the kit, as copied into a student's folder
            data = path.read_bytes()
            assert seen.setdefault(rel.as_posix(), data) == data, rel
    assert [p.parent.parent.parent.name for p in KITS.glob("*/tools/tower/tower.gh")] == ["site"]


def test_no_kit_holds_a_workflow_students_make_themselves():
    assert not list(KITS.glob("*/.claude/skills/*-workflow"))
    assert not list(KITS.glob("*/.claude/skills/*/client.json"))  # /workflow-builder writes it in their folder


# Pictures and the site's plan ---------------------------------------------------

SNAPSHOT = KITS / "gh" / "tools" / "grasshopper" / "snapshot.py"


def test_a_snapshot_shows_only_its_option():
    snap = load(SNAPSHOT, "snapshot")
    paths = ["Site", "Site::Plot", "Site::River views", "runs", "runs::tower", "runs::tower::A-cautious",
             "runs::tower::A-cautious::mass", "runs::tower::A-cautious::floors", "runs::tower::B-push-the-garden",
             "runs::tower::B-push-the-garden::mass", "runs::park_sun", "runs::park_sun::A-cautious",
             "runs::park_sun::A-cautious::sun_map", "runs::terraces::B-push-the-garden::terraces"]
    wanted = snap.layers_to_show(paths, "A: cautious")
    on = {p for p, v in wanted.items() if v}
    assert on == {"runs", "runs::tower", "runs::tower::A-cautious", "runs::tower::A-cautious::mass",
                  "runs::tower::A-cautious::floors"}
    # the measures' layers for the same option are hidden too: the picture is of the tower
    assert wanted["runs::park_sun::A-cautious::sun_map"] is False
    assert wanted["runs::tower::B-push-the-garden"] is False
    assert wanted["Site::River views"] is False
    assert "Site::Plot" not in wanted and "Site" not in wanted  # the site is left as it is


def test_the_snapshot_names_layers_as_the_runner_does():
    snap = load(SNAPSHOT, "snapshot")
    runner = load(KITS / "gh" / "tools" / "grasshopper" / "runner.py", "runner")
    for label in ("A: cautious", "B — push the garden!", "img-dumbo-river", "", "x" * 60):
        assert snap.safe_name(label) == runner.safe_name(label), label


def test_the_site_plan_is_a_picture_the_page_can_show_on_its_own():
    import xml.etree.ElementTree as ET
    plan = KITS / "dumbo" / "site" / "plan.svg"
    text = plan.read_text(encoding="utf-8")
    ET.fromstring(text)  # well-formed: a browser shows nothing at all otherwise
    assert "http://" not in text.replace("http://www.w3.org/2000/svg", "") and "https://" not in text
    assert "var(--" not in text and "data-step" not in text  # styles inside, nothing revealed in steps


def test_the_page_serves_the_site_plan_and_nothing_else_from_site(tmp_path):
    s = serve_module()
    folder = studio_folder(tmp_path)
    assert s.studio_info(folder)["site_plan"] is None  # no site yet: the page shows no plan
    shutil.copytree(KITS / "dumbo", folder, dirs_exist_ok=True)
    info = s.studio_info(folder)
    assert info["site_plan"] == "/site/plan.svg"
    assert info["workflows"][0]["site"]["facts"]  # the reference workflow's caption and facts reach the page
    site = folder / "site"
    assert s.served_file(site, ["plan.svg"]) == (site / "plan.svg").resolve()
    assert s.served_file(site, ["dumbo.3dm"]) is None  # not a picture
    assert s.served_file(site, ["SOURCES.md"]) is None
    assert s.served_file(site, ["..", ".claude", "skills", "dumbo-workflow", "client.json"]) is None
    assert s.served_file(None, ["plan.svg"]) is None


# Session 4 ---------------------------------------------------------------------

THEME_HEADINGS = ["### The client", "### In their words", "### What they decide", "### What good might mean",
                  "### Where numbers could come from", "### Could use"]


def test_every_theme_card_has_the_parts_the_draw_widget_reads():
    import re
    page = (KITS.parent / "slides" / "themes.md").read_text(encoding="utf-8")
    cards = re.split(r"^## ", page, flags=re.MULTILINE)[1:]
    assert len(cards) == 12
    for n, card in enumerate(cards, 1):
        title = card.splitlines()[0]
        assert re.fullmatch(rf"{n}\. \S.*", title), title  # the draw widget reads "N. Title"
        assert [h for h in THEME_HEADINGS if h in card] == THEME_HEADINGS, title
        section = lambda h: card.split(f"### {h}\n", 1)[1].split("\n### ", 1)[0].strip()
        client, words = section("The client"), section("In their words")
        assert client and words.startswith("> ") and re.search(r"[.?!](\s|$)", words), title  # a client line, a quoted sentence
    deck = KITS.parent / "slides" / "session-4"
    assert '<div data-widget="draw">' in (deck / "25-the-draw.md").read_text(encoding="utf-8")
    assert '<div data-widget="draw" data-view="overview">' in (deck / "29-crit.md").read_text(encoding="utf-8")


def test_render_checks_its_inputs_without_the_internet(tmp_path):
    tool = KITS / "render" / "tools" / "render.py"
    assert run(tmp_path, str(tool), "--help").returncode == 0  # gradio_client is imported only after the checks
    missing = run(tmp_path, str(tool), "--image", "nope.png", "--prompt", "x")
    assert missing.returncode == 2 and "no .png or .jpg picture at nope.png" in missing.stderr
    (tmp_path / "a.png").write_bytes(b"")
    steps = run(tmp_path, str(tool), "--image", "a.png", "--prompt", "x", "--steps", "80")
    assert steps.returncode == 2 and "steps must be between 10 and 40" in steps.stderr
    assert not (tmp_path / "runs").exists()  # a refusal leaves nothing behind
    contract = (KITS / "render" / "tools" / "render.md").read_text(encoding="utf-8")
    assert "black-forest-labs/FLUX.1-Kontext-Dev" in contract and 'SPACE = "black-forest-labs/FLUX.1-Kontext-Dev"' in tool.read_text(encoding="utf-8")


def test_tower_in_rhino_plugs_in_regs_and_render():
    """Session 4's Part 3 is one request to tower-in-rhino on the DUMBO plot: limits from regs/, a render on request."""
    skill = (KITS / "site" / ".claude" / "skills" / "tower-in-rhino" / "SKILL.md").read_text(encoding="utf-8")
    for needle in ("`regs` skill", "`regs/SOURCES.md`", "`gfa_m2`", "`tools/render.py`", "*Save a picture*",
                   "`plot = layer:Site::Plot`", "not measured"):
        assert needle in skill, needle


def test_session_4_parts_1_to_3_need_nothing_from_session_3():
    """Parts 1-3 run in a new folder with slide 4's kits only: no workflow, projects or client page. (Part 4 builds
    the students' own workflow, so it may.)"""
    deck = KITS.parent / "slides" / "session-4"
    part_4 = next(deck.glob("24-*.md"))
    assert "Part 4" in part_4.read_text(encoding="utf-8")
    banned = ("dumbo-workflow", "projects/", "client.json", "project.py", "client page", "Session 3 folder")
    for slide in sorted(deck.glob("*.md")):
        if slide.name < part_4.name:
            text = slide.read_text(encoding="utf-8")
            for word in banned:
                assert word.lower() not in text.lower(), f"{slide.name} names {word}"
    assert 'data-kit="tower,gh,site,dumbo,regs,render"' in (deck / "04-todays-folder.md").read_text(encoding="utf-8")


def test_the_regs_corpus_says_where_every_file_came_from():
    regs = KITS / "regs" / "regs"
    sources = (regs / "SOURCES.md").read_text(encoding="utf-8")
    for doc in regs.rglob("*.md"):
        if doc.name != "SOURCES.md":
            assert f"`{doc.relative_to(regs).as_posix()}`" in sources, doc.name
            assert "https://" in doc.read_text(encoding="utf-8"), doc.name  # each extract links its source
    assert "Not verified" in sources


def test_the_system_kit_brings_only_the_system_card():
    """Students build their own system from scratch: the kit must not do it for them."""
    files = sorted(p.relative_to(KITS / "system").as_posix() for p in (KITS / "system").rglob("*") if p.is_file())
    assert files == [".claude/settings.json", ".claude/skills/system-card/SKILL.md"]
    card = (KITS / "system" / ".claude" / "skills" / "system-card" / "SKILL.md").read_text(encoding="utf-8")
    assert "Theme cards page" in card and "themes/" not in card
