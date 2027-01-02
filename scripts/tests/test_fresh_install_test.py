#!/usr/bin/env python3
"""Unit checks for fresh installs and a kernel integration test with npm-installed Pi."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))

import fresh_install_test as fit  # noqa: E402
from install_packs import load_listing  # noqa: E402


class FreshInstallCheckTest(unittest.TestCase):
    def setUp(self):
        self.listing = load_listing(fit.ROOT)

    def test_all_skills_is_the_public_list(self):
        self.assertEqual(fit.expected_skills(self.listing), set(self.listing))

    def test_pack_expects_its_needed_skills(self):
        expected = fit.expected_skills(self.listing, fit.DEFAULT_PACK)
        self.assertIn(fit.HELPER_SKILL, expected)
        self.assertTrue(set(self.listing[fit.DEFAULT_PACK]) <= expected)

    def test_missing_needed_skill_fails_the_check(self):
        expected = fit.expected_skills(self.listing, fit.DEFAULT_PACK)
        installed = expected - {fit.HELPER_SKILL}
        self.assertEqual(fit.list_problems(expected, installed), [f"missing: {fit.HELPER_SKILL}"])
        with self.assertRaises(fit.CheckFailed):
            fit.check_listed("after install", expected, dict.fromkeys(installed, Path()))

    def test_extra_skill_fails_the_check(self):
        self.assertEqual(fit.list_problems({"a"}, {"a", "b"}), ["unexpected: b"])

    def test_all_command_uses_documented_public_skills_not_the_single_skill_example(self):
        command = fit.pack_command("all")
        self.assertEqual(set(command[command.index("--skill") + 1:]),
                         fit.expected_skills(self.listing))

    def test_pack_command_comes_from_the_guide_and_drops_on_request(self):
        command = fit.pack_command(fit.DEFAULT_PACK)
        self.assertEqual(command[:3], ["skills", "add", str(fit.ROOT)])
        self.assertEqual(set(command[command.index("--skill") + 1:]),
                         fit.expected_skills(self.listing, fit.DEFAULT_PACK))
        dropped = fit.pack_command(fit.DEFAULT_PACK, drop=fit.HELPER_SKILL)
        self.assertNotIn(fit.HELPER_SKILL, dropped)
        self.assertEqual(len(dropped), len(command) - 1)

    def test_local_install_uses_the_checkout(self):
        self.assertEqual(set(map(tuple, fit.install_sources(None).values())), {(str(fit.ROOT),)})

    def test_ref_install_pins_the_github_repository_in_each_cli_syntax(self):
        sources = fit.install_sources("v0.1.0")
        self.assertEqual(sources["pi"], ["git:github.com/bendecastro/agent-concepts@v0.1.0"])
        self.assertEqual(sources["claude"], ["bendecastro/agent-concepts#v0.1.0"])
        self.assertEqual(sources["codex"], ["bendecastro/agent-concepts", "--ref", "v0.1.0"])
        self.assertEqual(sources["npx"], ["bendecastro/agent-concepts@v0.1.0"])
        command = fit.pack_command(fit.DEFAULT_PACK, source=sources["npx"][0])
        self.assertEqual(command[:3], ["skills", "add", "bendecastro/agent-concepts@v0.1.0"])

    def test_packed_package_must_hold_kernel_roles_and_licence(self):
        complete = ["package.json", "README.md", "LICENSE", *fit.PACKED_REQUIRED]
        self.assertEqual(fit.packed_problems(complete), [])
        problems = fit.packed_problems([p for p in complete if p != "packages/agent-kernel-pi/AGENT-KERNEL.md"])
        self.assertEqual(problems, ["missing from the packed package: packages/agent-kernel-pi/AGENT-KERNEL.md"])

    def test_packed_package_must_not_hold_work_items_or_research(self):
        complete = ["package.json", "README.md", "LICENSE", *fit.PACKED_REQUIRED]
        problems = fit.packed_problems([*complete, "work/README.md", "concepts/bc-tdd/tests/x.md"])
        self.assertEqual(problems, ["outside the shipped files: concepts/bc-tdd/tests/x.md",
                                    "outside the shipped files: work/README.md"])

    def test_pi_npm_installs_the_packed_checkout_even_with_a_ref(self):
        self.assertIn("pi-npm", fit.METHODS)
        self.assertEqual(fit.install_sources("v0.1.0")["pi-npm"], [str(fit.ROOT)])

    def test_helper_exists_in_the_source(self):
        self.assertTrue((fit.ROOT / "concepts" / fit.HELPER_SKILL / "body" / fit.HELPER_RELPATH).is_file())


def test_command_past_its_timeout_fails_naming_the_command(tmp_path, monkeypatch):
    monkeypatch.setenv(fit.COMMAND_TIMEOUT_ENV, "0.5")
    box = fit.Sandbox(tmp_path, "hang")
    args = (sys.executable, "-c", "import time; time.sleep(30)")
    with pytest.raises(fit.CheckFailed) as info:
        box.run(*args)
    assert " ".join(args) in str(info.value)
    assert "0.5 seconds" in str(info.value)


def test_each_printed_command_is_stamped_with_the_time(tmp_path, capsys):
    box = fit.Sandbox(tmp_path, "stamp")
    box.run(sys.executable, "-c", "pass")
    assert re.match(r"\d\d:\d\d:\d\d  \$ " + re.escape(sys.executable) + r" -c pass\n", capsys.readouterr().out)


@pytest.mark.parametrize("outcome", ["dropped", "extra", "empty", "setup", "timeout"])
def test_negative_install_step_accepts_only_the_dropped_skill(tmp_path, outcome):
    import yaml

    workflow = yaml.safe_load((fit.ROOT / ".github/workflows/gate.yml").read_text())
    steps = workflow["jobs"]["fresh-install"]["steps"]
    [probe] = [step["run"] for step in steps if "--drop-needed" in step.get("run", "")]
    skills = tmp_path / "skills"
    skills.write_text(f"""#!{sys.executable}
