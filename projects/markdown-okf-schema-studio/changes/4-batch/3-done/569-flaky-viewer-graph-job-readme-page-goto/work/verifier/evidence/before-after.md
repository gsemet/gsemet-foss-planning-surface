# Before and after, CR-569

Before: base `afff57673c3414baa92325b3dd8173770f3a6f06` (detached worktree under `<worktree>/out/vb`, with a
`node_modules` junction to the head's; both removed). After: head `377d7db0523ea509d23cf7d34826dbdd54b27145`.

Reproduce, from the tree under test, after `fnm exec -- npm run compile`, with `STUDIO_REQUIRE_CHROMIUM=1`,
`NODE_OPTIONS=--require <this CR>/work/verifier/probe.js`, `PROBE_LOG=<file>`, `PROBE_HANG=1|0`:
`fnm exec -- node scripts/node-test.mjs viewer-graph out/test/site/siteLayout.browser.test.js`

| Pair | Files | Shows |
| --- | --- | --- |
| Outside hosts never answer | `before-hang.log`, `after-hang.log`, `*-hang-requests.log` | README test: fails at 30.16 s before, passes in 0.84 s after |
| Network as it is | `before-plain.log`, `after-plain.log`, `*-plain-requests.log` | README test: 1.62 s before, 0.87 s after, both pass |

After only: `videos-hang1*` and `videos-hang0*` (`videoGallery.browser.test.js`), `ci-viewer-graph-local*.log`.

No screenshot: only a test changes. Home paths in the logs are replaced by `<worktree>`.
