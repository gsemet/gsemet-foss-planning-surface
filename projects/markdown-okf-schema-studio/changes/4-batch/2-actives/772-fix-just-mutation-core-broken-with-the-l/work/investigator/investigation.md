# CR-772 investigation
Smallest change: five script and test-helper edits (section "Change"). The TypeScript import alone is not enough: four things break the chain.
Question Q1 (scope of tonight's run): all of src/core (71,112 mutants) cannot finish in one night. Which folders? Recommended: the command in "Tonight".
Risk R1: the others phase is not proven end to end with the fixes (its dry run was cut by the server restart).
Risk R2: the processor-time fix is not run.
Risk R3: the others phase may take most of the night.
Risk R4: if the others phase fails, the recipe writes no summary; see "Tonight" for the way out.
Risk R5: the sample is split at commas, so brace globs do not work.
Risk R6: 4 leftover sandboxes and sample reports stay in the worktree.

## Causes (measured on this machine, 2 January 2027)

1. TypeScript 7.1.2 (bump c18843614, 25 December): `typescript/unstable/sync` is gone. It is now `typescript/sync`, and the API changed too.
2. `test/core/comments/placementCheckCost.test.ts` has a failing `todo` test (824ea0dfb). `node --test` ignores it, but the Stryker adapter reports it as failed, so the core dry run stops, whatever the sample.
3. With all of `src/core` instrumented, 5 processor-time tests exceed their limit (bareAddresses 1, linearScans 2, disallowedHtml 1, anchoring T45 1). A small sample does not show this.
4. The others phase, on the sample, hit the 15 min dry-run limit (527 files run one at a time). Run one file at a time in its sandbox, 17 files also fail:
   - Stryker adds `// @ts-nocheck` to `vendor/drawio/viewer-static.min.js`, so the hash check fails (drawio, image, runtimeBundle and standalone tests);
   - `.github` and `images` are not copied into the sandbox (equalityJobs, howWeShip, howWeTest, siteLayout.browser);
   - the sandbox is not a git checkout (repositoryFiles), and its `node_modules` is a link (visualScope).

Windows is not a cause: the `sh` recipe lines, `rm`, the `[ ... ]` test, the env var and both report calls ran.

## Change

1. `scripts/mutation/ts7-checker.mjs`
   - Import `typescript/sync`, and `serverFS` from `typescript/fs`.
   - Give all 8 fs callbacks. `serverFS.useOS` for 7; `readFile` returns the overlay, else `serverFS.useOS` (`undefined` now means "file missing").
   - `createSnapshot({ openProjects })` once, then `snapshot.update({ fileNotifications: { changed: [file] }, ensurePrograms: true })`. Without `ensurePrograms`, a type-breaking mutant passes.
   - Prototype: `work/scratch/ts7-checker-proto.mjs`. Do not copy its disposal as is: `update` can return its base snapshot (unchanged text), which the prototype then disposes. Dispose only a snapshot that differs from the one kept.
   - Update the header comment (7.0.2, names used).
2. `scripts/mutation/node-test-preload.mjs`, `registerTest`: `if (options?.todo) return original(name, { ...options, skip: true }, fn);`
3. `test/shared/hostileInputs.ts`, `measureWork`: `if (process.env.STUDIO_NT_OUT !== undefined) return () => {};` (set only by the adapter; also avoids false kills under load; a hang is still a Stryker timeout).
4. `scripts/stryker.config.mjs`: `disableTypeChecks: "{src,test}/**/*.{ts,tsx}"`, `dryRunTimeoutMinutes: 30` (the full-core dry run took 10 of the 15 min).
5. `scripts/stryker.others.config.mjs`: `nodeTest.concurrency: 8` (bail on runs one file per process, so this only speeds the dry run), and 7 more `leftOut` files: the 6 named in cause 4 (`.github`, `images`, git, link) plus `page/editEqualityInChromium` (382 s alone, own CI job). Exact text: `work/scratch/stryker.proto2.others.config.mjs`.

With it:
- `test/build/mutationTools.test.ts`: one test that calls `selfTest()` (about 1 s), so the next TypeScript bump fails in `just check`. Nothing runs the checker there today.
- `CONTRIBUTING.md`, "Mutation testing of src/core": `typescript/sync`, the 30 min limit, and "takes hours" (the full run now takes days).
- No requirement covers these scripts (no match in `requirements/`).

Entry points: `justfile:1109` (recipe), `scripts/mutation/`, `scripts/mutation-report.mjs`.

## What is proven, and what is not

| Step | State |
| --- | --- |
| Self-test with change 1 | passed (`sample-find.log`) |
| Core phase, sample `src/core/find`, changes 1 and 2 | passed: 97 mutants, dry run 5 min 46 s, 7 min 46 s in all (`sample-find-2.log`) |
| `mutation-report.mjs --others-ranges`, then the final report | passed (13 ranges; `summary.md` written from the core results) |
| Change 4, vendor file | in the sandbox of the cut run: file unchanged, build done, drawioBundle, drawioPage, runtimeBundle and standaloneFrame pass |
| Change 3 | not run |
| Others dry run with changes 4 and 5 | not verified: cut by the restart (`others-dryrun.log`) |
| Others mutant testing | never ran |
| Full-core dry run with all changes | not run (without change 3: 5 failures, `dryrun-full-core.log`) |

Logs are in `work/scratch/` (git-ignored). Estimate from timing the files 8 at a time: 455 s wall for the others dry run.

## Tonight

- Size: about 1.1 mutants per line. render is about 19,000, comments 14,000, preview 10,500.
- Full core, core phase alone: about 17 h at today's sample speed (0.86 s per mutant), 39 h at November's (1.96 s). The others phase comes on top.
- Recommended, about 8,600 mutants, roughly 2 to 5 h for the core phase:

```
just mutation-core "src/core/edits/**/*.ts,src/core/export/**/*.ts,src/core/palette/**/*.ts,src/core/configuration/**/*.ts,src/core/state/**/*.ts,src/core/directives/**/*.ts,src/core/path/**/*.ts,src/core/navigation/**/*.ts,src/core/myst/**/*.ts,src/core/paste/**/*.ts,src/core/syntax/**/*.ts,src/core/scroll/**/*.ts,src/core/find/**/*.ts,src/core/files/**/*.ts"
```

- The run needs no merge: this worktree can run it once the change is in it. Keep the machine idle and awake.
- Before leaving it for the night, run the `find` sample to its end once (about 10 min plus the others phase). It is the shortest proof of R1.
- R4: if the others phase fails, `node scripts/mutation-report.mjs` gives a core-only summary. Delete `out/reports/mutation/others/mutation.json` first if one is left.

## Risks in detail

- R3: for a hole that survives, every covering file runs, one after the other. Several browser files take 30 to 95 s. If the night matters more than the "killed only by another layer" label, leave `*InChromium*` and `*.browser.test.js` out too (57 files, about half the summed test time).
- R6: `.stryker-tmp/sandbox-*` (git-ignored) and `out/reports/mutation/` from the prototype runs. Check for links to `node_modules` before a recursive delete. The old incremental file would be reused by the next core run.

## Evidence plan

- Kind: developer tooling fix. Nothing to see on screen, no screenshot.
- Before: the self-test line `typescript/unstable/sync does not load` (reproduced here).
- After, on the PR head: `just mutation-core "src/core/find/**/*.ts"` exits 0, with the self-test lines, both phases' "Done in" lines and the head of `summary.md`.
- After, for any wider sample: the core config with `--dryRunOnly` on all of `src/core` passes.
- `just check` passes (test helper and build test touched).
- Cannot be shown: a full `src/core` campaign (days).
