"""
Parsing utilities for network/system log lines.
"""

def parse_kv_line(line: str) -> dict:
    """
    Parse a simple key=value log line into a dict.

    Example:
        "ts=2026-01-21 level=INFO event=attach imsi=12345"
    Returns:
        {"ts": "2026-01-21", "level": "INFO", "event": "attach", "imsi": "12345"}
    """
    line = (line or "").strip()
    if not line:
        return {}

    result = {}
    parts = line.split()

    for p in parts:
        if "=" not in p:
            continue
        k, v = p.split("=", 1)
        k = k.strip()
        v = v.strip()
        if k:
            result[k] = v

    return result

