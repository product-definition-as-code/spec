# ProductShape tooling and architecture: what AEL changes about the questions

Research snapshot: 2026-12-11. Tracks [C1](https://github.com/juangcarmona/productshape/issues/331) and [C2](https://github.com/juangcarmona/productshape/issues/332). Non-normative findings and disposable code; no production API or architecture decision is accepted here.

## The useful comparison

AEL puts implementation architecture, intent, behavior and active reasoning into typed KCL, then grounds selected declarations in code through bindings. Its useful engineering pattern is to bring the applicable information to the file being edited and make declared, statically observable violations fail deterministically. PDaC's canonical product meaning has a different authority and lifecycle. Both approaches can describe intent before implementation: AEL explicitly supports greenfield specification. An accepted ProductShape requirement's `active` status does not establish that its behavior is implemented, so an implementation-grounded AEL model must not silently infer that fact.

Do not begin with a new common ontology. Begin with the information an engineer needs, the mechanical checks already available, and the precise boundaries of each authority. A companion AEL/architecture contract can be linked to product IDs without declaring a product bounded context to be a code component or treating a source-binding hash as a product citation.

## Actual implementation inspected

ProductShape source is pinned at [`73206cd`](https://github.com/juangcarmona/productshape/tree/73206cd3f530ead361e73221e17f50f5126f1cce). Exact full revision is also in the baseline/source ledger. Published experiments use CLI 0.26.1 and core 0.28.0, both Apache-2.0. The installed core package does not supply a registry `gitHead`; do not manufacture one or claim a byte-identical source build.

| Responsibility | Existing source and contract | Implication for this initiative |
| --- | --- | --- |
| Parse and schema validation | `src/packages/core/src/parse.ts`, `model.ts`, `schema-registry.ts`, `repository.ts` | `LoadedArtifact` already retains the authored frontmatter, body, raw-byte digest and source path. Reusing the loader avoids inventing another PDaC parser. |
| Graph and indexes | `graph.ts`, `relationships.ts`, `outputs.ts` | A small deterministic topology projection: sorted nodes/edges, explicit incoming/outgoing indexes, typed reference vocabulary, derived ownership. It intentionally is not the full authored semantic payload. |
| Agent/delivery context | `src/packages/cli/src/commands/context.ts` | Existing `prodshape context ID --depth N --format json` provides requested bodies, ready citations and related artifact listings. AEL inspiration does not justify reintroducing that capability under another name. |
| Inspection and impact | `commands/inspect.ts`, core `inspect.ts`, `impact.ts` | Inspection and reachability are structural. Existing CLI help and comments do not promise semantic impact or test coverage. |
| Change and apply | `changes.ts`, `overlay.ts`, `impact-accounting.ts`, `apply.ts`, `hosted-product-workflow.ts` | Proposed future-state files, concurrent overlap checks, direct cause accounting, preflight and rollback already exist. An AEL migration/waiver is not an equivalent Product Change acceptance record. |
| Citations and evidence | `citations.ts`, `live-citations.ts`, `verification-evidence.ts` | Raw-content identity, current/stale status and external outcome evaluation are separate mechanisms. Source signature locks are complementary, not a replacement. |
| Visual generation | `explorer.ts` (4,314 lines in this snapshot) | Pure generated HTML with embedded data supports offline use. Purpose-specific renderers can use already parsed artifacts; a new runtime graph platform is not required by the experiment. File size alone is not proof that a refactor would improve maintenance. |
| Package and host boundary | Architecture building-block view and decisions 0002/0004/0006/0007/0010; OpenSpec distribution/change specs | Deterministic core, CLI orchestration, provider rendering and AI semantic reasoning are already separated. Preserve observable contracts while evaluating any decomposition change. |

Architecture sources: [building blocks](https://github.com/juangcarmona/productshape/blob/73206cd/docs/architecture/05-building-block-view.md), [deterministic core versus AI](https://github.com/juangcarmona/productshape/blob/73206cd/docs/architecture/decisions/0007-deterministic-core-and-ai-reasoning-are-separated.md), [source-oriented layout](https://github.com/juangcarmona/productshape/blob/73206cd/docs/architecture/decisions/0010-source-oriented-repository-layout.md). These are the target repository's architecture records, not imported retired toolkit instructions.

AEL's relevant source is pinned at `c230c4346063c68baf0f4cee3f8fd1d8e255ac48`: `crates/ael-kcl/src/compiler.rs` (passes and isolation), `ael-model/src/graph.rs` (typed semantic graph and merged bindings), `ael-engine/src/contract.rs` (context DTO), `diff.rs` (structural comparison), and `ui/src/diagrams/` (purpose-specific views). See report 01 for executed checks, release/source differences and its demonstrated enforcement limitations.

## Executed probe: topology is insufficient for a lifecycle view

The adjacent Explorer experiment compiles an actual valid v1alpha2 conformance lifecycle fixture through the released CLI. Its generic graph contains the `LC-A` node and edges such as `transitions[].realized-by`, but not the lifecycle's local states or transition identities. `inspect LC-A --format json` returns the node and reference indexes. `context LC-A --format json` adds the Markdown body but omits structured frontmatter. Therefore a downstream consumer cannot reconstruct this fixture's two states and one transition from those public projections alone.

This is a demonstrated projection limitation, not a normative invalidity or proof that ProductShape cannot represent lifecycles. The published core loader retains the complete frontmatter, and validation already checks it. An implementation-only semantic projection can expose it without adding a PDaC artifact kind or adopting KCL.

[`project-model.mjs`](../experiments/tooling/project-model.mjs) demonstrates that smaller route using `openRepository`, `validateBaseline`, `buildGraphJson` and `emitCitation` from the exact published core. It joins a compiled graph to the currently validated canonical payload only if the graph matches. It emits authored frontmatter/body, digest, authored outgoing references and a separately named derived incoming index. The experimental schema is explicitly non-canonical; it claims neither semantic impact nor execution evidence.

The [probe](../experiments/tooling/probe.py) exercised eleven commands and preserved stdout/stderr. [Results](../experiments/tooling/results.json): repeated existing context and new projection outputs are byte-identical; unknown IDs fail; a changed graph digest is refused before output; the existing core preserves the two states/one transition omitted by context/inspect. A configured warnings-as-errors negative fails both CLI validation and the projection with PRODUCT112; non-blocking diagnostics are retained in the output. The shop context probe succeeds with the real `UC-REQUEST-REFUND`. An initial guessed `UC-REFUND-001` failed; that output is retained as `raw/shop-context-initial-unknown-id.*`, not reported as a successful run.

The experiment is intentionally smaller than an interchange framework. It reuses the established compiler and leaves generation, validation and source truth in their current owners. A production API would still need an explicit versioning/compatibility decision, stable field selection, bounded output and security review. It need not expose internal `LoadedArtifact` objects or absolute paths verbatim.

## Interoperability decision

**Do not implement an automatic bidirectional PDaC–AEL converter on current evidence.** The inspected concepts are not lossless aliases: product actors are not components, lifecycle states are not AEL State stores, accepted requirements need not be implemented, and Product Changes are not AEL source-drift waivers. A converter could silently exchange product authority for implementation observations. This is a negative research result about a proposed mechanism, not a prohibition on future explicit mappings.

The more plausible integration is a contextual bundle: canonical cited product records, independently canonical architecture/source contracts, declared mapping provenance, and explicit unknown or unmapped fields. Exercise such a bundle on a real task only after defining which owner can change each part. Existing product IDs and citations should remain intact. Do not fork either ontology merely to align vocabulary.

AEL's own open issue/PR evidence is relevant to adopting its checks inside this TypeScript monorepo. The executed AEL track tests workspace alias handling and ownership/ignore narrowing; consult its actual result matrix rather than extrapolating a direct-import demonstration to every package import. An attractive boundary checker is not yet demonstrated to cover ProductShape's entire resolution model.

## Opportunities and competing explanations

| Opportunity | Destination / disposition | Expected value and risk | Required next evidence |
| --- | --- | --- | --- |
| Preserve typed semantic payload for tools and views | ProductShape, **adapt** | Unlock lifecycle and scenario views with current data. Risk of an unstable oversized public API or leaking internal paths. | Versioned read-only DTO proposal; full-field fidelity and rejection tests; representative consumer task. |
| Make existing cited context easier to discover and invoke | Guidance/agent adapters, **simplify** | Smaller focused input without a second command family. File-to-product inference must use explicit citations/mappings, not guesses. | A real cited consumer workflow; compare useful context and omissions, not token savings inferred from byte counts. |
| Semantic change review using existing overlay/diff/impact outputs | Explorer/implementation, **adapt** | Explain before/after fields, reasons and direct impact causes. Risk of treating suggested semantic impact as a deterministic verdict. | Original/candidate source binding, concurrent changes, rejected applies, global constraints and stale citation examples. |
| Source-bound architecture companion | External integration, **investigate further** | Can connect declared code constraints to product meaning. Overlapping PDaC/ArcShape/AEL authority may add more maintenance than value. | One independently verified mapping and alias-aware negative checks; no automatic AEL ownership inference from product contexts. |
| KCL or extensible native product ontology | Normative/architecture, **reject for this increment** | AEL demonstrates useful typed extensions, but no current PDaC gap requires a replacement language. More expressiveness adds cross-tool obligations. | A product problem unrepresentable or excessively complex in existing contracts, alternatives and migration evidence. |
| Split the large Explorer generator into purpose-specific modules | Implementation architecture, **investigate further** | Could isolate semantic rendering and tests while retaining one deterministic offline output. A refactor alone gives no user value. | First complete view and tests demonstrating an actual cohesion/maintenance problem; preserve HTML determinism and package contents. |

## Reproduce and limits

Install exact dependencies in a disposable prefix (no global hooks):

```sh
npm install --prefix /tmp/ael-tooling-core --ignore-scripts --save-exact @prodshape/core@0.28.0
# Reuse the Explorer experiment's pinned CLI 0.26.1 and compiled fixture models.
python3 docs/research/ael/experiments/tooling/probe.py \
  /tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js \
  /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js
```

The recorded core package metadata was version 0.28.0, Apache-2.0, registry SHA-1 `1f9e5c6e174ac5efb98a8a2eba6730cae9cdd373`; npm verified the package integrity during installation. The compiler source was inspected; this is not a fresh full ProductShape conformance qualification. Tiny public fixtures demonstrate feasibility and specific failure behavior, not scalability, reduced engineering cost, semantic completeness, user comprehension or production readiness.
