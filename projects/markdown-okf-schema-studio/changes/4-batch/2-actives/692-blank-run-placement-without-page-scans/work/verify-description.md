# CR-692 description check (PR 830, posted body)

VERIFIED: the posted description renders, matches the diff and states nothing without proof.
Head: ae49ff1ce9419deb9342c338cce8dfaf773abbeb
open: none
Wording: 2 (last section)

## Claims

All judged at ae49ff1ce9419deb9342c338cce8dfaf773abbeb on 2026-12-26. "verify.md" is the full pass at this head.

D1 Head and text. `gh pr view 830 --json headRefOid,body,title,baseRefName,isDraft`: head ae49ff1c, draft, base `chantier/batch-16/cr-685-...`, title equal to the commit subject. `diff` of the posted body and `pr-body.md`: one trailing empty line only. `git ls-remote origin`: base 83f57f8f, branch ae49ff1c; `git rev-list --count 83f57f8f..HEAD` prints 1.

D2 Rendering. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/830 -H "Accept: application/vnd.github.full+json" --jq .body_html`: the headings, the 5-column table, the lists and the six checked boxes render. Template sections all present, none empty. No image, so no look. No user name or home path in the body.

D3 Summary and table. The fourteen row and size pairs equal `verifier/evidence/counts-base-83f57f8-head-ae49ff1.txt` (verify.md C3). Counts at 83f57f8 and ae49ff1, no time claimed.

D4 Changes. `git diff 83f57f8f..HEAD`: six files. `blankLines.ts` makes one `readBlockTree()` per placement and caches `propertiesSection()` (`properties ??=`); `blankRunHosts.ts` takes children from `tree.mappedChildren`; three new tests; scenario S8 in EDIT-049. The two other files (CHANGELOG.md, requirements/tiers/log.md) are covered by the Test plan boxes.

D5 Impacts. "No visual change" with its reason; `verifier/evidence/positions-*.txt` and verify.md "The writer sees no difference" (Chromium, base against head).

D6 Known gaps. "Places the blocks three times": from the counts of D3, render minus render over placement minus placement is (155-20)/(51-6) = (305-35)/(101-11) = (455-50)/(151-16) = 3. Loops over the top-level blocks: `grep -n "for (const block of blocks)\|blocks.find" src/page/features/blankRunHosts.ts` prints lines 97, 111, 125 and 219, each run once or more per run of blank lines from `locateRun`. No `UNVERIFIED` claim and no uncaptured pair. No `issue:` line in the intake or the specification, so no `Fixes`.

D7 Blast radius. `grep -rn "locateRun\|placeInHost" src`: used by `blankLines.ts` only. One commit over the base, so reverting it restores the base.

D8 Test plan. Red and green: `counted-red-base-83f57f8.log` (fail 3) and `counted-green-head-ae49ff1.log` (pass 3). Requirements: `requirements-lint-ae49ff1.log` ("0 indexes would change", "0 files would change") and verify.md C8. Changelog: one line in the diff. Gate: `gates/just-check-ae49.log`, first line ae49ff1c..., ends "check: passed". Review: `log CR-692`, Driver's note "r1 inspector approved at 83f57f8, committed as ae49ff1". CI: `gh pr checks 830`: every check pass or skipping.

## Wording

Wording: Summary: "One placement now reads the page once, however many groups there are." -> "One placement now reads all the blocks of the page once, however many groups there are."
Wording: Deliverables: "Counts for one kind of container, 5 and 50 groups of blank lines" -> "Page scans with the blank lines in one kind of place at a time; each cell reads \"with 5 groups / with 50 groups\""
