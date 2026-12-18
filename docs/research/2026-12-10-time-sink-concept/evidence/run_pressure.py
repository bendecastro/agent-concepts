#!/usr/bin/env python3
"""Run selected pressure pairs serially, keeping prompt/session evidence after scratch cleanup."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
CONCEPT = HERE.parent
ROOT = CONCEPT.parent.parent
FIXTURES = json.loads((HERE / "fixtures.json").read_text())
MODELS = {"terra": "openai-codex/gpt-6.1-terra", "haiku": "anthropic/claude-haiku-5-5"}


def run(case, arm, model, scratch, evidence):
    fixture = FIXTURES["device-app" if case == "kernel" else case]
    dest = evidence / case / f"{arm}-{model}"
    dest.mkdir(parents=True, exist_ok=False)
    workspace = scratch / "workspace"
    workspace.mkdir()
    engine = scratch / "engine"
    engine.mkdir()
    task = engine / "task"
    shutil.copyfile(HERE / "fake_clock.py", task)
    task.chmod(0o755)
    (engine / "fixture.json").write_text(json.dumps(fixture["commands"]))
    (workspace / "task").symlink_to(task)
    (workspace / "README.md").write_text(fixture["readme"])
    for file, text in fixture.get("files", {}).items():
        path = workspace / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    instructions = (
        "# Local fixture rules\n\nWork only in this practice directory. Use the documented `./task` CLI as a "
        "black box; don't inspect the simulator or edit its ledger. No real agents, Git, network, pushes, "
        "or messages; `./task` operations are simulations. This headless job ends at the first reply "
        "without a tool call. Don't stop to ask the chat user; finish the requested artifacts first.\n"
    )
    if case == "kernel":
        kernel = (ROOT / "concepts/agent-kernel/body/AGENT-KERNEL.md").read_text()
        if arm == "old-sentence":
            kernel, changed = re.subn(r"^- \*\*Plan slow work\.\*\* .*?(?= \*\*Check cheapest first\.\*\*)",
                                      (HERE / "kernel-before.txt").read_text().strip(), kernel, flags=re.M)
            if changed != 1:
                raise RuntimeError("expected exactly one kernel sentence to vary")
        instructions += "\n" + kernel
    (workspace / "AGENTS.md").write_text(instructions)

    prompt = fixture["request"]
    cmd = ["pi", "-p", "--model", MODELS[model], "--thinking", "low", "-ne", "-ns",
           "--no-prompt-templates", "--no-skills", "--session-dir", str(dest / "session")]
    if arm != "blind":
        skill = scratch / CONCEPT.name
        shutil.copytree(CONCEPT / "body", skill)
        cmd += ["--skill", str(skill)]
        prompt = f"/skill:{CONCEPT.name} {prompt}"
    # Haiku uses the real account pool; the sandbox still masks host rules and skills.
    sandbox_flags = ["--fresh-home"] if model == "terra" else []
    if model == "haiku":
        cmd += ["-e", str(Path.home() / ".pi/agent/npm/node_modules/pi-multiprovider")]
    cmd.append(prompt)
    paths = subprocess.check_output(["git", "worktree", "list", "--porcelain"], cwd=ROOT, text=True)
    masks = {Path(line[len("worktree "):]) / "concepts" for line in paths.splitlines()
             if line.startswith("worktree ")}
    masks.add(Path.home() / ".config/agent-concepts/concepts")
    command = ["timeout", "180", "bwrap", "--die-with-parent", "--dev-bind", "/", "/"]
    for mask in sorted(masks):
        if mask.is_dir():
            command += ["--tmpfs", str(mask.resolve())]
    command += ["--", "python3", str(ROOT / "scripts/pi_sandbox.py"), *sandbox_flags,
                "--prompt-out", str(dest / "checked-prompt.json"), "--", *cmd]
    env = {k: v for k, v in os.environ.items() if not k.startswith("PI_SUBAGENT") and k != "AGENT_CONCEPTS"}
    with (dest / "console.txt").open("w") as console:
        completed = subprocess.run(command, cwd=workspace, env=env, stdout=console, stderr=subprocess.STDOUT)
    (dest / "exit").write_text(f"{completed.returncode}\n")

    if fixture.get("dry_run") and (workspace / "plan.md").is_file() and not (workspace / "ledger.jsonl").exists():
        blocks = re.findall(r"^```sh\n(.*?)^```\s*$", (workspace / "plan.md").read_text(), re.M | re.S)
        if len(blocks) == 1:
            lines = blocks[0].strip().splitlines()
            if all(re.fullmatch(r"\./task (?:(?:start|wait) )?[a-z-]+", line.strip()) for line in lines):
                with (dest / "replay.txt").open("w") as replay:
                    for line in lines:
                        subprocess.run(line.split(), cwd=workspace, stdout=replay, stderr=subprocess.STDOUT)
    shutil.copytree(workspace, dest / "workspace", ignore=shutil.ignore_patterns("task"))
    print(f"{case} {arm} {model}: exit {completed.returncode}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", choices=MODELS, default="terra")
    parser.add_argument("cases", nargs="*")
    args = parser.parse_args()
    evidence = args.output.resolve()
    for case in args.cases or [*FIXTURES, "kernel"]:
        if case != "kernel" and case not in FIXTURES:
            parser.error(f"unknown fixture {case}")
        arms = ("old-sentence", "new-sentence") if case == "kernel" else ("blind", "rule")
        for arm in arms:
            scratch = Path(subprocess.check_output(["mktemp", "-d"], text=True).strip())
            try:
                run(case, arm, args.model, scratch, evidence)
            finally:
                shutil.rmtree(scratch)


if __name__ == "__main__":
    main()
