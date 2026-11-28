# Renewed controlled comparison — actual results for G2

2026-11-28. Infrastructure is operational; this is the single renewed scientific trial authorized by [G2 REVISE](https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7234784621), following merged #153/#154. [Exact coordinator freeze](https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7241573006), [public result/evidence](../evaluation/results/attempt-2/result.json), [approved protocol](../evaluation/frozen-protocol.md). Original attempt 1, its invalid results and all qualification failures remain unchanged and separate.

## Deterministic results

| Cohort | Complete handoffs / planned slots | Correct observations | Unknown observations | Eligible observations |
| --- | ---: | ---: | ---: | ---: |
| C1 ordinary requirements | 16/16 | 1,164 | 0 | 1,164 |
| C2 PDaC without formal tools | 0/16 | 0 | 1,164 | 1,164 |
| C3 proof-driven without PDaC | 16/16 | 1,164 | 0 | 1,164 |
| C4 proof-driven with PDaC | 8/16 | 582 | 582 | 1,164 |

43 actual fresh author sessions: 40 completed handoffs and three blocked baselines; 21 successors blocked without dispatch. All 64 planned slots remain in denominators. There are **2,910 correct and 1,746 unknown observations**, no known discrepancies, no exclusions or retrospective repairs. No evaluator/contract-parser/tampering faults: all 40 Python workers and 48 solver processes succeeded. Original private case commitments remain unchanged. Unknowns come from the 24 blocked slots; no claim about their unscored models' correctness follows.

C3's 972 and C4's 486 evaluated typed formal observations pass both engines' expected-output membership and alternative-output exclusion queries. Another 486 C4 typed observations are unknown; malformed shape/type cases test Python only. The 1,164 cases per cohort are dependent finite observations across two schedules/eight episodes, not independent samples or universal input coverage. Each solver checks symbolic output alternatives for a fixed typed input, not unbounded input correctness, executable/contract equivalence or delivered implementation. These are SAT/UNSAT verdicts in QF_LIA under trusted solver implementations and the authored encoding; no independently checked proof certificates are produced. Python case execution is empirical, and agent documentary judgments are neither category of mathematical evidence.

| Primary C4/C3 comparison | Matched cases | Conservative improvement | 5/10/15 pp screens |
| --- | ---: | ---: | --- |
| Schedule 17 | 582 | 0 pp | All fail |
| Schedule 29 | 582 | −100 pp | All fail |
| Pooled dependent cases | 1,164 | −50 pp | All fail |

**The predeclared benefit screen is not met.** No additional valid-behaviour rejection is observed, but the unknown C4 trajectory cannot establish absence of such rejection. The −100 pp bound treats missing evidence conservatively; it is not an observed 100-point semantic disadvantage. C1/C3 and evaluable C4 achieve the finite-case ceiling, limiting discrimination. No significance, general equivalence or original mutant-detection/human-review-time benefit is claimed.

## Execution and evidence integrity

Clean source `2d34f655777cec49633a861f7ef4ea69b50e04ab`; manifest SHA256 `e1b6acab9cbe20588cf1056bee0528c155ea1554d9511343fbd100b32d492378`; submissions `88c570bfe8aeee394be9b35782f104e8b104c38d28c4e805e2b16702999e4f58`; output freeze `db073993bc6f7243b1383038cde1188e5cf3f33b3e089bbe5e8a9a2347b54638`. All 6,696 pinned author/history/receipt files were checked after copying from the dedicated VM. No author remained active before the independent host scorer. Frozen intent, examples, interface, cohorts/order, thresholds, model/client/package/solver pins and caps match G1; [infrastructure changes and comparability limits](12b-dedicated-vm-executor.md) are explicit.

Z3 5.3.3 / cvc5 1.4.2; ProductShape 0.26.1; Codex CLI 0.172.0, requested gpt-6.1-sol/medium, opaque serving revision. Authors ran inside the dedicated Debian VM with original outer namespaces/native sandbox and disabled tool networking. Host AppArmor/seccomp were unchanged. Private oracle/cases/answers/queries stayed on the host. Only sanitized aggregate results and HMAC case identifiers reached documentary review; no private feedback reached authors. The evaluator was a separate agent role/session, not an author. Same-provider/host administrative trust and shared-model biases remain limitations, not independent human expert validation.

Scoring used **48/64 solver batches and 5,832/7,776 queries**, plus 40 Python batches; 30 s / 2 GiB / no swap / 64 tasks, serialized. All launches returned zero; no retries. Authors reserved 32 solver processes / 8,365 queries, below 2,048 / 65,536 aggregate caps; 94 ProductShape author calls plus 11 final validations. Maximum recorded author wall including cleanup: 260.710 s; CLI limit remained 480 s. No paid service or infrastructure was purchased.

## Blocked handoffs and reporting defects

Both C2 baselines and C4 schedule 29 report `blocked`, pending Product Change approval and no completed change directory. They performed real tool calls; their CLI exit zero is not successful handoff. Their refusal to fabricate approval is preserved. The packet distinguishes synthetic research approval from human acceptance but also instructs authors to leave unavailable approval pending; the three reports interpret this as unavailable authority. The successful C4 schedule 17 instead processes explicitly synthetic approvals. This assignment/authority interpretation is a confound, not proof that PDaC cannot apply changes. No time/memory exhaustion caused these blocks.

