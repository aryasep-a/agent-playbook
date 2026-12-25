#!/usr/bin/env python3
"""Small deterministic PII triage scanner; regex hits require human review."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

EMAIL = re.compile(r"(?<![\w.+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}(?![\w.-])", re.I)
INTL_PHONE = re.compile(r"(?<!\w)\+\d{1,3}(?:[ .-]?\d){8,13}(?!\w)")
LOCAL_PHONE = re.compile(r"(?<!\w)0[2-9]\d{7,12}(?!\w)")
SEPARATED_PHONE = re.compile(r"(?<!\w)0[2-9]\d{1,3}[- .]\d{3,4}[- .]\d{3,4}(?!\w)")


def scan_text(text: str) -> list[dict[str, str]]:
    findings = []
    for label, pattern in (("email", EMAIL), ("phone", INTL_PHONE), ("phone", LOCAL_PHONE), ("phone", SEPARATED_PHONE)):
        for match in pattern.finditer(text):
            findings.append({"type": label, "value": match.group(0)})
    # Deduplicate identical spans found by overlapping phone patterns.
    unique = {(item["type"], item["value"]): item for item in findings}
    return sorted(unique.values(), key=lambda item: (item["type"], item["value"]))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    args = p.parse_args()
    content = args.input.read_text(encoding="utf-8")
    findings = scan_text(content)
    print(json.dumps({"findings": findings, "count": len(findings), "manual_review_required": True}, indent=2))
    raise SystemExit(1 if findings else 0)

if __name__ == "__main__":
    main()
