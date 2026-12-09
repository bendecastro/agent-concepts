"""work_index.py: the generated pipeline table in a visible-layout project's work/README.md."""
from pathlib import Path
import runpy
import subprocess
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
README = "# Work\n\nIntro.\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"
STAGES_AGENTS = "# demo\n\n## Work items\n\nStages: v1, v1.x, stage 1, stage 2, stage 4, unscheduled\n"


def item(stage, why, steps="- [ ] one\n", blocked_by="nothing", kind=None):
    blocked = "" if blocked_by is None else f"Blocked by: {blocked_by}\n"
    stage_line = "" if stage is None else f"Stage: {stage}\n"
    kind_line = "" if kind is None else f"Kind: {kind}\n"
    return f"# Title\n\nWhy: {why}\nDone when: x.\n{stage_line}{kind_line}{blocked}\n## Steps\n\n{steps}\n## Outcome\n"


def fixture(root, files, agents=STAGES_AGENTS):
    all_files = {"work/README.md": README, "work/0-ideas.md": "# Ideas\n\n- a\n- b\n", **files}
    if agents is not None:
        all_files[".bc-agent/AGENTS.md"] = agents
    for path, text in all_files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text)
    return root


def run(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args, str(root / "work")],
                          capture_output=True, text=True)


def readme(root):
    return (root / "work/README.md").read_bytes().decode()


def rows(root):
    return [line for line in readme(root).splitlines() if line.startswith("| ") and not line.startswith(("| #", "| ---"))]


def names(root):
    return [row.split("[", 1)[1].split("]", 1)[0] for row in rows(root)]


def test_check_requires_one_model_in_each_built_and_reviewed_by_header(tmp_path, capsys):
    from hypothesis import example, given, strategies as st

    main = runpy.run_path(str(SCRIPT))["main"]
    work = str(tmp_path / "work")
    model_ids = st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789/._-", min_size=1, max_size=30)

    @given(st.sampled_from(("Built by", "Reviewed by")), st.sampled_from(("", "pi · ", "codex · ")),
           model_ids, st.sampled_from(("", ":low", ":medium")),
           st.sampled_from((None, " (rework: openai-codex/gpt-6.2-sol:low)", ",another-model", " another-model",
                            "(rework)", "[review]", "{rework}", "<review>", ":", " · extra · model")),
           st.booleans())
    @example("Built by", "pi · ", "openai-codex/gpt-6.2-sol", ":medium",
             " (rework: openai-codex/gpt-6.2-sol:low)", False)
    def check(label, harness, model, effort, extra, invalid_is_active):
        other_label = "Reviewed by" if label == "Built by" else "Built by"
        closed_path = "3-done/2026-12/001-closed/plan.md"
        active_path = "2-active/002-active.md"
        value = f"{harness}{model}{effort}"
        valid = f"{other_label}: {value}"
        invalid = f"{label}: {value + extra if extra is not None else ''}"
        active, closed = (invalid, valid) if invalid_is_active else (valid, invalid)
        invalid_path, valid_path = (active_path, closed_path) if invalid_is_active else (closed_path, active_path)
        fixture(tmp_path, {
            f"work/{closed_path}": f"# Closed\n\n{closed}\n\n## Outcome\n\nShipped.\n",
            f"work/{active_path}": item("v1", "Ship it.").replace("\n\n## Steps", f"\n{active}\n\n## Steps"),
        })
        assert main([work]) == 0
        capsys.readouterr()
        # Closed items are history: only open items are held to the format.
        assert main(["--check", work]) == (1 if invalid_is_active else 0)
        error = capsys.readouterr().err
        assert (f"{invalid_path}: malformed {label}:" in error) == invalid_is_active
        assert f"{valid_path}: malformed" not in error

    check()


def test_unblocked_items_are_ordered_active_then_by_stages_line_then_number(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/009-ai.md": item("stage 4", "Smart. Second sentence."),
        "work/1-planned/007-unsched.md": item("unscheduled", "Later."),
        "work/1-planned/005-columns/plan.md": item("stage 2", "See [ADR](../x.md) for a | b.", "- [x] a\n- [ ] b\n- [X] c\n"),
        "work/2-active/001-v1/plan.md": item("v1", "Ship it."),
        "work/1-planned/006-mobile.md": item("v1.x", "Phones."),
        "work/1-planned/004-more.md": item("stage 2", "More."),
    })
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert rows(tmp_path) == [
        "| 1 | [001-v1](2-active/001-v1/plan.md) | active | — | — | Ship it. | 0/1 |",
        "| 2 | [006-mobile](1-planned/006-mobile.md) | planned | — | — | Phones. | 0/1 |",
        "| 3 | [004-more](1-planned/004-more.md) | planned | — | — | More. | 0/1 |",
        "| 4 | [005-columns](1-planned/005-columns/plan.md) | planned | — | — | See ADR for a \\| b. | 2/3 |",
        "| 5 | [009-ai](1-planned/009-ai.md) | planned | — | — | Smart. | 0/1 |",
        "| 6 | [007-unsched](1-planned/007-unsched.md) | planned | — | — | Later. | 0/1 |",
    ]
    assert readme(tmp_path).startswith("# Work\n\nIntro.\n\n<!-- work-index:start -->\n")
    assert "| # | Item | Folder | Waits on | Unblocks | Why | Steps |" in readme(tmp_path)


