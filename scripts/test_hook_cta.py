"""Behavioral checks using the fictional workshop, with no client inputs."""
import importlib.util
import json
import unittest
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/hook-cta-preflight"
SPEC = importlib.util.spec_from_file_location("preflight", ROOT / "scripts/preflight.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


sys.path.insert(0, str(ROOT / "scripts"))
from cards import render
from decision import decide
sys.path.pop(0)


class Preflight(unittest.TestCase):
    def setUp(self):
        self.brief = json.loads((ROOT / "example.json").read_text())
        self.hook, self.cta = self.brief["variants"]

    def run_case(self):
        return MODULE.evaluate(self.brief)

    def test_private_cards_are_data_only(self):
        self.hook["line"] = "</script><script>oops()"
        page = render(self.brief, ["H1"])
        self.assertNotIn(self.hook["line"], page)
        self.assertNotIn(self.hook["notes"], page)
        self.assertNotIn(self.cta["line"], page)
        self.assertEqual(page.count("</script>"), 1)
        for ids in ([], ["H1", "H1"], ["unknown"]):
            with self.assertRaises(ValueError):
                render(self.brief, ids)

    def test_arithmetic_and_hold(self):
        result = self.run_case()
        self.assertEqual(result["hook"]["variants"][0]["points"], 87.5)
        self.assertEqual(result["cta"]["variants"][0]["points"], 75)
        self.assertEqual(result["cta"]["shortlist"], [])

    def test_perfect_scores_cannot_override_checks(self):
        for stage, row in (("hook", self.hook), ("cta", self.cta)):
            row["ratings"] = dict.fromkeys(row["ratings"], 2)
            for key in row["checks"]:
                for state in ("fail", "unknown"):
                    row["checks"] = dict.fromkeys(row["checks"], "pass")
                    row["checks"][key] = state
                    self.assertEqual(self.run_case()[stage]["shortlist"], [])

    def test_inquiry_requires_path(self):
        self.cta["checks"].update(delivery="pass", responder="pass")
        self.cta["ratings"]["commercial"] = 0
        self.assertEqual(self.run_case()["cta"]["shortlist"], [])
        self.cta["ratings"]["commercial"] = 2
        self.cta.update(action="self_service")
        self.cta["checks"].update(resource="na", responder="na")
        self.assertEqual(self.run_case()["cta"]["shortlist"], [])
        self.brief["goal"] = "engagement"
        self.assertEqual(self.run_case()["cta"]["shortlist"], ["C1"])

    def test_resource_request_exemptions_forbidden(self):
        for field in ("resource", "responder", "delivery"):
            self.cta["checks"] = dict.fromkeys(self.cta["checks"], "pass")
            self.cta["checks"][field] = "na"
            with self.assertRaises(ValueError):
                self.run_case()

    def test_compare_only_eligible_and_preserve_ties(self):
        for tag in ["B", "A"]:
            row = deepcopy(self.cta)
            row.update(id=tag, action="contact")
            row["ratings"]["value"] = 1
            row["checks"].update(resource="na", delivery="pass", responder="pass")
            self.brief["variants"].append(row)
        self.assertEqual(self.run_case()["cta"]["shortlist"], ["B", "A"])

    def test_engagement_excludes_inquiry_priority(self):
        self.brief["goal"] = "engagement"
        self.cta["checks"].update(delivery="pass", responder="pass")
        other = deepcopy(self.cta)
        other["id"] = "C2"
        other["ratings"].update(value=1, commercial=2)
        self.brief["variants"].append(other)
        self.assertEqual(decide(self.brief)["cta"]["candidates"], ["C1"])
        self.brief["goal"] = "inquiry"
        self.assertEqual(decide(self.brief)["cta"]["candidates"], ["C1", "C2"])

    def test_profiles_preserve_holds_and_source(self):
        original = deepcopy(self.brief)
        out = decide(self.brief)
        self.assertEqual(out["cta"]["status"], "hold")
        self.assertEqual(out["cta"]["candidates"], [])
        self.assertEqual(out["hook"]["status"], "unopposed")
        self.assertEqual(self.brief, original)

    def test_profile_changes_and_ties(self):
        other = deepcopy(self.hook)
        other["id"] = "H2"
        other["ratings"].update(audience=1, stakes=2)
        self.brief["variants"].append(other)
        out = decide(self.brief)["hook"]
        self.assertEqual(out["status"], "test alternatives")
        self.assertEqual(out["first"]["balanced"], ["H1"])
        self.assertEqual(out["first"]["immediate_consequence"], ["H2"])
        other["ratings"].update(audience=2, stakes=1)
        self.assertEqual(decide(self.brief)["hook"]["candidates"], ["H1", "H2"])
        other["ratings"]["stakes"] = 0
        self.assertEqual(decide(self.brief)["hook"]["status"], "consistent across profiles")
        self.assertEqual(decide(self.brief)["hook"]["candidates"], ["H1"])

    def test_unrated_is_not_zero(self):
        self.hook["ratings"]["stakes"] = None
        result = self.run_case()["hook"]
        self.assertIsNone(result["variants"][0]["points"])
        self.assertEqual(result["shortlist"], [])

    def test_invalid_inputs(self):
        for value in (True, -1, 3, 1.5, "2", float("nan")):
            self.cta["ratings"]["ease"] = value
            with self.assertRaises(ValueError):
                self.run_case()

    def test_duplicate_and_missing(self):
        self.cta["id"] = self.hook["id"]
        with self.assertRaises(ValueError):
            self.run_case()
        self.brief["variants"].pop()
        with self.assertRaises(ValueError):
            self.run_case()


if __name__ == "__main__":
    unittest.main()
