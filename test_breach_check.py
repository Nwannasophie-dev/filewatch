import unittest
from unittest.mock import patch, MagicMock

import requests

import breach_check as bc

# SHA-1("password") = 5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8
PREFIX, SUFFIX = "5BAA6", "1E4C9B93F3F0682250B6CF8331B7EE68FD8"


def fake_response(text):
    r = MagicMock()
    r.text = text
    r.raise_for_status.return_value = None
    return r


class TestBreachCheck(unittest.TestCase):
    def test_hash_and_split(self):
        self.assertEqual(bc.split_hash(bc.sha1_hash("password")), (PREFIX, SUFFIX))

    @patch("breach_check.requests.get")
    def test_breached_password(self, mock_get):
        mock_get.return_value = fake_response(f"0000AAA:2\r\n{SUFFIX}:9545824\r\n")
        self.assertEqual(bc.check_breach("password"), 9545824)

    @patch("breach_check.requests.get")
    def test_only_prefix_sent(self, mock_get):
        mock_get.return_value = fake_response("")
        bc.check_breach("password")
        url = mock_get.call_args[0][0]
        self.assertTrue(url.endswith(PREFIX))
        self.assertNotIn(SUFFIX, url)

    @patch("breach_check.requests.get")
    def test_not_found(self, mock_get):
        mock_get.return_value = fake_response("0000AAA:2\r\n")
        self.assertEqual(bc.check_breach("password"), 0)

    @patch("breach_check.requests.get", side_effect=requests.exceptions.ConnectionError)
    def test_offline_no_crash(self, _):
        self.assertIsNone(bc.check_breach("password"))
        self.assertIn("Could not check", bc.report("password"))

    @patch("breach_check.requests.get", side_effect=requests.exceptions.Timeout)
    def test_timeout_no_crash(self, _):
        self.assertIsNone(bc.check_breach("password"))


if __name__ == "__main__":
    unittest.main()