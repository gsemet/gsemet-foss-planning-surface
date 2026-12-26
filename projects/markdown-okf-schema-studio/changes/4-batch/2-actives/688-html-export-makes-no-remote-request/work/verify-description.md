# CR-688 description pass on PR 820: NOT VERIFIED

Head: 015252db67299e97123ea717984cd504b839b6ca
Failed: D1 (line breaks), D2 (a delivered change unmentioned)
Passed: D3 to D7. Wording: 1.
Judged: the body as posted on the forge (equal to `work/pr-body.md` but for the last newline).

## Claims

D1 FAIL @015252db, rendering, line breaks. The body is hard-wrapped at about 100 characters, and GitHub shows each
wrap as a forced break, in the middle of sentences, in every paragraph and list item.
`gh api repos/gsemet/markdown-okf-schema-studio/pulls/820 -H "Accept: application/vnd.github.html+json" --jq
.body_html` gives 25 lines ending in `<br>`, for example `could contact a remote server each time someone opened
it: a<br>` then `chart whose mouse pointer ...`. The breaks also leave uneven lines in "Impacts". The same count on
PR 807 and PR 742 of this repository: 0.
Fix: post it with one line for each paragraph and each list item (the code blocks and the table as they are).

D2 FAIL @015252db, a delivered change unmentioned. `git diff --stat 0a076aa7 015252db` lists
`docs/user/toolbar.md` and `docs/security-evidence.md`, one new sentence each (user documentation of the export, and
the security evidence). No section of the body mentions either, nor any documentation change
(`gh pr view 820 ... -q .body | grep -c -i -E "toolbar|security-evidence|documentation"`: 0).
Fix, one item under "Changes": "`docs/user/toolbar.md` and `docs/security-evidence.md`: one sentence each on the
policy of the exported file and its lack of remote references."

D3 PASS @015252db, the rest renders. Headings, table, code blocks and task list are correct in `body_html`; no image,
no fold. The Mermaid block as posted, rendered with the repository's Mermaid in Chromium
(`scratch/verifier-description.cjs`): 4 nodes, no error.

D4 PASS @015252db, the other claims match the diff. Policy text, its place after `<meta charset>`
(`htmlExport.ts`, `csp.ts`), `remoteReferences.ts` and `guardAttributes`, the sanitizer's four attributes and the
removed `href`, the changed assertion with its reason: read in `git diff 0a076aa7 015252db -- src test`.

D5 PASS @015252db, facts and boxes have their proof. Table and Impacts: `verify.md` C1 to C8 and C15. Tests red
before: `verify.md` (base 101 fail, head 180 pass). `just requirements-update`: `work/coder/r1.md`, `r3.md`.
Changelog: C10. `just check` at `015252d`: `work/gates/prepush-check.log` (`check: passed`, `EXIT 0`) and the CR log
note "before first push at 015252d". CI: `gh pr checks 820`, every required check `pass`, heavy jobs `skipping`. No
`STALE` mark; `headRefOid` is still `015252db`.

D6 PASS @015252db, review box. `chantier log CR-688`: "r3 inspector approved at 0a076aa7", "r3 approved at
0a076aa7, committed as 015252db".

D7 PASS @015252db, gaps and decisions. No `UNVERIFIED` claim, `before-after.md` lists no pair left out, no failed
claim accepted, no `issue:` line. Known gaps: the `meta` refresh is `verify.md` observation 1; `image(copy(2)).png`
is inspector round 3's minor finding, run again on the built code (`dropped: true`, `images/a.png` `false`); the
`srcset` split is `work/coder/r1.md`. The two decisions are those of `work/coder/r2.md` and `r3.md`, and
`image-set(var(--x) 1x)` is dropped on the built code.

## Wording

Wording: Autonomous decisions: "No value a chart writes is concerned." -> "No value a chart writes is affected."
