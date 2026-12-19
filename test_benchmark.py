import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from benchmarks.five.prompt import CASES, SKILL, prompt


ROOT = Path(__file__).resolve().parent / "benchmarks/five"


class BenchmarkTests(unittest.TestCase):
    def test_paired_prompts(self):
        skill = SKILL.read_text("utf8")
        self.assertEqual(len(CASES), 5)
        for case, data in CASES.items():
            with self.subTest(case=case):
                plain = prompt(case, "baseline")
                guided = prompt(case, "skill")
                self.assertIn(data["brief"], plain)
                self.assertNotIn(skill, plain)
                self.assertEqual(guided.replace("Apply these instructions.\n\n" + skill + "\n\n", ""), plain)
                self.assertEqual(len(set(data["checks"])), 8)
                for check in data["checks"]:
                    self.assertNotIn(check, guided)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        reference = json.loads((ROOT / "reference.json").read_text("utf8"))
        self.assertEqual(set(reference), set(CASES))
        self.assertEqual([sum(row[a] for row in reference.values())
                          for a in ("Claude", "Codex")], [37, 39])
        key = {}
        self.missed = {}
        pairs = [("Codex", "skill"), ("Claude", "baseline"),
                 ("Claude", "skill"), ("Codex", "baseline")]
        for case, row in reference.items():
            self.missed[case] = []
            for label, (agent, variant) in zip("ABCD", pairs):
                name = case + label
                key[name] = [agent, variant]
                (self.folder / (name + ".txt")).write_text("fixture", "utf8")
                score = row[agent] if variant == "skill" else 0
                self.missed[case].append("12345678"[score:])
        (self.folder / "key.json").write_text(json.dumps(key), "utf8")

    def score(self, *args):
        (self.folder / "missed.json").write_text(json.dumps(self.missed), "utf8")
        return subprocess.run([sys.executable, str(ROOT / "score.py"), str(self.folder), *args],
                              text=True, capture_output=True)

    def test_reference_passes_with_unrelated_baseline_changes(self):
        result = self.score("--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("total 0 37 0 39", result.stdout)

    def test_gain_cannot_hide_drop(self):
        self.missed["ferry"][2] = ""
        self.missed["kiln"][2] = "3"
        self.missed["orchard"][0] = "6"
        self.assertEqual(self.score().returncode, 0)
        result = self.score("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("kiln Claude: 7/8", result.stderr)
        self.assertIn("orchard Codex: 7/8", result.stderr)

    def test_invalid_grade_is_not_a_pass(self):
        self.missed["museum"][1] = "22"
        self.assertNotEqual(self.score("--check").returncode, 0)
