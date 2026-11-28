# Final follow-up — public runtime binding verified, 2026-11-28 UTC

Current decision: no remaining must-fix infrastructure/security finding in the reviewed scope. The two original transport/cleanup defects and the subsequent qualification-source-binding gap are closed. This supersedes the earlier REVISE statements retained below. This agent source review does not itself authorize a trial or replace the owner's standing G2 conditions, final frozen-manifest checks or private custodian responsibilities.

`renew.qualified` now compares the exact six qualified runtime component hashes against current public-input pins, independently compares preflight/isolation pins and Codex CLI version/launcher hash, matches solver binary pins, requires the public counts and author/reviewer session counts, and requires receipt-chain hash fields. The new tests reject each stale runtime/preflight source pin, a stale CLI launcher pin, incomplete runtime qualification and broken original approval chains. I read the test source; I did not rerun tests or models.

I opened the explicitly authorized public `results/dedicated-vm/{canary-result.json,preflight.json,public-canary.tar.gz}`. I recomputed the archived author-configuration, author-receipt and independent-review-receipt hashes; all three match the result record. The staged pilot/gateway/isolation/review bytes match the author-stage configuration pins. The staged scorer/worker hashes match `score/inputs.json`, which records the independently executed public scoring inputs. All six runtime component hashes match the result record. The optional BrokenPipe suppression is absent from the final gateway pin, bringing the qualified and final runtime bytes into agreement. The result record explicitly excludes canary metadata-emitter, administrative, test and documentation changes from its trial-runtime qualification claim. This makes the claim bounded and inspectable rather than implying every file in a future commit ran in the canary.

The archived author receipt records returncode0, completed status, unchanged inputs, no cleanup/readiness defects and two successful actual apply receipts. The archived independent review records returncode0 and unchanged evidence. Its assessment passes the required apply/both-solvers/materialized-artifact chain while explicitly preserving the auxiliary authored harness P2 failure and narrowing the claim. The public result records9/9 correct cases,8 typed formal cases,2 scoring solver processes,32 scoring queries, one author and one reviewer session, no held-out inputs and no comparative claim. I did not execute authored programs or independently reproduce those outcomes. The documented P2 harness failure is not represented as a fully successful harness or repaired away.

Final examined SHA256 pins:

- renew.py: `fbff2d7deaae6487588c0eb78db2ccbfced0d0c1b681af1cc950d13a11f54a19`
- pilot.py: `a226353d839ba6f64ac4a28ee073acf0ebbac3b223efd0ca672a54a713504f44`
- solver_gateway.py: `36d9656c661c16b5e2a99203f031589cea193775d8effd95cd49121f73e40320`
- isolation.py: `e282ee74a52182d55a65846a36179281959669a9492360a293bbf8d8b436daa3`
- review.py: `736109a8eec2e2e5cc9b4eca6e5a42f07aae0c18175e83c54a148ed9f7b2a7bd`
- score.py: `b98c1dfc4ad8067859a147044426c55ab8c6c80f706df4a9d49b0e45122ed788`
- deterministic-worker.py: `681eb535d24c095943dcc9aa8ebcf4ef210a230031055b921428f8265bfa3293`

The public staging root has no Git metadata; these content hashes identify the examined candidate rather than an independently resolved commit. The renewal receipt remains a coordinator-produced chain of source/receipt evidence, not a cryptographic attestation by an independent host or human signature. No private evaluation data, authentication, keys, disks or operational logs were accessed. Only public metadata and public canary JSON evidence were read from the supplied archive; no new agents, models, trial runs or remote writes were performed. Reviewer identity remains `/root/executor_security_review`, exposed to the proposed implementation and reported history, with the limitations of an agent review rather than a human audit.

---

# Updated review of corrected public source — 2026-11-28 UTC

Current decision: the original two P1 findings are closed by source inspection. One administrative evidence-binding gap remains before the renewed trial can be treated as qualified. The earlier report below is retained as historical evidence and does not describe the corrected transport status.

The updated relay catches TypeError and RecursionError, records transport counters, sets a socket timeout and interrupts its active socket on shutdown. Cleanup now proceeds through backend closure and FIFO disposal. Author setup is covered by try/finally; each gateway closure is attempted independently and failures are recorded before authentication deletion. The new public fixture tests cover scalar/deep JSON followed by a valid request, interruption of a pending response, setup failure and cleanup failure. I read these tests but did not execute them or examine operational/test logs. The source changes address the concrete defects raised previously; this is not a claim of comprehensive failure-injection coverage.

## Remaining must-fix: qualification evidence must identify the source it qualifies

