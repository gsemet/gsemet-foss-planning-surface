# CR-661 debugger: why `check: unit` exited 1 after 1309 s at 9f11fa78
Cause: not this CR. After `preflight`'s `clean`, `out/embed/host/` does not exist, and Chromium is installed here, so
test/site/cfmSpec.browser.test.ts leaks a Chromium and its file never ends; the runner then waits on it forever.
- 4 tests of the file fail in ~200 ms ("out/embed/host/ is not built"); the 4th (line 206) takes `probe = launchOrSkip()`
  then calls `startCaptureServer()` OUTSIDE its try, so `probe.close()` (line 235) never runs; the chrome child keeps the
  node process of the file alive (BUILD_TIMEOUT_MS does not help: the test already failed).
- 1309 s is not a test result: no summary, empty junit, so node-test.mjs got `status null` (killed from outside) -> exit 1.
  Who killed it is not proved (open below).
- The other long file is test/page/editEqualityInChromium.test.js: with Chromium it runs unsharded, ~15 min (CI shards it).
open: who ended the node process at 1309 s (run-steps.sh has no watchdog; not found); base b25bc32e not run (no 2nd worktree)
  but the failing path (hostServer.ts throw, cfmSpec.browser.test.ts:206) shares no file with diagramQueue.ts.
## Reproduction (head 9f11fa78, out/ as preflight left it, host not built), bounded
1. `fnm exec -- node scripts/node-test.mjs unit "<the test:unit glob>"` in background, list children of the runner:
   at +2 min `out\test\site\cfmSpec.browser.test.js` idle (CPU 0.8 s), a lone chrome-headless-shell child, alive past
   its 15 min test timeout (checked to +23 min, then stopped by pid). Log: debugger/unit-full.log (same last line as
   preflight: "curateGallery names registered real-input captures only").
2. Alone: `fnm exec -- node scripts/node-test.mjs debug-cfm out/test/site/cfmSpec.browser.test.js`: 4 x fail in 0.2 s,
   process never exits. Log: debugger/cfm-alone.log.
## Clean unit result at this head, no project file change
`PLAYWRIGHT_BROWSERS_PATH=<empty dir> fnm exec -- node scripts/node-test.mjs unit "out/test/{build,core,host,host-memory,
host-vscode,host-web,node-services,page,session,site}/**/*.test.js"` (Chromium cannot start: its tests skip, as in the
static CI job): tests 7916, pass 7502, fail 0, skipped 413, todo 1, exit 0, 264 s. Log: debugger/unit-nobrowser.log
(its "failing tests" block is the one todo, a known 617 divergence). The Chromium files pass separately (coder r2: after
`npm run bundle` + `npm run bundle:web-host`, per directory, equality by STUDIO_EQUALITY_SHARD 1-3).
Alternative with Chromium: build both bundles first, then expect ~20 min (equality unsharded).
## Place to fix (separate CR, not this one)
test/site/cfmSpec.browser.test.ts: put `startCaptureServer` inside the try (or close the probe in a finally from line 206);
and `just check` unit runs after `compile` only, so a machine with Chromium needs the host built or Chromium hidden.
