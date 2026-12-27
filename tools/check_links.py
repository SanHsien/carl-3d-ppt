#!/usr/bin/env python3
"""Check relative links and image references in fork maintenance Markdown files.

Scans root ``*.md``, ``docs/fork/*.md``, and ``.github/**/*.md``. Upstream showcase
HTML under ``docs/`` is deliberately excluded.

    python tools/check_links.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_SRC_PATTERN = re.compile(r"""(?is)<img\b[^>]*?\ssrc\s*=\s*["']([^"']+)["']""")
INLINE_CODE_PATTERN = re.compile(r"`[^`\n]*`")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "#")
SKIP_NAMES = {"upstream-review-report.md", "dependency-freshness-report.md"}


def _reconfigure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def iter_documents(root: Path = ROOT) -> list[Path]:
    documents: list[Path] = []
    documents.extend(root.glob("*.md"))
    fork_docs = root / "docs" / "fork"
    if fork_docs.is_dir():
        documents.extend(fork_docs.glob("*.md"))
    github = root / ".github"
    if github.is_dir():
        documents.extend(github.rglob("*.md"))
    return sorted(
        path for path in documents if path.is_file() and path.name not in SKIP_NAMES
    )


def _strip_code(text: str) -> str:
    kept: list[str] = []
    fence = ""
    for line in text.splitlines():
        if fence:
            end = line.strip()
            if len(end) >= len(fence) and not end.strip(fence[0]):
                fence = ""
            continue
        marker = re.match(r"^[ \t]*(`{3,}|~{3,})", line)
        if marker:
            fence = marker[1]
            continue
        kept.append(INLINE_CODE_PATTERN.sub("", line))
    return "\n".join(kept)


def _link_destination(target: str) -> str:
    target = target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")]
    return target.split(None, 1)[0] if target else target


def _missing_relative(path: Path, target: str, root: Path = ROOT) -> str | None:
    target = _link_destination(target)
    if not target or target.startswith(SKIP_PREFIXES):
        return None
    file_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
    if not file_part:
        return None
    resolved = (path.parent / file_part).resolve()
    root_resolved = root.resolve()
    if not resolved.is_relative_to(root_resolved):
        return f"{target} -> 連結逃出 repo 根目錄"
    if resolved.exists():
        return None
    try:
        shown = resolved.relative_to(root_resolved)
    except ValueError:
        shown = resolved
    return f"{target} -> 找不到 {shown}"


def check_document(path: Path, root: Path = ROOT) -> list[str]:
    problems: list[str] = []
    text = _strip_code(path.read_text(encoding="utf-8"))
    for pattern in (LINK_PATTERN, HTML_SRC_PATTERN):
        for match in pattern.finditer(text):
            target = f"<{match[1]}>" if pattern is HTML_SRC_PATTERN else match[1]
            missing = _missing_relative(path, target, root=root)
            if missing:
                problems.append(missing)
    return problems


def main() -> int:
    _reconfigure_stdio()
    documents = iter_documents()
    if not documents:
        print("找不到任何維護用 Markdown 檔")
        return 1

    failures = 0
    for path in documents:
        problems = check_document(path)
        rel = path.relative_to(ROOT)
        if problems:
            failures += 1
            for problem in problems:
                print(f"FAIL {rel}: {problem}")
        else:
            print(f"OK   {rel}")

    print(f"\n共 {len(documents)} 份維護文件，{failures} 份有缺檔。")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
