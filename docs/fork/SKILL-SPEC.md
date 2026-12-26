# SKILL 規格摘要（SKILL-SPEC.md）

本檔記錄上游產品 `carl-3d-ppt` Skill 的對外相容契約，供本 fork 的 [`tools/validate_skills.py`](../../tools/validate_skills.py) 與後續同步審查參照。

## 位置與 Frontmatter 契約

與多數多技能 repo 不同，`carl-3d-ppt` 將產品技能檔置於 repo **根目錄**：

- 檔案路徑：`SKILL.md`
- `name`：`carl-3d-ppt`（小寫英數與連字號，1–64 字元，不得放頂層 `version:`）
- `description`：非空字串，1–1024 字元，含觸發說明

## 必要伴隨資產與腳本

| 路徑 | 角色 |
| --- | --- |
| `references/style-lock.md` | CS-1 排印骨架鎖與多畫風規則 |
| `assets/template.html` | 預設離線 3D 簡報範本 |
| `assets/three.min.js` | Three.js r187（MIT，`assets/three.LICENSE`） |
| `assets/GLTFLoader.js` | GLB 模型載入器 |
| `assets/meshopt_decoder.js` | Meshopt 解碼器（MIT，`assets/meshoptimizer.LICENSE`） |
| `scripts/build.mjs` | CS-1 風格鎖與時間軸校驗、離線內聯建置器 |
| `scripts/selftest.mjs` | 16 項風格鎖／時間軸回歸測試 |
| `scripts/shoot.mjs` | GPU 靜幀截圖與版面稽核 |
| `scripts/record.mjs` | 逐幀錄影與音軌合成 |

## 安裝契約

上游支援一行安裝：

```bash
npx skills add LearnPrompt/carl-3d-ppt
```

本 fork 不更動根目錄結構與 `SKILL.md` frontmatter `name`，以維持相同的安裝相容性。
