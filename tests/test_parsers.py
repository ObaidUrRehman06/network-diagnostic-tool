import unittest
from src.parsers import parse_kv_line


class TestParsers(unittest.TestCase):
    def test_parse_kv_line_basic(self):
        line = "ts=2026-01-21 level=INFO event=attach imsi=12345 cell=OULU001"
        out = parse_kv_line(line)

        self.assertEqual(out["ts"], "2026-01-21")
        self.assertEqual(out["level"], "INFO")
        self.assertEqual(out["event"], "attach")
        self.assertEqual(out["imsi"], "12345")
        self.assertEqual(out["cell"], "OULU001")

    def test_parse_kv_line_empty(self):
        self.assertEqual(parse_kv_line(""), {})
        self.assertEqual(parse_kv_line("   "), {})


if __name__ == "__main__":
    unittest.main()
import unittest
from src.parsers import parse_kv_line


class TestParsers(unittest.TestCase):
    def test_parse_kv_line_basic(self):
        line = "ts=2026-01-21 level=INFO event=attach imsi=12345 cell=OULU001"
        out = parse_kv_line(line)

        self.assertEqual(out["ts"], "2026-01-21")
        self.assertEqual(out["level"], "INFO")
        self.assertEqual(out["event"], "attach")
        self.assertEqual(out["imsi"], "12345")
        self.assertEqual(out["cell"], "OULU001")

    def test_parse_kv_line_empty(self):
        self.assertEqual(parse_kv_line(""), {})
        self.assertEqual(parse_kv_line("   "), {})


if __name__ == "__main__":
    unittest.main()

