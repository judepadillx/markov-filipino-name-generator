import unittest

from markov_chain.names_preprocessing import clean_filipino_names


class TestCleanFilipinoName(unittest.TestCase):
    def test_strips_whitespace_and_lowercases(self):
        self.assertEqual(clean_filipino_names(["   Jose  "]), ["jose"])

    def test_deaccents_and_lowercases(self):
        self.assertEqual(clean_filipino_names(["Ángel"]), ["angel"])

    def test_keeps_enye_and_lowercases(self):
        self.assertEqual(clean_filipino_names(["NIÑO"]), ["niño"])

    def test_removes_empty_string(self):
        self.assertEqual(clean_filipino_names(["    "]), [])


if __name__ == "__main__":
    unittest.main()
