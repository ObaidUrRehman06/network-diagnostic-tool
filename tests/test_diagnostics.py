import unittest
from src.diagnostics import run_basic_diagnostics


class TestDiagnostics(unittest.TestCase):
    def test_low_rsrp_and_high_bler(self):
        data = {"rsrp": "-115", "bler": "0.25", "level": "INFO"}
        findings = run_basic_diagnostics(data)

        self.assertTrue(any("Low RSRP" in f for f in findings))
        self.assertTrue(any("High BLER" in f for f in findings))

    def test_error_level(self):
        data = {"level": "ERROR"}
        findings = run_basic_diagnostics(data)

        self.assertTrue(any("ERROR level log detected" in f for f in findings))

    def test_no_issues(self):
        data = {"level": "INFO", "rsrp": "-95", "bler": "0.05"}
        findings = run_basic_diagnostics(data)

        self.assertEqual(findings, ["No issues detected by basic rules"])

    def test_invalid_numbers(self):
        data = {"rsrp": "abc", "bler": "xyz"}
        findings = run_basic_diagnostics(data)

        self.assertTrue(any("Invalid RSRP" in f for f in findings))
        self.assertTrue(any("Invalid BLER" in f for f in findings))


if __name__ == "__main__":
    unittest.main()

