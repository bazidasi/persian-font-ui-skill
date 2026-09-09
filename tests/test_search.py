"""Tests for the Persian Font Use Skill search engine.

Runs with pytest (pytest tests/) or standalone (python3 tests/test_search.py).
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SEARCH = REPO / ".claude" / "skills" / "persian-font-use-skill" / "scripts" / "search.py"
PY = sys.executable or "python3"


def run(args):
    return subprocess.run([PY, str(SEARCH)] + args,
                          capture_output=True, text=True, timeout=60)


class TestSearchEngine(unittest.TestCase):
    def test_exact_font_name_routes_to_fonts_domain(self):
        r = run(["Vazirmatn", "--json"])
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["domain"], "fonts")
        self.assertGreaterEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["data"]["name"], "Vazirmatn")

    def test_json_contract_has_runner_up(self):
        r = run(["Amiri", "--json"])
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIn("runner_up_domain", data)

    def test_domain_restricted_search(self):
        r = run(["font loading optimize", "--domain", "performance", "-n", "3"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("performance", r.stdout)

    def test_text_output_format(self):
        r = run(["Vazirmatn"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Domain: fonts", r.stdout)
        self.assertIn("Vazirmatn", r.stdout)

    def test_zero_results_never_fabricates(self):
        r = run(["zzzqqqxyzzy"])
        self.assertEqual(r.returncode, 1)
        self.assertIn("0 results", r.stdout)

    def test_recommendation_dashboard(self):
        r = run(["", "--font-recommendation", "--use-case", "dashboard"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("PRIMARY: Vazirmatn", r.stdout)

    def test_recommendation_free_license_excludes_commercial(self):
        r = run(["", "--font-recommendation", "--use-case", "corporate",
                 "--license", "free", "--json"])
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIsNotNone(data["primary"])
        self.assertNotIn("Commercial", data["primary"]["license"])

    def test_recommendation_poetry(self):
        r = run(["", "--font-recommendation", "--use-case", "poetry"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("IranNastaliq", r.stdout)

    def test_recommendation_requires_use_case(self):
        r = run(["", "--font-recommendation"])
        self.assertEqual(r.returncode, 2)
        self.assertIn("requires --use-case", r.stdout)

    def test_generate_css_google_fonts(self):
        r = run(["", "--generate-css", "--font", "Vazirmatn",
                 "--method", "google-fonts"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("fonts.googleapis.com", r.stdout)
        self.assertIn("preconnect", r.stdout)

    def test_generate_css_variable(self):
        r = run(["", "--generate-css", "--font", "Vazirmatn",
                 "--method", "variable"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("wght@100..900", r.stdout)

    def test_generate_css_rejects_non_variable_font(self):
        r = run(["", "--generate-css", "--font", "Amiri", "--method", "variable"])
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("does not offer a variable font", r.stdout)

    def test_generate_css_unknown_font(self):
        r = run(["", "--generate-css", "--font", "Nope123", "--method", "google-fonts"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("not found", r.stdout)

    def test_generate_css_unknown_method(self):
        r = run(["", "--generate-css", "--font", "Vazirmatn", "--method", "bogus"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("Unknown method", r.stdout)

    def test_all_csv_domains_load(self):
        sys.path.insert(0, str(SEARCH.parent))
        try:
            import search as se
            for domain in se.DOMAIN_FILES:
                rows = se.load_domain(domain)
                self.assertGreater(len(rows), 0, f"{domain} is empty")
            self.assertEqual(len(se.load_domain("fonts")), 25)
            self.assertEqual(len(se.load_domain("use-cases")), 12)
            self.assertEqual(len(se.load_domain("integration")), 6)
            self.assertEqual(len(se.load_domain("performance")), 10)
            self.assertEqual(len(se.load_domain("licenses")), 9)
        finally:
            sys.path.pop(0)

    def test_bm25_scores_positive_for_matching_tokens(self):
        sys.path.insert(0, str(SEARCH.parent))
        try:
            import search as se
            rows = se.load_domain("fonts")
            hits = se.hybrid_search("variable font dashboard", rows, limit=3)
            self.assertTrue(hits, "expected hits for 'variable font dashboard'")
            self.assertGreater(hits[0][0], 0)
        finally:
            sys.path.pop(0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
