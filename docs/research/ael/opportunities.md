# Opportunity portfolio and evolution roadmap

Initial research wave, 2026-12-11. Read the [evidence index](README.md) and [independent review](reports/05-independent-review.md) before treating a recommendation as accepted scope. Confidence below concerns a mechanism demonstrated in the experiment; human comprehension, adoption and maintenance benefit remain hypotheses unless explicitly measured. No normative contract or production feature is changed.

## Updated owner priority

**Scientific update, 2026-12-12:** [synthesis18](reports/18-scientific-synthesis.md) records completed registered comparisons and independent review. Explicit premise/decision review queries work, but cited supporting documents plus a simple index match typed external records. Ordinary centralized configuration/functions match the executable descriptor, including one-site parameter edits. Adapt contextual premise visibility as a non-normative investigation; no necessity or demonstrated simplification justifies a new kind, language or metamodel here. Preserve source-association negatives. Human usefulness and real-team maintenance remain unmeasured. This research is independent of Explorer visual work below.

**O13 — Adapt; ProductShape visual presentation. High priority for exploration.** The current Explorer already works well. Compare calmer framing, spacing and hierarchy on identical data/routes before adding features. [Working CSS-only prototype](experiments/explorer-clean/index.html) and [report11](reports/11-visual-cleanup.md) preserve data/JavaScript and measured graph geometry. [ProductShape339](https://github.com/juangcarmona/productshape/issues/339) owns this direction; it is independent of O1/O2. Less framing may weaken link affordance; more whitespace reduces facts visible at once. Owner preference and task benefit remain unmeasured.

Use the inspected write-like-human/write-for-llms skills for targeted editorial clarity and O3 evidence wording, preserving meaning and local terminology. [Report10](reports/10-direction.md) includes a small non-approved copy example and an unsent AEL conversation draft. [Research170](https://github.com/product-definition-as-code/spec/issues/170) keeps relational/metamodel questions open; a useful formal representation could simplify existing concepts or tooling as well as express a missing concept. Prior PDD closure does not settle those new questions.

## First candidates for a separately approved implementation

### O1 — Preserve structured semantics in a read-only tooling projection

**Adapt; ProductShape implementation. Priority: high.** AEL's typed semantic model retains enough information for task-specific contracts and visualizations. ProductShape's existing core also retains frontmatter, but public graph/inspect/context outputs do not carry the local lifecycle state/transition structure. The [executed tooling probe](experiments/tooling/results.json) demonstrates the gap and a small source-bound projection using existing core functions. Expected value is reliable input for lifecycle/scenario tools; the cost is defining and maintaining a versioned DTO. Dependencies: compatibility decision, selected fields, bounded output and source/path security. Next evidence: a production API proposal with complete authored-field fidelity, stale-source rejection and a real consumer. No PDaC change is necessary. A new interchange language is not justified by this result.

**Concrete proposal:** [ProductShape #336](https://github.com/juangcarmona/productshape/issues/336), awaiting owner scope selection.

### O2 — Make lifecycle and behaviour knowledge visible in its own form

**Adapt; Product Explorer. Priority: high.** AEL's source has FlowLine, StateRail, BoundaryMatrix and other distinct diagrams; the inspected live deployment sometimes shows simpler tables instead. The lesson is to select a representation for the question, not to copy that source or its visual identity. Product Explorer already has multiple maps, a Business Lens and a Reader. The [working prototype](experiments/explorer/prototype.html) joins actual compiled product data to exact authored semantics and exposes lifecycle state flags, transitions and provenance. Expected value: less reconstruction of lifecycle meaning from generic edges. Risks: invented execution order, misleading coverage, crowded tables and inaccessible graph controls. Dependencies: O1 or direct renderer access to already parsed artifacts. Next evidence: task walkthroughs with an actual domain model, longer transition sets, accessibility review and measured comprehension. Current browser checks demonstrate operability, not superiority.

**Concrete proposal:** [ProductShape #337](https://github.com/juangcarmona/productshape/issues/337), awaiting owner scope selection.

### O3 — Stop using proof language for declared examples

**Reconsider/adapt; ProductShape product copy and education. Priority: high, small scope.** AEL explicitly separates resolved verifier anchors from executed tests. ProductShape already separates external evidence from authored Structured Behaviours, yet the inspected Business Lens requirement/copy uses “proved by” wording for those declared examples. A change to “specified examples” or similar could prevent an overclaim without adding a mechanism. Benefit is clearer interpretation; risk is silently changing accepted product vocabulary or obscuring real external verification. Dependencies: a narrowly scoped Product Change/copy decision and tests preserving separate evidence statuses. Next evidence: comprehension of scenario-declared, verifier-linked, executed, stale and unknown states. No label alone can authenticate an external result.

**Concrete proposal:** [ProductShape #338](https://github.com/juangcarmona/productshape/issues/338), awaiting owner scope selection.

### O4 — Reuse existing cited context and bring relevant rationale closer

**Simplify/adapt; guidance, ProductShape adapters and Explorer. Priority: medium.** AEL's file contract and active decisions reduce the distance between a violation and the reason behind it. ProductShape already has `context`, `inspect`, `impact`, citations, rationale sections and repository architecture decisions. Improve discovery and navigation around those existing mechanisms before adding commands or artifact families. Expected value is less search and fewer repeated design debates. Risks: deriving ownership from product relations, presenting old rationale as current or creating a second canonical handoff. Dependencies: explicit source mappings and authority labels. Next evidence: one real cited consumer task with known missing/contradictory inputs; measure useful information and omissions rather than infer token or time savings.

## Research that can proceed independently

### O5 — Explain a proposed change with existing overlay and impact facts

**Adapt; Explorer and ProductShape implementation. Priority: medium.** AEL exposes structured changes and source context; ProductShape already has proposed future-state files, apply plans, direct impact causes and citation forecasts. The prototype's hypothetical removal preview only lists structural review candidates; it is not an implemented Product Change editor. A subsequent experiment should render real before/after fields and human dispositions from an existing overlay. Expected value is review clarity and less PR friction. Risks: semantic impact claims from reachability, unsafe acceptance controls and loss of concurrency context. Dependencies: exact baseline/candidate binding and existing deterministic plan/validation. Next evidence: an actual public Product Change, global constraint, unchanged-neighbor reason, stale citation and concurrent-change case. This can be investigated before reconsidering normative acceptance.

### O6 — Test alternatives to a whole-model graph with large real tasks

**Investigate further; Explorer and education. Priority: medium.** Constellation #312 and `talk-aligned` explored explanation through a graph; the subsequent Explorer already relaxed earlier whole-graph constraints. AEL's component hierarchy and specialized views suggest alternative starting points: actor tasks, journey steps, bounded-context vocabulary, rule examples or lifecycle transitions. Neither a fixed point field nor every-node overview is automatically the right answer. Expected value is relevant information without learning the whole model. Risks: losing cross-boundary facts or grouping by an unauthored meaning. Dependencies: task definitions and real larger models. Next evidence: deterministic 500/1,000-artifact stress fixtures plus human task evaluation; synthetic scale is not real semantic complexity. Preserve keyboard, reduced-motion and non-WebGL alternatives. No generic graph platform is selected.

### O7 — Revisit acceptance interaction without importing self-approval

**Reconsider; methodology experiment, possible later RFC. Priority: medium, substantive decision.** AEL separates local self-declared acceptance from actual review enforcement. The recovered November 14 proposal similarly identified a shared implementation PR and explicit human acceptance bound to exact reviewed content/base. PDaC currently retains reviewed-merge acceptance. Simulate both approaches before asking for a normative change. Expected value is less friction in discovery/presales; risks are accepting different bytes, stale bases, duplicate retries or an agent's own approval. Dependencies: existing source/decision authority and an owner-approved future scope. Next evidence: reviewed content changes after authorization, concurrent decisions and interrupted persistence. AEL `--yes` is not evidence that a different PDaC acceptance mechanism is safe or authorized.

The [executed simulation](reports/07-acceptance-simulation.md) records four real CLI validations and twelve in-memory cases, including exact-content/base binding, stale validation, retries and a deliberately accepted forged principal assertion. Review exposed and corrected mutable request/receipt state. This demonstrates narrow protocol mechanics, not real authentication, durable transactions, ergonomics or a normative reason to replace reviewed merge. A UI retaining conforming reviewed merge may already fit the present workflow.

### O8 — Explore a companion architecture contract rather than ontology conversion

**Integrate/investigate further; external capability. Priority: conditional.** AEL binds code architecture; PDaC binds product meaning, while ArcShape owns the target repository's architecture documentation. A source-linked bundle could show those authorities together. Expected value is navigation and statically observable boundary checks; risks are competing architecture authorities, unsupported import resolution, repeated maintenance and false assurances. Executed AEL probes and upstream issues show alias-resolution and weakening-classification limits in the inspected release. Dependencies: suitable architecture owner, complete mapping provenance and qualified language/resolution support. Next evidence: one real TypeScript workspace with negative alias and boundary cases, explicit unmapped concepts and maintenance effort. No automatic actor→component, lifecycle→store, active→implemented or Product Change→waiver conversion.

The [executed companion experiment](reports/06-companion.md) records seven association cases: wrong capability and delivery-versus-payment timing both pass every implemented integrity check. Plain cited Markdown detects the same product freshness. The added manifest provides exact-key/pin inventory, but no demonstrated task benefit justifies a production binding format. Prefer cited documents until a real task shows otherwise.

### O9 — Improve progressive recovery and expose model/tooling version distinctions

**Adapt/simplify; methodology and documentation. Priority: medium, independently shippable guidance.** AEL's recovery process distinguishes observed code from desired intent and open questions; its risk/deletion heuristics can inform a smaller first model. ProductShape already has recovery sessions, evidence, coverage and unresolved questions. The self-model still uses v1alpha1 while the tool supports v1alpha2. Explain those choices and provide a conflict-rich public recovery example instead of forcing migration or a lifecycle into every product. Benefit: more honest adoption and fewer accidental claims. Risks: treating code as owner intent or interpreting tool support as adopter migration. Dependencies: reviewed source evidence and explicit decisions. Next evidence: recover one public component with contradictory docs, tests and desired behavior while keeping uncertainty visible.

## Ideas not selected by this evidence

### O10 — Replace PDaC Markdown, import AEL's ontology or standardize a formal profile

**Reject for this increment; no normative change.** Typed KCL and extensions are implemented AEL mechanisms, but the inspected product questions already have PDaC representations or can be served by external projections. Replacement would add migration, renderer, conformance and governance obligations. The completed PDD work also showed that proof power and source fidelity are different questions. Reopen only on an explicit product semantic gap, a smaller-alternative comparison and migration evidence. Attractive syntax, a green structural check or an executable diagram is insufficient.

### O11 — Make every journey executable or infer semantic consequences from graph paths

**Reject; preserve existing distinction.** AEL operations/flows and PDaC journeys/use cases can look similar while describing different abstractions. Authored order and linked examples are not a complete execution semantics. Reachability does not establish semantic impact, test coverage or fresh evidence. Keep purpose-specific views descriptive unless an explicitly scoped external execution model supplies the missing semantics. Reopen a concrete integration question with assumptions and counterexamples rather than adding a universal workflow engine.

### O12 — Add profiles, assumptions or decision artifact families immediately

**Investigate the conceptual question; no accepted normative mechanism.** AEL's active assumptions, tradeoffs, rejected alternatives and small extension layers expose useful maintenance questions. PDaC already carries much of the relevant meaning in rules, constraints and rationale; architecture decisions have another owner. First test source-linked views and precise reuse of current artifacts. New kinds or independent kernel conformance require genuine examples current representations cannot serve, plus migration and interoperability analysis. The absence of an immediate implementation is not a reason to discard the question; it is a reason to keep the missing evidence explicit.

## Sequencing and decision requests

1. Review O1/O2/O3 as small, independently scoped candidates. They use current semantics and need no PDaC release. A separate ProductShape proposal must define which one is accepted for production.
2. Continue O5/O6 with realistic tasks and scale; keep source fidelity, basic accessibility and deterministic rendering measurable. Run human comprehension work when participants are available; do not call browser checks usability research.
3. Keep O7/O8/O12 open as substantive methodology/architecture questions. Research simulations remain authorized; changing normative acceptance, authority boundaries or production integration requires the existing decision processes.
4. Do not select v0.4.0 now. A future version proposal must name an evidenced unmet product contract, explain why guidance/tooling is insufficient and preserve rejected alternatives and migration costs.

The portfolio is a recommendation, not automatic authority to implement, accept a model, publish packages or deploy a feature. Individual issue status and remaining evidence are maintained in the [initiative](https://github.com/product-definition-as-code/spec/issues/159).
