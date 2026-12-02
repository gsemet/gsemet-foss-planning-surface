Open VSX refuses markdown-okf-schema-studio 1.14.0: its secret scan finds a "gcp-api-key" in the bundled Excalidraw

Steps:
1. Re-run the failed job of Release VSIX run 46906766507 (attempt 3, 2026-12-02 15:29Z): step "Publish to Open VSX", `npx --no-install ovsx publish --trusted-publishing --skip-duplicate --packagePath out/reports/package/markdown-okf-schema-studio.vsix`.
2. Read the step's log (`gh run view 46906766507 --log-failed`), then `curl https://open-vsx.org/api/GaetanSemet/markdown-okf-schema-studio/1.14.0`.

Expected: the VSIX is accepted and open-vsx 1.14.0 answers 200 (1.13.0 does).

Actual: attempt 3 no longer says "Registry is in read-only mode" (attempts 1 and 2); the registry accepted the trusted-publishing token and its scan refused the file:
`Extension publication blocked: Potential secret found in extension/out/bundle/excalidrawPreview.js:1 (rule: gcp-api-key, entropy: 4.680027): AIz***0RU.`
The open-vsx API answers 404 for 1.14.0 at 15:29Z. Out: tag v1.14.0 (afe15734), GitHub release, Marketplace 1.14.0.

Lead (read-only, not a fix): node_modules/@excalidraw/excalidraw 0.18.1 (dist/prod/chunk-ZUYEQ4TG.js) holds the public Firebase web config of excalidraw.com (`VITE_APP_FIREBASE_CONFIG: {"apiKey":"AIza…"}`); the page bundle script scripts/excalidraw-bundle.mjs inlines it into out/bundle/excalidrawPreview.js. It is a public client key, not a secret, but the scan has no allow for it. Ways out: a bundling step that removes or splits that string (a release 1.14.1), or an Open VSX side exception; the choice is the owner's.
