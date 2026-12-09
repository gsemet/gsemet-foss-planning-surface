# Diagnosis: heavy run 48379955854, integration (1) red twice

Verdict: flake not related to CR-581. No code change proposed on this branch.

## Evidence

1. Neither new scenario ran in the failing job.
   - `test/shared/trustedParts.ts`: integration part 1 = trusted part 1, whose steps (list at lines 15-26)
     do NOT include `real-input`. `real-input` (and so `pending-link-click` / `pending-link-hide-show`)
     runs only in trusted part 2 = integration (2), in its own VS Code window. That job passed.
   - Both failures are in part 1, before any state the scenarios could leave. A scenario cannot leave
     state in a window it never ran in.
2. Failure 1 (`stock-coexistence`, 18:58:00, step 5 of part 1, 1930 ms in):
   - The branch's test-side changes are only in `test/integration/realInput/*` and `extensionApi.ts`;
     `stockCoexistence.test.ts` is untouched.
   - Fixture `preview-other.md` has no frontmatter at all (`# Second Preview Fixture`, one line), and
     `preview.md` has none either. The re-post (`repostPatchedTable`) needs `page.patchedPropertiesTable`,
     set only by `patchPropertiesTable` on a frontmatter table patch: it is undefined here, so the
     onReady hook returns at once. `enrichLinks` on a document with no links does what main does
     (success path unchanged; the new try/catch only acts on a throw, and nothing logged one).
   - The diff touches no code that sets or reads `phase` / `status` of the build queue
     (`src/core/render/buildQueue.ts`, `renderPipeline.ts` untouched). The observed state
     (`phase ready`, `status pending`, requestId 1, doc preview-other.md) is the build queue's own
     state, read via `getActivePreviewForTests`.
   - The assertion is a race by construction: it holds only while `vscode.openWith` returns and the test
     reads the state before the 2 s test render delay ends and before the pending placeholder is
     flagged ready. Commit d4bf3d96 (2026-12-08, "stop three tests from failing at random and explain
     two others") added the `openWithState()` message to exactly these two assertions because of an
     earlier unexplained intermittent failure of this step. This run is that known intermittent
     failure, caught with its dump, before this branch.
3. Failure 2 (`comment-write`, `repairOnSave`, rerun, step 38 of part 1):
   - Test body: a temp `old.md`/`clean.md` in a plain text editor, `files.save`, then the `undo`
     command and `document.getText() === old + "Added.\n"`. No Studio preview, no frontmatter, no
     link, no re-post involved. None of the files it touches are in the diff (`git diff
     origin/main..HEAD --stat -- src` has nothing about comments or save repair).
   - The step is new: `repairOnSave` came with a5f4b439, the commit just below this branch's base
     61ad844b; main's only green heavy run since (48343209136, 61ad844b) is a single sample.
     The `undo` after a save depends on editor focus and on the save-participant edit being a
     single undo stop: timing-sensitive on a loaded xvfb runner.
   - Same job passed the same step... not observable: failure 1 stopped the first attempt before
     reaching it, so this step ran once on this branch, and failed. One sample each side cannot
     prove independence from the branch, but see 1 and the no-overlap above.
4. Other heavy runs this day (48382173595 on 3315252, 48377165374 on e39bd77, other CRs, same base)
   failed on `static` / `security`, not integration: no comparison on these steps available.
5. In the rerun, `stock-coexistence` passed (3227 ms) on the same head 3d3b2d8; the first failure is
   therefore not deterministic on this head.

## What I did not run

No test or gate was run by me (no code change, the failures are CI-only, in a real xvfb VS Code
window). Logs read: work/ci-48379955854.log lines 134-183, work/ci-48379955854-2.log STEP lines.

## Proposed action

- "Flake not related": rerun integration (1) once more on the head; if both steps pass, record the two
  as pre-existing intermittents (not CR-581's) and hand over.
- If the owner wants certainty: dispatch `gh workflow run ci.yml --ref <main-based branch> -f heavy=true`
  twice on main (or on a throwaway branch at origin/main) and see whether `comment-write` /
  `stock-coexistence` fail there at similar frequency.
- Possible hardening (separate CR, not this one): in `commentWrite.test.ts` wait for the active editor
  to be `document` before `undo`, and in `stockCoexistence.test.ts` accept `ready` + `pending` of the
  placeholder (or check `html` first).
