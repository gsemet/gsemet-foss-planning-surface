# Answers

Short name: `walks-preview`

Decisions of the parent item's grill (its `02-answers.md`, 2026-11-26 to 2026-12-25), which hold here:
- Every declared path, both columns; a StRS that cannot be tested takes a waiver shown under both, each one agreed by the owner, one by one. Being slow or expensive is no reason.
- One change per product scope (strs-acceptance-Q1).
- A path that goes through the host gets its "Tested by" from the simulated bench running the real host logic in memory (Q2).
- Existing partial tests are completed or merged into whole walks first; new tests only for the gaps; SwRS markers kept (Q3).
- CI unchanged: acceptance and integration run on pushes to `main` and on demand (Q4).
- The strict marker rule is unchanged (2026-11-26).

Destination: running batch batch-16.
Spec critic: no (tests and requirement markers).

From the grill of `strs-walks-trust` (the owner, 2026-12-25), whose specification defines the shared bench `test/walks/`; read it:
- One test may carry both markers when the product under test is the built package itself (walks-trust-Q2).
- The waiver shows at the final coverage-mode switch, not before (walks-trust-Q1).
- Any other exception to the strict marker rule is a question to the owner.

Rules of the whole series (2026-12-26):
- The owner, walks-workspace-Q2: a walk may run over a **simulated VS Code window** (an in-memory `vscode` module around the real host code of the Studio), which `strs-walks-workspace` builds as `test/walks/vscodeWindow.ts`. Only VS Code is simulated; the acceptance walks the path in real VS Code.
- Settled by the Griller: the walks of the series run by a script of their own, `test:walks`, in the visual job `visual-3` (the shortest, 275 s), not in `test:breakout` of `visual`. No job is added. Past three quarters of its limit, the walks are spread over the visual jobs.
- Settled by the Griller: an act the writer makes outside the page (a file chosen in the system dialog, an undo in the text editor) and a state set before the walk (a missing engine file on a throwaway copy) are simulated inputs, within the strict marker rule; the acceptance makes them for real.

## Questions of the specification

1. walks-preview-Q1 (the owner, 2026-12-26): **correct the text of PREVIEW-003 S1** here (path steps and diagram): the last good page stays, marked stale, with the reason.
2. walks-preview-Q2 (Griller, 2026-12-26): **yes, it waits for `strs-walks-workspace` (CR-703)** (`depends.json` updated): the five walks use its window, no second in-memory text editor is built.
3. walks-preview-Q3 (Griller): **yes**, in the acceptance of PREVIEW-007 S2 the reduced-motion preference is set by Playwright's emulation: a state set before the walk; the page of the real VS Code window reacts to it itself.
4. walks-preview-Q4 (Griller, from walks-preview-Q1): **yes**, the title of `SwRS-MDOKFSTUDIO-PREVIEW-008`, and its text where it makes the same promise, is corrected in this change.
