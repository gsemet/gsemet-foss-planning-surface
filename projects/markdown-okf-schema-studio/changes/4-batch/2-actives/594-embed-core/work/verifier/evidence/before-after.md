# CR-594: before and after

No visual change, so each pair is a command and its output, not an image.

- Before: `98d3a4e98516d49e1d1e76efc25bf5a228a9eba5` (origin/main, merge base).
- After: `77370537f7202da73c87371d34980a64e5451fdc` (pushed head).
- Reproduce "before": a detached worktree of the base, with the head's new tests (and, for pair 1,
  the head's `scripts/tsconfig.browser.json`, `scripts/check-browser-build.mjs` and page bundle
  script) copied in, and a link to the head worktree's `node_modules`. Compile with
  `npm run compile`, run tests with `node scripts/node-test.mjs <label> <compiled test files>`.
  The worktree was removed after the runs.

| # | Shows | Command | Before | After |
| - | ----- | ------- | ------ | ----- |
| 1 | Core and session build for a browser | `tsc -p scripts/tsconfig.browser.json`; `just check-browser` | tsc exit 1, 36 errors (`Buffer`, `process`, `require`, `NodeJS`, `node:path`) | `Browser bundles built: .artifacts/browser-build/check/`, exit 0 |
| 2 | `node:path` reaches the session bundle | esbuild `platform: "browser"` on `src/session/previewManager.ts`, no alias | `src/core/path/hostPath.ts: Could not resolve "node:path"` | bundles build (pair 1) |
| 3 | New behaviour is tested | the new and changed test files | 34 tests, 22 pass, 12 fail | 47 pass, 0 fail |
| 4 | Worker in a real Chromium | `STUDIO_REQUIRE_CHROMIUM=1`, `test/page/renderWorkerInChromium.test.ts` | `Could not resolve "src/host-memory/browserRenderWorker.ts"` | 1 pass, 0 skipped |
| 5 | Packaged extension (guard) | `just package` / `vsce package` | 263 files | 263 files, same names (hashes of mermaid chunks aside) |

Logs of the before runs: `work/scratch/base-tsc.log`, `base-bundle.log`, `base-tests.log`.
