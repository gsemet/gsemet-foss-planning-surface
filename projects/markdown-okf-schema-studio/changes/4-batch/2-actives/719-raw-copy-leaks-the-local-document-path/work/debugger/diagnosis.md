# Diagnosis CR-719: 4 failures in studioInChromium.test.js at 35a8f6a8
Cause: stale build output. `out/embed/host/` was built at 10:55, before the 12:19 rebase brought
2bbbfd56 (embedded Studio applies Ctrl+A itself). ef8600c1's walks need that. The stale page cancels
Ctrl+A and does nothing, so typed text is appended. `just check` compiles but does not rebuild bundles.
Not the CR, not origin/main, no source change needed. After `npm run bundle && npm run bundle:web-host`: 4/4 pass.
Not Windows-specific: main ef8600c1, Linux job `visual` of run 52280583057, 4/4 pass.
open: origin/main without the CR was not run locally (not needed, see "Not run"); full `just check` not rerun

## Reproduction
In the worktree, with `out/embed/host/` built from a tree older than 2bbbfd56:

    npm run compile
    node scripts/node-test.mjs breakout out/test/host-web/studioInChromium.test.js   # 4 fail

Then the same command after `npm run bundle && npm run bundle:web-host`: 4 pass.

## Evidence
- Times: bundles 10:51-10:55; reflog rebase onto ef8600c1 at 12:19:37-47; compiled test and `out/src` 12:21.
  So tests and `out/src` were new, the page the browser loaded was old.
- Edit key handler in the stale `out/embed/host/runtime-OZSNSMYF.js` (and `out/bundle/preview.js`):
  `function d(m){return zr(m,Le())?(m.preventDefault?.(),!0):!1}` (cancels, runs nothing).
- Same handler after the rebuild, no source change:
  `function d(m){let v=zr(m,Le());return v?(m.preventDefault?.(),Ri(e.context)&&h(v),!0):!1}` (runs the command).
- Source: `src/page/features/textControls.ts`, `hostEditKey`, added by 2bbbfd56.
- `git diff origin/main...HEAD -- src` does not touch the edit keys (rawCopy.ts, exportContent.ts only).
- Rebuilt run: `work/scratch/debugger-studio-rebuilt.log` (tests 4, pass 4, skipped 0, Chromium required).
- CR's own browser test on the rebuilt bundles: `work/scratch/debugger-localpaths-rebuilt.log` (11/11).
- CI on main: `work/scratch/debugger-ci-main-ef8600c1.log` (job 161687001300).

## Not run
- A separate origin/main worktree: the same CR code passes once its bundle is current, so there is
  no failure left to attribute to the CR or to main.

## Place to fix
- This CR: nothing in the code. Before the gate: `npm run bundle && npm run bundle:web-host`, then
  `just check`. The earlier `just check` ran every bundle-reading test against the old bundles, so its
  other results for those tests say nothing about 35a8f6a8. The bundles in `out/` are now rebuilt.
- Project (outside this CR, present on main): `justfile` recipe `check` starts `unit` after `compile`
  only, while unit tests load `out/embed/host/`. A stale bundle gives false red, or false green.
  Candidate inbox item: have `unit` depend on the two bundle steps.
