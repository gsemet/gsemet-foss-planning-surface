# Answers: Release v1.14.1

Source: the owner's word, "Corrige et fait une release .1" (2026-12-02), given after Open VSX
refused v1.14.0. There was no grill with the owner: the eight rulings below are the Chief of
Staff's, given 2026-12-02 when this change request was handed to the Spec-writer. Each is recorded
as given; its "Why" line is the Spec-writer's reading of the ruling, for the Chief of Staff to
correct if it differs. The model is the release CR-538 of v1.14.0 (`4-batch/2-actives/538-release-v1-14-0/`);
its rulings that still hold are taken up below, the others are not.

## A1. Version (Chief of Staff, 2026-12-02)

v1.14.1, a patch: one fix, no feature. On 2026-12-02 15:57Z `origin/main` is `afe15734`, the
commit the tag v1.14.0 points to: no commit since v1.14.0. What the release ships is CR-539's
commits once merged (`fix(render): ...` and `build: ...` by its specification, section 6), and
neither is a `feat`. The tag v1.14.0 stays untouched.

Why: the owner said ".1"; the project's Commitizen map (`pyproject.toml`, `bump_map`) gives a
PATCH for `fix` and `build`; a published tag is never moved (CONTRIBUTING.md, "Recovery and
Release Notes": "Do not move the tag or bump again just to retry").

## A2. Docs diagram in the notes (Chief of Staff, 2026-12-02)

No docs diagram in the release notes.

Why: a one-fix patch has nothing a diagram would explain; CR-538's A3 said the same for 1.14.0.

## A3. Scope and the long check (Chief of Staff, 2026-12-02)

The release waits for CR-539 (`open-vsx-refuses-the-vsix-a-firebase-key`, batch-11), whose PR
the owner merges. The release PR is made after that merge, on `main` (a stack of one). The heavy
run on `main` HEAD (step 4 of the release guideline) is read as in CR-538 (its A5 and rel1140-R1):
the CI of `main` HEAD must be green before the version commit; a red CI is fixed first, never a
release on red.

Why: 1.14.1 exists to ship that fix; per-CR gates miss what lands together, and CR-538 showed a
red job on `main` HEAD that `checks` would carry into the version push.

## A4. The grant (owner, 2026-12-02, through the Chief of Staff)

The owner agreed to the plan the Chief of Staff offered: the steering session merges the release
PR alone and runs the steps the procedure asks a go for, this release only. The announcement
stays the owner's: drafted, never posted. The grant order is the Chief of Staff's (`order grant`),
not this specification's; this file records the owner's agreement only.

Why: the same shape as CR-538's A4 ("auto"), for this release only; an agent never posts in the
owner's name.

## A5. Open VSX (Chief of Staff, 2026-12-02)

The release is published only when v1.14.1 answers HTTP 200 on
`https://open-vsx.org/api/GaetanSemet/markdown-okf-schema-studio/1.14.1`, and on the Marketplace
check of record and as a GitHub release too. Open VSX had a read-only window on 2026-12-02:
re-runs of `gh run rerun <run> --failed` at least 30 minutes apart, 4 tries, then blocked to the
owner. A scan refusal on a second secret finding is a new fix, never a retry or a bypass.

Why: Open VSX is the registry 1.14.1 exists for; a read-only registry is an outage that time
ends, while a scan finding is a defect of the package that only a change ends.

## A6. Notes, clips, issue comments (Chief of Staff, 2026-12-02)

The notes say plainly that 1.14.0 never reached Open VSX and that 1.14.1 carries the fix. The two
clips filed on 2026-12-02 (inbox `clip-draw-io-and-excalidraw-drawn-from-a` and
`clip-mermaid-plantuml-and-vega-drawn-fro`) join only if approved when the PR is prepared, and
never hold the release. "Released in" comments: none for this release (issues #556 and #557 were
answered at v1.14.0); the Driver posts no comment on any issue.

Why: an Open VSX user must learn from the notes why the version jumps from 1.13.0 to 1.14.1; a
clip is a nice-to-have of features already released; CR-539 has no issue.

## A7. Repository settings (Chief of Staff, 2026-12-02)

Private vulnerability reporting is still off (the report link of `SECURITY.md` does not work).
The specification lists it as an owner action, not a release step. The owner has not answered
whether it should be enabled.

Why: a repository setting is the owner's; the release neither waits for it nor changes it.

## A8. report.md and conversation.md (Chief of Staff, 2026-12-02)

The Chief of Staff writes `report.md` and `conversation.md` into this CR's folder when it joins
the batch. The Driver needs them to draft the notes and the thread.

Why: the release-chief card has the Chief of Staff write them at the join; the thread's post 1
starts from a concrete moment that only the conversation holds.


## A9. Rulings on the Spec-writer's questions (Chief of Staff, 2026-12-02)

Appended by the Spec-writer, as the Chief of Staff gave them; this release is CR-540.

- Q1, CR-538: abandoned (`order abandon CR-538`, 2026-12-02, on the owner's words "Corrige et fait
  une release .1" and his answer "L'abandonner, la 1.14.1 la remplace"); its grant lapsed. CR-540
  runs after it; no fold-in, no redo. The new grant is the Chief of Staff's order at
  `order add --release` time ("releases=1"); the owner agreed to the plan "the steering session
  merges the release PR alone, and runs the steps the procedure asks a go for, this release only".
- Q2, Open VSX tries: the 4 tries apply only to the "Registry is in read-only mode" error; any
  other refusal is a stop to the owner. The conflict with the guideline's "re-run once" is stated
  in `04-report.md`.
- Q3, clips: the owner approves the clips. An approved clip goes where the guideline's step 3 and
  step 7.1 put it (its GIF the picture of a highlight in `release-notes.md`, its MP4 dragged into
  the release at that highlight), as a short highlight that says these 1.14.0 features reach Open
  VSX users with 1.14.1. A clip not approved when the PR is prepared stays out and holds nothing.

## The grant (Chief of Staff, 2026-12-02)

A10. The owner, "Corrige et fait une release .1" (2026-12-02), agreed to the plan I offered: the steering session merges the release PR alone and runs the steps the procedure asks a go for, this release only; the announcement stays the owner's. Order O-68, `releases=1`. Preflight `--autonomous-releases 1` passed; P9's probe 5 holds as for the v1.14.0 release (`main` has no branch rules, only the rebase merge method is allowed, the account is admin). The owner merges the pull request of CR-539 (no fixes grant).
