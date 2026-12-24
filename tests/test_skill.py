"""Run the public skill's helpers against disposable projects."""

import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/phase-delivery"


class SkillTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.project = Path(work.name)

    def command(self, name, *args, status=0):
        result = subprocess.run(
            [sys.executable, str(SKILL / "scripts" / name), *args],
            cwd=self.project, capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def test_installed_resources_are_self_contained(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: " + SKILL.name, entry.split("---", 2)[1])
        self.assertTrue((SKILL / "agents/openai.yaml").is_file())
        for doc in [ROOT / "README.md", *SKILL.rglob("*.md")]:
            for ref in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if ref.startswith("https://"):
                    continue
                dest = (doc.parent / ref).resolve()
                self.assertTrue(dest.exists(), f"Missing {ref} in {doc.name}")
                if doc.parent != ROOT:
                    self.assertIn(SKILL, dest.parents, f"External resource {ref}")

    def test_glossary_is_opt_in_and_preserves_edits(self):
        scan = json.loads(self.command("project_context.py", "."))
        self.assertEqual(scan["glossaries"], [])
        self.assertEqual(list(self.project.iterdir()), [])
        args = ["project_context.py", ".", "--init-glossary", "--term", "Booking", "A reserved slot."]
        self.assertTrue(json.loads(self.command(*args))["created"])
        glossary = self.project / "GLOSSARY.md"
        self.assertIn("A reserved slot.", glossary.read_text(encoding="utf-8"))
        glossary.write_text("Custom definitions", encoding="utf-8")
        self.assertFalse(json.loads(self.command(*args))["created"])
        self.assertEqual(glossary.read_text(encoding="utf-8"), "Custom definitions")

    def test_existing_vocabulary_is_reused(self):
        docs = self.project / "docs"
        docs.mkdir()
        (docs / "terminology.md").write_text("Existing terms", encoding="utf-8")
        scan = json.loads(self.command("project_context.py", ".", "--init-glossary"))
        self.assertEqual(scan["glossaries"], ["docs/terminology.md"])
        self.assertFalse((self.project / "GLOSSARY.md").exists())

    def ledger(self, filename, **edits):
        row = dict(key="T1", batch="A", acceptance="Save, then reopen", approved_en="Approved",
                   team_override_note="Keep", status="verified", commit="sample",
                   evidence="Round-trip test", blocker="")
        row.update(edits)
        with (self.project / filename).open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=row.keys())
            writer.writeheader()
            writer.writerow(row)

    def test_baseline_detects_scope_changes(self):
        self.ledger("baseline.csv")
        args = ["check_coverage.py", "latest.csv", "--baseline", "baseline.csv"]
        for field in ("batch", "acceptance", "approved_en", "team_override_note"):
            with self.subTest(field=field):
                self.ledger("latest.csv", **{field: "Changed"})
                self.assertIn(field, self.command(*args, status=1))

    def test_unfinished_work_and_missing_evidence(self):
        args = ["check_coverage.py", "current.csv", "--batch", "A"]
        self.ledger("current.csv")
        self.command(*args, "--handoff")
        self.ledger("current.csv", evidence="")
        self.assertIn("without evidence", self.command(*args, "--claims", status=1))
        self.ledger("current.csv", status="active")
        self.command(*args, "--claims")
        self.assertIn("still active", self.command(*args, "--handoff", status=1))


if __name__ == "__main__":
    unittest.main()
