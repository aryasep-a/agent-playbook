#!/usr/bin/env python3
"""Find word n-gram overlaps between training and evaluation JSONL documents."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

TOKEN_RE = re.compile(r"\w+", re.UNICODE)


def normalize_tokens(text: str) -> list[str]:
    return [token.casefold() for token in TOKEN_RE.findall(text)]


def ngrams(tokens: list[str], size: int) -> set[tuple[str, ...]]:
    if size <= 0:
        raise ValueError("n-gram size must be positive")
    return {tuple(tokens[index:index + size]) for index in range(max(0, len(tokens) - size + 1))}


def find_overlaps(train_docs: list[dict], eval_docs: list[dict], size: int = 13) -> dict:
    if size <= 0:
        raise ValueError("n-gram size must be positive")
    train_index: dict[tuple[str, ...], list[str]] = {}
    for index, doc in enumerate(train_docs):
        doc_id = str(doc.get("id", f"train-{index}"))
        for gram in ngrams(normalize_tokens(str(doc.get("text", ""))), size):
            train_index.setdefault(gram, []).append(doc_id)
    rows = []
    for index, doc in enumerate(eval_docs):
        eval_id = str(doc.get("id", f"eval-{index}"))
        grams = ngrams(normalize_tokens(str(doc.get("text", ""))), size)
        common = sorted(grams.intersection(train_index))
        if common:
            rows.append({
                "eval_id": eval_id,
                "overlap_count": len(common),
                "train_ids": sorted({train_id for gram in common for train_id in train_index[gram]}),
                "examples": [" ".join(gram) for gram in common[:5]],
            })
    return {
        "ngram_size": size,
        "train_documents": len(train_docs),
        "eval_documents": len(eval_docs),
        "contaminated_candidates": len(rows),
        "matches": rows,
        "interpretation": "Overlap is a review candidate, not proof of leakage; common phrases can be false positives.",
    }


def read_jsonl(path: Path) -> list[dict]:
    docs = []
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                raise ValueError(f"{path}:{line_no}: blank lines are not allowed")
            row = json.loads(line)
            if not isinstance(row, dict) or not isinstance(row.get("text"), str):
                raise ValueError(f"{path}:{line_no}: expected an object with a string 'text' field")
            docs.append(row)
    return docs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train", required=True, type=Path)
    parser.add_argument("--eval", required=True, type=Path)
    parser.add_argument("--ngram-size", type=int, default=13)
    args = parser.parse_args()
    try:
        result = find_overlaps(read_jsonl(args.train), read_jsonl(args.eval), args.ngram_size)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(1 if result["contaminated_candidates"] else 0)


if __name__ == "__main__":
    main()
