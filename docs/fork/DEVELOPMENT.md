# 開發與驗收指南

## 環境需求

- **作業系統**：Windows 11（PowerShell 7 / `pwsh`）
- **Python**：3.14（維護工具與 pytest）
- **Node.js**：22+（產品建置腳本與回歸測試）
- **選用（實機截圖與錄影）**：Playwright Chromium、`ffmpeg`、Blender 5.2+（重跑 `examples/goodcase-8slides/scripts/*.py` 時需要）

## 首次建置

```powershell
git clone https://github.com/SanHsien/carl-3d-ppt.git C:\GitHub\carl-3d-ppt
cd C:\GitHub\carl-3d-ppt
git remote add upstream https://github.com/LearnPrompt/carl-3d-ppt.git
gh repo set-default SanHsien/carl-3d-ppt

python -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-dev.txt
```

## 本機一鍵 Gate（`tools/dev_check.ps1`）

```powershell
pwsh -NoProfile -File tools\dev_check.ps1
```

依序執行以下檢查，任一步失敗即中止並回傳非 0：

| 步驟 | 指令 | 用途 |
| --- | --- | --- |
| 1 | `python -m compileall -q tests tools` | 驗證維護工具與測試 Python 語法 |
| 2 | `python -m ruff check --select E9,F --target-version py311 tests tools` | 語法與 pyflakes 靜態檢查 |
| 3 | `python -m pytest tests -q` | 維護工具、分岔登記與 Windows 腳本合約測試 |
| 4 | `python tools/validate_skills.py` | 驗證根目錄 `SKILL.md` frontmatter 與關鍵產品資產 |
| 5 | `python tools/check_divergence.py` | 強制比對 `docs/fork/DIVERGENCE.md` 與實際上游檔差異 |
| 6 | `node --check <*.mjs>` | 語法檢查所有追蹤的 `.mjs` 腳本 |
| 7 | `node scripts/selftest.mjs` | 實跑產品 build 與 15 項 CS-1／時間軸負面測試 |
| 8 | `python tools/check_links.py` | 檢查維護用 Markdown 的相對連結與圖片路徑 |

## 與 CI 對照

| Workflow | Runner | 內容 |
| --- | --- | --- |
| `.github/workflows/ci.yml` | `windows-latest` | 安裝 `requirements-dev.txt` 後執行 `pwsh -NoProfile -File tools/dev_check.ps1`（`fetch-depth: 0` 確保可計算分岔） |
| `.github/workflows/codeql.yml` | `ubuntu-latest` | `javascript-typescript` 與 `python` 靜態安全掃描（排除第三方 `assets/*.js` 與展示站 `docs/**`；Dependabot PR 跳過 SARIF 上傳） |
| `.github/workflows/upstream-check.yml` | `ubuntu-latest` | 每週一執行 `python tools/check_upstream_updates.py --strict` |
| `.github/workflows/dependency-freshness.yml` | `ubuntu-latest` | 每月 1 號執行 `python tools/check_dependency_freshness.py --github-output` |

## 常用本機維護檢查

```powershell
# 檢查上游更新（commit / PR / issue 三軸）
python tools/check_upstream_updates.py --strict

# 檢查宣告依賴下限與 GitHub Actions 新鮮度
python tools/check_dependency_freshness.py --strict
```
