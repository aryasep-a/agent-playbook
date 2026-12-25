#!/usr/bin/env python3
"""Validate skill metadata, routing quality, links, hygiene, and Level-0 index budget."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path
from typing import Any
import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
REQUIRED_SECTIONS = (
    "when to use / when not to use", "inputs", "procedure", "evidence required",
    "pitfalls", "verification", "output format",
)
STUB_MARKERS = ("TO" + "DO", "FIX" + "ME")
FORBIDDEN = re.compile(
    r"(?i)(" + "|".join(map(re.escape, STUB_MARKERS)) + r"|/home/[a-z0-9_-]+|/Users/[a-z0-9_-]+|[A-Z]:\\\\Users\\\\|"
    r"aryasep|aryaseptian|aryasep-a|@gmail\\.com)"
)
DEFAULT_INDEX_DESC_LIMIT = 60
DEFAULT_INDEX_CHAR_BUDGET = 6000


def parse_frontmatter(content: str) -> tuple[dict[str, Any] | None, str | None, str]:
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening YAML frontmatter delimiter", ""
    try:
        closing = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, "missing closing YAML frontmatter delimiter", ""
    raw = "\n".join(lines[1:closing])
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return None, f"invalid YAML frontmatter: {exc}", ""
    if not isinstance(data, dict):
        return None, "frontmatter must be a YAML mapping", ""
    return data, None, "\n".join(lines[closing + 1:])


def link_target(raw: str) -> str:
    target = raw.strip().split()[0].strip("<>")
    return target.split("#", 1)[0].split("?", 1)[0]


def validate(root: Path, max_lines: int = 500, index_desc_limit: int = DEFAULT_INDEX_DESC_LIMIT,
             index_char_budget: int = DEFAULT_INDEX_CHAR_BUDGET, release_version: str = "1.0.0") -> list[str]:
    errors: list[str] = []
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return ["skills/: directory is missing"]
    files = sorted(skills_root.rglob("SKILL.md"))
    if not files:
        return ["skills/: no SKILL.md files found"]
    names: dict[str, Path] = {}
    index_chars = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > max_lines:
            errors.append(f"{rel}: {len(lines)} lines exceeds {max_lines}")
        if FORBIDDEN.search(content):
            errors.append(f"{rel}: contains a stub marker or personal/local-path marker")
        meta, err, body = parse_frontmatter(content)
        if err:
            errors.append(f"{rel}: {err}")
            continue
        name, description, metadata = meta.get("name"), meta.get("description"), meta.get("metadata")
        if not isinstance(name, str) or not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"{rel}: name must be 1-64 lowercase letters/numbers/hyphens")
        else:
            if name != path.parent.name:
                errors.append(f"{rel}: name must match parent directory")
            if name in names:
                errors.append(f"{rel}: duplicate skill name {name!r}")
            names[name] = path
        if not isinstance(description, str) or not 60 <= len(description.strip()) <= 1024:
            errors.append(f"{rel}: description must contain 60-1024 characters")
        else:
            if not re.search(r"\buse when\b", description, re.I):
                errors.append(f"{rel}: description must include 'Use when' trigger")
            trigger = re.split(r"\buse when\b", description, flags=re.I, maxsplit=1)[-1]
            words = re.findall(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", trigger)
            if len(words) < 4:
                errors.append(f"{rel}: trigger needs at least four specific words")
            if re.match(r"(?i)^\s*(a skill for|this skill helps|general purpose)", description):
                errors.append(f"{rel}: description is too generic")
            index_chars += min(len(description.strip()), index_desc_limit)
        if not isinstance(metadata, dict) or not isinstance(metadata.get("version"), str) or not SEMVER_RE.fullmatch(metadata.get("version", "")):
            errors.append(f"{rel}: metadata.version must be semantic version")
        elif metadata.get("version") != release_version:
            errors.append(f"{rel}: metadata.version does not match release " + release_version)
        for section in REQUIRED_SECTIONS:
            if f"## {section}" not in body.lower():
                errors.append(f"{rel}: missing required section '## {section}'")
        for raw in LINK_RE.findall(content):
            target = link_target(raw)
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            candidate = (path.parent / target).resolve()
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{rel}: relative link escapes repository: {raw}")
                continue
            if not candidate.exists():
                errors.append(f"{rel}: broken relative link: {raw}")
    # Apply the project-neutral hygiene gate to every universal artifact, not only SKILL.md.
    for folder in ("skills", "scripts"):
        base = root / folder
        if base.exists():
            for artifact in sorted(p for p in base.rglob("*") if p.is_file()):
                # The validator contains the detection patterns themselves, not user/project data.
                if artifact.resolve() == Path(__file__).resolve():
                    continue
                try:
                    artifact_text = artifact.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    errors.append(f"{artifact.relative_to(root)}: universal text artifact is not UTF-8")
                    continue
                if FORBIDDEN.search(artifact_text):
                    errors.append(f"{artifact.relative_to(root)}: contains a stub marker or personal/local-path marker")
    for filename in ("CONSTITUTION.md", "PLAN.md"):
        artifact = root / filename
        if artifact.is_file() and FORBIDDEN.search(artifact.read_text(encoding="utf-8")):
            errors.append(f"{filename}: contains a stub marker or personal/local-path marker")
    if index_chars > index_char_budget:
        errors.append(f"Level-0 index description budget exceeded: {index_chars} > {index_char_budget} chars")
    return errors


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--max-lines", type=int, default=500)
    p.add_argument("--index-desc-limit", type=int, default=DEFAULT_INDEX_DESC_LIMIT)
    p.add_argument("--index-char-budget", type=int, default=DEFAULT_INDEX_CHAR_BUDGET)
    p.add_argument("--release-version", default="1.0.0")
    args = p.parse_args()
    root = args.root.resolve()
    problems = validate(root, args.max_lines, args.index_desc_limit, args.index_char_budget, args.release_version)
    skills = sorted((root / "skills").rglob("SKILL.md")) if (root / "skills").exists() else []
    desc_chars = 0
    line_counts = []
    for path in skills:
        meta, _, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        if meta and isinstance(meta.get("description"), str):
            desc_chars += min(len(meta["description"].strip()), args.index_desc_limit)
        line_counts.append(len(path.read_text(encoding="utf-8").splitlines()))
    estimate_tokens = round(desc_chars / 4)
    if problems:
        for item in problems:
            print(f"FAIL: {item}")
        print(f"Validation failed: {len(problems)} issue(s), {len(skills)} skill(s).")
        return 1
    print(f"PASS: {len(skills)} skills; metadata, unique names, triggers, sections, <= {args.max_lines} lines, links, hygiene.")
    print(f"INDEX: {desc_chars} chars at {args.index_desc_limit}-char cap; ~{estimate_tokens} tokens (chars/4); budget {args.index_char_budget} chars.")
    print(f"LINES: min={min(line_counts)} max={max(line_counts)} SKILL.md lines.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
