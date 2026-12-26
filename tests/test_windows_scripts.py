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
