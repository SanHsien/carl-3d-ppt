from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_selftest_runs_cleanly_on_windows() -> None:
    res = subprocess.run(
        ["node", str(ROOT / "scripts" / "selftest.mjs")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res.returncode == 0, res.stdout + res.stderr
    assert "模板 build 通过" in res.stdout
    assert "全部通过" in res.stdout


def test_selftest_uses_file_url_to_path() -> None:
    text = (ROOT / "scripts" / "selftest.mjs").read_text(encoding="utf-8")
    assert "fileURLToPath" in text
    assert ".pathname" not in text


def test_playwright_lookup_scripts_do_not_depend_on_posix_home() -> None:
    for rel in ("scripts/shoot.mjs", "scripts/record.mjs"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "process.env.HOME" not in text, f"{rel} still uses process.env.HOME"
        assert "os.homedir()" in text, f"{rel} should use os.homedir()"
        assert "package.json" in text, f"{rel} should pass package.json path to createRequire"
        assert "CARL_3D_PPT_PLAYWRIGHT_DIR" in text, f"{rel} should allow CARL_3D_PPT_PLAYWRIGHT_DIR override"
        assert "APPDATA" in text, f"{rel} should probe Windows global npm APPDATA dir"
        assert "--use-angle=d3d11" in text, f"{rel} should prefer ANGLE D3D11 on Windows"
        assert "--gpu" in text and "CARL_3D_PPT_GPU" in text, f"{rel} should expose --gpu / CARL_3D_PPT_GPU"


def test_build_strips_nested_comments_and_tags(tmp_path: Path) -> None:
    tpl = (ROOT / "assets" / "template.html").read_text(encoding="utf-8")
    build_mjs = ROOT / "scripts" / "build.mjs"

    # Nested comment containing a forbidden inline color must be stripped completely.
    nested_comment = (
        '<!-- outer <!-- inner --> still comment <h2 style="color:#ff00aa">bad</h2> -->\n'
        "<!-- ============ /SLIDES ============ -->"
    )
    assert "<!-- ============ /SLIDES ============ -->" in tpl
    comment_src = tmp_path / "comment.src.html"
    comment_src.write_text(
        tpl.replace("<!-- ============ /SLIDES ============ -->", nested_comment, 1),
        encoding="utf-8",
    )
    res_comment = subprocess.run(
        ["node", str(build_mjs), str(comment_src)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res_comment.returncode == 0, res_comment.stdout + res_comment.stderr

    # Nested tag in a short headline must pass width calculation.
    anchor = "<h2>数字立起来，<br>可以绕着看。</h2>"
    assert anchor in tpl
    nested_short = tmp_path / "nested_short.src.html"
    nested_short.write_text(
        tpl.replace(anchor, "<h2>短<sp<span>an>标</span>题</h2>", 1),
        encoding="utf-8",
    )
    res_short = subprocess.run(
        ["node", str(build_mjs), str(nested_short)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res_short.returncode == 0, res_short.stdout + res_short.stderr

    # Overlong headline with nested tags must still be rejected by the width rule.
    nested_long = tmp_path / "nested_long.src.html"
    nested_long.write_text(
        tpl.replace(
            anchor,
            "<h2>数字立起来以后<sp<span>an>观众可以绕着它从各个角度慢慢地看。</span></h2>",
            1,
        ),
        encoding="utf-8",
    )
    res_long = subprocess.run(
        ["node", str(build_mjs), str(nested_long)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res_long.returncode == 1
    assert "太长" in res_long.stdout


def test_build_rejects_hard_link_to_source(tmp_path) -> None:
    source = tmp_path / "deck.src.html"
    original = (ROOT / "assets" / "template.html").read_bytes()
    source.write_bytes(original)
    alias = tmp_path / "other.html"
    alias.hardlink_to(source)
    result = subprocess.run(
        ["node", str(ROOT / "scripts" / "build.mjs"), str(source), str(alias)],
        capture_output=True,
    )
    assert result.returncode == 2
    assert source.read_bytes() == original
