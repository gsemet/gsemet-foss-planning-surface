# CR-688 verification: VERIFIED (restack, delta)

Head: 42c6a97cf22ef7d6963840e6a62df838aa37e8e7
Base (before): ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb
Previous pass: head 015252db on base 0a076aa7, VERIFIED
open: none
C1 to C15 are proven. C9, C10, C11 and C15 are judged again at this head; the others are carried.
The CR's own patch is unchanged but for the context of CHANGELOG.md and requirements/tiers/log.md.

## The move

- `git range-diff 0a076aa7..015252db ae90f3a4..42c6a97c`: one commit on each side; the only differences are in
  `CHANGELOG.md` (the base's lines below the CR's line) and `requirements/tiers/log.md` (the CR's entry now sits
  under the base's `## 2026-12-26` heading, after CR-686's; its text is unchanged). No file of `src/`, `test/`,
  `docs/` or `requirements/tiers/swrs/` differs.
- `git rev-parse HEAD` is `42c6a97cf22ef7d6963840e6a62df838aa37e8e7`, `git status --porcelain` empty; `gh pr view 820`
  head is the same SHA.

## Claims

T below is the targeted test run of the previous pass: `node --import ./scripts/register-myst-patches.mjs --test
--test-reporter=spec out/test/core/export/htmlExport.test.js out/test/security/html-policy.test.js
out/test/page/htmlExportRemote.test.js`, after `tsc` (`verifier/green-head.log`: `tests 180, pass 180, fail 0,
skipped 0`; `verifier/red-base.log`, head's tests on the base's `src`: `pass 79, fail 101`).

C1 PASS carried from 015252d: the CR's code and tests are unchanged. (T) Head: `requests of the exported file: 0 []`.
Base: `requests of the exported file: 4 ["/cursor-vega-lite.png","/cursor-vega.png","/escaped.svg","/mark-color.svg"]`.

C2 PASS carried from 015252d: same reason. (T) `/mark-color.svg` (mark colour) and `/escaped.svg` (escaped `url(`)
are requested on the base and not at the head.

C3 PASS carried from 015252d: same reason. (T) On the base the failing tests name each place of the table: style
(HTML and SVG), fill, stroke, clip-path, mask, filter, marker-start, marker-mid, marker-end, cursor; href and
xlink:href on image, use and feImage; src, srcset, poster, background, data, action, formaction; SMIL to, from, by,
values. All pass at the head, with the values that stay.

C4 PASS carried from 015252d: same reason. (T), ran, not skipped. Head: `requests with the policy: 0; without the
policy: 3 ["/fill.svg","/img.png","/style.png"]`.

C5 PASS carried from 015252d: `htmlExport.ts` and `csp.ts` patches are unchanged. `verifier/c6.log`:
`policyCount: 1`, `policyBeforeStyle: true`, text `default-src 'none'; img-src data:; style-src 'unsafe-inline';
font-src data:; base-uri 'none'; form-action 'none'`. Base: `policyCount: 0`.

C6 PASS carried from 015252d: the CR's patch is unchanged. `verifier/c6.log`, `verifier/evidence/c6-base.png`,
`c6-head.png`: local image, formulas, Mermaid, chart with a gradient, tabs; console `[]`, violations `[]`,
screenshots `differing: 0` pixels; a planted remote image gives a violation.

C7 PASS carried from 015252d: same reason. `verifier/c6.log`, `c7.log`, `verifier/evidence/c7-after-click.png`: the
`https`, `http`, `mailto` and in-page links keep their address; `head click #end-target scrollY 0 -> 1616 | H2
"Labelled end" top 0`.

C8 PASS carried from 015252d: the sanitizer patch of the CR is unchanged. `scratch/verifier-c8.mjs`,
`verifier/c8.log`: `docs/ and fixtures: 299 documents, 0 differing; all tracked .md: 1141, others differing 0;
failed 0`; a hostile input makes them differ.

