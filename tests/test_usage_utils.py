"""Test case for XSConsoleUtils.UsageUtils"""
import unittest

from XSConsoleUtils import UsageUtils


class TestUsageUtils(unittest.TestCase):
    def test_percent_string(self):
        for fraction, expected in (
            (0, "0%"),
            (0.0, "0%"),
            (0.0027, "<1%"),
            (0.0099, "<1%"),
            (0.01, "1%"),
            (0.9990, "99%"),
            (1.0, "100%"),
        ):
            self.assertEqual(UsageUtils.PercentString(fraction), expected)
