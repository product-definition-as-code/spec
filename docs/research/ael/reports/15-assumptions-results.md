# E1: assumptions and decisions without new normative artifacts

2026-12-12. [Research child #172](https://github.com/product-definition-as-code/spec/issues/172), [registered protocol](14-scientific-protocol.md), commit `6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758`. Reference case SHA256 `9a5eba6f10c7536e99e13b177a467720cae221cc189ab03ae5e165d87f42e9eb`. This is a reproducible engineering comparison, not a human usability study or production qualification.

## Result

The cited Markdown index and external typed representation both satisfy all 12 registered cases with identical results. A second full execution produced byte-identical result JSON: semantic SHA256 `bbced50726a1a37d078215c405a4789953532ee336c633d28db36efb5505ad30`. The tested capability is explicit, declared review/context dependency traversal with visible premise status and revision evidence. The experiment does **not** establish necessity for a first-class PDaC assumption/decision kind, better human context selection, or a more complete model.

The typed representation earns no capability advantage over the stronger simple baseline in these cases. Both have the same facts, content bindings, queries and validation functions, so parity is expected by construction; comparison with independently registered expectations checks those functions against selected outcomes. Twelve cases are engineering coverage, not independent samples or statistical evidence.

## Strong baseline before the candidate

The current ProductShape source at `73206cd3f530ead361e73221e17f50f5126f1cce` already defines:

- [`FR-CONTEXT`](https://github.com/juangcarmona/productshape/blob/73206cd3f530ead361e73221e17f50f5126f1cce/docs/product/model/requirements/functional/fr-context.md): deterministic requested canonical bodies, ready citations and a depth-bounded structural neighborhood. Its rationale already explains why giving consumers cited canonical text is safer than paraphrasing it.
- [`context.ts`](https://github.com/juangcarmona/productshape/blob/73206cd3f530ead361e73221e17f50f5126f1cce/src/packages/cli/src/commands/context.ts): actual both-direction `analyzeImpact`, related IDs excluding requested IDs, and no semantic-impact claim.
- [`FR-CITATIONS-VERIFY`](https://github.com/juangcarmona/productshape/blob/73206cd3f530ead361e73221e17f50f5126f1cce/docs/product/model/requirements/functional/fr-citations-verify.md): current/stale/tampered/unresolved results with explicit precedence. [`BR-CANONICAL`](https://github.com/juangcarmona/productshape/blob/73206cd3f530ead361e73221e17f50f5126f1cce/docs/product/model/business-rules/br-canonical.md) already distinguishes authored product knowledge, Product Change history and reproducible projections.

Actual core 0.28.0 and CLI 0.26.1 run on disposable copies of the public Shop: 39 artifacts, 105 edges, legacy v1alpha1. Core compilation exactly matches the supplied frozen graph before execution. The source pin is not a claim that the published package tree is identical; provenance remains in [sources](../sources.json).

Arm 0 runs `context BR-REFUND-001 UC-REQUEST-REFUND QR-REFUND-AUDIT --depth 2 --format json`, actual citation verification, and parsed canonical bodies. It exposes the refund rule's existing rationale (predictable customer window/bounded financial liability), plus the cited use case and audit requirement, and 15 structurally related artifact entries. The stale-product negative control makes the actual citation CLI exit 1, while unchanged citations exit 0. Ordinary supporting documents remain available and can express every selected premise. Its current API does not directly answer the external assumption dependency query; this is reported as unsupported, never as an incorrect answer or an absence of rationale.

Arm 1 adds a small index over cited Markdown with kind/status labels, ordinary dependency/product links and exact statement revision pins. Arm 2 loads the same facts from external typed records. This isolates representation from the presence of dependency declarations. Both are research data, neither accepted product authority nor new PDaC artifacts.

## Observed behavior

| Registered condition | Both indexed arms | Boundary preserved |
| --- | --- | --- |
| Assumption → decision → decision chain | Correct reverse review closure and upstream context | Declared links only; not sufficient context proof |
| Challenged/retracted premise | Status visible; same candidate set | No automatic invalidation, deletion or acceptance |
| Cycle/diamond | Termination, cycle reporting, sorted unique output | Cycle is not declared normatively invalid |
| Missing/wrong-family dependency | Unresolved/invalid-supporting-entity-reference diagnostic | A real product ID is not a supporting premise entity |
| Omitted edge | Smaller declared closure; structurally valid | Known omitted UC remains undetectable from this graph alone |
| Wrong but fresh `BR-PAYMENT` association | Valid reference and current actual product citation | Correspondence to refund timing remains unassessed |
| Product text changed 30→14 days | Existing core reports stale product citation | Premise status stays active; truth unassessed |
| Premise statement revised, old binding retained | External binding stale; product citations current | Revision event is separate from premise status and product truth |

External dependency fingerprints are SHA256 of exact statement UTF-8 bytes, with no Unicode or whitespace normalization. They are **not PDaC citations**. Actual product citations use existing core emission/scanning/verification. JSON citation inputs call the existing verifier directly; this is not a newly specified normative JSON citation carrier. The selected status/binding model does not infer a stale premise from a status-only edit.

[AEL reasoning](https://github.com/0xff-ai/ael/blob/215b0bcb82dfc49e8d3fa6f6698c6d11a600060f/ontology/ael/reasoning.k) inspires explicit reasoning records, but its `Assumption.status` is active/challenged and `Decision.assumes` references assumptions. Generic transitive decision dependencies and `retracted` in this experiment are our selected semantics, not an implemented AEL vocabulary or closure claim. Relevant reasoning source is unchanged from the initially researched `c230c4346063c68baf0f4cee3f8fd1d8e255ac48`.

## Mechanics, failures and limitations

The base has four entity definitions, two dependency declarations and three governed-product declarations in each arm. Revising the premise changes one Markdown file and one statement field in the single typed input file; the prior binding remains and becomes stale in both. These are serializer-produced file comparisons, not human editing or maintenance measurements. Both add a dependency/revision index and closure/validation logic; neither is free merely because its authoring surface is Markdown or JSON. No normative kind was added.

The first run failed parity because external binding lists used Markdown filename order versus typed declaration order. Original code and raw receipts are retained in [attempt 1](../experiments/scientific/e1-assumptions/failures/attempt-1/failure.json); sorting the output corrected this mechanical defect without changing expected cases. Registered execution then passed twice. Independent review later found a substantive adapter defect outside the original payload/inline inputs: actual core `tampered`/`PRODUCT062` was aggregated as `current`. The actual core was correct. [Attempt 2](../experiments/scientific/e1-assumptions/failures/attempt-2/failure.json) retains the original source, passing registered results and adverse receipts. The adapter now preserves unresolved/tampered/stale/current precedence; absence and unknown statuses never become current. Eight separate [post-registration regression checks](../experiments/scientific/e1-assumptions/post-registration/results.json) cover actual core statuses, aggregate precedence and synthetic absent/unknown controls. Registered cases still pass with the same semantic hash after this correction. Independent adversarial review is separate in [report 17](17-scientific-review.md); its additional cases are post-registration, not silently added to the 12-case count. Five of six original supplemental expectations matched; the orphan-binding consistency diagnostic remains unimplemented and is preserved as a limitation below. The tampered-citation finding and its corrected replay are additional post-registration evidence, not an all-green initial review.

The index is deliberately small: selected schema/reference checks, a fixed Markdown section convention and no semantic completeness validator. Independent review additionally found that an orphan binding outside `dependsOn` is not diagnosed as inconsistent: its freshness affects the aggregate external status but not closure. The selected loader reads dependency identity from link labels and does not check href/label agreement. These are implementation gaps before any author-facing tool, not evidence for a new normative artifact. It does not evaluate whether statements are true, whether a dependency was omitted, or whether fresh citations support the claimed purpose. It does not establish authentication, permissions, actual acceptance, execution evidence, cross-platform behavior, real-team editing costs or human comprehension. No PDD cohort was rerun; these are new dependency/context cases using its established distinction between checks and intent fidelity.

## Opportunity decision

**Adapt for further investigation: non-normative guidance and a disposable ProductShape-side index/projection experiment.** Explicit premise status, dependency direction and revision evidence are representable and queryable without modifying PDaC. Ordinary cited supporting documents are a credible implementation path, not a weak control. Any adoption must still decide which premises are accepted product facts requiring canonical authorship, which are engineering rationale, and which remain research hypotheses; a dependency index cannot silently acquire that authority.

**Do not promote a normative kind from this evidence.** The necessity hypothesis is unsupported here because the simple indexed baseline matches. A larger ontology, first-class lifecycle or architectural commitment would require recurring real product questions whose answers cannot be maintained adequately with existing rationale, citations, supporting documents and simple tooling. Measure missing/wrong associations, authorship burden and actual review/context usefulness in real work before claiming benefit. This negative result does not settle the broader conceptual value of explicit assumptions and decisions.

Reproduce using the [experiment README](../experiments/scientific/e1-assumptions/README.md); inspect [results](../experiments/scientific/e1-assumptions/results/results.json), [mechanical observations](../experiments/scientific/e1-assumptions/results/mechanical-observations.json), source and per-case raw command receipts alongside both loaded representations.
