"""Disposable acceptance-state simulation. Never applies or accepts a real model.

Usage: python3 run.py /absolute/path/to/@prodshape/cli/dist/bin.js
Copies public shop sources to a temporary directory, validates copies with the
released CLI, then evaluates an in-memory protocol. Identity is self-asserted.
"""
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SHOP = HERE.parent / 'explorer' / 'models' / 'shop'
CLI = Path(sys.argv[1]).resolve()
SOURCE_REVISION = '73206cd3f530ead361e73221e17f50f5126f1cce'


def digest(value):
    return 'sha256:' + hashlib.sha256(value).hexdigest()


def fingerprint(root):
    # Research tree fingerprint, NOT a normative PDaC digest format. Include
    # config so a validation-policy edit cannot silently reuse the review.
    paths = [root / '.product/config.yaml', *sorted((root / 'docs/product/model').rglob('*.md'))]
    records = [{'path': p.relative_to(root).as_posix(),
                'digest': digest(p.read_bytes().replace(b'\r\n', b'\n').replace(b'\r', b'\n'))}
               for p in paths]
    return digest(json.dumps(records, sort_keys=True).encode())


def validate(root):
    before = fingerprint(root)
    p = subprocess.run(['node', str(CLI), 'validate'], cwd=root,
                       capture_output=True, text=True)
    assert fingerprint(root) == before, 'Candidate changed during structural validation'
    return {'command': ['node', str(CLI), 'validate'], 'exit': p.returncode,
            'candidate': before, 'stdout': p.stdout, 'stderr': p.stderr}


@dataclass
class Simulator:
    base: str
    definition: str
    receipts: dict = field(default_factory=dict)
    writes: int = 0

    def accept(self, request_id, review, root, validation, principal):
        # Every field here is a local assertion. This does not authenticate a
        # person, authorize a real change, verify a PR, or commit a transaction.
        if not principal.get('authenticated') or principal.get('id') != 'simulated-owner':
            return {'outcome': 'denied', 'reason': 'No permitted asserted principal'}
        # Compare request values, not caller-owned mutable dictionaries.
        payload = json.dumps({'review': review, 'principal': principal['id']}, sort_keys=True)
        known = self.receipts.get(request_id)
        if known:
            if known['payload'] != payload:
                return {'outcome': 'denied', 'reason': 'Request ID reused for different content'}
            return {'outcome': 'replayed', 'receipt': dict(known['receipt'])}
        if review['base'] != self.base:
            return {'outcome': 'denied', 'reason': 'Accepted base changed after review'}
        if review['candidate'] != fingerprint(root):
            return {'outcome': 'denied', 'reason': 'Candidate content changed after review'}
        if validation['candidate'] != review['candidate']:
            return {'outcome': 'denied', 'reason': 'Validation result concerns different content'}
        if validation['exit'] != 0:
            return {'outcome': 'denied', 'reason': 'Candidate failed structural validation'}
        # A supplied exit code is not trustworthy in a real system. The runner
        # below invokes the CLI itself; the simulator only tests state ordering.
        self.definition = review['candidate']
        self.writes += 1
        self.base = f'simulation:state:{self.writes}'
        receipt = {'simulation': True, 'reviewedBase': review['base'],
                   'candidate': review['candidate'], 'resultingState': self.base,
                   'assertedPrincipal': principal['id']}
        self.receipts[request_id] = {'payload': payload, 'receipt': dict(receipt)}
        return {'outcome': 'simulated-recorded', 'receipt': receipt}


