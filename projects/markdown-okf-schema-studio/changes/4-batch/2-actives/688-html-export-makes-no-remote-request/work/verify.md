# CR-688 verification: VERIFIED

Head: 015252db67299e97123ea717984cd504b839b6ca
Base (before): 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0
open: none
C1 to C15 are proven. No request from any Markdown document tried, with or without the policy.
Three observations at the end, none of them a failed claim.

## Commands

All run in the worktree at `015252db` (`git rev-parse HEAD`; `git status --porcelain` empty before and after).

- T (targeted tests; run under the "CR adds the check" case): `node --import ./scripts/register-myst-patches.mjs --test
  --test-reporter=spec out/test/core/export/htmlExport.test.js out/test/security/html-policy.test.js
  out/test/page/htmlExportRemote.test.js`, after `tsc`. Head: `verifier/green-head.log`. Base: the same command in a
  detached worktree of `0a076aa7` holding the head's test files and the base's `src` (`verifier/red-base.log`);
  that worktree is removed.
- Head result: `tests 180, pass 180, fail 0, skipped 0`, exit 0. Base result: `tests 180, pass 79, fail 101,
  skipped 0`, exit 1.

## Claims

C1 PASS @015252db (T). Head: `requests of the exported file: 0 []`. Base:
`requests of the exported file: 4 ["/cursor-vega-lite.png","/cursor-vega.png","/escaped.svg","/mark-color.svg"]`.

C2 PASS @015252db (T). The same test: `/mark-color.svg` (mark colour) and `/escaped.svg` (escaped `url(`) are
requested on the base and not at the head.

C3 PASS @015252db (T). On the base, the failing tests name each place of the table: style (HTML and SVG), fill,
stroke, clip-path, mask, filter, marker-start, marker-mid, marker-end, cursor; href and xlink:href on image, use and
feImage; src, srcset, poster, background, data, action, formaction; SMIL to, from, by, values. All pass at the head,
with the cases of the values that stay (several embedded images in a srcset, SMIL numbers).

C4 PASS @015252db (T), ran, not skipped. Head: `requests with the policy: 0; without the policy: 3
["/fill.svg","/img.png","/style.png"]`. Base: `3; without the policy: 3`.

C5 PASS @015252db. `verifier-c6.cjs` (real flow: preview page, Export button, session controller; `verifier/c6.log`):
`policyCount: 1`, `policyBeforeStyle: true`, head order `META[charset], META[http-equiv], META`, text
`default-src 'none'; img-src data:; style-src 'unsafe-inline'; font-src data:; base-uri 'none'; form-action 'none'`.
Base: `policyCount: 0`.

C6 PASS @015252db (`verifier/c6.log`, `verifier/evidence/c6-base.png`, `c6-head.png`). One page with a local image,
two formulas, a Mermaid diagram, a chart with a gradient and two tabs, exported by both builds and opened from disk.
Both: images `data:image/png 240x90` and `data:image/svg+xml 629x176`, 5 KaTeX fonts loaded, 0 font errors, gradient
`url(#gradient_1)`, the tab switch works. Head: console `[]`, violations `[]`. Screenshots 900x4885 both,
`differing: 0` pixels. Control: a remote image added to the head file gives `img-src: http://127.0.0.1:9/x.png`, so
a violation would have been seen.

C7 PASS @015252db (`verifier/c6.log`, `c7.log`, `verifier/evidence/c7-after-click.png`). Head links keep
`https://example.com/page?q=1`, `http://example.com/plain`, `mailto:someone@example.com`, `#end-target`. Click:
`head click #end-target scrollY 0 -> 1616 | H2 "Labelled end" top 0`; footnote links move too. Console `[]`.

C8 PASS @015252db. `scratch/verifier-c8.mjs` (whole base build against head build, nonce set aside;
`verifier/c8.log`): `docs/ and fixtures: 299 documents, 0 differing; all tracked .md: 1141, others differing 0;
failed 0`. Control with hostile input appended: `differs true`, the remote address 3 times in the base content, 0 in
the head content. So part 3 is rightly present.

C9 PASS @015252db. `just requirements-lint` (the CR changes requirements): exit 0 (`verifier/requirements-lint.log`;
`108 StRS checked, 743 SwRS citations, all valid`; its warnings are in requirements this CR does not touch). The
diff adds PREVIEW-067 S5 and TRUST-009 S8, changes the S4 "kept" row to "A link with an `https:` address, or an
animation value that is no address (`values="0;1"`)", and the tests carry `@tests_req ...#S5` and `#S8`.

C10 PASS @015252db. `git diff --stat 0a076aa7 015252db -- CHANGELOG.md SECURITY.md docs`: `CHANGELOG.md | 1 +`,
the `fix:` line under Unreleased; SECURITY.md is not listed.

