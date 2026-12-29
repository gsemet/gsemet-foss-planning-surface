# CR-732 verification
Result: VERIFIED
Head: c9b03f5e44d2d89a74f8fbbe28aaacd64517e8e4
open: none (no claim failed or UNVERIFIED)
Carried: the real VS Code run (C8, and the acceptance half of C6) from a66b620. That heavy run was not green overall, see C8.
PR text, not code: the pictures are not in the PR yet (C9), and the Wording lines at the end.

## Setup

Judged SHA c9b03f5e44d2d89a74f8fbbe28aaacd64517e8e4 for every claim unless it says "carried". `git rev-parse HEAD` gives it, `git status --short` is empty, and `gh pr view 891` gives the same headRefOid (draft, base main 27cd6f626). `npm run compile`, `npm run bundle`, `npm run bundle:web-host` pass (ignored build output only). `gh pr checks 891`: 18 pass, 10 skipping (the real VS Code jobs), 0 fail; run 52500937548.

Command form for the targeted files: `node --import ./scripts/register-myst-patches.mjs --test out/test/<file>.test.js`, with `STUDIO_REQUIRE_CHROMIUM=1` for page files, one file at a time.

## Claims

C1: PASS at c9b03f5. `session/diagramFileComments`: 11 pass, 0 fail (three forms, five types, create in one undo step with nothing else replaced, Set target writes the target alone, each refusal leaves the document byte for byte with its alert and writes no file).

C2: PASS at c9b03f5. Same file, "the element of a thread is found again in the file as it is now, and its absence orphans nothing"; `session/commentWorkerHosts` "a diagram file changed on disk" (31 pass, 0 fail).

C3: PASS at c9b03f5. `diagramFileComments`: moved element saved at its new place (also in a moved block), changed text/id/end or lost file writes nothing, containers, CRLF, include budget, render the box was drawn from; `commentWorkerHosts` "a diagram file changed while the box is open" (box located after a reload of the page).

C4: PASS at c9b03f5. Host side: `diagramFileComments` "a diagram file counts in the rank, read or refused; an empty directive and included content do not". The CR's tests give the page rank values by hand except for one refused form, so the page side was probed here: `verifier/probe-rank.cjs` (real web host in Chromium), 57 observations, 0 unexpected (`verifier/probe-rank.log`). Cases before the diagram: a file, another kind (.puml), a missing file by directive, image link and figure, a file outside the folders, an empty directive, an included diagram; each between the markers, before the start marker, and listed with the right and the wrong rank. Also a file after, before and after, and the file's own diagram behind a fence.

C5: PASS at c9b03f5. `page/diagramPickInChromium`: 19 pass, 0 fail, 0 skipped (every row of the click table with Ctrl and Meta, the three "no comment offered" states, the box in a highlighted group, edit mode, the source line still revealed on a pick). `diagramFileClick` 4, `excalidrawClick` 4, `drawioClick` 4 pass; `git diff --stat 27cd6f626..c9b03f5` on these three files is empty. The changed assertions are explained in the PR draft.

C6: PASS. Walk at c9b03f5: job visual-3 of run 52500937548, "a click on a diagram opens its file in reading mode and its source editor in edit mode" passes (175 walks, 0 fail, 0 skipped). Acceptance carried from a66b620: the CR's patch is unchanged since (see C8); job 162340071492 of run 52472310276 "ACCEPTANCE passed: diagrams.acceptance (trusted)". Both click the margin to open the file and cover Comment on an element (read in the diff).

C7: PASS at c9b03f5. `diagramPickInChromium`: a pie .mmd, 501 arrows (500 offer), a .puml file, a .mmd named by an included document, a failed draw, Markdown copy and HTML export without overlay. The base offered nothing on a .mmd diagram: `git show 27cd6f626:test/page/diagramPickInChromium.test.ts`, `offersNothing(..., "diagram file")`.

