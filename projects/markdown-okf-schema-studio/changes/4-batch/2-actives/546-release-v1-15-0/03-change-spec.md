# Change Specification: Release v1.15.0

## Goal

Publish version 1.15.0 on the VS Code Marketplace, Open VSX and as a GitHub release.

The procedure is the project's own and rules wherever this text is silent:
`.agents/guidelines/release-process.guidelines.md` and `CONTRIBUTING.md` ("How to Release",
"Recovering from a red heavy job", "Recovery and Release Notes"). Rulings: `02-answers.md`.
The failure cases and evidence list of CR-540's specification
(`changes/4-batch/3-done/540-release-v1-14-1/03-change-spec.md`, sections 8, 9 and 12) apply with
1.15.0 for 1.14.1, without its grant (A4) and its 1.14.1-only content.

## Facts (2026-12-04)

`v1.14.1..origin/main` at `f2fb635f`: `feat` 76231e1b (review comment threads stored in the
Markdown file) and ee14d363 (highlight only the selected text in tables and lists), `fix` 802bddee,
`build` a56486d7 (dompurify 3.4.17 to 3.5.0, advisory GHSA-qm7q-q8h9-jg8q), plus docs, test and ci
commits. CR-545 (pull request 607) adds its `fix` and its clip. Re-read both at the version commit's
parent.

## Content of the notes

- Highlight: review comments kept in the Markdown file itself, discussed as a thread with the agent,
  with the highlight on exactly the selected text; the clip (A6) as its picture.
- Fixed lines for what users of 1.14.1 could meet; the dompurify update said plainly as a security
  update of a bundled library.
- Compare old and new comment behaviour from 1.14.1's point of view: fixes to a feature that never
  shipped are not listed as fixes.
- What a user of the former `<!-- THREAD ... -->` comments sees (they still show as chips; new ones
  are never written that way) is said in the notes. Check it against the merged user documentation.
- Known limits stay in the user documentation, not in the notes' highlight.
- No docs diagram (A2), no performance claim (A8), no CR, PR, issue or requirement number.

## Steps

`just bump-version` writes 1.15.0 (a different number is reported in the hand-back);
`just changelog-refs`; notes folder `docs/releases-notes/<date>-v1.15.0/` with `release-notes.md`,
`tweet.md`, a hero image or the clip as the guideline says; `just release-notes-check`,
`just package`, `just preflight`; draft pull request `chore: version 1.15.0` with the guideline's
body and self-check. Hand back `ready` once its checks are green at a head that contains
`origin/main`.

## The owner's

Merging the version pull request; posting the announcement thread; dragging the clip's MP4 into the
GitHub release; approving any issue comment; repository settings.

## Evidence

The version files say 1.15.0; the CHANGELOG heading; `just release-notes-check`, `just package`
and `just preflight` pass at the head; the CI run of `main` HEAD named with every job read; no tag
`v1.15.0` before the merge; after it, the three channels serve 1.15.0; `04-report.md` and
`retro.md`.

## Amendment: the grant (2026-12-04)

02-answers A9: the steering session merges the version pull request, by rebase, once it is ready,
and runs the steps the procedure asks a go for, this release only. "The owner's" above no longer
includes that merge. The pull request body states the conflict with the guideline's "the owner
merges the version PR".

## Amendment: release from main now (2026-12-04, 02-answers A10)

- Base: `origin/main` (`f2fb635` or later), not CR-545's branch. Nothing waits for CR-545.
- No clip, no `Video:` line, no step 7; a hero image or none as the guideline says.
- The notes describe what `main` holds only. Nothing of pull request 607 is listed. On `main`, a
  comment on an image or a URL highlights the whole block or table: the notes claim nothing else.
- Pull request 607 is not merged while this release is under way.
- Be quick: no step beyond the procedure's.
