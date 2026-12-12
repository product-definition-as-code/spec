# E2: existing metadata, ordinary configuration and a small interpretation descriptor

Research only. Registration commit `6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758`; registered reference-case SHA256 `9a5eba6f10c7536e99e13b177a467720cae221cc189ab03ae5e165d87f42e9eb`. See [protocol 14](../../../reports/14-scientific-protocol.md) and [report 16](../../../reports/16-metamodel-results.md). No canonical model or released contract is changed.

Run from the root of the prepared research checkout:

```sh
node docs/research/ael/experiments/scientific/e2-metamodel/run.mjs \
  --core /tmp/ael-tooling-core/node_modules/@prodshape/core/dist/index.js \
  --output /tmp/e2-independent-replay
```

The published core dependency is exactly `@prodshape/core@0.28.0`; its package name/version are checked. The existing pinned installation can be reproduced with `npm install --prefix /tmp/ael-tooling-core --ignore-scripts --no-audit --no-fund @prodshape/core@0.28.0`. No additional library or framework is needed. Source snapshots come from the earlier committed `../../explorer/models/{shop,lifecycle}`. Supplied graph equality and current core structural validation are checked before interpretations run. Original repositories are not modified; negative fixture edits occur only in temporary copies.

Import-safe interfaces:

- `ordinary.mjs`: `evaluate(config, input)`, `query(config)`, `documentation(config)`, `lifecycleQuery(artifact, from, transition)`.
- `descriptor.mjs`: corresponding `evaluate(descriptor, input)`, `query(descriptor)`, `documentation(descriptor)`, `lifecycleQuery({operator:'pdac-lifecycle',sourceId:'LC-A',from:'OPEN',transition:'FINISH'}, artifact)`.
- `ordinary-config.json` and `descriptor.json` are independently loaded representations of the same selected interpretation.
- `primitives.mjs` contains shared named implementations/formatters. Shared code makes equivalence expected by construction; registered expected cases are still checked. Ordinary composition is centralized in **one named-function plan**, avoiding copied predicate lists across validation/query/docs.

`results/semantic-results.json` is deterministic and excludes dates, command paths and temporary root paths. `execution-receipt.json` separately records tool paths/version, code hashes, registration, command and date. Repeating the run in a separate output directory must reproduce the semantic-result hash and generated docs/query bytes. The initial result-shape error and pre-fix runner are retained under `failures/`; expected cases were not changed.

The selected policy uses UTC calendar dates, a separate instant not-before condition, inclusive day difference 0..30 and exact requester/owner equality. These are experimental interpretation choices, not an accepted Shop semantic extension. Inputs use explicit-offset RFC3339 timestamps; impossible dates and missing offsets are invalid, missing policy/identity is unknown. Every seconds-`60` spelling is unsupported, even at impossible leap-second positions; this is not a complete RFC3339 library or valid/invalid classification. Fractional seconds are compared without truncating them to milliseconds. No arbitrary expressions or prose execution are supported.

ProductShape's existing schemas/descriptors already provide validation and authoring documentation. Existing LC semantics are validated by the same published core in both arms. Generated lifecycle documentation reuses its `describeKind` and `renderKindMarkdownTable`; local LC query output describes authored transitions, not permission to execute one.

Wrong clock origins and fresh citations to the wrong product fact remain possible. Passing shape/reference/freshness checks never establishes correspondence to intent, implementation evidence or human authorization. Code samples are covered by the repository's additional Apache-2.0 licensing; research prose follows its CC BY 4.0 policy.
