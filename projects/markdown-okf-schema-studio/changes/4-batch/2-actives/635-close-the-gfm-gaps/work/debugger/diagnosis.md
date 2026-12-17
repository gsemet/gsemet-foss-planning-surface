# Diagnosis: PR #736 job visual-4 red at b332ee6 (CR-635)

Cause: the equality test is NOT the cause. `change the frontmatter` is a `todo` case that fails identically on origin/main and on the branch and never fails the job. visual-4 is red because `test/visual/capture_edit_checks.py:254` still expects the old palette button list, while this CR added `inlineCode`, `bulletList` and `numberedList` to the palette: it fails 4 scenarios (palette-slash v01, v15, v16, v17) and 4 "rendering checks failed" lines.
Fix: add `"inlineCode"` after `"strikethrough"` and `"bulletList", "numberedList"` after `"codeFence"` in that `expected` list (one line). Proved: with it, the 4 scenarios pass.
open: none

## Reproduction

Machine: this one (Windows 11, Node 24.22.2, Chromium of the project's Playwright). Branch = worktree HEAD 1257c516 (origin/main ed97ce35 + 2 commits). Main = `git archive origin/main` built in a scratch folder (removed), same `node_modules`.

1. The equality test, shard 3 (the visual-4 share: math, comments, diagrams, docs/user/review-comments.md):
   `bash work/debugger/repro.sh <checkout> <label> <first> <last>` runs, in a built checkout (`npm run compile`, `npm run bundle`, `node scripts/web-host-bundle.mjs`):
   `STUDIO_EQUALITY_SHARD=3 STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/host-web/editEqualityInChromium.test.js`
   (`--test-name-pattern` does not filter the file's tests in Node 24: the whole shard runs, about 6.5 min.)
2. The visual failure, on the branch: `npm run visual:render` then
   `uv run --no-sync --group docs python test/visual/capture.py --workers 1 --scenario palette-slash/v01-palette-popups-light-900 --scenario palette-slash/v17-palette-wraps-narrow-dark-360`
   gives `failed:` for both and `rendering checks failed: ... palette buttons are [... 'inlineCode' ... 'bulletList', 'numberedList' ...], expected [...]`. The same command on origin/main: both `passed`.

## Evidence

Equality test, 3 runs each, alternated (logs in `work/debugger/logs/`):

| run | branch (1257c516) | main (ed97ce35) |
|---|---|---|
| 1 | tests 40, pass 37, fail 0, todo 3, exit 0 | same |
| 2 | same | same |
| 3 | same | same |

- The 3 todo are the 3 `change the frontmatter` cases (math, comments, diagrams), each marked `todo` in `test/host-web/editEqualityInChromium.test.ts` (`divergenceOf`: "the Studio loads a new document after a frontmatter change (found by CR 614 lot 0)"). Node prints a todo that throws as a warning (⚠, listed under "failing tests") and exits 0: the 3 "runs" of the CI log are these 3 documents, not 3 attempts.
- Their symptom (frame.evaluate "Execution context was destroyed ... navigation", or "the Studio loaded a new document instead of patching the page") is the same on main and on the branch, with the same timings (about 3.5 s, 3.5 s then 33 to 43 s) as the CI log. It is a known pre-existing divergence, not a flake and not this CR. The CR touches no frontmatter code, and the failing path is the same with and without it.
- In the CI log the equality block ends `ℹ fail 0`; the failure that sets `ci-visual: FAILED` is `test:visual --part 4`: `failed: palette-slash/v01, v15, v16, v17` (all four are the `edit-palette-*` scenarios) and the `rendering checks failed` lines (`palette buttons are [...] expected [...]`, from `capture_edit_checks.py:256`).
- Why: `git diff origin/main..HEAD` changes `src/core/palette/paletteActions.ts` (new `inlineCode` action; `bulletList` and `numberedList` lose `menuOnly`, so they get a palette button) but not `test/visual/capture_edit_checks.py`. The same expectation fails at HEAD 1257c516 (reproduced above), so the rebase did not fix it.
- Fix proved: in a scratch copy of HEAD, only `expected` changed to `[..."strikethrough", "inlineCode", "color", ... "codeFence", "bulletList", "numberedList", "quote", ...]`: v01, v15, v16, v17 all `passed`. Scratch copies removed; the worktree is clean (`git status` empty).

## Place to fix

`test/visual/capture_edit_checks.py:254` (`expected` of `check_edit_palette`). No other list of the buttons is in `test/`, `src/` or `scripts/` (grep). Not part of this diagnosis, to decide: the todo cases hide a real divergence (frontmatter edit loads a new document) that the CR 614 follow-up owns; nothing to do in CR-635.

Not run: the other visual parts and the full part 4 (only the 4 failing scenarios and, for the equality test, the whole shard 3). `just check` not run (no project file changed).
