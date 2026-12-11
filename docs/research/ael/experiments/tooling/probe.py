"""Exercise published CLI/core interfaces and preserve the actual outputs.

Usage: python3 probe.py /path/to/cli/dist/bin.js /path/to/core/dist/index.js
Requires Explorer's compiled lifecycle and shop models from the adjacent experiment.
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MODELS = HERE.parent / 'explorer' / 'models'
RAW = HERE / 'raw'
RAW.mkdir(exist_ok=True)
CLI, CORE = map(lambda value: str(Path(value).resolve()), sys.argv[1:3])
checks = []


def run(name, args, model='lifecycle'):
    result = subprocess.run(args, cwd=MODELS / model, text=True, capture_output=True)
    (RAW / f'{name}.stdout').write_text(result.stdout)
    (RAW / f'{name}.stderr').write_text(result.stderr)
    checks.append({'name': name, 'command': args, 'exit': result.returncode})
    return result


def cli(name, *args, model='lifecycle'):
    return run(name, ['node', CLI, *args], model)


graph = MODELS / 'lifecycle' / '.product/generated/product-graph.json'
projection = ['node', str(HERE / 'project-model.mjs'),
              str(MODELS / 'lifecycle'), CORE, str(graph)]
context1 = cli('context-first', 'context', 'LC-A', '--format', 'json')
context2 = cli('context-second', 'context', 'LC-A', '--format', 'json')
inspect = cli('inspect', 'inspect', 'LC-A', '--format', 'json')
unknown = cli('unknown-id', 'context', 'LC-NO-SUCH-ARTIFACT', '--format', 'json')
semantic1 = run('semantic-first', projection + ['LC-A'])
semantic2 = run('semantic-second', projection + ['LC-A'])
semantic_unknown = run('semantic-unknown-id', projection + ['LC-NO-SUCH-ARTIFACT'])
shop = cli('shop-context', 'context', 'UC-REQUEST-REFUND', '--format', 'json', model='shop')

with tempfile.TemporaryDirectory(prefix='ael-tooling-negative-') as temporary:
    bad = json.loads(graph.read_text())
    bad['nodes'][0]['digest'] = 'sha256:' + '0' * 64
    stale = Path(temporary) / 'stale.json'
    stale.write_text(json.dumps(bad))
    stale_result = run('stale-snapshot', projection[:4] + [str(stale), 'LC-A'])

with tempfile.TemporaryDirectory(prefix='ael-tooling-warning-policy-') as temporary:
    strict = Path(temporary) / 'model'
    shutil.copytree(MODELS / 'lifecycle', strict)
    lifecycle = strict / 'docs/product/model/lc-a.md'
    source = lifecycle.read_text().replace('status: draft', 'status: active')
    source = source.replace('transitions:\n', '- id: LOST\n  title: Lost\ntransitions:\n')
    lifecycle.write_text(source)
    with (strict / '.product/config.yaml').open('a') as config:
        config.write('validation:\n  warnings-as-errors: true\n')
    warning_validation = cli('warning-policy-validation', 'validate', model=str(strict))
    warning_projection = run('warning-policy-projection', [
        'node', str(HERE / 'project-model.mjs'), str(strict), CORE,
        str(strict / '.product/generated/product-graph.json'), 'LC-A',
    ])

assert context1.returncode == context2.returncode == inspect.returncode == 0
assert context1.stdout == context2.stdout, 'Published context is not deterministic'
assert semantic1.returncode == semantic2.returncode == 0
assert semantic1.stdout == semantic2.stdout, 'Semantic projection is not deterministic'
assert unknown.returncode != 0 and semantic_unknown.returncode != 0
assert stale_result.returncode != 0 and stale_result.stdout == ''
assert shop.returncode == 0
assert warning_validation.returncode != 0 and warning_projection.returncode != 0
assert warning_projection.stdout == '' and 'PRODUCT112' in warning_projection.stderr

context = json.loads(context1.stdout)
semantic = json.loads(semantic1.stdout)
authored = semantic['records'][0]['authored']['frontmatter']
assert authored['states'] and authored['transitions']
assert semantic['serializationVersion'] == 'v1alpha2'
assert 'states' not in context['requested'][0]
assert 'states' not in json.loads(inspect.stdout)

summary = {
    'checks': checks,
    'contextDeterministic': True,
    'projectionDeterministic': True,
    'staleJoinRefused': True,
    'unknownIdsRefused': True,
    'warningPolicyHonored': True,
    'lifecycleStatesPreservedByExistingCore': len(authored['states']),
    'lifecycleTransitionsPreservedByExistingCore': len(authored['transitions']),
    'publicContextOmitsStructuredFrontmatter': True,
    'publicInspectOmitsStructuredFrontmatter': True,
    'contextSha256': hashlib.sha256(context1.stdout.encode()).hexdigest(),
    'projectionSha256': hashlib.sha256(semantic1.stdout.encode()).hexdigest(),
    'limits': [
        'Research projection, not a normative format or approved public API',
        'References are structural; no semantic impact, implemented-behavior or execution claim',
        'No PDaC-to-AEL semantic conversion is asserted',
    ],
}
(HERE / 'results.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
