# E1: declared assumptions and decisions

Research-only comparison for [spec #172](https://github.com/product-definition-as-code/spec/issues/172). Registration: commit `6bed36ebfadfe8e2f7a9d2b4ad992a12cf294758`, [protocol](../../../reports/14-scientific-protocol.md). No canonical product files are changed. All mutations run in temporary copies of the actual public Shop fixture.

Run from this directory, supplying the qualified published CLI and core entry points:

```sh
python3 run.py /absolute/path/to/@prodshape/cli/dist/bin.js /absolute/path/to/@prodshape/core/dist/index.js /tmp/e1-replay
```

Qualified on Python 3.14.4, Node v22.22.1, CLI 0.26.1 and core 0.28.0. See `results/results.json` for actual captured runtime versions; package provenance remains in `../../../sources.json`. Absolute paths are host dependencies, not portable installation instructions. A different package/version is a different experiment.

`run.py` checks the frozen case hash, loads each arm independently, compares declared facts, runs the actual core and CLI context/citation operations, evaluates registered expectations, and reloads each representation to repeat the query. A second full run may be compared with the checked-in `results/results.json`; exact raw commands contain disposable paths and therefore differ. Results contain no run timestamps or temporary paths.

`run.py` is import-safe. `load_markdown(directory)` loads the selected Markdown convention; `assess(records, case, products, citations)` evaluates dependencies and bindings; `sha(statement)` implements the exact external UTF-8 statement hash. `products` is a set of actual canonical artifact IDs. `citations` is the actual core verification result simplified to `{id,status,diagnostics}`. `markdown(entity)` and `prepare_entities(case,catalog)` are the fixture serializers. Importing does not run subprocesses or create output directories.

This is a deliberately bounded index, not a complete schema validator or general Markdown parser. It validates selected kinds/statuses and reference families; reports cycles without declaring them normatively invalid; and reports external binding freshness separately from product citation freshness. The selected Markdown section delimiters must not occur in statements. Dependency identity is taken from each link label; this fixture loader does not validate href/label agreement. An orphan revision binding (not associated with a declared direct dependency) is currently checked for freshness but not rejected; it can make the aggregate binding status stale without changing dependency closure. Generic decision chains and `retracted` are selected research semantics: native AEL has `Decision.assumes` and `Assumption.status` active/challenged, not this generic dependency/status vocabulary.

`results/inputs/` preserves both representations; `results/raw/` holds exact core/context/citation commands and outputs; `results/results.json` separates expected structural findings from oracle-only knowledge of omitted/wrong associations. `results/mechanical-observations.json` records a comparison of generated input files, not a human editing trial. `failures/attempt-1/` retains the initial unsorted binding-list defect, original source, raw commands and failure explanation. `failures/attempt-2/` retains the passing registered run with the subsequently discovered false-current adapter defect and actual reviewer core receipts. Independent review and post-registration counterexamples live in `../review/` and report 17.

Both indexed arms intentionally use identical closure/checking functions. Parity is expected by construction; registered expected results provide an additional check. Neither parity nor case count measures comprehension, productivity, semantic completeness, authorization or truth.

Post-registration regression (separate from the 12 registered cases):

```sh
python3 post-registration.py /absolute/path/to/@prodshape/core/dist/index.js /tmp/e1-citation-regression
```

This invokes the actual core on current/stale/tampered/unresolved citations, then tests aggregate precedence and absence/unknown controls. Core owns individual citation classification. The adapter now aggregates unresolved → tampered → stale → current; absent evidence is unassessed and an unknown future status remains unknown. The last two are synthetic adapter controls, not additional native core statuses. See `post-registration/results.json` and preserved before-fix receipts.
