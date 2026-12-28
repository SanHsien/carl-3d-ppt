# 覆核狀態（REVIEW.md）

> 本檔記錄最新一輪覆核的風險快照，不是歷史流水帳。
> 覆核日期：2026-12-26（初始 fork 骨架，上游基準 `003db6c`）。

## 已發現並修補

| 編號 | 項目 | 原始症狀 | 修補方式 | 驗證證據 |
| --- | --- | --- | --- | --- |
| R-01 | `scripts/selftest.mjs` Windows 路徑錯誤 | `new URL(import.meta.url).pathname` 在 Windows 回傳 `/D:/...`，`path.join` 組出 `C:\D:\...`，執行即 `ENOENT` | 改用 `fileURLToPath(import.meta.url)` | `tests/test_windows_scripts.py` 與 `node scripts/selftest.mjs` 全數 16 項通過（exit 0） |
| R-02 | `scripts/shoot.mjs`、`scripts/record.mjs` Playwright 探索路徑不相容 Windows | 使用 `process.env.HOME + '/.claude/skills/gstack/'` 與 `process.cwd() + '/'` 傳給 `createRequire`，Windows 上 `HOME` 常未定義且尾斜線路徑格式不一致 | 改用 `os.homedir()` 與 `path.join(dir, 'package.json')`，並同時檢查 `.claude` 與 `.agents` 目錄 | `tests/test_windows_scripts.py` 靜態契約測試與 `node --check` |
| R-03 | `scripts/build.mjs` 2 筆 CodeQL high 告警（#1、`#2`） | `lint()` 第 73、124 行單次 `.replace()` 觸發 `js/incomplete-multi-character-sanitization` | 改用 `stripComments()`（含 `--!?>`）與 `stripTags()` 不動點迴圈 | `tests/test_windows_scripts.py` 巢狀註解／標籤回歸測試與 `selftest.mjs` |

## 已知限制 / 未實測項目

- `shoot.mjs` 與 `record.mjs` 依賴本機 Playwright Chromium 與 `ffmpeg`，本次建置未安裝瀏覽器端到端跑完；後續列於 [`ROADMAP.md`](ROADMAP.md) 中期項追蹤。
- 上游 `assets/*.js`（`three.min.js`、`GLTFLoader.js`、`BufferGeometryUtils.js`、`SkeletonUtils.js`、`meshopt_decoder.js`）與 `docs/**` 展示站資料為第三方／展示資產，CodeQL 以 `paths-ignore` 排除以免產生雜訊。

## 2026-12-27 程式碼覆核

修正 `fc06008`。建置時拒絕輸出到同一檔案的別名，避免覆寫原稿。用暫存硬連結驗證會以 2 結束且來源逐位元組不變。輸出大小採 UTF-8 位元組；文件檢查可辨識長圍欄、圖片來源及查詢參數。Windows 本機 23 項測試通過。

## 2026-12-28 CodeQL #3、#4（檔案檢查與使用之間的空檔）

`fc06008` 先用路徑檢查來源與輸出是不是同一個檔案，之後再用路徑重新讀寫；這段空檔檔案可能被換掉。改為來源只開一次，檢查與讀取用同一個控制代碼；輸出先寫暫存檔再改名，不會寫進既有檔案的內容，所以就算輸出在檢查後變成來源的連結，原稿也不會被蓋掉。`selftest` 與 23 個測試通過。
