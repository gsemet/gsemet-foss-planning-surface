# CR-693 description pass (PR 752, posted body)

Result: VERIFIED. Eight wording fixes below, none blocking. No image in the PR.
Head: 8d2f77c5fe546572b9853a80cb5f5ffabfac07c0
open: none

## Checks, all at 8d2f77c5

Posted text: `gh pr view 752 --json headRefOid,body,title` gives head `8d2f77c5...`; `diff --strip-trailing-cr` of the posted body and `work/pr-body.md` shows one trailing empty line only.

Rendering: `gh api repos/gsemet/chantier/pulls/752` as `application/vnd.github.html+json`: headings, lists, the `<details>` fold and six checked task boxes render; no image, no empty section; Internal references is last, outside the fold. No `issue:` line in the specification, so no Issues References section.

Diff: `git diff --stat 8d2f77c5~1 8d2f77c5` lists 15 files. Each Changes, Deliverables and Autonomous decisions item is in it (`t3code.json` three rows, `concepts.md`, the topics and two cards, the six docs pages, `test_host_rows.py`, `REFERENCES_TOTAL` 749_800 to 753_200 in `test_help_topics.py`). Nothing delivered is unmentioned.

Figures: 51,700 and 21,500, 3 and 6 minutes, $1.88/$3.04, $1.22/$2.05, $1.65/$1.57, "twice as many calls", $0.49 simulated match the study report (`changes/1-inbox/study-fuse-command-sequences/work/study-report.md`, lines 11, 308, 309, 311).

Gaps: proof file `docs/proofs/t3code.md` lines 285-326 and `verify.md` C4 and C5 bear the Known gaps bullets. `model-at-start` in `t3code.json` lines 188-196 has no `griller`, while the spec-writer and spec-critic rows (roles with `griller`) send to it. `verify.md` C7 was UNVERIFIED (checks pending); now `gh pr checks 752`: all six pass, `just scenario (ubuntu-latest)` included.

Decisions: `02-answers.md` gives the owner's two answers (three rows native, critics on Fable 5.2) under Human decisions, and the Chief of Staff's two defaults (`high`, several starts) under Autonomous decisions. None invented or dropped.

Test plan boxes: new test, `verify.md` C3 (passes at head, 3 fail on the base's rows); local gates "None", the AGENTS.md rule that the PR's CI is the pre-push gate; evidence, C3; review, `log CR-693`: note "r2 approved at 72474399, committed as 8d2f77c5"; verified, `log CR-693`: verdict VERIFIED at 8d2f77c5; CI green, the check list above.

Local Windows run: `log CR-693` holds no gate pass at this head, as the body says. PR 752 is based on `main` and not yet in the stack; if it joins on top, the run moves to it (AGENTS.md) and that bullet must be updated.

## Wording

Wording: Summary: "(about 3 minutes, 6 at most in the study)" -> "(about 3 minutes, 6 at most in an earlier cost study)"
Wording: Deliverables: "No screenshot: the change is in the text a command prints." ->
Wording: Blast radius: "no code change" -> "no change to the CLI's code"
Wording: Known gaps: "The Chantier Web help still says the spec-writer runs in the background." -> "The Chantier Web help and the how-chantier-works diagrams still say the spec-writer runs in the background."
Wording: Known gaps: "Not seen: an effort passed at a native start." -> "Not in the proof records: an effort passed at a native start."
Wording: Known gaps: "in a stack only the change on top owes it." -> "in a stack only the change on top owes it; this one is not yet stacked and owes it if it joins on top."
Wording: Changes: "`references/topics/grill-specify.md`, `grill-critic-steps.md`, `host-sessions-t3code.md`, `spec-writer.md`, `spec-critic.md`" -> "`references/topics/grill-specify.md`, `references/topics/grill-critic-steps.md`, `references/topics/host-sessions-t3code.md`, `references/spec-writer.md`, `references/spec-critic.md`"
Wording: Test plan: "Review: committed as `8d2f77c`" -> "Review: approved, then committed as `8d2f77c`"