`renew.bind` checks only the preflight `passed` boolean and canary `status` string before recording their file hashes. It does not verify that either result identifies the current source revision, public-input pins or manifest. A successful receipt from an unrelated or older candidate therefore satisfies these gate checks. Hashing that receipt preserves its bytes but does not establish which source ran. This matters here because the coordinator reports the active second canary used an earlier copied source while transport cleanup corrections were made afterward.

Bind the preflight and public-canary evidence to the final frozen source, or retain an explicit source-hash delta and a bounded justification/requalification record for changes after canary launch. Reject mismatched semantic/tool/sandbox changes rather than accepting any file with the success string. A full model canary need not be automatically repeated merely for an independently qualified cleanup-only correction, but the authority record must accurately identify the code actually exercised and the final changes separately qualified. No trial should launch while this linkage remains implicit.

## Administrative authority assessment

The renewal code re-fetches the repository and checks full name/numeric ID, re-fetches the actual G1/G2 comments and checks URL/owner identity, and checks original G1 source/manifest references. It compares the declared semantic inputs, plan, limits, model/CLI pins, package-tree pins, custody commitment and solver hashes with the original manifest. It explicitly describes subsequent standing G2 authority rather than inventing a new owner signature on the corrected manifest. That distinction is appropriate under the stated active-session owner authorization. As acknowledged in the source, GitHub delegated-account access does not independently prove human authorship; comment substring checks are not a substitute for the coordinator reading and following the actual decision.

`score.approval_binds_manifest` is a structural receipt check: it recognizes original G1 and renewed G2 chains, requires a differing original manifest, and checks the presence/format of qualification hashes. It does not authenticate GitHub comments or independently reconstruct qualification. This is acceptable only with the coordinator-produced, separately verified renewal receipt as the trust boundary; it must not be described as independent owner-signature verification. Mathematical scoring was not reviewed in this follow-up, and no mathematical scoring change was inferred from this helper.

## Exact candidate and limitations

This public staging directory is not a Git repository, so no revision could be independently resolved there. Examined bytes are identified by SHA256:

- solver_gateway.py: `442c2f09d7a24520c46f14fdd7ece998921420af9d33637a089edc34f17627cc`
- pilot.py: `a226353d839ba6f64ac4a28ee073acf0ebbac3b223efd0ca672a54a713504f44`
- test_transport.py: `0e1e663cdf265081dc3f32cba6f534d6522b96a21e0941c76bc0c34cf76223b1`
- renew.py: `6dcdee946eb34c4d07ab0a256984ffbbf19afef5f9eae1a1387cccd8e01de1a3`
- score.py (administrative helper reviewed): `b98c1dfc4ad8067859a147044426c55ab8c6c80f706df4a9d49b0e45122ed788`

The coordinator reports the second public canary is running and both solvers/ProductShape have executed; I did not inspect that run or certify its completion. No private evaluation data, credentials, keys, disks or operational logs were accessed; no models or subagents were invoked. This remains an independent agent source review, not a human audit, live-host inspection or approval to bypass the complete public canary gate.

---

# Executor infrastructure/security review

Decision: REVISE before trial. The transport preserves the intended confinement design in the reviewed source, but failure handling and cleanup need correction before the complete public canary is repeated.

Reviewer: an independent Codex agent session (`/root/executor_security_review`), reviewing public infrastructure source only on 2026-11-28 UTC. This is an agent review, not a human audit or an independent penetration test. The reviewer was told the infrastructure history, first failed public canary, claimed VM configuration and claimed deterministic pipe qualification results; it was therefore exposed to the proposed solution and its reported success. No private cases, answers, oracle files, authentication directories, keys, disks or operational logs were opened. No models, guests, agents or remote writes were invoked. The only output written is this report.

## Findings requiring correction

### P1: Relay failures can silently remove the transport

In `solver_gateway.py:87-103`, the malformed-input handler catches AssertionError, ValueError and OSError, but not TypeError or RecursionError. For example, the valid JSON line `null\n` reaches `set(envelope)` and raises TypeError. A sufficiently nested JSON value below the byte ceiling can raise RecursionError during parsing or serialization. These exceptions terminate the daemon relay thread. No terminal transport receipt or client error is emitted; subsequent clients wait for absent replies until their timeout or author wall limit. This is a concrete input-validation defect, not an escape from confinement.

Require an explicit dictionary/schema check, handling of parser/serialization depth failures, and a recorded terminal or rejected-request result. Unexpected relay failures must become a coordinator-visible failed attempt rather than an apparently live gateway. Public qualification should include scalar, malformed, deeply nested, duplicate and oversized requests, and show no solver execution/budget bypass and no silent thread death.

### P1: Cleanup is not exception-safe across transport and credential disposal

