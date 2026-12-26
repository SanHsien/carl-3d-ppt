# NOTICE

carl-3d-ppt (SanHsien maintenance fork)
Copyright 2026 SanHsien

This project is a Windows-first maintenance fork derived from [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt), originally licensed under the MIT License.

## Original Work

- Project: `carl-3d-ppt`
- Author: LearnPrompt (Carl)
- License: MIT
- Upstream: https://github.com/LearnPrompt/carl-3d-ppt

The original MIT license text is preserved verbatim in [`LICENSE`](LICENSE). Maintenance additions and modifications in this fork are released under the same MIT License unless a third-party notice specifies otherwise.

## Bundled Third-Party Components

| Component | License | License File |
| --- | --- | --- |
| Three.js (r187) and helper modules (`three.min.js`, `GLTFLoader.js`, `BufferGeometryUtils.js`, `SkeletonUtils.js`) | MIT | [`assets/three.LICENSE`](assets/three.LICENSE) |
| meshoptimizer decoder (`meshopt_decoder.js`) | MIT | [`assets/meshoptimizer.LICENSE`](assets/meshoptimizer.LICENSE) |
| Unbounded, Geist, and Geist Mono fonts (`assets/fonts/*.woff2`) | SIL Open Font License 1.1 | [`assets/fonts/OFL.txt`](assets/fonts/OFL.txt) |

## Reference Articles & Knowledge Credits

The distilled playbook in [`docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md`](docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md) summarizes techniques, benchmark evolutions, and prompt patterns from the following published articles. All copyrights remain with their respective authors:

- **卡尔的AI沃茨** — 《烧掉6亿token，我决定开源1个专为GPT 6.3 Astra而生的3D PPT Skill》（2026-12-14，人人都是产品经理）：https://www.woshipm.com/ai/6510234.html
- **数字生命卡兹克** — 《我为什么如此喜欢 GPT-6.3 Astra：视频推理、3D 创作与一个新问题》（2026-12-15，人人都是产品经理）：https://www.woshipm.com/ai/6510450.html

## Attribution & Non-Endorsement

- Narrative grammar inspiration noted by upstream: Nikita (`@fluxxrider`), *The Last Boring Slide*.
- Style-lock validation concept noted by upstream: `guizang-ppt-skill`.
- Fixed 16:9 scaled stage concept noted by upstream: `frontend-slides`.

This maintenance fork is not affiliated with, endorsed by, or sponsored by LearnPrompt, Carl, OpenAI, Anthropic, or any third-party vendor mentioned in the documentation.
