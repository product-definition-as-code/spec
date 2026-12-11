# Independent review: companion bindings and acceptance simulation

2026-12-11. Reviewed reports [06](06-companion.md) and [07](07-acceptance-simulation.md), their executable implementations and independently replayed results. The reviewer did not author either experiment. No production code, released contract, actual acceptance or remote Git operation was performed by this review. Fixture Git activity belongs to newly created disposable research copies.

## Result

No unresolved blocker remains **within the stated disposable research scope** after two simulator defects were corrected. The results support keeping the two experiments as non-normative evidence. They do not establish correct PDaC–AEL correspondence, authenticated acceptance, production readiness, usability improvement or a reason to release PDaC v0.4.0.

The useful negative conclusions survived independent execution: two semantically wrong mappings pass mechanical checks; forged local owner assertions pass the simulator; a forged validation result can also pass its local interface. Those are evidence about the trust boundary, not capabilities to import into production.

## Companion experiment

I executed `experiments/companion/run.py` against the pinned CLI 0.26.1, published core 0.28.0 and verified native AEL 0.1.0, with a separate output directory. The independent replay reproduced **39 commands and seven association cases**, with all expected outcomes. Setup commands are not independent semantic trials. The final replay includes the author’s explicit human-written mapping role, so the shipping negative is judged against the declared refund eligibility-window/clock-origin purpose rather than claiming shipping can never be useful context. Full copied output is under [companion-replay](../experiments/review/followup/companion-replay-final/); its [summary](../experiments/review/followup/companion-replay-final/results.json) records the separate disposable workspace and exact case statuses.

| Independent observation | Narrow conclusion |
| --- | --- |
| Baseline citations current, keys exact and local snapshots clean/pinned | These input identities agree. The association has not been semantically reviewed by a machine |
| Refund-rule mapping with intended eligibility-window/clock-origin role mapped to shipping requirement still passes | Well-formed endpoints do not establish correct correspondence |
| Thirty days from delivery changed to payment still passes | Even a close, plausible mapping can differ in product meaning while declarations validate |
| Missing entity and alias-only old key fail; explicit renamed-key repair passes | Exact-key inventory catches these specific identity conditions; alias policy is a research choice, not an AEL rule |
| Product-rule edit produces the same stale citation status in manifest and ordinary cited document | Existing PDaC citations already provide that product freshness mechanism |
| Plain document's AEL prose is not parsed as an AEL reference | The manifest adds a custom endpoint inventory; it has not demonstrated semantic or measured engineering value |

Additional independently executed [adverse checks](../experiments/review/followup/companion-adverse-final.json):

- A manifest with forged upstream repository/revision labels still returns `mechanicallyConsistent: true`, **and explicitly reports `originClaimsAuthenticated: false`**. This confirms that the adapter checks clean local snapshot pins, not authenticated remote provenance. Report 06 correctly states that boundary; source labels must never become a trust badge.
- An empty bindings list is refused (exit 2), avoiding a vacuous positive with no examined association.
- Tampering with a generated graph edge is refused (exit 2) before output because the supplied graph differs from fresh compiler output; restoring the graph restores the expected result.

The driver additionally checks the known input-tree and native-binary hashes. Those checks protect this reproducible fixture from accidental substitution. They do not turn an arbitrary caller-authored manifest into an attestation system. Snapshot commits are synthetic fixture history; they are not published application revisions or accepted Product Changes.

No new interchange contract or bidirectional converter follows from this experiment. Plain cited supporting documentation remains a serious simpler alternative. A real task must show whether an automated endpoint inventory prevents a missed-link or review failure worth its maintenance policy.

## Acceptance simulation

I replayed the program in a separately copied directory so the author's results were not overwritten. The final replay reproduced **four actual CLI validations and twelve state cases**. The baseline, candidate and changed-after-review model copies structurally validate; the deliberately unsupported artifact type fails. These are baseline-model validation cases, **not Product Change overlay/apply, impact-accounting, lifecycle ratchet or reviewed-merge acceptance tests**.

The candidate is a labelled rationale clarification in the public Shop v1alpha1 model. The simulator binds research tree fingerprints to synthetic state tokens and asserted identities. It neither writes canonical product files nor produces real authenticated acceptance.

### Actual defects found and corrected

The initial implementation held mutable objects by reference. Independent [before-fix evidence](../experiments/review/followup/acceptance-before.json) demonstrates both problems:

1. Mutating the original review dictionary after recording changed the stored request payload. Reusing the request ID for that altered review incorrectly returned a replay instead of a content-conflict denial.
2. Mutating the returned receipt changed the simulator's stored receipt, so later replay could report a forged candidate that differed from the recorded state.

The author changed retained request identity to canonical JSON values and copies stored/returned receipts. Two regression cases were added. My [independent final replay](../experiments/review/followup/acceptance-after.json) directly repeats the original counterexamples: the altered review is now denied without another write, and caller receipt mutation cannot corrupt the replay. These fixes qualify the bounded in-memory behavior only; serializing Python request values does not establish a normative canonical acceptance digest.

### Trust and transaction limits verified

- The author's forged-owner case deliberately records a simulated state. A caller-supplied identity string and true flag provide no authentication or authorization.
- I separately passed a forged success result for a model whose **actual CLI validation exits 1**. The simulator records it because its interface consumes local assertions. [Receipt](../experiments/review/followup/acceptance-assertion-boundary.json) preserves the failing CLI output and the accepted forged assertion. This is consistent with the code's explicitly stated limitation; a production host must obtain trusted validation evidence and decision identity itself.
- Changed-content/base and stale-validation checks demonstrate particular state comparisons in a single process. They do not prove crash safety, atomic persistence, multi-process concurrency control, credential revocation handling, exact resulting Git state or exactly-once external effects.
- Retry returns a historical receipt. It does not assert that a newly edited directory is accepted, or that the historical candidate remains the current canonical definition after later decisions.
- Structural validity cannot establish owner intent, complete evidence or semantic correctness. Neither simulator nor checks replace explicit review of product rationale and consequences.

Current reviewed-merge acceptance remains authoritative. Sharing an existing implementation PR is already possible without changing the normative acceptance mechanism. A future interaction that **replaces reviewed-merge acceptance** would require an explicit normative proposal, a trusted host/identity/transaction design, the existing Product Change/apply safeguards and measured stakeholder benefit. A product-focused review interface retaining a conforming reviewed merge can be assessed under the present method; ProductShape’s separate UI constraints and any production scope still need their own product decisions. This experiment supplies none of those approvals.

## Scope and next decision

The follow-ups are small, executable investigations rather than a new research platform. Negative results are preserved, and final report language matches observed limits. They improve the evidence for **not** assuming that integrity implies meaning or that a receipt implies authority.

The next informative step is a real, bounded review task: compare ordinary cited engineering context with the optional companion inventory, or a product-focused shared PR with a clearly simulated workshop review. Observe misunderstandings and missed decisions before selecting an integration format or acceptance redesign. No production or normative change is recommended by this review alone.
