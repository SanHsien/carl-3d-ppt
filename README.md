繁體中文 | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

# carl-3d-ppt

> **Fork 說明**：本 repo 為 [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)（原作者 LearnPrompt / Carl，MIT License）的 Windows-first 維護型 fork。主要補齊 Windows 腳本路徑相容性、CI／Dependabot／CodeQL／上游追蹤骨架，以及維護文件與實戰技巧整理。差異與治理細節見 [`FORK.md`](FORK.md)、[`NOTICE.md`](NOTICE.md)、[`docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md`](docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md)、[`docs/fork/DECISIONS.md`](docs/fork/DECISIONS.md)、[`docs/fork/DEVELOPMENT.md`](docs/fork/DEVELOPMENT.md) 與 [`ROADMAP.md`](ROADMAP.md)。

**把任何簡報、演講稿、產品發表或歷史科普做成一個 100% 離線單檔 3D HTML 互動演示。**  
文字層用風格鎖（CS-1）守住清晰排印骨架，場景層放開到「一頁一畫風」——支援 Blender 精雕高模、Cycles 光照/AO 烘焙、Meshopt 壓縮、Three.js 60 fps 即時互動，以及配音節拍防劇透與帶聲錄影盲審閉環。雙擊即可播放，零外部網路請求。

### 一行安裝（Claude Code / Codex / Cursor / Antigravity）

```bash
# 上游原版
npx skills add LearnPrompt/carl-3d-ppt

# 本 Windows-first 維護型 fork
npx skills add SanHsien/carl-3d-ppt
```

![主案例：從白模線框到 Cycles 烘焙寫實趙州橋](docs/images/v25/zhaozhou-hero-21x9.jpg)

---

## 線上實機體驗大廳（上游原作者展示站）

所有線上演示皆支援：`← →` 或空白鍵翻頁 · **滑鼠拖曳 360° 旋轉 / 剖切 / 拆解** · `A` 自動播放帶旁白 · `O` 總覽 · `P` 講稿視窗 · `F` 全螢幕 · `M` 靜音（右上角懸浮列可隨時切換全部案例）。