def test_default_stages_when_agents_has_no_stages_line(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/003-c.md": item("unscheduled", "C."),
        "work/1-planned/002-b.md": item("later", "B."),
        "work/1-planned/001-a.md": item("next", "A."),
        "work/2-active/004-d.md": item("now", "D."),
    }, agents="# demo\n\nNo stages here.\n")
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["004-d", "001-a", "002-b", "003-c"]


def test_default_stages_when_agents_file_is_absent(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("now", "A.")}, agents=None)
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-a"]


def test_first_why_sentence_keeps_abbreviations_code_and_nested_links(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item(
        "v1", "Tags, e.g. work vs. home, i.e. both, and `a. B` use [a link](https://w/a_(b)). Next.")})
    assert run(tmp_path).returncode == 0
    assert "| Tags, e.g. work vs. home, i.e. both, and `a. B` use a link. | 0/1 |" in readme(tmp_path)
    assert "Next." not in readme(tmp_path)


def test_long_why_is_capped_with_ellipsis(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "a" * 180)})
    assert run(tmp_path).returncode == 0
    assert "| " + "a" * 159 + "… | 0/1 |" in readme(tmp_path)


def test_dash_for_item_with_no_steps(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X.", "Not planned yet.")})
    assert run(tmp_path).returncode == 0
    assert "| X. | — |" in readme(tmp_path)


def test_folder_item_without_plan_is_a_clear_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x/other.md": "x"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert result.stderr.strip() == "work-index: 1-planned/004-x/plan.md: missing"


def test_item_without_stage_line_sorts_after_every_stage(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-nostage.md": item(None, "No stage."),
        "work/1-planned/002-unsched.md": item("unscheduled", "Later."),
        "work/1-planned/003-v1.md": item("v1", "Soon."),
    })
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["003-v1", "002-unsched", "001-nostage"]


def test_unknown_stage_is_a_clear_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("stage 9", "X.")})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "004-x" in result.stderr and "Stage" in result.stderr
    assert "Traceback" not in result.stderr


def test_counts_ideas_done_month_folders_and_dropped(tmp_path):
    fixture(tmp_path, {
        "work/3-done/003-a.md": "x",
        "work/3-done/2026-11/002-b/plan.md": "x",
        "work/3-done/2026-11/008-c.md": "x",
        "work/3-done/.gitkeep": "",
        "work/4-dropped/010-d.md": "x",
        "work/4-dropped/.gitkeep": "",
    })
    assert run(tmp_path).returncode == 0
    text = readme(tmp_path)
    assert "- [Ideas](0-ideas.md): 2" in text
    assert "- [Done](3-done/): 3" in text
    assert "- [Dropped](4-dropped/): 1" in text


