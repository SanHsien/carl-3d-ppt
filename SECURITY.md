# 安全政策

## 支援範圍

本 fork 的安全修補僅針對 `SanHsien/carl-3d-ppt` 最新 `main` 分支。產品本體的安全問題亦會視情況評估是否回報上游 [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)。

## 私下回報

請使用本 repo 的 GitHub Security Advisories（**Security → Report a vulnerability**）私下回報，勿先建立公開 Issue。

回報內容請包含：影響範圍、重現步驟、受影響版本與最小必要證據。勿附上真實 API key、token、cookie 或私人資料。

## 使用注意事項

- 生成的單檔 `deck.html` 設計為離線播放，不應發出外部網路請求；開啟來源不明的 HTML 仍建議於受隔離環境檢視。
- `scripts/shoot.mjs` 與 `scripts/record.mjs` 會在本機啟動 Chromium／Chrome 與 `ffmpeg` 並執行頁面內 JavaScript，請勿對未經審閱或來源不明的 `deck.html` 執行。
- 不要把 `.env`、憑證或私人簡報檔案提交至版本控制。
