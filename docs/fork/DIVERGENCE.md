# 分岔登記表

本檔登記本 fork 對**上游持有檔案**的每一筆修改或刪除。新增檔案（例如 `AGENTS.md`、`FORK.md`、`tools/`、`docs/fork/`）不在此登記，清單見 [`FORK.md`](../../FORK.md)。

[`tools/check_divergence.py`](../../tools/check_divergence.py) 會比對 `tools/upstream_baseline.json` 的 `reviewed_through` 到目前工作樹的所有修改／刪除，與下表必須完全一致。`README.zh-CN.md` 以 `RENAME_ALIASES` 視為 `README.md` 簡中原文的保留鏡像。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
|---|---|---|---|---|
| `.gitignore` | 6 行 OS / Node / 輸出檔忽略規則。 | 尾端追加 `# --- fork ---` 區塊（`.venv/`、`.pytest_cache/`、`.ruff_cache/`、`__pycache__/`、`*.pyc`、`upstream-review-report.md`、`dependency-freshness-report.md`）。 | 本 fork 維護工具與報告檔不應進入版控。 | 上游新增規則合併在 fork 區塊之上，保留不重複的 fork 忽略項。 |
| `README.md` | 簡體中文主說明。 | 改寫為繁體中文主入口，語言列加入繁中／簡中／英文／日文，開頭加入 Fork 說明與本 fork Windows 開發指令；不含上游宣傳／引流區塊。 | 公開入口改以繁中為主，對齊艦隊規範，原簡中內容保留於 `README.zh-CN.md`。 | 上游改 `README.md` 時先同步 `README.zh-CN.md`，再將新產品內容人工翻進本檔，勿整檔覆蓋。 |
| `README.en.md` | 英文說明，語言列僅連中文／英文／日文，無 Fork Notice。 | 語言列補上繁體中文與簡體中文連結，標題下方加上英文 Fork Notice 連至 `FORK.md`、`NOTICE.md` 與 `docs/fork/DIVERGENCE.md`。 | 提供英文讀者清楚的 fork 來源與維護文件入口。 | 上游改 `README.en.md` 時保留語言列與 Fork Notice，其餘段落同步上游。 |
| `README.zh-CN.md` | 不存在於此路徑；原文位於上游 `README.md`。 | 新增檔案，逐字保留上游 `README.md`（簡中原文）。 | 保留上游簡中原文鏡像而不覆蓋繁中主入口；由 `check_divergence.py` 的 `RENAME_ALIASES` 追蹤。 | 上游改 `README.md` 時將原文直接更新至此檔。 |
| `scripts/selftest.mjs` | 第 7 行使用 `new URL(import.meta.url).pathname`。 | 改匯入 `fileURLToPath` 並使用 `fileURLToPath(import.meta.url)`。 | Windows 上 `.pathname` 會回傳 `/D:/...`，`path.join` 組出 `C:\D:\...` 導致 `ENOENT`（實測 exit 1）。 | 上游改用 `fileURLToPath` 或等效跨平台寫法時採用上游並刪除此列；否則保留此修正。 |
| `scripts/shoot.mjs` | 用 `process.cwd() + '/'` 與 `process.env.HOME + '/.claude/skills/gstack/'` 呼叫 `createRequire`，非 macOS 一律回退 `swiftshader`。 | 以 `CARL_3D_PPT_PLAYWRIGHT_DIR`、`NODE_PATH`、Windows `%APPDATA%\npm\node_modules`（含 `@playwright/mcp`）與 `os.homedir()` 探索 Playwright；新增 `--gpu`／`CARL_3D_PPT_GPU`，Windows `auto` 優先 `--use-angle=d3d11` 並可安全回退 `swiftshader`，報告附 `gpu` 欄位。 | 修復 Windows `HOME` 未定義與找不到全域 Playwright，且實測 RTX 3060 下 D3D11 截圖加速 `7.06×`（`8.38s` vs `59.16s`）。 | 上游採用等效跨平台探索與 Windows D3D11 支援時改採上游並刪除此列；否則保留此修正。 |
| `scripts/record.mjs` | 用 `process.cwd() + '/'` 與 `process.env.HOME + '/.claude/skills/gstack/'` 呼叫 `createRequire`，非 macOS 一律回退 `swiftshader`。 | 與 `scripts/shoot.mjs` 相同：支援環境變數／全域 npm／`os.homedir()` Playwright 探索與 `--gpu`（Windows `auto` 優先 `d3d11`、失敗回退 `swiftshader`），報告附 `gpu` 欄位。 | 同 `scripts/shoot.mjs`，且實測 120 幀錄影 D3D11 加速 `6.45×`（`4.52s` vs `29.14s`）。 | 上游採用等效跨平台探索與 Windows D3D11 支援時改採上游並刪除此列；否則保留此修正。 |
| `scripts/build.mjs` | `lint()` 第 73 行與第 124 行各使用單次 `.replace()` 移除 HTML 註解與標籤。 | 新增 `stripComments()`（搭配 `--!?>`）與 `stripTags()` 不動點迴圈（先依 `<br>` 分行再對每行去除標籤）。另以檔案識別碼攔截指向原稿的輸出別名，並按 UTF-8 位元組計算大小。 | 消除 CodeQL `js/incomplete-multi-character-sanitization` 兩筆 high 告警（#1、`#2`），防止巢狀註解或標籤殘留。 | 上游合併等效不動點淨化修正時改採上游並刪除此列；否則保留此修正。 |
