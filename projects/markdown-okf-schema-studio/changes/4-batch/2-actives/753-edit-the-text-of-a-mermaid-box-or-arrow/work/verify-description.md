# CR-753 PR description check: VERIFIED

Head: e82ba900747dd07999dd107979a1718a1d316fa7
Failed: none. open: none
Wording: 1 line, at the end.

Checked: PR 914 as posted on the forge (draft, mergeable, head e82ba90, base `main` at f14a3f4). The posted body
equals `pr-body.md` and `scratch/pr-body.checked-1.md` but for the Claude Code line, which the project's
guideline expects. Logs and downloads: `scratch/verifier5/`. No code, worktree or forge change; no
background task.

## Renders

- `gh api .../pulls/914` as HTML (`body.html`): the seven sections, the Mermaid block (`data-type="mermaid"`),
  the table, six images, six checked boxes. No empty section, no `STALE` mark.
- `curl` on the six image URLs and the MP4 and WebM links: all HTTP 200. The PNGs equal
  `verifier/evidence/`; the GIF, MP4 and WebM equal the files committed at e82ba90 (`cmp`).
- The head URL of the MP4 answers a Git LFS pointer, as the body says. `git ls-remote`: the `-assets`
  branch is at e3d9087, whose parent is 44e6914, so both linked commits are kept.

## Matches the diff and has proof

- Sequence diagram and Changes: the two messages exist (`hostToPage.ts`, `pageToHostMessages.ts`, routed in
  `diagramTextEdits.ts`). One new requirement and four amended (EDIT-009, WORK-019, REVIEW-091, REVIEW-088),
  the guide link, one CHANGELOG line under `## Unreleased`: in `git diff f14a3f4..e82ba90`.
- Impacts: `MAX_DIAGRAM_TEXT_LENGTH = 2000` (`diagramLabel.ts:12`); the other limits are `verify.md` C5 and its
  probe `scratch/verifier4/limits.log`.
- Screenshots carried from b6c4dc6: `git diff b6c4dc6..e82ba90` changes `diagramTextEdit.ts` by the
  Mermaid-only guard alone, and nothing in `diagramStyles.ts`.
- Clip "filmed at e247771": `verify.md` C9, C10 and the round's notes.
- Tests passed at e82ba90: `gh pr checks 914`, every job pass or skipped (`static-unit`, `visual` to
  `visual-4` included). Real VS Code scenario at e247771: `verify.md` C7; `git diff --name-only
  e247771..e82ba90` lists `docs/` only.
- Requirements and local gates: `check.log` (`requirements-lint passed`, `check: passed`) and the note
  `before first push at e82ba90: just check: pass`. Changelog: the diff. CI: the check list above.
- Review box: `chantier log CR-753` holds `r5 approved at e247771, committed as e82ba90 (no file changed
  after the review)`. This closes the point `verify.md` failed.
- No `issue:` line in `01-intent.md`, so no ticket is owed.

## Decisions and gaps

- The four decisions match the notes of rounds 1 to 4 and the code. One lacks an exception (Wording below).
- Known gaps: the unsaved tab is in `clip.md`; the outside edit is in `coder/r4.md`; no field on `.mmd`,
  PlantUML or edit mode is `verify.md` C5.
- Reopen gap, proven here by reading, not run: `diagramTextEdit.ts:218` keeps the revision written on,
  `:121` opens no field while the page shows that revision, nothing else resets it, and the revision is
  `TextDocument.version` (`host-vscode/documents.ts`), which restarts when a document is reopened. Another
  document cannot meet it: a content patch is accepted only for the page's own `documentId`.
- No `UNVERIFIED` claim in `verify.md`, and no before and after pair left uncaptured (`before-after.md`: a
  refusal and a redraw have no "before").
- Note, no change asked: the body does not name the two red real VS Code jobs of the run at e247771
  (`integration (1)`, `stress (1)`). `verify.md` judges them not this change's, and the body does not claim
  those jobs passed.

## Images

Opened at this pass: the two before and two after images, the refusal image and the GIF (first frame). Each
shows what its caption or cell says. Made-up documents; the clip's window title is `order.md - workspace -
Visual Studio Code`; no user name, no home folder.

## Wording

Requirement EDIT-142 and `docs/user/mermaid.md` keep one case out of "drawn as typed", which the body leaves out.

Wording: Autonomous decisions: "so the drawing shows what was typed; editing a label that draws a formula therefore writes it as plain text." -> "so the drawing shows what was typed (a label written as a Markdown string stays Markdown); editing a label that draws a formula therefore writes it as plain text."
