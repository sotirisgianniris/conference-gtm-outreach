"""Offline checks. Run: python3 -m unittest discover -s tests -v"""
import csv
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("prep", ROOT / "analysis" / "prepare_outreach_list.py")
prep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prep)


class Funnel(unittest.TestCase):
    def test_published_rates(self):
        result = subprocess.run([sys.executable, "analysis/funnel_metrics.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("59.8%", result.stdout)


class Prepare(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(prep.normalize_linkedin("https://linkedin.com/in/example-sam/?trk=app"), "https://www.linkedin.com/in/example-sam")
        self.assertEqual(prep.normalize_linkedin("www.linkedin.com/in/Example-Alex"), "https://www.linkedin.com/in/example-alex")
        self.assertEqual(prep.normalize_linkedin("https://example.com/in/nobody"), "")
        self.assertEqual(prep.normalize_linkedin(""), "")

    def test_sample_list(self):
        out = ROOT / "output" / "test-outreach-list.csv"
        result = subprocess.run([sys.executable, "analysis/prepare_outreach_list.py", "data/sample/attendee-export-sample.csv", "-o", str(out)], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        with out.open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 4)
        self.assertEqual(len({r["linkedin_url"] for r in rows}), 4)


if __name__ == "__main__":
    unittest.main()
