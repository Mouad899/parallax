# Installing Parallax (4.0.0)

Use Parallax when you can describe the outcome you want in plain language but need help discovering the missing vocabulary, practitioner failure modes, and tradeoffs—whether for research, planning, creative work, or full implementation and verification.

## Quick install (`skills` CLI)

Install into Codex, Claude Code, Antigravity, Cursor, Windsurf, Copilot, or any Agent Skills–compatible assistant:

```bash
# Install into the current project
npx skills add Mouad899/parallax

# Or install globally for your user account
npx skills add Mouad899/parallax -g
```

## Manual install

1. Clone or download this repository and locate the `skills/parallax` folder containing [SKILL.md](SKILL.md).
2. Copy the `parallax` folder into your personal skills directory:
   - **Cross-agent standard:** `~/.agents/skills/parallax` (Windows: `%USERPROFILE%\.agents\skills\parallax`)
   - **Codex:** `~/.codex/skills/parallax` (or `~/.agents/skills/parallax`)
   - **Claude Code:** `~/.claude/skills/parallax`
   - **Project-only install:** `.agents/skills/parallax` at the root of a single repository
3. Confirm that the final path ends in `skills/parallax/SKILL.md` with `agents/`, `references/`, and `scripts/` beside it. Use one location to avoid duplicate skill entries.
4. Start a fresh session if your assistant has not refreshed its skill list.

Parallax is self-contained and uses explicit invocation by default (configured in [agents/openai.yaml](agents/openai.yaml) for Codex) so it never hijacks routine prompts.

## How to invoke

Trigger Parallax explicitly—for example `$parallax` in Codex, `/parallax` where supported, or by naming Parallax in your prompt—then describe a real situation in everyday language. Add hard constraints, examples, preferences, and the stopping point you want.

**Research a vague problem**

> $parallax People stop using my planner after a week. Look for firsthand accounts and competing explanations. Tell me what we could test using only the information we already collect. Research only.

**Prepare a plan**

> $parallax I want browsing our online library to feel like discovering a book in a small shop. Research readers' experiences, compare two different ways to explore, and give me a plan only.

**Build and check**

> $parallax Full run. Improve the attached reporting tool so readers can tell whether the information is current. Keep the public API. Test a missed update, a recovery and the final export. Keep the work record.

**Work within limits**

> $parallax Review this project using local evidence only. No file changes. Give me the three most consequential unknowns and how to settle them.

## Options and requirements

- Specify **map only** for initial questions and areas, **research only** for findings and limits, **plan only** for a researched blueprint, or **build** (default for creation/fix requests) to carry through implementation and verification.
- Ask to keep the working notes when you want a handoff. Otherwise temporary notes are cleaned up after successful completion.
- No separate account, package installation, or API key is required by the skill. Research and execution use whatever tools your host assistant provides.
- The optional [coverage checker](references/work-record.md#optional-coverage-check) (`scripts/check_coverage.py`) requires Python 3.9 or newer using the standard library only. It reads a single local JSON file you choose, reports structural gaps, and never contacts a network service or modifies files.
