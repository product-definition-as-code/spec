// Disposable experiment adapter, not an accepted interchange format or API.
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';

const [shop, corePath, aelRoot, aelBinary, manifestPath, plainDocument] = process.argv.slice(2);
if (!plainDocument) {
  console.error('Usage: node check.mjs SHOP CORE_ENTRY AEL_ROOT AEL_BINARY MANIFEST PLAIN_DOCUMENT');
  process.exit(2);
}
try {
  const manifest = JSON.parse(await readFile(manifestPath, 'utf8'));
  if (manifest.researchOnly !== true) throw new Error('Only research manifests are accepted');
  if (!Array.isArray(manifest.bindings) || manifest.bindings.length === 0) {
    throw new Error('At least one explicit research binding is required');
  }
  const core = await import(pathToFileURL(resolve(corePath)).href);
  const repo = await core.openRepository(resolve(shop));
  const baseline = await core.validateBaseline(repo);
  const blocking = core.blockingDiagnostics(
    [...repo.configDiagnostics, ...baseline.diagnostics], repo.config.validation['warnings-as-errors'],
  );
  if (blocking.length) throw new Error(JSON.stringify(blocking));
  const graphPath = resolve(shop, '.product/generated/product-graph.json');
  const supplied = JSON.parse(await readFile(graphPath, 'utf8'));
  if (JSON.stringify(supplied) !== JSON.stringify(core.buildGraphJson(baseline.graph))) {
    throw new Error('The compiled shop graph does not match the currently validated source');
  }
  const aelCheck = JSON.parse(execFileSync(aelBinary,
    ['--no-daemon', '--root', aelRoot, 'check', '--strict', '--depth', '--json'], { encoding: 'utf8' }));
  const aelInspect = JSON.parse(execFileSync(aelBinary,
    ['--no-daemon', '--root', aelRoot, 'inspect', '--all', '--json', '--max-tokens', '0'], { encoding: 'utf8' }));
  const entities = aelInspect.matches.map(match => match.entity);
  const revisions = [['pdac', shop], ['ael', aelRoot]].map(([side, root]) => {
    const observed = execFileSync('git', ['-C', root, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
    const dirty = execFileSync('git', ['-C', root, 'status', '--porcelain', '--untracked-files=all'], { encoding: 'utf8' });
    return { side, pinned: manifest[side].snapshotRevision, observed,
      matches: observed === manifest[side].snapshotRevision, clean: dirty === '' };
  });
  // These are direct API inputs from a research JSON object. This is not a new
  // normative PDaC carrier. The plain-document comparison below uses its parser.
  const records = manifest.bindings.map((binding, index) => ({
    ...binding.pdacCitation, source: manifestPath, line: index + 1, form: 'inline',
  }));
  const citations = core.verifyCitations(records, baseline.artifacts);
  const bindings = manifest.bindings.map((binding, index) => {
    const key = binding.aelEntity;
    const exact = entities.find(entity => entity.key.kind === key.kind && entity.key.id === key.id);
    const aliases = entities.filter(entity => entity.key.kind === key.kind && entity.aliases?.includes(key.id));
    return { ...binding, citationStatus: citations[index].status,
      citationDiagnostics: citations[index].diagnostics,
      aelStatus: exact ? 'exact-key-present' : aliases.length ? 'alias-only' : 'missing',
      aelEntityObserved: exact ?? null, aliasCandidates: aliases.map(entity => entity.key),
      semanticCorrespondence: 'not-assessed-by-these-mechanisms' };
  });
  const plain = await core.parseCitations(resolve(plainDocument), resolve(shop));
  const plainResults = core.verifyCitations(plain.records, baseline.artifacts);
  const mechanicallyConsistent = revisions.every(pin => pin.matches && pin.clean)
    && bindings.every(binding => binding.citationStatus === 'current' && binding.aelStatus === 'exact-key-present');
  const result = {
    researchOnly: true, mechanicallyConsistent,
    sourceIdentityClaims: { pdac: manifest.pdac, ael: manifest.ael },
    originClaimsAuthenticated: false, revisions,
    compiledShopGraphMatchesCurrentSource: true, aelCheck, bindings,
    plainCitedDocument: { parseDiagnostics: plain.diagnostics, citations: plainResults,
      aelReferenceAssessment: 'ordinary prose; no AEL reference parser is supplied by ProductShape' },
    meaning: 'Consistency means clean local snapshot revision pins, source graph, citations and entity keys agree. Origin repository/revision labels are supplied claims, not authenticated here. This does not assess correspondence, implementation, authorization or test outcomes.',
  };
  process.stdout.write(core.stableJson(result));
  process.exitCode = mechanicallyConsistent ? 0 : 1;
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 2;
}
