"""Deterministic checks for the generated vault read contract."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCAFFOLD_PATH = ROOT / "concepts/bc-setup-project/body/scaffold.py"
SKILL_PATH = ROOT / "concepts/bc-wiki-maintain/body/SKILL.md"
SPEC = importlib.util.spec_from_file_location("bc_init_scaffold", SCAFFOLD_PATH)
assert SPEC and SPEC.loader
SCAFFOLD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = SCAFFOLD
SPEC.loader.exec_module(SCAFFOLD)

BEGIN = "<!-- BEGIN canonical vault read path -->"
END = "<!-- END canonical vault read path -->"


def canonical_block_from_skill() -> str:
    text = SKILL_PATH.read_text(encoding="utf-8")
    start = text.index(BEGIN)
    end = text.index(END, start) + len(END)
    return text[start:end]


class GeneratedReadContractTests(unittest.TestCase):
    def test_glossary_filename_preserves_vault_adapter(self) -> None:
        # Only learning and knowledge still generate the vault; code, ops and hybrid
        # use the visible layout (tests/test_visible_layout.py).
        for archetype in ("learning", "knowledge"):
            with self.subTest(archetype=archetype):
                files = SCAFFOLD.vault_files(archetype)
                text = "\n".join(files.values())
                self.assertNotIn("CONTEXT.md", text)
                self.assertIn("glossary.md", text)
                self.assertIn("project/overview.md", text)
                self.assertNotIn("glossary.md", files)
                self.assertIn("conventions/planning-workflow.md", files)

    def test_scaffold_and_skill_use_the_same_canonical_block(self) -> None:
        self.assertEqual(SCAFFOLD.CANONICAL_VAULT_READ_PATH.rstrip("\n"), canonical_block_from_skill())
        self.assertIn(SCAFFOLD.CANONICAL_VAULT_READ_PATH, SCAFFOLD.VAULT_AGENTS)
        self.assertNotIn("qmd", SCAFFOLD.CANONICAL_VAULT_READ_PATH)
        self.assertIn("wiki_search.py", SCAFFOLD.CANONICAL_VAULT_READ_PATH)
        self.assertIn("bounded lexical", SCAFFOLD.CANONICAL_VAULT_READ_PATH)
        self.assertIn("`rg`", SCAFFOLD.CANONICAL_VAULT_READ_PATH)
        self.assertIn("tracked Markdown only", SCAFFOLD.CANONICAL_VAULT_READ_PATH)
        self.assertIn("read a known untracked page directly rather than staging it",
                      SCAFFOLD.CANONICAL_VAULT_READ_PATH)

    def test_scaffold_vault_verifies_authority_and_date_after_canonical_block(self) -> None:
        verification = (
            "Rank is a starting point, not proof: check the authority and date of "
            "the pages you open before citing an answer."
        )
        root = Path("fixture")
        for archetype in ("learning", "knowledge", "hybrid"):
            with self.subTest(archetype=archetype):
                files = {path: text for path, text, _ in
                         SCAFFOLD.targets(root, "fixture", "2026-12-10", archetype)}
                rules = files[root / ".bc-agent/AGENTS.md"]
                block, marker, after = rules.partition(END)
                self.assertEqual(marker, END)
                self.assertEqual(block[block.index(BEGIN):] + marker, canonical_block_from_skill())
                self.assertTrue(after.lstrip().startswith(verification))


if __name__ == "__main__":
    unittest.main()
