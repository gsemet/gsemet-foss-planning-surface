# Answers: Release v1.14.0

## A1. Start the release (owner, 2026-12-02)

The owner's words: "Tout est mergé. On va faire une release."

Everything the release ships is on `main`; no change request is left under it. The release is the
procedure's default way: the version PR is based on `main` (a stack of one).

## A2. Version (owner, 2026-12-02)

v1.14.0. The owner answered yes to that number.

## A3. Docs diagram in the notes (owner, 2026-12-02)

No docs diagram in the release notes.

## A4. The steps after the merge (owner, 2026-12-02)

The owner's word: "auto". The steering session merges the release PR and runs the steps the
procedure asks a go for, for this release only. The announcement thread stays the owner's: the
Release driver drafts it and never posts it.

## A5. The long check before the version commit (Chief of Staff ruling in the owner's name, 2026-12-02)

The long check on the exact head of `main` before the version commit is the heavy run that step 4
of the release procedure holds (the CI run of the push of `main` HEAD). No other long gate is
added.

Rulings of the Chief of Staff on the writer's open questions (2026-12-02):

- rel1140-R1 (Q1, red `visual` job on `main` HEAD 635af780, run 46893033237): the Chief of Staff re-ran the
  failed jobs once (attempt 2, 2026-12-02). Green: carry on, and the flaky `readerScrollInChromium` test
  is filed as an inbox item. Red again: the release waits for a fix to that test as a fix CR of this
  release (the owner's word is asked for it, since "auto" covers no fix); the Driver does not re-run
  further.
- rel1140-R2 (Q2): the merge does not wait for the owner to read the notes: changes after publication
  are edits to the GitHub release; the thread stays a draft until the owner posts it.
- rel1140-R3 (Q3): the owner's word "auto" stands: the steering session merges the release PR; the
  rule conflict with the release guideline ("the owner merges the version PR") is said in `04-report.md`.

## A6. The grant (owner, 2026-12-02)

The owner's word, when asked how to give the word for the irreversible steps after the merge: "Auto". Recorded as `order grant CR-538 --note "releases=1"` (the batch's budget of $180 holds; no amount of its own). P9 checked 2026-12-02: `main` has no branch rules, the repository allows only the rebase merge method, the account is `ADMIN`. The steering session's only irreversible action is the merge of the release PR; CI makes the tag, the GitHub release and the store publications (no manual tag, no `gh release create`). The announcement stays the owner's.
