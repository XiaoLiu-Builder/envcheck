import unittest

from envcheck.core import compare, is_placeholder, parse_env

EXAMPLE = "export DB_URL=\nAPI_KEY=\nDEBUG=false\n"
ENV = 'DB_URL=postgres://localhost\nAPI_KEY=your_api_key\nDEBUG=\nEXTRA=1\n'


class TestParse(unittest.TestCase):
    def test_parse_export_quotes_and_duplicates(self):
        parsed = parse_env('export A=1\nB="two"\nB=3\nnot-a-line\n')
        self.assertEqual(parsed["keys"]["A"], "1")
        self.assertEqual(parsed["keys"]["B"], "3")
        self.assertEqual(parsed["duplicates"], ["B"])
        self.assertEqual(len(parsed["bad_lines"]), 1)

    def test_placeholder_detection(self):
        self.assertTrue(is_placeholder(""))
        self.assertTrue(is_placeholder("your_api_key"))
        self.assertTrue(is_placeholder("<secret>"))
        self.assertFalse(is_placeholder("postgres://localhost"))


class TestCompare(unittest.TestCase):
    def test_diff(self):
        env = parse_env(ENV)["keys"]
        example = parse_env(EXAMPLE)["keys"]
        rep = compare(env, example)
        self.assertEqual(rep["missing_in_env"], [])
        self.assertEqual(rep["extra_in_env"], ["EXTRA"])
        self.assertIn("API_KEY", rep["placeholder_or_empty"])
        self.assertIn("DEBUG", rep["placeholder_or_empty"])

    def test_missing_key(self):
        rep = compare({"A": "1"}, {"A": "1", "B": "2"})
        self.assertEqual(rep["missing_in_env"], ["B"])


if __name__ == "__main__":
    unittest.main()
