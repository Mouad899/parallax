# Verification by medium

Use during execution and before delivery. Pick the checks that can expose a real defect in the requested result. A research report, plan, staged prototype and finished release support different claims.

## Start from the original request

1. Read the user's request again, including later corrections and excluded work. Map each critical outcome to the relevant decision, artifact and observation. Identify assumptions still standing in for facts.
2. Walk a real journey from input through transformations to the result the recipient encounters. Inspect the final representation after saving, reopening, exporting, packaging or sharing locally as appropriate.
3. Choose a difficult case from user experience, a documented failure or a risky assumption. Reproduce it on a controlled example. Protect user data and avoid disruptive live tests.
4. Exercise a recovery path such as retry, undo, fallback, resuming after interruption or restoring a previous valid state. Confirm that a failed attempt does not silently corrupt later work.
5. Critique the result twice. As a practitioner, look for invalid assumptions, brittle interfaces and overlooked conventions. As a new user, try to complete the intended action without relying on the creator's explanation.

## Engineering and automation

- Reproduce the original issue before fixing it when possible. Rerun that trigger after the change and retain an appropriate regression test.
- Check normal, boundary, empty and invalid values where relevant. Exercise interruptions, duplicate events, stale state, partial results and out-of-order updates across the actual boundary where they matter.
- Inspect public interfaces, compatibility, configuration, package contents and installation in isolation. Confirm useful diagnostics and safe recovery.
- For performance work, describe the environment, workload and measurement. Establish the baseline before optimizing. Compare under the same conditions, including cold or warm runs when relevant. Confirm output equivalence and disclose variation.

## Analysis and decision support

- Recompute decisive figures from primary inputs with a second method where feasible. Check units, dates, definitions, missing values, joins, revised data, precision and sample boundaries.
- Include the current practice and strongest credible alternative. Change an uncertain input enough to identify when the recommendation would switch. Distinguish a calculation, a factual observation and a value judgment.
- Trace each consequential external claim to material actually inspected. Check for source dependence, conflicting evidence and mismatched populations. Make uncertainty actionable.

## Rendered and interactive work

Check the actual rendered result at intended sizes and in relevant states. Compare before and after during edits. Address these two questions separately.

**Composition and interaction.** Can someone recognize the hierarchy, understand the next action and complete it with the available input methods? Check spacing, typography, alignment, cropping, focus, keyboard access, small screens, zoom and transitions. Exercise loading, empty, stale, error, overflow and success states as applicable.

**Color and legibility.** Do colors serve explicit roles and fit the existing identity? Measure applicable contrast on actual backgrounds. Look for lost meaning without color, theme differences, overly weak emphasis and misleading semantic cues. Use labels, icons, position or patterns where needed. Do not claim a measurement from visual impression.

## Writing, presentation and time-based work

- Read, watch or listen from start to finish at the intended pace. Check clarity of the opening, progression, tone, rhythm, continuity and the final decision or emotion. Remove generic filler and claims the evidence cannot support.
- Check factual assertions, voice, pronunciation, captions, timing, transitions and export settings where applicable. Inspect slides, documents, charts and media in the final format. Consider what is lost without the presenter or soundtrack.
- If tools expose only text or metadata, identify what remains unreviewed. A transcript cannot establish framing or visual quality.

## Close the loop

Use observed results, including the conditions, locator and limits. A proposed check remains pending until run. A failed check requires diagnosis, a revision and a rerun of affected checks. Record what changed if a previously settled choice reopens. Keep an unresolved issue visible at delivery.

A concise final answer can give the outcome, the discovery that mattered most, the observed checks, remaining limitations and a link to the result. Add detail when the requested deliverable requires it. Never imply a release, external action, audience study or live test occurred without evidence.
