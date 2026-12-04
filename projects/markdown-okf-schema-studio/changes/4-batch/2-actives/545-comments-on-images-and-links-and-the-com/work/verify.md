# CR-545 verification, first pass

Head: e31537734c643ef6fab0f69ae2c9a67bb5584956

Base of the change: `f2fb635fe870fbc6e607b2f56f7164911d48f87f`. Draft PR 607, head and body checked live
(`gh pr view 607`). Worktree clean at the head before and after the runs.

Not covered by this pass: the feature clip `comment-thread-in-file` (deliverable 3), its storyboard,
its pictures and the clip kit check on the real take. CI is the Driver's. The verdict is on the rest.

Short names: HEAD = `.../worktrees/batch-11-CR-545` (compiled at the head), BASE = my detached
`.../worktrees/verify-545-base` (compiled at `f2fb635`), V = `work/verifier` of this CR.

## Failed claims

### F1. "`just preflight` passes at the head": it cannot, the security stage fails (e315377)

`fnm exec -- just security-scan` in HEAD (145 s):

```
detect-secrets 1.5.0: 12 high (new 2, allowed 10, stale allowances 1)
BLOCKING detect-secrets: test/core/preview/commentStyles.test.ts:17: Hex High Entropy String (not allowed)
BLOCKING detect-secrets: test/page/commentInContainerInChromium.test.ts:239: Base64 High Entropy String (not allowed)
security-scan: FAILED for commit e31537734c643ef6fab0f69ae2c9a67bb5584956 (blocking findings 2, failures 0)
```

The same lines are in `work/gates/ci-47306965721-security.log`. Line 17 is the new CSS sha256 pin (the old
allowance is now stale); line 239 is the test's PNG constant. Both look like false positives, but both
are in files of this change. semgrep 0 ERROR (14 WARNING), plugin-scanner 0 critical (5 high, allowed),
plugin manifest check passed.

### F2. "No widening to the block ... outside the accepted limits": one new widening (e315377)

Source:

```
Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n
```

Real drag, `bash V/probe.sh <head|base> limits`, case `Q-deeper-quote-first` (select `deeper`) and
`Q-deeper-quote` (select `like`); results in `V/results/limits-{head,base}.txt`:

| Selection | Base `f2fb635` | Head |
|-|-|-|
| `deeper` | `> > deeper{E} words`, highlight `deeper` | block markers around the whole quote, highlight `deeper words\n[^1]: like this.` |
| `like` | highlight `[^1]: like` | the same whole quote |

"Copy as Markdown" regresses the same way (`V/copy.cjs`, `V/results/copy.txt`, source `deeper-quote`):
`Intro...deeper` gives `"Intro.\n\n> > deeper"` on base and the whole quote at the head (24 selections).

It is a regression of this change. The PR body's Known gaps names it. It is not among the accepted
limits of `02-answers.md` or the rulings of `03-change-spec.md`, and `docs/user/review-comments.md`
"Known limits", the requirement rows and the writing skill do not mention it (grep for `deeper`: only
`work/pr-body.md` and a scratch script). Either fix it, or have it accepted and written in the user doc.

## Proven at e315377

### Fixed forms (real mouse drags in the shipped page, headless Chromium)

Scripts `V/select.cjs` with `V/forms.cjs`, `images.cjs`, `widen.cjs`, `widen2.cjs`; run as
`bash V/probe.sh <head|base> <cases>`; each result gives the written source (`{S}`/`{E}` for the
markers), whether the DOM and pixels are unchanged, and the highlighted elements.

| Form | Base `f2fb635` | Head |
|-|-|-|
| Angle, bare, www, email autolink (paragraph, cell, item, note) | whole paragraph, table, list or note | markers just outside the address, address highlighted |
| Inline `<img>` (paragraph, cell, item, note) | whole block, image not framed | exact, image framed (solid 4px) |
| `<img>` block of its own (quote, top, note, loose list) | block or container, image not framed | selection exact, image framed |
| `<img>` alone in a list-table cell (colon and backtick) | whole list-table | exact, framed |
| Markdown image in running text | source already exact, image not framed | same source, image framed |
| Words and a heading of a later indented footnote or definition-list paragraph, and its first character | whole footnote block or definition list | inline markers (first character: the documented limit) |
| List-table with a row ending in a literal backslash, words of the next row | whole list-table | words exact |
| `ab_https://e.org/x`, `abhttps://e.org/x` | whole paragraph | `_https://e.org/x`, `abhttps://e.org/x` |
| Words in a pipe cell, a list item, a note | exact | exact |
| Tight-list later line, bare table in a quote | whole list, whole table | exact |
| The PR body's two samples (cell with image, URL in a sentence) | cell: image not framed | exact as the body says |

