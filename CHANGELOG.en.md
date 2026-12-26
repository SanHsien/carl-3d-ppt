# CHANGELOG (English)

This file tracks maintenance history for the `SanHsien/carl-3d-ppt` fork only. Upstream product releases are tracked in [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt/releases).

## 2026-12-26

- Bootstrapped the Windows-first maintenance fork scaffold at upstream `003db6c` (`v2.5`):
  - Added Traditional Chinese `README.md`, preserved upstream Simplified Chinese original as `README.zh-CN.md`, and updated `README.en.md` with language links and a fork notice.
  - Added `AGENTS.md`, `FORK.md`, `NOTICE.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `ROADMAP.md`, `REVIEW.md`, `CHANGELOG.md`, and `CHANGELOG.en.md`.
  - Isolated fork docs under `docs/fork/` (`DECISIONS.md`, `DEVELOPMENT.md`, `UPSTREAM.md`, `DIVERGENCE.md`, `SKILL-SPEC.md`) to avoid colliding with the upstream GitHub Pages site in `docs/`.
  - Added `tools/` (canonical `check_upstream_updates.py` and `check_dependency_freshness.py`, `validate_skills.py`, `check_divergence.py`, `check_links.py`, `dev_check.ps1`), `tests/`, and `.github/` workflows (Windows-only `ci.yml`, `codeql.yml`, `upstream-check.yml`, `dependency-freshness.yml`, `dependabot.yml`).
  - Added `.cursor/rules/no-upstream-pr.mdc`, `.editorconfig`, `.gitattributes`, `.python-version`, `pyproject.toml`, and `requirements-dev.txt`.
- Fixed 3 Windows path portability issues in upstream scripts (registered in `docs/fork/DIVERGENCE.md`):
  - `scripts/selftest.mjs`: replaced `new URL(import.meta.url).pathname` with `fileURLToPath(import.meta.url)`.
  - `scripts/shoot.mjs` and `scripts/record.mjs`: replaced `process.env.HOME` and raw string concatenation passed to `createRequire` with `os.homedir()` and `path.join(..., 'package.json')`, checking both `.claude` and `.agents`.
- Fixed 2 CodeQL high alerts (`js/incomplete-multi-character-sanitization` #1 / #2) in `scripts/build.mjs` by replacing single-pass comment and tag stripping in `lint()` with fixpoint loops (registered in `docs/fork/DIVERGENCE.md`).
- Added `docs/fork/GPT-6.3-ASTRA-PLAYBOOK.md` distilling two GPT-6.3 Astra articles (six-case evolution, three core prompt principles, reusable prompts, video-reasoning loop, and digital capital perspective) and added source credits in `README.md`, `README.en.md`, and `NOTICE.md`.
