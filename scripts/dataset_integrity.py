#!/usr/bin/env python3
"""Verify packed token records preserve one EOS separator per source document."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def validate_records(records: list[dict], eos_id: int) -> dict:
    errors: list[str] = []
    token_count = 0
    eos_count = 0
    documents_checked = 0
    for row_num, record in enumerate(records, 1):
        tokens = record.get("input_ids")
        lengths = record.get("document_token_lengths")
        if not isinstance(tokens, list) or not tokens:
            errors.append(f"row {row_num}: input_ids must be a non-empty list")
            continue
        if any(not isinstance(t, int) or isinstance(t, bool) for t in tokens):
            errors.append(f"row {row_num}: input_ids must contain integers only")
            continue
        if not isinstance(lengths, list) or not lengths:
            errors.append(f"row {row_num}: document_token_lengths must list each source document length (excluding EOS)")
            continue
        if any(not isinstance(length, int) or isinstance(length, bool) or length <= 0 for length in lengths):
            errors.append(f"row {row_num}: document_token_lengths must contain positive integers")
            continue
        token_count += len(tokens)
        eos_count += sum(t == eos_id for t in tokens)
        if any(left == eos_id and right == eos_id for left, right in zip(tokens, tokens[1:])):
            errors.append(f"row {row_num}: adjacent EOS tokens create an empty document boundary")
        documents_checked += len(lengths)
        expected_length = sum(lengths) + len(lengths)
        if len(tokens) != expected_length:
            errors.append(
                f"row {row_num}: token length {len(tokens)} does not equal source tokens plus EOS separators ({expected_length})"
            )
            continue
        cursor = 0
        for document_index, length in enumerate(lengths, 1):
            segment = tokens[cursor:cursor + length]
            if eos_id in segment:
                errors.append(f"row {row_num}: unexpected EOS inside source document {document_index}")
            cursor += length
            if tokens[cursor] != eos_id:
                errors.append(f"row {row_num}: missing EOS separator after source document {document_index}")
            cursor += 1
    return {
        "valid": not errors,
        "records": len(records),
        "documents_checked": documents_checked,
        "tokens": token_count,
        "eos_tokens": eos_count,
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path)
    parser.add_argument("--eos-id", type=int, required=True)
    args = parser.parse_args()
    records = []
    try:
        with args.jsonl.open(encoding="utf-8") as handle:
            for line_no, line in enumerate(handle, 1):
                if not line.strip():
                    raise ValueError(f"line {line_no}: blank lines are not allowed")
                item = json.loads(line)
                if not isinstance(item, dict):
                    raise ValueError(f"line {line_no}: each JSONL record must be an object")
                records.append(item)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    result = validate_records(records, args.eos_id)
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
