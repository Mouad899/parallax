# Contributing to Parallax

Thanks for your interest in improving Parallax!

## Philosophy

Parallax is intentionally lean and high-signal. When proposing changes, keep these principles in mind:

- **Preserve progressive disclosure:** Keep `skills/parallax/SKILL.md` short and scannable; put deep checklists, tables, and templates in `skills/parallax/references/`.
- **Avoid agent-specific lock-in:** Keep core workflow instructions portable across Agent Skills–compatible runtimes (Codex, Claude Code, Cursor, Antigravity, etc.). Runtime-specific metadata belongs in dedicated config files such as `agents/openai.yaml`.
- **Keep zero runtime dependencies:** `skills/parallax/scripts/check_coverage.py` must stay Python 3.9+ standard-library only, read-only, and offline.
- **Ground improvements in real runs:** The most valuable PRs fix concrete failure modes observed in real tasks (over-ceremonialization, missed edge cases, unclear stop conditions, or broken handoffs).

## Running checks locally

No third-party test packages are required. From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

This validates:
1. All CLI behaviors and error cases of `skills/parallax/scripts/check_coverage.py`.
2. The embedded `coverage.json` example in `skills/parallax/references/work-record.md`.
3. `SKILL.md` frontmatter fields, line-count hygiene, and every relative Markdown link and heading anchor across the repository.

## Submitting a Pull Request

1. Fork the repository and create a descriptive branch.
2. Make focused changes and add tests if you modify `check_coverage.py` or skill structure.
3. Run `python -m unittest discover -s tests -v` and confirm all checks pass.
4. Open a pull request describing what problem you observed, what changed, and how you tested it.
