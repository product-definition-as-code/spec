# Implementation bridge assurance review (#139)

Independent agent review, 2026-11-29. Reviewed implementation commit: `7c75b9638bfc0347f3fb90df9c2857b5bfb2d727`; subsequently inspected the checker-only correction `419f5b16033d01a60f079138afa6baea1bed2940` and provenance correction `c9e109c1968b501330f45e80d89842d00d78816c`. Model identity is unavailable/inherited in this reviewer session. The reviewer received no inherited author conversation history; the coordinator supplied the task, public evidence locations, and later disclosed the sequential-input concern and correction. No private evaluator files were read. This is another agent using the same provider, host and administrative environment, not independent infrastructure or human formal-methods expert validation. Verifier results, rather than reviewer opinion, discharge the stated mathematical obligations.

## Scope and authority

Read the approved research proposal, the existing `11-evolution/fixture`, `formal.py`, `experiment.py`, `12-mechanisms/governance.py`, shared `run.py`, and all four implementation-bridge files. Retrieved the actual [owner decision](https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7249844575) with `gh api repos/product-definition-as-code/spec/issues/comments/7249844575 --jq .body`. It permits this bounded bridge and narrowed assurance review; #137 is deferred, #138 omitted, #140 independent synthesis. It does not authorize normative work or a new cohort evaluation. No implementation, coordinator report, or remote state was modified by this reviewer.

## Findings, ordered by severity

### Medium: original negative-control total includes one out-of-policy sequential input; source correction resolves the path

At the reviewed core commit, `runtime_check.py` advances sequential inputs from actual outputs without checking the current interpretation's invariant. Original `run-1/implementation/old-after-domain-runtime.json` records first input `[2,0,0,0,7,0]` producing `[true,1,1,7]` from the old one-slot wrapper. This valid initial input already exposes the obsolete binding. The next input `[2,1,1,0,7,1]` violates the current two-slot invariant (`state == 1` requires `used >= 2`). Its expected output has `used == -1`, outside the claimed invariant. That second mismatch cannot count as an in-precondition current-policy sample.

The original 104 mismatches comprise 102 valid independent matrix cases, the first valid sequential mismatch, and that one unsupported sequential comparison. This does not overturn rejection of the old binding or positive implementation verification. Preserve 104 as the original observed total, qualify its interpretation, and use 103 for the corrected valid-input total. Correction `419f5b1` adds invariant checks before every call, stops chaining after an invalid output, carries the returned owner, and reconciles profiling counts with the actual trajectory length. Source inspection confirms it addresses this defect.

### Medium: shared source mutation contaminated the original independent reproduction; corrected isolation and provenance checks address the observed failure

The reviewer invoked the required command exactly once in a new output directory:

```sh
python3 docs/research/v0.4.0/experiments/13-implementation-bridge/bridge.py \
  --productshape /tmp/pdac-v040-productshape --tools /tmp/pdac-v040-tools \
  /tmp/pdac-v040-complete/reviewer-reproduction
```

It completed with process exit 0 and no retry. During its execution the coordinator changed the shared checkout from the reviewed core to correction `419f5b1`. The retained reproduction reports old-domain mismatch count 103 and final checker SHA-256 `ceeac9995f8539d691a013081239bdc63313decd5dd2e878c6b8fcfa64963906`; original `run-1` reports 104 and SHA-256 `86a4eb60d5546f4036b03b8198138de473c12547f509d5eead1d648a98d6b654`. Thus this successful execution is a mixed-revision reproduction, not a clean reproduction of either complete revision.

`bridge.py:104` hashes sources only at the end. Shared `run.py` hashes `.dfy`/`.smt2`/`.als` inputs, but not the Python checker invoked by runtime jobs. These receipts cannot recover exact checker bytes for every runtime command across this mutation. Retain `reviewer-reproduction` unchanged and do not describe it as a clean independent reproduction. This is an observed source-provenance limitation, not an observed proof or compiler failure. Correction `c9e109c` captures the seven driver/contract/checker input hashes before execution and checks equality at completion, along with the complete Dafny distribution. Source inspection confirms this detects the observed persistent mutation. It cannot detect a hostile transient alteration restored before completion; the host and administrator remain trusted. The corrective reviewer run uses a separate detached checkout to prevent the observed coordination error. No automatic rerun was attempted. The coordinator acknowledged the shared-checkout mutation as a coordination error and then explicitly authorized one corrective reproduction from an isolated detached checkout; that separate execution is documented below.

## Corrected coordinator run

Inspected the completed coordinator `run-2` without launching another reproduction. Its final checker hash equals correction `419f5b1`; raw verifier outputs still show two verified/zero errors for baseline, lead, domain, weak-frame and conventional control, and zero verified/two errors for the effect mutant. Positive counts remain 922/922/886 with zero mismatches; weak-frame remains 922 mismatches and old lead remains 18. Corrected old-domain execution has 883 calls, 103 mismatches and one sequential call. Independently checked every recorded matrix and sequence input in all seven runtime result files against the corresponding current-policy invariant, and reconciled each profiling count with its recorded case count. All passed. This supplies corrected coordinator evidence for the first finding; it does not convert the mixed independent run into a clean independent reproduction.

## Corrective clean independent reproduction

Following explicit coordinator authorization after disclosure of the contaminated attempt, ran exactly once from clean detached `/tmp/pdac-v040-complete/reviewer-source`, verified at `c9e109c1968b501330f45e80d89842d00d78816c` before and after execution:

