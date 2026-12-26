from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_divergence", ROOT / "tools" / "check_divergence.py")
assert SPEC and SPEC.loader
check_divergence = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_divergence)


def test_real_repo_divergence_registry_matches() -> None:
    res = subprocess.run(
        ["python", str(ROOT / "tools" / "check_divergence.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res.returncode == 0, res.stdout + res.stderr


def test_unregistered_change_and_stale_row_are_detected() -> None:
    owned = {"README.md", "scripts/selftest.mjs", "LICENSE"}
    pairs = [("M", "README.md"), ("A", "README.zh-CN.md"), ("M", "scripts/selftest.mjs")]
    divergent = check_divergence.compute_divergent_files(pairs, owned)
    assert divergent == {"README.md", "README.zh-CN.md", "scripts/selftest.mjs"}
    missing, extra = check_divergence.compare(divergent, {"README.md", "LICENSE"})
    assert missing == {"README.zh-CN.md", "scripts/selftest.mjs"}
    assert extra == {"LICENSE"}


def test_malformed_table_row_is_detected() -> None:
    text = (
        "| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| `README.md` | a | b | c |\n"
    )
    bad = check_divergence.malformed_rows(text)
    assert len(bad) == 1
    assert bad[0][1] == 4
    assert bad[0][2] == "README.md"
