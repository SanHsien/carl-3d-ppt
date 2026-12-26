from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("validate_skills", ROOT / "tools" / "validate_skills.py")
assert SPEC and SPEC.loader
validate_skills = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_skills)


def test_real_repo_skill_and_assets_pass() -> None:
    errors, _ = validate_skills.audit_skill_root(ROOT)
    assert errors == []


def test_missing_frontmatter_fails(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text("# No frontmatter\n", encoding="utf-8")
    errors, _ = validate_skills.audit_skill_root(tmp_path, check_assets=False)
    assert any("frontmatter" in e.lower() for e in errors)


def test_name_mismatch_fails(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text(
        "---\nname: other-skill\ndescription: Use when testing.\n---\n",
        encoding="utf-8",
    )
    errors, _ = validate_skills.audit_skill_root(tmp_path, check_assets=False)
    assert any("Name mismatch" in e for e in errors)


def test_missing_description_fails(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text(
        "---\nname: carl-3d-ppt\n---\n",
        encoding="utf-8",
    )
    errors, _ = validate_skills.audit_skill_root(tmp_path, check_assets=False)
    assert any("description" in e.lower() for e in errors)


def test_top_level_version_fails(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text(
        "---\nname: carl-3d-ppt\ndescription: Use when testing.\nversion: 1.0.0\n---\n",
        encoding="utf-8",
    )
    errors, _ = validate_skills.audit_skill_root(tmp_path, check_assets=False)
    assert any("top-level" in e for e in errors)
