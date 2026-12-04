# CR-545 verification, second pass

Head: a37d67c55b5cff00337f531f5dbd44e429e9dcf1

Draft PR 607, head and body read live (`gh pr view 607`): head `a37d67c`, `MERGEABLE`, body equal to
`work/pr-body.md`. Worktree clean at the head (`git status --short` empty) before and after.
Change base `f2fb635`; `origin/main` is `a6e8084` (release 1.15.0, same product code). Spec read with its
amendment "cut short". Every claim below was judged at `a37d67c` unless it says `carried from`.

Not covered by this pass: the feature clip (deliverable 3). No sweep, no generated comparison.

Short names: HEAD = `.../worktrees/batch-11-CR-545` (compiled at the head), MAIN = my detached
`.../worktrees/verify-545-base` (compiled at `f2fb635`), V = `work/verifier`, R = `work/verifier/r2`.
My scripts in V and R hold `<home>` in place of the home folder (scrubbed): fill it in before a rerun.

## In short

- To fix (regression and false claim): **S1**, one finding, preview layout only.
- No regression against main in marker placement, "Copy as Markdown" words, or what a plain Markdown
  reader shows, on the forms probed (one copy observation for the Chief of Staff, below).
- F1 and F2 of the first pass are resolved. Performance passes rule O-100. CI and the heavy run are green.

## Failed claim

### S1. An own-block `<img>` at the end of a container: the page is not unchanged (a37d67c)

Claims that do not hold:

- PR body, Changes: "markers around raw `<img>` tags leave the rendered page unchanged".
- Spec, Proof: "Tests for each fixed form (written source, unchanged render, highlighted text)".
- SwRS-MDOKFSTUDIO-REVIEW-226 rows S1 and S2: "the page is unchanged" (not true to the eye).

Source, selected from `words first` to the image:

```
Intro.\n\n:::{note}\nwords first\n\n<img src="a.png" alt="alt">\n:::\n\nAfter.\n
```

Head writes the end marker inside the note, alone on its line:

```
Intro.{S}\n\n:::{note}\nwords first\n\n<img src="a.png" alt="alt">\n{E}\n:::\n\nAfter.\n
```

The hidden marker `<div>` becomes the container's `:last-child`, so the image paragraph gets its bottom
margin back and the container grows by 14 px. This needs no posted thread: the marker in the file is
enough.

Command (real drag, then layout boxes of the source page and of the written page):
`bash R/pixels.sh head spacing 'sp-(note$|warning|dropdown|tab|card|quote)'`, output
`R/results/pixels-spacing-head.txt`:

| Case | Source | Written |
|-|-|-|
| note | ASIDE h=122.6, following P y=218.5 | ASIDE h=136.6, following P y=232.5 |
| warning | ASIDE h=86.2, following P y=182.2 | h=100.2, y=196.2 |
| dropdown | following P y=211.5 | y=225.5 |
| tab-item | following P y=215.0 | y=229.0 |
| card | following P y=178.0 | y=192.0 |
| quote inside a note | unchanged | unchanged |

`R/results/spacing-head.txt`: `pixelsSame=false` for the first five. `R/results/spacing-base.json` /
`.txt`: main writes the markers outside the whole container, `pixelsSame=true` in all of them. So the
shift is new with this change. Pictures: `R/evidence/note-spacing-source.png`,
`note-spacing-written.png`.

Not affected: list item, `{list-table}` cell, top level, `![]()` inside a note, words, table, quote or
list at the end of a note. The harness reports the DOM without marker elements as equal (`domSame=true`)
for note, dropdown, tab-item and card, so SwRS S4's definition holds as written there; what differs is the
spacing a reader sees. In the warning case (selected from `Intro.`, end marker right after the `<img>` tag,
same shift) it reports `domSame=false`, as it does on main. The cause is in the `:last-child { margin-bottom: 0 }`
rules of containers (for example `src/core/directives/admonition.ts:102`). Neither the PR body nor
`docs/user/review-comments.md` names it. I did not probe whether main shows the same shift for some other
construct that puts a marker on its own line inside a container.

