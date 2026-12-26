from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_upstream_baseline_contract() -> None:
    baseline = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
    for key in (
        "repo",
        "branch",
        "decision_log",
        "reviewed_through",
        "reviewed_date",
        "reviewed_pr_through",
        "reviewed_issue_through",
    ):
        assert key in baseline
    assert len(baseline["reviewed_through"]) == 40
    assert (ROOT / baseline["decision_log"]).is_file()


def test_dependency_freshness_config_contract() -> None:
    cfg = json.loads((ROOT / "tools" / "dependency-freshness.json").read_text(encoding="utf-8"))
    assert cfg.get("pypi") == ["requirements-dev.txt"]
    assert cfg.get("github_actions") is True
    assert (ROOT / "requirements-dev.txt").is_file()


def test_roadmap_has_fleet_headings() -> None:
    text = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    for heading in (
        "## 現況",
        "## 近期：可以直接動手",
        "## 中期：等條件成立再做",
        "## 刻意不做",
        "## 維護方式",
    ):
        assert heading in text


def test_attribution_and_pr_guard_files() -> None:
    for rel in ("README.md", "README.en.md", "FORK.md", "NOTICE.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "LearnPrompt/carl-3d-ppt" in text, f"{rel} missing upstream attribution"

    rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
    assert "alwaysApply: true" in rule
    assert "SanHsien/carl-3d-ppt" in rule

    assert (ROOT / "AGENTS.md").is_file()
    assert not (ROOT / "CLAUDE.md").exists()
    assert not (ROOT / "GEMINI.md").exists()


def test_astra_playbook_and_article_credits() -> None:
    urls = (
        "https://www.woshipm.com/ai/6510234.html",
        "https://www.woshipm.com/ai/6510450.html",
    )
    authors = ("卡尔的AI沃茨", "数字生命卡兹克")

    playbook = (ROOT / "docs" / "fork" / "GPT-6.3-ASTRA-PLAYBOOK.md").read_text(encoding="utf-8")
    for token in (*urls, *authors):
        assert token in playbook, f"GPT-6.3-ASTRA-PLAYBOOK.md missing {token}"

    for rel in ("README.md", "README.en.md", "NOTICE.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "GPT-6.3-ASTRA-PLAYBOOK.md" in text, f"{rel} missing playbook link"
        for token in (*urls, *authors):
            assert token in text, f"{rel} missing article credit {token}"
