# External PDaC–AEL companion bindings: bounded experiment

2026-12-11. Non-normative follow-up for [ProductShape #335](https://github.com/juangcarmona/productshape/issues/335), opportunity O8 / B-05. No new ontology, production API, acceptance path or interchange contract is proposed by this experiment.

## Result

Existing APIs can check product citation freshness and inspect current AEL entities. A small research adapter can combine those observations with explicit local snapshot pins and exact entity-key lookup. **Those checks do not establish that the association means what its author intended.** Both an obviously wrong association and a subtler timing mismatch pass all implemented integrity checks.

Plain cited Markdown detects the same product citation staleness without introducing a companion manifest. The manifest adds an executable exact-key/revision inventory, but no measured engineering or user benefit has been demonstrated. Keep plain cited supporting documents as the simpler default while a real task determines whether the extra inventory earns its maintenance cost.

## Inputs and provenance

- Actual compiled ProductShape shop example: `UC-REQUEST-REFUND`, governed by `BR-REFUND-001`. Source is [ProductShape `73206cd3f530ead361e73221e17f50f5126f1cce`, `examples/shop`](https://github.com/juangcarmona/productshape/tree/73206cd3f530ead361e73221e17f50f5126f1cce/examples/shop), serialization `v1alpha1`. The selected canonical model is unchanged from the adjacent Explorer compilation. The original source/config tree fingerprint is `b0216ad45f5183978cf467cc505cc3a53dffa3f7624f85d26eaaeafec2b3c75c`; replay refuses a different source tree while retaining this origin claim.
- Product citation digests: UC `sha256:96b074c6b503d89b9f8d64843f47bdf03fc11cd9218c7e32f2896ede7a932dd6`; BR `sha256:b1ae4e4cbc6a19a762a5de5b9e2a46a9acb8e48f5cc7161b8456fa7135bfd2e9`. These come from actual compiled output, not invented sample digests.
- ProductShape CLI `0.26.1` and core `0.28.0`, reused from the isolated tooling experiments. The adapter uses published `openRepository`, `validateBaseline`, `blockingDiagnostics`, `buildGraphJson`, `verifyCitations` and `parseCitations`.
- Verified native AEL `0.1.0`, binary SHA-256 `709d3c3a6ba1678d7a7762e184a416e9dfdbe69ab4e82b37322315ca87039bc5`, npm source `d16d340e9c676514f8e6a0140ebd9c928a95c106`. Replay checks this executable hash. See [AEL provenance](../experiments/ael-cli/raw/provenance.json).
- The AEL refund slice reuses the earlier [greenfield experiment](../experiments/ael-cli/raw/qualification/52-greenfield-no-implementation-strict.json). That slice originally described thirty days from payment. This experiment's baseline deliberately aligns it to the actual product rule's delivery event, then restores payment as an adverse case. An unrelated shipping requirement/component is added for the obvious wrong-association case. These are isolated research declarations, with no implementation or test evidence.

The [baseline research manifest](../experiments/companion/raw/qualification/baseline-manifest.json) contains product citations, explicit AEL `(kind,id)` keys, origin metadata and exact commits for the two local research snapshots. Their commits are synthetic fixture history, not accepted product changes or published AEL application revisions. Every adverse mutation occurs in fresh temporary copies, retained at the path recorded in [results](../experiments/companion/raw/qualification/results.json).

## Mechanisms actually checked

[`check.mjs`](../experiments/companion/check.mjs) validates the copied product source through the published core and refuses a supplied graph that differs from recompilation. It runs native AEL strict/depth validation, enumerates entities, verifies each product citation through the published citation API, and checks exact entity keys. It additionally compares observed local Git HEAD and clean status with the manifest's local snapshot pins.

The manifest is a research input object, **not a new normative PDaC citation carrier**. Its citation records are passed directly into the existing API. The simpler Markdown document separately carries normal `pdac:cite` comments, parsed and verified by the published carrier parser. Neither adapter fabricates a new conformance diagnostic.

The output calls a result `mechanicallyConsistent` only in this restricted sense. It always reports semantic correspondence as unassessed. Upstream origin repository/revision labels are explicitly `sourceIdentityClaims`, with `originClaimsAuthenticated: false`; matching a local commit does not authenticate a remote origin, a person, a reviewer or a release. The replay driver separately constrains its fixed known source fixture and binary, but is not an attestation system.

Exact-key handling is an experimental binding policy, not an AEL rule. AEL itself can resolve a historical alias. Here an alias-only match is surfaced for explicit review instead of silently rewriting a stored association to a new canonical key.

## Executed cases

The canonical [receipt](../experiments/companion/raw/qualification/results.json) records seven association cases and 39 total command records, including Git setup, commits and compilation. All expected outcomes were observed. Setup commands are not independent trials.

| Case | Product citations | AEL / snapshot outcome | Interpretation |
| --- | --- | --- | --- |
| Baseline association | Both current | Exact keys; clean pinned revisions; passes | Establishes inspectable current inputs, not semantic validity |
| Bind refund rule to `requirement.shipping_window` | Both current | Both exact keys and revisions still pass | A well-formed association can concern the wrong capability |
| Bind to nonexistent requirement | Both current | Exact key missing; fails | Missing target is mechanically detectable |
| Change refund rule from 30 to 14 days in the copy and recompile | UC current, BR stale | Local product revision also differs; fails | Published citation API detects content drift; revision check is an additional adapter observation |
| Rename AEL requirement with old name retained as alias | Both current | Updated revision pin, but old exact key is alias-only; fails | Native alias lookup succeeds; experiment requires an explicit association decision |
| Explicitly update mapping to the renamed canonical key | Both current | Exact new key and updated revision pass | Demonstrates a visible repair, not automatic semantic approval |
| Change AEL rule from thirty days after delivery to thirty days after payment | Both current | Pins updated; exact key and AEL strict/depth check pass | Different clock origins survive every integrity check; correspondence needs review |

The plain cited document reports the same current/stale product statuses as the manifest-based probe in every case. Its AEL names/revision are ordinary supporting prose: ProductShape's citation parser does not verify those references. An ordinary document can still pin them for a reviewer using native AEL inspection. A future link checker could add that limited lookup without establishing the need for a new integration format.

Each binding carries a human-written intended role. For the Business Rule, that role is locating an engineering claim about the refund eligibility window and its clock origin. The shipping association is adverse against that declared role; this does not assert that shipping can never provide relevant refund context. The known wrong cases are recorded as adverse observations, never as successful semantic mappings. No test suite or runtime implementation was exercised in this companion experiment. AEL validates declarations and their structural relationships here; it does not implement a refund service.

## Simpler counterproposal and remaining value hypothesis

| Need | Plain cited supporting document | Research manifest plus adapter |
| --- | --- | --- |
| Detect changed canonical product content | Existing citation parser/verifier | Same existing citation verifier |
| Preserve explanatory association and uncertainty | Normal prose and exact product citations | Relation label and supplied metadata; explanation still needs prose |
| Inventory exact AEL keys and local revisions automatically | No AEL-specific automation in this comparison | Small custom lookup/pin checks, including explicit alias-only handling |
| Establish correct correspondence or complete coverage | Requires semantic review | Requires the same semantic review |
| Establish source legitimacy, authorized acceptance or runtime correctness | Not established | Not established |
| Added maintenance | Existing document conventions | Additional field, rename, revision and compatibility policies if promoted |

The remaining hypothesis is that automatic cross-model inventory reduces missed links or review effort enough to justify those extra policies. This experiment does not measure that. It also does not establish that all product obligations should have AEL counterparts: engineering context may be legitimately absent, shared or differently decomposed.

A sensible next test is one real change task with a cited architecture/engineering document, then compare whether the narrow machine inventory prevents an observed failure the document plus existing tools misses. Preserve the same wrong-association counterexamples. Do not start a bidirectional converter or general binding platform first. No normative release, new PDaC artifact kind or production integration is justified by these results alone.
