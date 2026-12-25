#!/usr/bin/env python3
"""Transactional SQLite exact-dedup helper for UTF-8 document batches."""
from __future__ import annotations
import argparse
import hashlib
import sqlite3
from pathlib import Path


def initialize(connection: sqlite3.Connection) -> None:
    connection.execute("CREATE TABLE IF NOT EXISTS documents (content_hash TEXT PRIMARY KEY, text TEXT NOT NULL)")
    connection.commit()


def insert_batch(connection: sqlite3.Connection, documents: list[str], fail_after: int | None = None) -> tuple[int, int]:
    inserted = 0
    duplicates = 0
    connection.execute("BEGIN IMMEDIATE")
    try:
        for index, document in enumerate(documents, 1):
            digest = hashlib.sha256(document.encode("utf-8")).hexdigest()
            cursor = connection.execute(
                "INSERT INTO documents(content_hash, text) VALUES (?, ?) ON CONFLICT(content_hash) DO NOTHING",
                (digest, document),
            )
            if cursor.rowcount:
                inserted += 1
            else:
                duplicates += 1
            if fail_after is not None and index >= fail_after:
                raise RuntimeError("injected failure before commit")
        connection.commit()
        return inserted, duplicates
    except Exception:
        connection.rollback()
        raise


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("database", type=Path)
    p.add_argument("input", type=Path, help="UTF-8 text file, one document per line")
    args = p.parse_args()
    docs = [line.rstrip("\n") for line in args.input.read_text(encoding="utf-8").splitlines() if line.strip()]
    with sqlite3.connect(args.database) as connection:
        initialize(connection)
        inserted, duplicates = insert_batch(connection, docs)
        count = connection.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    print(f"inserted={inserted} duplicates={duplicates} total={count}")

if __name__ == "__main__":
    main()