About 20 further image syntaxes and containers and the URL variants (`widen*.cjs`) are exact at the
head. An image alone gives no Comment button on both. `![citation needed]` is exact on both. An open
dropdown with an image or URL is exact. `csv-table` and an 8-space code block give no Comment button on
both.

### Studio render unchanged apart from the markers

The DOM without marker elements is identical for the inline placements. Where a marker takes its own
line, the only difference is a `"\n"` text node and `data-okf-first-block`; screenshots are equal, and
the base does the same. Some cases have identical DOM and different pixels (text-node split), also on
base. A plain Markdown reader shows marker text only in the documented cases (backtick directive, later
four-space paragraph).

### Named limits

`bash V/probe.sh <head|base> limits`, `V/results/limits-*.txt`. Each sampled limit of
`docs/user/review-comments.md` "Known limits" and of the PR body behaves as stated, not wider: one-token
footnote definition (image, angle, bare, `<img>`, word, two definitions); token plus title; image, URL,
`<img>` in a later paragraph; start at the first character of a later paragraph after a one-token
definition; words and image of a tag line opening raw HTML; end inside a raw HTML block; literal
backslash at a row's end; list-table in note, seealso, admonition, dropdown, versionadded, changed,
deprecated, quote, alert (tab-item inside note or dropdown exact); footnote's first character; line
after a literal backslash; glued address; backtick directive; HTML table. The deeper-quote item is F2.

### Unnamed widenings that the base has too (not caused by this change; reported)

- A pipe table in a later indented part of a footnote:
  `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n`
  gives block markers around the footnote and a badge.
- Words of a paragraph ending in a literal backslash directly before a raw HTML block:
  `Intro.\n\nends with plain words\\\n<div>raw</div>\n\nAfter.\n` takes the whole paragraph, the same
  on base (without the `<div>`, the head is exact where the base takes the paragraph).

### "Copy as Markdown" against the base

`V/copy.cjs <HEAD> <BASE>`: 57 own sources (backslash, image, URL, table, footnote, quote), 1040
selections, 290 differ: 266 are narrower at the head, the other 24 are F2's. The three narrower
cuts that do not end on the selected word all involve generated footnote text ("Footnotes", the back
arrow).

### Tests and static gates

- `handoff CR-545`: round 3 approved at `f2fb635`, committed as `e315377`; "before first push at
  e315377: just check: pass". `work/gates/check-e315377.log`, first line `check: format passed (0.3 s)`,
  last `check: passed` (total 156.6 s).
- The seven browser test files of `evidence/r3-gates.txt` with `STUDIO_REQUIRE_CHROMIUM=1`: tests 30,
  pass 30, fail 0, skipped 0.
- "The tests fail on previous code": `f2fb635` sources with the head's tests, 8 test files, 134 tests,
  104 pass, 30 fail. Every test of a new fix fails there; the new tests that pass pin a limit or kept
  behaviour.
- At the head, all pass: `just check-no-merge-commits` ("passed (1 commits since origin/main, no merge
  commit)"), `just --unstable --fmt --check`, `just audit` (0 vulnerabilities), `just sphinx-check`
  (4 passed), `just requirements-report` (errors 0).
- Not rerun by me: `just package` (r3-gates.txt: pass, secret scan no finding), `just
  requirements-update` (r3-gates.txt: 0 updated), the real VS Code jobs, `just e2e`.
- Commit: one trailer, `Assisted-by: Claude:Sonnet-5.5`; no Copilot footer.

### PR body at the head

True at the head: the Before and After table, the Known gaps, "References #604" without closing keyword,
the checked test-plan boxes (`just check` at `e315377`, 30 page tests pass; `just package` taken from the
coder's record). "Verified" and "CI green" are unchecked, correctly. It says screenshots and clip come
after verification.

### Screenshots for the PR body

From HEAD: `fnm exec -- node --import ./scripts/register-myst-patches.mjs V/shots.cjs <HEAD> <BASE>
V/evidence`, output `V/results/shots.txt`. A real
drag from `see ` into `example.com` in a pipe cell with an image and a URL:

- `V/evidence/before-white.png`, `before-dark.png`: the whole table is highlighted, image not framed,
  a click on the image opens nothing (popover count 0).
- `V/evidence/after-white.png`, `after-dark.png`: `see`, the framed image, `at` and the URL only; a click
  on the image opens the thread (popover count 1).

Written row at the head:
`| Weekly | <!-- COMMENT:t_1:start -->see ![load graph](a.png) at https://example.com/notes<!-- COMMENT:t_1:end --> today |`.
I opened all four: synthetic content only, no user name, home folder or path. The theme was switched by
calling the toolbar button by script (the button is folded away at that width).

## Performance (ruling 5, rule O-100) at e315377

Method: CR-543's `live.cjs` copied to `V/perf/` (adds the base `f2fb635`), headless Chromium
159.0.8154.6, 6 repetitions, three setups, no row left out (cpu busy share 0.05 to 0.38). Time is the
median of page + host render + threads, without the file write. Figures:
`node V/perf/ratio.cjs <setup> V/perf/<setup>.jsonl`.

Against the one-word edit on `origin/main` `8a9df92` (the base the rule was written against). All six PASS:

| Setup | Edit mode | Comment save (elements / ms) | Word edit `8a9df92` (elements / ms) | Time ratio | Rule |
|-|-|-|-|-|-|
| Margin width, git | off | 75 / 188 | 3076 / 166 | 1.13 | PASS (at most 100 elements) |
| Margin width, git | on | 3194 / 191 | 4981 / 196 | 0.97 | PASS |
| Auto width, no git | off | 74 / 195 | 8654 / 193 | 1.01 | PASS (at most 100 elements) |
| Auto width, no git | on | 3193 / 243 | 10559 / 241 | 1.00 | PASS |
| Auto width, git | off | 77 / 199 | 8657 / 203 | 0.98 | PASS (at most 100 elements) |
| Auto width, git | on | 3196 / 244 | 10562 / 265 | 0.92 | PASS |

File write, apart: 148 to 157 ms (with it, a comment save is 343 to 393 ms).

Against the one-word edit on this change's base `f2fb635`. Edit on: all three FAIL (elements; two also
time). Edit off: the at-most-100 rule holds as above.

