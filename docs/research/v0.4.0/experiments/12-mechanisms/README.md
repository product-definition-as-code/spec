# G2 narrowed mechanism probes (non-normative)

Owner [REVISE AND NARROW](https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7246092759), starting at merged #155. [Findings and decision](../../reports/12d-narrowed-mechanisms.md). This is **public exploratory engineering**, not a scored benchmark, new cohort trial or implementation proof. Both original trials and independent assessments remain unchanged. No private cases, oracle or answers are read. No claim of meeting the failed benefit threshold is made.

## Executable inputs and representations

The existing eleven-artifact [booking/authorization fixture](../11-evolution/fixture/) supplies source intent. `governance.py` uses real released ProductShape 0.26.1, method 0.3.0 / v1alpha2. It installs an inspectable test-authority receipt in a new disposable repository **before synthetic approval**, binds each permitted change's proposed bytes, and records public reasons. Authorized synthetic changes are initialization, a deliberately product-wide Constraint and the 60→30-day rule. Unlisted approval is rejected. This is coordinator-authored test data under the owner's exploratory delegation, **not human acceptance of product policy**. Real product decisions would still require human approval and merge. No ProductShape gate is suppressed: draft and missing-impact refusals, product-scope acknowledgment, artifact acknowledgments, forecasts, actual apply and completed archives are retained.

`mechanisms.py` supplies handwritten integer models: one-slot confirmation, lead ≤60 days, capacity preservation, owner frame, and atomic lifecycle release. `probes()` is the full public catalogue: questions, expected verdicts, actual SMT inputs and counterexample requests. Public mutations are authored alongside checks; they are not held out. Dependency perturbations append explicit public change requests to source text; they exercise pin invalidation, **not an automatic translation or an accepted artifact overlay**. The separate ProductShape run performs the actual rule replacement through a Product Change.

The minimal architectural prototypes exchange **ordinary SMT-LIB**, not a new formal language:

- Conventional formal verification with an equivalent external manifest is the strong control. It has all semantic information available to the PDaC variants.
- A: unchanged v0.3 and external cited documents is exercised by the real ProductShape run. Whole-artifact citation freshness is observed separately from solver validity. B adds an external node/source/obligation manifest and dependency checker.
- C: an experimental optional inventory requires declared preservation, frame and reachability obligations; omitted obligations and formal reference edges are rejected.
- D: an experimental research JSON envelope associates the same raw SMT definitions with source artifact IDs. Reconstruction checks consistent duplicates and produces the same payload as B/C. This is a **thin co-location prototype**, not a complete native semantics design, authority model or normative PDaC artifact.

B/C/D and the strong conventional control load their serialized representations, check bindings/dependencies and execute generated SMT with both engines. A complete equivalent external convention can enforce the same inventory as C/D. The extractor deliberately supports only acyclic nullary `define-fun`, simple unquoted identifiers and no comments/strings; it rejects unsupported syntax. It does not parse arbitrary SMT-LIB or discover missing source intent. An incorrect but well-formed source association survives every prototype. One omitted edge is masked for source-pin invalidation by a redundant direct BR binding, and is still rejected by the formal reference check; do not report it as an observed stale-source miss.

## Reproduce without an LLM

Use Linux with user-systemd cgroup containment, Python plus `scripts/requirements.txt`, Node 22+, Git, and existing [pinned solver installer](../install-tools.py) / [ProductShape npm lock](../11-evolution/tools/). No new services or paid infrastructure. Actual commands:

```sh
python3 docs/research/v0.4.0/experiments/12-mechanisms/mechanisms.py \
  --tools /tmp/pdac-v040-tools /tmp/mechanism-new
python3 docs/research/v0.4.0/experiments/12-mechanisms/governance.py \
  --tools /tmp/pdac-v040-tools --productshape /tmp/pdac-v040-productshape /tmp/governance-new
python3 docs/research/v0.4.0/experiments/12-mechanisms/audit.py \
  /tmp/mechanism-new /tmp/governance-new
```

Every solver/CLI process: 30 s, 2 GiB, no swap, 64 tasks, whole-cgroup termination, no automatic retries; output directories must be new. SMT-LIB files also execute directly without ProductShape or an LLM. Z3 5.3.3 and cvc5 1.4.2 binary hashes, CLI/tool versions, commands, model hashes, raw stdout/stderr and wall timings are retained. `sat` includes a witness where requested; `unsat` rules out a counterexample over the encoded integer domain under supplied assumptions. These trust the solvers, encoding and atomic model; they are not independently checked proof certificates, prose-fidelity proofs or implementation correspondence.

[Public evidence](results/) includes final runs and development attempts. Extract into a new directory and audit `mechanism-run-final` / `governance-run-2`. The offline audit invokes Git only to inspect the synthetic history; it executes no submitted models, solvers or LLMs. It verifies raw results, model/receipt pins, actual materialized bytes, synthetic authority linkage, immutable completed containers and forecasts. It is authored by the same coordinator, **not an independent semantic assessment**.

```sh
PDAC_MECHANISM_EVIDENCE=/path/to/extracted \
  python3 -m unittest discover \
  -s docs/research/v0.4.0/experiments/12-mechanisms -p 'test_*.py' -v
```

Eight checks include evidence deletion, fabricated verdict and approval-pin tampering. Final execution: 52 mechanism queries + 110 governance queries, 88 bounded tool jobs, three actual applies and three expected gate refusals. These counts are dependent engineering checks, not independent scientific observations or detection-rate estimates. Preserve failed development runs; see results manifest for disposition. No scientific comparison is authorized by these scripts: any future scored study must pre-register immutable inputs, thresholds and independent evaluation, with a new eligible held-out set isolated from authors.