| 作品定位 | 案例名稱 | 線上互動網頁 | 高清帶聲影片 |
|---|---|---|---|
| **主案例 · 歷史工程講解** | **《趙州橋為什麼 1400 年不倒》100 倍電影版** | [開啟主案例 3D 互動網頁](https://learnprompt.github.io/carl-3d-ppt/) | [播放高清講解影片](https://learnprompt.github.io/carl-3d-ppt/videos/?play=zhaozhou) · [MP4](https://github.com/LearnPrompt/carl-3d-ppt/releases/download/v2.5/zhaozhou-100x-highlight.mp4) |
| **宣傳案例 · 發表會級** | **《一把紅椅子的來路》GoodCase.ai 宣傳簡報** | [開啟紅椅宣傳 3D 網頁](https://learnprompt.github.io/carl-3d-ppt/redchair/) · [直達紅椅客廳第 7 頁](https://learnprompt.github.io/carl-3d-ppt/redchair/#7.1) | [播放完整宣傳片](https://learnprompt.github.io/carl-3d-ppt/videos/?play=redchair) · [毛玻璃拆解實錄](https://learnprompt.github.io/carl-3d-ppt/videos/?play=redchair-live) |
| **同題重畫 · v2 進化** | **《GoodCase 8 頁 6 畫風重畫版》** | [開啟重畫版 3D 網頁](https://learnprompt.github.io/carl-3d-ppt/goodcase-v2/) | [播放重畫版完整影片](https://learnprompt.github.io/carl-3d-ppt/videos/?play=goodcase-v2) · [MP4](https://github.com/LearnPrompt/carl-3d-ppt/releases/download/v2.5/goodcase-v2-redo-full.mp4) |
| **初版對照 · v1 經典** | **《GoodCase 8 頁 6 畫風初版》** | [開啟初版 v1 網頁對比](https://learnprompt.github.io/carl-3d-ppt/v1-classic/) | [進入全部影片放映廳](https://learnprompt.github.io/carl-3d-ppt/videos/) |

---

## 核心案例一覽

### 主案例：《趙州橋為什麼 1400 年不倒》（100 倍電影版）

8 頁 · 15 分鐘完整旁白 · 48 萬面古橋 + 23 萬面鍛鐵腰鐵 · 1080p 穩跑 60 fps。考據梁思成 1933 年實測尺寸，建模 28 道獨立拱券、4 個敞肩分洪小券與生鐵腰鐵，支援隨時暫停、拖曳旋轉與滑桿剖切。

| 實拍動態預覽 | 100 倍視覺精度重構前後同機位對比 |
|---|---|
| ![趙州橋 100 倍電影版動態實拍](docs/images/v25/demo-zhaozhou.gif) | ![趙州橋初版與 100 倍電影版同機位對比](docs/images/v25/zhaozhou-v1-vs-100x.jpg) |

<details>
<summary>展開檢視趙州橋 4 幕高清靜幀特寫</summary>

![趙州橋 100 倍電影版四幕抽幀](docs/images/v25/zhaozhou-100x-4frames.jpg)

</details>

### 宣傳案例：《一把紅椅子的來路》

8 頁 · 6 個原創電影級世界 · 124 萬三角面 · 52.9 MB 離線單檔 · 60 fps 即時互動。支援拖曳豎棱毛玻璃看即時光學折射、按 `X` 鍵拆解椅背與鏡頭鏡片、用滑鼠撥動金色豎琴。

| 實機互動錄影：拖曳毛玻璃折射 + 按 `X` 鍵拆解椅背 | 6 個原創電影級三維世界 8 鏡頭特寫 |
|---|---|
| ![紅椅客廳豎棱毛玻璃折射與拆解實錄動圖](docs/images/v25/demo-redchair.gif) | ![一把紅椅子的來路 8 鏡頭細節](docs/images/v25/redchair-8details.jpg) |

### 同題重畫：《GoodCase 8 頁 6 畫風重畫版》（v1 → v2）

75 萬面多洛米蒂高山 + 23 萬面軟陶工作台，配合 v2.5 音畫閉環盲審抓出並修掉第 4 頁標題提前 8 秒劇透分差的時間軸問題。

| 重畫版動態預覽 | 舊版（Opus 5.5） vs 新版（GPT-6.3 Astra 持續模式重畫） |
|---|---|
| ![GoodCase v2 重畫版動態實拍](docs/images/v25/demo-goodcase-v2.gif) | ![Opus 5.5 舊版與 GPT-6.3 Astra 重畫版逐頁對照](docs/images/v25/goodcase-v1-vs-v2.jpg) |

<details>
<summary>展開檢視音畫盲審防劇透紅框對照與初版 21 幀總覽</summary>

![音畫盲審抓取第 4 頁提前 8 秒劇透修前修後紅框對照](docs/images/v25/audio-anti-spoiler.jpg)

![全套 21 幀總覽拼圖](docs/images/contact.jpg)

</details>

---

## 核心特性

- **100% 離線單檔交付**：Three.js（r187）、`GLTFLoader`、`MeshoptDecoder`、離線字型（Unbounded / Geist / Geist Mono）、烘焙後的 `.glb` 模型以及選用的配音／背景音樂全部內聯進單一 `deck.html`，斷網雙擊即播，零外部網路請求。
- **鎖骨架、放畫風（CS-1）**：硬約束守住排印安全區、最小字號（≥ 24px）、標題行數、禁用藍紫漸層、資料誠實編碼與首尾辦公範本反轉；每頁可擁有獨立 `THREE.Scene`、三點布光、環境反射與曝光，互不串光。
- **三條製作路線**：
  - **輕量快速路線（約 1 MB）**：基於 `assets/template.html`，內建三點棚拍光、程序柔光棚反射、電影合成後處理、`K.bevelBox` 與 `K.contactShadow`。
  - **電影級高精路線（參考 `examples/goodcase-8slides/`）**：以 Blender 5.2 Python 腳本先驗純灰模剪影，再以 Cycles 烘焙光照、切線法線與 AO，搭配 Meshopt 壓縮輸出 GLB 並經 `#deck-assets` 自動內聯。
  - **持續模式講解型 3D 路線（v2.5）**：結合考據單、可拆解高模（`K.explode` / `K.focusPart` + Meshopt）、`#deck-cues` 配音節拍與 `data-reveal` 防劇透揭曉、著色器預熱，以及 `record.mjs` 帶音軌錄影盲審閉環。
- **靜幀 + 錄影雙閉環驗收**：`build.mjs` 校驗風格鎖、時間軸與離線內聯；`selftest.mjs` 驗證 16 項檢查；`shoot.mjs` 按精確列表拍靜幀並拼出 `contact.jpg`；`record.mjs` 逐幀錄製 `preview.mp4` 並檢查字幕閃跳與防劇透時間點。

---

## 快速開始

安裝完成後，直接向 AI 代理下達需求即可：

```text
用 carl-3d-ppt 製作一份 8 頁左右的繁體中文 3D 演示文稿，主題是《你的產品或簡報主題》，
核心資料是：……（貼上真實資料或檔案路徑）。
每頁使用一個實物隱喻與獨立畫風，複雜主體採用 Blender 建模 + Cycles 光照烘焙 + Meshopt 壓縮，
執行 build.mjs、shoot.mjs 與 record.mjs 複查無穿模、無劇透後交付 deck.html。
```

### 本機指令工作流

```powershell
# 1. 從內建範本建立新演示
Copy-Item assets\template.html deck.src.html
node scripts/build.mjs deck.src.html      # 校驗風格鎖與時間軸，輸出離線 deck.html
node scripts/shoot.mjs deck.html          # 截圖與版面稽核，輸出 shots/contact.jpg
node scripts/record.mjs deck.html         # 錄製帶音軌 preview.mp4 與關鍵幀
node scripts/selftest.mjs                 # 執行 16 項風格鎖與時間軸回歸自檢

# 2. 重現 8 頁 6 畫風範例
node examples/goodcase-8slides/scripts/pack_full_deck.mjs
node examples/goodcase-8slides/scripts/verify_full_deck.mjs
```

### 本 fork 的 Windows 開發與驗證

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools\dev_check.ps1
```

詳細環境需求與 CI 對照見 [`docs/fork/DEVELOPMENT.md`](docs/fork/DEVELOPMENT.md)。

---

## Repo 目錄

```text
carl-3d-ppt/
├── SKILL.md                          # 技能主說明（流程、參數與踩坑紀錄）
├── references/style-lock.md          # CS-1 排印骨架鎖與多畫風規範
├── assets/                           # template.html、Three.js r187、GLTFLoader、MeshoptDecoder、離線字型
├── scripts/                          # build.mjs、shoot.mjs、record.mjs、selftest.mjs
├── docs/                             # 上游 GitHub Pages 展示站（趙州橋、紅椅、GoodCase v2、影片廳、v1）
│   └── fork/                         # 本 fork 維護文件與 GPT-6.3 Astra 實戰手冊（含 GPT-6.3-ASTRA-PLAYBOOK.md）
├── examples/goodcase-8slides/        # 8 頁 6 畫風完整原始碼、Blender 腳本、烘焙 GLB 與驗收腳本
├── tools/                            # 上游追蹤、依賴新鮮度、分岔檢查、skill 驗證、連結檢查與 Windows gate
└── tests/                            # 維護工具與 Windows 腳本合約測試
```

## 致謝與授權

- 原作與上游：[`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)（LearnPrompt / Carl，MIT License）。
- 技巧整理與參考文章（詳見 [`docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md`](docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md)）：
  - 卡尔的AI沃茨，〈烧掉6亿token，我决定开源1个专为GPT 6.3 Astra而生的3D PPT Skill〉（2026-12-14）：https://www.woshipm.com/ai/6510234.html
  - 数字生命卡兹克，〈我为什么如此喜欢 GPT-6.3 Astra：视频推理、3D 创作与一个新问题〉（2026-12-15）：https://www.woshipm.com/ai/6510450.html
- 敘事語法參考 Nikita（`@fluxxrider`）的 *The Last Boring Slide*：https://x.com/fluxxrider/status/2125622238481371372
- 風格鎖校驗思路參考 `guizang-ppt-skill`；16:9 舞台與無 `display:none` 切頁參考 `frontend-slides`。
- 第三方元件授權：Three.js（MIT，[`assets/three.LICENSE`](assets/three.LICENSE)）、meshoptimizer（MIT，[`assets/meshoptimizer.LICENSE`](assets/meshoptimizer.LICENSE)）、Unbounded / Geist / Geist Mono（SIL OFL 1.1，[`assets/fonts/OFL.txt`](assets/fonts/OFL.txt)）。

## License

[MIT](LICENSE)