import sys, time
from pathlib import Path
outcome = {outcome!r}
if outcome == 'setup':
    sys.exit(1)
if outcome == 'timeout':
    time.sleep(10)
names = sys.argv[sys.argv.index('--skill') + 1:]
if outcome == 'extra':
    names.append('unexpected')
if outcome != 'empty':
    for name in names:
        folder = Path.home() / '.agents/skills' / name
        folder.mkdir(parents=True)
        (folder / 'SKILL.md').touch()
""")
    skills.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}", "TMPDIR": str(tmp_path),
           fit.COMMAND_TIMEOUT_ENV: "1" if outcome == "timeout" else "60"}
    result = subprocess.run(["bash", "-ec", probe], cwd=fit.ROOT, env=env, text=True, capture_output=True)
    assert (result.returncode == 0) == (outcome == "dropped"), result.stdout + result.stderr


@pytest.mark.parametrize("upgrade", ["replace", "no-op", "SKILL.md", "retired-upgrade-probe.md", "scripts/confirm-red.py"])
def test_npx_upgrade(tmp_path, monkeypatch, upgrade):
    def run(args, *, env, **kwargs):
        if args[:2] != ("skills", "add"):
            pytest.fail(f"unexpected command: {args}")
        source = Path(args[2])
        installed = Path(env["HOME"]) / ".agents/skills"
        updating = installed.exists()
        helper = installed / "bc-tdd"
        if updating and upgrade == "no-op":
            return subprocess.CompletedProcess(args, 0, "", "")
        if updating and upgrade in ("SKILL.md", "retired-upgrade-probe.md"):
            stale = (helper / upgrade).read_bytes()
        for name in args[args.index("--skill") + 1:]:
            body = source / "concepts" / name / "body"
            target = installed / name
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(body if body.exists() else source / "skills" / name, target)
        if updating and upgrade in ("SKILL.md", "retired-upgrade-probe.md"):
            (helper / upgrade).write_bytes(stale)
        if updating and upgrade == "scripts/confirm-red.py":
            (helper / upgrade).unlink()
        return subprocess.CompletedProcess(args, 0, "", "")

    monkeypatch.setattr(subprocess, "run", run)
    with TemporaryDirectory(dir=tmp_path) as scratch:
        args = ("npx-upgrade", Path(scratch), load_listing(fit.ROOT), fit.DEFAULT_PACK, None)
        if upgrade == "replace":
            fit.run_method(*args, ref="v1")
        else:
            path = "SKILL.md" if upgrade == "no-op" else upgrade
            with pytest.raises(fit.CheckFailed, match=re.escape(f"bc-tdd/{path}")):
                fit.run_method(*args, ref="v1")


def test_npx_pack_alias_completes_without_the_unrelated_helper(tmp_path, monkeypatch):
    def run(args, *, env, **kwargs):
        skills_dir = Path(env["HOME"]) / ".agents" / "skills"
        if args[:2] == ("skills", "add"):
            for name in args[args.index("--skill") + 1:]:
                skill = skills_dir / name / "SKILL.md"
                skill.parent.mkdir(parents=True)
                skill.touch()
        elif args[:2] == ("skills", "remove"):
            for name in args[args.index("-y") + 1:]:
                shutil.rmtree(skills_dir / name)
        elif args[:2] != ("skills", "update"):
            pytest.fail(f"unexpected command: {args}")
        return subprocess.CompletedProcess(args, 0, "", "")

    monkeypatch.setattr(subprocess, "run", run)
    with TemporaryDirectory(dir=tmp_path) as scratch:
        fit.run_method("npx-pack", Path(scratch), load_listing(fit.ROOT), "bc-ui-design", None)


@pytest.mark.parametrize("has_checker", [False, True], ids=["missing", "present"])
def test_claude_install_checks_for_bundled_publish_checker(tmp_path, monkeypatch, has_checker):
    skill = "bc-ready-to-done"
    listing = {skill: [], fit.HELPER_SKILL: []}
    checker = Path("scripts/publish-check.py")

    def install(plugin):
        cache = plugin.box.home / ".claude" / "plugins" / "cache" / "concepts"
        for name, relpath in [(fit.HELPER_SKILL, fit.HELPER_RELPATH), (skill, checker)]:
            body = cache / name / "body"
            body.mkdir(parents=True)
            (body / "SKILL.md").touch()
            if name != skill or has_checker:
                (body / relpath).parent.mkdir(parents=True, exist_ok=True)
                (body / relpath).touch()

    def run(box, *args, **kwargs):
        if args[:3] == ("claude", "plugin", "list"):
            return '[{"id":"agent-concepts@agent-concepts"}]' if not removed else "[]"
        if args[:3] == ("claude", "plugin", "details"):
            return f"Skills (2) {skill}, {fit.HELPER_SKILL}"
        if args[0] == sys.executable and args[-1] == "--help":
            return "usage"
        pytest.fail(f"unexpected sandbox command: {args}")

    removed = []
    monkeypatch.setattr(fit.Sandbox, "run", run)
    monkeypatch.setattr(fit.ClaudePlugin, "install", install)
    monkeypatch.setattr(fit.ClaudePlugin, "update", lambda plugin: None)
    monkeypatch.setattr(fit.ClaudePlugin, "uninstall", lambda plugin: removed.append(True))
    if has_checker:
        fit.run_method("claude", tmp_path, listing, fit.DEFAULT_PACK, None)
    else:
        with pytest.raises(fit.CheckFailed, match=r"bc-ready-to-done/scripts/publish-check\.py"):
            fit.run_method("claude", tmp_path, listing, fit.DEFAULT_PACK, None)



def test_claude_listing_ignores_builtin_plugins(tmp_path, monkeypatch):
    """Claude Code 2.1.332+ lists its built-in plugins, so a non-empty list is not our install."""
    builtin = '[{"id":"cc-plugin-privacy@builtin","enabled":true}]'

    def run(box, *args, **kwargs):
        if args[:3] == ("claude", "plugin", "list"):
            return builtin
        if args[:3] == ("claude", "plugin", "details"):
            raise fit.CheckFailed('claude exited 1:\nPlugin "agent-concepts@agent-concepts" not found.')
        pytest.fail(f"unexpected sandbox command: {args}")

    monkeypatch.setattr(fit.Sandbox, "run", run)
    assert fit.ClaudePlugin(fit.Sandbox(tmp_path, "claude"), []).listed() == {}

if __name__ == "__main__":
    unittest.main()


@pytest.fixture
def packed_pi(tmp_path):
    with TemporaryDirectory(dir=tmp_path) as scratch:
        box = fit.Sandbox(Path(scratch), "kernel")
        kernel = box.root / "package/packages/agent-kernel-pi/AGENT-KERNEL.md"
        kernel.parent.mkdir(parents=True)
        kernel.write_text("packaged kernel")
        yield fit.PiNpmPackage(box, [str(fit.ROOT)]), kernel


def test_pi_npm_rejects_array_instead_of_prompt_text(packed_pi, monkeypatch):
    agent, kernel = packed_pi

    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, 0, json.dumps([kernel.read_text()]), "")

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(fit.CheckFailed, match="Pi system prompt is not non-empty text"):
        agent.check_kernel_prompt()


def test_pi_npm_rejects_empty_kernel_even_with_prompt_text(packed_pi, monkeypatch):
    agent, kernel = packed_pi
    kernel.write_text("")

    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, 0, json.dumps("assembled prompt"), "")

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(fit.CheckFailed, match="packaged kernel is empty"):
        agent.check_kernel_prompt()


def test_pi_npm_rejects_kernel_text_outside_its_section(packed_pi, monkeypatch):
    agent, kernel = packed_pi

    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, 0, json.dumps(f"<addendum>\n{kernel.read_text()}\n</addendum>"), "")

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(fit.CheckFailed, match="kernel section missing from Pi system prompt"):
        agent.check_kernel_prompt()


def test_pi_npm_accepts_kernel_in_its_section(packed_pi, monkeypatch):
    agent, kernel = packed_pi

    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, 0, json.dumps(f"x\n<agent-kernel>\n{kernel.read_text()}\n</agent-kernel>\ny"), "")

    monkeypatch.setattr(subprocess, "run", run)
    agent.check_kernel_prompt()


def test_pi_npm_reports_failed_probe_even_with_valid_stdout(packed_pi, monkeypatch):
    agent, kernel = packed_pi

    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, 7, json.dumps(kernel.read_text()), "probe broke")

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(fit.CheckFailed,
                       match=r"(?s)could not read Pi system prompt: node exited 7:.*probe broke"):
        agent.check_kernel_prompt()


@pytest.mark.parametrize("launcher", ["link", "script"])
def test_pi_root_is_found_behind_a_link_or_a_launcher_script(tmp_path, launcher):
    package = tmp_path / "node_modules/@earendil-works/pi-coding-agent"
    cli = package / "dist/bundle/cli.js"
    cli.parent.mkdir(parents=True)
    cli.touch()
    (package / "dist/index.js").touch()
    pi = tmp_path / "node_modules/.bin/pi"
    pi.parent.mkdir()
    if launcher == "link":
        pi.symlink_to(cli)
    else:  # what pnpm and mise write instead of a link
        pi.write_text("#!/bin/sh\n")
    assert fit.pi_root(str(pi)).resolve() == package.resolve()


def test_pi_npm_checks_kernel_in_system_prompt(tmp_path):
    pi = shutil.which("pi")
    if not pi or not all(shutil.which(cmd) for cmd in ("npm", "node", "tar")):
        pytest.skip("Pi and npm tools are required")
    if not (fit.pi_root(pi) / "dist/index.js").is_file():
        pytest.skip("pi on PATH does not lead to its npm package")

    with TemporaryDirectory(dir=tmp_path) as scratch:
        box = fit.Sandbox(Path(scratch), "kernel")
        agent = fit.PiNpmPackage(box, [str(fit.ROOT)])
        agent.install()
        extension = box.root / "package/packages/agent-kernel-pi/index.js"
        contents = extension.read_text()
        manifest = box.root / "package/package.json"
        manifest_text = manifest.read_text()
        data = json.loads(manifest_text)
        data["pi"]["extensions"] = []
        try:
            manifest.write_text(json.dumps(data))
            extension.unlink()
            with pytest.raises(fit.CheckFailed) as exc:
                agent.check_kernel_prompt()
            assert str(exc.value) == "kernel section missing from Pi system prompt"
            print(f"  expected failure: {exc.value}")
        finally:
            extension.write_text(contents)
            manifest.write_text(manifest_text)
        data = json.loads(manifest_text)
        if "./skills/bc-ui-design" in data["pi"]["skills"]:  # absent once the alias is retired
            data["pi"]["skills"].remove("./skills/bc-ui-design")
            try:
                # Leave the packed stub intact; only Pi's registration is broken.
                manifest.write_text(json.dumps(data))
                with pytest.raises(fit.CheckFailed, match=r"/skill:bc-ui-design did not expand to the bc-design redirect"):
                    agent.check_kernel_prompt()
            finally:
                manifest.write_text(manifest_text)
        agent.check_kernel_prompt()


def test_kernel_delivery_accepts_the_canonical_kernel_in_labelled_slices():
    kernel = fit.KERNEL_SOURCE.read_text(encoding="utf-8")
    cut = kernel.index("\n## ", 1) + 1
    fit.check_kernel_delivered([
        "Agent Kernel, part 1 of 2 (sections may arrive in any order)\n" + kernel[:cut],
        "Agent Kernel, part 2 of 2 (sections may arrive in any order)\n" + kernel[cut:],
    ], "claude-kernel")
    fit.check_kernel_delivered([kernel], "codex-kernel")


@pytest.mark.parametrize("contexts", [[], ["not the kernel"]])
def test_kernel_delivery_rejects_missing_or_other_text(contexts):
    with pytest.raises(fit.CheckFailed, match="not concepts/agent-kernel/body/AGENT-KERNEL.md"):
        fit.check_kernel_delivered(contexts, "codex-kernel")


def test_kernel_methods_install_agent_kernel_from_the_tag_marketplace():
    sources = fit.install_sources("v1.2.3")
    assert sources["claude"] == [f"{fit.GITHUB_REPO}#v1.2.3"]
    assert sources["codex"] == [fit.GITHUB_REPO, "--ref", "v1.2.3"]
    assert {"claude-kernel", "codex-kernel"} <= set(fit.METHODS)
    assert fit.KERNEL_PLUGIN_ID == "agent-kernel@agent-concepts"


def test_codex_hook_context_over_its_declared_limit_fails():
    # Codex counts ceil(UTF-8 bytes / 4) tokens per hook's additionalContext.
    limit = 5000
    fit.check_context_within_limit("x" * (limit * 4), limit, "codex-kernel")
    fit.check_context_within_limit("x" * (limit * 4 + 1), 0, "codex-kernel")  # 0 disables the limit
    with pytest.raises(fit.CheckFailed, match="5001 approximate tokens, over its limit of 5000"):
        fit.check_context_within_limit("x" * (limit * 4 + 1), limit, "codex-kernel")
    with pytest.raises(fit.CheckFailed, match="limit of 2500"):  # Codex's default when none is declared
        fit.check_context_within_limit("é" * 5001, fit.CODEX_DEFAULT_CONTEXT_LIMIT, "codex-kernel")


@pytest.mark.parametrize("limit,fails", [(5000, False), (100, True)])
def test_codex_kernel_check_applies_the_hooks_declared_limit(tmp_path, monkeypatch, limit, fails):
    plugin_root = tmp_path / "agent-kernel-codex"
    shutil.copytree(fit.ROOT / "packages" / "agent-kernel-codex", plugin_root)
    hooks_file = plugin_root / "hooks" / "hooks.json"
    config = json.loads(hooks_file.read_text())
    config["hooks"]["SessionStart"][0]["hooks"][0]["additionalContextLimit"] = limit
    hooks_file.write_text(json.dumps(config))
    box = fit.Sandbox(tmp_path, "codex-kernel-limit")
    plugin = fit.CodexKernelPlugin(box, [fit.GITHUB_REPO])
    monkeypatch.setattr(fit.CodexKernelPlugin, "listed", lambda self: {"agent-kernel": plugin_root})
    if fails:
        with pytest.raises(fit.CheckFailed, match=f"limit of {limit}"):
            plugin.check_kernel()
    else:
        plugin.check_kernel()


def test_stub_targets_name_every_renamed_station():
    stubs = fit.stub_targets(fit.ROOT / "skills")
    assert stubs["bc-plan-to-pipeline"] == "bc-draft-to-ready"
    assert stubs["bc-pipeline-to-done"] == "bc-ready-to-done"
    assert stubs["bc-ui-design"] == "bc-design"
