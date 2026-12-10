# CR-588 verification

Head: 622c5ebcb9c9d0ecc3005c85884e157b6c13d352

Base: `3701e616bf936ef22ac5fc3a0afda50fc1cabebd` (`main`). PR 674, draft, `headRefOid` equal to the head.

Result in short: the behaviour meets the specification at this head. The verdict is NOT VERIFIED on
the pull request description only (two faults, "Failed claims").

## How to read the commands

`<head>` is the CR worktree at 622c5eb, `<base>` a detached build of 3701e616 (removed at the end of
the verification), `<v>` is `work/verifier/`. `<py>` is `<head>/.venv` Python. The probes render with
the preview's own renderer, sanitizer, page script and stylesheets (the visual harness), select with a
real mouse drag, and write through the product's comment controller over the memory store
(`<v>/host.js`). Their intermediate files were deleted afterwards; running the probes rewrites them.

- demo: `<py> <v>/probe.py <head> <base> demo_flow`, log `<v>/probe-demo.log`, "0 failure(s)".
- constructs: `<py> <v>/probe.py <head> <base> constructs`, log `<v>/probe-constructs.log`. One FAIL
  there, `lines`: the floating toolbar covered the button because the sample started at the top of the
  page. Rerun with paragraphs above it (`constructs case:lines`), log `<v>/probe-lines.log`,
  "0 failure(s)".
- limits: `<py> <v>/probe.py <head> <base> not_offered`, log `<v>/probe-limits.log`, "0 failure(s)".
- colours: `<py> <v>/probe.py <head> <base> colours`, log `<v>/probe-colours.log`, "0 failure(s)".
- core: `node --import <head>/scripts/register-myst-patches.mjs <v>/core-probe.js` (run on the built
  `<head>` and `<base>`), log `<v>/core-probe.log`, "0 failure(s)".

## Claims

Every claim below was judged at 622c5ebcb9c9d0ecc3005c85884e157b6c13d352.

### 1. A selection inside a code block offers the Comment button (met)

demo: `PASS base light/dark: no Comment button over code`, `PASS head light/dark: Comment button over
a passage of code`, `PASS head dark: Ctrl+Alt+M opens the comment box`. Posted target:
`{'kind': 'code', 'block': 1, 'start': {'line': 2, 'column': 12}, 'end': {'line': 2, 'column': 25},
'text': 'width * height'}`. No page error. limits: a triple click on the last line targets the line
without its line break.

### 2. Save writes block markers and a target, the code unaltered, in one undo step (met)

demo: `PASS host accepts and creates in one undo step :: {'validMessage': True, 'results': [[True,
None]], 'undoSteps': 1}`, `PASS code block bytes unchanged, markers around it`. The written file holds
the start marker, the unchanged fence, the end marker and the thread block with
`<target kind="code" block="1" start="2:12" end="2:25">`, as the PR's example shows.

### 3. The preview highlights exactly the passage, in every kind of code block (met)

