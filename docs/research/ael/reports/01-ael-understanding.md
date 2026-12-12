# AEL technical understanding and executable evidence

Status: non-normative research, 2026-12-11. Tracks [A1](https://github.com/product-definition-as-code/spec/issues/162) and [A2](https://github.com/product-definition-as-code/spec/issues/163). No recommendation here changes a released contract.

Version boundary: the native experiments below qualify **0.1.0**. The [2026-12-12 refresh](../experiments/scientific/ael-refresh/README.md) records official 0.2.0 fixes and a newly executed assumption/decision smoke. Older resolver/scope defects are retained as historical observations, not current 0.2.0 claims. The current hosted Workbench was not requalified by that smoke.

## Identity, sources and access

The starting point was exactly [ael.sh](https://ael.sh/). Its own links identify [0xff-ai/ael](https://github.com/0xff-ai/ael), [0xff-ai/ael-examples](https://github.com/0xff-ai/ael-examples), [documentation](https://ael.sh/docs/) and hosted Workbenches for SQLite, Redis, Tokio, Preact and AEL itself. The website also links `0xff-ai/ael-evals`; that repository was inaccessible during this investigation. The [access/source ledger](../experiments/ael-cli/raw/source-access.json) preserves the official link graph, retrieval representations, snapshot hashes and exact access failure. No similarly named language or unrelated acronym was substituted.

| Source | Inspected version / provenance | License and limitations |
| --- | --- | --- |
| AEL implementation, ontology and built-in guides | `c230c4346063c68baf0f4cee3f8fd1d8e255ac48` | Apache-2.0; local clone `/home/juan/.codex/worktrees/ael-research/upstream-ael` |
| Official example specifications | `0a42875fcb005b493c416cb77d7953a23bfdcc34` | Apache-2.0 for specifications; upstream code retains its own licenses |
| Executed npm native CLI | `@0xff-ai/ael-linux-x64-gnu@0.1.0`, npm `gitHead=d16d340e9c676514f8e6a0140ebd9c928a95c106` | Apache-2.0; exact tarball integrity and binary SHA-256 verified, [receipt](../experiments/ael-cli/raw/provenance.json) |
| Official Preact example, independently executed | Preact `b17a932342bfdeeaf1dc0fbe4f436c83e258d6c8` plus the example `.ael/` from the pinned examples revision | Preact MIT; no upstream tests executed |
| Website and docs | Retrieved 2026-12-11 with browser user agent and `Accept: text/html` | The default curl representation is a shell installer, not the HTML page; web extraction also failed. The installer was inspected as data, never piped into a shell |
| Upstream issues / PRs | [retrieved public records](../experiments/ael-cli/raw/upstream-issues-2026-12-11.json), 2026-12-11 | Open proposals are not treated as shipped functionality |

The executed binary's relevant native engine matches the inspected main revision: their differences under `ontology/` and `crates/` are four comment/guide lines, recorded in the provenance receipt. Their UI revisions differ; this CLI experiment establishes no result about the latest UI.

The repository history begins on December 1, 2026, and the inspected release is 0.1.0. Labels such as “battle-tested” are upstream descriptions, not an independently established maturity assessment. Example models of production codebases establish that AEL can describe those codebases; they do not establish adoption by those upstream maintainers or measured agent productivity improvements.

## What AEL is trying to do

AEL models the *current engineering reality of a repository*, together with the intent and reasoning constraining acceptable edits. Its immediate consumer is an engineer or coding agent about to change a particular file. The practical loop is to request that file's contract, edit implementation, check observable violations, and review intentional changes to the specification and locks.

The distinction between intent and observation is central. Onboarding first forms an architectural hypothesis from public promises, design records, ownership and builds. Source imports and Git changes are then compared with that hypothesis. An observed absence of imports does not automatically justify forbidding a dependency. The author decides whether each disagreement exposes debt, a wrong boundary, stale documentation or a real rule. [Onboarding source](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-engine/guides/onboarding.md).

AEL also documents greenfield spec-first authoring: the engineering specification can be authored before source, and bindings added as code/tests land. An empty-source fixture with a requirement and satisfying component passes strict/depth checking in this investigation. Consequently, the ability to state intent before implementation is not unique to PDaC. The more precise comparison concerns authority, domain semantics, acceptance and evidence contracts.

Depth follows the cost of a wrong edit, rather than a requirement to inventory every function. Ownership can cover a low-risk leaf; durability, security, concurrency and irreversible formats warrant deeper state, operation, interface and verification descriptions. The deletion test asks whether an entity changes a check, answers an important edit question or preserves evidenced reasoning. This is a useful methodological challenge independent of any proposed schema adoption. [Authoring source](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-engine/guides/authoring.md).

## Language and representation

AEL is a constrained typed KCL overlay, not a new programming-language parser. `.ael/kcl.mod` selects generated ontology packages, optional packs and source ignores. Entity files instantiate schemas; local extensions subclass the existing kinds and add typed fields and `check:` constraints. Generated schemas under `.ael/.gen/` are rebuilt by the tool and excluded from version control.

| Facet | Core kinds | Distinct semantics |
| --- | --- | --- |
| Intent | `Requirement`, `Constraint`, `Invariant`, `Measure` | Delivered outcomes; scoped external limits; scoped always-properties; named quantitative units linked by bounds |
| Architecture | `Component`, `Interface`, `State` | Dependency/ownership boundaries; API, wire, format, plugin or stream contracts; component-owned mutable or durable state |
| Behavior | `Operation`, `Flow`, `Config` | Coarse caller contracts; ordered cross-component paths and recovery; compile, boot or dynamic behavior selection |
| Reasoning | `Decision`, `Tradeoff`, `Assumption` | Active rationale and rejected alternatives; improved/degraded commitments; load-bearing unverified premises and consequences |

Sources: [intent](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/intent.k), [architecture](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/arch.k), [behavior](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/behavior.k), [reasoning](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/reasoning.k).

Identity is `(kind, id)`. Component-owned operation/state/config IDs have the form `component::slug`; typed reference builders encode the expected kind. Aliases preserve rename continuity in diff/history. Authoring guidance asks for snake_case and concise prose, but many prose style and identifier recommendations are guidance rather than enforced schema checks. A wrong-kind reference is a KCL type failure; a well-typed missing target becomes a model diagnostic.

Relationships carry more than connectivity. `Use` can state purpose, crossed interface and relied-on parts. `Forbid` can cite a constraint, invariant or decision. Decisions govern entities and can expose earlier rejected alternatives in diagnostics. Component parents establish nested boundaries; internal visibility and inherited forbids constrain access. State has ownership, persistence, synchronization, access, derivation and optional phases/transitions. Operations declare reads/writes, callers' preconditions, successful postconditions, named failure outcomes, effects and configuration gates. Flows permit operations, nested flows, components and prose steps, with recovery handlers.

These are heterogeneous claims. A transition endpoint can be schema-checked; its prose condition is not executed. A `pre` or `post` string does not become a program assertion. Quantitative bounds record an operator and numeric threshold; resolving their benchmark anchor does not measure or establish that threshold. A component flow step is intentionally coarse and does not expand all of that component's operations for effect checking. No executable business-process semantics should be inferred from the existence of a `Flow` kind.

## Bindings, checks and trust

`impl.Bind` separates the engineering model from implementation attachment. Ownership globs map source files to components; symbols, exact files and inline labels locate implementation or verifiers. Multiple bindings merge deterministically. Local schema checks constrain the model itself, while the native engine additionally checks static source observations. [Binding schema](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/impl/bind.k).

The optional security pack annotates execution privilege, data integrity, confidentiality and sanitizer operations. Its taint checks operate across declared operations and state/interface annotations. They are not an inferred whole-program information-flow analysis. Similarly, forbidden effects propagate through declared calls and flow edges, rather than being inferred from arbitrary source statements. [Security pack](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/packs/security/bind.k), [effect rule](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-model/src/rules/effect.rs).

The lock stores signature hashes, verifier hashes and bound labeled code sections. It does not generally lock function bodies. Source import boundaries are observed with Tree-sitter for Rust, JS/TS, C, Python and Go, with language-specific precision limits. Unsupported source formats can have exact-file verifiers; they do not gain AST semantics. Coverage is ownership-or-anchor coverage, not behavioral, assertion, execution or correctness coverage.

Committed `.ael/` content is locally guarded against changes relative to a base. The guard exits 3 unless accepted. `--yes` is self-declared authority, available to an agent with shell access. Actual authorization requires external repository review/protection. Refreshing a weakened verifier's lock makes a reviewable spec diff; it does not prove that the reviewer authorized it or that the verifier meaningfully tests the promise. The documented CI uses the target merge base and CODEOWNERS, explicitly avoiding a fail-open fallback to HEAD. [Trust explanation](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-engine/guides/overview.md), [workflow](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-engine/guides/workflow.md).

## Toolchain architecture and interaction

The implementation has deliberately separated responsibilities:

- `ael-model`: language-independent entities, graph, deterministic rules, diagnostics, lock and change classification.
- `ael-kcl`: three-pass compilation. Parse/discover entities and extension hierarchy, enforce file import isolation and materialize schemas; evaluate live entity directories into typed values; separately evaluate active changes and build graph overlays.
- `ael-ast`: multilingual Tree-sitter indexing, source symbols, imports, labels and Git extraction.
- `ael-engine`: synchronous stateful queries, binding resolution, checks, reconciliation, diff/history and locks.
- `ael-cli`: command presentation, per-worktree background daemon, local serving and optional integrations.
- `ael-wasm`: WASI specification compilation and Workbench bundles without native AST/Git dependencies. A browser compile must not be presented as native code verification.

Sources: [workspace dependencies](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/Cargo.toml), [compiler passes](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-kcl/src/compiler.rs), [WASM crate](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/crates/ael-wasm/Cargo.toml).

The split is a concrete implementation pattern worth examining before proposing new ProductShape architecture. It does not by itself establish that ProductShape requires the same layers or a KCL frontend.

The native CLI exposes narrow edit contracts, entity inspection, schema/documentation queries, history, semantic diff, bounded neutral scans and reconciliation. JSON, batched input, newline-delimited diagnostics and SARIF make these usable by programs and agents. Diagnostics include source locations, the failed rule, code-level repair guidance and escalation context. `reconcile` separates agreement, divergence, declared-but-unobserved dependency and Git co-change. Co-change is correlation, not semantic causation. The Workbench has specialized representations and source-bound reading; detailed visual execution belongs to the [independent Explorer report](04-explorer.md).

The current model lives in normal Git history. Decisions describe choices currently in force; reversal edits/deletes them, rather than retaining superseded decision entities as current truth. Active `Change` files coordinate migrations, deprecation ratchets and scoped waivers; deleting a completed file removes its waiver. “Self-expiring” here is deletion with the completed migration, not automatic time expiry. These meanings differ from a general change proposal or a permanent ADR archive. [Change schema](https://github.com/0xff-ai/ael/blob/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael/change/change.k).

## Executed evidence

The [replay script](../experiments/ael-cli/run.py) creates its own fresh Git repository, uses the verified binary in-process, and preserves every command, mutation, output and exit status. It installs no agent skill or hook. The [canonical run](../experiments/ael-cli/raw/qualification/summary.json) contains 52 command records, including setup and bookkeeping; these are not 52 independent scientific trials.

| Probe | Actual result | What this establishes |
| --- | --- | --- |
| Baseline strict/depth check | Pass, no diagnostics; independent Node function test passes | Small authored fixture is accepted and its promised result is separately observed |
| Forbidden relative import | `arch/forbidden-dep`, exit 1; diagnostic cites decision and rejected alternative | A declared architecture prohibition reaches observed JS imports |
| Changed anchored signature / bound verifier / label body | Relevant drift error, exit 1 in each case | Three different lock protections work on these fixtures |
| Unowned source / unresolved reference / wrong-kind reference | Binding/model errors | Coverage and graph integrity checks are operational |
| Declared transitive IO / invalid config value / declared taint | `arch/forbidden-effect`, `model/config-gate`, `security/taint` respectively | Declared model semantics are checked, including the optional pack |
| Invalid state endpoint / invalid local extension | KCL schema failures | Built-in and repository-local schema constraints execute |
| Spec prose edited after commit | Exit 3; same edit with `--yes` passes | Local acceptance is an explicit step, not authenticated human permission |
| Function body returns 999 instead of promised 2, signature and verifier unchanged | `check --strict` passes; independent Node function test fails. Also passes after commit and with explicit original `--base` | Resolving an unchanged verifier and checking the architecture do not establish runtime postconditions |
| Explicit `diff` across that body edit | No structural spec changes; `drift/invariant-changed` warning | Revision diff can prompt verification without proving semantic breakage; check and diff do not expose identical advisories |
| Undeclared `console.log` despite forbidden IO effect annotation | Strict check passes | Runtime effects are not inferred from arbitrary body statements |
| Workspace alias to forbidden internal package | After re-locking, strict check passes with no diagnostics; equivalent relative import fails | Independently reproduces upstream [#12](https://github.com/0xff-ai/ael/issues/12) |
| Greenfield requirement and satisfying component, with no implementation | Strict/depth check passes with zero source symbols | AEL supports spec-first description; a pass does not establish delivered capability |
| Ignore a newly added unowned source file | Check passes; `diff --fail-on-breaking` reports no changes | Independently reproduces the ignore-coverage part of upstream [#13](https://github.com/0xff-ai/ael/issues/13) |

The semantic counterexample is an expected scope boundary, not a claim that AEL promises proofs of prose. The workspace-routing and ignore-classification gaps are reported upstream defects. [Open PR #14](https://github.com/0xff-ai/ael/pull/14) proposes fixes; neither fix was assumed present in the pinned release or main.

The [official Preact verification](../experiments/ael-cli/raw/preact-check.json) independently reproduces its advertised 128 entities, 125/125 public symbols covered by ownership/anchors, 80/80 verifier anchors resolved and zero errors, warnings or depth advisories. Its [real file contract](../experiments/ael-cli/raw/preact-contract.json) includes implementation entry points, invariants, configuration, failures and relevant tests. No Preact tests or proofs were run, and the other three example check claims remain documented rather than independently reproduced here.

Earlier probe attempts are retained. The initial hypothesis that strict `check` would emit the body-related invariant advisory was false; explicit revision `diff` does emit it. An early wrong-kind probe used a nonexistent constructor and was replaced by a valid `OperationRef` in a field that rejects that kind. The machine's Node build lacks TypeScript stripping, so the final fixture uses executable JavaScript through the same JS/TS source indexer. Earlier source-literal checks are superseded by direct function execution in the canonical run.

## Prior art, publications and unfinished upstream work

AEL's onboarding explicitly names C4, Parnas, Martin, Conway, Ousterhout, Feathers and matklad, and explicitly uses a reflexion loop and architectural fitness functions. These names are methodological guidance in AEL, not evidence that each original author endorses AEL or that AEL has reproduced their empirical claims.

The original [Murphy–Notkin–Sullivan reflexion-model paper](https://www.cs.ubc.ca/~murphy/papers/rm/fse95.html) compares an engineer's high-level model, a mapping and an extracted source model. That helps explain AEL's agreements/divergences/absences without turning observed dependencies into normative intent. [Parnas's original decomposition paper](https://www.cs.colostate.edu/~france/CS314/Readings/Parnas-decomposition.pdf) motivates boundaries around hidden decisions; [Ousterhout's modular-design lecture](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php%3Ftopic%3DmodularDesign) separates small interfaces from deep implementations. [Martin's Stability article](https://www.objectmentor.com/resources/articles/stability.pdf) supplies the coupling/stability vocabulary used in reconciliation. [Conway's own explanation](https://melconway.com/Home/Conways_Law.html) concerns organization/design congruence, not proof that Git co-change identifies the correct architecture. [matklad's architecture article](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) emphasizes absent dependencies and hard-to-see boundaries; unlike AEL, its suggested prose map intentionally avoids continuous code synchronization. This is a substantive design tension, not a forced equivalence.

The implementation builds directly on [KCL](https://github.com/kcl-lang/kcl) schema/type/constraint evaluation and [Tree-sitter](https://github.com/tree-sitter/tree-sitter) syntax extraction. Neither gives AEL arbitrary program verification. No separate AEL paper, presentation or author publication was discovered in the website, linked repositories, guides, GitHub author/organization references or the linked [0xff lab website](https://0xff.ai/). The lab links its X account, but that account was inaccessible through the web tool; no AEL-specific publication was independently recovered there. The inaccessible benchmark repository prevents checking its methodology/results. This is an access/discovery boundary, not proof that publications or evaluations do not exist.

Upstream open work includes [formatter #1](https://github.com/0xff-ai/ael/issues/1), [human prose-first surface syntax #2](https://github.com/0xff-ai/ael/issues/2), [editor/grammar packaging #3](https://github.com/0xff-ai/ael/issues/3), and language-resolution improvements. In particular, AEL's own authors recognize that verbose typed constructor wrappers can obstruct human reading. Any claim that its current KCL syntax is demonstrably the best human authoring format would exceed the evidence.

## Implications to carry into comparative tracks

The strongest demonstrated mechanisms are contextual edit contracts, negative knowledge with governing rationale, implementation bindings, visible verifier freshness, bounded reconciliation and model-level extension constraints. They deserve evaluation in ProductShape and Explorer independently of normative language changes.

The strongest cautions are that annotations remain claims, coverage can mean ownership alone, review authority is external, source resolution is language/toolchain-specific, and extensibility can move complexity into repository-local schemas. Tooling inspiration should retain those qualifications. Neither an AEL integration nor a new PDaC version follows automatically from this report. Comparative opportunities and their current PDaC equivalents belong to the separate methodology/tooling portfolio.
