# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 現況段的狀態為 2026-12-26 建立 fork 骨架（上游基準 `003db6c`、`v2.5`）時的快照；開工前先重查 GitHub。

## 現況

上游 `LearnPrompt/carl-3d-ppt`（3D HTML 互動簡報 Agent Skill，MIT）的 Windows-first 維護型 fork（`SanHsien/carl-3d-ppt`）。2026-12-26 完成初始架構補足、Windows 腳本路徑修補、分岔登記與維護工具建置；上游審查水位 `003db6c`／PR 0／issue 1（`tools/upstream_baseline.json`）。Dependabot alerts 與自動安全更新已開啟；遠端 CI 與 branch protection 將於首次推送後確認。

## 近期：可以直接動手
| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 無 | 初始 fork 骨架與 Windows 路徑修補已完成，待上游更新再審查 | — | — | `tools/upstream_baseline.json` |

## 中期：等條件成立再做
| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 上游新版審查 | `Upstream check`（每週一 03:00 UTC）轉 failure，或上游 `main` 出現 `003db6c` 之後的 commit／新 PR／新 issue | 逐筆判決寫進 `docs/fork/DECISIONS.md`，有採用者跑 `pwsh -NoProfile -File tools\dev_check.ps1` 綠並更新 `docs/fork/UPSTREAM.md` 與 `tools/upstream_baseline.json` | Claude Opus | `.github/workflows/upstream-check.yml`；`docs/fork/UPSTREAM.md` |
| 補上 `shoot.mjs`／`record.mjs` 的實機 Windows 瀏覽器煙霧測試 | 本機或 CI 具備 Playwright Chromium 與 `ffmpeg` 環境時 | 以範本輸出 `deck.html` 並實跑 `node scripts/shoot.mjs` 與 `node scripts/record.mjs --max-sec 5` 回 0，產出 `shots/contact.jpg` 與 `video_audit/preview.mp4` | Claude Sonnet | `docs/fork/DECISIONS.md` D-04；`REVIEW.md` |

## 刻意不做
| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 在 `docs/` 根目錄放置 fork 維護文件 | 上游 `docs/` 是 GitHub Pages 展示站，混放會污染站台與同步路徑 | 上游移除或遷移展示站目錄 |
| 新增 macOS 或 Linux 測試 job | 依艦隊 2026-12-22 政策，只維護 Windows 執行環境 | 維護者明確變更支援平台 |
| 轉載上游宣傳、贊助或社群引流內容 | 維護型 fork 公開入口僅保留產品介紹、來源 credit 與開發指南 | 不重新考慮 |

## 維護方式

上游節奏：每週一 `Upstream check`，failure 才審查；判決與水位見 [`docs/fork/DECISIONS.md`](docs/fork/DECISIONS.md)、[`docs/fork/UPSTREAM.md`](docs/fork/UPSTREAM.md)。依賴：每月 `Dependency freshness` 加 Dependabot。修改任何上游既有檔案必須同步更新 [`docs/fork/DIVERGENCE.md`](docs/fork/DIVERGENCE.md)。