C11 PASS @015252db. `gh pr checks 820`: pass for checks, embed, equality (1 to 4), report, security, static,
static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope
(run 51912255699); skipping, so not proven green: acceptance, gallery, integration, pages, perf, release,
release-check, stress, tag-release, toc-loop. `gh pr view 820`: head `015252db...`, base `0a076aa7...`, draft.
`chantier handoff CR-688`: `before first push at 015252d: just check: pass`; `work/gates/prepush-check.log` first
line `check: format passed (0.4 s)`. Rebased: `origin/main` (`c1884361`) is an ancestor of the head. I did not rerun
`just check`.

C12 PASS @015252db (T). The limit is thread processor time (3000 ms). Times at the head, in ms: unclosed url( 9.6;
url( long address 12.9; unclosed string in url( 8.7; unclosed quoted url( 22.6; unclosed comment 14.0; many comments
6.6; long run of spaces 8.2; spaces before bad url 8.6; backslashes 17.1; long name of escapes 10.7; nested
image-set( 15.7; nested parentheses 20.3; many local references 27.0; long srcset 17.2; srcset of commas 12.6;
srcset open parenthesis 9.5; long values list 59.0; spaces in values 35.6; values of unclosed url( 85.1; functions
inside image-set( 19.1; unreadable url( in animation value 66.5; comment marks after it 33.7; escapes after it 13.9.
Planted re-reading scan in a compiled copy (removed since; `verifier/c12-planted.log`): exit 1,
`nested parentheses took 42984 ms of processor time`, `many local references took 12844 ms`, limit 3000.
Own probe of 35000 pairs of hostile pieces (`verifier/c12-pairs.log`): worst 63 ms at 200,000 characters, 218 ms at
800,000.

C13 PASS @015252db. `git diff 0a076aa7 015252db -- docs`: one sentence added to `docs/security-evidence.md` ("It
carries a Content Security Policy that allows only what the file holds, ...") and one to `docs/user/toolbar.md`
("The file carries its own security policy and no remote reference, except the links the reader clicks.").

C14 PASS @015252db (T). Part 3 ships. Red on the base, green at the head: `an SVG fill|stroke|clip-path|mask keeps
a url() only when it names an id of the page`, `an SVG image|use loses a remote href|xlink:href, which is not kept
as a navigation` (8 tests).

C15 PASS @015252db. `gh pr view 820`, body: "One existing assertion changes: an SVG animation whose target value is
`https://example.com/` was expected to be kept in an export, and is now expected to lose that address. An animation
value that is a remote address is dropped, whatever it animates."

## Trying to make the file request a server

Real flow, one hostile Markdown document (`scratch/verifier-adversarial.cjs`, `verifier/adversarial.log`): raw HTML
(meta refresh, base, img and srcset, picture, video, audio, table backgrounds, input image, object, embed, iframe
and srcdoc, preload link, ping, form), inline SVG (style element, meta, feImage, image, use, fill, stroke, mask,
clip-path, marker, cursor, SMIL, foreignObject), remote images in MyST forms, KaTeX commands, Mermaid themeCSS,
label and sequence link, Vega-Lite image mark, href, tooltip, fill, stroke, cursor, background, title and gradient,
PlantUML image and link. On a counting local server: `0` requests with the policy and `0` with the policy removed,
on opening, hovering and clicking; `0` while exporting. Not exercised as rendered: the Mermaid node image (that
block ends in Mermaid's error state) and Graphviz (no drawing in the preview).

Direct injection into `buildHtmlExport`, past the preview sanitizer, policy removed
(`scratch/verifier-brute.cjs`, `verifier/brute.log`, Chromium 161): 2584 cases (every CSS property as an SVG and HTML
attribute, address attributes on HTML and SVG elements, SMIL). 71 request when written as is; after the export, 1.

## Image looks

`c6-base.png`, `c6-head.png`, `c7-after-click.png`, each opened once: page content only, no username, home folder or
path.

## Observations (not failed claims)

1. The 1 case left by the direct injection is `<meta http-equiv="refresh" content="0;url=...">`: the export's guard
   keeps it and it requests even with the policy, which does not stop a refresh. No Markdown document reaches that:
   the preview sanitizer removes it (`src/core/security/html-sanitizer.ts`, `blocked-refresh`), and the hostile
   document confirms it. The specification's table does not list it. A candidate for defence in depth.
2. Before this CR too (base and head alike): a link written to a heading slug (`#plain-end`) keeps its address in
   the export but does not move, as no element has that id.
3. The guard reads attributes only, as specified; it relies on the sanitizer to remove a document's `<style>`.
