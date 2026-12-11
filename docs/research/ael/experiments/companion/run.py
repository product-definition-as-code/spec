#!/usr/bin/env python3
"""Bounded companion-binding probe. Mutates only newly created fixture copies."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--cli', type=Path, required=True)
parser.add_argument('--core', type=Path, required=True)
parser.add_argument('--ael', type=Path, required=True)
parser.add_argument('--shop', type=Path, default=HERE.parent / 'explorer/models/shop')
parser.add_argument('--output', type=Path, default=HERE / 'raw/qualification')
args = parser.parse_args()
source_hash = hashlib.sha256()
for path in sorted([args.shop / '.product/config.yaml', *(args.shop / 'docs/product/model').rglob('*.md')],
                   key=lambda path: path.relative_to(args.shop).as_posix()):
    source_hash.update(path.relative_to(args.shop).as_posix().encode() + b'\0' + path.read_bytes() + b'\0')
expected_source_hash = 'b0216ad45f5183978cf467cc505cc3a53dffa3f7624f85d26eaaeafec2b3c75c'
if source_hash.hexdigest() != expected_source_hash:
    raise RuntimeError('Shop source differs from the pinned research fixture; do not retain its origin claim')
if hashlib.sha256(args.ael.read_bytes()).hexdigest() != '709d3c3a6ba1678d7a7762e184a416e9dfdbe69ab4e82b37322315ca87039bc5':
    raise RuntimeError('AEL binary differs from the verified 0.1.0 research executable')
args.output.mkdir(parents=True, exist_ok=True)
workspace = Path(tempfile.mkdtemp(prefix='ael-companion-'))
shop = workspace / 'shop'
ael = workspace / 'ael'
(shop / '.product').mkdir(parents=True)
shutil.copy(args.shop / '.product/config.yaml', shop / '.product/config.yaml')
shutil.copytree(args.shop / 'docs/product/model', shop / 'docs/product/model')
(shop / '.gitignore').write_text('.product/generated/\n')
ael.mkdir()
records = []

def run(name, command, root=workspace, expected=0):
    result = subprocess.run([str(x) for x in command], cwd=root, text=True, capture_output=True, timeout=60)
    row = dict(name=name, command=[str(x) for x in command], root=str(root),
               exit=result.returncode, expected=expected, stdout=result.stdout, stderr=result.stderr)
    records.append(row)
    (args.output / f'{len(records):02d}-{name}.json').write_text(json.dumps(row, indent=2) + '\n')
    if result.returncode != expected:
        raise RuntimeError(f'{name}: expected {expected}, observed {result.returncode}: {result.stdout} {result.stderr}')
    return result

def git(root, *tail):
    return run('git-' + tail[0], ['git', '-C', root, *tail])

def commit(root, message):
    git(root, 'add', '.')
    git(root, 'commit', '-q', '-m', message)
    return git(root, 'rev-parse', 'HEAD').stdout.strip()

for root in (shop, ael):
    git(root, 'init', '-q')
    git(root, 'config', 'user.name', 'Companion research fixture')
    git(root, 'config', 'user.email', 'research@example.invalid')
run('ael-init', [args.ael, '--no-daemon', '--root', ael, 'init'])
# Reuse the refund slice from the earlier greenfield experiment. Its original
# "payment" wording is preserved as the subtle semantic mismatch probe below.
ael_source = '''import ael
import ael.ref
ael.Requirement("refund_window") {
    title = "Refund window"
    statement = "Allows customers to request refunds within thirty days of delivery."
}
ael.Component("refund_service") {
    title = "Refund service"
    statement = "Handles customer refund requests under the thirty-day refund policy."
    satisfies = [ref.requirement("refund_window")]
}
ael.Requirement("shipping_window") {
    title = "Shipping window"
    statement = "Ships confirmed customer orders within seven calendar days of payment."
}
ael.Component("shipping_service") {
    title = "Shipping service"
    statement = "Dispatches confirmed customer orders through the outbound shipping service."
    satisfies = [ref.requirement("shipping_window")]
}
'''
(ael / '.ael/system.k').write_text(ael_source)
ael_revision = commit(ael, 'Research engineering fixture; no implementation claim')
shop_revision = commit(shop, 'Unchanged ProductShape shop model research copy')

def graph():
    run('compile-shop', ['node', args.cli, 'graph', '--format', 'json'], root=shop)

graph()
nodes = json.loads((shop / '.product/generated/product-graph.json').read_text())['nodes']
by_id = {node['id']: node for node in nodes}
manifest = {
    'researchOnly': True,
    'pdac': {'sourceRepository': 'https://github.com/juangcarmona/productshape',
             'sourceRevision': '73206cd3f530ead361e73221e17f50f5126f1cce',
             'sourceProductRoot': 'examples/shop', 'serializationVersion': 'v1alpha1',
             'sourceFixtureSha256': source_hash.hexdigest(),
             'snapshotRevision': shop_revision},
    'ael': {'source': 'isolated research refund fixture; not a deployed product',
            'derivedFrom': 'experiments/ael-cli greenfield slice',
            'toolSourceRevision': 'd16d340e9c676514f8e6a0140ebd9c928a95c106',
            'snapshotRevision': ael_revision},
    'bindings': [
        {'pdacCitation': {'id': 'UC-REQUEST-REFUND', 'digest': by_id['UC-REQUEST-REFUND']['digest']},
         'aelEntity': {'kind': 'component', 'id': 'refund_service'},
         'intendedRole': 'Locate the engineering declaration intended to handle the cited refund request.',
         'relation': 'research-authored-engineering-context; not equivalence'},
        {'pdacCitation': {'id': 'BR-REFUND-001', 'digest': by_id['BR-REFUND-001']['digest']},
         'aelEntity': {'kind': 'requirement', 'id': 'refund_window'},
         'intendedRole': 'Locate the engineering claim intended to state the cited refund eligibility window and its clock origin.',
         'relation': 'research-authored-engineering-context; not equivalence'},
    ],
}
plain = shop / 'docs/research/companion.md'
plain.parent.mkdir(parents=True)
plain.write_text('# Refund engineering context\n\n'
    + '\n'.join(f'<!-- pdac:cite id="{b["pdacCitation"]["id"]}" digest="{b["pdacCitation"]["digest"]}" -->' for b in manifest['bindings'])
    + f'\n\nEngineering context: component.refund_service and requirement.refund_window at AEL fixture revision {ael_revision}.\n'
    + '\nThis document records a proposed association, not semantic equivalence, implementation or test evidence.\n')
manifest['pdac']['snapshotRevision'] = commit(shop, 'Add plain cited research consumer alongside unchanged product model')
(args.output / 'plain-cited-association.md').write_text(plain.read_text())
outcomes = []

def check(name, data, expected=0):
    path = args.output / f'{name}-manifest.json'
    path.write_text(json.dumps(data, indent=2) + '\n')
    result = run(name, ['node', HERE / 'check.mjs', shop, args.core, ael, args.ael, path, plain], expected=expected)
    parsed = json.loads(result.stdout)
    outcomes.append({'name': name, 'exit': result.returncode,
        'mechanicallyConsistent': parsed['mechanicallyConsistent'],
        'citations': [b['citationStatus'] for b in parsed['bindings']],
        'aelKeys': [b['aelStatus'] for b in parsed['bindings']],
        'plainCitations': [c['status'] for c in parsed['plainCitedDocument']['citations']]})
    return parsed

check('baseline', manifest)
wrong = json.loads(json.dumps(manifest))
wrong['bindings'][1]['aelEntity']['id'] = 'shipping_window'
assert check('wrong-but-well-formed', wrong)['mechanicallyConsistent']
missing = json.loads(json.dumps(manifest))
missing['bindings'][1]['aelEntity']['id'] = 'absent_refund_policy'
assert check('missing-entity', missing, expected=1)['bindings'][1]['aelStatus'] == 'missing'
rule = shop / 'docs/product/model/business-rules/br-refund-001.md'
original_rule = rule.read_text()
rule.write_text(original_rule.replace('30 days', '14 days'))
commit(shop, 'Probe stale cited product rule in isolated copy')
graph()
assert check('stale-citation-and-revision', manifest, expected=1)['bindings'][1]['citationStatus'] == 'stale'
rule.write_text(original_rule)
current = json.loads(json.dumps(manifest))
current['pdac']['snapshotRevision'] = commit(shop, 'Restore isolated product rule for independent probes')
graph()
renamed_source = ael_source.replace('Requirement("refund_window")', 'Requirement("refund_window_v2")').replace(
    'title = "Refund window"', 'aliases = ["refund_window"]\n    title = "Refund window"').replace(
    'ref.requirement("refund_window")', 'ref.requirement("refund_window_v2")')
(ael / '.ael/system.k').write_text(renamed_source)
current['ael']['snapshotRevision'] = commit(ael, 'Probe explicit renamed entity and alias')
renamed = check('renamed-entity-old-key', current, expected=1)
assert renamed['bindings'][1]['aelStatus'] == 'alias-only'
run('ael-native-alias-lookup', [args.ael, '--no-daemon', '--root', ael, 'inspect', 'requirement.refund_window', '--json'])
current['bindings'][1]['aelEntity']['id'] = 'refund_window_v2'
check('explicit-rename-repair', current)
# This is the original greenfield statement, differing only in the clock origin.
(ael / '.ael/system.k').write_text(renamed_source.replace('thirty days of delivery', 'thirty days of payment'))
current['ael']['snapshotRevision'] = commit(ael, 'Probe semantically different clock origin')
assert check('wrong-clock-origin', current)['mechanicallyConsistent']
summary = {'researchOnly': True, 'workspace': str(workspace), 'allExpected': True,
    'commandRecords': len(records), 'cases': outcomes,
    'knownFalseCorrespondences': ['wrong-but-well-formed', 'wrong-clock-origin'],
    'semanticCorrespondenceEstablished': False,
    'conclusion': 'Pins, citations and exact keys can be checked; correspondence remains review. Plain cited documents retain the same product citation freshness without a new binding format.'}
(args.output / 'results.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
