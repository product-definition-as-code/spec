# Baseline and historical recovery

2026-12-11. Non-normative evidence for [initiative #159](https://github.com/product-definition-as-code/spec/issues/159). This refresh supplements the earlier machine-wide recovery; it does not relabel old checkouts as current releases. Existing worktrees, stashes, files and Git history were left intact. New research uses isolated checkouts.

## Current comparison inputs

| Surface | Verified input | Meaning and limits |
| --- | --- | --- |
| PDaC specification | `6c45b0f8fbbd6117fe228999500eff86aae357dd`, fetched `origin/main`; `/home/juan/.codex/worktrees/ael-research/spec` | Released method 0.3.0 / serialization `v1alpha2`; the later commits conclude research, not a normative 0.4.0. |
| PDaC release | Tag `v0.3.0` points to `bc1aea69b9f8dce1651f66e138c5596ffee4fac8`; [manifest](../../../../release.json), [qualification](../../../releases/v0.3.0.md) | Historical 147/147 executable cases, no skips, packaged CLI 0.26.1 and runner 1.1.0. The suite does not exhaust conformance or prove semantic adequacy. No conformance cohort was rerun for this baseline. |
| ProductShape source | `73206cd`, fetched `origin/main`; `/home/juan/.codex/worktrees/ael-research/productshape` | November 27, 00:20 Madrid: published-runner qualification PR #328. The old `91a9bcb` source remains the qualified package source; latest main adds qualification/docs. |
| npm registry, queried today | `@prodshape/cli@0.26.1`, `@prodshape/core@0.28.0`, `pdac-conformance@1.1.0`; also distribution 0.18.3, OpenSpec integration 0.6.9, Spec Kit integration 0.4.8 | These are observed current registry versions, matching source package versions. This check is metadata inspection, not a new tarball provenance or installation qualification. |
| ProductShape self-model | `.product/config.yaml` selects `v1alpha1`; 97 typed artifacts plus `index.md` | The independently compiled graph in `../experiments/explorer/models/self/.product/generated/product-graph.json` confirms 97 nodes and 243 edges. Ten artifact kinds: 6 actors, 3 bounded contexts, 8 business rules, 6 constraints, 10 terms, 34 functional requirements, 2 journeys, 7 quality requirements, 3 Structured Behaviours, 18 use cases. No Domain Lifecycle. Tool support for 0.3 does not establish self-model migration. |
| Public specification | [pdac.dev/spec](https://pdac.dev/spec/), read today | Declares released 0.3.0 / v1alpha2 and separates canonical Markdown, proposed overlays and generated views. This verifies the deployed specification statement, not every public page. |
| AEL | Official [0xff-ai/ael](https://github.com/0xff-ai/ael/tree/c230c4346063c68baf0f4cee3f8fd1d8e255ac48), `c230c4346063c68baf0f4cee3f8fd1d8e255ac48`; local `upstream-ael` | Cloned after starting from the exact [ael.sh](https://ael.sh/) site. Core ontology, guides and implementation are the comparative primary sources. Apache-2.0; findings concern this revision. |

PDaC prose is CC BY 4.0; schemas, fixtures and code samples additionally permit Apache-2.0 reuse ([license](../../../../LICENSE.md)). ProductShape package metadata declares Apache-2.0. Do not copy AEL branding or documentation without attribution and license review.

The comparison is against the actual normative chapters and authoritative schemas, not only the manifesto. The manifesto describes a replaceable profile/workflow; current conformance still covers both. `spec/index.md` explicitly says the grouping creates no conformance subset. Calling an alternate profile or direct acceptance path already conforming would be incorrect.

## Published work and completed decisions

| Dates, Madrid unless source gives UTC | Work | Recovery references and disposition |
| --- | --- | --- |
| November 12 | Snapshot v2, Explorer rename, business view, narrow/mobile reading | ProductShape PRs #317/#319/#320/#321, merges `cd75be6`, `650f752`, `8bd18c9`, `6976836`. Historical branches `claude/snapshot-v2-explorer-9e5267`, `feat/product-explorer`, `fix/explorer-narrow-viewport`, `feat/explorer-phone-maps` survive. These are merged work, not an unfinished redesign. |
| November 14 | CLI explicit serialization selection and publication | Package source `91a9bcb`; current registry still CLI 0.26.1. The source default remains v0.2/v1alpha1; v1alpha2 must be selected. |
| November 26–27 | PDaC 0.3 release and reproducible qualification | Spec release `bc1aea6`, published runner 1.1.0; [release evidence](../../../releases/v0.3.0.md) distinguishes initial source run, registry run, old v0.2 tag fixture erratum and corrected 45/45 legacy lane. No need to repeat this work to establish today's research baseline. |
| November 27–29 | Formal/product semantics and PDD research | [Final owner recommendation](../../v0.4.0/gates/final-recommendation.md), [independent synthesis](../../v0.4.0/reports/16-final-synthesis.md), [external guide](../../../guides/formal-verification.md). Owner accepted closure November 29; no formal profile, native semantics or 0.4 release selected. |
| November 29 | Published PDD article and subsequent editorial clarification | [When Correct Proofs Are Not Enough](https://jgcarmona.com/en/pdac-meets-proof-driven-development/). Retained source `/srv/repos/pdac-pdd-site/src/content/blog/pdac-meets-proof-driven-development/index.md`, branch `docs/pdd-article-natural-flow`, head `e08bca82`; site PRs #52/#53 recorded in the recovery. The retained checkout is not site main. |
| December 4–9 | Lighthouse prerequisite enforcement after the original research | Retained `/srv/workspaces/juangcarmona/lighthouse/766-adopter-preflight`, branch `codex/766-adopter-preflight`, `b230583d`; earlier recovery records PR #789 merged as `c8ec8737`. This concerns delivery preflight, not a later PDaC semantic extension. Runtime/worker activation must be qualified separately. |

## Local-only material and unresolved questions

| Item | Exact locator | Status and relevance |
| --- | --- | --- |
| Presales and acceptance alternatives, November 14 | Codex session `01a1d827-1eb4-7552-af2b-6690630391c8`; `/home/juan/.codex/sessions/2026/11/14/rollout-2026-11-14T03-43-24-01a1d827-1eb4-7552-af2b-6690630391c8.jsonl.zst`; final adversarial response at JSONL line 341, `2026-11-14T04:19:51.397Z` | Four discussion rounds retained two options: share an existing implementation PR, or permit explicit human acceptance bound to exact reviewed content and base. The latter was proposed for an RFC; neither a new acceptance contract nor implementation was delivered. Private presales-system details are not reproduced here. |
| Explorer/editorial research, November 19–20 | Clean `/srv/workspaces/juangcarmona/productshape/sdd-explorer-research-20261119`, branch `codex/sdd-explorer-research-20261119`, `91a9bcb7cc1eb48abb6647d89f8c28c4489dd24a` | No added commits; generated research output lives in the editorial checkout below, not in new Explorer code. |
| Uncommitted SDD article and evidence | `/home/juan/.codex/worktrees/74130a0e-d612-4a94-90ad-b7e997d6bf71/jgcarmona.com/docs/editorial/plain-concepts/sdd-source-of-truth`; branch `draft/sdd-and-architecture-documentation`, head `5ab0e39c52203b1242294d7a46fcc38147daff08` | Today `article.md` remains modified; `proposals/`, `reviews/`, `exports/`, scripts and visuals remain untracked. `proposals/pdac-approach-2026-11-19/research-notes.md` and `research-receipt.json` preserve 39-artifact shop generation, 105 relationships, five current citations, browser/interaction captures and explicit limits. Word delivery is recorded; website publication is not established by these files. |
| Test-first workflow hypothesis in the same folder | `proposals/pdac-approach-2026-11-19/diagrams/06-behaviour-to-e2e.svg`, `07-product-to-qa-lifecycle.svg`, and receipt `authorClarification` | Rule → behaviour → cited-test traceability is reported as the author's existing use. Updating/running E2E tests before implementation as a complete workflow was still a hypothesis. The public shop contains no runnable shop application; these diagrams are not E2E execution evidence. |
| Raccord lifecycle pilot, November 15 | `/srv/workspaces/juangcarmona/raccord/invoice-lifecycle-pilot`, `feat/429-invoice-lifecycle-pilot`, `955e4c5`; PR #433 in earlier recovery | Pushed proposal with an explicit terminal, queryable removed state. Implementation, persistence/query tests and broad model review remained unfinished. Treat as a possible external domain-model fixture after access/permission review, not completed adoption evidence. |

Do not infer unfinished publication from a checkout name. Other retained ecosystem checkouts are on release/fix branches: site `5006a95` versus recorded local `origin/main` `657954d` (November 29 research guide publication); runner `18ffe1d` versus recorded `origin/main` `fa68428`; organization profile `84267cb` on `release/pdac-v030` versus recorded `origin/main` `e3e1f01`. Those local refs were inspected without fetching. The coordinating session independently verified current GitHub `main` through the connector: site `657954d35ec3dba6c394255a757a9266079861d9` (November 29, 06:57:56 UTC); runner `1b11d2de9a6a6d70c79bb5f14e7d86767ed0536d` (November 26, 23:18:03 UTC, PR #30); organization profile `6107ff0ecb73e20bd89f7839b1c55e8da669314c` (November 26, 23:19:14 UTC, PR #10). This confirms why old local origin refs cannot establish current GitHub state.

Core spec and ProductShape have no stashes in the inspected repositories. Some other repositories do: the retained personal-site repository has `stash@{0}` for an unrelated language-site task. No stash was applied. Several old `/tmp/pdac-v040-*` worktree registrations remain prunable and some source directories lack `.git`; the named research branches preserve the recoverable commits. Prunable does not authorize deletion.

## Sessions to reopen

| Session | Dates and discussion |
| --- | --- |
| Codex `01a21a12-8370-79f0-baf1-891287481819` | November 26–29, under `/home/juan/.codex/sessions/2026/11/26/rollout-2026-11-26T22-55-50-01a21a12-8370-79f0-baf1-891287481819.jsonl.zst`: release, formal initiative, failed comparisons, bridge, owner closure and article publication. |
| Codex `01a1d827-1eb4-7552-af2b-6690630391c8` | November 14: presales and content-bound direct acceptance alternatives. Freshly reread for this baseline. |
| Codex `01a1d4e3-886b-76f0-b255-89bc06eddfdd` | November 13–20: `/home/juan/.codex/archived_sessions/rollout-2026-11-13T12-30-43-01a1d4e3-886b-76f0-b255-89bc06eddfdd.jsonl.zst`; unpublished article, Explorer research and Word delivery. Current output files freshly inspected. |
| Claude `1c8533e5-e013-4374-b5c0-bdacbc744671` | November 12: `/home/juan/.claude/projects/-srv-repos-juangcarmona-productshape--claude-worktrees-snapshot-v2-explorer-9e5267/1c8533e5-e013-4374-b5c0-bdacbc744671.jsonl`; snapshot v2 and Business Lens. |
| Claude `e3d13147-29cd-4a50-ade5-094612826bfa` | November 12: `/home/juan/.claude/projects/-srv-repos-juangcarmona-productshape--claude-worktrees-pdac-explore-example-13f008/e3d13147-29cd-4a50-ade5-094612826bfa.jsonl`; examples, rename, phone redesign and releases. |
| Codex `01a1d81a-d2a3-7e31-8513-f69078b03334` | November 14–15 release correction and Lighthouse adoption; retained execution records `/srv/workspaces/juangcarmona/lighthouse-operations/643-644`, runs `43555538690`, `43580007914`. |
| Codex `01a24195-4d88-7553-9ad9-74024c0406c0` | December 4–9: archived `rollout-2026-12-04T15-03-53-01a24195-4d88-7553-9ad9-74024c0406c0.jsonl`; prerequisite enforcement and publication follow-through. |
| Codex `01a1c4f9-f933-7d63-9179-8c90c2099bc9` | Relevant continuation November 15 in archived `rollout-2026-11-10T10-21-19-01a1c4f9-f933-7d63-9179-8c90c2099bc9.jsonl.zst`: Raccord lifecycle decisions/pilot. |

The previous recovery supplied the session locators; not every complete session was reread during this bounded refresh. Claims refreshed today are identified above. No later spec/Explorer implementation appears in the inspected fetched main histories after November 29; that is a search result, not proof that no disconnected or inaccessible work exists.

## Why the PDD decision still matters

The owner did not decide that formal methods were useless. The initiative delivered a usable external integration but did not show that enlarging PDaC added enough value:

- The original comparative execution failed on transport; unknown observations cannot establish benefit or harm.
- The renewed comparison missed predeclared benefit thresholds. Legitimate refusal to invent approval, completed-case ceilings and missing human-effort measures prevented a general comparison.
- Existing Z3/cvc5/Dafny tooling demonstrated the proof capability; the conventional final-source control matched the bounded executable bridge. Equal SMT encodings by construction did not establish architectural novelty.
- A deliberately weakened ownership contract verified while all 922 checked executions contradicted intended ownership. A well-formed but incorrect source/formula binding survived. Mathematical validity did not establish fidelity or dependency completeness.
- Changes produced 18 and then 103 valid-input mismatches for old wrappers against new intent. Historical proof validity, byte freshness, current applicability and human acceptance remained distinct.
- Scale work #137 was deferred and adopter work #138 omitted, not passed. Fresh agent review was not independent human expert validation.

AEL is a separately authorized question. Reopening normative work would require a reproducible product-definition gap, a small counterexample showing why guidance/tooling or an external integration is inadequate, explicit semantics and migration consequences, and independent/adversarial review under existing RFC governance. It would not require repeating the failed PDD comparison, constructing another research platform, or preselecting a release number.
