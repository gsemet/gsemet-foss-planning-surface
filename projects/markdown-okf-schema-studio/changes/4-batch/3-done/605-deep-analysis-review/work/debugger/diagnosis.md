# Diagnosis: restricted-settings times out on Linux CI (run 49015954822, integration (1))

## Cause
A test fixture bug, not a product bug. The test builds its `outside` bundle root under the same
temporary folder that the Linux integration window opens as a workspace folder, so the root is not
outside any workspace folder and the extension rightly does not report it.

- `test/shared/runIsolation.ts`: `fixtureRoot()` is `/tmp` on Linux (`studio-fixtures` below the temp
  folder on Windows only) and `trustedWorkspaceDefinition()` puts it in the `.code-workspace` folders.
- `test/integration/restrictedSettings.test.ts` lines 43-49: `root = mkdtemp(os.tmpdir()/studio-restricted-)`,
  `outside = root/outside`. On Linux that is `/tmp/studio-restricted-X/outside`, inside the workspace
  folder `/tmp`. On Windows `os.tmpdir()` is not a workspace folder (only `...\studio-fixtures` is), so
  `outside` is truly outside.
- `src/core/frontmatter/fileLinks.ts` `configuredRoot` (confinement, lines 136-138): a workspace-sourced
  root inside any workspace folder is accepted, so `ignoredLinkRoots` returns `[]`, no
  `ignored-link-root` status line, and `html()` never contains `frontmatter.bundleRoot`.
- Test line 106 (compiled line 134) waits for `html().includes(USE_JAR) && html().includes(BUNDLE_ROOT)`:
  the first half holds, the second never does, so it times out after 30 s (31373 ms in the log). The
  first render, the file reading and the watcher all worked (the wait before it passed).

## Proof
`work/debugger/probe-ignored-root.cjs` (copy in `evidence/`) runs the real compiled `ignoredLinkRoots`
on a real scratch tree, bundleRoot = `<root>/outside`:

    node probe-ignored-root.cjs out/src/core/frontmatter/fileLinks.js <scratch>
    windows-layout (folders: ws only):  [{"setting":"bundleRoot","value":".../outside"}]
    linux-ci-layout (folders: tmp, ws): []

Same code, same paths; only the presence of the temp folder among the workspace roots differs.
CI log (`work/scratch/run-failed.log`, lines 920-922): step failed after 31373 ms at
`restrictedSettings.test.js:134`, no earlier error. Other candidates ruled out: JSONC reader and
watcher (the USE_JAR line and the first render do not depend on a later event), line endings, case,
fixture written before the first preview (it is, and the Windows run passes).

## Smallest fix (test only, `test/integration/restrictedSettings.test.ts`)
Create `outside` in a folder that is in no workspace folder, not under `fixtureRoot()` nor the
checkout, e.g. its own `mkdtemp` in `process.platform === "win32" ? os.tmpdir() : "/var/tmp"`
(`/var/tmp` is not a workspace folder on Linux or macOS), keep `ws` under `os.tmpdir()`, and remove
both in `finally`. Better still, assert in the test that `outside` is not within any
`vscode.workspace.workspaceFolders` entry before using it, so a layout change fails with a clear
message. macOS: `os.tmpdir()` is `/var/folders/...`, `shortTemporaryRoot()` is `/tmp`, so the current
test would not collide there either; `/var/tmp` is also safe.
Not run: the fixed test on Linux (no Linux here); the CI re-run of `integration (1)` after the fix is the check.
