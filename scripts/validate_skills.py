#!/usr/bin/env python3
"""Validate Agent Skills metadata, routing descriptions, size, and relative links."""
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


def parse_frontmatter(content: str) -> tuple[dict[str, Any] | None, str | None]:
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening YAML frontmatter delimiter"
    try:
        closing = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, "missing closing YAML frontmatter delimiter"
    raw = "\n".join(lines[1:closing])
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return None, f"invalid YAML frontmatter: {exc}"
    if not isinstance(data, dict):
        return None, "frontmatter must be a YAML mapping"
    return data, None


def _link_target(raw: str) -> str:
    target = raw.strip().split()[0].strip("<>")
    return target.split("#", 1)[0].split("?", 1)[0]


def validate(root: Path, max_lines: int = 500) -> list[str]:
    errors: list[str] = []
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return ["skills/: directory is missing"]
    files = sorted(skills_root.rglob("SKILL.md"))
    if not files:
        return ["skills/: no SKILL.md files found"]
    names: dict[str, Path] = {}
    for path in files:
        rel = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > max_lines:
            errors.append(f"{rel}: {len(lines)} lines exceeds {max_lines}")
        meta, err = parse_frontmatter(content)
        if err:
            errors.append(f"{rel}: {err}")
            continue
        name = meta.get("name")
        description = meta.get("description")
        metadata = meta.get("metadata")
        if not isinstance(name, str) or not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(f"{rel}: name must be 1-64 lowercase letters/numbers/hyphens without edge or repeated hyphens")
        else:
            if name != path.parent.name:
                errors.append(f"{rel}: name {name!r} must match skill directory {path.parent.name!r}")
            if name in names:
                errors.append(f"{rel}: duplicate skill name {name!r} also used by {names[name].relative_to(root)}")
            names[name] = path
        if not isinstance(description, str) or not 60 <= len(description.strip()) <= 1024:
            errors.append(f"{rel}: description must contain 60-1024 characters")
        else:
            if not re.search(r"\buse when\b", description, re.I):
                errors.append(f"{rel}: description must include an explicit 'Use when' routing trigger")
            trigger = re.split(r"\buse when\b", description, flags=re.I, maxsplit=1)[-1]
            words = re.findall(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", trigger)
            if len(words) < 4:
                errors.append(f"{rel}: description trigger needs at least four specific words after 'Use when'")
            if re.match(r"(?i)^\s*(a skill for|this skill helps|general purpose)", description):
                errors.append(f"{rel}: description is too generic to route reliably")
        if not isinstance(metadata, dict) or not isinstance(metadata.get("version"), str) or not SEMVER_RE.fullmatch(metadata.get("version", "")):
            errors.append(f"{rel}: metadata.version must be a semantic version string (for example 1.0.0)")
        body = "\n".join(lines[1:])
        lowered = body.lower()
        for section in REQUIRED_SECTIONS:
            if f"## {section}" not in lowered:
                errors.append(f"{rel}: missing required section '## {section}'")
        for raw in LINK_RE.findall(content):
            target = _link_target(raw)
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            candidate = (path.parent / target).resolve()
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{rel}: relative link escapes repository root: {raw}")
                continue
            if not candidate.exists():
                errors.append(f"{rel}: broken relative link: {raw}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--max-lines", type=int, default=500)
    args = parser.parse_args()
    problems = validate(args.root.resolve(), args.max_lines)
    count = len(list((args.root / "skills").rglob("SKILL.md"))) if (args.root / "skills").exists() else 0
    if problems:
        for item in problems:
            print(f"FAIL: {item}")
        print(f"Validation failed: {len(problems)} issue(s), {count} skill(s).")
        return 1
    print(f"PASS: {count} skills; valid frontmatter, unique names, routing descriptions, <= {args.max_lines} lines, and relative links.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
