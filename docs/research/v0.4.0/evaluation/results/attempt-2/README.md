# Renewed controlled trial — preserved public evidence

[Results and limits](../../../reports/12c-renewed-comparison.md), [review dispositions](../../../review/renewed-trial-findings.md), [G2 recommendation](../../../gates/phase-2-decision.md), [machine result](result.json), [audit output](audit-result.json).

The archive preserves all 64 slot records, 43 author histories, frozen input/approval/output pins, authored models and tool receipts, sanitized deterministic results/ledger metadata, eight documentary assessments plus synthesis, and the exact original runtime source. Private cases/oracle/answers/query texts, raw case IDs, authentication, keys and VM disks are excluded. Author-generated solver inputs are public; evaluator-generated held-out queries remain private. The original invalid attempt remains in `../attempt-1`.

```sh
python3 docs/research/v0.4.0/evaluation/audit_renewed.py \
  docs/research/v0.4.0/evaluation/results/attempt-2
python3 -m unittest discover -s docs/research/v0.4.0/evaluation -p 'test_*.py'
```

The audit checks archive/file pins, committed input/output tree contents, predecessor archive preservation, actual non-dry-run apply materialization, sanitized row accounting with the archived scorer, distinct unknown flags, ledger totals and reviewer inputs/events. It invokes no LLM, solver or submitted program. It establishes consistency/provenance within the packet, not authentic human/provider identity, private-oracle faithfulness, universal correctness or human acceptance.

Raw summaries retain the legacy formal-unknown double count. The audit reproduces that summary and independently reports 486 unique C4 typed unknowns. Prospective reporting fixes do not alter frozen results. Full private scoring commands and receipt hashes are recorded in archived `score/qualification.json`; private replay needs the custodian's authorized bundle. These audit commands authorize no new trial or phase 3.
