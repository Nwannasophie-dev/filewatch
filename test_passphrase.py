import math
import unittest
from pathlib import Path
from unittest.mock import patch

import passphrase as pp


class TestGenerator(unittest.TestCase):
    def test_wordlist_is_clean(self):
        self.assertEqual(len(pp.WORDS), len(set(pp.WORDS)))
        self.assertGreaterEqual(len(pp.WORDS), 256)

    def test_word_count_and_separator(self):
        phrase = pp.generate_passphrase(num_words=4, separator="+")
        parts = phrase.split("+")
        self.assertEqual(len(parts), 4)
        self.assertTrue(all(p in pp.WORDS for p in parts))

    def test_capitalize(self):
        phrase = pp.generate_passphrase(4, "-", capitalize=True)
        self.assertTrue(all(p[0].isupper() for p in phrase.split("-")))

    def test_add_number(self):
        phrase = pp.generate_passphrase(3, "-", add_number=True)
        self.assertTrue(phrase.split("-")[-1].isdigit())

    def test_invalid_word_count(self):
        with self.assertRaises(ValueError):
            pp.generate_passphrase(num_words=1)
        with self.assertRaises(ValueError):
            pp.generate_passphrase(num_words=50)

    def test_two_passphrases_differ(self):
        self.assertNotEqual(pp.generate_passphrase(6), pp.generate_passphrase(6))

    def test_entropy_math(self):
        self.assertEqual(pp.passphrase_entropy(4, wordlist_size=256), 32.0)
        expected = round(4 * 8 + math.log2(100), 2)
        self.assertEqual(pp.passphrase_entropy(4, True, 256), expected)


class TestSecurity(unittest.TestCase):
    def test_uses_secrets_choice(self):
        with patch("passphrase.secrets.choice", return_value="apple") as mock_choice:
            phrase = pp.generate_passphrase(4, "-")
        self.assertEqual(mock_choice.call_count, 4)
        self.assertEqual(phrase, "apple-apple-apple-apple")

    def test_random_module_not_used(self):
        src = Path(pp.__file__).read_text(encoding="utf-8")
        self.assertIn("import secrets", src)
        self.assertNotIn("import random", src)
        self.assertNotIn("from random", src)

    def test_app_never_logs_or_writes_files(self):
        src = Path(pp.__file__).with_name("app.py").read_text(encoding="utf-8")
        for banned in ("import logging", "open(", "print("):
            self.assertNotIn(banned, src)


if __name__ == "__main__":
    unittest.main()