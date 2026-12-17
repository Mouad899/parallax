# Discovery from ordinary language

Use at the start of an ambiguous task and whenever the first explanation fails. The person supplies the experience. The assistant is responsible for finding the vocabulary and determining which details matter.

## Reconstruct a real moment

Ask what someone was trying to do, what they expected, what happened instead and what they did next. Look for an example in the conversation or existing work first. For a new product, imagine the first successful use and the first plausible disappointment. Label imagined events as hypotheses.

When a conversation is useful, ask for a distinction someone can recognize. “Does the line look wrong while you draw, when you lift the pen, or after you reopen the file?” Each answer points to a different experiment. If a choice is reversible, state a reasonable assumption and proceed. Avoid turning missing vocabulary into a questionnaire.

## Expand the search, then narrow it

1. Collect the user's phrases, constraints and current workarounds. Remove private details. Start with symptom phrases, including likely wording in the community's language when useful.
2. Read a concrete case. Extract the names of the event, process, failure, relevant profession and alternate terms. Follow terms into documentation, research or specialist discussions.
3. Look for a different cause of the same symptom and a different symptom of the same cause. Search the point where someone abandons, repairs or reverses a decision.
4. Identify the boundary between disciplines. A scheduling problem may depend on data freshness. A visual inconsistency may come from an export setting. A writing problem may be a missing audience decision.
5. Test whether a discovery transfers. Keep terms that change a question, risk, candidate approach or acceptance check. Retire distracting branches and say why when the choice matters.

| Plain request | Candidate concepts to investigate | Competing explanations | A useful check |
|---|---|---|---|
| “Tell me before a project slips.” | Dependencies, critical path, report freshness, forecasts | Work is late, the plan changed, or the feed stopped | Replay one delayed dependency and one stale update. The display must let the reader tell them apart. |
| “Make my pen feel like mine.” | Stroke smoothing, pressure response, path closure, input latency | The mark changes live, on release, or during export | Replay the same small open letter through each stage. Ask the artist to restore the part they miss. |
| “My report changes every time I refresh.” | Revision order, time zones, duplicate delivery, data cutoffs | New information arrived or the same input produced different results | Replay a fixed export in a different order and compare the contributing rows. |
| “This presentation feels generic.” | Audience decision, narrative tension, visual hierarchy, specificity | The evidence is weak, the order hides the point, or the visual treatment is interchangeable | Try two openings on the same evidence. Check what a reader can explain without the presenter. |

These are examples of possible leads. Do not transplant their features into unrelated projects.

## Guard the scope

| Classification | How to handle it |
|---|---|
| Requested | Preserve it and define an observable sign of success. |
| Necessary | Explain why the stated outcome would fail without it. Include the smallest supporting work within authorization. |
| Hypothesis | Find a discriminating check. Keep uncertainty visible until it is settled. |
| Opportunity | Keep it outside the deliverable unless the user selects it. |
| Excluded | Respect the boundary even when a source recommends expanding it. |

## Coverage prompts

For Full work, walk every applicable row. For Medium work, use the table silently to find gaps. Group by real decisions and dependencies. A single area may cover several rows. Record consequential exclusions and their reasons. Skip empty sections.

| Area | Questions worth answering |
|---|---|
| Audience and purpose | Who acts on this? What do they already know? What does a misreading cost? |
| Domain rules | Which definitions, units, cutoffs, conventions, invariants or artistic constraints change correctness? |
| Existing identity | Which interfaces, examples, brand choices, voice, assets, workflows and expectations must survive? |
| Inputs and ownership | Where do data and materials originate? What is current, reliable, sensitive, permitted or missing? |
| Platform and delivery | Which runtimes, devices, dependencies, environments, packaging and final formats matter? |
| Structure and behavior | How do events, state, time, retries, concurrent changes, undo or narrative beats fit together? |
| Trust and recovery | How do invalid input, lack of access, partial failure, cancellation or missing evidence appear? How can work be restored? |
| Human experience | Can people find, understand, use and correct the result? Include accessibility and exceptional states. |
| Craft | What makes this recognizable and appropriate? Consider composition, typography, palette, language, motion, sound and pace where relevant. |
| Cost and performance | Which loads, latency, memory, file size, deadlines, operating costs or review effort can defeat the design? |
| Evidence and validation | What would disprove the diagnosis or show a different approach works better? What needs a direct inspection? |
| Handoff | Can a recipient run, open, maintain, transfer or resume the result with the supplied material? |

## Domain-specific depth

- **Debugging.** Reproduce the original symptom. Rank plausible causes by likelihood and ease of testing. Choose a probe that would distinguish them. Include a regression case for the winning diagnosis.
- **Data and analysis.** Establish comparability, source dates, data leakage risks, base rates, sample boundaries, denominators and uncertainty. Recompute the decisive number and test a plausible change that would flip the decision.
- **Engineering.** Identify contracts across producers and consumers. Include compatibility, configuration, error semantics, operation, observability and recovery. Profile the real workload if speed is part of acceptance.
- **Creative work.** Establish the emotional or practical effect, existing language of the project and delivery context. Distinguish a taste choice from a measurable problem. Inspect work at its real scale, pace and duration.
- **Strategy.** Include the present process, a credible alternative and a strong case against the preferred option. Identify costs of switching and the earliest evidence that would justify reversing course.

## Revisit the map

For each meaningful change write one short entry.

`Earlier assumption → new observation → decision affected → next check`

If the issue touches several disciplines, name the affected inputs, outputs and people. For example, an upstream delay can change a cache rule, the age shown on a report and the operator's recovery steps. Check all three.
