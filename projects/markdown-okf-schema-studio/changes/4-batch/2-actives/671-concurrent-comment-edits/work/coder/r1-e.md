# CR-671 round 1, package E (Copilot canvas)

Result: done. E1 done, E2 done, E3 done, E4 done.
Gate: `npx tsc --noEmit -p .`; `check:limits`, `check:boundaries`, `check:markers`, `check:exports`, `check:browser`: pass.
Gate: canvas node tests 19/19, canvas Chromium tests 7 pass, 1 skipped (WebKit not installed): pass (commands below).
Open 1, after C and D: rerun the canvas Chromium tests on their final code (built here from a snapshot taken while they worked).
Open 2, `mergeEdit` (B's file): it can apply two additions made at one point instead of refusing.
Open 3, one new test passes on the previous code too (comment box and reply through resource refreshes).

## Done

- E1: `applyAgain.ts` (new) applies the writer's edit with `mergeEdit`; replies of both to one thread go through `planReply`, the writer's last; a new invalid or orphaned thread refuses. `document.ts` `write()` rereads and retries, `SAVE_ATTEMPTS = 3`; only `CanvasConflictError` (new, `files.ts`) is retried.
- E2: the canvas keeps `REMEMBERED_TEXTS = 16` texts by version; `save` answers `held` (version of the text received); the client names it for the next save, queued ones included. The journal records the version replaced. Only the writer's comments notify.
- E3: `canvasClient.ts` `refresh()` uses `limited` instead of `readonly`, and drops a read made before a change.
- E4: tests added in `test/node-services/copilotCanvas.test.ts` and `test/embed/copilotCanvas.test.ts`. No existing assertion changed.

## Open points

1. Rerun after C and D (below).
2. `mergeEdit` reads where lines were added differently when the text also changed elsewhere and a line repeats. Reproduction: base `"Title\n\n- a\n- x\n- end\n"`, edited `"Title changed\n\n- a\n- x\n- mine\n- x\n- end\n"`, current `"Title\n\n- a\n- x\n- theirs\n- x\n- end\n"`: result holds `mine` then `theirs`; without the title change the result is `undefined`. Nothing is lost. Double replies no longer depend on it (`applyAgain` tells them apart first, because `</comment>` repeats). Not changed: not my file.
3. In the canvas a resource refresh (and a new text) patches the page in place: the document element survives it. So the box and the typed reply are kept by the previous code too, and D's reopening after a replaced page is not exercised there. The test stays as the spec's evidence item. Every other new test fails on a build of `HEAD` with the new tests.

## Open after C and D

```sh
npm run test:embed     # or: just ci-embed (shared out/ folders: run alone)
```

and the canvas node tests:

```sh
npx tsc --ignoreConfig --target ES2022 --module NodeNext --moduleResolution NodeNext --lib ES2022,DOM \
  --outDir out/pkg-e --rootDir . --strict --esModuleInterop --skipLibCheck --types node,vscode --sourceMap \
  test/node-services/copilotCanvas.test.ts
node --import ./scripts/register-myst-patches.mjs --test out/pkg-e/test/node-services/copilotCanvas.test.js
```

Chromium tests here ran in a private copy under `out/pkg-e/` (bundle and canvas built there), removed afterwards.

## For package F (requirements)

- `SwRS-MDOKFSTUDIO-DELIV-044`: its text and S2 say a stale revision is refused; it is now applied when certain, refused otherwise. S1 covers only a matching revision. The new tests use `#S1` for "applied" and `#S2` for "refused".
- `SwRS-MDOKFSTUDIO-DELIV-045`: unchanged behaviour (one notification per comment of the writer).
- `applyAgain.ts` is new: add it to the implementing files through `just requirements-update`.
- `mergeEdit.ts` and its test still carry no marker (B's note); `applyAgain.ts` is marked `DELIV-044`.
- `StRS-MDOKFSTUDIO-DELIV-006` (parent of DELIV-044) may need the same wording change.
