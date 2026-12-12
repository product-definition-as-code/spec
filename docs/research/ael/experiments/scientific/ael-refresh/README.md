# Supplementary AEL 0.2.0 release qualification

Post-registration check, 2026-12-12. This refresh is separate from the original AEL0.1.0 qualification and from the registered E1/E2 comparisons. Official source main was refreshed to `215b0bcb82dfc49e8d3fa6f6698c6d11a600060f`. Relevant reasoning/intent/authoring files are unchanged from the earlier pin; tool behavior has changed.

Exact native package: `@0xff-ai/ael-linux-x64-gnu@0.2.0`, Apache-2.0, registry `gitHead` `35b44825e80e4780a3f8f4cdb07541c476c47593`. `npm pack --ignore-scripts` acquired it in the isolated research tools directory. Tarball members were inspected, registry SHA512 integrity independently recomputed before extraction, and binary SHA256 recorded in [provenance](provenance.json). Attestation signatures and a reproducible build from source were not independently verified. Nothing was installed globally.

Run with the verified binary:

```sh
python3 docs/research/ael/experiments/scientific/ael-refresh/run.py /absolute/path/to/verified/ael
```

[Raw results](results.json) preserve a disposable Git fixture and exact commands. Eleven records include setup/bookkeeping, rather than eleven independent trials. No setup workflow, agent instructions, hook or daemon was installed. `init` only initialized the disposable fixture's AEL directory. The fixture derives from our earlier authored calculation example; upstream ontology vocabulary and native output are Apache-2.0 as attributed in the original experiment.

Observed in the exact native 0.2.0 implementation:

- An active assumption referenced by a decision passes strict checks. Inspecting the decision includes its assumption, status, failure consequence and governed component.
- Marking it challenged without an active motivated Change produces `lint/challenged-assumption` and fails strict checks. This is a declared workflow check, not a discovery that the premise is false.
- The experiment's external `retracted` status is rejected by AEL's actual schema, which permits active/challenged. E1's generic chains and retraction remain our research semantics.

The official [0.2.0 changelog](https://github.com/0xff-ai/ael/blob/215b0bcb82dfc49e8d3fa6f6698c6d11a600060f/CHANGELOG.md) documents workspace-import resolution and warnings for weakened checked scope, among other changes. Those fixes were inspected as published source/documentation; this smoke does not rerun or qualify them. Earlier reports of 0.1.0 resolver/scope limitations are historical observations, not current 0.2.0 defect claims. This check also does not qualify today's hosted Workbench deployment.
