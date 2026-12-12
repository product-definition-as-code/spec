# Independent reference cases and review

Status: engineering review completed. Registration commit `6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758` freezes protocol 14 and `reference-cases.json`; the reference file remains unchanged. Supplemental cases and correction receipts are post-registration.

`reference-cases.json` records expected cases authored by the review role before implementation. The experiment authors can read them and share this host, so this is a role-separated review, not a blind study or independent human-expert evaluation. Concrete cases use the pinned public Shop model and the existing copied lifecycle conformance model; experimental policy choices do not establish the model owner's intent.

## Review criteria

1. Compare the experimental mechanism with both current ProductShape facilities and a strong simple alternative using the same facts. Current facilities include canonical bodies, deterministic schemas, relationship specifications, context, citations and lifecycle validation. Unsupported execution of prose must remain distinct from absent knowledge. The simple alternatives are cited Markdown plus an ordinary dependency index (E1) and central configuration plus named functions producing the same evaluation, query and documentation outputs (E2).
2. Evaluate the selected policy separately from syntax, reference existence, citation freshness and binding freshness. A structurally valid, freshly cited association can still be wrong. ProductShape's current checks need not pretend to execute unformalized policy; experimental implementations must not pretend to recover its author's intended semantics.
3. For E1, review sets mean reverse closure over authored dependencies and their governed product IDs. Context means upstream closure. Cycles must terminate and be reported without inventing a normative prohibition. Unknown targets and wrong-family targets are mechanically distinguishable; omitted dependencies are generally not discoverable from the graph alone. Changed premise content, challenged/retracted status and stale product citations are separate events.
4. For E2, exercise ownership, pre-delivery instants, UTC calendar boundaries, invalid dates, unknown owner/policy, a wrong payment-clock association, unknown operators and version drift. The selected inclusive 0–30 UTC-calendar-day policy is an experimental choice, not an accepted interpretation of the existing Shop sentence.
5. Replay independently after the protocol is frozen. Preserve raw outputs, exact versions and failing cases; report changes required by review. Supplement frozen cases with adverse cases without retroactively recasting them as predeclared successes.
6. Passing equivalence is necessary for the selected comparison, not evidence of novelty or user value. Counts of generated outputs, changed files, lines or dependencies do not demonstrate comprehension, usability or maintenance benefit. Preserve negative results and distinguish measured mechanics from hypotheses.

No new normative carriers, product APIs, production features, research platform or external services are introduced by this review.

## Results and reproduction

See [report 17](../../../reports/17-scientific-review.md), [initial receipt](replay-receipt.json) and [final receipt](final-replay-receipt.json). The registered E1 semantic hash remains `bbced50726a1a37d078215c405a4789953532ee336c633d28db36efb5505ad30`; E2 remains `0b049d6f91e153d5df375aec707aecc7eb0e5c89f125ad874ecd48bab1dbc92f`. Case counts are engineering coverage, not samples or evidence of user benefit.

From the spec research checkout, choose fresh output directories to retain prior receipts:

```bash
python3 docs/research/ael/experiments/scientific/e1-assumptions/run.py /tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js /tmp/review-e1-fresh
node docs/research/ael/experiments/scientific/e2-metamodel/run.mjs --output /tmp/review-e2-fresh --core /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js
python3 docs/research/ael/experiments/scientific/review/adversarial-e1.py /tmp/review-e1-adverse.json
node docs/research/ael/experiments/scientific/review/adversarial-e2.mjs /tmp/review-e2-adverse.json
python3 docs/research/ael/experiments/scientific/e1-assumptions/post-registration.py /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js /tmp/review-e1-citation-regression
node docs/research/ael/experiments/scientific/review/tampered-citation.mjs /tmp/review-tampered-core.json
python3 docs/research/ael/experiments/scientific/review/tampered-citation-aggregate.py /tmp/review-tampered-aggregate.json
```

The supplemental E1 script reads actual verified-current statuses from the committed independent `replay-e1` receipt; product sources are not mutated by those probes. The separate tampered aggregate script similarly reads the preserved actual core tamper receipt. Historical initial reviewer scripts/results and failed author adapters remain evidence; they are not the current implementation entrypoints. Hashes in final receipt identify the reviewed source. The tool paths are isolated installed packages whose original provenance is recorded in the research sources; they are not portable prerequisites for a new normative mechanism.