C9 PASS @42c6a97: `gh pr checks 820`, job `static` pass (`just ci-static checks` runs `just check` without its unit
step, so `requirements-lint` runs in it: justfile lines 237 to 266 and 564). PREVIEW-067 S5, its S4 "kept" row,
TRUST-009 S8 and the test markers are unchanged by the range-diff. `git diff ae90f3a4 42c6a97c --
requirements/tiers/log.md`: the CR's one entry, under `## 2026-12-26`, not duplicated.

C10 PASS @42c6a97: `git diff --stat ae90f3a4 42c6a97c`: 17 files, `CHANGELOG.md | 1 +`, the `fix:` line `... (CR-688
export-remote)` under `## Unreleased`; the base's CR-685, 686 and 687 lines are kept; SECURITY.md is not listed.

C11 PASS @42c6a97: `gh pr checks 820` after the run ended (run 51916573656): pass for checks, embed, equality (1 to
4), report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2,
visual-3, visual-4, visual-scope; skipping, so not proven green: acceptance, gallery, integration, pages, perf,
release, release-check, stress, tag-release, toc-loop. `just check`: `chantier handoff CR-688` cites `before first
push at 015252d: just check: pass`. It was not run again as a whole on 42c6a97 before the restack push
(`work/conflict-resolver/conflicts.md`: the requirements log check and `requirements-ids-check` passed there); the CI
jobs above run its steps at this head. I did not run it.

C12 PASS carried from 015252d: `remoteReferences.ts` and the test are unchanged. (T) limit 3000 ms of thread
processor time, largest hostile value 85.1 ms (values of unclosed url(); a planted re-reading scan fails
(`verifier/c12-planted.log`: `nested parentheses took 42984 ms of processor time`). Each value's time, in ms:
unclosed url( 9.6; url( long address 12.9; unclosed string in url( 8.7; unclosed quoted url( 22.6; unclosed comment
14.0; many comments 6.6; long run of spaces 8.2; spaces before bad url 8.6; backslashes 17.1; long name of escapes
10.7; nested image-set( 15.7; nested parentheses 20.3; many local references 27.0; long srcset 17.2; srcset of commas
12.6; srcset open parenthesis 9.5; long values list 59.0; spaces in values 35.6; values of unclosed url( 85.1;
functions inside image-set( 19.1; unreadable url( in animation value 66.5; comment marks after it 33.7; escapes
after it 13.9.

C13 PASS carried from 015252d: `docs/` patch unchanged. One sentence each in `docs/security-evidence.md` and
`docs/user/toolbar.md`.

C14 PASS carried from 015252d: part 3's patch and tests are unchanged. (T) red on the base, green at the head, 8
tests. CR-687 changed `incrementalSanitize.ts` (which chunks the cache keeps) beside this CR's `html-sanitizer.ts`;
the combination is covered at 42c6a97 by the green `static-unit` job.

C15 PASS @42c6a97: `gh pr view 820`, body: "One existing assertion changes: an SVG animation whose target value is
`https://example.com/` was expected to be kept in an export, and is now expected to lose that address. An animation
value that is a remote address is dropped, whatever it animates."

## Trying to make the file request a server (carried from 015252d: the CR's patch is unchanged)

Hostile Markdown document through the real flow (`scratch/verifier-adversarial.cjs`, `verifier/adversarial.log`):
`0` requests with and without the policy. Not exercised as rendered: the Mermaid node image and Graphviz. Direct
injection into `buildHtmlExport`, policy removed (`scratch/verifier-brute.cjs`, `verifier/brute.log`): 2584 cases,
71 request as written, 1 after the export.

## Image looks

No new or changed image. From the previous pass: `c6-base.png`, `c6-head.png`, `c7-after-click.png`, page content
only, no username, home folder or path.

## Observations (not failed claims, carried from 015252d)

1. The 1 case left by the direct injection is a `<meta http-equiv="refresh">`, which the policy does not stop. No
   Markdown document reaches it: the preview sanitizer removes it (`blocked-refresh`).
2. Before this CR too: a link written to a heading slug keeps its address in the export but does not move.
3. The guard reads attributes only, as specified; it relies on the sanitizer to remove a document's `<style>`.
