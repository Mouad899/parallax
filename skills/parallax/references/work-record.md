# Work record

Use one record for substantial projects. Follow [temporary storage and cleanup](temporary-skills.md). Adapt an existing planning document or use `work-record.md`. Keep decisions and results concise. For read-only tasks use an inline summary. Small changes can use a single row.

## Template

Copy the relevant sections. Omit empty sections. Store evidence and dependencies once and refer to them by ID.

```markdown
# Project and requested deliverable

## Outcome
- Person, situation, desired experience and observable success
- Deliverable, stop point, constraints and explicit exclusions
- Existing work to preserve, available tools and access limits

## Discovery
| User's words | Possible meanings and specialist terms | What would distinguish them | Requested, necessary, hypothesis or opportunity |
|---|---|---|---|

## Area map
| ID and area | Decision question | Needs | Hands over | Owner or working note | Check | Status |
|---|---|---|---|---|---|---|

## Evidence
| ID | Source and locator | Access, version and date | Direct observation | Interpretation and limits | Decision affected |
|---|---|---|---|---|---|

## Revisions
| Earlier assumption | New observation | Decision changed or retained | Dependent checks to rerun |
|---|---|---|---|

## Alternatives
| Approach and mechanism | Same difficult example | Gain and sacrifice | Observation or proposed trial | What would reverse the choice |
|---|---|---|---|---|

## Blueprint
- Choice and decisive evidence for each area
- Shared contracts, units, delivery formats and identity
- Highest risks, strongest objection and recovery path
- First complete journey, order of work and handoffs
- User decisions still needed, if any

## Coverage
| ID and promise | Evidence | Decision and affected parts | Depends on | Check | Fallback | State | Result and locator |
|---|---|---|---|---|---|---|---|

## Resume here
- Current task and stop condition
- Files changed, open decisions and known gaps
- Active notes, assumptions to recheck and last meaningful test
- Next action and blockers
- Exact run-owned files and directories, kept or removed
```

## Maintaining coverage

Write a promise in terms a recipient could recognize. Include dependencies across disciplines. A good check identifies an action and an observable result. “Looks professional” is too broad. “A reader can identify the outdated source without color at the delivered size” is testable.

Use `planned` for an unrun check, `passed` for observed success, `failed` for an observed failure and `blocked` when access, evidence or a decision is missing. Log the actual result or blocking reason. When a dependency changes, invalidate affected results, keep the prior observation in the revisions section and rerun the downstream checks in order.

In a plan, a proposed check is an appropriate deliverable. A build needs direct inspection or a clearly stated limitation. Even a perfect record cannot reveal an omitted user need by itself. Compare against the original brief again.

## Optional coverage check

For many interdependent checks, use a JSON file instead of the Markdown coverage table. Keep the other notes in the record. This format is optional. The [read-only checker](../scripts/check_coverage.py) uses Python 3.9+ with the standard library, reads one local file and never executes its contents. Without Python, trace dependencies manually.

Example `coverage.json` for a hypothetical project status display. These are proposed checks.

```json
[
  {
    "id": "age",
    "promise": "A missing update cannot look current.",
    "evidence": "Brief and feed contract, proposed example",
    "decision": "Keep the last successful update time separate from the last poll.",
    "check": "Simulate a failed poll and confirm the old success time is preserved.",
    "fallback": "Display unknown freshness when no successful time is available.",
    "state": "planned"
  },
  {
    "id": "report",
    "promise": "Readers recognize stale data in the exported report.",
    "evidence": "Depends on the age calculation and the export requirement.",
    "decision": "Export a visible text status alongside the date.",
    "depends_on": ["age"],
    "check": "Open the export after a missed update and read it in grayscale.",
    "fallback": "Withhold the current-status label if freshness is unknown.",
    "state": "planned"
  }
]
```

Use one unique ID without spaces per item. `depends_on` is optional and lists prerequisite IDs. Keep a meaningful `evidence` reference and `fallback` for every promise. For a passed, failed or blocked check add a nonempty `result` string containing the observation and locator or reason. Omit `result` while planned. Record all other details in the work record.

Run from the skill directory with the real path to the run's record. Adjust the Python launcher to the host.

```text
python scripts/check_coverage.py path/to/coverage.json --plan
python scripts/check_coverage.py path/to/coverage.json
python scripts/check_coverage.py path/to/coverage.json --changed age
```

The first command accepts planned checks. The second requires all listed checks to have passed. The last marks `age` and all downstream items for review in the output without changing files. Repeat `--changed` for multiple IDs. Update the record yourself after inspecting the work.

Exit code 0 means the supplied record has no structural gaps for the chosen mode. Code 1 means items need attention. Code 2 indicates invalid input, such as a missing field, duplicate ID, unknown dependency or cycle. The checker cannot assess evidence quality, find an unlisted promise or certify a product.
