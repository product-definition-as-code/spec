#!/usr/bin/env python3
"""Compile committed experimental model snapshots; refresh originals only by explicit option."""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

base = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--cli', default=os.environ.get('PRODUCTSHAPE_CLI', '/tmp/ael-explorer-tools/node_modules/@prodshape/cli/dist/bin.js'))
parser.add_argument('--node', default=shutil.which('node') or 'node')
parser.add_argument('--refresh-source', action='store_true', help='Explicitly refresh only the experimental copies from pinned original repositories')
parser.add_argument('--productshape-source', default='/home/juan/.codex/worktrees/ael-research/productshape')
parser.add_argument('--spec-source', default='/home/juan/.codex/worktrees/ael-research/spec')
args = parser.parse_args()
productshape = pathlib.Path(args.productshape_source).resolve()
spec = pathlib.Path(args.spec_source).resolve()
models = [
    ('self', productshape, 'v1alpha1', '73206cd3f530ead361e73221e17f50f5126f1cce'),
    ('shop', productshape / 'examples/shop', 'v1alpha1', '73206cd3f530ead361e73221e17f50f5126f1cce'),
    ('lifecycle', spec / 'conformance/cases/lifecycle-valid/repo', 'v1alpha2', '6c45b0f8fbbd6117fe228999500eff86aae357dd'),
]
receipts = []
for name, original, version, revision in models:
    destination = base / 'models' / name
    if args.refresh_source:
        repository = spec if name == 'lifecycle' else productshape
        actual = subprocess.check_output(['git', '-C', str(repository), 'rev-parse', 'HEAD'], text=True).strip()
        if actual != revision:
            raise SystemExit(f'Refusing changed source revision: {name} expected {revision}, got {actual}')
        source_model = original / 'docs/product/model'
        target_model = destination / 'docs/product/model'
        if target_model.exists():
            extras = {p.relative_to(target_model) for p in target_model.rglob('*') if p.is_file()} - {p.relative_to(source_model) for p in source_model.rglob('*') if p.is_file()}
            if extras:
                raise SystemExit(f'Refusing to silently retain/delete extra snapshot files in {name}: {sorted(map(str, extras))}')
        shutil.copytree(source_model, target_model, dirs_exist_ok=True)
        (destination / '.product').mkdir(parents=True, exist_ok=True)
        config = original / '.product/config.yaml'
        if config.exists():
            shutil.copy2(config, destination / '.product/config.yaml')
        else:
            (destination / '.product/config.yaml').write_text('version: v1alpha2\nproduct-root: docs/product\nextensions:\n  prodshape:\n    generated:\n      root: .product/generated\n      commit: false\n')
    if not (destination / 'docs/product/model').is_dir() or not (destination / '.product/config.yaml').is_file():
        raise SystemExit(f'Missing committed model snapshot/config: {destination}')
    started = time.monotonic()
    command = [args.node, args.cli, '--serialization-version', version, 'graph', '--format', 'html', '--product-name', name]
    result = subprocess.run(command, cwd=destination, capture_output=True, text=True, env={**os.environ, 'GIT_CEILING_DIRECTORIES': str(base / 'models')})
    receipt = {'name': name, 'input': str(destination), 'mode': 'refresh-pinned-source' if args.refresh_source else 'committed-snapshot', 'originalSource': str(original), 'originalRevision': revision, 'serialization': version, 'command': command, 'exit': result.returncode, 'seconds': round(time.monotonic() - started, 3), 'stdout': result.stdout, 'stderr': result.stderr}
    if result.returncode:
        (base / 'compile-failure-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        print(json.dumps(receipt), file=sys.stderr)
        raise SystemExit(result.returncode)
    files = (destination / '.product/generated').glob('*')
    receipt['sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.is_file()}
    receipts.append(receipt)
    print(json.dumps(receipt))
(base / 'compile-receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