C8: PASS for the scenario; carried from a66b620: `git range-diff a3626473..8d767cda 27cd6f626..c9b03f5` and `ea11446b2..8a2942a7 27cd6f626..c9b03f5` differ only in CHANGELOG/context lines (main moved under it); no new heavy run was asked for. Run 52472310276, job 162340070488 log line 1193 "passed: real-input/comment-diagram-file (2785 ms)"; all three integration jobs, stress, perf, visual, equality and every acceptance group but rendering-core succeeded. The run as a whole FAILED, so the clause "heavy run green before ready" has no green run behind it: (a) static-unit, a timer leak of this CR's test, fixed by c9b03f5e4 and static-unit is green on the PR at the head; (b) acceptance rendering-core preview-003-s1-stale, which fails the same way on main at the base 27cd6f626 (run 52498585349, job 162414639394), so not this CR's.

C9: PASS for the pictures. CI artifact e2e-visual-4 of run 52500937548 (c9b03f5), scenarios v67 light and v68 dark: `verifier/evidence/after-v67-light.png`, `after-v68-dark.png`. Opened both: the written and the file diagram have the same highlight; the file one shows the picked arrow (dotted outline) and Comment. No user name, home folder or path shows. No "before" picture: it needs a base worktree and build; the base behaviour is proven by its test (C7). The PR does not hold the pictures yet.

C10: PASS at c9b03f5. CI static-unit ("check: unit passed", whole unit suite) and visual jobs pass. Changed assertions read in the diff: rank 2,1,3 to 3,2,4, the `data-diagram-refused` attribute, two "offers nothing on a diagram file" tests, the walk and acceptance click (all named in the PR draft), and the visual scenario count 585 to 587.

C11: PASS at c9b03f5. `cfmSpecExamples` and `writingSkill` are in the unit suite that passes in static-unit; `git diff --stat 27cd6f626..c9b03f5 -- docs/cfm/0.1` is empty. CFM 0.2 stays "0.2, draft".

C12: PASS at c9b03f5. CI static: requirements-lint passed. `git diff` on `requirements/tiers/strs`: only DIAG-007 (proposed); REVIEW-002 unchanged. Source/test markers present for each changed SwRS: DIAG-036 2/16, REVIEW-015 16/25, 047 5/38, 084 16/55, 085 27/50, 087 6/10, 088 10/36, 089 7/11, 090 4/8, 091 9/33, 092 6/16.

C13: PASS at c9b03f5. `commentWorkerHosts`: create on a diagram file in Node worker, web worker (host answers the file queries) and host with the same answer; file states and box cases equal in the three places; with the worker, no host parse to list, locate or plan; save repair parses nothing.

C14: PASS. CI green on every non-skipped job at c9b03f5 (the project's completion gate). Before the first push: note "before first push at a66b6209: just check: pass"; `gates/just-check-8a2942a7.log` (first line "check: format passed (0.3 s)") before the previous push, 2 unit failures outside this CR (a leftover compiled updateTool test, the widthVerdictsInChromium flake). No full `just check` ran on c9b03f5 itself before its push (only requirements-lint, `gates/conflict-resolver-requirements-lint-c9b03f5e4.txt`). `handoff CR-732`: head c9b03f5, rounds 4 of 4, no long gate in chantier.yaml.

Other spec lines: docs, glossary, CHANGELOG present; `skills/review/SKILL.md` still 160 lines; `scripts/file-size-baseline.json` unchanged.

Note, no failure: `docs/user/review-comments.md` "Where nothing can be picked [...] a click opens the file" does not repeat that a shown highlight still opens its thread (said earlier in the same section).

## PR description

The body on the forge is the old one (stacked on #881, 291ae10): post `pr-body.md` with these changes. The pull request rules ask for before/after pictures in Impacts.

Wording: Impacts: "with the same look as on a diagram written in the document." -> "with the same look as on a diagram written in the document. Before, a diagram kept in a file showed no highlight or button and a click only opened the file. After, in light and dark (the diagram written in the document above, the same one kept in a file below): [links to after-v67-light.png and after-v68-dark.png]"
Wording: Test plan: "`just check` at 8a2942a passed every step but two unit tests outside this change" -> "`just check` before the last rebase onto `main`, which left this change as it was, passed every step but two unit tests outside this change"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green"
Wording: Test plan: "Full real VS Code run at a66b620 (before the rebases)" -> "Full real VS Code run before the rebases onto `main`"