Two ways out, the Driver's or the Chief of Staff's call:

1. Code: a hidden marker element at the end of a container does not defeat those margin rules. New head,
   uses round 8.
2. No code: correct the PR body sentence and name it as a limit. The head stays, and I can judge it again
   at `a37d67c`. The amendment "cut short" also asks that what stays unfixed be named in the user
   documentation where a user meets it: a documentation edit would change the head.

## Proven at a37d67c

Real flow in all probes: the shipped page in headless Chromium, real mouse drags, Comment, Save, the host
planner; "Copy as Markdown" is the page's copy handler; the plain reader is markdown-it with
`html: true`. HEAD and MAIN run the same cases. Result files: `R/results/<set>-{head,base}.{txt,json}`.

| Set | Cases | Identical to main |
|-|-|-|
| `deliv` | 61 | 7 |
| `regress` | 177 | 113 |
| `limits` | 60 | 54 |
| `limits2` | 34 | 32 |
| `copyq` | 12 | 6 |
| `spacing` | 9 | 3 |
| `gap` | 12 | 5 |

In none of these does the head show more visible markers than main, differ for a plain reader where main
does not, or fail where main does not.

### 1. Deliverables table of the PR body

`R/results/deliv-head.txt`, and `extra` below. Every row and both body samples: markers outside the whole
construct, never inside; the highlight covers it; an image is framed (`IMG(alt) solid 4px`); deleting the
thread restores the source; `visible=0`; `plainSame=true`. Main took the block there (or, for some
`![]()` rows, the same place with no frame). Example (`sample-cell`):

```
written="Intro.\n\n| Step | Look |\n| --- | --- |\n| Weekly | {S}see ![load graph](load.png){E} |\n"
domSame=true pixelsSame=true plainSame=true   marks=["see","IMG(load graph) solid 4px"]
```

Glued addresses: `See ab{S}_https://e.org/x{E} now.` and `See {S}abhttps://e.org/x{E} now.`. A URL in the
text of a link behaves as words. DOM without marker elements: equal for inline placements; for own-block
cases the differences are newline text nodes and `data-okf-first-block`, which main shows too. Layout is
equal except S1; the other pixel-only differences have identical layout boxes (text nodes split).

### 2. Other claims of the body

`bash R/extra.sh <head|base>`, `R/results/extra-{head,base}.txt`:

```
A md-image {"selected":"","button":false}     (also html-img, inline-img; same on main)
B two-img-inline written="<!-- COMMENT:t_1:start -->\nsee <img src=\"a.png\" alt=\"one\"><img src=\"a.png\" alt=\"two\"><!-- COMMENT:t_1:end --> now\n"
B two-img-inline marked=["MARK:see","IMG:one","IMG:two"]
C two-img-inline popoversBeforeClick=0 after=[{"shown":true,"text":true}]     (main: no popover)
```

- An image selected alone gives no Comment button, on both trees.
- Two `<img>` in a row can be commented, both framed; a real click on a framed image opens its thread.
- "Copy as Markdown" copies the whole source of an image with brackets or parentheses and of an `<img>`
  (`see <img src="a.png">`).
- `![citation needed]` with no reference is text: `Really![{S}citation needed{E}] ok then.`.
- 18 documents without markers: 10 differ from main only in `data-line`/`data-end-line` of `<img>`-only
  paragraphs in list items, nothing visible (`R/render.cjs`).
- `grep` for `awaiting a decision` (and variants) in HEAD outside `out/`, `node_modules/`, archives: no
  match (ruling 4). The literal-backslash limit is in `docs/user/review-comments.md` lines 122 and 132.

### 3. No regression against main

`R/results/regress-{head,base}` and `regress-diff.txt` (`node R/diff.cjs`): on images, URLs, `<img>`,
backtick directives, link text, footnotes and quotes, every placement difference is narrower at the head.

F2 of the first pass is resolved: all `Q-deeper-*` cases are identical to main (`limits`).

