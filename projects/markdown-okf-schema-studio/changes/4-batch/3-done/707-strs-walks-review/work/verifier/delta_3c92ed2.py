import re, sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
body = text[text.index("## Setting"):]
claims = body[body.index("## Claims") + len("## Claims"):body.index("## Amendments of the brief")].strip()
amend = body[body.index("## Amendments of the brief"):body.index("## Known gaps")].strip()

new = {
    "C3": "C3 holds. SHA 3c92ed2. `gh run view --job 161478276402 --log` (visual-3, run 52218356303): the 14 \"walk REVIEW-...\" tests pass; 44 pass, 0 fail, 0 skipped.",
    "C12": "C12 holds. SHA 3c92ed2. The interdiff removes no scenario and no marker (`git diff a4506808 3c92ed25`); it adds markers for REVIEW-013#S9 and 041#S3 and moves TRUST-016#S7 to the test `a comment save waits 15 seconds for the host's answer`, which asserts the 15000 ms delay. `requirements-lint` and `check-markers` run in the static jobs, pass at 3c92ed2. The count of 549 scenarios, 0 unmarked, and the PR table are carried from a450680.",
    "C13": "C13 holds. SHA 3c92ed2. `gh pr checks 849`: `static`, `static-unit`, `static-windows`, `static-windows-unit` pass. `git diff --stat origin/main...HEAD -- scripts/marker-baseline.json`: 1 line removed, 0 added. Not rerun (card).",
    "C14": "C14 holds. SHA 3c92ed2. Run 52218356303: conclusion success, headSha 3c92ed2; every check of PR 849 passes or is skipped. visual-3 5m25s (under 540 s), static-unit 5m5s, static-windows-unit 7m28s. The PR body is not judged.",
    "C15": "C15 holds, as amended. SHA 3c92ed2. The interdiff touches no `src/` or `skills/` file and nothing under `requirements/tiers/strs` (`git diff --stat a4506808 3c92ed25`). The three `src` files of the two fixes are carried from a450680.",
}
out = []
for block in re.split(r"\n\n(?=C\d+ )", claims):
    key = block.split()[0]
    if key in new:
        out.append(new[key])
    else:
        first, _, rest = block.partition("\n")
        first = first.replace("SHA a450680", "SHA a450680, carried from a450680: the interdiff does not touch what it judges", 1)
        if "carried from" not in first:
            first += " Carried from a450680: the interdiff does not touch what it judges."
        out.append(first + ("\n" + rest if rest else ""))

head = """# CR-707 verification (delta pass, PR 849)

Result: VERIFIED
Head: 3c92ed25b0002eb9a23b8cadeabd6ad04010685b
open: none

C1 to C15 hold. The delta (three rows, their tests, log, CHANGELOG, TRUST-016#S7 marker) is judged below.
"""

delta = """## Setting

- Delta a4506808..3c92ed25 (one commit, 13 files, no `src/`). Base `origin/main` 1b84627. `gh pr view 849`: headRefOid 3c92ed25b0002eb9a23b8cadeabd6ad04010685b. `git status --short` in the worktree is empty.
- Carried claims keep their SHA; their logs are in `verifier/`. No background task or process was started in this pass; no test suite was run (card).

## The delta (judged at 3c92ed2; code read in src, tests read, CI for the runs)

- REVIEW-009 S8, true. `commentPlacements.ts`: `paintResolved` sets `data-okf-comment-resolved` only for a resolved thread, on the orphan entry too, and the entry text ends ", resolved". `reviewCommentStyles.ts` has resolved rules for mark, image, code block, frame, outline, diagram element and badge, none for the orphan entry. Marked test `a resolved thread is drawn resolved on its highlight, badge and orphan entry; an open one is not` asserts both rows, open badge and open orphan included.
- REVIEW-013 S9, true. `pageToHost.ts` `isCommentBody` passes a body of 1 to 10000 characters, for create and reply; `comments.ts` `handleCreate`/`handleReply` answer a blank one "the comment|reply is empty or too long." and write nothing. Marked tests: `pageToHost.test.ts` T43 (create and reply with 0 and 10001 dropped; blank and 10000 pass), `documentComments.requirements.test.ts` (both answers, no write, no warning). The removed invalid-anchor row is stated by REVIEW-015 S10.
- REVIEW-041 normative statement and S3, true. `incomingChangeStyles.ts`: in edit mode the layer's spans get `pointer-events: none` and `::after` is not displayed (these selectors are more specific than the tooltip ones), nothing hides them; `incomingChanges.ts` ignores a click while editing. Diff off: `commentStyles.ts` hides the layer. `setRanges` keeps only whole numbers from 1 with `baseEnd >= baseStart`. Marked tests: `incomingChanges.test.ts` (marker kept, click ignored, nine malformed entries), `changeBarTooltipStyles.test.ts` (edit-mode and Diff-off rules), `runtimePageControls.test.ts` T17 (the button sets `data-sphinx-preview-incoming="off"`).
- Log entry and CHANGELOG line agree with the rows. No other SwRS or StRS found still saying the old behaviour (grep for "resolved style", "no marker while", "marker ... edit mode").
- These marked tests ran in the unit jobs of run 52218356303, all pass at 3c92ed2.
- The three rows were the three "Known gaps" of the a450680 pass: now closed. The PR's description may still list them; not judged here.

## Claims
"""

open(path, "w", encoding="utf-8", newline="\n").write(
    head + "\n" + delta + "\n" + "\n\n".join(out) + "\n\n" + amend.replace(
        "## Amendments of the brief", "## Amendments of the brief (carried from a450680)") + "\n")