with tempfile.TemporaryDirectory(prefix='pdac-acceptance-simulation-') as temporary:
    base = Path(temporary) / 'base'
    candidate = Path(temporary) / 'candidate'
    changed = Path(temporary) / 'changed-after-review'
    invalid = Path(temporary) / 'invalid'
    for root in (base, candidate, changed, invalid):
        shutil.copytree(SHOP / 'docs/product/model', root / 'docs/product/model')
        (root / '.product').mkdir()
        shutil.copy2(SHOP / '.product/config.yaml', root / '.product/config.yaml')
    relative = Path('docs/product/model/business-rules/br-refund-001.md')
    original = (candidate / relative).read_text()
    revised = original.replace('Customers need a predictable window; finance needs a bounded liability.',
                              'Customers need a predictable window; finance needs a bounded liability. '
                              'This research candidate clarifies that rationale without changing the thirty-day rule.')
    assert revised != original
    (candidate / relative).write_text(revised)
    (changed / relative).write_text(revised + '\n## Research note\n\nChanged after simulated review.\n')
    (invalid / relative).write_text(revised.replace('type: business-rule', 'type: unsupported-artifact'))
    validations = {name: validate(root) for name, root in
                   [('baseline', base), ('candidate', candidate), ('changed', changed), ('invalid', invalid)]}
    assert all(validations[n]['exit'] == 0 for n in ('baseline', 'candidate', 'changed'))
    assert validations['invalid']['exit'] != 0
    initial = fingerprint(base)
    review = {'base': 'simulation:state:0', 'candidate': fingerprint(candidate)}
    principal = {'id': 'simulated-owner', 'authenticated': True}
    fresh = lambda: Simulator('simulation:state:0', initial)
    cases = []

    def record(name, state, result, expected, before):
        assert result['outcome'] == expected, (name, result)
        if expected == 'denied':
            assert (state.base, state.definition, state.writes) == before
        cases.append({'name': name, 'expected': expected, 'result': result,
                      'simulatedWrites': state.writes, 'state': state.base})

    state = fresh(); before = (state.base, state.definition, state.writes)
    record('exact-reviewed-content', state,
           state.accept('request-1', review, candidate, validations['candidate'], principal),
           'simulated-recorded', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    record('content-changed-after-review', state,
           state.accept('request-1', review, changed, validations['changed'], principal), 'denied', before)
    state = fresh(); state.base = 'simulation:concurrent-state'; before = (state.base, state.definition, state.writes)
    record('concurrent-base-change', state,
           state.accept('request-1', review, candidate, validations['candidate'], principal), 'denied', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    invalid_review = {'base': state.base, 'candidate': fingerprint(invalid)}
    record('invalid-candidate', state,
           state.accept('request-1', invalid_review, invalid, validations['invalid'], principal), 'denied', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    record('stale-validation-result', state,
           state.accept('request-1', invalid_review, invalid, validations['candidate'], principal), 'denied', before)
    state = fresh()
    first = state.accept('request-1', review, candidate, validations['candidate'], principal)
    assert first['outcome'] == 'simulated-recorded'
    before = (state.base, state.definition, state.writes)
    replay = state.accept('request-1', review, candidate, validations['candidate'], principal)
    record('lost-response-and-replay', state, replay, 'replayed', before)
    assert state.writes == 1 and replay['receipt'] == first['receipt']
    before = (state.base, state.definition, state.writes)
    record('request-id-reused-for-different-content', state,
           state.accept('request-1', invalid_review, invalid, validations['invalid'], principal), 'denied', before)
    state = fresh(); mutable_review = dict(review)
    state.accept('request-1', mutable_review, candidate, validations['candidate'], principal)
    mutable_review['candidate'] = fingerprint(changed)
    before = (state.base, state.definition, state.writes)
    record('caller-mutates-original-review-object', state,
           state.accept('request-1', mutable_review, changed, validations['changed'], principal), 'denied', before)
    state = fresh()
    returned = state.accept('request-1', review, candidate, validations['candidate'], principal)
    returned['receipt']['candidate'] = 'forged-by-caller'
    before = (state.base, state.definition, state.writes)
    replay = state.accept('request-1', review, candidate, validations['candidate'], principal)
    assert replay['receipt']['candidate'] == review['candidate']
    record('caller-mutates-returned-receipt-object', state, replay, 'replayed', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    record('unauthenticated-actor', state,
           state.accept('request-1', review, candidate, validations['candidate'],
                        {'id': 'simulated-owner', 'authenticated': False}), 'denied', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    record('unpermitted-actor', state,
           state.accept('request-1', review, candidate, validations['candidate'],
                        {'id': 'simulated-agent', 'authenticated': True}), 'denied', before)
    state = fresh(); before = (state.base, state.definition, state.writes)
    record('forged-local-owner-assertion-demonstrates-no-authentication', state,
           state.accept('request-1', review, candidate, validations['candidate'],
                        {'id': 'simulated-owner', 'authenticated': True}), 'simulated-recorded', before)
    result = {'simulation': True, 'sourceRevision': SOURCE_REVISION,
              'sourceGraphSha256': digest((SHOP / '.product/generated/product-graph.json').read_bytes()),
              'fingerprintScope': 'LF-normalized model Markdown plus config; research format, not a normative digest',
              'baselineFingerprint': initial, 'review': review, 'validations': validations, 'cases': cases,
              'limits': ['No real Product Change, apply, acceptance, identity authentication, Git write or PR operation',
                         'In-memory ordering only; no crash-safe durable transaction or concurrent process proved',
                         'CLI checks structural validity, not semantic owner intent or source evidence completeness',
                         'An actor can forge every local principal/validation assertion; receipt is not authorization']}
    (HERE / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
