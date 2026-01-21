# Network Diagnostic Tool (Python)

A small, modular Python project that parses key=value log lines and runs basic rule-based diagnostics.
Built to demonstrate clean project structure, parsing, diagnostics logic, and unit testing.

## Features
- Parse simple `key=value` log lines into structured dictionaries
- Run basic diagnostics rules (e.g., low RSRP, high BLER, ERROR level logs)
- Unit tests for parsers and diagnostics (unittest)

## Project Structure
- `src/` — source code
  - `main.py` — entry point
  - `parsers.py` — parsing utilities
  - `diagnostics.py` — rule-based diagnostics
  - `utils.py` — shared helpers (reserved for extensions)
- `tests/` — unit tests
- `outputs/` — generated outputs (kept empty in repo)
- `sample_outputs/` — example outputs (optional)

## How to Run
From the project root:

```bash
python3 -m src.main

