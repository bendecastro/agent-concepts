"""The vault read path's `wiki_search.py` lookup finds the script in every supported install layout."""
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCAFFOLD_PATH = ROOT / "concepts/bc-setup-project/body/scaffold.py"
SKILL_PATH = ROOT / "concepts/bc-wiki-maintain/body/SKILL.md"

SPEC = importlib.util.spec_from_file_location("bc_setup_scaffold_lookup", SCAFFOLD_PATH)
assert SPEC and SPEC.loader
SCAFFOLD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = SCAFFOLD
SPEC.loader.exec_module(SCAFFOLD)

BASH_BLOCK = re.compile(r"```bash\n(.*?)```", re.S)
SKILL_DIR = "concepts/bc-wiki-maintain/body"
LAYOUTS = {
    "agents-skills": ".agents/skills/bc-wiki-maintain",
    "pi-skills": ".pi/agent/skills/bc-wiki-maintain",
    "claude-skills": ".claude/skills/bc-wiki-maintain",
    "pi-npm": f".pi/agent/npm/node_modules/agent-concepts/{SKILL_DIR}",
    "pi-npm-renamed": f".pi/agent/npm/node_modules/other-name/{SKILL_DIR}",
    "pi-git": f".pi/agent/git/github.com/someone/agent-concepts/{SKILL_DIR}",
}


def lookup_snippet() -> str:
    return BASH_BLOCK.search(SCAFFOLD.CANONICAL_VAULT_READ_PATH).group(1)


def install_fake_search(directory: Path) -> None:
    directory.mkdir(parents=True)
    (directory / "wiki_search.py").write_text(
        "import os\nprint(os.path.dirname(os.path.abspath(__file__)))\n", encoding="utf-8")


def run_lookup(home: Path, agent_concepts: Path | None = None) -> str:
    env = {"HOME": str(home), "PATH": os.environ["PATH"]}
    if agent_concepts is not None:
        env["AGENT_CONCEPTS"] = str(agent_concepts)
    result = subprocess.run(["bash", "-c", lookup_snippet()], cwd=home, env=env,
                            capture_output=True, text=True, check=True)
    return result.stdout.strip()


@pytest.mark.parametrize("layout", sorted(LAYOUTS))
def test_lookup_finds_wiki_search_in_install_layout(tmp_path, layout):
    install_fake_search(tmp_path / LAYOUTS[layout])
    assert run_lookup(tmp_path) == str(tmp_path / LAYOUTS[layout])


def test_agent_concepts_checkout_comes_first(tmp_path):
    checkout = tmp_path / "checkout"
    install_fake_search(checkout / SKILL_DIR)
    install_fake_search(tmp_path / LAYOUTS["agents-skills"])
    assert run_lookup(tmp_path, checkout) == str(checkout / SKILL_DIR)


def test_agent_concepts_without_wiki_search_falls_through(tmp_path):
    install_fake_search(tmp_path / LAYOUTS["pi-npm"])
    assert run_lookup(tmp_path, tmp_path / "empty-checkout") == str(tmp_path / LAYOUTS["pi-npm"])


def test_skill_inline_command_matches_the_canonical_lookup():
    skill = SKILL_PATH.read_text(encoding="utf-8")
    canonical_start = skill.index("<!-- BEGIN canonical vault read path -->")
    inline = BASH_BLOCK.search(skill[:canonical_start]).group(1)
    assert inline == lookup_snippet()
