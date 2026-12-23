# The CFM test without the web host bundle

`node scripts/node-test.mjs unit out/test/site/cfmSpec.browser.test.js`, on Windows with Chromium
installed, 2026-12-23. The bundle is `out/embed/host/`.

| Bundle | `STUDIO_REQUIRE_CHROMIUM` | Before | After |
| --- | --- | --- | --- |
| missing | not set | 4 failures, never exits (stopped at the 90 s limit) | 4 skipped, exit 0, under 1 s |
| missing | `1` | 4 failures, never exits (stopped at the 90 s limit) | 4 failures naming the bundle, exit 1, about 2 s |
| built | `1` | not run | 4 passed, exit 0, about 41 s |

"Before" is the test as on `ea6babe6`, run with a 90 s limit per file so that the hang ends.

Skip message (the path is shortened here):

```
the web host bundle is missing in <worktree>/out/embed/host (run `npm run bundle` then `npm run bundle:web-host`)
```

Failure message with `STUDIO_REQUIRE_CHROMIUM=1`:

```
out/embed/host/ is not built: run `npm run bundle` and `npm run bundle:web-host`
```
