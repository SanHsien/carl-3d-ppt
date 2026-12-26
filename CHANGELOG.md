# CHANGELOG

本檔只記錄本 fork（`SanHsien/carl-3d-ppt`）的維護歷史，不複製上游產品演進。

## 2026-12-26

- 建立 `LearnPrompt/carl-3d-ppt`（基準 `003db6c`，`v2.5`）的 Windows-first 維護型 fork 骨架：
  - 新增繁中主入口 `README.md`、保留簡中原檔 `README.zh-CN.md`、更新英文鏡像 `README.en.md` 語言列與 Fork 聲明。
  - 新增 `AGENTS.md`、`FORK.md`、`NOTICE.md`、`CONTRIBUTING.md`、`SECURITY.md`、`CODE_OF_CONDUCT.md`、`ROADMAP.md`、`REVIEW.md`、`CHANGELOG.md`、`CHANGELOG.en.md`。
  - 維護文件隔離存放於 `docs/fork/`（`DECISIONS.md`、`DEVELOPMENT.md`、`UPSTREAM.md`、`DIVERGENCE.md`、`SKILL-SPEC.md`），避免覆蓋上游 GitHub Pages 站台 `docs/`。
  - 補齊 `tools/`（正本同步 `check_upstream_updates.py` 與 `check_dependency_freshness.py`、`validate_skills.py`、`check_divergence.py`、`check_links.py`、`dev_check.ps1`）、`tests/` 與 `.github/` workflows（Windows-only `ci.yml`、`codeql.yml`、`upstream-check.yml`、`dependency-freshness.yml`、`dependabot.yml`）。
  - 新增 `.cursor/rules/no-upstream-pr.mdc`、`.editorconfig`、`.gitattributes`、`.python-version`、`pyproject.toml`、`requirements-dev.txt`。
- 修補上游腳本 3 處 Windows 路徑相容性缺陷（登記於 `docs/fork/DIVERGENCE.md`）：
  - `scripts/selftest.mjs`：改用 `fileURLToPath(import.meta.url)` 取代 `new URL(import.meta.url).pathname`。
  - `scripts/shoot.mjs`、`scripts/record.mjs`：改用 `os.homedir()` 與 `path.join(..., 'package.json')` 解析 Playwright 路徑，支援 `.claude` 與 `.agents` 目錄。
- 修補 `scripts/build.mjs` 兩筆 CodeQL high 告警（`js/incomplete-multi-character-sanitization` #1 / `#2`）：將 `lint()` 內註解與標籤移除改為不動點迴圈（登記於 `docs/fork/DIVERGENCE.md`）。
- 新增 `docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md`：整理兩篇 GPT-6.3 Astra 實測文章（六個案例與技術路線演進、三個核心 Prompt 心法、可複用範本、影片推理閉環與數位生產資料觀點），並於 `README.md`、`README.en.md`、`NOTICE.md` 補上原文來源與作者 credit。
