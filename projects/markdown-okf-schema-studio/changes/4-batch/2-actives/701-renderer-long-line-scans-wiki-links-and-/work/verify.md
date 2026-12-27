# CR-701 verification

Result: VERIFIED (C1 to C12, and the local half of C13)
Head: 5203c73ddf13935e00d7af05f61ccba05fac998b
UNVERIFIED: "C13" (CI half only: not the Verifier's, the Driver reads it; pending when looked at)
Failed: none. PR description not judged (full pass).

## Setup

- Head 5203c73 (PR 843 `headRefOid`), base 788afd91 (PR `baseRefOid`, `HEAD~1`, holds CR-693).
- Before: own detached worktree of 788afd91 at `work/scratch/vbase`, `npm run compile`, `node_modules` by a junction to the head worktree's (package and lock files equal), the two new test files of the head copied in. Junction and worktree removed at the end.
- After: `npm run compile` then `npm run bundle` in the CR worktree. `git status --short` empty afterwards.
- Way out used: only the tests this CR adds or changes for these claims were run (cost, comparison, patch tests). No suite, lint, types or gate run.
- Gate: no long gate in chantier.yaml. `handoff CR-701`: "before first push at 5203c73: just check: pass". Log `work/just-check.log` (first line "check: format passed", last "check: passed"; it names no SHA, the note does).
- Logs, scripts and tables: `work/verifier/`, `work/verifier/evidence/`.

## Claims (all judged at 5203c73)

C1: proven. `node --import <root>/scripts/register-myst-patches.mjs --test <root>/out/test/core/render/wikiCitationCost.test.js`. Base exit 1: "characters read per character grows with the size: 100.48 then 200.49". Head exit 0: "1.00 at the size, 1.00 at twice the size". (`cost-base.log`, `cost-head.log`)
C2: proven, same runs, patched package at head. Base: `[^` 1396.98 then 2789.93, `[` 1393.43 then 2786.37 (both fail). Head: 8.00 and 8.00 for both (pass).
C3: proven, same runs. Base: "characters tried per character grows with the size: 310.52 then 610.51". Head: 3.02 then 3.01. Base 0 pass / 4 fail, head 4 pass / 0 fail.
C4: proven. Read `wikiCitationCost.test.ts` and `backtrackingCounter.ts`: counts only, replaced methods restored in `finally`. `grep -nE "Date\b|performance\.|setTimeout|hrtime|timeout|console\.time"` on both: no match (exit 1).
C5: proven. `--test-name-pattern="wiki links of a text|citations of a text"` on `scanEquivalence.test.js`, 2 pass: "40000 texts, 4356 with a link, 1828 with an address that cannot be written"; "40000 texts, 16047 with a citation, 800 after more than 89 [". The reference is `node_modules/markdown-it-myst/dist/citations.js` loaded from a `data:` address: sha256 e0636ac0..., equal to that file in the `npm pack markdown-it-myst@1.1.0` tarball, whose sha512 is the lock file's integrity; the test also asserts the loaded package differs (patched).
- Beside it, own comparison (`citations-compare.mjs`, own seed, published against patched): 300000 address-weighted texts (112270 cited) and 300000 part and line-break texts (75278 cited), 0 differences.
C6: proven. `render-compare.mjs` with the base build then the head build, `renderMyst` (HTML and diagnostics) of the same texts: 1155 tracked `*.md` files (296 under docs/, test/, tests/; 6 with a wiki link, 17 with a citation) and 4000 random documents (148 with a wiki link, 2471 with a citation), 0 errors. `cmp render-base.tsv render-head.tsv`: identical (per-text sha256 and length, 12647795 bytes of results).
C7: proven. `mystSourcePatches.test.js` at head, 5 pass: patched in the esbuild bundle and by the load hook, packages on disk not written, refused for another version, other content and a change in each replaced part, patched source left as is. Real bundle: `out/bundle/extension.js` and `renderWorker.js` hold the patched line-break test and no `match(/(\S+)$/`. After bundle and renders, installed `citations.js` still sha256 e0636ac0... (published), no patch marker.
C8: proven. PR body has whole render and scan alone, 50 and 100 KB of `[^`, `[` and the key, before and after. Own run (`measure.mjs`, one run each, fresh process, `times.tsv`), before -> after:
- render 50 KB: `[^` 1.9 s -> 122 ms (PR 1.4 s -> 164 ms); `[` 3.4 s -> 73 ms (2.9 s -> 168 ms); key 6.5 s -> 26 ms (5.6 s -> 121 ms).
- scan alone 50 KB: wiki `[` 3.0 s -> 0.2 ms (1.4 s -> 0.1 ms); parse `[^` 1.7 s -> 171 ms (1.4 s -> 89 ms); parse `[` 1.7 s -> 154 ms (1.4 s -> 99 ms); parse key 7.7 s -> 5.8 ms (5.5 s -> 5.2 ms).
- render 100 KB: `[^` 6.7 s -> 121 ms; `[` 19.9 s -> 228 ms; key 32.9 s -> 28 ms. Same orders as the PR; no after figure is worse by an order. The whole-render "after" also depends on the rest of the document (my filler differs).
C9: proven. PR "Known gaps": growth with length, mostly the parser, 200 and 400 KB figures (own: 495 and 504 ms, 987 and 1109 ms, `times-long.txt`), both scans of "Out of scope" with their figures. No scan of the specification is left out (C1 to C3).
C10: proven. Diff: "Dependency overrides" says five patches, gives the reason and when to remove; comment above `CITATIONS_MARKER` in `scripts/myst-patches.mjs` likewise. `git diff --stat 788afd91..5203c73 -- package.json package-lock.json uv.lock pyproject.toml skills docs`: empty.
C11: proven. Diff: PREVIEW-004 S4 and PREVIEW-011 S4 with verification notes, statement and title of 011 widened, `@tests_req ...#S4` on the cost and comparison tests, `@implements_req` on `patchCitations`, dated entry in `requirements/tiers/log.md`. Lint: `just-check.log` "requirements-lint passed (416.8 s)" at 5203c73 (handoff note), not rerun.
C12: proven. Changelog figures 5.0 s -> 0.2 s, 10.8 s -> 0.2 s, 24.5 s -> 0.1 s and "200 KB of `[` about half a second" are all in the PR body (227 ms, 216 ms, 124 ms, 559 ms).
C13: UNVERIFIED for the CI half. Local half: handoff note "before first push at 5203c73: just check: pass", log ends "check: passed". CI: `gh pr checks 843` showed only visual-scope passed, the others pending; the Driver's to read.

## Posted PR body

`gh pr view 843 --json body` equals `work/pr-body.md` but for the last empty line.
