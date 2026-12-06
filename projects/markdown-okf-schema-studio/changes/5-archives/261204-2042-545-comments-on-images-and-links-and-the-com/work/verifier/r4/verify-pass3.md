# CR-545 verification, third pass

Head: 76bebdc4c5b70b842bd6a97f63ef2527152fa0b6

Draft PR 607 (`gh pr view 607`): that head, `MERGEABLE`, no closing issue reference, posted body equal to
`work/pr-body.md` (a trailing blank line aside). Worktree clean at the head. Change base `f2fb635`;
`origin/main` is `a6e8084` (release 1.15.0, same product code). Spec read with its amendment "cut short".
Claims were judged at `76bebdc` unless they say `carried from`. No sweep, no generated comparison.

Short names: HEAD = the CR worktree (compiled at the head), MAIN = my detached
`.../worktrees/verify-545-base` (compiled at `f2fb635`), V = `work/verifier`, R = `V/r2`, R3 = `V/r3`.
My scripts hold `<home>` or compute the home folder; no result file holds a user name (grep over V).

## In short

- **Failed**: S1 is fixed for the forms round 7 left, not for all of them. Six probed forms are still worse
  than `main` (preview layout only), and the documentation, skill and SwRS say those forms widen.
- Everything else judged holds: the clip, the body's claims, tests, gates, CI, performance.
- Round 8 of 8 is used. Whether the six forms may ship as a named limit is not mine to decide: the spec
  amendment says return to `main`'s behaviour, and O-119/O-120 say a regression against `main` is no limit
  and none ships. I found no acceptance of them in the CR's log. If the Chief of Staff or the owner
  accepts them, no other claim fails; correcting the documentation wording would move the head.

## Failed claims

### S1. A comment ending on an own-block `<img>` can still be worse than main (76bebdc)

`bash R3/probe.sh <head|base> fall` (real drag from `words first` to the image, Comment, Save, then layout
boxes of the source page and of the written page). Output `R3/results/pixels-fall-{head,base}.txt`.

| Forms | Head | Base `f2fb635` |
|-|-|-|
| note, note with the image only, alert (two), warning, dropdown, tab item, card, card header, grid item | widens, same written text as base, `pixelsSame=true` | `pixelsSame=true` |
| more content after the image, image in a quote or list in a note, list, top level | exact, `pixelsSame=true` | widens in a note, `pixelsSame=true` |
| `<!-- c -->` directly above; `$$` block above; `[l]:` + `b.md` above; `[l]: b.md` + `"title"` after; two-line footnote definition after; `:::{index}` after | **exact, `pixelsSame=false`: container +14px** | `pixelsSame=true` |
| HTML comment, `(tgt)=` or `+++` after the image | exact, `pixelsSame=true` | not worse |

Example (`w-comment-above`): source page `ASIDE h=145.4`, following `P y=241.4`; written page `h=159.4`,
`y=255.4`. `plainSame=true`, `visible=0` and deleting restores the source in the measured head forms.
A `%` comment after the image was not judged: the harness times out on both trees.

The body, "Worse than `main`", names five of the six and states them truly (14px, under the image, "the
user documentation says such a passage takes the whole block; in these forms it does not"). `{index}`
is covered only by its generic "something that draws no paragraph sits beside the image ... There may be
other such neighbours". The body also says truly that the Deliverables row holds only when the tag is not
last in a directive or alert.

### Documentation, skill and SwRS-MDOKFSTUDIO-REVIEW-226 against the product (76bebdc)

Not true: `docs/user/review-comments.md` (Known limits), the skill's `references/examples.md` (known
limits) and the REVIEW-226 row say that a passage ending on an own-block `<img>` that ends a directive or
alert takes the whole block. It does not in the six forms above. The SwRS row even counts link and footnote
definitions after the image as "nothing the page shows", yet the two-line forms do not widen.

Minor, harmless: with an HTML comment, `(tgt)=` or `+++` after the image the page shows nothing more, yet
the marker stays exact (SwRS wording "nothing after it that the page shows"); an image in a list or quote
that ends a note stays exact. No layout shift in either.

## Proven

### The rest of the changed wording (76bebdc)

`bash R3/probe.sh <head|base> words`, output `R3/results/words-{head,base}.{txt,json}`:

- A table in a later indented part of a footnote (badge) or definition list (highlighted whole) widens,
  as on base.
- A paragraph (with or without a following `<div>`, backslash on a later line), heading or list item
  (whole list) whose last line ends in a literal backslash takes the whole block, as on base. Cell and
  paragraph controls are exact.
- The skill's `Really![{S}citation needed{E}] ok then.` is what the product writes; page boxes unchanged.
- An alert with more content after the image: head exact, page unchanged; base widened.

### The rule has a test that needs it (76bebdc)

- `fnm exec -- node scripts/node-test.mjs unit "out/test/core/comments/inFilePlacement.test.js"`: 29 pass,
  0 fail.
- `fnm exec -- node R3/norule.cjs HEAD` (rule disabled in a copy of the compiled output): 28 pass, 1 fail,
  "an end on an img block that is the last content of a directive or an alert widens around the block".

### Clip, order O-115 (76bebdc)

- 20 files under `docs/demo-video/clips/comment-thread-in-file/`; media present in LFS (`git lfs ls-files`).
- `check.json`: `passed: true`; 17.533 s, 1280x720, 15 fps, MP4 978256 B, WebM 625679 B, GIF 2582054 B,
  extension 1.15.0 from a VSIX, VS Code 1.147.0.
