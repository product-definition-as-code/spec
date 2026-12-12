# AEL and the PDaC ecosystem

Non-normative research started 2026-12-11. [Initiative #159](https://github.com/product-definition-as-code/spec/issues/159) is the mobile-friendly control point; native epics, child issues and dependencies link specification and ProductShape work. Research and disposable experiments are authorized. Released normative contracts and production features remain unchanged.

Initial evidence delivered in [merged PR #168](https://github.com/product-definition-as-code/spec/pull/168), with all repository CI checks passing. Initial A1/A2/B1/B2/C1/C2/D1/D2 slices are complete; the broader research questions remain tracked in the epics.

## Scientific follow-up — 2026-12-12

**Completed:** [registered protocol14](reports/14-scientific-protocol.md), [assumptions/decisions experiment15](reports/15-assumptions-results.md), [executable interpretation experiment16](reports/16-metamodel-results.md), [independent adverse review17](reports/17-scientific-review.md) and [decision synthesis18](reports/18-scientific-synthesis.md). Cited Markdown plus a simple index matches typed premise records; ordinary configuration/functions matches the descriptor. Neither experiment demonstrates a need to change PDaC. Wrong but fresh associations remain possible. A supplementary [qualified AEL0.2.0 smoke](experiments/scientific/ael-refresh/README.md) verifies its actual assumption/decision interaction.

**Pending:** observed human usefulness, real-team authoring/maintenance and broader domain comparisons. Explorer evaluation remains independent in ProductShape. **Not implemented:** production premise indexing, a new product language/metamodel, or a normative extension. These results are engineering comparisons, not proof of human benefit. [PR175](https://github.com/product-definition-as-code/spec/pull/175), research children [172](https://github.com/product-definition-as-code/spec/issues/172), [173](https://github.com/product-definition-as-code/spec/issues/173), [174](https://github.com/product-definition-as-code/spec/issues/174).

## Owner clarification: current direction

Read [the updated recommendation](reports/10-direction.md) with the [scientific follow-up](reports/18-scientific-synthesis.md): a cleaner **ProductShape** Explorer is an independent product direction, current writing skills address concrete clarity problems, and relational/formal semantics have been tested without selecting a new PDaC version. The current Explorer works well; visual polish is independent of new lifecycle functionality or methodological research.

Compare the same compiled model in the [visual gallery](experiments/explorer-clean/index.html) and [working variant](experiments/explorer-clean/variant.html). [Report11](reports/11-visual-cleanup.md) records unchanged data/JS and actual browser checks. [Report12](reports/12-relational-language.md) tests three real refund questions; [independent review13](reports/13-direction-review.md) challenges the interpretation. The collaboration draft is unsent. Research work: [ProductShape339](https://github.com/juangcarmona/productshape/issues/339), [spec170](https://github.com/product-definition-as-code/spec/issues/170), wording proposal338.

## Read first

1. [Current baseline and historical recovery](reports/00-baseline-and-recovery.md): exact repositories, versions, branches, sessions, published work and unfinished proposals.
2. [AEL on its own terms](reports/01-ael-understanding.md): official provenance, semantics, toolchain, actual checks, examples, limits and negative results.
3. [Methodology comparison](reports/02-methodology.md): conceptual non-equivalences, historical decisions and questions worth reopening.
4. [Tooling and architecture](reports/03-tooling.md): existing mechanisms and a source-bound semantic projection using the released core.
5. [Explorer investigation](reports/04-explorer.md): Constellation recovery, AEL Workbench, current Explorer and working real-model prototypes.
6. [Independent implementation review](reports/05-independent-review.md), [methodology review](reports/review-ael-methodology.md) and [opportunity portfolio](opportunities.md): challenged claims, evidence strength, tradeoffs and next decisions.

Follow-up experiments: [explicit companion mapping](reports/06-companion.md), [content/base-bound acceptance simulation](reports/07-acceptance-simulation.md) and their [independent review](reports/08-followup-review.md). Both preserve deliberately passing adverse cases: the wrong meaning can have current citations, and a forged local identity can satisfy local assertions.

Source pins and access limitations are in [sources.json](sources.json). Issue identities and native links are in [tracking.json](tracking.json); GitHub remains the current work-status authority. No new management framework is introduced.

## Initial findings

**AEL's additional mechanical value is implementation grounding.** Its typed KCL entities, source bindings, contracts and deterministic checks connect intent/architecture/behavior/reasoning with declared source structure. It does not execute bound tests or prove prose. The original 0.1.0 experiment preserves passing and failing cases, including body-edit, workspace-alias and checked-scope limitations. The [0.2.0 refresh](experiments/scientific/ael-refresh/README.md) records published fixes without attributing old defect observations to the new release; only its assumption smoke was executed anew.

**The strongest immediate PDaC opportunities are tooling and visual comprehension.** ProductShape already has cited context, typed relationships, safe change application, citation freshness and external evidence. Its core retains structured lifecycle semantics, but generic graph/inspect/context projections omit fields needed for a lifecycle-specific view. A disposable projection demonstrates that existing validated data can support one without a normative extension.

**AEL is not a replacement vocabulary for PDaC.** An architectural State is not a product lifecycle state; a component is not a product bounded context; both approaches can express intent before implementation. Their product acceptance, engineering binding and citation contracts differ. Automatic conversion could silently change authority. Contextual integration and source-linked views are more plausible experiments than ontology replacement.

**Earlier work changes the starting point.** Explorer already gained three maps, Business Lens and mobile fixes on November 12. Constellation #312's older restrictions must be read with those successor changes. The November 29 PDD initiative was explicitly closed without a normative extension after failed benefit thresholds and qualified positive mechanisms. This investigation preserves that result while testing different questions.

## Executable evidence and visual prototypes

- [AEL CLI experiments](experiments/ael-cli/run.py): isolated fixtures, negative controls and raw command results; installation and replay details in report 01.
- [ProductShape tooling probe](experiments/tooling/probe.py) and [results](experiments/tooling/results.json): byte-stable cited context/semantic projection, unknown-ID rejection and stale-graph refusal.
- [Explorer prototype](experiments/explorer/prototype.html): open locally for use-case understanding, lifecycle facts and a hypothetical structural change review. Actual compiled inputs: shop (39 artifacts/105 edges), self-model (97/243), v1alpha2 conformance lifecycle fixture (7/9). It is an experiment, not a released Explorer alternative.
- [Explorer compilation receipts](experiments/explorer/compile-receipts.json) and [interaction receipt](experiments/explorer/prototype-interaction-receipt.json): exact inputs/hashes, desktop/mobile/keyboard observations and recorded limits.

![Research prototype displaying authored lifecycle states and transitions](experiments/explorer/prototype-lifecycle-desktop.png)

The prototype uses original code and ProductShape's inspected design basis. AEL's appearance and implementation were not copied. Browser operation, deterministic output and source fidelity are demonstrated properties; comprehension improvement and maintenance savings remain hypotheses. No full-size user study or production qualification is claimed.

## Work organization and current boundary

| Track | Epic | Work |
| --- | --- | --- |
| Understand AEL | [spec #160](https://github.com/product-definition-as-code/spec/issues/160) | [Sources/model #162](https://github.com/product-definition-as-code/spec/issues/162), [execution #163](https://github.com/product-definition-as-code/spec/issues/163) |
| Methodology | [spec #161](https://github.com/product-definition-as-code/spec/issues/161) | [Baseline #164](https://github.com/product-definition-as-code/spec/issues/164), [comparison #165](https://github.com/product-definition-as-code/spec/issues/165) |
| ProductShape tooling | [ProductShape #329](https://github.com/juangcarmona/productshape/issues/329) | [Architecture #331](https://github.com/juangcarmona/productshape/issues/331), [probes #332](https://github.com/juangcarmona/productshape/issues/332) |
| Explorer | [ProductShape #330](https://github.com/juangcarmona/productshape/issues/330) | [Recovery/inspection #333](https://github.com/juangcarmona/productshape/issues/333), [real-model prototypes #334](https://github.com/juangcarmona/productshape/issues/334) |

[Synthesis/review #166](https://github.com/product-definition-as-code/spec/issues/166) consolidates the independent evidence. Explorer and baseline investigations proceeded alongside methodology work; neither was held behind a new research gate. Outstanding larger-model, human-task and production decisions remain explicit in the reports and portfolio rather than being marked as completed experiments.

Current recommendation: consider separately scoped ProductShape/Explorer improvements first. No evidence currently requires a new normative version. The portfolio also retains longer-term authority, adoption and conceptual questions; rejecting an immediate implementation does not dispose of those questions.

Additional research slices: [content/base-bound acceptance simulation #167](https://github.com/product-definition-as-code/spec/issues/167) and [explicit PDaC–AEL companion mapping #335](https://github.com/juangcarmona/productshape/issues/335). These experiments do not authorize a new acceptance path or production integration.

Concrete proposals for owner selection: [semantic read interface #336](https://github.com/juangcarmona/productshape/issues/336), [authored lifecycle presentation #337](https://github.com/juangcarmona/productshape/issues/337), [truthful Business Lens copy #338](https://github.com/juangcarmona/productshape/issues/338). Each includes fresh-session inputs, bounded scope, tradeoffs and acceptance checks. No production implementation is approved.
