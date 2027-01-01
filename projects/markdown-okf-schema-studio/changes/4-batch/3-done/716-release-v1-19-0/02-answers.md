# Answers (the owner, 2026-12-27, through the Chief of Staff)

- Request, the owner's words: "Tu pourras finir cette nuit par une release" (finish with a release).
- Version: 1.19.0.
- Content: `main` plus PR #837 (CR-696). The other queued CRs of batch-16 resume after publication;
  none of them is merged before it.
- Merges: the owner allows the steering session to merge #837 and the version PR itself (rebase, CI
  green, full verification), which publishes, without a review of the release notes first. The owner
  reads the notes after publication.
- Procedure: `.agents/guidelines/release-process.guidelines.md` and "How to Release" in
  `CONTRIBUTING.md`. Nothing is written about a docs diagram: none.
- Owed before the version commit: the CHANGELOG reference of CR-651, if it is still missing.
- The announcement thread is posted by the owner only.

## Q1, the Copilot plugin promotion (the owner, 2026-12-27)

"Oui, lance-la": the steering session or the Release driver starts the manual `operation=promote`
dispatch of the Copilot plugin once the head of the version PR is verified, then merges and publishes.

## Order of the release (the owner, 2026-12-27, later)

"Finir les PR d'abord". This replaces the earlier content choice: the release comes after all the remaining CRs, and no CR waits for the publication.

The seven P1 items filed on 2026-12-27 after that choice stay out of batch-16 and of 1.19.0: "Apres la 1.19.0".

## D2 is superseded (Chief of Staff, 2026-12-27)

The owner: "Finir les PR d'abord". CR-717 and the okf-schema 0.22.0 CR are part of 1.19.0, as every CR of batch-16; no CR waits for the publication.

## Seven P1 and four inbox items join (the owner, 2026-12-27, later)

"Tout dans batch-16". This replaces "Apres la 1.19.0": the release waits for them too.

## Owner's later decisions (2026-12-28 and 29), recorded by the Chief of Staff

- 1.19.0 ships after every other change request of batch-16 ("Tout dans batch-16"), the diagram
  element ones, the PlantUML file read hardening and the two parser cases included. This replaces D2
  and the parts of the specification that hold other merges.
- D3 (the steering session merges by itself) was given for one earlier night: it is asked again
  before the release.

## Release notes to add (from CR-736, PR #908)

- Pairing of context tags now stays proportional to the text (not in its CHANGELOG line): name it in the release notes.

## Release notes to add (from CR-752, PR #912)

Fixed: inserting a sample no longer takes the label of a block written directly under a list, a quote, a table or a footnote.

## Release notes to add (from CR-753, PR #914)

Fixed: a double-click just after a save could open a text field on a Mermaid diagram that could never be saved.

## Release notes to add (from CR-751, PR #913)

Fixed: a slowdown on long lines in the PlantUML file-read check.

## Release notes to add (from CR-734, PR #922)

- Fixed: a comment on an element of a diagram that could not be drawn showed neither highlight nor badge.
- Fixed: lines above `@startuml` were listed as elements although the engine draws none.
- Fixed (embeddable Studio): `refresh()` left a PlantUML drawing stale after an included file changed.

## Merge and publication of 1.19.0 (the owner, 2027-01-01, 02:02 local)

Typed in the Surface CoS thread, verbatim: "Fusionne toi et fait les release tout seul". The Site
Manager read the message there. For this project it is the owner's go for the merge of PR #926 and the
publication of 1.19.0: the owner is not asked again. No check is waived: the merge waits for the
plugin promotion, a green CI, a passing `just preflight` and a VERIFIED verdict on the final head. A
bypass, a waiver or a scope change stops the release and is told to the Surface CoS. This replaces the
2026-12-31 rule that the Site Manager merges nothing on its own, for this release only.

## Waiver of the single `just preflight`, and merge (the owner, 2027-01-01, 10:16 local)

Typed in the Surface CoS thread, verbatim: "Oui à tout fini tout", answering item 1 of that thread's
question: accept, for 1.19.0 only, the local preflight run stage by stage (the single
`just preflight` fails on `out/site-cards`), after which the Surface CoS merges PR #926, which
publishes the version. The Site Manager read the message there. The Surface CoS merged #926 by rebase
at head 89db563276be (main commit e1b587186). The waiver holds for this release only; the fix is filed
in the inbox.

## Autonomy to the end of batch-16 (the owner, 2027-01-01, about 10:30 local)

Typed in the Surface CoS thread, verbatim: "Oui allez fait tout", answering a numbered list there,
read by the Site Manager. For this project: fix any defect that blocks the release (three fixes at
most); merge those fixes and any release PR once CI is green and the verification passed; publish
1.19.0, and a corrective 1.19.1 if 1.19.0 ships with a serious defect; stop and restart watchers as
needed; close batch-16 (archive, delete merged branches and worktrees). Still forbidden: publishing
with a red check, skipping a mandatory check, posting announcements, starting 1.20.0. A merge that a
chantier rule reserves to the owner's own words to the Site Manager is done by the Surface CoS, who
heard them. No standing merge grant is recorded for the Site Manager.
