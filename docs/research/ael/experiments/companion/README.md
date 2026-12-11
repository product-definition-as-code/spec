# Companion binding experiment

Non-normative follow-up for [ProductShape #335](https://github.com/juangcarmona/productshape/issues/335). See [report 06](../../reports/06-companion.md) for what the checks establish and the plain cited-document counterproposal.

Replay using the previously verified tools:

```bash
python3 docs/research/ael/experiments/companion/run.py \
  --cli /tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js \
  --core /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js \
  --ael /home/juan/.codex/worktrees/ael-research/tools/native/package/bin/ael \
  --output /absolute/path/to/new-receipts
```

The default shop source is the adjacent Explorer experiment's actual compiled model. The replay verifies its fixed source/config fingerprint before recording the upstream source claim. It creates fresh temporary shop/AEL Git repositories, makes synthetic local commits, compiles the product model, and runs seven cases. It never mutates the source shop, an adopter checkout or a released contract. No setup integrations, hooks, external services or agent skills are installed.

The canonical receipts are [`raw/qualification/results.json`](raw/qualification/results.json). Earlier top-level raw files preserve an initial successful run before moving the plain document inside the fixture repository; they are superseded, not additional independent evidence. The driver reports command counts separately from cases.

`check.mjs` is a small research adapter. `mechanicallyConsistent` means clean local revision pins, matching compiled graph, current PDaC citations, and exact AEL keys. It explicitly does not assess semantic correspondence, source-origin authenticity, authorization, behavior or test outcomes. Origin metadata is a claim; only the fixed replay fixture is fingerprint-constrained. Empty binding lists are rejected. AEL aliases are reported for explicit review instead of silently updating bindings.

The manifest is not a proposed normative PDaC citation carrier or production API. Plain Markdown carries normal citation comments and goes through the published parser; manifest records use direct research API inputs. Both wrong mappings deliberately pass integrity checks and remain recorded as semantic counterexamples.

AEL terminology and reused greenfield schema pattern derive from Apache-2.0 [0xff-ai/ael](https://github.com/0xff-ai/ael); its license is retained in the adjacent AEL CLI experiment. ProductShape shop model and published tools are Apache-2.0. No upstream implementation is vendored into this experiment.
