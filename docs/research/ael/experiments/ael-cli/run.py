#!/usr/bin/env python3
"""Run independent AEL behavior probes in a new disposable Git repository.

No hooks or skills are installed. The binary must already be obtained and
verified. Output includes exact commands, outputs, exit codes, mutations and
the retained fixture path. The default engine runs in-process, without a daemon.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone

parser = argparse.ArgumentParser()
parser.add_argument("--binary", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
binary = args.binary.resolve()
output = args.output.resolve()
output.mkdir(parents=True, exist_ok=True)
root = Path(tempfile.mkdtemp(prefix="ael-research-cli-"))
fixture = Path(__file__).parent / "fixture"
shutil.copytree(fixture, root, dirs_exist_ok=True)
records = []

def command(label, argv, expected=0, mutations=None):
    result = subprocess.run(argv, cwd=root, text=True, capture_output=True, timeout=60)
    record = dict(label=label, command=[str(x) for x in argv],
                  exit=result.returncode, expected=expected,
                  stdout=result.stdout, stderr=result.stderr,
                  mutations=mutations or {})
    records.append(record)
    (output / f"{len(records):02d}-{label}.json").write_text(json.dumps(record, indent=2) + "\n")
    if result.returncode != expected:
        raise RuntimeError(f"{label}: expected {expected}, got {result.returncode}: {result.stdout} {result.stderr}")
    return result

def ael(label, *tail, expected=0, mutations=None):
    return command(label, [binary, "--no-daemon", "--root", root, *tail], expected, mutations)

def git(*tail):
    return command("git-" + tail[0], ["git", *tail])

def probe(label, replacements, expected=1, strict=True, rule=None, relock=False):
    old = {}
    try:
        for path, content in replacements.items():
            target = root / path
            old[path] = target.read_text() if target.exists() else None
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
        if relock:
            old[".ael/ael.lock"] = (root / ".ael/ael.lock").read_text()
            ael(label + "-lock", "lock")
        result = ael(label, "check", "--yes", *( ["--strict"] if strict else []),
                     "--json", expected=expected, mutations=replacements)
        if rule:
            found = {row["rule"] for row in json.loads(result.stdout)["diagnostics"]}
            if rule not in found:
                raise RuntimeError(f"{label}: expected diagnostic {rule}, got {found}")
        return result
    finally:
        for path, content in old.items():
            target = root / path
            if content is None:
                target.unlink()
            else:
                target.write_text(content)

git("init", "-q")
git("config", "user.name", "AEL research fixture")
git("config", "user.email", "research@example.invalid")
ael("version", "--version")
ael("init", "init", "--name", "pdac_ael_research", "--ignore", "tests/**")
ael("missing-lock-strict", "check", "--strict", "--json", expected=1)
ael("lock", "lock")
git("add", ".")
git("commit", "-q", "-m", "Independent AEL fixture baseline")
baseline_commit = command("baseline-commit", ["git", "rev-parse", "HEAD"]).stdout.strip()
ael("baseline-strict", "check", "--strict", "--depth", "--json")
command("baseline-test", ["node", "tests/answer.test.mjs"])
ael("file-contract", "contract", "src/core.js", "--json")
ael("spec-history", "history", "component.core", "--json")
ael("reconcile", "reconcile", "--json")
ael("map", "map", "--json")
system = (root / ".ael/system.k").read_text()
core = (root / "src/core.js").read_text()
test = (root / "tests/answer.test.mjs").read_text()
adapter = (root / "src/adapter.js").read_text()
manifest = (root / ".ael/kcl.mod").read_text()
probe("forbidden-import", {"src/core.js": "import { deliver } from './adapter';\n" + core}, rule="arch/forbidden-dep")
probe("signature-drift", {"src/core.js": core.replace("answer()", "answer(extra)")}, rule="drift/signature-changed")
probe("verifier-drift", {"tests/answer.test.mjs": test.replace("assert.equal(answer(), 2)", "assert.equal(answer(), 999)")}, rule="drift/verifier-modified")
probe("label-drift", {"src/adapter.js": adapter.replace("return answer()", "return answer() + 1")}, rule="drift/label-modified")
probe("unowned-file", {"src/new.js": "export const newValue = 1;\n"}, rule="bind/unowned-file")
probe("unresolved-reference", {".ael/system.k": system.replace('ref.component("adapter")', 'ref.component("absent")')}, rule="model/unresolved-ref")
probe("wrong-kind-reference", {".ael/system.k": system.replace('ref.decision("core_independent")', 'ref.component("core").operation("answer")')}, rule="model/schema")
probe("transitive-declared-effects", {".ael/system.k": system.replace(
    'post = ["The returned numeric value is exactly two."]',
    'post = ["The returned numeric value is exactly two."]\n    calls = [ref.component("core").operation("read_disk")]') + '''
ael.Operation(ref.component("core"), "read_disk") {
    title = "Read disk"
    statement = "Reads persistent calculation input from a local disk file."
    effects = ["io"]
}
'''}, rule="arch/forbidden-effect")
probe("code-effects-not-inferred", {"src/core.js": core.replace("return 2;", 'console.log("an undeclared runtime side effect");\n    return 2;')}, expected=0)
probe("config-gate-value", {".ael/system.k": system + '''
ael.Config(ref.component("core"), "mode") {
    title = "Calculation mode"
    statement = "Selects the supported calculation policy at process startup."
    values = ["safe", "fast"]
    default = "safe"
}
ael.Constraint("safe_mode") {
    title = "Safe mode requirement"
    statement = "Restricts the calculation policy to the declared safe execution mode."
    category = "policy"
    scope = [ref.component("core")]
    when = [ael.ConfigGate { config = ref.component("core").config("mode"), any_of = ["missing"] }]
}
'''}, rule="model/config-gate")
probe("security-declared-taint", {
    ".ael/kcl.mod": manifest.replace('[ael]', '[ael]\npacks = ["security"]'),
    ".ael/system.k": system + '''
import packs.security as security
security.Bind(ref.component("core")) { privilege = "privileged" }
security.Bind(ref.component("adapter")) { privilege = "untrusted" }
ael.Operation(ref.component("adapter"), "deliver") {
    title = "Deliver calculation"
    statement = "Forwards an untrusted request directly into the privileged calculation boundary."
    calls = [ref.component("core").operation("answer")]
}
'''}, rule="security/taint")
workspace_system = system.replace("src/core.js", "packages/core/src/index.js").replace("src/adapter.js", "packages/adapter/src/index.js")
workspace_system = workspace_system.replace('impl.Bind(ref.component("adapter")) { code = [impl.label("delivery")] }\n', '')
workspace_files = {
    ".ael/kcl.mod": manifest.replace('ignore = ["tests/**"]', 'ignore = ["tests/**", "src/**"]'),
    ".ael/system.k": workspace_system,
    "package.json": '{"name":"ael-research-workspace","private":true,"workspaces":["packages/*"]}\n',
    "pnpm-workspace.yaml": 'packages:\n  - "packages/*"\n',
    "packages/core/package.json": '{"name":"@research/core","exports":"./src/index.js"}\n',
    "packages/adapter/package.json": '{"name":"@research/adapter","exports":"./src/index.js"}\n',
    "packages/adapter/src/index.js": 'export function deliver() {\n  // @ael-label delivery\n  return 1;\n}\n',
    "packages/core/src/index.js": 'import { deliver } from "@research/adapter";\n' + core,
}
# Re-lock the temporary workspace so unrelated drift warnings cannot hide the
# result of checking workspace alias routing under --strict.
probe("workspace-alias-forbid-gap", workspace_files, expected=0, relock=True)
probe("workspace-relative-forbid", {**workspace_files,
      "packages/core/src/index.js": 'import { deliver } from "../../adapter/src/index";\n' + core}, relock=True, rule="arch/forbidden-dep")
probe("invalid-state-transition", {".ael/system.k": system + '''
ael.State(ref.component("core"), "phase") {
    title = "Calculation phase"
    statement = "Tracks calculation progress through two declared execution phases."
    form = "model"
    phases = ["ready", "done"]
    transitions = [ael.Transition { from = "ready", to = "missing", via = [ref.component("core").operation("answer")] }]
}
'''})
probe("extension-check", {
    ".ael/ext/endpoint.k": '''import ael
schema Endpoint[comp: ael.ComponentRef, slug: str](ael.Operation):
    id = "${comp.id}::${slug}"
    component: ael.ComponentRef = comp
    subtype = "endpoint"
    idempotent: bool = False
    idempotency_header?: str
    check:
        (idempotency_header and len(idempotency_header) > 0) if idempotent, "idempotent endpoints need a header"
''',
    ".ael/system.k": system + '''
import ext
ext.Endpoint(ref.component("adapter"), "put") {
    title = "Put value"
    statement = "Stores the supplied value with a declared idempotency contract."
    idempotent = True
}
'''})
changed = system.replace("Independent core", "Independent calculation core")
(root / ".ael/system.k").write_text(changed)
ael("readonly-spec", "check", "--json", expected=3, mutations={".ael/system.k": changed})
ael("readonly-self-accept", "check", "--yes", "--strict", "--json")
(root / ".ael/system.k").write_text(system)
# This is a declared semantic violation with unchanged signature and verifier.
# Its external test fails; record whether AEL reports invariant-related drift.
bad_core = core.replace("return 2", "return 999")
(root / "src/core.js").write_text(bad_core)
ael("body-semantic-violation", "check", "--json", mutations={"src/core.js": bad_core})
ael("body-semantic-violation-strict", "check", "--strict", "--json")
command("body-external-test", ["node", "tests/answer.test.mjs"], expected=1)
git("add", "src/core.js")
git("commit", "-q", "-m", "Probe semantic drift outside AEL proof claims")
ael("committed-semantic-violation-strict", "check", "--strict", "--depth", "--json")
ael("committed-semantic-violation-base-strict", "check", "--strict", "--base", baseline_commit, "--json")
command("committed-body-external-test", ["node", "tests/answer.test.mjs"], expected=1)
ael("semantic-change-structural-diff", "diff", "--base", baseline_commit, "HEAD", "--json")
before_ignore = command("before-ignore-commit", ["git", "rev-parse", "HEAD"]).stdout.strip()
ignored_content = "export const ignoredContract = 1;\n"
(root / "src/ignored.js").write_text(ignored_content)
(root / ".ael/kcl.mod").write_text(manifest.replace('ignore = ["tests/**"]', 'ignore = ["tests/**", "src/ignored.js"]'))
ael("added-ignore-new-unowned-source", "check", "--yes", "--strict", "--json")
git("add", ".ael/kcl.mod", "src/ignored.js")
git("commit", "-q", "-m", "Probe semantic diff coverage weakening classification")
ael("added-ignore-diff", "diff", "--base", before_ignore, "HEAD", "--fail-on-breaking", "--json")
greenfield = Path(tempfile.mkdtemp(prefix="ael-research-greenfield-"))
command("greenfield-git-init", ["git", "-C", greenfield, "init", "-q"])
command("greenfield-init", [binary, "--no-daemon", "--root", greenfield, "init"])
greenfield_source = '''import ael
import ael.ref
ael.Requirement("refund_window") {
    title = "Refund window"
    statement = "Allows customers to request refunds within thirty days of payment."
}
ael.Component("refund_service") {
    title = "Refund service"
    statement = "Handles customer refund requests under the thirty-day refund policy."
    satisfies = [ref.requirement("refund_window")]
}
'''
(greenfield / ".ael/system.k").write_text(greenfield_source)
command("greenfield-no-implementation-strict", [binary, "--no-daemon", "--root", greenfield,
        "check", "--strict", "--depth", "--json"], mutations={".ael/system.k": greenfield_source})
summary = dict(timestamp=datetime.now(timezone.utc).isoformat(),
               binary=str(binary), binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
               fixture_path=str(root), baseline_commit=baseline_commit,
               cases=len(records), all_expected=True,
               results=[{k: row[k] for k in ("label", "exit", "expected")} for row in records])
(output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
