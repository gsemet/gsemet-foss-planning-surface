# CR-686 description pass 2 (short), PR 815

Result: VERIFIED
Head: f819ef29adb74fafc00730682534fe40af31327d
open: none
Wording: 0

## Method

Judged SHA: f819ef29adb74fafc00730682534fe40af31327d (`gh pr view 815` head and `git rev-parse HEAD` in the worktree, both unchanged).
Judged: the failed item D4 and the two Wording changes, as posted (`gh pr view 815`, `gh api ... body_html`).
`git diff --no-index pr-body.checked-1.md pr-body.md` shows these three changes and no other; the posted body and `work/pr-body.md` show no difference (same command, blank lines and line ends ignored).
Nothing was re-run: no probe, test or gate, no background task.

## D4 the table of neighbouring scans: PASS

Posted row: "`BRACKET_TEXT` in the same file | `[` repeated | expression alone: 50 KB 4.1 s, 100 KB 20.5 s".
Proof, same head: `verifier/evidence/desc-probes.log`, section "bracket-exec": "50 KB run 1: 4.1 s", "100 KB run 1: 20.5 s", exit 0. The expression it ran is the one at `incrementalRender.ts:112`.
Times of this scan vary between runs (50 KB 3.9 to 5.1 s, 100 KB 14.9 to 22.5 s over my runs); the posted pair is one measured run.

## Wording change 1, "Autonomous decisions": PASS

Posted as a new section before "Known gaps"; it renders in `body_html` (heading and one bullet).
"Was to say that no id is duplicated": `03-change-spec.md` line 69. "An icon does not repeat an id that a heading or figure already carries": scenario S5 of SwRS-MDOKFSTUDIO-MYST-010 in `git diff 0a076aa f819ef2 -- requirements`. The known issue on repeated labels: the same diff. "The rendered HTML had to stay the same": `verify.md` C5. No decision is invented.

## Wording change 2, footnotes: PASS

Posted: "The work on the footnotes at the end of a page is not changed."
It stands for the specification's "the footnote tail" (`03-change-spec.md` line 85): the `footnote_tail` rule of `markdown-it-footnote` (`index.mjs:267`), which builds the footnotes at the end of a page. This settles the "to be confirmed" of pass 1. The diff of the CR changes no footnote code.

## Carried

D1, D2, D3: carried from f819ef2: same head, and those parts of the body did not change (pass 1 judged them PASS).

Outside this PR, carried from f819ef2 and not re-checked: `changes/4-batch/1-pending/693-renderer-long-line-scans-footnote-direct/intake/request.md` repeated the false "did not finish" figure (line 17) and ranked `BRACKET_TEXT` "the worst" (line 25).
