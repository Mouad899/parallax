# Temporary skills and handoffs

Use when a project has several bodies of knowledge, a long interruption is likely, or work needs a handoff. A temporary skill is a focused working note consulted by the assistant. It has no automatic invocation or extra permissions.

## Storage and continuity

1. Use an existing approved planning convention if appropriate. Otherwise choose a private, writable scratch location with a unique directory per run. Keep it outside the repository by default. Never use source-control internals or any host's skill discovery directory.
2. Verify that a small marker written inside the new directory can be read in a **separate command** before entrusting it with working notes. Some environments replace temporary storage between commands. Reuse the first line of the work record as the marker if convenient.
3. If the marker disappears, change to a persistent approved location. Use an untracked scratch directory inside the workspace only when appropriate. Avoid changing ignore rules, staging scratch files or including them in deliverables. If persistence or writes are unavailable, use clearly labelled inline notes. For a requested durable handoff choose a suitable persistent deliverable location.
4. Keep exact paths for files and directories created by this run in the [work record](work-record.md). Track temporary and deliverable files separately. Keep secrets, raw confidential material and unnecessary personal details out of notes.

Example layout inside a dedicated run directory.

```text
work-record.md
coverage.json                      (optional)
temp-skills/
  01-source-timing/SKILL.md
  02-report-legibility/SKILL.md
```

## Create focused working notes

Before a substantial investigation, record the question, assumptions, interfaces and checks. After research, distill the method, evidence, pitfalls and conditions that would invalidate the method. For routine checks keep a line in the record. Share decisions by reference. Avoid copying the entire plan into each note.

Example for a project with a freshness requirement. Match the frontmatter name to the actual directory name.

```markdown
---
name: 01-source-timing
description: "Consult when a status depends on the age of source data."
---

# Source timing

Shared decisions and evidence are in ../../work-record.md.

## Scope and question
Which timestamp proves the last successful update?
A recent retry might have failed. Check this assumption against the source contract.

## Interfaces
Needs the source's time zone, update cadence and success indicator.
Hands over the observed update time, its meaning and any missing-data state.

## Evidence and method
Link the decisive evidence from the work record.
Preserve the last successful timestamp across retries.
Do not infer freshness from the time the page opened.
Revisit the method if the upstream contract changes.

## Checks and state
Check an empty response, a failed retry and a successful recovery.
Record the actual result, remaining gap and next action.
```

## During execution

- Consult the relevant note before building its area and after context switches. Check the latest shared decisions before relying on it. Register a new note only when an unexpected discovery merits sustained work.
- Delegate only when the user and host authorize it. Supply one bounded task, the relevant note and shared constraints, explicit file ownership and a required observation. Keep shared decisions and integration with one coordinator. Without delegation apply the same notes sequentially.
- On resuming, read “Resume here”, inspect actual changes, locate the last check and confirm that evidence and assumptions still apply. If the record is missing, reconstruct only what can be verified. Record uncertainty and continue where safe.

## Cleanup

Keep working material when requested and when work is incomplete, interrupted or blocked. Explain where retained material lives and whether it is temporary.

If the user asks to promote a note, create an independent copy. Replace links to the temporary run with reusable definitions, remove private details, align its name with its directory and validate the copy. Confirm its references work without the original run. Registration is a separate authorized action.

After a successful delivery, use the run inventory to review each temporary path. Verify absolute paths stay inside the dedicated run directory and that no path component is a symlink, junction or other redirect. Remove only known run-created files, then empty run-created directories. Never delete a shared root or an unrecognized entry. Preserve deliverables. Leave uncertain paths in place and report them.
