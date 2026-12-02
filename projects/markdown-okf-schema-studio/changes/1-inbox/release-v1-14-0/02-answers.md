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
