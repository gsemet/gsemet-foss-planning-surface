# CR-695 verification (full pass)

Result: VERIFIED
Head: 66a494917dc167c2d1480695fba8b64b95a9795c
open: none
Note: CI unit jobs skip the Chromium tests; the Excalidraw page tests are proven by the local `just check` (C7).

## Setup

- Judged SHA for every claim below: `66a494917dc167c2d1480695fba8b64b95a9795c` (`git rev-parse HEAD`, `gh pr view 833` headRefOid; `git status` clean). Base `f9f3f08b56655dcfc823715423e16ae850d16665` (PR baseRefOid).
- Gate: `work/gates/check-66a49491.log`, first line `check: format passed (0.4 s)`, last `check: passed`; handoff notes `before first push at 66a49491: just check: pass` and `just requirements-ids-check: pass`.
- CI run 51959635388, head_sha `66a4949...`, conclusion success: checks, embed, equality 1-4, report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual 1-4, visual-scope pass; real VS Code and release jobs skipped.
- Test suite not run by me. One narrow case only: the CR's new or changed tests, to prove they fail on the base's configuration (asked by the evidence plan).
- Evidence pairs: `verifier/evidence/before-after.md`. No image captured or carried.

## Claims

C1 VERIFIED at 66a4949. `node verifier/probe.js` (`git ls-files vendor` then `git check-attr diff text linguist-vendored`, no machine configuration). Head: 7 files, `diff=unset` only for `vendor/drawio/stencils.min.js` and `viewer-static.min.js` (the other 5 `unspecified`); all 7 `text=unset linguist-vendored=set`. Base: all 7 `diff=unset`. The test `only the two minified vendored files are without a diff...` fails on the base's files, passes on the head's (`new-tests-red-and-green.txt`). `git diff --numstat <empty tree> HEAD -- vendor` gives line counts for both LICENSE, both SOURCE.json and gitleaks.toml, `- -` for the two minified files.

C2 VERIFIED at 66a4949. Temporary repository with the head's `.gitattributes` and the real vendor files. A changed sha256 in `vendor/drawio/SOURCE.json` and a changed tag in `vendor/gitleaks/SOURCE.json` show `-`/`+` lines (`-  "tag": "v8.30.1",` / `+  "tag": "v0.0.0-changed",`); `viewer-static.min.js` and `stencils.min.js` show `Binary files ... differ`. Base: all four binary.

C3 VERIFIED at 66a4949. Temporary repository with the three `.gitignore` files of the head, empty template, no global or system excludes: `.env`, `.env.local`, `examples/embed-vite/.env`, `.env.local` there and `src/core/.env` ignored by `.gitignore:18:.env` or `:19:.env.*`; `example.env` and `examples/embed-vite/example.env` not ignored; no tracked `.env` file. Base: none ignored. With the files created in the head's worktree, `git status --porcelain --untracked-files=all` showed only `?? images/example.env`. The test fails on the base (`.env is not ignored`). Note: this machine's `.git/info/exclude` lists `.env`, so a plain `check-ignore` here proves nothing for that one name; probe and test leave it out.

C4 VERIFIED at 66a4949. `.env`, `.env.local`, `images/.env`, `images/.env.local`, `skills/.env`, `docs/user/.env.local`, `images/example.env` created, then `vsce ls`: head lists 263 entries, of these only `images/example.env`; base lists all of them. `npm run package` at the head with the `.env` files present (example.env removed): exit 0, `package content check: 264 entries checked, all on the allowlist`, zip entries matching `.env`: `[]`. Base `vsce package`: `ERROR  .env files should not be packaged`, exit 1. Removing `**/.env` or `**/.env.*` from the head's `.vscodeignore` makes both contract tests fail (`must exclude **/.env`, `must exclude **/.env.*`) and the listing test fail (`the package holds environment files`). All probe files removed.

C5 VERIFIED at 66a4949. `npm ci` (exit 0, tree clean), `npm ls nanoid --all`: `@excalidraw/excalidraw > nanoid@3.3.20`, `> mermaid-to-excalidraw > nanoid@3.3.20`; `myst-* > nanoid@5.1.16` (not under Excalidraw). Key-by-key compare with f9f3f08: `package.json` differs only in `overrides` (one entry `@excalidraw/excalidraw: {nanoid: ^3.3.18}`); `package-lock.json` differs only in the two nested `nanoid` entries (3.3.3 -> 3.3.20, 4.0.2 -> 3.3.20). Shipped bundle (esbuild metafile): `excalidrawPreview.js` takes `@excalidraw/excalidraw/node_modules/nanoid/index.browser.js`, the 3.3.20 copy; the embed package declares no dependency and reuses that bundle.

C6 VERIFIED at 66a4949. `npm audit --json` (development dependencies included, `verifier/audit-head.json`): 14 vulnerable package entries (3 low, 3 moderate, 8 high), no `nanoid` entry. Distinct advisories, exactly the five named: GHSA-238p-pmpm-9mq7 (katex 0.16.47, low), GHSA-r5fr-rjxr-66jc and GHSA-xxjr-mmjv-4gpg (lodash-es 4.17.21 under langium), GHSA-g3hv-75wg-m249 and GHSA-c859-jr93-m5j4 (minimatch 10.2.6). The PR body on the forge holds those five ids and no other. None is on a shipped package: with `esbuild.mjs` and `scripts/embed-package.mjs` run with every build's inputs recorded (`verifier/bundle-inputs.js`), 0 inputs from `langium`, its `lodash-es`, `minimatch`, `mermaid-to-excalidraw` or its `katex`; the VSIX holds no `node_modules`.

C7 VERIFIED at 66a4949. CI visual-2 log: `passed: diagrams/v23-excalidraw-cream-900`, `v24-...-dark-900`, `v25-...-broken-cream-900`, `v26-...-broken-dark-900`, no `failed:` line; visual 1 `excalidraw draws in the sandboxed frame...` passes; visual 1-4 `ci-visual: passed`. `git diff --name-only f9f3f08 HEAD`: no picture file. CI unit reports skip the Excalidraw page tests (`no Chromium can start here`), so those rest on the Driver's `just check` at 66a49491: `out/reports/check/unit.log` (written 15:13, head committed 14:53) has 8822 tests, 8778 pass, 0 fail, 28 skipped, no Chromium skip, with `✔` for the CSP draw, HTML export light and dark, click, theme, broken-scene and sandboxed-frame Excalidraw tests.

C8 VERIFIED at 66a4949. `check: requirements-lint passed` in the CI static log (104.1 s) and in the local gate log (296.7 s). Test diff: `package-contract.test.ts` adds two patterns to the list and two `assert.throws`; `builtPackage.test.ts` only adds a test; `repositoryFiles.test.ts` is new; no existing assertion changed. `git diff --name-only`: nothing under `vendor/` or `.github/`; `justfile` (the `audit` recipe) unchanged. New tests are run by CI and the gate: the three repositoryFiles tests `✔` in the CI static-unit report; the listing and contract tests `✔` in the local `check/security.log` (189 pass, 0 fail) and `check: security passed` in the CI static log.

## Specification, outside C1-C8

- Requirements: DELIV-050 and DELIV-051 new, separate, derived from TRUST-006; DELIV-031 S3, S4 extended and S5 new, its notes cite DELIV-034; DELIV-034 untouched; dated `log.md` entry (read in the diff).
- `CONTRIBUTING.md`: "Vendored code" and "Dependency overrides" say what section 5 asks (read in the diff).
