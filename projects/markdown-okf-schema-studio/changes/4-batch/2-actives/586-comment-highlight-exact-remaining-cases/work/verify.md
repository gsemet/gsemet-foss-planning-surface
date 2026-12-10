# CR-586 verification (Verifier)

Head: 41ddfae0dc986cf48c5d1f23e6fc240e43bab63c

Judged SHA of every claim below: 41ddfae0 (before: base 3701e616). PR 675, draft, base main.

Names used: `V` = `work/verifier/`; `VW` = my detached worktree
`markdown-okf-schema-studio.worktrees/batch-14-CR-586-verify-base`, where `out/` is the compiled
head and `out-base/` the compiled base. Page probes run from `VW` as
`fnm exec -- node --import ./scripts/register-myst-patches.mjs V/<probe>.js . <out dir> ...`.

## Result in short

The code fixes hold, no regression was found, and the tests fail on the previous code. The verdict is
NOT VERIFIED on two points of the specification, both fixable with documentation and PR text only:
F1 (shapes that still widen are not in the known limits, and a REVIEW-226 row says they are exact) and
F2 (one "Also seen" copy case is neither fixed, documented nor listed as a gap).

## Failed claims

### F1. "Document the rest as known limits" and "correct the wrong wording about the own-line img forms": not met

Specification: highlight-Q2 "fix what stays simple and costs no performance, document the rest as known
limits"; request "correct the wrong wording about the own-line img forms in ...review-comments.md, the
writing skill references and SwRS-MDOKFSTUDIO-REVIEW-226". The PR's Known gaps admits the first one
("the documented limits do not list it"). No order or note records the owner accepting either.

Command: `probe.js . out V/cases-gaps.js V/gaps-head.json`, the same with `out-base` at 3701e616 into
`gaps-base.json`, and `cases-gaps2.js` into `gaps2-{head,base}.json`.

Gap (a), a passage that is only an `<img>` tag closing a note, dropdown or card (head = base):

```text
a-note-table-alone:      hl=["opening line","a","b","1","2","<img>"]
a-note-rule-alone:       hl=["opening line","<img>"]
a-note-percent-alone:    hl=["opening line","<img>"]
a-note-target-alone:     hl=["opening line","<img>"]
a-note-math-blank-alone: hl=["opening line","<img>"]
a-dropdown-table-alone:  hl=["T","opening line","a","b","1","2","<img>"]
a-card-table-alone:      hl=["T","opening line","a","b","1","2","<img>"]
a-note-plain-blank-alone: hl=["<img>"]            (control: exact)
a-note-table-text:        hl=["words here","<img>"]  (words then the tag: exact)
written, a-note-table-alone: the start marker is above ":::{note}", the end under the tag, inside the note
```

Gap (b), an `<img>` under a footnote definition holding a heading, or ending in an indented code fence
or a rule (head = base):

```text
b-note-heading-alone:           hl=[] badges=1
b-top-heading-img-then-text:    hl=[] badges=1      (selected in the page, from the image into later words)
b-note-indented-fence-alone:    hl=["opening line","second words here","<img>"]
b-note-fence-in-def-alone:      hl=["opening line","second words here","<img>"]
b-note-rule-alone:              hl=["opening line","second words here","<img>"]
b-note-rule-img-then-text:      hl=["opening line","<img>","after"]
b-*-text (words, then the tag): hl=["words here","<img>"]  (exact)
```

Neither is in the "Known limits" of `docs/user/review-comments.md`, the skill's `examples.md` or
REVIEW-226 (`git diff 3701e616 41ddfae0 -- docs skills requirements`). REVIEW-226 S2, the own-line
`<img>` row, states for a tag in a note that "a start follows the S1 rule or begins the tag's line" and
"the highlight covers the selected content only", with only the exceptions it lists: false for gap (a).

Reach: gap (a) needs a passage that is only the tag (the page shows no Comment button for it; a comment
moved from a comments file can be one). Gap (b) is also reached from the page, with a selection that
starts on the image and runs into later words.

### F2. "Copy as Markdown" of words under a heading in a tight item: neither fixed, documented nor listed

Named in the request, "Also seen, not fixed". The investigation (row `- ## Title`) said "Add to the
docs"; only the comment limit was added. The PR's Known gaps does not name it.

Command: `probe-copy.js . out` and, at 3701e616, `probe-copy.js . out-base` (`V/copy-head.txt`,
`copy-base.txt`). Source `- ## Title\n  plain words\n`, selection `words`:

```text
head: heading-in-item: word="words" copied="- ## Title"
base: heading-in-item: word="words" copied="- ## Title"
head: heading-in-item-loose: word="words" copied="words"
```

