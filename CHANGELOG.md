# Changelog

All notable changes to Parallax will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [4.0.0] - 2026-12-17

First public open-source release (following private iterations v1–v3).

### Added
- **Core skill (`skills/parallax/SKILL.md`):** Concise 10-stage workflow covering experience framing, plain-language vocabulary discovery, practitioner field research, map revision, creative trials, experimentation, blueprint organization, incremental execution, verification by medium, and delivery—with explicit Small/Medium/Full scaling and stop points (`map only`, `research only`, `plan only`, `build`).
- **Six progressive-disclosure reference guides (`skills/parallax/references/`):**
  - `discovery.md` — symptom-to-terminology expansion, scope classification, and 12-area coverage prompts
  - `field-research.md` — practitioner query shapes, source-type rules, disagreement resolution, and evidence entries
  - `creative-trials.md` — alternative generation axes and fair cross-medium comparison criteria
  - `work-record.md` — unified work-record template, coverage table, and JSON schema
  - `temporary-skills.md` — scratch storage verification, focused working notes, handoff resumption, and safe cleanup
  - `verification.md` — checklists for engineering, analysis, rendered/interactive work, and writing/media
- **Optional coverage DAG checker (`skills/parallax/scripts/check_coverage.py`):** Zero-dependency Python 3.9+ script supporting `--plan`, delivery validation, `--changed` cascading recheck detection, duplicate-key detection, and cycle detection.
- **Agent Skills packaging:** Standard `skills/parallax/` layout compatible with `npx skills add Mouad899/parallax`, Codex (`agents/openai.yaml` with `allow_implicit_invocation: false`), Claude Code, Antigravity, and Cursor.
- **Repository polish:** MIT License, cross-agent `INSTALL.md`, contributor guide, unit tests, and GitHub Actions CI across Python 3.10, 3.12, and 3.13.
