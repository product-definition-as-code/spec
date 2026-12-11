// Research-only projection. Uses the published compiler; no independent PDaC parser.
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [rootArg, coreEntry, graphArg, ...ids] = process.argv.slice(2);
if (!rootArg || !coreEntry || !graphArg || ids.length === 0) {
  console.error('Usage: node project-model.mjs ROOT CORE_ENTRY GRAPH_JSON ID...');
  process.exit(2);
}

try {
  const core = await import(pathToFileURL(resolve(coreEntry)).href);
  const repo = await core.openRepository(resolve(rootArg));
  const baseline = await core.validateBaseline(repo);
  const diagnostics = [...repo.configDiagnostics, ...baseline.diagnostics];
  const blocking = core.blockingDiagnostics(
    diagnostics, repo.config.validation['warnings-as-errors'],
  );
  if (blocking.length) throw new Error(JSON.stringify(blocking));

  // Refuse to join a previously generated graph with different current source.
  const supplied = JSON.parse(await readFile(resolve(graphArg), 'utf8'));
  const compiled = core.buildGraphJson(baseline.graph);
  if (JSON.stringify(supplied) !== JSON.stringify(compiled)) {
    throw new Error('Graph snapshot does not match the currently validated canonical model');
  }

  const byId = new Map(baseline.artifacts.map(artifact => [artifact.id, artifact]));
  const requested = [...new Set(ids)].sort();
  const records = requested.map(id => {
    const artifact = byId.get(id);
    if (!artifact) throw new Error(`Unknown artifact ID '${id}'`);
    return {
      id,
      path: artifact.file,
      digest: artifact.digest,
      authored: { frontmatter: artifact.frontmatter, body: artifact.body },
      outgoingAuthoredReferences: baseline.graph.outgoing.get(id) ?? [],
      incomingDerivedIndex: baseline.graph.incoming.get(id) ?? [],
      citation: core.emitCitation({ id, digest: artifact.digest, form: 'payload' }),
    };
  });
  process.stdout.write(core.stableJson({
    schema: 'research/ael/semantic-projection/v1',
    canonical: false,
    serializationVersion: repo.config.version,
    diagnostics,
    scope: 'Exact authored payload and reference indexes; no semantic-impact or test verdict',
    records,
  }));
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 1;
}