The copied text does not hold the selected word. The other half of the same request line (a paragraph
before display math) is fixed.

## Claims that hold

### Head, base, previous release

`git -C <CR worktree> rev-parse HEAD` -> `41ddfae0dc986cf48c5d1f23e6fc240e43bab63c`, `status --short`
empty. `git diff --stat v1.16.0 3701e616 -- src` -> empty, so "the previous release does the same" is
judged on the base.

### The listed widenings are exact (page: select, Comment, Save, show)

Command: `probe.js . out V/cases-request.js` and with `out-base` (`request-{head,base}.json`). Extract:

```text
case                  | base highlight                      | head highlight
footnote-second-word  | [] badge                            | ["first"]
footnote-in-quote     | ["x","1"]                           | ["first"]
tight-item-top        | ["first words here\nand second line","two"] | ["second"]
quote-table           | ["alpha","bravo","one","two"]       | ["two"]
bare-table            | ["Alpha","Beta","one","two"]        | ["two"]
math-top / note / quote | ["plain words"]                   | ["words"]
indented-heading      | ["item","Head title"]               | ["title"]
list-table-backslash  | ["plain words","y\\"]               | ["words"]
bs-before-raw-para    | ["some plain words here\\"]         | ["plain"]
also-shortcut-ref     | ["see ","https://e.org/x"," now"]   | ["https://e.org/x"]
kbd-item              | ["Ctrl"," first words\nand second line","two"] | ["second"]
code/math/role over lines, in an item | whole item or list   | ["please"] / ["words"]
```

Left unchanged at head and listed in the docs: later indented footnote or definition-list parts, footnote
from its first character, `(tgt)=` line start, one-token footnote definition, tag line, raw HTML,
`list-table` in a note, HTML table, backtick directive, `- one\`, `_https://`.

### An own-line `<img>` closing a directive or alert: exact, no extra space

Same command. Heights of the container, base -> head (plain image: 122.56 in a note, unchanged):

```text
img-note-html-comment-above 159.44 -> 145.44     img-note-math-above 172.95 -> 158.95
img-note-linkdef-2line-above 136.56 -> 122.56    img-note-linkdef-2line-after 136.56 -> 122.56
img-note-footdef-2line-after 136.56 -> 122.56    img-note-index-after 136.56 -> 122.56
img-alert-html-comment-above 146.25 -> 132.25    img-alert-math-above 159.77 -> 145.77
warning / dropdown / admonition / tab / card forms: each 14px less, highlight on the image
```

### The documented limits behave as written (sample)

`probe.js . out V/cases-limits.js` (and base), `cases-places.js`, `cases-alone.js`: footnote under
another definition, reversed order (badge), under body text, quote or list content highlighted, heading
in a tight item, target line, closed tag line in an item (badge), link `(...)` and HTML tag over lines,
inline `$$` in an item, numbered-like line, selection ending on a backslash, `<img>` under a one-token
definition (badge) and under raw HTML (wider), under `[^1]: first note` (stays on the image). The
link-definition and footnote/raw-HTML-after-blank-line limits show only for a passage that is only the
tag; words then the tag is exact (the docs say "can").

### "Copy as Markdown" follows the same fixes

`copy-head.txt` against `copy-base.txt`: footnote word `first` (base: the whole definition), literal
backslash, indented heading, paragraph before `$$`, tight item `second` (base: `- first words here`),
bare and quoted table cell, `<kbd>` item, code and math over lines: head copies exactly the word.

### New tests fail on the previous code

