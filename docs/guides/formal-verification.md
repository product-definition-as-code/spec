# Combine PDaC with formal verification

Non-normative engineering guidance. PDaC **v0.3.0**, serialization **v1alpha2**, remains unchanged. The owner [accepted and concluded the research](https://github.com/product-definition-as-code/spec/issues/140#issuecomment-7252131862) delivered in [PR #157](https://github.com/product-definition-as-code/spec/pull/157). Current evidence justifies no normative extension, formal profile or v0.4.0 release. This conclusion does not rule out future value.

## Start with one property

Choose a small product decision worth checking mathematically. In the reference, BR-A defines the lead-time/capacity rule, TERM-A defines a booking's slot footprint, LC-A defines lifecycle states, UC-A requires preservation of the owner and SB-A gives a concrete example.

Use PDaC to identify the agreed intent and how it changes. Use an established formal language to express selected predicates and contracts. A person reviews the interpretation, including every added assumption or decision. AI can propose it; solver success cannot approve it. Keep formulas and assurance metadata in external consumer files linked to the source IDs/revisions/digests. This guide introduces no canonical formal syntax or authority model.

## Follow the executable reference

The [complete booking reference](../research/v0.4.0/experiments/13-implementation-bridge/README.md) contains source, traceability, tool versions, commands, generated-code checks and [archived evidence](../research/v0.4.0/experiments/13-implementation-bridge/results/). It checks Dafny methods and policy-bound wrappers, compiles them to Python and invokes the actual generated path. It then applies the existing lead-time and footprint Product Changes through ProductShape and re-verifies the new wrappers.

A proof of the old wrapper can remain valid while the wrapper no longer matches current intent: the reference retains and executes both versions. It also retains a wrong effect rejected by the verifier, and a weak contract that verifies while allowing an unwanted owner change. Nonempty witnesses, adversarial cases and independent intent review complement proof checking.

To reproduce the published example, use its immutable source revision. Prerequisites are Linux with an available user-systemd manager/cgroup containment, Git, Python with `venv`, Node.js 22+ and npm. The commands download pinned public tool distributions and the locked package tree; they do not provision services. The existing installer also fetches the earlier research tools; this is the research package's reproduction path, not a minimal production dependency set.

```sh
git clone https://github.com/product-definition-as-code/spec.git pdac-proof-reference
git -C pdac-proof-reference checkout --detach 049df50ecd35052e9e4027a8ebd291ece3fe8b05
cd pdac-proof-reference
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
PDAC_REF_WORK=$(mktemp -d)
python docs/research/v0.4.0/experiments/install-tools.py "$PDAC_REF_WORK/tools"
mkdir -p "$PDAC_REF_WORK/productshape"
cp docs/research/v0.4.0/experiments/11-evolution/tools/package*.json "$PDAC_REF_WORK/productshape/"
npm ci --prefix "$PDAC_REF_WORK/productshape" --ignore-scripts --no-audit --no-fund
python docs/research/v0.4.0/experiments/13-implementation-bridge/bridge.py \
  --productshape "$PDAC_REF_WORK/productshape" --tools "$PDAC_REF_WORK/tools" \
  "$PDAC_REF_WORK/run"
python docs/research/v0.4.0/experiments/13-implementation-bridge/audit.py "$PDAC_REF_WORK/run"
```

Use a new output directory each time. Every tool process is bounded to 30 seconds, 2 GiB and 64 tasks, with no swap or automatic retries. Retain failures. Expected negative jobs return failure codes which the driver checks explicitly; they are not hidden verification successes. The reference documents how to inspect and invoke the generated executable and audit saved evidence without rerunning experiments.

These executable commands need no LLM after the interpretation has been supplied. The synthetic approval receipts are research test inputs under an explicit delegation. **Do not copy synthetic approvals into a real product**: obtain human approval through its existing Product Change/review process. Formal verification adds no mandatory product acceptance or delivery gate.

## Adapt the pattern to your product

1. **Review the mapping.** Record selected source IDs, exact revisions/digests, formal properties, assumptions, units, preconditions and properties deliberately left informal. A well-formed but wrong mapping can survive every formal check.
2. **Check adequacy as well as consistency.** Require reachable accepted examples; challenge missing guards, weakened postconditions and missing frame conditions. Distinguish a counterexample from a failed proof, timeout or unsupported analysis.
3. **Verify the executed path.** Bind the checked source to the compiler/runtime and generated files. Confirm the application calls that path. Check input types/preconditions at the external boundary; generated Python does not enforce Dafny preconditions automatically.
4. **Publish traceable results.** Keep raw commands, outcomes, counterexamples, source/model/code/tool pins and verification dependencies. The closed v0.3 Verification Evidence envelope can cite eligible SB/FR/QR targets; keep proof scope, trust and assumptions in an external manifest. Do not add a `proof` level or undeclared fields. Select the active provider document explicitly; the reference does not register every historical implementation provider automatically.
5. **Recheck after Product Changes.** Preserve the old contract, executable and evidence. Review changed source associations and transitive assumptions, then verify/build/run and emit new evidence. Structural impact, direct citation freshness, semantic dependencies, mathematical validity and applicability to current intent are separate checks. Never silently renew an old proof because its direct citation is current.

## What the findings support

The [independent synthesis](../research/v0.4.0/reports/16-final-synthesis.md) preserves both trials, the failed comparative benefit threshold and governance friction. Equivalent conventional tooling provides the demonstrated proof power; comparative PDaC superiority and net governance savings were not established. Scale/incremental research (#137) was deferred and the larger/adopter study (#138) omitted, not passed.

The example covers selected atomic booking arithmetic/lifecycle properties under supplied assumptions. Complete intent fidelity, authorization services, concurrency, storage, deployment and production readiness are not demonstrated. Tool agreement and agent review are not independent human expert validation. Use the reference as an inspectable integration example, not certification of a product or a selected future PDaC feature.
