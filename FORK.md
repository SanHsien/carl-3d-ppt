# Fork 維護說明

本 repo fork 自 [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)（原作者 LearnPrompt / Carl），沿用 MIT License 與完整 Git 歷史。

## 為什麼維護 fork

- 追蹤上游持續更新的 `carl-3d-ppt` 3D PPT Agent Skill（CS-1 風格鎖、Blender 高模 + Cycles 烘焙 + Meshopt 壓縮、Three.js 60 fps 互動與帶聲錄影盲審閉環）。
- 採 **Windows-first** 維護：修復上游腳本在 Windows 上的路徑與環境變數缺陷，提供可重現的 Windows 開發 gate 與 Windows CI。
- 公開入口改以繁體中文為主，上游簡中原文保留於 `README.zh-CN.md`，英文鏡像在 `README.en.md`，日文原文保留於 `README.ja.md`。
- 建立艦隊標準治理骨架：上游 commit／PR／issue 四面向追蹤、依賴新鮮度檢查、CodeQL 掃描、分岔登記強制比對與文件連結檢查。

**回貢判準**：修的是上游通用 bug 就回報／回貢（需維護者當次同意）；本 fork 獨創的繁中文件、治理骨架與 Windows CI 留在這裡。

## 與上游的差異

上游檔案的逐筆修改登記在 [`docs/fork/DIVERGENCE.md`](docs/fork/DIVERGENCE.md)（由 `tools/check_divergence.py` 機器強制比對）。以下為本 fork 新增的維護骨架：

| 路徑 | 說明 |
| --- | --- |
| `AGENTS.md` | 本 fork 的 AI 代理維護單一真相源 |
| `FORK.md` / `NOTICE.md` | 來源、第三方授權邊界、remote 與開發環境說明 |
| `CONTRIBUTING.md` / `SECURITY.md` / `CODE_OF_CONDUCT.md` | 貢獻、安全回報與行為準則 |
| `CHANGELOG.md` / `CHANGELOG.en.md` | 僅記本 fork 維護歷史，不複製上游產品演進 |
| `ROADMAP.md` / `REVIEW.md` | 本 repo 後續工作單一真相源與最新覆核快照 |
| `docs/fork/` | 維護決策、開發對照、上游清冊、分岔登記、SKILL 規格與 [`GPT-6.3-ASTRA-PLAYBOOK.md`](docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md)（避開上游 GitHub Pages `docs/`） |
| `tools/` | `check_upstream_updates.py`、`check_dependency_freshness.py`（正本同步）、`validate_skills.py`、`check_divergence.py`、`check_links.py`、`dev_check.ps1` |
| `tests/` | pytest 合約測試與 Windows 腳本回歸測試 |
| `.github/` | `dependabot.yml`、`dependency-deferrals.json`、`ci.yml`（Windows-only）、`codeql.yml`、`upstream-check.yml`、`dependency-freshness.yml`、issue / PR 範本 |
| `.cursor/rules/no-upstream-pr.mdc` | PR 只打 `SanHsien/carl-3d-ppt` 的機器層規則 |
| `.editorconfig` / `.gitattributes` / `.python-version` / `pyproject.toml` / `requirements-dev.txt` | 跨編輯器換行與維護工具設定（無 `[project]`） |

## 授權與第三方元件

本專案本體為 MIT License（見 [`LICENSE`](LICENSE)）。內含第三方元件授權見 [`NOTICE.md`](NOTICE.md)：
- Three.js（MIT，[`assets/three.LICENSE`](assets/three.LICENSE)）
- meshoptimizer（MIT，[`assets/meshoptimizer.LICENSE`](assets/meshoptimizer.LICENSE)）
- Unbounded、Geist、Geist Mono 字型（SIL OFL 1.1，[`assets/fonts/OFL.txt`](assets/fonts/OFL.txt)）

## 分支與 remote

- `origin/main`：SanHsien 維護線，唯一長期分支。
- `upstream/main`：原作者專案，只 fetch、不 push。
- 每個 clone 先執行 `gh repo set-default SanHsien/carl-3d-ppt`，避免裸跑 `gh pr create` 誤打上游。

同步步驟與審查流程見 [`docs/fork/UPSTREAM.md`](docs/fork/UPSTREAM.md)。

## 換一台電腦怎麼開發

```powershell
git clone https://github.com/SanHsien/carl-3d-ppt.git C:\GitHub\carl-3d-ppt
cd C:\GitHub\carl-3d-ppt
git remote add upstream https://github.com/LearnPrompt/carl-3d-ppt.git
gh repo set-default SanHsien/carl-3d-ppt
python -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools\dev_check.ps1
```