Copy observation, not counted as failed (`R/results/copyq-{head,base}.json`): a selection that ends on or
starts on the image inside `<a href="u.md"><img src="a.png"></a>` now copies an unpaired tag where main
copied the whole line:

```
a-img-inline-end    head "see <a href=\"u.md\"><img src=\"a.png\">"   main "see <a href=\"u.md\"><img src=\"a.png\"></a> now"
a-img-inline-start  head "<img src=\"a.png\"></a> now"                main "see <a href=\"u.md\"><img src=\"a.png\"></a> now"
a-img-block-before  head "Intro.\n\n<a href=\"u.md\"><img src=\"a.png\">"  main "...<img src=\"a.png\"></a>"
```

Main cuts pairs the same way for words (`[docs](b.md) more` copies `docs](b.md) more`; `<a href="u.md">link
words</a>` copies without `</a>` on both), so I read this as main's general behaviour now reaching images.
It is not named in the body. The Chief of Staff may judge it otherwise under the amendment "cut short".

### 4. Known gaps and Known limits are true

`limits`, `limits2`, `gap`: every sampled item of the body's "Known gaps" and of "Known limits" in
`docs/user/review-comments.md` behaves as stated, and the head equals main there (apart from the added
image frames): footnote definitions of words or one token, later paragraphs of an indented footnote or
definition list, raw HTML tag line and block, literal backslash, list-table inside containers (tab-item
exception exact), tight-list two-line item, table without outer pipes or in a quote, display math (and
the tight-list exceptions exact), indented heading, backtick directive (markers visible, as documented),
glued address, HTML table badge.

Limits and observations (none asked to be fixed):

- In a backtick note, a drag from the left of an own-paragraph image highlights exactly although the
  documentation says it widens (placement as on main): the doc is cautious, not harmful.
- A copy that starts at an image inside a quote drops the `> `, as main does for words and `![]()`.
- carried from e315377: not re-probed, same on main, accepted by O-119. A pipe table in a later indented
  part of a footnote widens to the footnote; words of a paragraph ending in a literal backslash directly
  before a raw HTML block take the whole paragraph. Neither the body nor the documentation names them.
- The block editor and cell editor raw markers are documented; not probed.

### 5. F1 resolved: security stage and static gates

- `fnm exec -- just security-scan` (`R/results/security-scan-a37d67c.txt`), exit 0:

```
detect-secrets 1.5.0: 12 high (new 0, allowed 12, stale allowances 0)
semgrep 1.187.0: 0 ERROR, 14 WARNING, 0 INFO; 1480 files scanned, scan warnings: 7
plugin-scanner 3.61.0: 0 critical, 5 high, 0 medium, 0 low, 0 info (new 0, allowed 5, stale allowances 0)
plugin manifest check: passed
security-scan: passed for commit a37d67c55b5cff00337f531f5dbd44e429e9dcf1 (blocking findings 0, failures 0)
```

- `just preflight`: cited, not rerun. `work/gates/preflight-a37d67c.log`, first line
  `a37d67c55b5cff00337f531f5dbd44e429e9dcf1`, last `exit 0`; on Windows it runs the static and security
  stages only. `handoff CR-545`: `r7 inspector approved at a37d67c...`,
  `pushed a37d67c, preflight pass, heavy run 47378210773 dispatched`.
- `fnm exec -- just requirements-lint`: `1256 requirements, 0 errors, 41 warnings`, 99 StRS main paths
  checked, exit 0.
- `fnm exec -- just check-no-merge-commits`: `passed (1 commits since origin/main, no merge commit)`.
- Commit `a37d67c5 fix(vscode): keep an image or a URL whole in a comment`, only trailer
  `Assisted-by: Claude:Sonnet-5.5`; no Copilot footer in the body (ruling 6). CHANGELOG line under
  `## Unreleased` with `PR #607, issue #604`. `closingIssuesReferences` empty (`Refs #604`).
- CI: `gh pr checks 607`: static, static-windows, security, visual-scope, visual, visual-2, viewer-graph,
  report, checks pass; the others skipped. Heavy run:
  `gh run view 47378210773` gives `completed`, `success`, `headSha a37d67c...`.

