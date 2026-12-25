"""A public skill body needs neither the kernel nor a repository checkout to be followed."""
import importlib.util
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
spec = importlib.util.spec_from_file_location("lint_standalone", Path(__file__).resolve().parents[1] / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def check(root, text, name="SKILL.md", deployed="yes"):
    """Lint one skill, `alpha`, whose body file `name` holds `text`."""
    kernel = root / "concepts/agent-kernel/body/AGENT-KERNEL.md"
    body = root / "concepts/alpha/body"
    for folder in (kernel.parent, body):
        folder.mkdir(parents=True, exist_ok=True)
    kernel.write_text("# Agent Kernel\n\n## Verification\n\n## Storage safety\n")
    (body.parent / "CONCEPT.md").write_text(f"---\ndeployed: {deployed}\n---\n")
    (body / "SKILL.md").write_text("# Alpha\n")
    (body / name).write_text(text)
    issues = []
    lint.lint_standalone_skills(issues, root)
    return issues


# Sentences from the skills as they were before the repairs (commit 44c44673).
@pytest.mark.parametrize("text", [
    "Run every fast suite before the full gate, as the kernel's Verification section says.",
    "Once every fast suite passes on that tree (kernel Verification), start the full gate.",
    "Run missing relevant checks under kernel Storage safety, and read the output.",
    "The kernel's Storage safety and Verification sections set the floor.",
    "`agent-kernel` owns that boundary and the final-response contract.",
])
def test_kernel_pointer_is_an_error_with_its_line(tmp_path, text):
    issues = check(tmp_path, f"# Alpha\n\n{text}\n")
    assert [i.severity for i in issues] == ["ERROR"]
    assert "concepts/alpha/body/SKILL.md:3:" in issues[0].message
    assert "kernel" in issues[0].message


@pytest.mark.parametrize("text", [
    "Do not apply it to skill bodies, kernels or gates.",
    "Verification of a Linux kernel module needs a reboot.",
    "Verify it. <!-- repeated-text-allow: agent-kernel — restates the kernel's Verification rule -->",
    "<!--\ncopied from agent-kernel\n-->\nVerify it.",
    "Install `agent-kernel`. <!-- standalone-allow: optional install offer -->",
])
def test_bare_word_comments_and_marked_mentions_pass(tmp_path, text):
    assert check(tmp_path, text) == []


@pytest.mark.parametrize("name,text", [
    ("SKILL.md", 'cp "$AGENT_CONCEPTS/concepts/alpha/body/run.py" scripts/'),
    ("MIGRATIONS.md", 'cp "$AGENT_CONCEPTS"/concepts/alpha/body/{run,walk}.py scripts/'),
    ("SKILL.md", 'python3 "${AGENT_CONCEPTS}/concepts/alpha/body/run.py"'),
    ("scaffold.py", 'PAGE = "Use `<agent-concepts>/concepts/alpha/body/FORMAT.md`."'),
    ("scaffold.py", 'PAGE = "See `$AGENT_CONCEPTS/docs/guides/pipeline.md` for the loop."'),
    ("run.service", """ExecStart=/usr/bin/bash -c 'exec "$AGENT_CONCEPTS/concepts/alpha/body/run.sh"'"""),
])
def test_checkout_path_is_an_error_in_any_body_file(tmp_path, name, text):
    issues = check(tmp_path, f"\n{text}\n", name)
    assert [i.severity for i in issues] == ["ERROR"]
    assert f"concepts/alpha/body/{name}:2:" in issues[0].message
    assert "checkout" in issues[0].message


@pytest.mark.parametrize("name,text", [
    ("SKILL.md", 'for d in ${AGENT_CONCEPTS:+"$AGENT_CONCEPTS/concepts/alpha/body"} "$HOME/skills/alpha"; do'),
    ("SKILL.md", 'it tries an optional `AGENT_CONCEPTS` checkout first; `if [ -n "${AGENT_CONCEPTS:-}" ]`'),
    ("SKILL.md", "`pi install <agent-concepts checkout or package source>`"),
    ("SKILL.md", 'python3 "<skill-dir>/run.py"; ls ~/.config/agent-concepts/overlays/'),
    ("SKILL.md", "Use `$AGENT_CONCEPTS/x` as an override. <!-- standalone-allow: optional override -->"),
    ("scaffold.py", 'OLD = "`$AGENT_CONCEPTS/x`"  # standalone-allow: recognizes earlier pages'),
])
def test_optional_checkout_and_install_text_pass(tmp_path, name, text):
    assert check(tmp_path, text, name) == []


def test_optional_form_does_not_hide_a_required_path_on_the_same_line(tmp_path):
    text = '${AGENT_CONCEPTS:+"$AGENT_CONCEPTS/a"} "$AGENT_CONCEPTS/b"'
    assert len(check(tmp_path, text)) == 1


@pytest.mark.parametrize("marker", ["<!-- standalone-allow: -->", "<!-- standalone-allow -->"])
def test_marker_without_a_reason_does_not_count(tmp_path, marker):
    assert len(check(tmp_path, f"Follow `agent-kernel`. {marker}")) == 1


def test_undeployed_concept_is_not_checked(tmp_path):
    assert check(tmp_path, "Follow `agent-kernel`.", deployed="no") == []