def test_check_fails_while_stale_and_passes_after_writing(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X.")})
    stale = run(tmp_path, "--check")
    assert stale.returncode == 1
    assert "out of date" in stale.stderr
    assert readme(tmp_path) == README
    assert run(tmp_path).returncode == 0
    assert run(tmp_path, "--check").returncode == 0


def test_check_tolerates_crlf_and_write_produces_lf(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X.")})
    assert run(tmp_path).returncode == 0
    (tmp_path / "work/README.md").write_bytes(readme(tmp_path).replace("\n", "\r\n").encode())
    assert run(tmp_path, "--check").returncode == 0
    (tmp_path / "work/0-ideas.md").write_text("- changed\n")
    assert run(tmp_path).returncode == 0
    assert "\r" not in readme(tmp_path)


def test_crlf_item_is_read(tmp_path):
    fixture(tmp_path, {})
    path = tmp_path / "work/1-planned/004-x.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(item("v1", "X.", "- [x] a\n- [ ] b\n").replace("\n", "\r\n").encode())
    assert run(tmp_path).returncode == 0
    assert "| 1 | [004-x](1-planned/004-x.md) | planned | — | — | X. | 1/2 |" in readme(tmp_path)


def test_missing_markers_are_a_clear_error(tmp_path):
    fixture(tmp_path, {"work/README.md": "# Work\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "markers" in result.stderr


def test_second_run_is_byte_identical(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X."), "work/1-planned/002-y.md": item("v1", "Y.")})
    assert run(tmp_path).returncode == 0
    first = readme(tmp_path)
    assert run(tmp_path).returncode == 0
    assert readme(tmp_path) == first
    assert "work_index.py" in first


def test_default_work_dir_is_the_project_next_to_bc_agent_scripts(tmp_path):
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X.")})
    (tmp_path / ".bc-agent/scripts").mkdir()
    copy = tmp_path / ".bc-agent/scripts/work_index.py"
    copy.write_bytes(SCRIPT.read_bytes())
    result = subprocess.run([sys.executable, str(copy)], capture_output=True, text=True, cwd="/")
    assert result.returncode == 0, result.stderr
    assert "[004-x](1-planned/004-x.md)" in readme(tmp_path)


def test_reports_all_invalid_stages(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("bad", "A."),
                       "work/2-active/002-b.md": "# No stage\n"})
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "1-planned/001-a.md" in result.stderr
    assert "2-active/002-b.md" in result.stderr


def test_non_utf8_item_is_a_clear_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": "placeholder"})
    (tmp_path / "work/1-planned/001-a.md").write_bytes(b"\xff")
    result = run(tmp_path)
    assert result.returncode == 1
    assert "Traceback" not in result.stderr
    assert "utf-8" in result.stderr


def test_handwritten_tail_survives_two_runs_and_check(tmp_path):
    tail = b'\n\n- Open questions: [PRD](../docs/PRD.md)\n'
    fixture(tmp_path, {"work/1-planned/004-x.md": item("v1", "X.")})
    path = tmp_path / "work/README.md"
    path.write_bytes(README.encode() + tail)
    for _ in range(2):
        assert run(tmp_path).returncode == 0
        assert path.read_bytes().endswith(tail)
    assert run(tmp_path, "--check").returncode == 0
    assert path.read_bytes().endswith(tail)


def test_missing_blocked_by_line_is_a_clear_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A.", blocked_by=None)})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "1-planned/001-a.md: missing Blocked by line" in result.stderr


def test_blocked_by_unknown_item_is_an_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A.", blocked_by="099-ghost")})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "1-planned/001-a.md: Blocked by names unknown item 099-ghost" in result.stderr


def test_blocked_by_dropped_item_is_an_error(tmp_path):
    fixture(tmp_path, {"work/4-dropped/002-gone.md": "x",
                       "work/1-planned/001-a.md": item("v1", "A.", blocked_by="002-gone")})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "Blocked by names dropped item 002-gone" in result.stderr


def test_blocked_by_itself_is_an_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A.", blocked_by="001-a")})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "names the item itself" in result.stderr


def test_blocked_by_cycle_is_an_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A.", blocked_by="002-b"),
                       "work/1-planned/002-b/plan.md": item("v1", "B.", blocked_by="001-a")})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "dependency cycle: 001-a -> 002-b -> 001-a" in result.stderr


def test_done_blocker_is_satisfied(tmp_path):
    fixture(tmp_path, {"work/3-done/2026-01/005-old/plan.md": "x",
                       "work/1-planned/001-a.md": item("v1", "A.", blocked_by="005-old")})
    assert run(tmp_path).returncode == 0
    assert "| 1 | [001-a](1-planned/001-a.md) | planned | — | — | A. | 0/1 |" in readme(tmp_path)


def test_items_that_unblock_most_come_first(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-few.md": item("v1", "F."),
        "work/1-planned/002-many.md": item("v1", "M."),
        "work/1-planned/003-x.md": item("v1", "X.", blocked_by="002-many"),
        "work/1-planned/004-y.md": item("v1", "Y.", blocked_by="003-x"),
        "work/1-planned/005-z.md": item("v1", "Z.", blocked_by="001-few"),
    })
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["002-many", "001-few", "003-x", "004-y", "005-z"]


def test_blocked_item_follows_its_blocker_despite_an_earlier_stage(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-late.md": item("unscheduled", "L."),
                       "work/1-planned/002-early.md": item("v1", "E.", blocked_by="001-late")})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-late", "002-early"]


def test_waits_on_and_unblocks_columns(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
        "work/1-planned/003-c/plan.md": item("v1", "C.", blocked_by="001-a, 002-b"),
    })
    assert run(tmp_path).returncode == 0
    assert rows(tmp_path) == [
        "| 1 | [001-a](1-planned/001-a.md) | planned | — | 002-b, 003-c | A. | 0/1 |",
        "| 2 | [002-b](1-planned/002-b.md) | planned | [001-a](1-planned/001-a.md) | 003-c | B. | 0/1 |",
        "| 3 | [003-c](1-planned/003-c/plan.md) | planned | [001-a](1-planned/001-a.md), [002-b](1-planned/002-b.md) | — | C. | 0/1 |",
    ]


ORDER_HEADER = "# Order\n\nThe owner's ranking of open work items, top first.\n\n"


def test_owner_order_ranks_items_without_dependencies(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B."),
        "work/1-planned/003-c.md": item("unscheduled", "C."),
        "work/1-planned/004-d.md": item("v1", "D."),
        "work/order.md": ORDER_HEADER + "1. 003-c\n2. 002-b\n",
    })
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["003-c", "002-b", "001-a", "004-d"]


def test_active_items_precede_owner_order(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/2-active/002-b.md": item("v1", "B."),
        "work/order.md": "1. 001-a\n2. 002-b\n",
    })
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["002-b", "001-a"]


def test_blockers_override_owner_order(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
        "work/1-planned/003-c.md": item("v1", "C."),
        "work/order.md": "1. 002-b\n2. 003-c\n",
    })
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["003-c", "001-a", "002-b"]


def test_owner_order_ignores_closed_items_and_other_lines(tmp_path):
    fixture(tmp_path, {
        "work/3-done/2026-11/005-old.md": "x",
        "work/4-dropped/006-gone.md": "x",
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B."),
        "work/order.md": ORDER_HEADER + "1. 005-old\n2. 006-gone\n- 001-a\n3. 002-b\n",
    })
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["002-b", "001-a"]


def test_owner_order_unknown_name_is_an_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/order.md": "1. 099-ghost\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "order.md: names unknown item 099-ghost" in result.stderr


