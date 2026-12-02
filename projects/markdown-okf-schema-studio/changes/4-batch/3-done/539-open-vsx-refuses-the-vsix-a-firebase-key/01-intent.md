# Intent: Strip Excalidraw's Firebase key and scan the VSIX for secrets

## What the owner asked (2026-12-02, verbatim)

"Monitor la release et fix si nécessaire"

Said while v1.14.0 was being released. Open VSX refused the package; the Chief of Staff turned
the refusal into this change request (see [intake/request.md](intake/request.md)). No grill with
the owner: the Chief of Staff ruled on the choices ([02-answers.md](02-answers.md)).

## Why

Open VSX refused v1.14.0 with:

> Extension publication blocked: Potential secret found in extension/out/bundle/excalidrawPreview.js:1
> (rule: gcp-api-key, entropy: 4.680027): AIz***0RU.

The Marketplace, the GitHub release and Pages published; Open VSX still offers 1.13.0. The
string is the public Firebase web configuration of excalidraw.com, which `@excalidraw/excalidraw`
0.18.1 ships in its production build and esbuild copies into the drawer. The extension never uses
it. Nothing in the project scans the packaged VSIX, so the next release would be refused the same
way, and any other file of the VSIX could be refused later.

## Outcome

The drawer is built without that configuration, with the preview unchanged. The package step
scans every file of the VSIX with the rules a secret scan like Open VSX's applies, and fails on a
finding; the same scan runs on the shipped files in `just check`, so a finding is known before a
release is tagged. The fix ships in v1.14.1, a release change request filed after this one
merges.
