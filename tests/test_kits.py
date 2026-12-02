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


def serve_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("serve", KITS / "client-page" / "tools" / "client_page" / "serve.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_client_page_writes_only_requests_and_answers_to_open_gates(tmp_path):
    import json
    from datetime import datetime
    s = serve_module()
    assert s.make_slug("developer", "River tower!", datetime(2026, 12, 8, 10, 15)) == "20261208-1015-developer-river-tower"
    assert s.write_request(tmp_path, "developer", "x", {"wish": "  "})[0] == 400
    code, reply = s.write_request(tmp_path, "developer", "River tower", {"wish": "Many flats", "floors_in_mind": 40})
    assert code == 201
    project = reply["project"]
    folder = tmp_path / "projects" / project
    assert json.loads((folder / "request.json").read_text(encoding="utf-8"))["answers"]["floors_in_mind"] == 40
    assert s.list_projects(tmp_path)[0]["stage"] == "request" and not (folder / "status.json").exists()
    assert s.write_decision(tmp_path, project, "approve_brief", "yes")[0] == 409  # no gate open yet
    gate = {"id": "approve_brief", "question": "?", "choices": [{"id": "yes"}, {"id": "no"}]}
    (folder / "status.json").write_text(json.dumps({"stage": "brief", "gate": gate}), encoding="utf-8")
    assert s.list_projects(tmp_path)[0]["waiting"]
    assert s.write_decision(tmp_path, project, "choose_option", "A")[0] == 409  # not the open gate
    assert s.write_decision(tmp_path, project, "approve_brief", "maybe")[0] == 400
    assert s.write_decision(tmp_path, project, "approve_brief", "yes", "Fine")[0] == 201
    assert s.write_decision(tmp_path, project, "approve_brief", "no")[0] == 409  # answered once, for good
    state = s.project_state(tmp_path, project)
    assert state["open_gate"] is None and state["decisions"]["approve_brief"]["choice"] == "yes"
    assert s.project_dir(tmp_path, "..") is None and s.project_state(tmp_path, "../x") is None


def test_the_workflow_and_the_page_agree_on_the_project_files():
    contract = (KITS / "workflow" / "projects" / "README.md").read_text(encoding="utf-8")
    builder = (KITS / "workflow" / ".claude" / "skills" / "workflow-builder" / "SKILL.md").read_text(encoding="utf-8")
    serve = (KITS / "client-page" / "tools" / "client_page" / "serve.py").read_text(encoding="utf-8")
    page = (KITS / "client-page" / "tools" / "client_page" / "page.html").read_text(encoding="utf-8")
    for name in ("request.json", "status.json", "decisions/", "options.json", "brief.md", "report.md", "pack.pdf", "images/"):
        assert name in contract and name in builder and name in serve, name
    for gate in ("approve_brief", "choose_option", "approve_pack"):
        assert gate in builder, gate
    assert "choose_option" in page  # the page marks the chosen option
    for key in ('"results"', '"limit"', '"pass"', '"receipt"', '"images"'):
        assert key in contract, key


def test_the_reference_developer_page_asks_what_the_reference_workflow_reads():
    import json
    import re
    solutions = KITS.parent / "instructor" / "solutions" / "developer-workflow"
    skill = (solutions / "SKILL.md").read_text(encoding="utf-8")
    request = skill.split("## Request")[1].split("##")[0]
    names = re.findall(r"^\| `(\w+)` \|", request, re.M)
    page = json.loads((solutions / "page.json").read_text(encoding="utf-8"))
    assert names and [f["name"] for f in page["fields"]] == names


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
    assert not list(KITS.glob("*/tools/client_page/page.json"))  # /client-page writes it in their folder