constructs: for each of the cases below, `host creates :: [[True, None]]`, `document otherwise
unchanged` and `highlight is exactly the passage`: one character, one-line block of an unknown
language, no language, two lines with a blank one (`lines`), `{code-block}` with caption and line
numbers, `{code}`, `{sourcecode}`, `{code-cell}`, tilde, indented, list item, admonition with two
blocks (`block` 2), blockquote, emoji and `<>&`, `&amp;`, `-->`, `</target>`, tabs, `<details>`, raw
`<div>`, `+++`, HTML comment in code, dropdown, version directive, tab set, grid, a broken directive
before it, a ```` ```math ```` fence before it, a mermaid fence and a `{literalinclude}` before it.
In containers only the target is marked. demo: `PASS head light/dark: code text unchanged by the
highlight`, `click on the highlight opens the popover`.

### 4. The passage is found again, else "Target not found" (met)

core, "finding the target again": found at start; once elsewhere after lines were inserted above;
nearer occurrence on each side; equal distance takes the one after; not found when deleted or when the
rank names no code block; the same text in another block never used; `block="2"` in an admonition.
core, "which blocks count in the rank": mermaid, math and `{literalinclude}` are not counted; `{code}`,
`{code-block}`, `{sourcecode}`, `{code-cell}`, tilde and indented blocks are. demo: `highlight follows
the moved passage` (light and dark), `deleted passage: badge, no highlight, no orphan box`, `popover
says Target not found above the messages`.

### 5. Where no passage comment is offered, and the 10 000 limit (met)

limits: `raw HTML <pre>: same message as the base build, no target`; `footnote code: no Comment
button`; `code inside included content: no Comment button` (the harness resolves no include: the
rendered block was marked as the product's render marks it); a selection crossing paragraph and code
behaves as on the base; 10000 characters: button and shortcut; 10001: neither; `showComments off: no
button, no box`. Diagram and math figures are not code content (core rank checks above; code in
`<head>/src/page/modules/codeSelection.ts`). A second thread on the same passage gives one highlight
and a badge, without "Target not found"; a second passage of the same block gives two highlights.

### 6. An older version shows the thread as orphaned and never rewrites it (met)

core: `PASS base build: orphaned, thread block not valid, file not rewritten`. demo: `PASS base build
lists the written thread as orphaned :: the thread block is not valid`.

### 7. The host refuses a target whose text is no longer at its position (met)

`node --import ./scripts/register-myst-patches.mjs <v>/host.js <head> create <char.md> <stale.json>
<out.md>` (a posted message of the constructs run, its target text changed from `*` to `+`):
`{"validMessage":true,"results":[[false,"The document changed meanwhile. Try again."]],"undoSteps":0,
"threads":[]}`, and `cmp` of the output with the input: unchanged.

### 8. Format: reading, validation, repair, render invariance (met)

core: hostile body (`-->`, `</comment>`, `</target>`, `&amp;`, tabs, LF and CRLF, emoji) comes back
exactly; eleven unreadable `<target>` forms give "the thread block is not valid" and are not
rewritten; a block without `<target>` is a whole-block thread; marker repair keeps the target byte for
byte; render with and without the thread is equal for fenced, tilde, indented, `{code-block}`,
`{code}`, `{sourcecode}`, `{code-cell}`, list item and admonition; the create-message validator
accepts a valid target and drops the malformed ones.

### 9. The review skill lists the target and keeps it on reply (met)

`<py> -B <head>/skills/review/scripts/comment.py list <v>/skill/demo.orig.md`:

```text
t_1a2b3c4d open
  passage: 
  target: block 1, 2:12 to 2:25
    width * height
  c_5e6f7a8b Ada 2026-12-10T13:00:00.000Z
    Should this round the result?
