# Public bridge evidence

`public-evidence.tar.gz`: SHA-256 `df5bdba720e20a9ef84157de6c03b646a6afc9ec69f1e64a16815aa95fb4da5b`; 624,984 bytes. The included `file-pins.json` binds 1291 other files. [Manifest](manifest.json) records attempt dispositions; [audit](audit.json) gives final counts. The canonical run is `reviewer-clean`, isolated exact source `c9e109c1968b501330f45e80d89842d00d78816c`.

Extract into a new directory, check every file SHA-256 against `file-pins.json`, then run the parent `audit.py EXTRACTED/reviewer-clean` and seven regression checks. No verifier, generated code, LLM or private evaluator is executed by the audit. It checks local consistency, not hostile-host authenticity or intent completeness.

All outputs remain: original `run-1` (104 old-domain mismatches includes one out-of-current-precondition sample), corrected `run-2` (103 valid mismatches), mixed first `reviewer-reproduction` (not clean), and explicitly authorized isolated `reviewer-clean`. Exact original/corrected source snapshots, raw tool receipts, generated executables/runtime, public cases, Git bundles and initial failed CLI invocations are retained. Neither the defect correction nor reproduction is a new scored comparison or favorable-result retry.

Canonical manifest hash: `4db8581b10bb72eba62ff53d01c6c1a4ac6a1f09615ab16079f4ab0713a7748c`. Tool distributions are not redistributed; their 290 file pins and the existing installer/package lock support reproduction. No credentials or private cases/answers are included.