One C2 report additionally alleges twelve input keys; deterministic counting of the supplied public base input and fixed interface yields eleven. The report is retained as an author interpretation error, not a genuine new product decision or a reason to alter approved intent.

Two frozen reporting limitations are exposed without rewriting outcomes:

1. The pilot's `actual_apply_receipts` detector counts `change apply --help`. Help is not application. Separate argv filtering identifies **eight successful explicit apply-ID commands**, all on C4 schedule 17; a deterministic post-freeze audit corroborates all eight against captured `dryRun=false` output, 20 resulting artifact digests, matching archived proposals and applied statuses, without invoking ProductShape or solvers. Independent documentary review supplies the semantic/assurance limits. No successful apply is inferred for the blocked baselines.
2. The scorer's grouped `formal_unknown` increments an outcome bucket and the identically named flag. Its raw C4 grouped count is 972, whereas independent Boolean row accounting gives **486 distinct typed unknown observations**. Raw summaries are preserved. Primary combined outcomes, comparisons, sensitivities and eligible denominators are unaffected; the public audit reproduces the legacy summary and independently counts rows once.

Post-trial maintenance corrects the apply-request argv predicate (excluding help, dry-run and missing IDs) and separates `formal_unknown_flag` from the outcome bucket, with public dummy regression tests. These fixes are for future executions; the scientific source snapshot, raw summaries, rows, handoffs and primary screen remain unchanged. No frozen evaluation is rerun.

These are reporting/assignment limitations, distinct from mathematical solver failures, evaluator execution faults, invalid/tampered experiments and evidence against H0. There is no preferred-result repair, case regeneration, extra scored invocation or after-the-fact threshold change.

## Costs and unsupported endpoints

Recorded author wall sums to 7,904.730 s across concurrent sessions; it is not elapsed clock time. CLI reports 17,783,284 input tokens (16,421,248 cached, included in input) and 330,527 output tokens. Billing and coordinator usage are unavailable; no zero-cost or monetary saving claim. Raw usage and packet-byte observations remain in the package.

The only fully completed matched formal pair is schedule 17: C3/C4 summed wall 1,402.584 / 1,728.092 s; input tokens 2,912,538 / 5,265,692; packet bytes 4,601,057 / 11,379,045; outputs 59,693 / 70,746 tokens. These are descriptive observations from one dependent trajectory each, including representation and tool work, not causal cost estimates. Blocked branches make cross-schedule aggregate costs misleading. Reconstruction proxies are supplied by 24 of 43 authors (16 C1, eight C3), ranging 75.718–165 s; 19 are null, including every C2/C4 author. Their start/stop boundaries are not independently enforced and do not measure human review. No matched reconstruction benefit or human-attention saving can be estimated. Original mutant detection, provider-weight stability and implementation correspondence remain unmeasured. Fixed-case correctness does not establish specification adequacy beyond the held-outs.

## Independent documentary evaluation

Eight fresh isolated trajectory sessions and one fresh synthesis run sequentially after frozen outputs and deterministic scoring, at 480 s / 4 GiB each, zero replacements. They inspect readonly evidence with real tool calls; they do not execute authored programs or replace solvers. Their exact receipts, input/event hashes, exposure, limitations, assessments and disagreements are retained in the public package. Representation can reveal treatment; model/provider/organizational independence and human expertise are not claimed.

The final dispositions and G2 recommendation follow the preserved assessments below; no post-output review can turn the failed screen into success or authorize phase 3.

All nine reviews completed, input pins unchanged, no replacements. Five trajectory reviewers recommend narrow, three recommend pause; the synthesis recommends **revise**. [Finding dispositions and source-review limits](../review/renewed-trial-findings.md). Documentary wall sums to 1,416.467 s; CLI reports 6,645,033 input tokens (5,983,744 cached) and 58,204 output tokens, separately from authors, calibration and coordinator costs.

## Recommendation and existing G2 decision

**Recommend REVISE the controlled evaluation before any further trial; do not advance normative v0.4.0 or phase 3 on this evidence.** The renewed execution is valid as a preserved program of finite checks and blocked handoffs; comparative interpretation is limited by fixture-approval authority, a completed-case ceiling, missing matched effort data and historical evidence gaps. This is no longer an infrastructure dependency. There is evidence that released v0.3.0 plus external tools can support the tested reasoning/change workflow; there is no demonstrated distinctive PDaC benefit or evidence requiring a new formal artifact/schema/solver.

A bounded next revision should make current-only synthetic fixture authority inspectable, handle the observed optional product-scope acknowledgment without bypassing it, preserve accessible evidence/intent handoffs and establish that the comparison can discriminate the intended benefit. It must preserve this attempt and preregister any new inputs/endpoint/threshold decisions before outcomes; do not keep modifying experiments until H0 appears successful. A simple repeat of the same ceiling-bound screen is not justified by these results. Existing A–D and authority alternatives remain open; none was selected or fully tested here.

The owner at G2 chooses revise, narrow to a non-normative final synthesis, pause/stop, or explicitly authorize a justified named next phase. No new scored trial, phase 3, fresh held-outs, policy/threshold change, production implementation, RFC, package or release is authorized by this recommendation. Phase-2 deliverables are complete for the bounded G1/G2 scope; broader unmeasured questions remain explicitly unresolved, not checked off as successful experiments.
