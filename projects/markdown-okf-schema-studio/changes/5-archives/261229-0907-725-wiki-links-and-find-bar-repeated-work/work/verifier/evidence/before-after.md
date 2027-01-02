# CR-725 before and after

Before: `c83b8613fa95ea9d98b5671aff1dfc8179dbcc00` (merge base with main), in a detached worktree
removed at the end. After: `c104449ca617a1b4286d59994e01cff5ed5d9e52`.
No screenshot: the change is one of performance, nothing new shows on screen.

| Pair | Files | What it shows |
| --- | --- | --- |
| New tests | `tests-before.txt`, `tests-after.txt` | 10 of 13 fail before, 13 of 13 pass after |
| Real VS Code window 1.151.0 | `real-window-before.txt`, `real-window-after.txt` | searches done again and find bar blocks read |
| Find bar times, 2 MB page, run 1 | `c2-before.txt`, `c2-after.txt` | medians in ms |
| Find bar times, run 2 | `c2-before-2.txt`, `c2-after-2.txt` | medians in ms |
| Enter alone, 1 s pause before each | `c2-enter-paused-before.txt`, `c2-enter-paused-after.txt` | Enter about unchanged |

How to reproduce (in the worktree, after `npm run compile`; for the before, the two new test files of
`c104449` are copied into the base checkout):

- Tests: `env STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node scripts/node-test.mjs verifier out/test/session/wikiSearchKept.requirements.test.js out/test/page/findBarReadsInChromium.test.js`
- Real window: `node <work>/verifier/probe-real-window.cjs <worktree> <Code.exe> <node_modules> <empty scratch folder>`,
  after `npm run compile` and `node esbuild.mjs`. A file created under a folder of `files.watcherExclude`
  is not reported: a kept answer stays as it was, a new search would find the file.
- Find bar times: `work/coder/measure/c2-find-bar.cjs` (the Coder's script, run again here);
  Enter alone: `<work>/verifier/c2-enter-paused.cjs`.

The wiki link times of C1 (10,001 files) were not measured again: they are the ones of
`work/coder/measure/` (before on `68d0e104`, after on the code of the first round).