### 6. The tests fail on the previous code

`bash R/oldcode.sh head` and `bash R/oldcode.sh old` (the 8 changed test files,
`STUDIO_REQUIRE_CHROMIUM=1`; "old" = `f2fb635` sources with the head's tests):

```
head: tests 133, pass 133, fail 0, skipped 0
old:  tests 133, pass 110, fail 23, skipped 0
```

Every failure is a test of a fix of this change.

## Performance (ruling 5, rule O-100, base `8a9df92` per O-116): PASS

`bash V/perf/run-r2.sh <margin-git|auto-nogit|auto-git>`, then
`node V/perf/ratio.cjs <setup> V/perf/r2-<setup>.jsonl`. Chromium 159.0.8154.6, 6 repetitions, 36 rows
per setup, none left out.

Against the same save at `f2fb635` (case `a2`): same elements in all six cells (75, 3194, 74, 3193, 77,
3196), time ratios 0.977 to 1.029. This change does not alter the save cost.

Block to paste into the PR body, in place of "Performance has not been measured on this head yet.":

```markdown
## Performance

Measured at `a37d67c`, headless Chromium, 6 repetitions, against a one-word edit on `8a9df92`. Times
leave out the file write (146 to 156 ms; with it a save takes 314 to 401 ms).

| Setup | Edit mode | Comment save: elements, ms | Word edit: elements, ms | Time ratio |
| --- | --- | --- | --- | --- |
| Margin width, git | off | 75, 161 | 3076, 179 | 0.90 |
| Margin width, git | on | 3194, 190 | 4981, 193 | 0.98 |
| Auto width, no git | off | 74, 195 | 8654, 212 | 0.92 |
| Auto width, no git | on | 3193, 241 | 10559, 257 | 0.94 |
| Auto width, git | off | 77, 199 | 8657, 206 | 0.96 |
| Auto width, git | on | 3196, 247 | 10562, 259 | 0.95 |

The save restyles the same elements as before this change, in time ratios of 0.98 to 1.03.
```

Not covered: a real VS Code window, the worker renderer, the real git extension, VS Code's apply and save
cost.

## Before and after pictures (a37d67c)

`bash R/shots.sh` (`V/shots.cjs`), output `R/results/shots.txt`: a real drag from `see ` into the URL in a
pipe cell with an image. `V/evidence/before-{white,dark}.png` (main): the whole table highlighted, image
not framed, popover count 0 after a click on the image. `after-{white,dark}.png` (head): `see`, the framed
image, `at` and the URL only, popover count 1; written row
`| Weekly | <!-- COMMENT:t_1:start -->see ![load graph](a.png) at https://example.com/notes<!-- COMMENT:t_1:end --> today |`.
I opened all four: synthetic content, no user name, home folder or path.

## To do before ready (not failed claims)

- Put the performance block in the PR body (its last "Known gaps" line is out of date).
- Tick "CI green" (CI and heavy run are green at this head).
- Screenshots (above) and the clip are not in the body yet.

## Refusals, slips and leftovers

- No chantier CLI refusal and no write guard refusal in this pass.
- Slips against the brief's shell rule or host rules: `cd` into the CR folder (once early, once into
  `verifier/r2`); chained commands, shell variables and env-prefix commands, `cd "$H" &&`; r2 files written
  with a Python heredoc and bash heredocs; one `sed -i` on my own `pixels.cjs`; one foreground wait loop
  pausing with `read -t`.
- A first perf run was started in the background by mistake and stopped at once (TaskStop, no process
  left). All other background tasks ended; no probe process remains.
- Removed from HEAD's `out/`: `verifier-pages/`, `verifier-tmp/`, `verifier-oldcode/`,
  `verifier-security-a37d67c.log`, `verifier-pr-body.md`. HEAD is clean for git.
- Left in place: the worktree `verify-545-base` and its `out/` items from the first pass,
  `worktrees/r6-probe.mjs`, temp folders, the CR-543 worktree.

NOT VERIFIED
