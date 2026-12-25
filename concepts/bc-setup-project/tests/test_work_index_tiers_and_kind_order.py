"""work_index.py: ready/needs-plan tiers, Kind order ladder, Stage tie-break, Replanning placement, and properties."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
README = "# Work\n\nIntro.\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"
STAGES_AGENTS = "# demo\n\n## Work items\n\nStages: v1, v1.x, stage 1, stage 2, stage 3, stage 4, unscheduled\n"
ORDER_HEADER = "# Order\n\nThe owner's ranking of open work items, top first.\n\n"


def load_module():
    spec = importlib.util.spec_from_file_location("work_index_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def item(stage="stage 2", why="Why.", blocked_by="nothing", kind=None, ready=False, replanning=None, planned="bc-plan-to-pipeline 2026-12-06", deps="none new"):
    lines = ["# Title", "", f"Why: {why}", "Done when: x."]
    if stage is not None:
        lines.append(f"Stage: {stage}")
    if kind is not None:
        lines.append(f"Kind: {kind}")
    lines.append(f"Blocked by: {blocked_by}")
    if planned is not None:
        lines.append(f"Planned: {planned}")
    if ready:
        lines.append("Ready for agent: yes")
        if deps is not None:
            lines.append(f"Dependencies: {deps}")
    if replanning is not None:
        lines.append(f"Replanning: {replanning} — decides: owner")
    lines += ["", "## Steps", "", "- [ ] one", "", "## Outcome", ""]
    return "\n".join(lines)


def fixture(root: Path, files: dict[str, str], agents: str | None = STAGES_AGENTS) -> Path:
    all_files = {"work/README.md": README, "work/0-ideas.md": "# Ideas\n\n- a\n", **files}
    if agents is not None:
        all_files[".bc-agent/AGENTS.md"] = agents
    for path, text in all_files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text)
    return root


def run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), *args, str(root / "work")], capture_output=True, text=True)


def names(root: Path) -> list[str]:
    text = (root / "work/README.md").read_text()
    rows = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith(("| #", "| ---"))]
    return [row.split("[", 1)[1].split("]", 1)[0] for row in rows]


def test_four_hard_tiers_place_ready_above_needs_plan_and_keep_ready_blocked_by_unplanned_in_needs_plan(tmp_path):
    fixture(tmp_path, {
        "work/2-active/001-act.md": item(why="Active."),
        "work/1-planned/002-blocks-act.md": item(why="Blocks active."),
        "work/1-planned/003-needs-plan.md": item(why="Needs plan.", kind="bug"),
        "work/1-planned/004-ready-feat.md": item(why="Ready feature.", kind="feature", ready=True),
        "work/1-planned/005-ready-chain.md": item(why="Ready blocked by ready.", kind="feature", ready=True, blocked_by="004-ready-feat"),
        "work/1-planned/006-ready-blocked-by-unplanned.md": item(why="Ready blocked by needs plan.", kind="bug", ready=True, blocked_by="003-needs-plan"),
        "work/1-planned/007-other-unplanned.md": item(why="Other unplanned.", kind="feature"),
        "work/order.md": ORDER_HEADER + "\n".join([
            "1. 002-blocks-act",
            "2. 001-act",
            "3. 003-needs-plan",
            "4. 007-other-unplanned",
            "5. 006-ready-blocked-by-unplanned",
            "6. 004-ready-feat",
            "7. 005-ready-chain",
        ]) + "\n",
    })
    # Make 001-act blocked by 002-blocks-act
    (tmp_path / "work/2-active/001-act.md").write_text(item(why="Active.", blocked_by="002-blocks-act"))
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == [
        "002-blocks-act",
        "001-act",
        "004-ready-feat",
        "005-ready-chain",
        "003-needs-plan",
        "007-other-unplanned",
        "006-ready-blocked-by-unplanned",
    ]


def test_default_ordering_without_order_file_stacks_each_pile_by_kind_stage_and_replanning(tmp_path):
    fixture(tmp_path, {
        # Ready pile: security > bug > build > tests > architecture > performance > other(feature/none) > docs > chore > polish
        "work/1-planned/001-polish.md": item("stage 1", "Polish.", kind="polish", ready=True),
        "work/1-planned/002-feat-s3.md": item("stage 3", "Feat s3.", kind="feature", ready=True),
        "work/1-planned/003-feat-s2.md": item("stage 2", "Feat s2.", kind="feature", ready=True),
        "work/1-planned/004-perf.md": item("stage 1", "Perf.", kind="performance", ready=True),
        "work/1-planned/005-tests.md": item("stage 2", "Tests.", kind="tests", ready=True),
        "work/1-planned/006-build.md": item("stage 2", "Build.", kind="build", ready=True),
        "work/1-planned/007-bug.md": item("stage 4", "Bug.", kind="bug", ready=True),
        "work/1-planned/008-sec.md": item("unscheduled", "Sec.", kind="security", ready=True),
        "work/1-planned/009-docs.md": item("stage 1", "Docs.", kind="docs", ready=True),
        # Needs plan pile: Replanning first, then kind ladder, then stage
        "work/1-planned/010-np-bug.md": item("stage 3", "NP bug.", kind="bug"),
        "work/1-planned/011-np-replan.md": item("stage 4", "NP replan.", kind="feature", replanning="new edge"),
        "work/1-planned/012-np-feat-s4.md": item("stage 4", "NP feat s4.", kind="feature"),
        "work/1-planned/013-np-feat-s3.md": item("stage 3", "NP feat s3.", kind="feature"),
    })
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == [
        "008-sec",
        "007-bug",
        "006-build",
        "005-tests",
        "004-perf",
        "003-feat-s2",
        "002-feat-s3",
        "009-docs",
        "001-polish",
        "011-np-replan",
        "010-np-bug",
        "013-np-feat-s3",
        "012-np-feat-s4",
    ]


def test_custom_kind_order_and_legacy_top_kinds_fallback_and_none(tmp_path):
    # Custom Kind order with * in the middle
    d1 = tmp_path / "custom"
    fixture(d1, {
        "work/1-planned/001-docs.md": item("stage 1", "Docs.", kind="docs"),
        "work/1-planned/002-feat.md": item("stage 1", "Feat.", kind="feature"),
        "work/1-planned/003-bug.md": item("stage 1", "Bug.", kind="bug"),
    }, agents=STAGES_AGENTS + "Kind order: docs, *, bug\n")
    assert run(d1).returncode == 0
    assert names(d1) == ["001-docs", "002-feat", "003-bug"]

    # Legacy Top kinds: feature, docs (tied at top, before everything else)
    d2 = tmp_path / "legacy"
    fixture(d2, {
        "work/1-planned/001-bug.md": item("stage 1", "Bug.", kind="bug"),
        "work/1-planned/002-docs.md": item("stage 2", "Docs.", kind="docs"),
        "work/1-planned/003-feat.md": item("stage 1", "Feat.", kind="feature"),
    }, agents=STAGES_AGENTS + "Top kinds: feature, docs\n")
    assert run(d2).returncode == 0
    assert names(d2) == ["003-feat", "002-docs", "001-bug"]

    # Kind order: none disables kind stacking (falls back to stage/number)
    d3 = tmp_path / "none"
    fixture(d3, {
        "work/1-planned/001-docs.md": item("stage 1", "Docs.", kind="docs"),
        "work/1-planned/002-sec.md": item("stage 2", "Sec.", kind="security"),
    }, agents=STAGES_AGENTS + "Kind order: none\n")
    assert run(d3).returncode == 0
    assert names(d3) == ["001-docs", "002-sec"]


def test_check_places_new_ready_and_needs_plan_items_by_pile_kind_stage_and_replanning(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-r-bug.md": item("stage 2", "R bug.", kind="bug", ready=True),
        "work/1-planned/002-r-feat.md": item("stage 2", "R feat.", kind="feature", ready=True),
        "work/1-planned/003-np-feat-s3.md": item("stage 3", "NP feat s3.", kind="feature"),
        "work/1-planned/004-np-feat-s4.md": item("stage 4", "NP feat s4.", kind="feature"),
        # New items not yet in order.md:
        "work/1-planned/005-r-tests.md": item("stage 2", "R tests.", kind="tests", ready=True),
        "work/1-planned/006-r-feat2.md": item("stage 2", "R feat 2.", kind="feature", ready=True),
        "work/1-planned/007-np-replan.md": item("stage 4", "NP replan.", kind="feature", replanning="new edge"),
        "work/1-planned/008-np-bug.md": item("stage 3", "NP bug.", kind="bug"),
        "work/1-planned/009-np-feat-s3b.md": item("stage 3", "NP feat s3b.", kind="feature"),
        "work/order.md": ORDER_HEADER + "1. 001-r-bug\n2. 002-r-feat\n3. 003-np-feat-s3\n4. 004-np-feat-s4\n",
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "order.md does not list 005-r-tests; add it directly below 001-r-bug" in result.stderr
    assert "order.md does not list 006-r-feat2; add it directly below 002-r-feat" in result.stderr
    assert "order.md does not list 007-np-replan; add it directly below 006-r-feat2" in result.stderr
    assert "order.md does not list 008-np-bug; add it directly below 007-np-replan" in result.stderr
    assert "order.md does not list 009-np-feat-s3b; add it directly below 003-np-feat-s3" in result.stderr


def test_check_flags_promoted_and_demoted_items_crossing_tier_boundary(tmp_path):
    # Promotion: 005-promoted gained Ready for agent: yes (kind=bug) while still listed below 003-np-feat
    d1 = tmp_path / "promo"
    fixture(d1, {
        "work/1-planned/001-r-bug.md": item("stage 2", "R bug.", kind="bug", ready=True),
        "work/1-planned/002-r-feat.md": item("stage 2", "R feat.", kind="feature", ready=True),
        "work/1-planned/003-np-feat.md": item("stage 3", "NP feat.", kind="feature"),
        "work/1-planned/005-promoted.md": item("stage 2", "Promoted bug.", kind="bug", ready=True),
        "work/order.md": ORDER_HEADER + "1. 001-r-bug\n2. 002-r-feat\n3. 003-np-feat\n4. 005-promoted\n",
    })
    assert run(d1).returncode == 0
    r1 = run(d1, "--check")
    assert r1.returncode == 1
    assert "005-promoted" in r1.stderr and "directly below 001-r-bug" in r1.stderr

    # Demotion: 002-demoted got Replanning: while still listed above 003-r-feat
    d2 = tmp_path / "demo"
    fixture(d2, {
        "work/1-planned/001-r-bug.md": item("stage 2", "R bug.", kind="bug", ready=True),
        "work/1-planned/002-demoted.md": item("stage 2", "Demoted.", kind="feature", replanning="blocked twice"),
        "work/1-planned/003-r-feat.md": item("stage 2", "R feat.", kind="feature", ready=True),
        "work/1-planned/004-np-bug.md": item("stage 3", "NP bug.", kind="bug"),
        "work/order.md": ORDER_HEADER + "1. 001-r-bug\n2. 002-demoted\n3. 003-r-feat\n4. 004-np-bug\n",
    })
    assert run(d2).returncode == 0
    r2 = run(d2, "--check")
    assert r2.returncode == 1
    assert "002-demoted" in r2.stderr and "directly below 003-r-feat" in r2.stderr


import re
from hypothesis import example, given, strategies as st

KINDS = [None, "security", "bug", "build", "tests", "architecture", "performance", "feature", "release", "docs", "chore", "polish"]
STAGES = ("now", "next", "later", "unscheduled")


@st.composite
def open_pipeline(draw):
    n = draw(st.integers(min_value=1, max_value=8))
    names_list = [f"{i + 1:03d}-item" for i in range(n)]
    items = []
    for idx, name in enumerate(names_list):
        folder = draw(st.sampled_from(["active", "planned", "planned", "planned"]))
        state = draw(st.sampled_from(["plain", "ready", "replanning", "waiting"]))
        ready = state == "ready"
        replanning = state == "replanning"
        waiting = state == "waiting"
        # Acyclic blockers: only earlier items in a random topological order
        possible_blockers = names_list[:idx]
        blockers = draw(st.lists(st.sampled_from(possible_blockers), unique=True, max_size=2)) if possible_blockers else []
        stage = draw(st.sampled_from([None, *STAGES]))
        kind = draw(st.sampled_from(KINDS))
        items.append({
            "name": name,
            "path": f"{'2-active' if folder == 'active' else '1-planned'}/{name}.md",
            "folder": folder,
            "status": folder,
            "stage": stage,
            "kind": kind,
            "blockers": blockers,
            "why": "w.",
            "steps": "0/1",
            "ready": ready,
            "replanning": replanning,
            "waiting": waiting,
        })
    # Shuffle item numbering order to avoid assuming blocker number < dependent number
    perm = draw(st.permutations(range(n)))
    remap = {names_list[old]: f"{new + 1:03d}-item" for new, old in enumerate(perm)}
    remapped = []
    for it in items:
        new_name = remap[it["name"]]
        folder_dir = "2-active" if it["folder"] == "active" else "1-planned"
        remapped.append({
            **it,
            "name": new_name,
            "path": f"{folder_dir}/{new_name}.md",
            "blockers": [remap[b] for b in it["blockers"]],
        })
    order_subset = draw(st.permutations([it["name"] for it in remapped]))
    cut = draw(st.integers(min_value=0, max_value=n))
    return remapped, list(order_subset[:cut])


def write_pipeline(root: Path, items: list[dict], order: list[str] | None) -> Path:
    work = root / "work"
    (work / "1-planned").mkdir(parents=True, exist_ok=True)
    (work / "2-active").mkdir(parents=True, exist_ok=True)
    (work / "README.md").write_text(README)
    (work / "0-ideas.md").write_text("# Ideas\n")
    (root / ".bc-agent").mkdir(parents=True, exist_ok=True)
    (root / ".bc-agent/AGENTS.md").write_text("# demo\n\nStages: now, next, later, unscheduled\n")
    for it in items:
        text = item(
            stage=it["stage"],
            why="w.",
            blocked_by=", ".join(it["blockers"]) if it["blockers"] else "nothing",
            kind=it["kind"],
            ready=it["ready"],
            replanning="r" if it["replanning"] else None,
        )
        if it["waiting"]:
            text = text.replace("Done when: x.\n", "Done when: x.\nWaiting on owner: q?\n")
        (work / it["path"]).write_text(text)
    if order is not None:
        (work / "order.md").write_text(ORDER_HEADER + "".join(f"{i + 1}. {s}\n" for i, s in enumerate(order)))
    return work


@given(data=open_pipeline())
def test_property_order_items_respects_blockers_tiers_and_is_fixed_point(tmp_path_factory, data):
    mod = load_module()
    items, listed = data
    root = tmp_path_factory.mktemp("prop_order")
    work = write_pipeline(root, items, listed)
    ordered = mod.order_items(work, [dict(it) for it in items], STAGES, mod.DEFAULT_KIND_BANDS)
    out_names = [it["name"] for it in ordered]
    assert sorted(out_names) == sorted(it["name"] for it in items)

    pos = {name: i for i, name in enumerate(out_names)}
    by_name = {it["name"]: it for it in items}
    waits = {it["name"]: list(it["blockers"]) for it in items}
    tiers = mod.item_tiers(by_name, waits)

    # Every open blocker precedes its dependent
    for it in items:
        for b in it["blockers"]:
            assert pos[b] < pos[it["name"]]

    # Tier monotonicity whenever a later item was already unblocked before an earlier one
    for i, a in enumerate(out_names):
        placed_before = set(out_names[:i])
        for b in out_names[i + 1:]:
            if all(blk in placed_before for blk in waits[b]):
                assert tiers[a] <= tiers[b]

    # Fixed point: writing out_names as work/order.md reproduces the exact same order
    (work / "order.md").write_text(ORDER_HEADER + "".join(f"{i + 1}. {s}\n" for i, s in enumerate(out_names)))
    reordered = mod.order_items(work, [dict(it) for it in items], STAGES, mod.DEFAULT_KIND_BANDS)
    assert [it["name"] for it in reordered] == out_names

    # owner_order_errors accepts every order_items output
    assert mod.owner_order_errors(work, STAGES, mod.DEFAULT_KIND_BANDS) == []


def test_check_flags_transitive_blocker_inversion_through_unlisted_item(tmp_path):
    # Pinned from Hypothesis shrunk counterexample: 005 waits on 003 which waits on 001, with 005 listed above 001.
    fixture(tmp_path, {
        "work/2-active/001-a.md": item(why="A."),
        "work/2-active/003-b.md": item(why="B.", blocked_by="001-a"),
        "work/2-active/005-c.md": item(why="C.", blocked_by="003-b"),
        "work/order.md": ORDER_HEADER + "1. 005-c\n2. 001-a\n",
    })
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "order.md lists 005-c above 001-a, which it waits on" in result.stderr


def pinned_item(name: str, folder: str, ready: bool = False, blockers: tuple[str, ...] = ()) -> dict:
    folder_dir = "2-active" if folder == "active" else "1-planned"
    return {"name": name, "path": f"{folder_dir}/{name}.md", "folder": folder, "status": folder, "stage": None,
            "kind": None, "blockers": list(blockers), "why": "w.", "steps": "0/1", "ready": ready,
            "replanning": False, "waiting": False}


# Pinned Hypothesis counterexample: 003 is ready and waits on active 002, which order.md lists below needs-plan 005,
# so no slot for 003 is both below its blocker and above the needs-plan item.
@example(data=([
    pinned_item("001-item", "active"),
    pinned_item("002-item", "active"),
    pinned_item("003-item", "planned", ready=True, blockers=("001-item", "002-item")),
    pinned_item("004-item", "active"),
    pinned_item("005-item", "planned"),
], ["005-item", "002-item"]))
@given(data=open_pipeline())
def test_property_applying_check_placement_yields_passing_order(tmp_path_factory, data):
    mod = load_module()
    items, listed = data
    # Keep only listed subsets that have no existing (direct or transitive) blocker inversion
    by_name = {it["name"]: it for it in items}
    pos_l = {s: i for i, s in enumerate(listed)}

    def waits_on(n: str, target: str, seen: set[str]) -> bool:
        for b in by_name[n]["blockers"]:
            if b == target or (b not in seen and (seen.add(b) or waits_on(b, target, seen))):
                return True
        return False

    if any(pos_l[b] > pos_l[s] and waits_on(s, b, set()) for s in listed for b in listed):
        return
    root = tmp_path_factory.mktemp("prop_check")
    work = write_pipeline(root, items, listed)
    errors = mod.owner_order_errors(work, STAGES, mod.DEFAULT_KIND_BANDS)
    if not errors:
        return

    # Apply the reported add/move instructions in order
    cur = list(listed)
    for err in errors:
        m = re.match(r"^order\.md lists (\S+) in the wrong tier .*; move it (.+), and move no other line: run `work_index.py --place`$", err)
        if m:
            cur.remove(m.group(1))
    for err in errors:
        m = re.match(r"^order\.md (?:does not list (\S+); add it|lists (\S+) in the wrong tier .*; move it) (.+), and move no other line", err)
        assert m, f"unexpected error format: {err}"
        slug = m.group(1) or m.group(2)
        loc = m.group(3)
        if loc == "at the top":
            cur.insert(0, slug)
        elif loc == "at the bottom":
            cur.append(slug)
        elif loc.startswith("directly below "):
            target = loc.removeprefix("directly below ")
            cur.insert(cur.index(target) + 1, slug)
        elif loc.startswith("directly above "):
            target = loc.removeprefix("directly above ").split(",", 1)[0]
            cur.insert(cur.index(target), slug)
        else:
            raise AssertionError(f"unrecognized loc: {loc}")

    assert mod.main(["--place", str(work)]) == 0
    assert (work / "order.md").read_text() == ORDER_HEADER + "".join(
        f"{i + 1}. {name}\n" for i, name in enumerate(cur)
    )
    assert mod.owner_order_errors(work, STAGES, mod.DEFAULT_KIND_BANDS) == []


def test_place_inserts_missing_item_at_the_check_position(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-bug.md": item(kind="bug"),
        "work/1-planned/002-docs.md": item(kind="docs"),
        "work/1-planned/003-feature.md": item(kind="feature"),
        "work/order.md": "1. 001-bug\n2. 002-docs\n",
    })
    assert "add it directly below 001-bug" in run(tmp_path, "--check").stderr
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    assert "placed 003-feature directly below 001-bug" in result.stdout.splitlines()
    assert (tmp_path / "work/order.md").read_text() == "1. 001-bug\n2. 003-feature\n3. 002-docs\n"


def test_place_moves_wrong_tier_without_reordering_other_lines(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-ready.md": item(ready=True),
        "work/1-planned/002-needs-plan.md": item(),
        "work/1-planned/003-other.md": item(),
        "work/order.md": "# Ranking\n1. 002-needs-plan\n\nNote\n2. 003-other\n3. 001-ready\n\nFooter\n",
    })
    order = tmp_path / "work/order.md"
    order.write_bytes(order.read_bytes().replace(b"\n", b"\r\n"))
    assert "move it at the top" in run(tmp_path, "--check").stderr
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    assert "placed 001-ready at the top" in result.stdout.splitlines()
    assert order.read_bytes() == b"# Ranking\r\n1. 001-ready\r\n2. 002-needs-plan\r\n\r\nNote\r\n3. 003-other\r\n\r\nFooter\r\n"


def test_place_copies_neighbour_number_in_a_nonconsecutive_list(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-bug.md": item(kind="bug"),
        "work/1-planned/002-docs.md": item(kind="docs"),
        "work/1-planned/003-feature.md": item(kind="feature"),
        "work/order.md": "7. 001-bug\n42. 002-docs\n",
    })
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "work/order.md").read_text() == "7. 001-bug\n7. 003-feature\n42. 002-docs\n"


@pytest.mark.parametrize(("order", "error"), [
    ("1. 009-unknown\n", "names unknown item 009-unknown"),
    ("1. 001-waiter\n2. 001-waiter\n", "names 001-waiter more than once"),
    ("1. 001-waiter\n2. 002-blocker\n", "lists 001-waiter above 002-blocker"),
])
def test_place_refuses_unfixable_order_without_writing(tmp_path, order, error):
    fixture(tmp_path, {
        "work/1-planned/001-waiter.md": item(blocked_by="002-blocker"),
        "work/1-planned/002-blocker.md": item(),
        "work/1-planned/003-missing.md": item(),
        "work/order.md": order,
    })
    result = run(tmp_path, "--place")
    assert result.returncode != 0
    assert error in result.stderr
    assert (tmp_path / "work/order.md").read_bytes() == order.encode()


@pytest.mark.parametrize(("blocker", "error"), [
    ("999-typo", "names unknown item 999-typo"),
    ("003-dropped", "names dropped item 003-dropped"),
    ("002-new", "names the item itself"),
])
def test_place_refuses_invalid_blocker_without_writing(tmp_path, blocker, error):
    order = b"1. 001-blocker\n"
    fixture(tmp_path, {
        "work/1-planned/001-blocker.md": item(kind="feature"),
        "work/1-planned/002-new.md": item(kind="security", blocked_by=blocker),
        "work/4-dropped/2026-12/003-dropped.md": "# Dropped\n\n## Outcome\n\nDropped by owner.\n",
        "work/order.md": order.decode(),
    })
    result = run(tmp_path, "--place")
    assert result.returncode == 1, result.stdout
    assert f"1-planned/002-new.md: Blocked by {error}" in result.stderr
    assert (tmp_path / "work/order.md").read_bytes() == order


def test_place_then_regenerate_passes_check_and_place_is_now_silent(tmp_path):
    fixture(tmp_path, {
        "work/1-planned/001-bug.md": item(kind="bug"),
        "work/1-planned/002-docs.md": item(kind="docs"),
        "work/1-planned/003-feature.md": item(kind="feature"),
        "work/order.md": "# Ranking\n1. 002-docs\n",
    })
    readme = tmp_path / "work/README.md"
    before = readme.read_bytes()
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    assert readme.read_bytes() == before
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr
    order = tmp_path / "work/order.md"
    before = order.read_bytes()
    result = run(tmp_path, "--place")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
    assert order.read_bytes() == before


def test_place_reports_missing_order_file_without_creating_it(tmp_path):
    fixture(tmp_path, {"work/1-planned/001-item.md": item()})
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    assert "No work/order.md" in result.stdout
    assert not (tmp_path / "work/order.md").exists()


def test_folder_readiness_keeps_blocked_ready_item_in_draft_order_tier(tmp_path):
    fixture(tmp_path, {
        "work/1-drafts/001-draft.md": item(),
        "work/1-ready/002-blocked.md": item(blocked_by="001-draft").replace("\n\n## Steps", "\nDependencies: none new\n\n## Steps"),
        "work/1-ready/003-ready.md": item().replace("\n\n## Steps", "\nDependencies: none new\n\n## Steps"),
        "work/order.md": ORDER_HEADER + "1. 001-draft\n2. 002-blocked\n",
    })
    result = run(tmp_path, "--place")
    assert result.returncode == 0, result.stderr
    result = run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert names(tmp_path) == ["003-ready", "001-draft", "002-blocked"]
    table = (tmp_path / "work/README.md").read_text()
    assert "1-ready/002-blocked.md) | ready | [001-draft]" in table
    assert "1-drafts/001-draft.md) | draft |" in table
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr


@given(data=open_pipeline())
def test_property_folder_split_preserves_legacy_order_without_forced_demotions(tmp_path_factory, data):
    mod = load_module()
    items, listed = data
    root = tmp_path_factory.mktemp("prop_layout")
    legacy = write_pipeline(root / "legacy", items, listed)
    files = {"work/order.md": (legacy / "order.md").read_text(), "work/1-drafts/.gitkeep": "", "work/1-ready/.gitkeep": ""}
    for entry in items:
        folder = "2-active" if entry["folder"] == "active" else "1-ready" if entry["ready"] else "1-drafts"
        text = (legacy / entry["path"]).read_text().replace("Ready for agent: yes\n", "")
        files[f"work/{folder}/{entry['name']}.md"] = text
    modern = fixture(root / "modern", files, agents=(legacy.parent / ".bc-agent/AGENTS.md").read_text())
    assert mod.main([str(legacy)]) == 0
    assert mod.main([str(modern / "work")]) == 0
    assert names(modern) == names(legacy.parent)
