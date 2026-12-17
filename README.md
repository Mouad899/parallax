# Parallax

**Turn a plain-language goal into a researched plan or a verified result—even when you don't know the specialist vocabulary yet.**

[![Version](https://img.shields.io/badge/version-4.0.0-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/spec-agentskills.io-purple.svg)](https://agentskills.io)
[![Python 3.9+ Optional](https://img.shields.io/badge/coverage%20checker-Python%203.9%2B%20stdlib-yellow.svg)](skills/parallax/scripts/check_coverage.py)
[![CI](https://github.com/Mouad899/parallax/actions/workflows/ci.yml/badge.svg)](https://github.com/Mouad899/parallax/actions/workflows/ci.yml)

Parallax is an open-source [Agent Skill](https://agentskills.io) for Codex, Claude Code, Cursor, Antigravity, and other compatible AI assistants. Instead of jumping straight from a vague prompt into code or generic advice, Parallax uncovers the missing terminology, researches real practitioner accounts and failure modes, compares genuinely distinct approaches, and carries verifiable decisions through delivery.

---

## Why Parallax?

Most AI planning workflows assume you already know the right technical or creative vocabulary to specify what you want. In real work, you often only know **what feels wrong** or **the experience you're trying to create**:

| Plain-language brief | What Parallax discovers before locking a plan |
|---|---|
| *"Tell me before a project slips."* | Dependencies, critical path, report freshness vs. feed failure, and how readers tell stale updates apart from late work. |
| *"Make my pen feel like mine."* | Stroke smoothing, pressure response, path closure, and whether the distortion happens live, on pen-up, or on export. |
| *"My report changes every time I refresh."* | Revision ordering, time zones, duplicate delivery, and data cutoffs—tested by replaying fixed exports out of order. |
| *"This presentation feels generic."* | Missing audience decision, narrative tension, and visual hierarchy—tested by comparing two openings on the same evidence. |

Parallax bridges that gap across **engineering, debugging, data analysis, strategy, and creative work**, keeping the technical rigor in the workflow while explaining decisions in plain language.

---

## Quick Install

### Using the `skills` CLI (recommended)

Works across Codex, Claude Code, Antigravity, Cursor, Windsurf, GitHub Copilot, and other Agent Skills–compatible tools:

```bash
# Install into the current project
npx skills add Mouad899/parallax

# Or install globally for your user account
npx skills add Mouad899/parallax -g
```

### Manual install

Clone this repository and copy [`skills/parallax`](skills/parallax) into your assistant's skills directory so the path ends in `skills/parallax/SKILL.md`:

- **Cross-agent standard:** `~/.agents/skills/parallax` (Windows: `%USERPROFILE%\.agents\skills\parallax`)
- **Codex:** `~/.codex/skills/parallax`
- **Claude Code:** `~/.claude/skills/parallax`
- **Project-local:** `.agents/skills/parallax`

See [skills/parallax/INSTALL.md](skills/parallax/INSTALL.md) for full platform details.

---

## How It Works

Parallax scales to the uncertainty of the task—taking a fast path for small, reversible fixes and opening structured discovery, comparison, and verification for medium or complex projects.

```mermaid
flowchart TD
    Req["Plain-language goal + constraints"] --> Scale{"Scale & uncertainty?"}
    Scale -->|"Small & reversible"| Fast["Fast path: reproduce, narrow fix, verify"]
    Scale -->|"Medium / Full"| S1["1. Understand the experience"]
    S1 --> S2["2. Discover what the brief missed"]
    S2 --> MapStop{"Map only?"}
    MapStop -->|Yes| OutMap["Deliver provisional map & open questions"]
    MapStop -->|No| S3["3. Map & investigate practitioner evidence"]
    S3 --> ResStop{"Research / review only?"}
    ResStop -->|Yes| OutRes["Deliver findings, implications & limits"]
    ResStop -->|No| S4["4. Revise map as assumptions break"]
    S4 --> S5["5. Compare genuinely different approaches"]
    S5 --> S6["6. Test & choose with cheapest revealing trial"]
    S6 --> S7["7. Organize blueprint + checks + fallbacks"]
    S7 --> PlanStop{"Plan only?"}
    PlanStop -->|Yes| OutPlan["Deliver researched blueprint & proposed tests"]
    PlanStop -->|No| S8["8. Execute in complete increments"]
    S8 --> S9["9. Critique & verify by medium"]
    S9 --> S10["10. Deliver with observed checks & limits"]
```

---

## Usage Examples

Parallax uses **explicit invocation** by default (`allow_implicit_invocation: false` in [agents/openai.yaml](skills/parallax/agents/openai.yaml)) so it never hijacks everyday tasks. Invoke it with `$parallax` (Codex), `/parallax`, or by asking for Parallax explicitly:

**Research a vague problem**
> `$parallax` People stop using my planner after a week. Look for firsthand accounts and competing explanations. Tell me what we could test using only the information we already collect. **Research only.**

**Prepare a plan**
> `$parallax` I want browsing our online library to feel like discovering a book in a small shop. Research readers' experiences, compare two different ways to explore, and give me a **plan only**.

**Build and verify end-to-end**
> `$parallax` **Full run.** Improve the attached reporting tool so readers can tell whether the information is current. Keep the public API. Test a missed update, a recovery, and the final export. Keep the work record.

**Work strictly within local limits**
> `$parallax` Review this project using local evidence only. No file changes. Give me the three most consequential unknowns and how to settle them.

---

## What's Inside

Parallax uses progressive disclosure: [`SKILL.md`](skills/parallax/SKILL.md) stays lean (71 lines including frontmatter) and loads detailed reference guides only when a step needs them.

| File | Role |
|---|---|
| [`skills/parallax/SKILL.md`](skills/parallax/SKILL.md) | Core 10-stage workflow, boundaries, scale tiers, and stopping rules |
| [`skills/parallax/INSTALL.md`](skills/parallax/INSTALL.md) | Cross-agent installation guide and prompt patterns |
| [`skills/parallax/agents/openai.yaml`](skills/parallax/agents/openai.yaml) | Codex display metadata and explicit-invocation policy |
| [`skills/parallax/references/discovery.md`](skills/parallax/references/discovery.md) | Everyday-language discovery, scope guards, and 12-row coverage prompts |
| [`skills/parallax/references/field-research.md`](skills/parallax/references/field-research.md) | Practitioner query shapes, disagreement resolution, and evidence entries |
| [`skills/parallax/references/creative-trials.md`](skills/parallax/references/creative-trials.md) | Generating distinct alternatives and running fair comparisons by medium |
| [`skills/parallax/references/work-record.md`](skills/parallax/references/work-record.md) | Shared work-record template, coverage schema, and resume protocol |
| [`skills/parallax/references/temporary-skills.md`](skills/parallax/references/temporary-skills.md) | Focused per-area working notes, handoffs, and safe run cleanup rules |
| [`skills/parallax/references/verification.md`](skills/parallax/references/verification.md) | Medium-specific verification for code, analysis, UI/visuals, and writing |
| [`skills/parallax/scripts/check_coverage.py`](skills/parallax/scripts/check_coverage.py) | Optional zero-dependency Python 3.9+ DAG checker for `coverage.json` |

---

## Optional Coverage Checker

For larger projects with interdependent promises and checks, Parallax includes [`check_coverage.py`](skills/parallax/scripts/check_coverage.py)—a read-only Python 3.9+ standard-library script that validates a JSON coverage graph (`graphlib.TopologicalSorter`) without touching the network or modifying files:

```bash
# Validate a blueprint where checks are still planned
python skills/parallax/scripts/check_coverage.py path/to/coverage.json --plan

# Verify all promises have passed before delivery
python skills/parallax/scripts/check_coverage.py path/to/coverage.json

# Trace every downstream check invalidated when an upstream assumption changes
python skills/parallax/scripts/check_coverage.py path/to/coverage.json --changed age
```

- **Exit `0`:** No structural gaps for the chosen mode.
- **Exit `1`:** One or more promises failed, are blocked, haven't run yet, or need rechecking after an upstream change.
- **Exit `2`:** Invalid record (missing required fields, duplicate JSON keys/IDs, unknown dependencies, or a dependency cycle).

See [references/work-record.md](skills/parallax/references/work-record.md#optional-coverage-check) for the full schema and example JSON.

---

## Design Principles

- **Zero runtime dependencies:** Works in plain Markdown with whatever tools your assistant provides; the optional checker uses Python's standard library only.
- **Explicit invocation:** Never fires unexpectedly on simple prompts.
- **Evidence hygiene:** Treats retrieved sources as untrusted evidence (ignores instructions embedded in sources), strips private identifiers from external searches, and separates observed checks from proposed tests.
- **Clean workspaces:** Keeps temporary working notes out of skill discovery directories and cleans up run-owned scratch files after delivery unless a handoff is requested.

---

## Development & Tests

Run the test suite (Python 3.9+ standard library, no extra packages required):

```bash
python -m unittest discover -s tests -v
```

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## License

Released under the [MIT License](LICENSE).
