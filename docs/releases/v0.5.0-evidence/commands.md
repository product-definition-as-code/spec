# Qualification commands

Run on 2026-12-20 under `/srv/repos/product-definition-as-code/.qual/pdac-v050-release`, with `TMPDIR` inside it, on Linux x86_64 with Node 22.22.1. `productshape/` is the source tarball of ProductShape at `8a805886b10919c60ed224b2bbcaac7baf84f488`; only its trusted operation adapter and v0.3 qualification script are used.

```sh
npm pack @prodshape/cli@0.27.0 --pack-destination artifacts
npm install --prefix toolchain --ignore-scripts --save-exact \
  ./artifacts/prodshape-cli-0.27.0.tgz pdac-conformance@1.1.0
sha256sum artifacts/prodshape-cli-0.27.0.tgz
# 27c253f0290946363a941b91f164ef2007c47c33cb40d36a98b791ca7e09da7d

CLI=$PWD/toolchain/node_modules/@prodshape/cli/dist/bin.js
RUN=$PWD/toolchain/node_modules/pdac-conformance/dist/bin.js
AD=$PWD/productshape/src/scripts/pdac-operation-adapter.mjs

# 0.5.0: spec checkout at 3b5b9ca77d36f65657c07686f2ec855400af4b17
node $RUN run --spec $PWD/spec \
  --command "node $CLI --spec-version 0.5.0 --serialization-version v1alpha2 validate --root . --consumers ." \
  --adapter-command "node $AD --cli $CLI --spec-version 0.5.0" \
  --format json --spec-version 0.5.0 --serialization-version v1alpha2 \
  --implementation-name ProductShape --implementation-version 0.27.0 \
  --implementation-artifact sha256:27c253f0290946363a941b91f164ef2007c47c33cb40d36a98b791ca7e09da7d \
  > v050-registry-conformance.json

# 0.3.0 regression: spec checkout at 197353d4ab82e107ec277458bf81354617d62e7b, default selection
node productshape/src/scripts/verify-v030-conformance.mjs --cli $CLI --runner $RUN \
  --spec spec-v030 --tarball artifacts/prodshape-cli-0.27.0.tgz --reports reports/v030
```