`solver_gateway.py:93-95` gives the relay's backend socket no deadline. `PipeGateway.__exit__` at lines104-108 waits35 seconds and then asserts before descriptor closure and `Gateway.__exit__`. Thus an overrun/error can skip server shutdown entirely. In `pilot.author`, gateway exits and auth-file unlink are sequential statements in one finally block: an exception from the first gateway exit skips the second exit and auth disposal. Gateway construction/entry also occurs before that try/finally, after creating the authentication copy. This is a concrete failure-cleanup gap. It is not evidence that a normal request necessarily exceeds35 seconds: the backend checks closing after acquiring the global lock and cancels queued requests.

Require cleanup that always attempts both gateway closures and authentication deletion, including setup failures; retain/report cleanup errors afterward. Put a documented deadline/cancellation strategy around relay/backend interaction and preserve a failed-attempt receipt if shutdown fails. Do not weaken sandboxing to address this. Public qualification should exercise shutdown during an active request and during a queued global-lock request, plus an injected cleanup exception, and verify descriptor/thread/process termination and credential-copy disposal using public sentinel authentication only.

## Confinement and authority assessment

The author namespace exposes only selected system paths, `/work`, isolated temporary paths, the client authentication mount and explicitly named tools. The native permissions additionally deny `/codex` and disable generated-tool networking. The FIFO and reply directory are mounted through the existing read-only tool mechanism. A read-only FIFO mount allows payload writes without mounting solver binaries or the ProductShape package into the author session. Validated hexadecimal nonces are the only reply filename component; the relay never accepts a reply path from the author. Exclusive temporary-file creation and read-only reply mounts protect the coordinator's replies against straightforward author replacement. Replies are scoped to the same author session.

The relay delegates to the existing Gateway; backend process/query reservations, pinned executable paths and the shared global lock remain in that code. The ProductShape command executes as an argv list rather than a shell string. Backend solver and ProductShape namespaces disable networking and contain no authentication mount. This source does not establish an unrestricted network or host-filesystem bridge for generated tools.

The reviewed VM launcher specifies dropped capabilities, no-new-privileges, read-only container root, bounded memory/tasks/CPU, only the explicit KVM device, a dedicated disk mount and loopback SSH publication. It does not request privileged mode, a Docker socket, unconfined AppArmor or unconfined seccomp. Guest configuration restricts private-network destinations and permits public IPv4 HTTPS for the client connection. These are source observations, not fresh verification of the live container, guest firewall, AppArmor state, SSH identity or installed package hashes.

## Bounds and comparability

The source bounds accumulated FIFO input to512KiB, serialized backend requests to256KiB, response reads to8MiB and line count to the configured call count. The nonce set and retained replies are consequently bounded in count. Both malformed and duplicate lines consume the relay line budget even when no backend process is reserved; that stricter transport behavior should be documented in the corrected frozen protocol. An oversized reply currently becomes an absent reply rather than a concise transport error. Return explicit bounded failure information where a validated nonce exists; do not retry computation automatically.

The client uses advisory flock to avoid interleaving requests larger than PIPE_BUF. A generated program may ignore flock and corrupt its own session's stream, but source-specific mounts prevent that from granting access to another session. Such failures must be recorded rather than silently interpreted as model reasoning failures. Disk use is bounded in count by the line budget, but the imported bounded runner's output capture, wall/memory limits and final artifact quotas were outside the permitted file set and are not independently established by this review.

The new relay serializes requests per gateway. It preserves backend budget semantics for well-formed requests, but adds transport overhead and malformed-request exhaustion behavior. Apply the identical corrected transport to all eligible cohorts, freeze its exact source hashes and manifest, preserve the failed canary, and avoid claiming numerical equivalence of timing to the previous socket transport. No benchmark outcome or research hypothesis can be inferred from public transport qualification.

## Required gate

After correcting the two findings, repeat deterministic public negative controls and cleanup qualification, then complete the actual public author -> artifacts -> successful apply -> both solvers -> deterministic score -> independent documentary review chain. Freeze the corrected public source and prepared manifest before the single authorized renewed trial. The supplied qualification script checks actual Z3 unsat, ProductShape version and several negative access controls; it does not by itself exercise both solvers, actual change apply, malformed requests, cleanup or the full canary chain. No trial launch is recommended on the current source alone.

Reviewed files: evaluation/{isolation.py,solver_gateway.py,pilot.py,review.py,canary.py,executor/README.md,executor/configure_vm.py,executor/start_vm.py} and the optional public qualify_pipe2.py. The imported runner, preflight, tests, scoring implementation, package contents and live operational evidence were not inspected under the assigned scope. No comprehensive escape-proof, mathematical-validity, custody, human-identity or production-readiness claim is made.
