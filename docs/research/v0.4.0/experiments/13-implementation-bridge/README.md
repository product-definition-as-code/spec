# Verified implementation bridge (research reference, non-normative)

This example completes #136 under the owner's G2 NARROW AND COMPLETE decision. It connects released PDaC 0.3.0 / v1alpha2 intent to a handwritten Dafny contract, verified code, compiled Python execution, external assurance metadata and valid Verification Evidence. It is a small **booking arithmetic/lifecycle reference**, not PDD Kit replication, a production feature, a normative profile or a general product-correctness proof.

## Follow the chain

1. Read the existing [product fixture](../11-evolution/fixture/): BR-A (capacity/lead), TERM-A (slot footprint), LC-A (states/transitions/invariant), UC-A (effects/owner frame) and SB-A (concrete confirmation). The unchanged authorization artifacts are present for structural completeness, **not verified by this bridge**.
2. Review the interpretation in [booking.dfy](booking.dfy): mathematical integers; positive capacity/footprint; aggregate used slots in bounds; states 0=requested, 1=confirmed, 2=cancelled, 3=expired; confirmed implies enough slots to release. Confirm accepts only the requested state, inclusive nonnegative lead and enough capacity. Cancel/expire require confirmed and release exactly one footprint. Other operations leave state/slots unchanged; owner is preserved. Terminal states cannot release again. No clock, identity provider, concurrency or persistence is modeled.
3. Human review remains necessary for a real product. Here [the owner authorizes a synthetic research example](https://github.com/product-definition-as-code/spec/issues/135#issuecomment-7249844575); the driver scopes synthetic approval to CHG-INITIAL, CHG-LEAD and CHG-FOOTPRINT, retains exact-byte receipts and explicit unchanged-neighbor reasons. These exercise real ProductShape gates but **do not claim human acceptance of a live product**. Approval of formulas and their association with intent is a semantic decision, never a solver result.
4. `bridge.py` constructs `Current` from the explicitly supplied footprint/lead and calls the actual `Step` body. Dafny checks both methods before compilation. No `assume`, axioms, unchecked external methods or `--no-verify` are used. The generic proof is conditional on `Inv`, nonnegative lead and operations 0..2. Compiled Python entry points have no automatic precondition enforcement; callers must satisfy those assumptions.
5. `runtime_check.py` imports the generated module, invokes `Current` and records calls into the generated `Step` file using CPython profiling. It compares outputs with a separately written public reference evaluator over finite boundary inputs, including large integers and sequential confirm/cancel/expire attempts. These tests corroborate the actual compiled path; they do not prove the compiler/runtime correct or cover every input.
6. Exact source, product revision, interpretation, contracts, generated files, full Dafny distribution pins, tool commands and results are recorded. Standard closed v0.3 evidence cites SB-A with `level: domain` and an actual provider revision. Proof fragment, trust and dependency information remains in external bridge manifests, **not invented evidence fields or a `proof` level**.
7. Apply the 60→30-day Product Change and one→two-slot Product Change through ProductShape, with forecast/impact acknowledgments and immutable completed containers. Recompile/reverify new wrappers and execute their code. Old verified binaries are tested against the new interpretation and fail correspondence; their historical proofs/results are preserved. Update both explicit one-slot UC/LC statements and the concrete SB with the domain change. Current direct citations alone cannot establish transitive proof applicability.
8. The conventional formal-tooling control receives identical contracts, compiler and runtime inputs without using ProductShape. Its executable outcomes match. PDaC adds governed knowledge/change anchors; the proof power comes from Dafny and the supplied contract. This reference does not measure a net comparative advantage.

## Run without an LLM

Prerequisites: Linux with user-systemd cgroups, Python plus repository `scripts/requirements.txt`, Node 22+, Git and the pinned tools already used by the research. The existing [installer](../install-tools.py) supplies Dafny 4.11.0 and its bundled Z3 4.12.1, Z3 5.3.3 and cvc5 1.4.2; the existing [npm lock](../11-evolution/tools/) pins ProductShape 0.26.1. Use existing resources; no hosted agent or API is called by these commands.

```sh
python3 docs/research/v0.4.0/experiments/install-tools.py /tmp/pdac-v040-tools
mkdir -p /tmp/pdac-v040-productshape
cp docs/research/v0.4.0/experiments/11-evolution/tools/package*.json /tmp/pdac-v040-productshape/
npm ci --prefix /tmp/pdac-v040-productshape --ignore-scripts --no-audit --no-fund
python3 docs/research/v0.4.0/experiments/13-implementation-bridge/bridge.py \
  --productshape /tmp/pdac-v040-productshape --tools /tmp/pdac-v040-tools \
  /tmp/pdac-bridge-new
```

Output must be new. Every child CLI/verifier/compiler/runtime check uses the existing whole-job 30 s / 2 GiB / no-swap / 64-task cgroup containment; the verifier additionally has one core and a 20-second assertion limit. Zero automatic retries. Failure outputs are retained; changing interpretation/protocol is not an automatic repair loop.

The manifest's exact `*-verify` commands build checked Python code, and the `*-runtime` commands execute it. `implementation/*/booking.dfy`, `booking-py/`, policy files and full runtime observations remain inspectable. Expected negative jobs are effect-mutant verification failure, weak-frame adequacy failure and old-wrapper/current-policy failures; they are not verification successes.

[Evidence and audit](results/) and [assurance report](../../reports/13-implementation-bridge.md) contain actual outcomes, trust boundaries, development failures and independent review. Once the interpretation and changes are supplied/approved, creation, structural validation, proof checking, compilation, runtime execution, evidence checks and reproduction run **without an LLM**. Interpreting product intent, validating adequacy/dependency completeness and authorizing real semantic changes remain human responsibilities; AI can assist but is not mathematical authority.

## Inspect and use the checked executable

After a successful run, this invokes the final two-slot/30-day wrapper itself. The caller checks the required invariant and operation range; use the reviewed policy values rather than accepting arbitrary caller-supplied policy.

```python
import sys
sys.path.insert(0, "/tmp/pdac-bridge-new/implementation/domain-bridge/booking-py")
from module_ import default__
capacity, used, state, footprint, op = 2, 0, 0, 2, 0
assert default__.Inv(capacity, used, state, footprint)
assert 0 <= op <= 2
print(default__.Current(capacity, used, state, 30, 7, op))  # (True, 2, 1, 7)
```

Audit/rejection tests against extracted evidence:

```sh
python3 docs/research/v0.4.0/experiments/13-implementation-bridge/audit.py /path/to/extracted/reviewer-clean
PDAC_BRIDGE_EVIDENCE=/path/to/extracted/reviewer-clean \
  python3 -m unittest discover \
  -s docs/research/v0.4.0/experiments/13-implementation-bridge -p 'test_*.py' -v
```

For a real adoption, review the semantic association and assumptions before generating `Current`; use real human Product Change approval rather than copying this research fixture's synthetic states. Retain the previous contract/binary/evidence, rebind reviewed parameters after changes, verify/build again and emit a new result. This is optional external integration guidance, not a mandatory PDaC delivery gate.
