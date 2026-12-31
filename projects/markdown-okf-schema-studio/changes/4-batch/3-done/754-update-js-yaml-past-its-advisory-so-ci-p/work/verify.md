# CR-754 verify: VERIFIED
Head: 2dd36a9c4a3dec2a001f70031e64c4fe413f94da
C1: met (npm ls, npm audit). C2: `just check` met; CI green UNVERIFIED (still running, the Driver's).
open: C2, "CI green" part only (section "C2").

## C1: no js-yaml in the advisory's range, the audit passes (judged at 2dd36a9)

C1 met.

Advisory (`gh api advisories/GHSA-2xrw-5p2q-h55j`): high; js-yaml `>= 4.0.0, < 4.3.3`, first patched 4.3.3 (also `>= 3.0.0, < 3.15.3`).

`npm ls js-yaml --all` in the worktree (`verifier/evidence/npm-ls-js-yaml.txt`): only 4.3.3, under `markdown-it-myst@1.1.0` and `myst-directives@1.8.1`, both requiring `^4.1.0`. `--package-lock-only` gives the same tree. `examples/embed-vite` lock: no js-yaml. `.github/release-tools` lock: none. `npm view js-yaml@4.3.3 dist.integrity` equals the lock's `sha512-Ba8qCsNX...T0rQ==`.

`npm audit --omit=dev --audit-level=high --package-lock-only --registry=https://registry.npmjs.org/`, on copies of `package.json` and `package-lock.json` (`verifier/evidence/audit-*.txt`):

| Copy | Result |
| --- | --- |
| base 9108e58b3, root | exit 1: `js-yaml 4.0.0 - 4.3.2`, high, GHSA-2xrw-5p2q-h55j |
| head 2dd36a9, root | exit 0: found 0 vulnerabilities |
| base 9108e58b3, examples/embed-vite | exit 0: found 0 vulnerabilities |
| head 2dd36a9, examples/embed-vite | exit 0: found 0 vulnerabilities |

Third part of `just audit` (`scripts/audit-shipped.mjs`), not run as such (it builds; no build here): its `judge()` on `npm audit --include=dev --package-lock-only --json` at the head (`verifier/judge-audit.mjs`), with package lists of earlier sibling builds (`verifier/evidence/shipped-lists/`): `failures: 0` (`verifier/evidence/judge-head.txt`). The report's other high advisories are on development packages or recorded as not shipped; js-yaml is not in it. The real run is CI's `static` job, pending.

## C2: `just check` passes on the rebased head and the PR CI is green (judged at 2dd36a9)

C2 partly met: `just check` pass; CI green UNVERIFIED.

- Driver's note (`chantier log CR-754`): `2026-12-31T09:23:37Z before first push at 2dd36a9: just check: pass`; `work/just-check.log` ends `check: passed`. Not rerun.
- Rebased: `git ls-remote origin` gives main = 9108e58b3 = the head's parent; `refs/pull/919/head` = 2dd36a9.
- `gh pr checks 919`, last read: pass `embed`, `security`, `visual-scope`; pending `static`, `static-unit`, `static-windows`, `static-windows-unit`, `viewer-graph`, `visual` to `visual-4`, `equality (1)` to `(4)`; skipped the real VS Code jobs, `release-check`, `toc-loop`. No failure so far.

## Scope and claims (judged at 2dd36a9)

`git diff 9108e58b3..HEAD`: one commit, `CHANGELOG.md` (+1 line under `## Unreleased`) and `package-lock.json` (the `node_modules/js-yaml` entry: version, resolved, integrity). No source change, no other dependency moves. Worktree clean.

CHANGELOG line and PR body, "which shipped packages carry js-yaml": holds.

- Canvas plugin: `scripts/copilot-canvas.mjs` bundles `host.cjs` with no js-yaml alias; the canvas list of an earlier build (CR-729 worktree, b7b404401) holds `js-yaml 4.3.2`. Bundling scripts are unchanged from there to the base (only `package.json` test scripts and a development dependency differ). With 4.3.3 installed, it carries 4.3.3 (inferred, canvas not rebuilt).
- VS Code extension: `extensionBundleOptions` aliases js-yaml to `scripts/js-yaml-shim.mjs`; the VSIX list built 2026-12-31 (CR-753 worktree) has no js-yaml.
- Embedded Studio: `browserBundleOptions` sets the same alias (`scripts/check-browser-build.mjs`); the embed list of an earlier build (CR-720 worktree) has no js-yaml.
- Vendored copies: the only dependency dists naming `YAMLException` are the nested `mermaid@11.17.2` under `@excalidraw/mermaid-to-excalidraw` (replaced by an empty module in the bundle) and `myst-parser/dist/myst.min.js` (the build uses the other dist files).
- Advisory wording ("use all the memory of its process"): matches the advisory's summary.
- PR body "Review: approved (committed as 2dd36a9)": log has `r1 inspector approved at 9108e58b3` (diff then uncommitted), then `rebase head=2dd36a9`. "CI green" box is unchecked, correctly.

No image in the PR or the evidence. No background task started. Scratch copies removed.
