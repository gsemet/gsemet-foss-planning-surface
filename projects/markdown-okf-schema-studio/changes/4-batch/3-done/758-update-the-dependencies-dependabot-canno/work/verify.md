# CR-758 verification
Result: VERIFIED (local evidence; the claims that only CI or a blocked tool can prove are UNVERIFIED)
Head: a7448c0278af44eaaa1cf2c5470ac86ce03fb342
Failed: none
UNVERIFIED C4 (## Gates): `just check` not run at this head; passed at 2da4168 before first push
UNVERIFIED C6 (## Gates): `just security-scan` at this head waits for the CI job `security`
UNVERIFIED C9 (## Mutation): `just mutation-core` cannot run with the locked TypeScript
UNVERIFIED C10 (## VSIX): maths unit, page and visual tests wait for CI (the KaTeX 0.19.8 part is proven)
UNVERIFIED C11 (## Gates): `just audit` at this head waits for the CI job `static`
UNVERIFIED C12 (## Gates): PR CI and heavy run not finished

Base: origin/main 7daea3adec53d0b966f0532e31acbf6c26c2e102. All SHAs judged: a7448c0, unless said.
Decided deviation from the specification: no `mcp` and no `wcmatch` override (see ## Python).

## npm (a7448c0)

C1 proven. Clean `npm ci` of the head in a detached checkout, then `npm ls katex lodash-es minimatch --all`: exit 0; only katex@0.19.8, lodash-es@4.18.1, minimatch@11.0.33 (`verifier/evidence/npm-ls-clean-head.txt`). In `.github/release-tools`, after `npm ci --ignore-scripts`, `npm ls minimatch --all`: only `minimatch@11.0.33`. The head lock files hold one copy of each (parsed).

C3 proven. The `packages` maps of the locks, and `uv.lock`, parsed at 7daea3ade and a7448c0:
- root: root entry (the katex range); removed nested `commander` 8.3.0, nested `katex` 0.16.47, nested `lodash-es` 4.17.21; added `@isaacs/nonrecursive-glob-match` 1.1.15; `brace-expansion` 5.0.12 -> 5.1.6; `katex` 0.19.4 -> 0.19.8; `minimatch` 10.2.6 -> 11.0.33 (885 -> 883 entries);
- release-tools: the added glob match, `brace-expansion`, `minimatch` as above (196 -> 197);
- `uv.lock`: `docutils` 0.22.4 -> 0.23.2 and the manifest `overrides` line; 134 packages both sides.
Each is listed in the PR body.

C8 proven. In `.github/release-tools`: `npm ci --ignore-scripts` exit 0 (165 packages); `npx --no-install vsce --version` -> 4.1.1; `npx --no-install ovsx --version` -> 1.5.0. The `node_modules` I made there is removed; `git status --short` empty. Publication itself: only a real release proves it.

## Python (a7448c0)

C2 proven under the specification's fallback rule, not as its numbers are written. `uv lock --check` exit 0. One `docutils`, 0.23.2. `mcp` 1.29.0 and 1.30.0 (two copies) and `wcmatch` 8.5.2 are the same as at the base. The specification keeps a package with no safe route at its version, with the reason: `.venv/security` semgrep 1.190.0 METADATA requires `mcp==1.29.0` and `wcmatch~=8.3`, so an override to 1.30.0 / 13.x would fail `uv pip check`, which the CI job `security` runs. The PR body and CONTRIBUTING.md say so. For the 1.x line: semgrep's code names `mcp.server.fastmcp`, and hol_guard 3.63.0 requires `mcp<2`. That mcp 2.4.1 lacks that module was not checked.

`uv pip check --python .venv/security` (73 packages) and `.venv/plugin-scanner` (59): "All installed packages are compatible", exit 0 both. `pillow`: newest on PyPI today is 13.0.0.

C5 proven. Python 3.12.10, docutils 0.23.2, sphinx 9.1.1; the two test files of `just sphinx-check`: 304 passed, exit 0.

Release split tests: `uv run --no-sync pytest test/build/test_release_split.py`: 18 passed (the CR changes this check). The only test change adds `minimatch` to the expected overrides.

## VSIX (a7448c0 against 7daea3ade)

C7 proven. Both built by `npm run package` after `npm ci`, in the same detached checkout under scratch (removed after). 373 file names each, none only in one (`verifier/evidence/vsix-names-base.txt`, `vsix-names-head.txt`). Secret scan and content check passed on both.

C10 UNVERIFIED in part. Proven: the head build's `out/reports/shipped/vsix.json` holds katex 0.19.8; against the base, katex is the only shipped package that differs, 279 each (`verifier/evidence/vsix-shipped-*.json`). Not proven: unit, page and visual tests of maths; the `visual*` jobs are pending, so no picture of a formula is judged.

Note, not a CR fault: the CR worktree's `node_modules` is stale (a build from it carries Vega 6.4.5, the head lock says 6.4.6), and my first build there left such a VSIX in its ignored `out/`. That build is not used as proof. Run `just dev` before using that worktree.

## Gates

C4 UNVERIFIED at this head. Driver's note: `before first push at 2da4168: just check: pass` (log `gates/just-check.log`, last line `check: passed`; its first line holds no SHA). The head moved by rebases since. At a7448c0 I ran the release tests only; forge checks: `static-windows`, `static-windows-unit` and `viewer-graph` pass, `static` and `static-unit` pending.

C6 UNVERIFIED for the scan passing at this head (CI job `security` pending). The semgrep comparison holds by construction: the only `uv.lock` change is `docutils`, and `uv export --only-group security` (and `plugin-scanner`) holds no `docutils`, so semgrep's environment is the base's.

C11 UNVERIFIED. `just audit` runs in the CI job `static`, pending. `gates/audit-head.txt` says passed, with no SHA.

C12 UNVERIFIED. `gh pr checks 931` at a7448c0: pass visual-scope, viewer-graph, static-windows, static-windows-unit; pending embed, equality (1-4), security, static, static-unit, visual (1-4); heavy run 53140173184 queued. Not waited for, on the order to hand over fast.

## Mutation

C9 UNVERIFIED. No mutation run (excluded by the order). Probe: `import("typescript/unstable/sync")` with the locked TypeScript 7.1.2 gives `ERR_PACKAGE_PATH_NOT_EXPORTED`; the CR's lock diff does not move `typescript`, so the fault is not the CR's. The Driver's `gates/mutation-head.txt` shows the same self-test failure. `minimatch` 11 inside Stryker stays unproven; the PR body says so.

## Public wording

C13 proven. Read the commit message, the PR body in `pr-body.md`, the CHANGELOG line and the comments of the diff: package bumps, parents and held-back versions only.
