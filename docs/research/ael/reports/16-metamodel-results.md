# E2 results: reusable interpretation descriptor versus a strong ordinary baseline

2026-12-12. [Research child #173](https://github.com/product-definition-as-code/spec/issues/173), [registered protocol 14](14-scientific-protocol.md), registration commit `6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758`. Registered case SHA256: `9a5eba6f10c7536e99e13b177a467720cae221cc189ab03ae5e165d87f42e9eb`.

## Result

The small declarative interpretation descriptor executes the chosen refund predicates and generates consistent queries/documentation. **Ordinary configuration plus a centralized plan of named functions does the same.** Both pass twelve registered selected-policy cases, produce the same declared LC result and existing structural diagnostics, and intentionally compute the same **wrong** counterfactual when instructed to use payment instead of delivery as the clock origin.

A 30-to-14-day parameter change requires one authored edit site in either representation and no runtime-code edit. The descriptor adds operator names, a registry, an `all` composition node and recursive visitor machinery. This example therefore **does not demonstrate simplification, reduced semantic duplication, improved authoring or a need for a new canonical metamodel**. It demonstrates an optional representation, plus the continued need to review interpretation/source adequacy. No language, framework, production API, normative mechanism or release is selected.

## Existing baseline, inspected before implementation

ProductShape already centralizes substantial model knowledge. Source pin `73206cd3f530ead361e73221e17f50f5126f1cce`; experiments execute published core `0.28.0` and retain the prior package/source provenance qualification.

| Current mechanism | Actual responsibility | Why it matters for this comparison |
| --- | --- | --- |
| `SchemaRegistry` | Loads versioned JSON Schemas, compiles Ajv validators and retains schema sources | Schema-driven validation already exists; it is not a descriptor invention |
| `describeKind` / `describeAllKinds` | Resolves refs, nested fields, arrays, one-of alternatives and body-section metadata | CLI schema help and Markdown authoring documentation are already generated from the same structural descriptors |
| `relationshipSpecs` / `allowedTargets` | Declares source/field/target/polarity; extraction constructs canonical edges and derived traversal | A reusable relationship vocabulary already drives graph mechanics; current v1alpha2 LC target metadata is available |
| `validateLifecycles` through `validateBaseline` | Checks local identity, initial state, endpoints, terminal-source prohibition, reachability and declared SB coverage | Both experiment arms delegate to it. No second LC validator or weakened shape-only comparison was written |
| Canonical parsed artifact payload and citation verifier | Retains actual BR/CON/SB statements, typed LC fields and per-content freshness | Lack of an arbitrary event evaluator is **not absence of product knowledge** |

Source references: `src/packages/core/src/{schema-registry,frontmatter-reference,relationships,lifecycle,model}.ts`. The execution records actual current schema-kind descriptions and reference-target metadata in `baseline0` of [semantic results](../experiments/scientific/e2-metamodel/results/semantic-results.json). The generated [existing lifecycle authoring reference](../experiments/scientific/e2-metamodel/results/existing-core-lifecycle-reference.md) comes from published core APIs.

Baseline 0 answers structural/model questions and exposes authored knowledge. Event-level refund eligibility is outside its current contract; it is reported **unsupported**, not scored as a failed policy implementation or missing intent. Baselines 1 and 2 add an explicitly external executable interpretation for the comparison.

## Equal inputs and controlled implementations

Inputs are the actual public Shop example, legacy `v1alpha1` (**39 artifacts / 105 authored edges**), and the tiny draft `v1alpha2` LC-A fixture (**7 / 9**). Source/graph equality and existing structural validation are checked. The relevant Shop records are:

- `BR-REFUND-001`: refunds within 30 days **of delivery**, with the March 1–March 31 example.
- `CON-ORDER-OWNERSHIP`: only the customer who placed the order may request its refund.
- `SB-REFUND-001` / `SB-REFUND-002`: March 31 acceptance and April 1 rejection.

These facts do not fully specify timezone, timestamp precision, a universal calendar arithmetic library or every ordering/error case. For this experiment only, protocol 14 selects UTC Gregorian calendar dates, inclusive difference 0..30, a **separate instant ordering check** and exact requester/owner identity equality. Missing owner/policy stays unknown; malformed values are invalid; known policy violations are ineligible. This interpretation is not owner acceptance or a new normative meaning of those artifacts.

| Arm | Authored representation | Validation, query and documentation mechanics |
| --- | --- | --- |
| Ordinary baseline | [`ordinary-config.json`](../experiments/scientific/e2-metamodel/ordinary-config.json) | [`ordinary.mjs`](../experiments/scientific/e2-metamodel/ordinary.mjs) builds one plan of named functions, reused across all outputs. Predicate composition is not copied into four independent generators |
| Descriptor | [`descriptor.json`](../experiments/scientific/e2-metamodel/descriptor.json) | [`descriptor.mjs`](../experiments/scientific/e2-metamodel/descriptor.mjs) validates/visits a tiny `all` tree and dispatches registered handlers |
| Shared mechanisms | [`primitives.mjs`](../experiments/scientific/e2-metamodel/primitives.mjs) | The same calendar, ownership, combination, documentation and query primitives; existing parsed LC semantics/core validation |

The ordinary arm is intentionally strong: it can derive query/docs from the same config and function plan, and therefore does not need a declarative tree to avoid repeated parameters or repeated composition lists. Shared primitives reduce accidental divergence, but mean equivalence is expected **by construction**. Registered expected cases assess the selected interpretation; agreement between the arms is not an independent correctness proof.

Timestamp handling requires an explicit offset, rejects impossible calendar dates instead of native Date rollover, normalizes offsets before selecting UTC dates, and compares fractional instants without millisecond truncation. Every timestamp spelling with seconds `60` is explicitly unsupported, including impossible placements; the helper does not classify plausible versus impossible leap seconds. The implementation is a bounded selected-domain helper, not a complete RFC3339 implementation or general date/time policy.

## Executed registered cases

[Runner](../experiments/scientific/e2-metamodel/run.mjs), [semantic results](../experiments/scientific/e2-metamodel/results/semantic-results.json), [execution receipt and code hashes](../experiments/scientific/e2-metamodel/results/execution-receipt.json).

| Registered condition | Observed result in both arms | Evidence boundary |
| --- | --- | --- |
| Owner inside window; at delivery instant | Eligible | Chosen interpretation only |
| Non-owner | Ineligible, ownership reason | Local identity comparison, not authenticated identity |
| Before delivery, including an earlier instant on the same UTC date | Ineligible | The separate instant check matters; calendar delta alone is insufficient |
| March 31 late-night request, calendar delta 30 | Eligible | An elapsed 720-hour comparator would be wrong for this selected policy |
| April 1, delta 31 | Ineligible | Registered boundary expectation |
| Offset-normalized pair with UTC delta 29 but written local dates differing by 31 | Eligible | Host timezone does not select policy |
| Missing owner / missing policy | Unknown | Not promoted to eligible or to a claim that source knowledge is absent |
| February 30 / missing timezone offset | Invalid | No date rollover or implicit host offset |
| Payment-clock override with fresh refund citation | Counterfactual ineligible, while selected delivery reference remains eligible | **Not counted as semantic conformance.** Equal wrong answers show neither correspondence nor intent fidelity |

There are thirteen registered refund cases: **twelve selected-reference matches and one intentionally wrong-clock counterfactual**. These are engineering cases, not independent samples or statistical evidence.

The three registered LC cases reuse the existing core:

1. Query `LC-A`, `OPEN`, `FINISH`: returns `DONE`, actor `ACT-A`, rule `BR-A` and realizing use case `UC-A`; runtime permission is explicitly not established.
2. A copied fixture that uses terminal `DONE` as transition source yields existing `PRODUCT013`.
3. A copied fixture with unknown target `ABSENT` yields existing `PRODUCT011`.

The diagnostics are evidence from the shared existing validator, not independent discoveries by two new validators. [Ordinary lifecycle documentation](../experiments/scientific/e2-metamodel/results/ordinary-lifecycle.md) and [descriptor lifecycle documentation](../experiments/scientific/e2-metamodel/results/descriptor-lifecycle.md) are identical, rendering the authored fields and existing generated schema reference. Placeholder LC prose and tiny size do not establish realistic domain coverage.

## Supplemental negatives and maintenance mechanics

These four cases were added after registration and are labelled as such in the output:

- Unit `hour` is unsupported; neither arm silently treats it as calendar days.
- Unknown policy/operator semantics are unsupported; no arbitrary prose/expression execution is attempted.
- A copied rule changed from 30 to 14 days while retaining its original citation reports **stale**. This detects content change; it does not decide which interpretation is true, reconcile the unchanged examples, rewrite the parameter or accept a product change.
- A fresh, well-formed binding to actual `BR-PAYMENT` remains mechanically valid while occupying the stated refund-clock role. Both evaluators still run their selected refund logic. Citation freshness/reference integrity cannot detect the known purpose mismatch; semantic source correspondence stays **unassessed**.

The parameter maintenance exercise changes the external upper bound from 30 to 14 in memory:

| Measure | Ordinary config | Descriptor |
| --- | --- | --- |
| Authored parameter edit location | `/window/value` | `/operands/1/value` |
| Required authored edit sites | 1 | 1 |
| Runtime source edits | 0 | 0 |
| Query/docs reflect 14 | Yes | Yes |
| March 20 event changes selected verdict | Ineligible | Ineligible |

This is a mechanical counterfactual edit, **not an approved change to the canonical 30-day rule**. It measures neither review adequacy nor real-team maintenance effort. The generated files are outputs, not extra authored change sites. There is no demonstrated edit-fan-out advantage.

Both representations retain the same layers: canonical prose, a human-selected external interpretation, shared executable primitive implementations and human-written descriptions. Neither eliminates the meaning duplicated across prose and implementation or proves that those layers agree. The descriptor centralizes configurable operator composition; the ordinary baseline centralizes named-function composition. The additional descriptor concepts—operator names/registry, `all` tree and visitor—have not earned a necessity claim on this small problem. No line-count, file-count, output-count or agent preference metric is used as productivity evidence.

## Repetition, initial failure and reproducibility

Two runs in separate output directories produced identical semantic results, hash `0b049d6f91e153d5df375aec707aecc7eb0e5c89f125ad874ecd48bab1dbc92f`, and identical generated queries/docs. Timing, command paths, temporary roots and date are kept outside the deterministic semantic output. Exact commands and code hashes are in the execution receipt; [README](../experiments/scientific/e2-metamodel/README.md) provides the reproduction command and import-safe evaluation interfaces.

The first run failed in the stale-citation assertion because the runner read `result.id` instead of the published API's `result.citation.id`. [Failure record and pre-fix source](../experiments/scientific/e2-metamodel/failures/) are retained. The API access was corrected; registered expectations and semantic primitives were not changed to hide a behavioral failure.

A role-separated reviewer independently replayed the frozen code and reproduced the semantic hash above ([replay receipt](../experiments/scientific/review/replay-e2/execution-receipt.json), [results](../experiments/scientific/review/replay-e2/semantic-results.json)). [Ten supplemental reviewer probes](../experiments/scientific/review/adversarial-e2-results.json) retained arm parity throughout and matched nine expectations. The disagreement is preserved: deliberately impossible `2026-03-01T10:00:60Z` returns `unsupported-leap-second`, where the reviewer expected `invalid`. This is a conservative classification limit, with no eligible result, rather than evidence of complete timestamp validation. Valid leap day, invalid non-leap day/offset, equal instants, empty identities, missing/inherited/prohibited field paths and the selected UTC interpretation of `-00:00` were also inspected. These are supplemental engineering probes, not population coverage or independent proofs of the shared primitives.

Role-separated reviewer cases were committed before implementation, but all agents share visible sources; this is not blinded evaluation or an independent human-expert study. No participants, authoring sessions, real product implementation or team maintenance tasks were observed. Source binding, policy adequacy, implementation evidence and actual human authorization remain separate questions.

## Consequence for the initiative

Prefer the existing metadata plus ordinary centralized configuration/functions for this bounded interpretation; no demonstrated simplification justifies promoting the descriptor into ProductShape or PDaC. Keep the executable descriptor as inspectable research and preserve its negative controls.

The broader question remains open: repeated cross-domain interpretation composition, external tool interoperability or an observed coherence failure might justify a reusable descriptor later. Evidence must compare against an equally capable ordinary abstraction and show a concrete maintenance/authoring benefit while preserving source adequacy and unsupported semantics. This experiment supplies a reusable counterexample to “one descriptor generates several outputs, therefore a new metamodel is needed”; it does not prove that reusable semantic descriptions are never useful.
