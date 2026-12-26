# 決策紀錄（DECISIONS.md）

本檔記錄本 fork（`SanHsien/carl-3d-ppt`）的長期維護取捨與上游審查判決。每筆結論須附可查證證據與觸發條件。

## D-01：公開入口改以繁體中文為主，並保留上游簡中、英文、日文版本（2026-12-26）

- **決定**：將原 `README.md` 逐字備份為 `README.zh-CN.md`，重寫 `README.md` 為繁體中文主入口，`README.en.md` 保留英文鏡像並補上語言列與 Fork Notice，`README.ja.md` 保持原狀。
- **理由**：符合 `SanHsien/repo-fleet-ops` 艦隊規範；同時保留上游完整原始內容與授權 attribution。不轉載作者宣傳、贊助或社群引流內容。
- **觸發條件**：上游更新 `README.md`／`README.en.md` 時，同步更新 `README.zh-CN.md`／`README.en.md` 並將新產品說明翻入繁中 `README.md`。

## D-02：維護文件隔離於 `docs/fork/`，保留上游 GitHub Pages `docs/`（2026-12-26）

- **決定**：本 fork 的所有維護文件（`DECISIONS.md`、`DEVELOPMENT.md`、`UPSTREAM.md`、`DIVERGENCE.md`、`SKILL-SPEC.md`）統一放在 `docs/fork/`。
- **證據**：上游 `docs/` 包含 `.nojekyll`、`index.html`、`goodcase-v2/`、`redchair/`、`v1-classic/`、`videos/`、`zhaozhou-chunks/`、`images/`，是完整的 GitHub Pages 互動展示站。
- **觸發條件**：僅在上游遷移或移除 Pages 展示站時重新評估是否搬回 `docs/` 根目錄。

## D-03：CI 採 Windows-only 測試策略（2026-12-26）

- **決定**：`.github/workflows/ci.yml` 僅設 `windows-latest`（Python 3.14 + Node 22）執行 `tools/dev_check.ps1`；不設 macOS 或 Linux 測試 job。
- **理由**：對齊 `repo-fleet-ops` 2026-12-22「只維護 Windows」政策；`codeql.yml`、`upstream-check.yml`、`dependency-freshness.yml` 等與平台無關的檢查仍跑 `ubuntu-latest`。
- **觸發條件**：維護者明確變更目標開發／執行平台。

## D-04：最小修補上游腳本 3 處 Windows 路徑缺陷（2026-12-26）

- **決定**：直接修補 `scripts/selftest.mjs`、`scripts/shoot.mjs`、`scripts/record.mjs`，全部登記於 [`DIVERGENCE.md`](DIVERGENCE.md)。
- **證據**：
  - `scripts/selftest.mjs:7` 原本使用 `new URL(import.meta.url).pathname`，在 Windows 11 + Node v26.12.1 實測組出 `C:\D:\AgentData\worktrees\carl-3d-ppt\init-scaffold\assets\template.html` 並以 `ENOENT`（exit 1）失敗；改用 `fileURLToPath(import.meta.url)` 修正。
  - `scripts/shoot.mjs:15` 與 `scripts/record.mjs:37` 原本使用 `process.env.HOME + '/.claude/skills/gstack/'` 與 `process.cwd() + '/'` 傳給 `createRequire`，Windows 上 `HOME` 未定義且尾斜線格式不可靠；改用 `os.homedir()` 與 `path.join(dir, 'package.json')`，並同時檢查 `.claude` 與 `.agents`。
  - `scripts/build.mjs:19` 使用 `new URL('../assets/' + f, import.meta.url)` 直接交給 `fs.readFileSync`，Node 原生支援 `URL` 物件，無需改動。
- **觸發條件**：上游合併等效 Windows 路徑修正時，比對後改採上游版本並移除對應分岔列。

## D-05：首輪上游四面向審查（基準 `003db6c`，2026-12-26）

- **範圍**：commit 至 `003db6ca739a26ae7ee8a801108101d93516c90f`（2026-12-13，`v2.5` + mobile case switcher fix）、PR `#0`（無任何 PR）、Issue `#1`（closed）、分支 `main`。
- **判決**：
  - **PR 軸**：0 筆。
  - **Issue #1**（`closed`，標題 `PRESINTATION`）：內容僅為 `<!-- Failed to upload "TАСТЕЛМАШ (территория).pdf" -->`，屬外部使用者上傳失敗之無效空 issue，**略過不採用**。
  - **觸發條件**：上游 `main` 出現 `003db6c` 之後的 commit、PR > 0 或 issue > 1。

## D-06：修補 `scripts/build.mjs` 兩筆 CodeQL high 告警（2026-12-26）

- **告警來源**：CodeQL `javascript-typescript security scan` 於 commit `226e842` 報出：
  - `#1`：`js/incomplete-multi-character-sanitization` @ `scripts/build.mjs:73`
  - `#2`：`js/incomplete-multi-character-sanitization` @ `scripts/build.mjs:124`
- **決定**：在 `lint()` 內改用不動點（fixpoint）迴圈 `stripComments()`（涵蓋 `--!?>` 且保留 `<!--THREE-->`、`<!--GLTF_LOADER-->`）與 `stripTags()`（先依 `<br>` 分行再逐行清除標籤），不更動頂層 CLI 行為，並登記於 [`DIVERGENCE.md`](DIVERGENCE.md) 與補回歸測試 `tests/test_windows_scripts.py`。
- **觸發條件**：上游合併等效淨化修正時改採上游並移除對應分岔列。

## D-07：Windows 11 實機瀏覽器煙霧測試、全域 Playwright 探索與 ANGLE D3D11 加速（2026-12-27）

- **問題**：實機於 Windows 11 檢查時發現兩處瓶頸：(1) 若未安裝 `gstack`，`shoot.mjs`／`record.mjs` 無法命中全域 npm 之 `@playwright/mcp` 內建 Playwright，亦無環境變數覆寫；(2) 非 macOS 寫死 `--use-angle=swiftshader`，導致軟體渲染耗時偏長。
- **實測數據**（Windows 11 + Node v26.12.1 + FFmpeg 9.1 + NVIDIA GeForce RTX 3060，標的 `assets/template.html` 建置之 `12` 頁／`26` 拍簡報）：
  - `--use-angle=d3d11`：`26` 拍截圖 **`8.38 s`**、`120` 幀（5s @ 24fps）錄影 **`4.52 s`**、`0` console/page 錯誤。
  - `--use-angle=swiftshader`：`26` 拍截圖 `59.16 s`、`120` 幀錄影 `29.14 s`、`0` 錯誤。
  - D3D11 實測加速：**截圖 `7.06×`、錄影 `6.45×`**。
- **決定**：擴充 `scripts/shoot.mjs` 與 `scripts/record.mjs` 支援 `CARL_3D_PPT_PLAYWRIGHT_DIR`、`NODE_PATH`、`%APPDATA%\npm\node_modules`（含 `@playwright/mcp`）探索，並新增 `--gpu auto|d3d11|metal|swiftshader`（環境變數 `CARL_3D_PPT_GPU`），Windows `auto` 優先 `d3d11` 並保留 `swiftshader` 回退；同步登記於 [`DIVERGENCE.md`](DIVERGENCE.md) 並於 `ROADMAP.md` 結案對應中期煙霧測試項目。
- **觸發條件**：上游合併等效 Windows D3D11 與彈性 Playwright 探索邏輯時改採上游。
