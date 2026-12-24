"""Exercise the shipped calculator and routing references without client data."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CALCULATOR = ROOT / "skills/pricing-strategy/scripts/floor.py"


class MarketingFoundations(unittest.TestCase):
    def test_route_coverage(self):
        cases = json.loads((ROOT / "evals/marketing-foundations-candidate.json").read_text())
        guide = (ROOT / "skills/team-durham/SKILL.md").read_text()
        rows = guide.split("## Marketing foundations\n", 1)[1].split("\n## ", 1)[0]
        routes = {case["path"]: case["owner"] for case in cases["prompts"] if "owner" in case}
        self.assertEqual(len(routes), 8)
        for path, owner in routes.items():
            with self.subTest(path=path):
                skill = ROOT / path
                name = skill.parent.name
                self.assertRegex(skill.read_text(), rf"(?m)^name: {re.escape(name)}$")
                row = next(line for line in rows.splitlines() if f"(../{name}/SKILL.md)" in line)
                self.assertIn(owner, row.split("|")[-2])
                self.assertIn("../../contracts/marketing-foundations.md", skill.read_text())
                for link in re.findall(r"\]\(([^)#]+)", skill.read_text()):
                    if "://" not in link:
                        self.assertTrue((skill.parent / link).is_file(), link)

    def calculate(self, *args):
        return subprocess.run(
            [sys.executable, "-B", str(CALCULATOR), *args],
            capture_output=True, text=True, timeout=5, check=False,
        )

    def test_unit_economics(self):
        for cost, charges, margin, breakeven, target in (
            ("320", "0.10", "0.25", "355.56", "492.31"),
            ("100", "0", "0.20", "100.00", "125.00"),
            ("0.011", "0", "0", "0.02", "0.02"),
            ("0.01", "0.99", "0.0099", "1.00", "100.00"),
            ("0.07", "0.3", "0", "0.10", "0.10"),
        ):
            with self.subTest(cost=cost, charges=charges, margin=margin):
                result = self.calculate("--cost", cost, "--charges", charges, "--margin", margin)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.splitlines(), [
                    f"Break-even: {breakeven}", f"Target floor: {target}",
                ])

    def test_refuse_incomplete_or_invalid_model(self):
        for args in (
            "--cost 10 --margin 0.2",
            "--cost -1 --charges 0.2 --margin 0",
            "--cost 1 --charges -0.1 --margin 0.2",
            "--cost 1 --charges 0 --margin -0.1",
            "--cost 1 --charges 0.2 --margin 0.8",
            "--cost 1 --charges 0.2 --margin 0.81",
            "--cost NaN --charges 0 --margin 0",
            "--cost 1 --charges Infinity --margin 0",
            "--cost 1 --charges 0 --margin 20%",
        ):
            with self.subTest(args=args):
                result = self.calculate(*args.split())
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