```

`--json` carries `"target": {"block": 1, "start": "2:12", "end": "2:25", "text": "width * height"}`.
`diff <v>/skill/demo.orig.md <v>/skill/demo.md` (after `comment.py reply`): three added `<comment>`
lines only, the target unchanged. The empty `passage` for fenced lines is the same at the base.

### 10. Shipped examples are valid (met)

core: `PASS docs/user/review-comments.md` and `PASS skills/writing-for-markdown-okf-schema-studio/
references/examples.md`: one example with a target each, thread valid, target found at its start.

### 11. Autonomous decision: code blocks counted together in one page element (accepted)

constructs: `<details>`, raw `<div>` and `+++` cases create and highlight the right passage; the other
cases and the stale-target refusal (claim 7) show that the lowering does not accept a wrong text. Both
new tests of it fail on the earlier loop (`work/coder/r2.md`, line 37).

### 12. Autonomous decision: underline and light tint (accepted)

colours: dark code background, tint `rgb(42, 26, 0)`, contrast 11.37 (plain 11.25); light code
background, tint `rgb(255, 241, 184)`, 14.54 (plain 14.46); underline in every case; resolved: dotted
underline, no tint. Images `after-light-code-open.png` and `after-light-code-resolved.png`.

### 13. Requirements, changelog, files (met)

`git -C <head> diff --stat 3701e616 622c5eb`: 62 files; `SwRS-MDOKFSTUDIO-REVIEW-237` to `240` added;
`021`, `038`, `049`, `054`, `225` to `228`, `230`, `233` changed; `StRS-MDOKFSTUDIO-REVIEW-003`
changed as the PR quotes it, `approved_at` moved to `2026-12-10T14:06:48+01:00` (the owner's answer
code-comments-Q1); `requirements/tiers/log.md` has the entry; the changelog line ends
`(CR-588 code-comments, PR #674)`.

### 14. Gates, CI, tests and Review box (met)

- `gh pr checks 674` at 622c5eb: `checks`, `report`, `security`, `static`, `static-windows`,
  `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` pass; the real-window
  jobs are skipped on a pull request.
- `gh run view 48579400191 --json headSha,conclusion,event,jobs`: `workflow_dispatch`, head 622c5eb,
  success, including `integration (1)`, `(2)`, `(3)`, `perf`, `stress (1)`, `(2)`, acceptance and the
  four visual jobs. `integration (1)` ran the review-comments step, which holds the new real VS Code
  case of `test/integration/commentWrite.test.ts` (save, found, follows an inserted line, not found,
  delete).
- `chantier log CR-588`: "before first push at 85cc9e4: just check: pass", "... just
  requirements-lint: pass", "... just requirements-ids-check: pass"; "r2 inspector approved at
  9e20055", "move 058e717..85cc9e4 (conflict) inspector approved at 85cc9e4", "r3 inspector approved
  at 85cc9e4, committed as 622c5eb".
- `work/security-scan.log`, last line: "security-scan: passed for commit
  622c5ebcb9c9d0ecc3005c85884e157b6c13d352 (blocking findings 0, failures 0)".
- `git diff --stat 85cc9e4 622c5eb`: `.secrets.baseline`, `CHANGELOG.md`,
  `test/integration/commentWrite.test.ts` only.
- "They fail on the previous code": `git cat-file -e 3701e616:src/core/comments/codeTarget.ts` exits
  128, and the new core and session tests import that module; the page behaviour the new page tests
  expect is absent at the base (claim 1); `work/coder/r1.md` records `just requirements-update`.
- `chantier handoff CR-588`: PR 674, head 622c5eb; no long gate exists for this project.

### 15. Before and after evidence

`verifier/evidence/before-after.md` (before: 3701e616; after: 622c5eb). All 18 images opened: made-up
content ("Rectangle helpers", author "Ada"), no user name, no home folder.

| Path under `verifier/evidence/` | Caption |
| --- | --- |
| `before-comment-button-light.png`, `after-comment-button-light.png` | Selecting code: no Comment button before, a Comment button after (light) |
| `before-comment-button-dark.png`, `after-comment-button-dark.png` | Selecting code, before and after (dark) |
| `before-highlight-light.png`, `after-highlight-light.png` | The commented passage is highlighted in the code; an older version lists the thread as orphaned (light) |
| `before-highlight-dark.png`, `after-highlight-dark.png` | The same (dark) |
| `before-popover-light.png`, `after-popover-light.png` | The thread opens from the highlighted code (light) |
| `before-popover-dark.png`, `after-popover-dark.png` | The same (dark) |
| `before-target-not-found-light.png`, `after-target-not-found-light.png` | The passage is gone: badge on the block and "Target not found" (light) |
| `before-target-not-found-dark.png`, `after-target-not-found-dark.png` | The same (dark) |
| `after-light-code-open.png`, `after-light-code-resolved.png` | Highlight on a light code background, open and resolved (after only) |

### 16. The PR description renders (met)

The posted body renders with its nine sections; its Mermaid source, rendered with the repository's
`mermaid.min.js`, gives the four nodes and the four labelled edges.

## Failed claims (PR description, at 622c5eb)

### A. Screenshots of a visible change are missing

`gh pr view 674 --json body`: Impacts says "Screenshots (provisional): to be added from the
verification run, light and dark." The body holds no image and no `No screenshot:` line. The project's
pull request guideline requires the before/after in Impacts.

To fix: push the pairs of claim 15 as the guideline's "Screenshots in the PR" says, link them in
Impacts with their captions and the SHAs `3701e61` and `622c5eb`, and remove the "(provisional)" line.

### B. Code in a footnote definition is left out

Impacts says "Fenced and indented code and the `{code}`, `{code-block}`, `{sourcecode}` and
`{code-cell}` directives take a comment on a passage. Diagrams, math, included content and raw HTML
code do not." Known gaps names raw HTML only. A fenced block inside a footnote definition takes none:
limits, `PASS footnote code: no Comment button` (sample: `[^f]: note` followed by an indented
```` ```python ```` fence). `SwRS-MDOKFSTUDIO-REVIEW-038` states it; the body does not, and the
specification did not ask for it.

To fix: Impacts, "Diagrams, math, included content, raw HTML code and code inside a footnote
definition do not."; Known gaps, add "Code inside a footnote definition takes no comment on a
passage."

## Wording

Wording: Blast radius: "Grade: 2" -> "Grade: 3" (the template's grade 3 covers formats: the document format gains an element and threads already written stay orphaned after a revert)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: pull request checks and the full run with real VS Code at `622c5eb`"
Wording: Test plan: "`just requirements-ids-check` at `85cc9e4`;" -> "`just requirements-ids-check` at `85cc9e4` (since then only a test, the changelog line and the secrets baseline changed; CI green at `622c5eb`);"
Wording: Changes: "New `src/page/modules/codeSelection.ts`: the Comment button over code, and the highlight." -> "New `src/page/modules/codeSelection.ts` reads a passage selected in a code block; `commentCompose.ts` offers the button over it and `commentPlan.ts` highlights it."
Wording: Impacts: "(owner's review requested)" -> "(for the owner to review)" (`gh pr view 674 --json reviewRequests,author`: no request, the author is the owner)

## Seen, not caused by this change

- A thread without a target around a plain fenced block shows under "Orphaned comments" and no badge,
  at the base and at the head (demo, the two `INFO` lines).
- A drag that starts on the first character of a highlight selects nothing, and one that ends on a
  highlight opens its popover over the button; both happen on prose highlights at the base.

NOT VERIFIED
