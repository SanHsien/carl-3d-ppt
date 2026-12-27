from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_links", ROOT / "tools" / "check_links.py")
assert SPEC and SPEC.loader
check_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_links)


def test_real_maintenance_docs_have_no_broken_links() -> None:
    docs = check_links.iter_documents(ROOT)
    assert docs
    failures = {str(p.relative_to(ROOT)): check_links.check_document(p, root=ROOT) for p in docs}
    failures = {k: v for k, v in failures.items() if v}
    assert failures == {}


def test_broken_relative_link_is_caught(tmp_path: Path) -> None:
    doc = tmp_path / "README.md"
    doc.write_text("See [missing](docs/nope.md).\n", encoding="utf-8")
    problems = check_links.check_document(doc, root=tmp_path)
    assert len(problems) == 1
    assert "docs/nope.md" in problems[0]


def test_links_in_code_fences_and_inline_code_are_ignored(tmp_path: Path) -> None:
    doc = tmp_path / "README.md"
    doc.write_text(
        "Inline `[fake](nope1.md)`\n\n```markdown\n[fake](nope2.md)\n```\n",
        encoding="utf-8",
    )
    assert check_links.check_document(doc, root=tmp_path) == []


def test_link_escaping_repo_root_is_caught(tmp_path: Path) -> None:
    sub = tmp_path / "docs"
    sub.mkdir()
    doc = sub / "note.md"
    doc.write_text("Escape [out](../../outside.md).\n", encoding="utf-8")
    problems = check_links.check_document(doc, root=tmp_path)
    assert len(problems) == 1
    assert "逃出" in problems[0]


def test_fence_length_and_html_sources(tmp_path) -> None:
    def check(markdown):
        page = tmp_path / "page.md"
        page.write_text(markdown, encoding="utf-8")
        return check_links.check_document(page, root=tmp_path)

    assert not check("````md\n```\n[a](hidden.md)\n`````")
    assert not check("~~~md\n[a](hidden.md)")
    assert check("~~~\n~~~\n[a](missing.md)")
    assert not check('<img data-src="ignored.png" src="https://example.com/a">')
    assert check('<img src = "missing file.png">')
