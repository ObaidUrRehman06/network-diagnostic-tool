"""
Main entry point for the Network Diagnostic Tool
"""

from src.parsers import parse_kv_line
from src.diagnostics import run_basic_diagnostics


def main():
    print("Network Diagnostic Tool started")

    sample = "ts=2026-01-21 level=INFO event=attach imsi=12345 cell=OULU001 rsrp=-115 bler=0.25"
    parsed = parse_kv_line(sample)
    findings = run_basic_diagnostics(parsed)

    print("Sample input:")
    print(sample)

    print("\nParsed output:")
    print(parsed)

    print("\nDiagnostics:")
    for f in findings:
        print(f"- {f}")


if __name__ == "__main__":
    main()
