# Scientific protocol: assumptions and executable product interpretations

Status: registered before experimental implementation, 2026-12-12. Parent [#170](https://github.com/product-definition-as-code/spec/issues/170), initiative [#159](https://github.com/product-definition-as-code/spec/issues/159). The Git commit containing this protocol and the reference cases is the registration boundary. Later additions must be identified as post-registration.

## Questions and scope

E1 asks whether explicit assumptions/decisions improve declared review/context queries beyond existing product context, citations and ordinary supporting documents. E2 asks whether a reusable interpretation descriptor provides a useful abstraction beyond existing schemas, metadata and ordinary configuration plus named functions. Neither experiment chooses a language, a normative extension or a production feature. Explorer visual work proceeds separately.

These are reproducible engineering comparisons, not a statistical study or a human usability trial. A role-separated agent prepares reference expectations before implementation; all agents share the host and visible sources. This is not a blinded or independent human-expert evaluation. Counts of cases, assertions, outputs or lines are not evidence of human productivity or general semantic completeness.

## Fixed inputs

- Research baseline: spec `b2426cd9eeeb3b9e3df48505199feab7ab9b6a6d`, PDaC 0.3.0/v1alpha2. No released contract edits.
- ProductShape source `73206cd3f530ead361e73221e17f50f5126f1cce`; installed core 0.28.0 and CLI 0.26.1. Package/source provenance remains as qualified in `../sources.json`; do not assert identical package/source trees.
- Actual copied public Shop and lifecycle fixtures: `../experiments/explorer/models/`. Shop is legacy v1alpha1, 39 nodes/105 edges, graph SHA256 `3d2478d3d72606c6589ed2a734ac148fb6b427033f484434c1f16d918d88a794`. Lifecycle is the small draft v1alpha2 LC-A fixture, 7 nodes/9 edges; its placeholder prose does not establish realistic business coverage.
- AEL initial source `c230c4346063c68baf0f4cee3f8fd1d8e255ac48`; refreshed official main `215b0bcb82dfc49e8d3fa6f6698c6d11a600060f` (2026-12-12). `ontology/ael/reasoning.k`, `ontology/ael/intent.k` and the authoring guide have no diff between these pins. This preserves relevant conceptual inputs without claiming unchanged tool behavior. Any additional native execution must separately pin and qualify its actual package/binary.
- Pre-authored reference cases: `../experiments/scientific/review/reference-cases.json`. Implementations must not redefine their expected outcomes. Failures and subsequent corrections are retained.

The completed PDD investigation remains evidence: conventional controls matched the proof bridge, and wrong source associations survived formal checks. We do not rerun that cohort or equate executable consistency with fidelity to intent.

## E1: assumptions, decisions and review dependencies

Three comparison arms receive the same facts:

1. Current ProductShape context, canonical bodies and citation verification: report information available and queries unsupported; unsupported does not mean incorrect.
2. Cited supporting Markdown plus a simple dependency index, ordinary status/kind labels and content revision pins.
3. An external typed assumption/decision representation offering the same queries and checks.

The external records are research data, not PDaC artifacts or AEL's normative status vocabulary. `dependsOn` points from dependent to premise. Review traverses reverse transitive closure; context traverses upstream dependencies. Results are sorted/unique, separate seeds from dependents, and terminate on cycles. Product links are declared review candidates, never a proof of semantic impact. Compare chains, diamonds, cycles, challenged/retracted premises, missing/wrong-family references, omitted edges and wrong-but-fresh associations.

Revision events are separate from status. Both arms 2/3 carry an external dependency binding `{targetId, contentSha256}` computed over UTF-8 bytes of the exact premise statement, with no Unicode or whitespace normalization. Changing that statement while retaining the binding reports stale external evidence; it does not change `active` to `challenged` or change product truth. These fingerprints are not PDaC citations. Actual product citations use existing core emission/verification, separately reporting freshness, reference integrity and unassessed semantic correspondence.

Predeclared success is correct declared closure, visible status/revision evidence and useful diagnostics against the reference cases. This demonstrates representational capability only. If arm 2 matches arm 3, typed first-class artifacts have not earned necessity. An omitted or incorrect but valid edge must survive structural validation; unknown semantic completeness stays unknown. No automatic product invalidation, deletion, rewrite, acceptance or authorization.

## E2: a reusable executable interpretation

Baseline 0 is actual SchemaRegistry/describeKind/relationshipSpecs and existing lifecycle semantic validation. These already centralize schema validation, documentation and graph extraction. Do not present those capabilities as new descriptor benefits.

Compare a centralized ordinary configuration with named functions against an external declarative interpretation descriptor. Give both the same inputs, primitives, query/documentation generation and source facts. Shared primitive implementations reduce accidental implementation divergence but make equivalence expected by construction; independent expected cases remain necessary. Reuse existing LC validation in both arms rather than introducing a duplicate lifecycle schema.

The public refund rule and examples leave some timing choices implicit. **For this experiment only**, select UTC Gregorian calendar dates, inclusive difference 0..30, a separate `requested instant >= delivered instant` constraint, and exact requester/order ownership equality. Valid RFC3339 timestamps require a timezone offset; impossible dates are invalid. Missing owner/policy is unknown, malformed values invalid, known policy violation ineligible. These choices do not establish accepted Shop policy or owner intent.

Test boundaries, pre-delivery including the same day, non-owner, timezone normalization, invalid dates, unknown policy/input, unsupported operators/units, stale citations and deliberately wrong clock/source associations. A well-formed fresh binding to the wrong product fact can remain mechanically valid. Report its known mismatch to the selected reference policy rather than counting equal wrong answers as success.

Measure correctness against registered expectations, deterministic query/docs fidelity, executable composition, edit sites for an identical 30-to-14-day change, and added concepts/runtime machinery. Record source choice and projection/generator costs. A parameter-edit tie, or ordinary configuration sufficiency, rejects any claim of demonstrated simplification from this example. Runtime correctness does not demonstrate correct human intent; a shared descriptor is not automatically a canonical metamodel.

## Execution and decision rules

1. Commit protocol and reviewer cases before implementation/execution; record that hash in results.
2. Run each arm against its own loaded representation and the registered cases. Store inspectable inputs, deterministic results and exact reproduction commands under `../experiments/scientific/`. Do not edit canonical models; mutate disposable copies.
3. Preserve initial failures. Any corrected run records the defect and correction. Reviewer adds post-registration adversarial cases, independently replays the frozen implementations and reports disagreements.
4. Repeat deterministic outputs and compare hashes; report tool versions and source pins. Separate timing/host metadata from semantic output. Case counts are engineering coverage, not independent samples.
5. Reports 15/16 describe results and negative controls; report 17 reviews the conclusions. Any departures from this protocol are explicit.

The opportunity decision is separate from prototype acceptance: adopt/adapt only where evidence identifies a useful mechanism; prefer existing guidance/configuration when equally capable; retain genuinely unanswered conceptual questions. A normative or major architectural proposal requires additional evidence and explicit owner approval. Human comprehension, maintenance in real teams and adoption remain unmeasured here.
