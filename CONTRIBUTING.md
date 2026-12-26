# 貢獻指南

## 開始前

1. 先讀 [`AGENTS.md`](AGENTS.md)、[`FORK.md`](FORK.md) 與 [`README.md`](README.md)。
2. 產品本體（`SKILL.md`、`references/`、`assets/`、`examples/`、展示站 `docs/`）的實質功能變更，優先考慮回報 [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)。
3. 勿提交 API key、cookie、個人憑證或私人簡報內容。
4. 動到 `SKILL.md` 或腳本結構前先讀 [`docs/fork/SKILL-SPEC.md`](docs/fork/SKILL-SPEC.md)。

## 本機開發

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools\dev_check.ps1
```

需要 Node.js 22+ 與 Python 3.14 在 PATH 上；執行 `shoot.mjs`／`record.mjs` 另需 Playwright Chromium 與 `ffmpeg`。

## 提交與修改規範

- 單一維護者模式下，從最新 `origin/main` 開 worktree 與分支，通過 `tools\dev_check.ps1` 後 `merge --ff-only` 回 `main` 並推送。
- 修改任何上游既有檔案時，必須同步更新 [`docs/fork/DIVERGENCE.md`](docs/fork/DIVERGENCE.md)。
- 修改公開使用方式時，同步更新 `README.md` 與 `README.en.md`。
- 提交訊息建議使用 Conventional Commits（`feat:`、`fix:`、`docs:`、`test:`、`chore:`）。
- 對上游開 PR 必須先取得維護者在當次對話明確同意。

## 授權

送出貢獻即表示同意以 [`LICENSE`](LICENSE) 所載之 **MIT License** 釋出。
