from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import validate


def make_skill(root: Path, folder: str, body: str = "") -> Path:
    path = root / "skills" / "core" / folder
    path.mkdir(parents=True, exist_ok=True)
    (path / "SKILL.md").write_text(
        f"""---\nname: {folder}\ndescription: \"Checks a specific task and evidence. Use when tests fail, errors appear, or a technical claim needs verification.\"\nmetadata:\n  version: \"1.0.0\"\n---\n# Skill\n\n## When to use / when not to use\n## Inputs\n## Procedure\n## Evidence required\n## Pitfalls\n## Verification\n## Output format\n{body}\n""", encoding="utf-8")
    return path


def test_validator_accepts_complete_skill(tmp_path):
    make_skill(tmp_path, "sample-skill")
    assert validate(tmp_path) == []


def test_validator_rejects_duplicate_name_and_broken_link(tmp_path):
    first = make_skill(tmp_path, "sample-skill", "See [guide](references/missing.md).")
    second = tmp_path / "skills" / "engineering" / "other-skill"
    second.mkdir(parents=True)
    (second / "SKILL.md").write_text((first / "SKILL.md").read_text().replace("name: sample-skill", "name: sample-skill"), encoding="utf-8")
    errors = validate(tmp_path)
    assert any("duplicate skill name" in error for error in errors)
    assert any("broken relative link" in error for error in errors)


def test_validator_rejects_generic_trigger_and_bad_version(tmp_path):
    path = make_skill(tmp_path, "bad-skill") / "SKILL.md"
    text = path.read_text().replace("Use when tests fail, errors appear, or a technical claim needs verification.", "Use when stuff happens.")
    text = text.replace('version: "1.0.0"', 'version: "vNext"')
    path.write_text(text, encoding="utf-8")
    errors = validate(tmp_path)
    assert any("specific words" in error for error in errors)
    assert any("semantic version" in error for error in errors)


def test_validator_enforces_line_limit(tmp_path):
    path = make_skill(tmp_path, "long-skill") / "SKILL.md"
    path.write_text(path.read_text() + "extra line\n" * 510, encoding="utf-8")
    errors = validate(tmp_path, max_lines=500)
    assert any("exceeds 500" in error for error in errors)


def test_validator_rejects_index_budget_overflow(tmp_path):
    make_skill(tmp_path, "sample-skill")
    errors = validate(tmp_path, index_desc_limit=60, index_char_budget=10)
    assert any("index description budget exceeded" in error for error in errors)


def test_validator_rejects_personal_path_and_todo(tmp_path):
    path = make_skill(tmp_path, "sample-skill") / "SKILL.md"
    path.write_text(path.read_text() + "\nNever use /home/alice/private. TODO\n", encoding="utf-8")
    errors = validate(tmp_path)
    assert any("personal/local-path marker" in error for error in errors)


def test_validator_enforces_release_version(tmp_path):
    path = make_skill(tmp_path, "old-version") / "SKILL.md"
    path.write_text(path.read_text().replace('version: "1.0.0"', 'version: "0.9.0"'), encoding="utf-8")
    errors = validate(tmp_path)
    assert any("does not match release 1.0.0" in error for error in errors)


def test_validator_scans_references_and_bundled_scripts_for_private_paths(tmp_path):
    make_skill(tmp_path, "sample-skill")
    reference = tmp_path / "skills" / "core" / "sample-skill" / "references"
    reference.mkdir()
    (reference / "notes.md").write_text("Local machine path: /Users/alice/workspace", encoding="utf-8")
    errors = validate(tmp_path)
    assert any("references/notes.md" in error and "personal/local-path marker" in error for error in errors)
