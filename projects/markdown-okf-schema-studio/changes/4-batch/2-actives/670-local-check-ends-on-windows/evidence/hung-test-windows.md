# A hung test leaving a real Chromium open, by hand on Windows

Measured on 2026-12-23 in the CR worktree (base `ea6babe6` plus this change's uncommitted edits),
`node scripts/node-test.mjs unit` with the limit shortened to 45 s (`STUDIO_TEST_FILE_LIMIT_MS=45000`),
on three prepared files:

- one whose test never ends, with a Chromium open;
- one whose test fails and leaves a Chromium open, so that its process stays alive;
- one that passes.

A separate observer listed the processes under each of the two hung files while the run was going,
and looked for them again after it.

```
node-test: hung-with-chromium.test.mjs is still running after the limit of 45 s for a test file: stopping it and every process it started (running test: never ends with a Chromium open)
node-test: left-open-chromium.test.mjs is still running after the limit of 45 s for a test file: stopping it and every process it started
✖ hung-with-chromium.test.mjs (45353.8406ms)
✖ fails and leaves a Chromium open (134.4377ms)
✔ adds two numbers (1.3641ms)
ℹ tests 3 / pass 1 / fail 2
node-test: FAILED, stopped at the limit of 45 s: hung-with-chromium.test.mjs, left-open-chromium.test.mjs
exit status of the runner: 1, after 46 s
processes of the file "hung" while it ran: {"node.exe":1,"chrome-headless-shell.exe":4}
processes of the file "left-open" while it ran: {"node.exe":1,"chrome-headless-shell.exe":4}
processes observed: 10; still running after the run: 0
```

The automated test `test/build/testFileLimit.test.ts` (same two cases, a child and a grandchild in
place of Chromium) passes with this change and fails against the previous `scripts/node-test.mjs`:
the run had not ended after 120 s (`'no end' !== 1`).
