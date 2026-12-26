#!/usr/bin/env python3
"""Validate the root SKILL.md frontmatter contract and required product assets.

    python tools/validate_skills.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_NAME = "carl-3d-ppt"
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
_FENCE_RE = re.compile(r"^---[ \t]*$")
_BLOCK_SCALAR_RE = re.compile(r"^[>|][+-]?$")

REQUIRED_ASSETS = (
    "references/style-lock.md",
    "assets/template.html",
    "assets/three.min.js",
    "assets/GLTFLoader.js",
    "assets/meshopt_decoder.js",
    "scripts/build.mjs",
    "scripts/selftest.mjs",
    "scripts/shoot.mjs",
    "scripts/record.mjs",
)


def _reconfigure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def extract_frontmatter(text: str) -> str | None:
    """Return YAML frontmatter between the opening and closing `---` lines."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or not _FENCE_RE.match(lines[0]):
        return None
    for index in range(1, len(lines)):
        if _FENCE_RE.match(lines[index]):
            return "\n".join(lines[1:index])
    return None


def field_value(frontmatter: str, name: str) -> str:
    pattern = re.compile(
        rf"^{re.escape(name)}:[ \t]*(?:\"([^\"]*)\"|'([^']*)'|(.*))[ \t]*$",
        re.M,
    )
    match = pattern.search(frontmatter)
    if not match:
        return ""
    value = next(group for group in match.groups() if group is not None).strip()
    if match.group(3) is not None and (not value or _BLOCK_SCALAR_RE.match(value)):
        folded: list[str] = []
        for line in frontmatter[match.end() :].splitlines():
            if line.strip() and not line[:1].isspace():
                break
            folded.append(line.strip())
        value = ("\n" if value.startswith("|") else " ").join(part for part in folded if part)
    return value


def audit_skill_root(
    root: Path = ROOT,
    expected_name: str = EXPECTED_NAME,
    check_assets: bool = True,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_file = root / "SKILL.md"
    if not skill_file.is_file():
        return ["Missing root SKILL.md"], warnings

    text = skill_file.read_text(encoding="utf-8-sig")
    frontmatter = extract_frontmatter(text)
    if frontmatter is None or not frontmatter.strip():
        return ["Missing YAML frontmatter (---)"], warnings

    name_in_file = field_value(frontmatter, "name")
    if not name_in_file:
        errors.append("Missing 'name' field in frontmatter")
    elif not NAME_RE.fullmatch(name_in_file):
        errors.append(f"Invalid name format: {name_in_file!r} (lowercase alphanumeric + hyphens)")
    elif name_in_file != expected_name:
        errors.append(f"Name mismatch: expected={expected_name!r}, frontmatter={name_in_file!r}")

    description = field_value(frontmatter, "description")
    if not description:
        errors.append("Missing 'description' field in frontmatter")
    elif not 1 <= len(description) <= 1024:
        errors.append(f"Description length invalid: {len(description)} chars (must be 1-1024)")

    if re.search(r"^version:", frontmatter, re.M):
        errors.append("'version' is top-level (should be under 'metadata:')")

    if check_assets:
        for rel in REQUIRED_ASSETS:
            if not (root / rel).is_file():
                errors.append(f"Missing required product asset: {rel}")

    return errors, warnings


def main() -> int:
    _reconfigure_stdio()
    errors, warnings = audit_skill_root()
    if errors:
        print(f"FAIL {EXPECTED_NAME}")
        for item in errors:
            print(f"  Error: {item}")
        for item in warnings:
            print(f"  Warning: {item}")
        return 1
    if warnings:
        print(f"WARN {EXPECTED_NAME}")
        for item in warnings:
            print(f"  Warning: {item}")
    else:
        print(f"OK   {EXPECTED_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
