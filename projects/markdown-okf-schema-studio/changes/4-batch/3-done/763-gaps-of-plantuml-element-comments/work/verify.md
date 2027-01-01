# Verification of CR-763

Result: VERIFIED
Head: 95112cbfa2205510468e55b3f23ca4c5fb712524
**UNVERIFIED:** C18: PR CI and heavy run 53158808276 were not finished at 2027-01-01 15:41Z

## Runs used below (all mine unless said otherwise)

Head = 95112cbfa2205510468e55b3f23ca4c5fb712524 (also the remote branch tip). Base = e4756f3cd7835980d94dc88b6b7d41df709f1947 (remote main at 15:40Z).
Base runs: a detached worktree at the base with the head's 16 test and helper files checked out, then `npm run compile`, `npm run bundle`, `npm run bundle:web-host` (compile errors there come only from the new API). Logs are in `verifier/logs/`.

- UNIT: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout --test-concurrency=1` on the compiled tests core/comments/{plantUmlGaps,plantUmlSourceCost,plantUmlSources}, core/export/htmlExport, core/render/{plantUmlDoubtedRows,cfmSpecExamples}, page/modules/{plantUmlTie,plantumlDiagram,plantumlPreview}. Head: exit 0, 448 tests, 448 pass, 0 skipped (`unit-head-95112cb.log`). Base: exit 1, 373 tests, 365 pass, 8 fail (`unit-base-e4756f3.log`): the file plantUmlGaps (module missing), "CR 733 C23, C27" (the newpage line), "CR 763 C3", "CR 763 C4" x2, "CR 763 C7" x2, "CR 763 C10".
- BROWSER: the same runner on test/page/{plantUmlDrawnByHost,plantUmlPick,plantUmlTieCost,plantUmlTies}InChromium. Head: exit 0, 45/45 pass, 0 skipped (`chromium-head-95112cb.log`). Base: exit 1, 31 pass, 14 fail (`chromium-base-e4756f3.log`).
- JAR-READS: plantUmlJarIncludes and diagramFileJar, head: 40/40 pass, 0 skipped (`c5-head-95112cb.log`).

## Claims (each judged at 95112cbfa)

C1 verified. BROWSER "CR 733 C13, C25" (document, loop over jar and command: nothing offered for Foo, Bar picked and written) and "CR 734 C11" (.puml, jar and command, same) pass on the head; both fail on the base (`jar: Foo`, 2 offered, 0 expected). Real JAR: by the Driver's run recorded in `../real-jar-proof.log`, not run by me: the walk case "with the JAR, a box an included file draws..." 1 test, 1 pass, 0 skipped (read in the log; the JAR version scoop plantuml 1.2026.10 and the SHA 95112cb come from the handoff note, the log names neither). I read the case: it skips when no JAR or no element mark, and asserts Bar offered and Foo not offered. It was not run on the base.
C2 verified. BROWSER "CR 763 C2" (every row of `INCLUDE_SAMPLES`, the S6 table and what else includes make: jar and command tied exactly as the built-in engine) passes on the head, fails on the base.
C3 verified. BROWSER "CR 763 C3" (standard library, missing file: neither box nor group; the no-include drawing offers both) passes on the head, fails on the base (`the standard library: Api`, 2 offered). The URL case: `verifier/reads.cjs` on the head gives no `doubtedRows` for it (`reads-head.json`), the same input to the page as the two cases tested.
C4 verified. UNIT: plantUmlDoubtedRows "CR 763 C4", plantUmlGaps "CR 763 C4" (numbers only) and htmlExport "CR 763 C4" (not exported) pass; the base fails them. `reads-head.json`: the values are "2.1", "" or absent, never a text, name or path.
C5 verified. `git diff e4756f3cd HEAD --name-only` on plantUmlJarIncludes.test.ts and diagramFileJar.test.ts: empty. JAR-READS 40/40. `node verifier/reads.cjs` on head and base over 16 include layouts, temp folder names normalized: files read and refusals identical in all 16.
C6 verified. BROWSER "CR 763 C6" (12 messages after class, state and component diagrams, all tied; the short diagram that includes them) and the .puml "CR 763 C6, C8, C12" pass on the head, fail on the base. "CR 733 C7: a drawing of another type" keeps its test on a procedure source and passes.
C7 verified. UNIT plantumlDiagram "CR 763 C7" (calls: small, sequence, small, other; the repeated sequence from the cache calls none; the small drawing is `@startjson {}` with no include; an error or a throw in it leaves the diagram rendered): 2 pass on the head, 2 fail on the base.
C8 verified, as narrowed by the accepted Q1 rule. BROWSER "CR 763 C8" and "CR 763 C8, C9, C12" (jar) pass on the head, fail on the base. My probe `verifier/adv.cjs` (31 diagrams, built-in engine: loop, while, variable, define, procedures, extends, implements, association class, map, quoted names, namespaces, colon actor, component brackets, reversed arrow, elseif, ifdef, sequence cases): no line of a false branch offered (`adv-head.log`).
C9 verified. BROWSER "CR 763 C9" passes on the head, fails on the base.
C10 verified, with the Q1 list. UNIT plantUmlGaps "CR 763 C10" and plantUmlTie "CR 763 C10" pass on the head, fail on the base.
C11 verified. BROWSER "CR 733 C1" (samples of every type, visual fixtures) passes on head and base; the lines removed from plantUmlTiesInChromium.test.ts touch none of those samples.
C12 verified. BROWSER "CR 763 C12, C14" (declared, message, activate, ref, note on a later page), "CR 733 C7: the lines stay right" (the "a new page" sample, now all tied) and UNIT plantUmlSources newpage line pass on the head, fail on the base.
C13 verified. UNIT plantUmlGaps "CR 763 C13" (five later pages leave the first page's list equal; a class diagram with newpage lists box A only) passes on the head. No base run: the file does not load there.
C14 verified. BROWSER "CR 763 C12, C14": with a frame on each page, only the later frame is untied. Fails on the base.
C15 verified. BROWSER "CR 763 C15" (commented, written, highlighted, found again after an edit, thread opens) passes on the head, fails on the base.
C16 verified. UNIT plantUmlSourceCost and BROWSER plantUmlTieCost (x8) pass on the head; on the base only the many-pages cases fail (fewer elements listed).
C17 verified. `git diff e4756f3cd HEAD --name-only -- docs/cfm/0.1 docs/cfm/0.2` and their example JSON: empty. UNIT cfmSpecExamples passes (0.3). requirements-lint: cited, not run by me: "before first push at 29e622b: just check: pass", `../gates/conflict-resolver-check-r3.txt` (first line "check: format passed (0.4 s)", line 16 "requirements-lint passed"); `git diff --stat 29e622b48 95112cbfa`: a changelog blank line and two browser test helpers, nothing under requirements/.
C18 UNVERIFIED (not failed: still running). `just check`: pass at 29e622b (same log, "check: passed"), not re-run at 95112cbfa, whose diff is the one above. `gh pr checks 936` at 15:41Z: 6 pass (static, static-windows, static-windows-unit, security, embed, visual-scope), 10 pending, 6 skipping, 0 fail. Heavy run 53158808276 (`gh run view`, head 95112cbf): queued or running; success so far: visual-scope, viewer-graph, static, static-windows, security, embed, acceptance (code-blocks), acceptance (block-editing); no failure; integration, perf, stress, visual, equality and the other acceptance jobs not finished.

## Site Manager decisions

1: the walk case, see C1. 2: UNIT plantUmlGaps, BROWSER C9. 3: docs/cfm/0.3 added, 0.2 to 0.3 differs only by the version number and the elements paragraph (`diff`). 4: DIAG-009 S4 updated; DIAG-016 and DIAG-048 not in the diff, recorded as checked unchanged in requirements/tiers/log.md. 5: one CR; later-page frames not offered (C14).

## Pictures (`verifier/evidence/`, captured at this head by `verifier/capture.cjs`)

- gap2-before.png (base): the second diagram is drawn as class boxes A0 to B11 (0 participant heads, 24 entities, 12 links). Look: pass, no username or home folder.
- gap2-after.png (head): a sequence diagram (24 participant heads, 24 messages). Look: pass.
- gap4-before.png (base): sequence A, B, Depot, no pick outline on Depot (0). Look: pass.
- gap4-after.png (head): pick outline on Depot's head and tail (2). Look: pass.

open: C18 (CI pending)
