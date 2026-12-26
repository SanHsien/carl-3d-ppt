# 上游追蹤

- 上游：[`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)（MIT）
- 本線：[`SanHsien/carl-3d-ppt`](https://github.com/SanHsien/carl-3d-ppt)

## 設定 remote

```powershell
git remote add upstream https://github.com/LearnPrompt/carl-3d-ppt.git
git remote -v
gh repo set-default SanHsien/carl-3d-ppt
gh repo set-default --view    # 必須回 SanHsien/carl-3d-ppt
```

`gh` 在 fork clone 的預設 repo 是上游，每個新 clone 必須先執行 `set-default`。詳見 [`.cursor/rules/no-upstream-pr.mdc`](../../.cursor/rules/no-upstream-pr.mdc)。

## 審查流程

```text
git fetch upstream main
        |
        v
python tools/check_upstream_updates.py --strict
        |  產生 upstream-review-report.md（commit / PR / issue）
        v
逐筆評估（含 --state all 與 head SHA 檢查）
        |
        +-- 採用 -> merge / cherry-pick -> 更新 DIVERGENCE.md -> 跑 dev_check.ps1 -> 記 DECISIONS.md
        +-- 略過 -> 記 DECISIONS.md（附證據與觸發條件）
        |
        v
驗證通過後推進 tools/upstream_baseline.json 與本檔清冊
```

Baseline 代表「已審查」，不代表「全部已合併」。

## 審查清冊

| 日期 | commit 水位 | PR 水位 | issue 水位 | 說明 |
| --- | --- | --- | --- | --- |
| 2026-12-26 | `003db6c` | 0 | 1 | 建立 fork 骨架（上游 `v2.5` + mobile switcher 修正）。PR 0 筆；Issue #1（closed，空 PDF 上傳失敗紀錄）略過。詳見 [`DECISIONS.md`](DECISIONS.md) D-05。 |

## 本 fork 不同步的項目

- 維護骨架（`AGENTS.md`、`FORK.md`、`NOTICE.md`、`docs/fork/`、`tools/`、`tests/`、`.github/`、`.cursor/`）留在這裡，除非維護者在當次對話明確同意回貢。
- 上游個人宣傳、贊助或社群引流內容不轉載進繁中 `README.md`（原檔保留於 `README.zh-CN.md`）。