| Setup | Edit mode | Comment save (elements / ms) | Word edit `f2fb635` (elements / ms) | Time ratio | Rule |
|-|-|-|-|-|-|
| Margin width, git | on | 3194 / 191 | 1865 / 150 | 1.27 | FAIL (more elements) |
| Auto width, no git | on | 3193 / 243 | 1862 / 181 | 1.34 | FAIL (elements and time) |
| Auto width, git | on | 3196 / 244 | 1865 / 177 | 1.38 | FAIL (elements and time) |

(Edit off, for information: word edit 26, 23, 26 elements, 152, 141, 162 ms.)

This change did not move the comment save's cost: the same save measured at the head and at `f2fb635`
(`V/perf/run-a2.sh`, `save-*.log`, 6 repetitions) restyles the same elements in all six cells (75, 3194,
74, 3193, 77, 3196), with time ratios of medians from 0.997 to 1.027. The edit-on gap against `f2fb635`
comes from the one-word edit being cheaper there than on `8a9df92`.

I judge the rule on `8a9df92`, as the rule was written, so performance is not a failed claim. If ruling
5's "the base" means this change's base, the edit-on half fails: the Chief of Staff's call.

Not covered: a real VS Code window, the worker renderer, the real git extension, a paired editor, VS
Code's apply and save cost.

## To do before ready (not counted as failed claims)

- Ruling 5 "figures in the pull request body": not there yet; the body says "Performance has not been
  measured on this change yet", now out of date. Use the tables above.
- The CHANGELOG line ends `(CR-545 comment-images, issue #604)`, without `PR #607`
  (`.agents/guidelines/pull-request.guidelines.md`, "CHANGELOG line").
- Screenshots (above) and the clip are not in the body yet.
- CI at `e315377` is red per `handoff CR-545`: security (F1) and heavy `integration (1)`
  (reverse-migration-suite). The second is the Driver's; I did not investigate it.

## Refusals, slips and leftovers

No chantier CLI refusal. The write guard refused twice; I did not work around either.

1. "refused: a shell write to ../verify-545-base/out/security-scan-head.log is outside the folders this
   agent may write in (C:/Users/<user>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/545-comments-on-images-and-links-and-the-com; C:/Users/<user>/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545; C:/Users/<user>/AppData/Local/Temp/claude/78bc118259cc4dd6/c113ac52-5172-4983-9406-732df91d79c1/scratchpad); the shell follows the same rule as Write and Edit"
2. At cleanup: "refused: a shell write to C:/Users/<user>/Projets/markdown-okf-schema-studio.worktrees/verify-545-base/out/base-8a9df92f is outside the folders this agent may write in (same three folders); the shell follows the same rule as Write and Edit"

(`<user>` replaces the account name in the quoted text.)

- Before the first refusal, my scripts and one `gh pr view` redirect had written into `BASE/out`, outside
  my write folders.
- Left in place because of refusal 2: the worktree `verify-545-base` (detached at `f2fb635`) and its
  `out/` items `base-8a9df92f/`, `probe-tmp/`, `probe-pages/`, `note.png`, `pr-live.md`. Someone allowed to
  remove the worktree can drop all of it.
- Removed from HEAD's `out/`: `security/`, `reports/security/`, `verifier-pages/`, `verifier-tmp/`.
- Slips against the brief's shell rule: one `cd` into CR-543's `work/debugger` folder; the inline
  `STUDIO_REQUIRE_CHROMIUM=1 <command>` form.
- Home folder paths in `V/results/` were replaced by `<home>`.
- All background tasks I started have ended.

NOT VERIFIED
