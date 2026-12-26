# AGENTS.md

給 Codex、Claude Code、Cursor 與 Antigravity 等自動化代理在本專案工作時的指引。產品與使用方式先讀 [`README.md`](README.md)；開發與驗收細節見 [`docs/fork/DEVELOPMENT.md`](docs/fork/DEVELOPMENT.md)。

## 專案定位

這是 [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)（原作者 LearnPrompt / Carl）的 **MIT 授權 Windows-first 維護型 fork**。
產品本體是一個 Agent Skill：把演講稿、產品發表或科普內容轉成 100% 離線單檔 3D HTML 互動簡報（Three.js + Blender 烘焙 GLB + Meshopt + CS-1 風格鎖 + 配音節拍與帶聲錄影盲審）。

- `origin` 是 `SanHsien/carl-3d-ppt`，`upstream` 是原作者 repo，預設分支皆為 `main`。
- 主要開發與完整驗收環境是 **Windows 11 + PowerShell**。依艦隊「只維護 Windows」政策，CI 測試僅在 `windows-latest` 執行。
- 上游 `docs/` 是 GitHub Pages 互動展示站，因此本 fork 所有維護文件與技巧整理（含 [`docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md`](docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md)）隔離放在 `docs/fork/`，不可混入 `docs/` 根目錄。
- 根目錄只保留本檔（`AGENTS.md`）作為 AI 代理指令單一真相源，不新增 `CLAUDE.md` 或 `GEMINI.md`。

## 硬性邊界

- **產品本體以上游為準，非必要不改寫。** `SKILL.md`、`references/`、`assets/`、`examples/` 與 `docs/`（不含 `docs/fork/`）為上游產品與展示站資產。
  - 凡修改上游既有檔案（目前包含 `.gitignore`、`README.md`、`README.en.md`、`README.zh-CN.md`、`scripts/selftest.mjs`、`scripts/shoot.mjs`、`scripts/record.mjs`），必須同步登記於 [`docs/fork/DIVERGENCE.md`](docs/fork/DIVERGENCE.md)，由 `tools/check_divergence.py` 強制比對。
- **保留原始授權與第三方授權。** 根目錄 [`LICENSE`](LICENSE) 為 MIT；`assets/three.LICENSE`、`assets/meshoptimizer.LICENSE`、`assets/fonts/OFL.txt` 不得移除或改寫。
- **不要動用 `docs/` 作為維護文件目錄**（`docs/` 是上游 GitHub Pages 站台）；維護文件一律放 `docs/fork/`。
- **不要把 `.env`、API key、cookie、個人憑證或私人簡報資料提交進 repo。**
- **不要推送到 `upstream`、不要 force-push `main`、不要刪 `upstream` remote。**
- **不要為了讓稽核變綠而加裝飾性 workflow、註解掉測試或吞掉例外。**
- **專案交付的是 Agent Skill 與 Node.js 腳本，不是 Python 套件。** `pyproject.toml` 僅放 `[tool.*]` 工具設定，不加 `[project]` 或 `[build-system]`。

## 技術與資料流

- `SKILL.md`：產品 skill 入口（位於 repo 根目錄，`name: carl-3d-ppt`）。
- `references/style-lock.md`：CS-1 排印骨架鎖規範。
- `assets/`：HTML 範本、Three.js r187、`GLTFLoader`、`SkeletonUtils`、`BufferGeometryUtils`、`MeshoptDecoder` 與離線字型。
- `scripts/`：`build.mjs`（建置與 CS-1 校驗）、`selftest.mjs`（回歸自檢）、`shoot.mjs`（靜幀與版面稽核）、`record.mjs`（帶音軌錄影）。
- `tools/`：`check_upstream_updates.py` 與 `check_dependency_freshness.py`（與 `SanHsien/repo-fleet-ops` 正本逐位元組相同）、`validate_skills.py`、`check_divergence.py`、`check_links.py`、`dev_check.ps1`。
- `tests/`：pytest 合約測試。

## 開發與驗收

- 分支＋worktree 開發（worktree 放在 `D:\AgentData\worktrees\carl-3d-ppt\<任務名>`），小步提交，閘門全綠後 `git merge --ff-only` 回 `main` 再推送。
- 修改後必須實際執行 Windows gate：

```powershell
pwsh -NoProfile -File tools\dev_check.ps1
```

- 上游同步流程（四面向：commit、PR、issue、分支，缺一不可）：
  1. `git fetch upstream main`
  2. `python tools/check_upstream_updates.py --strict`
  3. 逐筆審查並記錄證據與觸發條件於 [`docs/fork/DECISIONS.md`](docs/fork/DECISIONS.md)
  4. 驗證通過後再推進 `tools/upstream_baseline.json` 對應水位與 [`docs/fork/UPSTREAM.md`](docs/fork/UPSTREAM.md) 清冊
- **PR、push、release 一律指向 `SanHsien/carl-3d-ppt`。** 對上游回貢需要維護者在當次對話明確同意。每個 clone 先執行 `gh repo set-default SanHsien/carl-3d-ppt`。

## 路線圖

- [`ROADMAP.md`](ROADMAP.md) 是本 repo 後續工作的單一真相源。完成或新增工作時，在同一個 commit 更新它：做完的列刪掉、新工作加進去。
