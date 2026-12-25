# Description check CR-678, PR 801, short pass
VERIFIED
Head: ca3b8c0586c6befb805de6e9c86feabe4cdc5a39
open: none. No item of the NOT VERIFIED rule fails; 6 wording lines below.
Judged: the body as posted, what changed since `scratch/pr-body.checked-1.md` (checked at 31f60ba) and what rounds 3 and 4 make it owe.
Text check only: no load run, no busy process, no test run. No code edited.

## Checked at ca3b8c05

- Posted and local text: `gh pr view 801 --json body` against `work/pr-body.md`: same (8021 characters). `git rev-parse HEAD` = PR head = ca3b8c0; `git status --porcelain`: empty.
- Render: `body_html` of the forge: 10 headings, 3 tables, 37 list items, no image, no fold; no stray backtick, `**` or pipe outside code.
- Against the diff (`git diff origin/main..HEAD`, 26 files) and the code: lengths 1,000 / 20,000 / 3,000 and the heredoc rule are those of `highlight.ts`; a line of exactly the length is coloured (`length + 1`); `parentOf` in `node-test.mjs` has no time limit; no delivered change is left unmentioned.
- Times table: `evidence/r2-timings.txt`, same figures (a, b, c rows and the lines still coloured).
- "about 17 s": `r2-timings.txt` 16471 to 17974. "16 to 28 s": up to 27356 on main, `verifier/evidence/time-owner.log` row a (wording line 5). "under 0.2 s": same log, row c 5 to 123 ms.
- "first search of that line alone takes seconds": `r2-timings.txt`, 8.5 s per theme.
- "about 3 s" Markdown, before and now: `verifier/evidence/time-shapes.log`, rows a and c.
- C#: `verifier/evidence/csharp.log`, `f(var .` 140: 47745 ms on the base, 60330 ms at e3d7080; "no length above about 100": heading R3 of the pass at e3d7080 (`git show 8ab67144c:` verify.md). `highlight.ts` differs since only in the heredoc expression, comments aside.
- "tracked as a separate item": `changes/1-inbox/csharp-hostile-line-colouring-takes-a-minute/intake/request.md` exists.
- MaxListeners warning: `work/c10-wiring.log`, `work/conflict-resolver/check-restack.log` line 25, `coder/r4.md`.
- Parent read without time limit, 120 s give-up: `verify.md` D2 and its notes for the owner.
- Decisions: fixed length (`02-answers.md`, answer 1, owner); lengths (log of O-75: "owner accepted the line limits"); abort requirement under "Autonomous decisions" (answer 2).
- Test plan: "Local gates" = Driver's note "before push at ca3b8c05: just check: pass (8448 tests, 0 fail)" and `gates/check-r4.log` "check: passed"; "Verified" = verdict VERIFIED at ca3b8c05 and `verify.md`; "Review" = log "r4 inspector approved at 45173b49", "r4 approved, committed as ca3b8c05".
- "CI green at ca3b8c0": `gh pr checks 801`: 18 pass, 10 skipping, none pending or failed. This also closes the CI half of C12 that `verify.md` left UNVERIFIED, so it is not a gap to list.
- No `STALE` mark, no image, no `issue:` line in the specification. No internal reference outside "Internal references".

## Wording

Wording: Impacts: "This includes lines of 3,001 to 20,000 characters in every language but Markdown, Haml and JSON." -> "This includes lines of 3,001 to 20,000 characters in every language but JSON (in Markdown and Haml, every line over 1,000)."
Wording: Impacts: "C# is not bounded, see Known gaps." -> "The length does not bound the time C# takes, see Known gaps."
Wording: Known gaps: "C# stays unbounded here and is tracked as a separate item." -> "The 3,000 length applies to C# but does not bound its time; this is tracked as a separate item."
Wording: Human decisions: "" -> "- C# lines can stay very slow to colour in this change; a fix is a separate item."
Wording: Impacts: "about 16 to 28 s across readings" -> "about 16 to 27 s across readings"
Wording: Known gaps: "keeps a 120 s give-up that a very loaded machine can reach." -> "keeps a 120 s give-up that a very loaded machine can reach; the parent check added here reads processes with PowerShell on Windows, which brings it closer."