```sh
python3 docs/research/v0.4.0/experiments/13-implementation-bridge/bridge.py \
  --productshape /tmp/pdac-v040-productshape --tools /tmp/pdac-v040-tools \
  /tmp/pdac-v040-complete/reviewer-clean
```

The command completed with exit 0, 68 retained job receipts, zero automatic retries, and unchanged source/tool pins. `/tmp/pdac-v040-complete/reviewer-clean/run-manifest.json` SHA-256 is `4db8581b10bb72eba62ff53d01c6c1a4ac6a1f09615ab16079f4ab0713a7748c`. Independently checked all seven recorded runtime result files: every input satisfies its current-policy invariant, profiling counts reconcile, and all matrix/sequence observations equal corrected coordinator `run-2`. Baseline/lead/domain positive counts are 922/922/886 with zero mismatches. Expected negatives are effect-mutant verification exit 4, weak-frame 922 mismatches, old lead 18, and old domain 103 over 883 calls with one sequential call. Dafny distribution pins equal `run-2`; every source pin matches the isolated checkout. `git bundle verify` reports a complete valid history with final revision `0e3875dd802a28ff539e3dd7ce6f23189b0fe533`.

Disposition: both medium findings are corrected for this isolated reproduced revision. The original 104-count result and mixed first reproduction remain retained and explicitly qualified. The correction does not erase those outcomes or provide hostile-host authentication. No further reproduction or automatic repair loop was performed.

## Checked correspondence and evidence

In original `run-1`, baseline and lead wrappers each verify two methods with zero errors and execute 922 calls to both generated `Current` and generated `Step`, with zero mismatches. The two-slot wrapper and conventional control each verify two methods and execute 886 calls to each with zero mismatches. The retained independent run reproduces those positive case outputs and sequences exactly; all Dafny distribution pins match the original run. This corroborates selected generated code execution under the supplied assumptions, not compiler correctness or universal runtime coverage.

Inspected generated `run-1/implementation/domain-bridge/booking-py/module_.py`: `Current` actually invokes `default__.Step(..., 2, 30, op)`, and `Step` performs the checked arithmetic and transitions. Profiling checks use the imported generated module's resolved file and count both methods. There is no replacement Python arithmetic path masquerading as compiled execution. The runtime evaluator is separately written public test code but shares the supplied interpretation and author's design; it is not held-out evidence of specification adequacy.

Raw original receipts establish the expected negatives: `logs/effect-mutant-verify.stdout` reports zero verified and two postcondition errors, exit 4; no unsafe mutant is compiled. `logs/weak-frame-verify.stdout` reports two verified and zero errors after ownership postconditions are removed, while its runtime receipt exits 1 with 922 ownership mismatches. `old-after-rule-runtime` exits 1 with 18 mismatches. Original old-domain results have the qualification above. Expected negative exits are explicitly asserted by the driver, rather than classified as verification passes. No job timeout or automatic retry was observed; raw containment receipts specify 30 seconds, 2 GiB, no swap and 64 tasks, with Dafny one core and 20-second verification limit.

Ran `git bundle verify /tmp/pdac-v040-complete/run-1/history.bundle`: the complete history is valid. For all three bridge stages, independently checked every declared product artifact pin against bytes at its archived product revision; all matched. Checked all generated-file pins against retained generated files; all matched. Archived evidence documents at each record revision cite the actual preceding product revision. Baseline, lead and domain record revisions are respectively `d67ece2b872951271cf7d5496a62da2912e8da32`, `7d3ce68a2b96e20ad2ce12c8ede8485abe57604c`, and `0e3875dd802a28ff539e3dd7ce6f23189b0fe533`.

The supplied interpretation accurately covers the selected booking slice: mathematical integers, positive capacity/footprint, bounded aggregate use, explicit state/operation mapping, inclusive nonnegative lead, exact slot effects, ownership preservation and terminal refusal. Domain changes revise TERM-A, SB-A and the explicit one-slot UC/LC statements together. The authority manifest, exact proposed-byte receipts and explicit unchanged-neighbor reasons are synthetic fixture inputs permitted by the owner decision, not human product acceptance or solver-derived semantic judgments. ProductShape supplies structural/change gates, not semantic approval.

The optional evidence uses the closed released envelope with `level: domain`, SB-A citation and provider revision. Contract/tool/assumption metadata stays external. Direct evidence citation freshness cannot independently establish applicability through BR-A or TERM-A; the external manifest and old-wrapper probes expose that boundary. Hashes and Git receipts provide local consistency, not authenticated execution against a hostile administrator. The identical conventional formal-tooling control supports the limited conclusion that PDaC adds governed anchors here while Dafny supplies proof power; it measures no net comparative advantage.

## Remaining limitations

No high-severity implementation/contract mismatch was found in the reviewed slice. The two medium findings constrain the original negative-count and first reproduction claims; the explicitly authorized clean reproduction verifies their corrected disposition at `c9e109c`. Proofs remain conditional on handwritten interpretation, invariant and valid operations; generated Python does not enforce these preconditions. Identity/authorization authenticity, concurrency, persistence, clock behavior, deployment, maintenance benefit and human intent adequacy remain outside this evidence. This review supports no normative extension, general product-correctness claim, or H0/cohort conclusion.