def test_owner_order_duplicate_name_is_an_error(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/order.md": "1. 001-a\n2. 001-a\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "order.md: names 001-a more than once" in result.stderr


def test_repeated_closed_names_are_ignored(tmp_path):
    fixture(tmp_path, {"work/3-done/005-old.md": "x", "work/4-dropped/006-gone.md": "x",
                       "work/order.md": "1. 005-old\n2. 005-old\n3. 006-gone\n4. 006-gone\n"})
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr


def test_owner_rank_precedes_readiness(tmp_path):
    fixture(tmp_path, {"work/2-active/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
                       "work/1-planned/003-c.md": item("v1", "C."),
                       "work/order.md": "1. 002-b\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-a", "002-b", "003-c"]


def test_transitive_blockers_override_owner_rank(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
                       "work/1-planned/003-c.md": item("v1", "C.", blocked_by="002-b"),
                       "work/order.md": "1. 003-c\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-a", "002-b", "003-c"]


def test_closed_name_repetition_property():
    from hypothesis import given, settings, strategies as st
    from tempfile import TemporaryDirectory

    @settings(deadline=None)
    @given(st.sampled_from(["3-done", "4-dropped"]), st.integers(min_value=2, max_value=20))
    def check(folder, count):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            fixture(root, {f"work/{folder}/005-old.md": "x",
                           "work/order.md": "".join(f"{i}. 005-old\n" for i in range(1, count + 1))})
            result = run(root)
            assert result.returncode == 0, result.stderr
    check()


def owner_order_case(draw):
    from hypothesis import strategies as st
    count = draw(st.integers(min_value=1, max_value=7))
    item_names = [f"{n:03d}-i{n}" for n in range(1, count + 1)]
    with_blockers = draw(st.booleans())
    blockers = {n: (sorted(draw(st.sets(st.sampled_from(item_names[:k]), max_size=3))) if with_blockers and k else [])
                for k, n in enumerate(item_names)}
    folders = {n: draw(st.sampled_from(["1-planned", "2-active"])) for n in item_names}
    listed = draw(st.permutations(item_names))[:draw(st.integers(min_value=0, max_value=count))]
    return item_names, blockers, folders, listed


def transitive_blockers(blockers, name):
    found, stack = set(), list(blockers[name])
    while stack:
        b = stack.pop()
        if b not in found:
            found.add(b)
            stack.extend(blockers[b])
    return found


def test_owner_order_property():
    from hypothesis import given, settings, strategies as st
    from tempfile import TemporaryDirectory

    @settings(deadline=None, max_examples=60)
    @given(st.composite(owner_order_case)())
    def check(case):
        item_names, blockers, folders, listed = case
        with TemporaryDirectory() as directory:
            root = Path(directory)
            files = {f"work/{folders[n]}/{n}.md": item("v1", "W.", blocked_by=", ".join(blockers[n]) or "nothing")
                     for n in item_names}
            files["work/order.md"] = ORDER_HEADER + "".join(f"{k}. {n}\n" for k, n in enumerate(listed, 1))
            fixture(root, files)
            result = run(root)
            assert result.returncode == 0, result.stderr
            placed = names(root)
        assert sorted(placed) == item_names
        position = {n: k for k, n in enumerate(placed)}
        for n in item_names:
            assert all(position[b] < position[n] for b in blockers[n]), (n, placed)
        active = [n for n in item_names if folders[n] == "2-active"]
        feeds_active = set().union(*(transitive_blockers(blockers, a) for a in active))
        for a in active:
            for p in item_names:
                if folders[p] == "1-planned" and p not in feeds_active:
                    assert position[a] < position[p], (a, p, placed)
            if not blockers[a]:
                assert all(position[a] < position[p] for p in item_names if folders[p] == "1-planned"), (a, placed)
        if not any(blockers.values()):
            planned = [n for n in placed if folders[n] == "1-planned"]
            ranked = [n for n in listed if folders[n] == "1-planned"]
            assert planned[:len(ranked)] == ranked, (listed, placed)
    check()


def test_blockers_of_active_items_precede_other_planned_items(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-p1.md": item("v1", "P1."),
                       "work/1-planned/002-p2.md": item("v1", "P2."),
                       "work/1-planned/003-q.md": item("v1", "Q."),
                       "work/2-active/004-a1.md": item("v1", "A1.", blocked_by="001-p1"),
                       "work/2-active/005-a2.md": item("v1", "A2.", blocked_by="002-p2"),
                       "work/order.md": "1. 003-q\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path).index("003-q") > max(names(tmp_path).index(n) for n in ("001-p1", "002-p2"))


def test_blockers_of_active_items_lead_without_an_order_file(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-unrelated.md": item("v1", "U."),
                       "work/1-planned/002-blocker.md": item("v1", "B."),
                       "work/2-active/003-active.md": item("v1", "A.", blocked_by="002-blocker"),
                       "work/1-planned/004-later.md": item("v1", "L.", blocked_by="001-unrelated")})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["002-blocker", "003-active", "001-unrelated", "004-later"]


def test_ready_active_item_precedes_ranked_blocker_of_another_active_item(tmp_path):
    fixture(tmp_path, {"work/2-active/001-ready.md": item("v1", "R."),
                       "work/2-active/002-waiting.md": item("v1", "W.", blocked_by="003-blocker"),
                       "work/1-planned/003-blocker.md": item("v1", "B."),
                       "work/order.md": "1. 003-blocker\n2. 002-waiting\n3. 001-ready\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-ready", "003-blocker", "002-waiting"]


def test_owner_order_skips_items_in_dropped_month_folders(tmp_path):
    fixture(tmp_path, {"work/4-dropped/2026-11/005-old.md": "x",
                       "work/1-planned/001-a.md": item("v1", "A."),
                       "work/order.md": "1. 005-old\n2. 001-a\n"})
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["001-a"]
    assert "- [Dropped](4-dropped/): 1" in readme(tmp_path)


def test_open_item_wins_over_closed_item_with_the_same_name(tmp_path):
    fixture(tmp_path, {"work/4-dropped/2026-11/002-b.md": "x",
                       "work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B."),
                       "work/order.md": "1. 002-b\n2. 002-b\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "order.md: names 002-b more than once" in result.stderr


def test_owner_order_digits_are_ascii_only(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B."),
                       "work/order.md": "\u0661. 002-b\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path) == ["001-a", "002-b"]


def test_owner_order_trailing_nbsp_is_part_of_the_name(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B."),
                       "work/order.md": "1. 002-b\u00a0\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "order.md: names unknown item 002-b\u00a0" in result.stderr


def test_owner_order_cr_only_file_is_read(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B.")})
    (tmp_path / "work/order.md").write_bytes(b"1. 002-b\r2. 001-a\r")
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["002-b", "001-a"]


def test_owner_order_lines_split_only_on_cr_and_lf(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("v1", "A."),
                       "work/1-planned/002-b.md": item("v1", "B."),
                       "work/order.md": "1. 002-b\u20282. 001-a\n"})
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["001-a", "002-b"]


def test_ranked_leaf_precedes_unranked_item_that_unblocks_more(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-hub.md": item("v1", "H."),
                       "work/1-planned/002-x.md": item("v1", "X.", blocked_by="001-hub"),
                       "work/1-planned/003-y.md": item("v1", "Y.", blocked_by="001-hub"),
                       "work/1-planned/004-leaf.md": item("v1", "L."),
                       "work/order.md": "1. 004-leaf\n"})
    assert run(tmp_path).returncode == 0
    assert names(tmp_path)[0] == "004-leaf"


def test_item_errors_and_order_errors_are_reported_together(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-a.md": item("bogus", "A."),
                       "work/order.md": "1. 099-ghost\n"})
    result = run(tmp_path)
    assert result.returncode == 1
    assert "001-a.md: unknown Stage line" in result.stderr
    assert "order.md: names unknown item 099-ghost" in result.stderr


def test_check_fails_while_order_file_omits_an_open_item(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B.", blocked_by="003-new"),
        "work/1-planned/003-new.md": item("v1", "New."),
        "work/1-planned/004-solo.md": item("v1", "Solo."),
        "work/order.md": ORDER_HEADER + "1. 001-a\n2. 002-b\n",
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "order.md does not list 003-new; add it directly above 002-b" in result.stderr
    assert "order.md does not list 004-solo; add it at the bottom" in result.stderr


def test_check_fails_while_an_item_is_listed_above_an_item_it_waits_on(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
        "work/order.md": ORDER_HEADER + "1. 002-b\n2. 001-a\n",
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "order.md lists 002-b above 001-a, which it waits on" in result.stderr
    assert "check with the owner" in result.stderr


def test_check_passes_a_complete_order_that_respects_blockers(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-a.md": item("v1", "A."),
        "work/1-planned/002-b.md": item("v1", "B.", blocked_by="001-a"),
        "work/1-planned/003-c.md": item("v1", "C."),
        "work/order.md": ORDER_HEADER + "1. 003-c\n2. 001-a\n3. 002-b\n",
    })
    assert run(tmp_path).returncode == 0
    assert run(tmp_path, "--check").returncode == 0


def top_kind_case(tmp_path, order, agents=STAGES_AGENTS, **new):
    files = {
        "work/1-planned/001-sec.md": item("v1", "Sec.", kind="security"),
        "work/1-planned/002-feat.md": item("v1", "Feat.", kind="feature"),
        "work/1-planned/003-plain.md": item("v1", "Plain."),
        "work/order.md": ORDER_HEADER + order,
    }
    files.update({f"work/1-planned/{name.replace('_', '-')}.md": text for name, text in new.items()})
    fixture(tmp_path, files, agents=agents)
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    return result.stderr


def test_new_default_top_kind_item_goes_directly_below_the_top_group(tmp_path):
    stderr = top_kind_case(tmp_path, "1. 001-sec\n2. 002-feat\n3. 003-plain\n",
                           **{"009_bug": item("v1", "Bug.", kind="bug")})
    assert "order.md does not list 009-bug; add it directly below 001-sec" in stderr


def test_new_top_kind_item_goes_at_the_top_when_the_top_item_is_not_a_top_kind(tmp_path):
    stderr = top_kind_case(tmp_path, "1. 002-feat\n2. 001-sec\n3. 003-plain\n",
                           **{"009_build": item("v1", "Build.", kind="build")})
    assert "order.md does not list 009-build; add it at the top" in stderr


def test_several_new_items_of_same_kind_go_oldest_first(tmp_path):
    stderr = top_kind_case(tmp_path, "1. 001-sec\n2. 002-feat\n3. 003-plain\n",
                           **{"008_bug_a": item("v1", "Bug A.", kind="bug"),
                              "009_bug_b": item("v1", "Bug B.", kind="bug")})
    assert "order.md does not list 008-bug-a; add it directly below 001-sec" in stderr
    assert "order.md does not list 009-bug-b; add it directly below 008-bug-a" in stderr


def test_top_kinds_line_replaces_the_defaults(tmp_path):
    agents = STAGES_AGENTS + "Top kinds: feature, docs\n"
    stderr = top_kind_case(tmp_path, "1. 002-feat\n2. 001-sec\n3. 003-plain\n", agents=agents,
                           **{"008_docs": item("v1", "Docs.", kind="docs"),
                              "009_bug": item("v1", "Bug.", kind="bug")})
    assert "order.md does not list 008-docs; add it directly below 002-feat" in stderr
    assert "order.md does not list 009-bug; add it at the bottom" in stderr


def test_top_kinds_none_disables_top_placement(tmp_path):
    agents = STAGES_AGENTS + "Top kinds: none\n"
    stderr = top_kind_case(tmp_path, "1. 001-sec\n2. 002-feat\n3. 003-plain\n", agents=agents,
                           **{"009_bug": item("v1", "Bug.", kind="bug")})
    assert "order.md does not list 009-bug; add it at the bottom" in stderr


def test_new_top_kind_item_stays_below_its_blocker(tmp_path):
    stderr = top_kind_case(tmp_path, "1. 001-sec\n2. 002-feat\n3. 003-plain\n",
                           **{"009_bug": item("v1", "Bug.", kind="bug", blocked_by="002-feat")})
    assert "order.md does not list 009-bug; add it directly below 002-feat" in stderr


def test_new_top_kind_item_stays_above_the_first_item_that_waits_on_it(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-feat.md": item("v1", "Feat.", kind="feature", blocked_by="009-bug"),
        "work/1-planned/002-sec.md": item("v1", "Sec.", kind="security"),
        "work/1-planned/009-bug.md": item("v1", "Bug.", kind="bug"),
        "work/order.md": ORDER_HEADER + "1. 001-feat\n2. 002-sec\n",
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert "order.md does not list 009-bug; add it at the top" in result.stderr


def test_new_item_of_unlisted_kind_keeps_bottom_placement(tmp_path):
    stderr = top_kind_case(tmp_path, "1. 001-sec\n2. 002-feat\n3. 003-plain\n",
                           **{"009_release": item("v1", "Release.", kind="release")})
    assert "order.md does not list 009-release; add it at the bottom" in stderr


def test_check_warns_about_planned_items_without_planned_line_but_still_passes(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/004-unplanned.md": item("v1", "X."),
        "work/1-planned/005-planned/plan.md": item("v1", "Y.").replace("Done when:", "Planned: bc-plan-to-pipeline 2026-11-24\nDone when:"),
        "work/2-active/006-active.md": item("v1", "Z."),
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr
    assert "1-planned/004-unplanned.md" in result.stderr
    assert "Planned:" in result.stderr
    assert "005-planned" not in result.stderr
    assert "006-active" not in result.stderr


def header(text, line):
    return text.replace("Done when:", f"{line}\nDone when:")


def test_ready_and_waiting_items_are_marked_in_the_folder_column(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/004-ready.md": header(item("v1", "R."), "Ready for agent: yes"),
        "work/1-planned/005-waiting.md": header(item("v1", "W."), "Waiting on owner: which API?"),
        "work/1-planned/006-plain.md": item("v1", "P."),
    })
    assert run(tmp_path).returncode == 0
    folders = dict(zip(names(tmp_path), (row.split(" | ")[2] for row in rows(tmp_path))))
    assert folders == {"004-ready": "planned, ready for agent", "005-waiting": "planned, waiting on owner",
                       "006-plain": "planned"}
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr


def test_waiting_item_that_is_also_ready_is_an_error(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/004-both.md": header(item("v1", "B."), "Ready for agent: yes\nWaiting on owner: which API?"),
    })
    result = run(tmp_path)
    assert result.returncode == 1
    assert "1-planned/004-both.md" in result.stderr
    assert "Waiting on owner" in result.stderr and "Ready for agent" in result.stderr


def test_check_refuses_loose_dropped_folder_item_even_with_current_index(tmp_path):
    path = "4-dropped/321-abandoned/plan.md"
    fixture(tmp_path, {f"work/{path}": "# Stopped\n\n## Outcome\n\nSuperseded.\n"})
    assert run(tmp_path).returncode == 0
    before = readme(tmp_path)
    result = run(tmp_path, "--check")
    assert result.returncode == 1, result.stderr
    assert path in result.stderr
    assert "YYYY-MM" in result.stderr
    assert "out of date" not in result.stderr
    assert readme(tmp_path) == before


def test_check_reports_all_closure_errors_with_stale_index_and_keeps_dashboard_data(tmp_path):
    import json

    fixture(tmp_path, {
        "work/3-done/2026-03/001-complete.md": "## Outcome\n\nShipped.\n",
        "work/4-dropped/2026-12/002-cancelled/plan.md": "## Outcome\n\nNo longer needed.\n",
        "work/4-dropped/2026-12/002-cancelled/evidence.md": "## Outcome\n\n<placeholder>\n",
        "work/4-dropped/2026-12/README.md": "Archive metadata.",
        "work/3-done/.gitkeep": "",
        "work/1-planned/003-followup.md": item("v1", "Next.", blocked_by="001-complete"),
    })
    assert run(tmp_path).returncode == 0
    assert run(tmp_path, "--check").returncode == 0
    data = json.loads(run(tmp_path, "--json").stdout)
    archived = {entry["path"]: entry["outcome"] for entry in data["items"] if entry["outcome"]}
    assert archived == {"3-done/2026-03/001-complete.md": "Shipped.",
                        "4-dropped/2026-12/002-cancelled/plan.md": "No longer needed."}
    (tmp_path / "work/3-done/2026-13").mkdir()
    bad = tmp_path / "work/3-done/2026-13/004-wrong.md"
    bad.write_text("## Outcome\n\n<!-- Hide me -->\n<placeholder>\n\n# Appendix\nNot the outcome.\n")
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "3-done/2026-13/004-wrong.md: git mv" in result.stderr
    assert "3-done/2026-13/004-wrong.md: write" in result.stderr
    assert "out of date" in result.stderr


def test_check_archive_month_and_outcome_property(tmp_path):
    from itertools import count
    from hypothesis import given, settings, strategies as st

    cases = count()

    @settings(deadline=None, derandomize=True, max_examples=30)
    @given(st.integers(0, 15), st.sampled_from(("3-done", "4-dropped")), st.booleans(),
           st.sampled_from(("", "  \n", "<!-- hidden -->\n", "<template>\n", "`illustration`\n",
                            "```text\nLooks real inside code.\n```\n", "Finished with notes.\n")))
    def check(month, archive, folder_item, body):
        path = f"{archive}/2026-{month:02d}/" + ("012-complete/plan.md" if folder_item else "012-complete.md")
        root = fixture(tmp_path / str(next(cases)), {f"work/{path}": f"# Work\n\n## Outcome\n\n{body}"})
        assert run(root).returncode == 0
        result = run(root, "--check")
        valid_month = 1 <= month <= 12
        valid_outcome = body == "Finished with notes.\n"
        assert (f"{path}: git mv" in result.stderr) != valid_month
        assert (f"{path}: write" in result.stderr) != valid_outcome
        assert result.returncode == (0 if valid_month and valid_outcome else 1)

    check()


def closeout_git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def closeout_commit(root, subject):
    assert run(root).returncode == 0
    closeout_git(root, "add", "-A")
    closeout_git(root, "-c", "user.name=Tester", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", subject)
    return closeout_git(root, "rev-parse", "HEAD")


def closed_plan(*notes):
    steps = "- [x] Build it.\n  Notes:\n" + "".join(f"  {note}\n" for note in notes)
    return item(None, "Exercise closeout.", steps) + "\nFinished.\n"


def closeout_repo(root):
    fixture(root, {"src.py": "old\n", "work/3-done/2026-12/001-old.md": closed_plan()})
    closeout_git(root, "init", "-q")
    closeout_commit(root, "before opt-in")
    return root


def test_check_requires_evidence_after_config_rollout(tmp_path):
    root = closeout_repo(tmp_path)
    (root / ".bc-agent/work-index.toml").write_text('[closeout]\nfull_gate = "make verify"\n')
    base = closeout_commit(root, "opt in")
    (root / "src.py").write_text("new\n")
    closeout_commit(root, "implementation")
    (root / "work/3-done/2026-12/002-new.md").write_text(closed_plan(f"Base: {base}"))
    closeout_commit(root, "close without evidence")

    result = run(root, "--check")
    assert result.returncode == 1, result.stderr
    assert "002-new.md" in result.stderr and "no Review: line" in result.stderr
    assert "no Gate: line" in result.stderr
    assert "001-old.md" not in result.stderr


def test_check_warns_only_for_open_project_questions_naming_closed_items(tmp_path, monkeypatch):
    import json
    import os

    root = fixture(tmp_path, {
        ".bc-agent/work-index.toml": 'question_project = "sample"\n',
        "work/3-done/2026-12/101-done.md": closed_plan(),
        "work/4-dropped/2026-12/102-dropped.md": closed_plan(),
        "work/1-drafts/103-draft.md": item(None, "Still a draft."),
        "work/1-ready/104-ready.md": item(None, "Ready.") + "Dependencies: none new\n",
    })
    questions = [
        ("sample", "open", "About 101-done", "one.md"),
        ("sample", "open", "102: Decision", "two.md"),
        ("sample", "open", "Filename match", "2026-12-01-102-dropped-decision.md"),
        ("sample", "answered", "101: Answered", "three.md"),
        ("other", "open", "101: Other project", "four.md"),
        ("sample", "open", "103: Draft", "five.md"),
        ("sample", "open", "104-ready", "six.md"),
        ("sample", "open", "1101: Different number", "seven.md"),
    ]
    payload = json.dumps([dict(zip(("project", "status", "title", "path"), question)) for question in questions])
    ask = root / "bc-ask"
    ask.write_text(f"#!{sys.executable}\nimport sys\n"
                   "assert sys.argv[1:] == ['list', '--json', '--project', 'sample']\n"
                   f"print({payload!r})\n")
    ask.chmod(0o755)
    monkeypatch.setenv("PATH", f"{root}{os.pathsep}{os.environ['PATH']}")

    assert run(root).returncode == 0
    result = run(root, "--check")
    assert result.returncode == 0, result.stderr
    warnings = [line for line in result.stderr.splitlines() if "names closed item" in line]
    assert len(warnings) == 3
    for line, (_, _, title, path) in zip(warnings, questions):
        assert title in line and path in line
    assert "closeout evidence check skipped" not in result.stderr


def test_check_without_closeout_config_ignores_cache_and_needs_no_evidence(tmp_path):
    root = closeout_repo(tmp_path)
    (root / "src.py").write_text("new\n")
    (root / "work/3-done/2026-12/002-new.md").write_text(closed_plan())
    closeout_commit(root, "close a code change without closeout evidence")
    cache = root / ".git/work-index-closeout-cache"
    cache.write_bytes(b"not a cache for this project\xff")

    result = run(root, "--check")
    assert (result.returncode, result.stderr) == (0, "")
    assert cache.read_bytes() == b"not a cache for this project\xff"


def test_check_uses_configured_historical_boundary_and_release_policy(tmp_path):
    root = closeout_repo(tmp_path)
    (root / "version.json").write_text("1\n")
    (root / "guide").mkdir()
    (root / "guide/readme.md").write_text("original\n")
    boundary = closeout_commit(root, "historical rollout")
    (root / "src.py").write_text("new\n")
    gated = closeout_commit(root, "reviewed implementation")
    tree = closeout_git(root, "rev-parse", f"{gated}^{{tree}}")
    (root / "version.json").write_text("2\n")
    closeout_commit(root, "release: 2")
    (root / "ledger.tsv").write_text("note\n")
    closeout_commit(root, "update the ledger")
    evidence = ("Review: changes requested by reviewer 2026-12-08",
                f"- Review: approved by reviewer at {boundary}..{gated} 2026-12-09",
                f"- Gate: pass make verify at {gated} (tree {tree}) 2026-12-09")
    (root / "work/3-done/2026-12/002-new.md").write_text(closed_plan(*evidence))
    closeout_commit(root, "valid closeout")
    config = root / ".bc-agent/work-index.toml"
    settings = f'''[closeout]
full_gate = "make verify"
boundary_commit = "{boundary}"
ignored_paths = ["ledger.tsv"]
tested_markdown_folders = ["guide"]
release_paths = ["version.json"]
release_subject = 'release: [0-9]+'
'''
    config.write_text(settings)
    closeout_commit(root, "configure the historical policy")

    result = run(root, "--check")
    assert (result.returncode, result.stderr) == (0, "")
    cache = root / ".git/work-index-closeout-cache"
    assert cache.read_text().split()[2] == "work/3-done/2026-12/002-new.md"

    config.write_text(settings.replace('"make verify"', '"make different"'))
    result = run(root, "--check")
    assert result.returncode == 1 and "not a passing full gate" in result.stderr
    config.write_text(settings)

    (root / "guide/readme.md").write_text("now affects the gate\n")
    (root / "version.json").write_text("3\n")
    closeout_commit(root, "ordinary code change, not a release")
    (root / "work/3-done/2026-12/003-stale.md").write_text(closed_plan(*evidence))
    closeout_commit(root, "close with an old gate")
    result = run(root, "--check")
    assert result.returncode == 1
    stale = next(line for line in result.stderr.splitlines() if "003-stale.md" in line and "gate is stale:" in line)
    assert "guide/readme.md" in stale and "version.json" in stale
    assert "002-new.md" not in result.stderr


def test_check_rejects_pending_closeout_with_uncommitted_code(tmp_path):
    root = closeout_repo(tmp_path)
    (root / ".bc-agent/work-index.toml").write_text('[closeout]\nfull_gate = "make verify"\n')
    closeout_commit(root, "opt in")
    (root / "src.py").write_text("dirty\n")
    (root / "work/3-done/2026-12/002-new.md").write_text(closed_plan())
    assert run(root).returncode == 0

    result = run(root, "--check")
    assert result.returncode == 1
    assert "002-new.md (pending closeout) has uncommitted changes on code paths (src.py)" in result.stderr
    assert not (root / ".git/work-index-closeout-cache").exists()


def test_latest_record_ranks_by_date_then_line():
    from hypothesis import example, given, strategies as st

    latest_record = runpy.run_path(str(SCRIPT))["latest_record"]

    @example([None, None])
    @given(st.lists(st.one_of(st.none(), st.dates().map(str))))
    def property_(dates):
        records = [{"date": date, "line": i} for i, date in enumerate(dates)]
        if not dates:
            assert latest_record(records) is None
            return
        newest = max((date for date in dates if date is not None), default=None)
        last_line = len(dates) - 1 - dates[::-1].index(newest)
        assert latest_record(records)["line"] == last_line

    property_()


def test_closeout_check_warns_when_an_active_item_has_all_steps_ticked(tmp_path):
    root = closeout_repo(tmp_path)
    (root / ".bc-agent/work-index.toml").write_text('[closeout]\nfull_gate = "make verify"\n')
    (root / "work/2-active").mkdir()
    (root / "work/2-active/002-finished.md").write_text(closed_plan())
    closeout_commit(root, "opt in with an active item")

    result = run(root, "--check")
    assert result.returncode == 0
    assert "2-active/002-finished.md has all steps ticked; move it to done" in result.stderr
