# Post-trial reporting software review — 2026-11-28 UTC

Decision: no material defect found in the focused reporting corrections. They are prospective software fixes and reporting clarification; they do not establish that old trial readiness receipts were correct or authorize changing frozen classifications, rows or outputs.

Reviewer: `/root/executor_security_review`, an agent reviewing source and public software evidence. This is separate from the nine frozen documentary sessions and is not a human audit, fresh trial or mathematical verification. I was told the trial history and identified defects. I inspected no private evaluation files, VM state, credentials, keys or operational logs; I launched no models, agents, solvers, submitted programs or trial sessions. Regression tests were read, not executed in this review.

## Scope and candidate

The inspected checkout HEAD resolves to the frozen trial revision `2d34f655777cec49633a861f7ef4ea69b50e04ab`; the focused corrections are uncommitted changes in pilot.py, score.py and their public tests. I compared those files directly against that revision and read audit_renewed.py. The source bytes examined are:

- pilot.py: `1d63bc7e203b3ea075cc45dade07e1c63c5785928c10f9594e268949ab2cecd4`
- score.py: `348bc34f99715e9eba381061bc14395238c7ec8722bdbfe7d62fd8a519cb1fdd`
- audit_renewed.py: `b889dc89ed2ded56614a3cab55ab2cc0e9c412e99bd10e6bc5287f223136ad28`

## Focused findings

The old apply predicate could count a successful help invocation because it only found adjacent `change apply` tokens and excluded an exact `--dry-run`. The new `is_apply_request` excludes `--help`, `-h`, exact/assigned dry-run forms and missing or option-shaped IDs. The call site still requires returncode0. Public tests cover those negative forms and successful calls with global flags. This removes the identified false-positive route. It remains argv evidence, as the helper explicitly says; separate immutable completed-change checks remain necessary. In reporting the frozen trial, preserve the original receipt/status and disclose any help-only counts as a legacy instrumentation defect. The new predicate does not retroactively prove actual apply or justify silently reclassifying old attempts.

The old summary used `formal_unknown` both for a formal outcome count and a Boolean partial-unknown flag. A row with unknown outcome and true flag incremented the same counter twice. The correction retains `formal_unknown` for the outcome and emits `formal_unknown_flag` for the independent flag. Tests cover both the doubled-unknown case and a semantic-error row with an unknown flag, where the formal unknown outcome must remain zero. This is a reporting-schema change that downstream readers must label clearly; old raw summary counters remain legacy counters.

The focused score diff does not change row construction, mathematical queries, outcome combination, pairing or comparison calculations. In `summarize`, primary comparisons are computed independently from row outcomes after the grouped counters. Renaming the flag counter therefore cannot change primary paired outcomes/screens for identical rows. This is a source-level conclusion, not a rerun or independent verification of private scoring.

## Audit assessment

The public audit checks archive and file-manifest hashes, frozen manifest/approval/output-freeze linkage, frozen source pins, listed frozen file hashes, author receipt/status counts, event/input/output hashes and history-bundle commit existence without checking out authored programs. It imports the archived frozen scorer and calls only `summarize` on existing public rows; the old scorer's CLI/model/solver execution is guarded by its main entrypoint. It compares the old raw counts, comparisons and paired records to that old implementation. Independently accumulating Boolean `formal_unknown` flags from rows avoids the legacy outcome/flag collision rather than rewriting the raw summary. The code also checks scorer/worker pins, case commitment, review evidence pins and stated reservation ceilings. This is a sensible separation between historical reproducibility and corrected reporting.

Limits: I did not execute the audit or independently verify its reported result data. It imports trusted coordinator-packaged scorer source; its assurance assumes that provenance boundary rather than safely executing arbitrary hostile source. Its hash chain establishes packet consistency, not independent human authorization, live VM isolation or authenticity of every recorded event. History verification proves the recorded commit object exists, not that every exported file was independently compared to the commit tree. Solver-budget ceilings are checked against declared result fields, not recomputed from a private execution ledger. Review file count and evidence pins do not alone prove all nine reviews succeeded or were organizationally independent. These are bounds on the stated public provenance/accounting audit, not new trial gates or reasons to rerun the experiment.

Preserve the exact old source snapshot, frozen author/scorer/reviewer outputs and raw summary. Publish corrected Boolean row counts and the legacy defects with distinct labels. No additional must-fix change was identified within this focused source review.
