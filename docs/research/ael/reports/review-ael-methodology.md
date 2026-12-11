# Independent adversarial review of methodology comparison

2026-12-11. Reviewer owned the independent AEL language/runtime investigation, not report 02. Reviewed `02-methodology.md` against the pinned AEL ontology/guides, PDaC v0.3.0 source and the actual CLI probes. This is agent review of research claims, not owner approval of normative or production changes.

## Judgment

The comparison preserves the important distinction between product and engineering authority and avoids automatic concept translation. The proposed no-normative-change starting point is supported. Three wording corrections are needed before relying on its comparative framing; none requires abandoning the portfolio.

### R1: explicitly preserve AEL's greenfield spec-first capability

The opening and canonical-authority comparison contrast pre-implementation PDaC intent with AEL's current engineering reality. That is a useful account of AEL's brownfield guidance but can imply AEL cannot describe intent until implementation exists. Its [authoring guide](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-engine/guides/authoring.md) explicitly instructs greenfield authors to write the spec before source and add bindings as source/tests land. The independent [greenfield probe](../experiments/ael-cli/raw/qualification/52-greenfield-no-implementation-strict.json) passes `check --strict --depth` with a refund Requirement, satisfying Component and zero source symbols. Temporal representability is therefore shared. Describe the difference as accepted-product authority, domain semantics, change acceptance, citations and engineering observability, rather than a unique ability to state future intent. This counterexample also prevents overstating PDaC's superiority.

### R2: do not narrow PDaC Actor to external participants

The Actor row describes an “external participant.” [The normative definition](../../../../spec/artifacts.md#actor-actor-act-) says who or what interacts with the product and permits `human`, `external-system`, `scheduled-process` and `product`. Use that formulation. The valid conclusion remains that an actor is not automatically an implementation Component.

### R3: qualify identifier uniqueness scope

“Global prefixed artifact IDs” can be read as ecosystem-wide uniqueness. [Identifiers](../../../../spec/identifiers.md) require uniqueness across kinds within one product repository and treat IDs as opaque. An external integration needs model/repository identity plus a citation or revision, not the naked `FR-...` string. Revise this phrase to product-repository-unique stable IDs. The contrast with AEL's `(kind,id)` and ownership-qualified IDs is otherwise accurate.

## Counterarguments the portfolio must retain

- **Negative knowledge is not automatically a new artifact need.** BR/CON rationale, domain lifecycle boundaries and cited ArcShape decisions can already carry prohibitions and alternatives. Test contextual retrieval and visibility before creating a Decision/Assumption family. However, prose sections do not automatically provide the cross-artifact identity and dependency semantics of AEL Assumption/Tradeoff; keep that question open rather than declaring it solved.
- **Risk-depth simplification cannot discard accepted obligations just because checks remain green.** An unimplemented product requirement may have high business value without source/test attachment. Report 02 correctly includes this warning; it must survive future guidance edits.
- **AEL can express product-like policies in generic Constraint/Invariant/Requirement prose.** Its `policy` category is not limited to platform constraints. The lack of a dedicated BR/Actor kind does not prove that the knowledge cannot be expressed; the question is what canonical semantics, relationships, change/evidence contracts and authoring costs such an encoding has.
- **A companion integration can multiply authority and maintenance.** PDaC + ArcShape + AEL may duplicate requirements, constraints and rationale. Compare a minimum association against ordinary cited architecture material. A demonstration that fields can be mapped is insufficient to justify maintaining another model.
- **Source enforcement has actual coverage holes.** The independent runtime probes reproduce [workspace alias issue #12](https://github.com/0xff-ai/ael/issues/12) and the ignore part of [#13](https://github.com/0xff-ai/ael/issues/13). Their proposed fix [#14](https://github.com/0xff-ai/ael/pull/14) was open at inspection. A correct relative-import demo cannot establish full monorepo enforcement.
- **Verifier locks, test outcomes and semantic adequacy remain separate.** A passing AEL check with unchanged signature/verifier can accompany an actually failing function test. AEL documents that boundary, and PDaC/PDD already learned why attachment does not prove correct interpretation. Avoid replacing a known research question with a “verified” badge.
- **The richer model does not demonstrate comprehension gains.** Purpose-specific diagrams are feasible, but task accuracy, explanation quality, discoverability, mobile accessibility and maintenance remain open. No user evaluation has occurred.

## Prior-art and access audit

Report 02 correctly links to the AEL source rather than borrowing authority from named architectural authors. AEL explicitly names Parnas, Martin, Conway, Ousterhout, Feathers and matklad in onboarding and uses C4/reflexion/fitness-function terminology. These are upstream methodological attributions, not proof of endorsement or validation. Report 01 adds independently inspected original reflexion-model, modularity, stability, Conway and matklad references and distinguishes direct attribution from interpretation. The inaccessible `ael-evals` repository remains an evaluation-access limitation. No separate AEL paper or author presentation was recovered through its official reference chain; do not treat that as proof that none exists.

The methodology report's “Next executable slices” swaps baseline and comparison issue IDs; the coordinator already identified that navigation fix. Check all issue labels before publication so a fresh agent lands on the correct task.

## Remaining review boundary

No new normative requirement is justified by these source/probe results. If a candidate proceeds, independent review must examine a concrete RFC or production proposal, including its migration and simplest no-change alternative. This review does not pre-approve any acceptance alternative, schema extension, authoring mutation or AEL integration.

## Resolution

The methodology author accepted R1-R3 and amended report 02 in this research run, adding the executable greenfield counterexample, broad Actor definition, repository-scoped identity and generic AEL policy representability. The swapped task links were corrected as well. The remaining counterarguments above are future experiment boundaries, not unresolved blockers to merging the non-normative findings.
