"""work_index.py `Replanning:` and `Rounds:` lines: Folder column state, the ready-line error, and --json fields."""
from datetime import date, timedelta
import json
import runpy
from pathlib import Path
import subprocess
import sys

from hypothesis import HealthCheck, example, given, settings, strategies as st

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
AGENTS = "# demo\n\nStages: now, next, later\n"
README = "# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"


def plan(*lines):
    header = "".join(f"{line}\n" for line in lines)
    return f"# Item\n\nWhy: w.\nBlocked by: nothing\n{header}\n## Steps\n\n- [x] First step.\n- [ ] Second step.\n\n## Outcome\n\n"


def fixture(root, files):
    for rel, text in {"work/README.md": README, "work/0-ideas.md": "# Ideas\n", ".bc-agent/AGENTS.md": AGENTS, **files}.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)


def run(root, *flags):
    return subprocess.run([sys.executable, str(SCRIPT), *flags, str(root / "work")], capture_output=True, text=True)


def test_replanning_item_is_marked_in_the_folder_column(tmp_path):
    fixture(tmp_path, {
        "work/2-active/001-replanned.md": plan("Replanning: second review found a new ordering — decides: owner",
                                               "Waiting on owner: replan or split?"),
        "work/2-active/002-agent-replan.md": plan("Replanning: pressure test failed — decides: agent"),
    })
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    readme = (tmp_path / "work/README.md").read_text()
    row1 = next(r for r in readme.splitlines() if "001-replanned" in r)
    row2 = next(r for r in readme.splitlines() if "002-agent-replan" in r)
    assert "active, replanning, waiting on owner" in row1
    assert "active, replanning" in row2 and "waiting" not in row2
    assert run(tmp_path, "--check").returncode == 0


def test_replanning_item_that_is_also_ready_is_an_error(tmp_path):
    fixture(tmp_path, {
        "work/2-active/001-both.md": plan("Ready for agent: yes", "Replanning: new sequence — decides: owner"),
    })
    result = run(tmp_path)
    assert result.returncode == 1
    assert "2-active/001-both.md" in result.stderr
    assert "Replanning" in result.stderr and "Ready for agent" in result.stderr


def test_json_parses_replanning_and_rounds(tmp_path):
    fixture(tmp_path, {
        "work/2-active/001-replanned.md": plan("Replanning: second review found a new ordering — decides: owner",
                                               "Rounds: 3 blocking reviews, 1 replan"),
        "work/2-active/002-malformed.md": plan("Replanning: no decider given", "Rounds: lots"),
        "work/2-active/003-plain.md": plan(),
    })
    result = run(tmp_path, "--json")
    assert result.returncode == 0, result.stderr
    items = {i["name"]: i for i in json.loads(result.stdout)["items"]}
    replanned = items["001-replanned"]
    assert replanned["header"]["replanning"] == "second review found a new ordering — decides: owner"
    assert replanned["header"]["rounds"] == "3 blocking reviews, 1 replan"
    assert replanned["replanning"] == {"reason": "second review found a new ordering", "decider": "owner",
                                       "text": "second review found a new ordering — decides: owner"}
    assert replanned["rounds"] == {"blocking_reviews": 3, "replans": 1, "text": "3 blocking reviews, 1 replan"}
    malformed = items["002-malformed"]
    assert malformed["replanning"] == {"reason": None, "decider": None, "text": "no decider given"}
    assert malformed["rounds"] == {"blocking_reviews": None, "replans": None, "text": "lots"}
    assert items["003-plain"]["replanning"] is None and items["003-plain"]["rounds"] is None


@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(reviews=st.integers(0, 100), replans=st.integers(0, 100),
       suffix=st.sampled_from([".", " (notes)", " [notes].", " . (notes)"]))
@example(reviews=0, replans=0, suffix=".")
def test_rounds_accepts_missing_replans_and_trailing_notes(tmp_path, reviews, replans, suffix):
    short = f"{reviews} blocking reviews{suffix}"
    full = f"{reviews} blocking reviews, {replans} replans{suffix}"
    fixture(tmp_path, {"work/2-active/001-short.md": plan(f"Rounds: {short}"),
                   "work/2-active/002-full.md": plan(f"Rounds: {full}")})
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    assert [item["rounds"] for item in json.loads(result.stdout)["items"]] == [
        {"blocking_reviews": reviews, "replans": 0, "text": short},
        {"blocking_reviews": reviews, "replans": replans, "text": full},
    ]


def test_check_reports_malformed_rounds_and_attribution_in_current_archive_only(tmp_path):
    today = date.today()
    current = today.strftime("%Y-%m")
    old = f"{today.year - 1}-{today.month:02d}"
    bad = plan("Rounds: 1 review, 1 fix", "Built by: model-a, model-b") + "Closed.\n"
    good = plan("Rounds: 0 blocking reviews (no blocking findings).", "Built by: pi · model:low") + "Closed.\n"
    fixture(tmp_path, {f"work/3-done/{current}/001-current.md": bad,
                       f"work/4-dropped/{current}/002-dropped/plan.md": bad,
                       f"work/3-done/{old}/003-old.md": bad,
                       f"work/3-done/{current}/004-valid.md": good})
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1, result.stderr
    for path in [f"3-done/{current}/001-current.md", f"4-dropped/{current}/002-dropped/plan.md"]:
        assert f"{path} has a malformed Rounds: line" in result.stderr
        assert f"{path}: malformed Built by: line" in result.stderr
    assert "003-old" not in result.stderr and "004-valid" not in result.stderr


