"""
Diagnostics logic for parsed log data.
"""

from typing import Dict, List


def run_basic_diagnostics(data: Dict[str, str]) -> List[str]:
    """
    Run basic rule-based diagnostics on parsed key/value data.
    Returns a list of human-readable findings.
    """
    findings: List[str] = []

    level = (data.get("level") or "").upper()
    if level == "ERROR":
        findings.append("ERROR level log detected")

    # Example numeric checks if present in logs
    # rsrp=-115  (dBm, lower is worse)
    if "rsrp" in data:
        try:
            rsrp = float(data["rsrp"])
            if rsrp <= -110:
                findings.append(f"Low RSRP detected ({rsrp} dBm)")
        except ValueError:
            findings.append(f"Invalid RSRP value: {data['rsrp']}")

    # bler=0.25 (0..1, higher is worse)
    if "bler" in data:
        try:
            bler = float(data["bler"])
            if bler >= 0.20:
                findings.append(f"High BLER detected ({bler})")
        except ValueError:
            findings.append(f"Invalid BLER value: {data['bler']}")

    if not findings:
        findings.append("No issues detected by basic rules")

    return findings