Head's compiled tests against the base's compiled `src` (`out-hybrid`: `out-base` with head's `test/`),
then against head, for `inFilePlacement`, `rawCopy`, `commentMarkers`, `mystRawHtml`
(`node --import ./scripts/register-myst-patches.mjs --test ...`; `V/tests-on-base.txt`,
`tests-on-head.txt`):

```text
base src: tests 94, pass 88, fail 6, skipped 0   (exit 1)
head src: tests 94, pass 94, fail 0, skipped 0   (exit 0)
```

### No regression found against the base

`diff-page.js` (96 adversarial sources; each shown word, word pair and first-to-last passage, posted as
the page posts it, placed and copied by base and head; `diff-page.txt`):

```text
{"sources":96,"selections":691,"placedSame":392,"placedNarrower":261,"placedWorse":2,"copySame":428,"copyNarrower":235,"copyWorse":28}
```

- The 28 "copy longer" rows are all fixes: the base copied only the first line of a tight item; head
  copies the selected words.
- The 2 "placement" rows select the hidden body of an HTML-comment chip; the page shows no Comment
  button there at head or base (`cases-chip.js`, `chip-{head,base}.json`: no button, both).

`diff-planner.js` (same sources, source-range passages as a moved comment gives; `diff-planner.txt`):
`{"sources":96,"selections":713,"same":668,"narrower":0,"worse":15}`. All 15 are a passage starting at
the first character of a footnote definition, which now widens where the base wrote an end marker
there: the documented limit.

### No performance cost

`perf.js` (5104-line document, median of 7; `V/perf.txt`):

```text
render: base 182 ms, head 191 ms
word mid document: 478 / 474    tight item: 451 / 455    img closing a note: 468 / 479
footnote last word: 470 / 481   footnote first word: 477 / 698
```

Observation, not failed: a comment that starts at a footnote definition's first character costs one more
placement attempt (about +220 ms on this document), once, when the comment is created.

### Gates, review, CI

- `gh pr checks 675`: checks, report, security, static, static-windows, visual 1-4, visual-scope,
  viewer-graph pass (run 48585558953); integration, acceptance, perf, stress skipped on pull requests.
- `handoff CR-586`: "before first push at fa2f8c4: fnm exec -- just check: pass" (log
  `work/driver-check.log`, first line "check: format passed (0.4 s)"); "r6 inspector approved at
  fa2f8c4168745c04e6b933351218d60282d16123".
- `work/driver-preflight.log` ends "security-scan: passed for commit
  41ddfae0dc986cf48c5d1f23e6fc240e43bab63c", "ci-security: passed", "exit 0" (visual, integration,
  perf stages skipped on Windows). I did not run it.

### PR description

Posted body equals `work/pr-body.md` (a trailing newline apart). Deliverables rows 1 and 3 to 7, Known
gaps (a) and (b), Changes, the test-plan boxes: hold (above). Pending, not failed (Driver's, after this
run): "Screenshots to come" and the preflight box (preflight now passed, see above).

### Evidence

`V/evidence/`: 20 PNGs, `before.json`, `after.json`, `before-after.md` (before 3701e616, after
41ddfae0). Each image opened: light theme, no username or home folder, shows its claim.

### Cannot be shown

A real VS Code webview, GitHub's own rendering of the Markdown markers.

## Wording

Wording: Deliverables: "exact, except where a link's `(…)` part or an HTML tag is broken across the lines" -> "exact, except words under a heading inside the item, or where a link's `(…)` part or an HTML tag is broken across the lines"
Wording: Deliverables: "[the review comments page](docs/user/review-comments.md)" -> "[the review comments page](https://github.com/gsemet/markdown-okf-schema-studio/blob/41ddfae0dc986cf48c5d1f23e6fc240e43bab63c/docs/user/review-comments.md)"
Wording: Known gaps: "" -> "- \"Copy as Markdown\" of words under a heading that opens a tight list item (`- ## Title`, then words) copies the heading line instead of the words; the previous release does the same."

The relative link does not work on the PR page: the rendered body keeps `href="docs/user/review-comments.md"`
(`gh api -H "Accept: application/vnd.github.full+json" repos/gsemet/markdown-okf-schema-studio/pulls/675 -q .body_html`),
which from `/pull/675` leads to `/pull/new/docs%2Fuser%2Freview-comments.md` (checked with `curl -L`).
The blob address above has the new commit's page (HTTP 200); use the new head's SHA if it moves.

## To clear F1 and F2

Add gaps (a) and (b) to the known limits of `docs/user/review-comments.md`, the skill's `examples.md`
and REVIEW-226 (with its log entry), and correct the own-line `<img>` row. Put the copy case in the PR's
Known gaps (the Wording line above) or fix it. Or the owner accepts them as they are.

## Notes

- Refusal met, its text with the home folder written `~`: "refused: a shell write to
  ~/Projets/markdown-okf-schema-studio.worktrees/batch-14-CR-586-verify-base/out-hybrid is outside the
  folders this agent may write in (~/Projets/markdown-okf-schema-studio.worktrees/batch-14-CR-586;
  ~/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/586-comment-highlight-exact-remaining-cases;
  ~/AppData/Local/Temp/claude/78bc118259cc4dd6/06f11efb-edd7-4c44-bbf9-35ac2d9ec6c1/scratchpad); the shell
  follows the same rule as Write and Edit". It met an `rm -rf` of my temporary build, which I did not
  retry. The folder went with my detached worktree, removed at the end with
  `git worktree remove --force` (exit 0).
- No background task was started.

NOT VERIFIED