def test_json_warnings_are_uncollapsed_and_keep_item_paths_without_history(tmp_path):
    month = date.today().strftime("%Y-%m")
    archived = f"3-done/{month}/005-closed/plan.md"
    open_paths = [f"2-active/{n:03d}-open.md" for n in range(1, 5)]
    fixture(tmp_path, {**{f"work/{path}": plan("Rounds: 1 review, 1 fix") for path in open_paths},
                       f"work/{archived}": plan("Built by: model-a, model-b") + "Closed.\n"})
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    warnings = json.loads(result.stdout)["warnings"]
    assert {(w["path"], w["severity"]) for w in warnings} == {
        *((path, "warning") for path in open_paths), (archived, "error"),
    }
    for w in warnings:
        assert f"malformed {'Built by' if w['path'] == archived else 'Rounds'}: line" in w["message"]
        assert w["path"] not in w["message"]
    assert result.stderr == ""


def test_attribution_errors_match_json_and_ignore_body_examples(tmp_path):
    pairs = {"Plan driver": "Planned by", "Build driver": "Built by"}
    files, errors = {}, {}

    def case(lines, *bad):
        path = f"2-active/{len(files):03d}-item.md"
        files[f"work/{path}"] = plan(*lines)
        if bad:
            errors[path] = set(bad)

    for label in (*pairs, *pairs.values(), "Reviewed by"):
        case([f"## Notes\n{label}: bad value"])
        case([f"{label}: model", f"{label}: bad value"], label)
        for value in ("pi · self", "self:low", "pi · self:low"):
            case([f"{label}: {value}"], label)
        if label not in pairs:
            case([f"{label}: self"], label)
            continue
        pair = pairs[label]
        for credit in ("self", "pi · myself:low"):
            case([f"{label}: {credit}", f"{pair}: pi · myself:low"])
        case([f"{label}: self", f"{pair}: "], label, pair)
        wrong = "Built by" if pair == "Planned by" else "Planned by"
        for other in ("", f"{wrong}: model", f"## Notes\n{pair}: model"):
            case([f"{label}: self", other], label)
    fixture(tmp_path, files)
    assert run(tmp_path).returncode == 0
    check = run(tmp_path, "--check")
    assert check.returncode == 1
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0
    for warning in json.loads(result.stdout)["warnings"]:
        path, message = warning["path"], warning["message"]
        label = message.removeprefix("malformed ").split(":")[0]
        errors[path].remove(label)
        assert warning["severity"] == "error" and f"malformed {label}:" in message
        assert f"{path}: {message}" in check.stderr
        if label in pairs:
            assert all(word in message for word in ("self", "<model>", pairs[label]))
    assert not any(errors.values())


def test_missing_attribution_only_warns_for_new_ready_and_current_done(tmp_path):
    start = date.fromisoformat(runpy.run_path(str(SCRIPT))["ATTRIBUTION_REQUIRED_FROM"])
    month = date.today().strftime("%Y-%m")
    done = f"3-done/{month}"
    labels = ("Plan driver", "Planned by", "Build driver", "Built by", "Reviewed by")
    files, expected = {}, {}
    for folder in ("1-ready", done, "1-drafts", "1-shelved", "2-active", f"4-dropped/{month}", "3-done/2000-01"):
        required = labels if folder == done else labels[:2]
        for day in (None, -1, 0, 1):
            for mask in range(1 << len(required)):
                path = f"{folder}/{len(files):03d}-item.md"
                present = [label for i, label in enumerate(required) if mask & (1 << i)]
                lines = [f"{label}: model" for label in present]
                if day is not None:
                    lines.append(f"Planned: planner {start + timedelta(days=day)}")
                files[f"work/{path}"] = plan("Dependencies: none new", *lines) + "Closed.\n"
                if folder in ("1-ready", done) and day in (0, 1) and len(present) < len(required):
                    expected[path] = set(required) - set(present)
    files[f"work/{done}/999-map.md"] = plan("Kind: map", f"Planned: planner {start}") + "Closed.\n"
    fixture(tmp_path, files)
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check", "--verbose")
    assert result.returncode == 0, result.stderr
    for line in result.stderr.splitlines():
        if "missing attribution" in line:
            path = line.split()[2]
            assert {label for label in labels if label in line} == expected.pop(path)
    assert not expected
    assert json.loads(run(tmp_path, "--json", "--no-history").stdout)["warnings"] == []


def test_missing_attribution_groups_mixed_legacy_ready_items(tmp_path):
    start = runpy.run_path(str(SCRIPT))["ATTRIBUTION_REQUIRED_FROM"]
    lines = (f"Planned: planner {start}", "Dependencies: none new", "Ready for agent: yes")
    fixture(tmp_path, {"work/1-planned/001-one.md": plan(*lines, "Plan driver: model"),
                       "work/1-planned/002-two.md": plan(*lines, "Planned by: model"),
                       "work/2-active/003-three.md": plan(*lines),
                       "work/1-planned/004-four.md": plan(*lines[:-1], "Ready for agent: no")})
    for count, args in ((3, ()), (1, ()), (4, ("--verbose",))):
        if count == 1:
            (tmp_path / "work/1-planned/004-four.md").write_text(plan(*lines))
        assert run(tmp_path).returncode == 0
        result = run(tmp_path, "--check", *args)
        assert result.returncode == 0, result.stderr
        warnings = [line for line in result.stderr.splitlines() if "missing attribution" in line]
        assert len(warnings) == count
        if count == 1:
            assert all(word in warnings[0] for word in ("001-one", "002-two", "003-three", "004-four",
                                                       "Plan driver", "Planned by", "record", "leave"))
