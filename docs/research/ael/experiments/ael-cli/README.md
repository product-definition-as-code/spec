# AEL CLI research experiment

This is non-normative research for AEL initiative tasks A1/A2. It creates a new disposable Git repository and never runs AEL setup, installs a skill, installs a hook, or edits an adopter repository.

The authoritative final run is [`raw/qualification/summary.json`](raw/qualification/summary.json). Its 52 records include setup/bookkeeping commands as well as positive and negative probes. All expected outcomes were observed. The earlier `cases*`, `final*` and `executed` directories preserve superseded probes and harness failures; they are not additional independent confirmations. See the [understanding report](../../reports/01-ael-understanding.md) for interpretation.

Replay with Python 3, Git, Node.js and the exact native AEL 0.1.0 binary:

```bash
python3 docs/research/ael/experiments/ael-cli/run.py \
  --binary /absolute/path/to/verified/ael \
  --output /absolute/path/to/new-receipts
```

The script retains the generated fixture and prints its path. Every command uses `--no-daemon`; it records commands, source mutations, stdout/stderr and exit status. Negative rule probes also assert the intended diagnostic where specified. The repository-local test imports and executes the fixture's JavaScript function, independently of AEL. No npm dependencies are installed in the fixture.

## Exact tool acquisition

Official website → official GitHub README → npm package `@0xff-ai/ael@0.1.0` and its matching `@0xff-ai/ael-linux-x64-gnu@0.1.0` optional package. Both tarball listings and wrapper code were inspected first. There are no lifecycle scripts; the wrapper selects the platform executable and forwards arguments/signals. The native tarball was extracted into the isolated research tools directory; nothing was installed globally.

[`raw/provenance.json`](raw/provenance.json) records exact tarballs, npm integrity, independently recomputed SHA-512/SHA-256, Git heads, Node version and relevant source differences. The binary SHA-256 is `709d3c3a6ba1678d7a7762e184a416e9dfdbe69ab4e82b37322315ca87039bc5`. Metadata is preserved separately. Registry provenance metadata exists, but its attestation signature was not independently verified; tarball integrity verification is not represented as a cryptographic source-build reproduction.

## Independent official example reproduction

The following actions were executed in an isolated new checkout:

```bash
git init preact
git -C preact fetch --depth=1 https://github.com/preactjs/preact.git b17a932342bfdeeaf1dc0fbe4f436c83e258d6c8
git -C preact checkout --detach FETCH_HEAD
cp -R /path/to/ael-examples/preact/.ael preact/
ael --no-daemon --root preact check --strict --depth --json
ael --no-daemon --root preact contract src/diff/index.js --json
```

The example `.ael/` comes from `0xff-ai/ael-examples@0a42875fcb005b493c416cb77d7953a23bfdcc34`. Output is retained in `raw/preact-check.json` and `raw/preact-contract.json`. Preact source remains in `/home/juan/.codex/worktrees/ael-research/lab/preact`, under MIT. Its tests were not run.

## Attribution

Research fixtures are authored for this experiment. AEL schema vocabulary, CLI output and the documented extension pattern derive from [0xff-ai/ael](https://github.com/0xff-ai/ael), Apache-2.0; upstream license is retained as `upstream-LICENSE.txt`. Example specification output derives from [0xff-ai/ael-examples](https://github.com/0xff-ai/ael-examples), also Apache-2.0. No upstream implementation is vendored into the fixture.
