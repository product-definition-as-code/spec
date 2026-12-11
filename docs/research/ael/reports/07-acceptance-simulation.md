# Content-bound acceptance: disposable simulation

2026-12-11. Follow-up [#167](https://github.com/product-definition-as-code/spec/issues/167), opportunity O7 / methodology B-06. Research only: no Product Definition was accepted, no Product Change applied, no Git ref changed and no identity or permission system implemented. This experiment does not conformingly replace reviewed-merge acceptance.

## Question and recovered constraints

Could a non-PR interaction make an explicit product decision while preserving which content and base the person reviewed? The November 14 discussion retained two options: share an existing implementation PR, or investigate direct human acceptance of exact reviewed content/base. It rejected automatic acceptance of “small” changes, retroactive Product Changes and multiple concurrent official definitions. The exact discussion is Codex session `01a1d827-1eb4-7552-af2b-6690630391c8`, `/home/juan/.codex/sessions/2026/11/14/rollout-2026-11-14T03-43-24-01a1d827-1eb4-7552-af2b-6690630391c8.jsonl.zst`, final adversarial response at line 341, `2026-11-14T04:19:51.397Z`.

The existing [acceptance contract](../../../../spec/product-changes.md#acceptance) remains authoritative: a human reviews/merges the applied model and archived change; apply cannot accept, commit or merge. Sharing one implementation PR already fits the current method. An interface that still performs the existing human-reviewed merge (or host equivalent) can be explored within the current workflow. Acceptance without that reviewed-merge boundary requires its own approved normative decision; neither this simulation nor AEL `--yes` supplies one.

## Small executable experiment

[`run.py`](../experiments/acceptance-simulation/run.py) copies the public Shop model and config into temporary directories, invokes the actual published CLI, and runs an in-memory state simulator. It does not create an alternate product engine, service, database, authentication adapter or research framework. To reproduce with the already installed exact CLI:

```sh
python3 docs/research/ael/experiments/acceptance-simulation/run.py \
  /tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js
```

Inputs are ProductShape source `73206cd3f530ead361e73221e17f50f5126f1cce`, public `examples/shop` copied by the Explorer experiment, CLI 0.26.1. The source compiled graph has 39 artifacts/105 edges, SHA-256 `3d2478d3d72606c6589ed2a734ac148fb6b427033f484434c1f16d918d88a794`. Shop selects **v1alpha1**; this is not a v1alpha2 Product Change/apply experiment. The candidate adds a clearly labelled research clarification to the refund rule rationale while retaining its thirty-day rule. The invalid candidate uses an unsupported artifact type.

The simulator binds a review to a **synthetic base token**, an LF-normalized model/config tree fingerprint and an asserted principal. The tree fingerprint is a research format, not a normative PDaC digest, Git revision or signed approval. Source revision, artifact digests, graph hash and synthetic state tokens remain different values. Including config prevents an unnoticed warning-policy change from reusing a review. Validation is associated with the same candidate fingerprint; reading a previous exit code cannot validate different content. No LLM is used in this experiment.

Four CLI runs establish the observed input conditions: baseline, candidate and changed-after-review copy each return zero errors/warnings across 39 artifacts; invalid copy returns six errors including PRODUCT003/007. These checks do not establish that the revised rationale is semantically correct, approved or complete. Full stdout/stderr and the twelve asserted case outcomes are retained in [results.json](../experiments/acceptance-simulation/results.json).

| Case | Observed simulated result | What it establishes, narrowly |
| --- | --- | --- |
| Exact reviewed content/base | Records one simulated state and receipt | The supplied state ordering can retain a particular review association. It is not owner acceptance. |
| Content changed after review | Denied, zero writes | Even a structurally valid new candidate cannot reuse the old content association. |
| Concurrent base change | Denied, zero writes | A changed synthetic state token invalidates that review. It does not prove process-level concurrency control. |
| Invalid candidate | Denied, zero writes | Actual failing CLI result is honored for its associated candidate. No apply/impact gate is exercised. |
| Validation result for different content | Denied, zero writes | Old passing validation cannot be substituted for an invalid candidate's result within this runner. |
| Lost response and retry | Returns identical historical receipt, total writes remains one | In-memory idempotency works when the first update/receipt survived. It does not prove crash durability or exactly-once external effects. |
| Same request ID, different review payload | Denied, no additional write | Retry identity cannot silently be reused for a different candidate/base. |
| Caller mutates the original review dictionary | Denied, no additional write | Request identity retains serialized values rather than a mutable caller-owned reference. |
| Caller mutates the returned receipt | Replay retains the original stored candidate, total writes remains one | Returned dictionaries cannot corrupt the simulator's retained receipt. |
| Actor asserts unauthenticated status | Denied, zero writes | A supplied false flag is checked; no actual authentication occurred. |
| Asserted identity outside permitted set | Denied, zero writes | A supplied local identity string is checked; no permission authority was consulted. |
| Actor forges the permitted local assertion | Records one simulated state | **Deliberate security negative:** anyone who can supply the owner string and true flag passes. Local assertion is not identity/authentication/authorization. |

Independent adversarial review found two actual defects in the initial simulator: retaining the review dictionary by reference allowed later caller mutation to change recorded request identity, and returning the stored receipt directly allowed caller mutation to corrupt future replay. [Before-fix evidence](../experiments/review/followup/acceptance-before.json) is preserved. The simulator now serializes request values and copies stored/returned receipts; two regression cases were added and all twelve pass. The independent [final replay](../experiments/review/followup/acceptance-after.json) reproduced the twelve cases and directly confirmed both mutation counterexamples are corrected. These corrections support only the limited in-memory behavior, not durable transactions or an authenticated acceptance mechanism.

A replay reports the earlier recorded result; it does not assert that a newly edited working directory is now accepted. Reconstructing current authority would require consulting the real canonical state. The runner retains no durable acceptance state after exit.

## Existing shared PR versus proposed interaction

This is a sequence comparison, not a measured ergonomics experiment. There were no participants, clicks, PR operations or timing comparison.

| Concern | Existing shared implementation PR | Hypothetical direct interaction |
| --- | --- | --- |
| Drafting | A coherent Product Change can evolve across conversations and accompany code in one PR | Same explicit proposal and product rationale should remain; the interaction may conceal file ceremony without removing the record |
| Review content | Reviewer needs applied product diff, rationale, open questions and impact alongside the implementation diff | A product-focused review surface needs the same information, bound to exact candidate/base; a meeting transcript alone is not acceptance |
| Structural checks | Existing validation/apply and CI contracts, configured warning policy and human review apply | Real alternative would need equivalent existing product checks; this simulator only invokes baseline structural validation |
| Decision authority | Reviewed merge is the current normative acceptance mechanism; repository protection/review rules govern it | A real trusted host would need to authenticate/authorize the decision and record exact resulting Git state; local flags/receipts are insufficient |
| Concurrent work | Review freshness, merge conflicts and product baseline/apply checks remain relevant | A stale base must invalidate or reconcile the review; removing a PR does not remove conflicting intent |
| Interrupted response | Git/hosting state and operation identifiers can establish what actually merged | A real transaction must retain the change, canonical state and decision record consistently; the in-memory replay is only a protocol sketch |
| Independent product timing | Product can use a separate PR when acceptance should precede delivery | A workshop-oriented interaction might help stakeholders outside Git, but gains and maintenance cost are unmeasured |

The simpler next improvement may be a clearer product-review dossier within the PR teams already need. It avoids a normative change and addresses the known risk of a product decision being buried among code changes. A direct interaction remains worth investigating for discovery/presales, where the stakeholder may never work in PRs; this simulation neither demonstrates its user benefit nor dismisses it.

## Unanswered questions and decision boundary

- Can an actual stakeholder understand the before/after behavior, governing rules and unresolved questions without opening every source file? Would that review work equally well in the existing PR?
- What identity system and role policy already exist in the intended host? Who can make which product decisions? A YAML identity field or chat statement is not the answer.
- How would a trusted host bind its real decision to both the exact reviewed candidate and resulting canonical Git commit, while retaining Product Change rationale/history and current apply/impact safeguards?
- What happens if persistence partially succeeds, the branch moves while validation runs, credentials are revoked, or the receipt is retried after a later accepted change? In-memory state sequencing does not qualify those failures.
- What must be visible to the person: changed content, alternatives, impact dispositions, evidence freshness, outstanding questions or acceptance scope? A shorter interaction could still create more cognitive work.
- Which existing v0.3 review guarantees could be expressed independently of the PR mechanism without weakening them, and what is merely convenient host behavior? This needs an explicit RFC if the evidence supports it.

**Current result:** the small simulation makes content/base/validation association and idempotent retry questions concrete, and deliberately demonstrates why local principal assertions provide no authority. It does not establish a safe real acceptance mechanism, reduced friction or a reason to modify PDaC. Keep current reviewed-merge semantics. Compare a product-focused shared-PR review with a clearly simulated workshop review before selecting a normative proposal. No new release or automatic follow-up is implied.