- `cmp`: committed `scenario.mjs` and `stage/checkout-timing.md` are identical to the approved trial in
  `work/clip/`. `clip.md`: status approved, Chief of Staff approval of 2026-12-04 (O-115), the take's
  figures, the scripted-agent statement. Real take's contact sheet against the trial's: same beats at the
  same times; thread ids and dates differ.
- VSIX of this head's product code: **inferred**, the VSIX is no longer on disk. `evidence/r8-gates.txt`
  shows `just package` then `just clip ... all --vsix` on its output; no file under `src`, `vendor`,
  `sphinx`, `package.json` or `esbuild.mjs` is newer than the MP4 except two `.pyc`; the only product
  change of the round (`inFilePlacement.ts`, 19:05) precedes the MP4 (19:18); commit came after (19:40).
- Posted body: its GIF, MP4 and WebM links (pinned to `76bebdc`) downloaded with HTTP 200; sizes and
  sha256 equal the committed LFS objects.
- Frames: I opened `poster.png`, `contact-sheet.png`, `first-last.png`, every `frames/*.png` and three
  sheets of the downloaded MP4 at 2 frames a second. No user name, home folder or path; names shown are
  `Reviewer` and `Agent`; the title bar reads `checkout-timing.md - workspace`.

### Posted body (76bebdc)

- Clip text, Changes (with its "Worse than `main`" exception), the three new Known gaps bullets: true for
  the forms probed.
- "Local gates": `work/gates/preflight-76bebdc.log` first line `76bebdc4c5b70b842bd6a97f63ef2527152fa0b6`,
  `ci-static: passed`, `security-scan: passed for commit 76bebdc...`, `ci-security: passed`, `exit 0`
  (on Windows the static and security stages only). "Review": `handoff CR-545` has
  `r8 body re-inspection approved ...; r8 diff committed as 7ffeb47e ... and 76bebdc4`. `handoff`'s "last
  gate log" line still names `preflight-a37d67c.log`.
- "Verified" and "CI green" are unticked.
- Its two pictures downloaded: sha256 equal to my `V/evidence/before-white.png` and `after-white.png`.
- Minor: the body names no SHA for the pictures, and says "Measured at `a37d67c`" without saying why the
  figures still hold (reason under Performance below).

### Gates and CI (76bebdc)

- `fnm exec -- just requirements-lint`: `1256 requirements, 0 errors, 41 warnings`, exit 0.
- Commits `7ffeb47e` and `76bebdc4`: only trailer `Assisted-by: Claude:Sonnet-5.5`.
- `gh pr checks 607`: static, static-windows, security, visual-scope, visual, visual-2, viewer-graph,
  report, checks pass, the others skipped. Heavy run `gh run view 47401718418`: `completed`, `success`,
  `headSha 76bebdc4...`. CI state stays the Driver's to judge.

## Carried

All `carried from a37d67c`: the only product change in `a37d67c..76bebdc` is `planNewThread`'s boundary
choice for an end on a lone `<img>` that ends a directive or alert (it returns to the block placement of
the base); the rest is one test file, documentation, skill, SwRS, log and clip files.

- Deliverables table and both body samples (`R/results/deliv-head.txt`, `bash R/extra.sh`), with row 4 now
  narrowed as the body says.
- No other regression against `main` in placement, "Copy as Markdown" words or plain reader
  (`R/results/regress-{head,base}`, `node R/diff.cjs`; sets deliv 61, regress 177, limits 60, limits2 34,
  copyq 12, spacing 9, gap 12 cases). The half-link copy observation is now named in the body's Impacts.
- Image alone gives no Comment button; two `<img>` commentable and framed; click opens the thread; copy
  takes the whole image source; unmarked documents differ only in `data-line` attributes.
- Known gaps and Known limits true on the items sampled then.
- Tests of the change fail on the old code (`bash R/oldcode.sh head|old`: 133/133 at head, 23 fail on old
  sources); CHANGELOG line.
- Before and after pictures (`V/evidence/`, table-cell case, which the move does not reach).

## Performance (rule O-100, base `8a9df92` per O-116): PASS, carried from a37d67c

Reason: the move adds one end-side check in the placement planner, which leaves at once unless the
innermost container is a fence or alert and the line is a lone `<img>`. No page, style or renderer file
changed, so the elements restyled by a save cannot change. Not re-measured.

At `a37d67c` (`bash V/perf/run-r2.sh <setup>`, `node V/perf/ratio.cjs`): against the same save at
`f2fb635`, same elements in all six cells, time ratios 0.977 to 1.029.

## Refusals, slips and leftovers

- No chantier CLI refusal and no write guard refusal in this pass.
- Slips against the shell rule: some calls chained with `;` or pipes; `R3/probe.sh` changes directory
  into HEAD or MAIN. One `ffmpeg` option error, fixed by another option.
- No background task, no process left by me.
- Removed: HEAD `out/verifier-pages/`, `out/verifier-tmp/`, and my `work/scratch/verifier-r3-*` folders
  (downloads and frame sheets). HEAD is clean for git; its `out/` holds my compile and bundle output.
- Left in place: the worktree `verify-545-base` (outside `writes:`), `worktrees/r6-probe.mjs`, temp
  folders, the CR-543 worktree, CR-546's branch and worktree.

NOT VERIFIED
