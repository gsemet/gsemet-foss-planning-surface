# Supply chain: visible vendor pins, ignored .env, audit of what ships

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25).

Three gaps in what a reviewer and the CI can see of the supply chain.

1. Vendor pins hidden from diffs. `.gitattributes:134` is `vendor/** -text -diff linguist-vendored`, so `vendor/*/SOURCE.json` (version, size, sha256, repository) is shown as a binary file in a pull request (`git log --stat` shows `Bin 478 -> 1441 bytes`). A pull request can change the gitleaks repository or the draw.io hashes and the reviewer sees "binary file".
2. `.env` is not ignored. `justfile:1` loads `.env`, and neither `.gitignore` nor `.vscodeignore` names it (only the maintainer's local `.git/info/exclude` does). In another clone a `.env` with tokens is one broad `git add` away from a commit.
3. The npm audit does not see Excalidraw. `just audit` runs `npm audit --omit=dev --audit-level=high` and reports 0. `@excalidraw/excalidraw` 0.18.1 is a `devDependencies` entry, yet its code ships in the VSIX (`out/bundle/excalidraw`). The full audit reports 15 advisories, 9 high, all under Excalidraw or the development tools (lodash-es, chevrotain, langium, `@mermaid-js/parser`, nanoid, minimatch). The bundle removes `@excalidraw/mermaid-to-excalidraw` (`scripts/excalidraw-bundle.mjs:23`), so most of that chain does not ship; nanoid is to check.

Wanted:
1. The pin files of `vendor/` show as text in a diff; the two large minified files stay out of diffs.
2. `.env` files are ignored by git and left out of the VSIX.
3. The audit of the CI covers every package whose code ships in the VSIX or in the embed package, bundled development dependencies included. Each advisory of today is either fixed or recorded as not shipped, with the proof, in a place the audit reads; a recorded exception does not hide a new advisory.

Not in this change: a check that downloads the vendored files again from upstream, `just update` running an unpinned `npm-check-updates`, and the Claude Code and Codex plugin catalogs serving `main`.
