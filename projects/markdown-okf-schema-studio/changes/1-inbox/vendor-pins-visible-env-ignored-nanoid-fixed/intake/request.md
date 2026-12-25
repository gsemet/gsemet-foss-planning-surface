# Supply chain: visible vendor pins, ignored .env, shipped nanoid fixed

This item is the first half of `supply-chain-visible-pins-env-audit`, split on the owner's answer to supply-chain-Q4 (2026-12-25): "A. Deux CR (Recommended)". It ships first; the audit of what ships comes on top of it.

Found by the performance and security review of 2026-12-25 and by the specification of the first item, read at `main` `ac9561e8`.

Three small corrections, none of which changes what the user of the extension sees:

1. **Vendor pins show as text.** `.gitattributes` marks all of `vendor/**` as `-diff`, so `vendor/drawio/SOURCE.json` and `vendor/gitleaks/SOURCE.json`, which hold the pinned versions and checksums of the vendored files, show as binary in a diff. A change to a pin can pass a review unseen. Only the large minified files should stay `-diff`.

2. **`.env` is ignored.** The `justfile` loads `.env`, and neither `.gitignore` nor `.vscodeignore` names it. A `.env` file can be committed by accident. For the VSIX, two stops exist already (`@vscode/vsce` refuses a `.env`, and the package content check refuses an entry outside its allowlist), so there the change turns a failure of `just package` into an exclusion.

3. **The shipped `nanoid` is fixed.** `nanoid` 3.3.3, under `@excalidraw/excalidraw`, is bundled in the VSIX and in the embed package. It has three high advisories (GHSA-28wg-ghj8-5hjv, GHSA-2v37-7h3g-55p8, GHSA-xwg4-73v4-xw9w) and one moderate (GHSA-mwcw-c2x4-8c55). `just audit` does not see it, because it skips development dependencies and Excalidraw is one. An npm override scoped to `@excalidraw/excalidraw`, giving `nanoid` 3.3.18 or later in the 3.x line, was tried in a temporary copy: it moves the two nested copies to 3.3.20, changes nothing else in the lock file and removes the four advisories.

The audit that would have caught the third point is the second half, in `supply-chain-visible-pins-env-audit`.
