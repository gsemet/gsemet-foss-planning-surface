# CR-543: hand-back after the merge of PR 606 (2026-12-04), for CR-545

Hand-back is `blocked`: the owner merged PR 606 at 06:18 UTC at the old head while rounds 9 to 11
were in progress. Nothing was pushed after that. The worktree is kept as it is.

## State

- PR https://github.com/gsemet/markdown-okf-schema-studio/pull/606: merged by rebase at head
  `82e18684848042af8e176b24d765c3590ccaffef`. `origin/main` is
  `f2fb635fe870fbc6e607b2f56f7164911d48f87f`, same tree as that head. Issue 604 closed by the merge.
- **`main` CI is red** at `f2fb635`: push run 47280337900, `integration (1)` failed (step
  `checkbox-toggle`: "Timed out waiting for the rendered Studio webview"), so `report` and `checks`
  failed too. All other jobs that ran passed. The branch's heavy run 47261103417, on the same tree,
  passed `integration (1)`: it looks like a flake, not proved. Not re-run. Log:
  `work/gates/main-ci-47280337900-failed.log`.
- Merged **without**: a Verifier run (none at any head after round 3), `just preflight` at the merged
  head (last pass at `8e4be98`), the clip, and the screenshots.
- Merged **with**: CI and heavy run green on the branch at `82e1868`, O-100 performance pass at
  `82e1868`, inspector APPROVE up to round 8.
- Review thread on `skills/writing-for-markdown-okf-schema-studio/SKILL.md` line 50 is still
  unresolved on the forge; its content is done (372a767). The reply stays unposted.

## The uncommitted work

- Worktree `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-543`, branch
  `chantier/batch-11/cr-543-review-comment-threads-stored-in-the-mar`, HEAD `82e1868`, 26 modified
  files, no untracked file, 990 insertions and 98 deletions.
- Patch: `work/rounds-9-11.patch` (1729 lines, sha256
  `e966430739a8feea6bd7858926b171ddb4726d8285356da1740b37abb6a58325`). Checked: it applies on
  `origin/main` f2fb635 and matches the worktree.
- **Not approved by any inspector.** Round 9: FIX-REQUIRED. Round 10: FIX-REQUIRED. Round 11 fixed
  round 10's items and was **never inspected**.

## Done (rounds 9 to 11, in the patch only)

- A selection edge in an image, an `<img>` tag, a `<...>` autolink or a bare, `www.` or email URL
  puts its marker just outside the whole construct, in a paragraph, heading, table cell, list item,
  note, at a line start too (O-105).
- An image inside a commented passage is framed (outline, dotted when resolved, none when comments
  are hidden); click and keyboard open the thread. Picture: `evidence/r9-image-autolink-highlight.png`.
  Width verdicts, centred figures and the HTML export follow.
- Page selection path fixed: images first in a table cell, markup before an image, tables in a quote
  or without outer pipes, footnote definitions, wrapped labels, titles and `<img>`, uppercase
  `<IMG>`, URLs in underscore emphasis, nothing read past a URL's end. "Copy as Markdown" shares the
  alignment (BLOCK-273 test).
- Words under a tag line that opens a raw HTML block: no marker is left where the renderer drops it.
- An undefined `![citation needed]` is no longer read as an image.
- REVIEW-226, `requirements/tiers/log.md`, `docs/user/review-comments.md`, the writing skill.
- Gates at this tree (round 11 coder's logs `work/gates/*-r11.log`): `just requirements-update`,
  `just check` (unit 5977 pass, 0 fail, 7 skipped), 21 Chromium page tests with `commentRestyle`,
  `just package`.
- Coder reports: `work/coder/r9.md`, `r10.md`, `r11.md`.

## Left, for CR-545

### Product and delivery

1. Take the patch onto a new branch from `origin/main` and have rounds 9 to 11 **inspected**.
2. Two rulings still open (see below).
3. Commit. Round 9 suggested `fix(vscode): keep an image or a URL whole in a comment`. Use the
   project's `Assisted-by` trailer: the `Co-Authored-By` line that `r10.md` and `r11.md` suggest is
   forbidden (O-93, git-commit-message guideline).
4. A CHANGELOG line of its own: the merged `feat` lines cite PR 606.
5. Not run on this work: `just preflight`, `just ci-static`, the visual jobs, the heavy CI run,
   app-window tests, the Verifier.
6. Performance: O-100 passed at `82e1868`. The page code changed since (`commentPlan.ts`,
   `commentPlacements.ts`, `widthMode.ts`, `widthVerdicts.ts`, `commentMarkers.ts`); only the restyle
   tests were re-run (74 and 77 elements, edit mode off), no timing and no edit-mode-on figure.
7. No real VS Code test selects text in a table cell, a list item or a note and saves a comment.

### Known limits to name (accepted, O-105, O-107, O-108)

The patch already names (a), (b), (c) with their source text in REVIEW-226 and the user doc. No
posted PR body names any of them (the merged body is the one of `82e1868`).

- (a) one-token footnote definition: `x[^1]`, `[^1]: ![alt](a.png)` (also `<https://example.com/x>`,
  a bare URL, `<img ...>`, one word). Takes in the surrounding quote, list or note.
- (b) an `<img>` that is its own HTML block: `> <img src="a.png" alt="alt">`. Takes in the quote,
  note, alert or loose list. O-107 said no safe place exists; the coder found one does:
  `work/coder/r10-own-block-img.patch` (5 files, unfinished, no tests, not applied).
- (c) image or URL in a later four-space paragraph of a footnote or definition list:
  `x[^1]`, `[^1]: First.`, blank line, `    See <https://e.org/x>`; or `Term`, `: First.`, blank line,
  `    See <https://e.org/x>`.
- Literal backslash highlight after a line ending in `\` (`{list-table}` row): accepted; named in
  REVIEW-226 (S1 table), **not found in `docs/user/review-comments.md`**.

### Open rulings (not accepted yet; the docs say "awaiting a decision")

1. Plain words in a later four-space paragraph: `x[^1]`, blank line, `[^1]: First.`, blank line,
   `    Second plain words here` (and the definition-list form). No safe place that keeps both
   renders; widens, as at `82e1868`. O-108 says it is handed back blocked. Possible other way, facts
   only (`r11.md`): inline markers inside that paragraph keep the Studio render when text precedes the
   start marker, and a plain reader then shows them as text in its code block (as in the ruled
   backtick-fence limit); a start at the paragraph's first character changes the Studio render.
2. Footnote definition of one token followed only by a title: `[^1]: See (accessed today)`,
   `[^1]: https://e.org/x (accessed today)` (all shapes in `r11.md`). A plain reader reads a link
   reference definition; no safe place found; widens, as at `82e1868`.

Both "awaiting a decision" passages (user doc, REVIEW-226, skill examples) must be rewritten once
ruled: they should not ship as they are.

### Other limits the coder listed, not ruled

- A passage that ends inside a raw HTML block outside any quote, list or note (`<div>hello</div>`,
  `<p align="center">` around `<img>`): badge only.
- Words under a tag line that opens a raw HTML block (`<img src="a.png">`, next line
  `caption words`): whole block.
- A start at the first character of a footnote definition also highlights what the preview shows
  between the text before and the footnotes.
- `ab_https://e.org/x` (not linked by Studio): the start widens; no safe place searched.
- An image selected alone shows no Comment button.
- `.vscodeignore` lets stray files under `out/` into a locally built VSIX, so `just package` fails
  its secret scan locally until `out/base-8a9df92f` and the like are set aside.

### PR body

`work/pr-body.md` holds the round 9 and 10 changes but not round 11's: the sentences to change are
listed in `work/coder/r11.md` ("PR body sentences to change"). It is the body of merged PR 606; the
second PR needs its own (what rounds 9 to 11 change, the limits above, the figures' head).

### Feature clip: nothing of the second take was done

`work/clip/` is untouched (first trial, filmed with the round 5 VSIX; storyboard `clip.md`, status
draft; `scenario.mjs`; `stage/checkout-timing.md`). No `trial-1/` folder was made. The story is
approved (`work/clip-answer-1.md`). Open changes, all eight:

1. Text readable on a phone: film with `window.zoomLevel: 1` (or the kit's nearest equivalent); keep
   the spec's title and table; shorten the intro to one short line; the thread block must still show
   above the caption.
2. No scrollbar anywhere: Studio page, text editor (`editor.scrollbar.vertical: "hidden"`), thread
   popover. A clip-only setting or style, no product change.
3. Panes about 58% raw text, 42% Studio, if the table and thread still fit.
4. Two panels (owner's requirement): the zoom rectangle is exactly the Studio pane (no cut sliver of
   raw text). Every change of the file shows in the full two-pane view: the comment, the agent's reply
   (before the zoom), the accepting reply (unzoom as it is sent, so the third comment appears in the
   raw text on screen), then the cell change and the removal.
5. Agent reply on one line, for example "Tax rates cached: 150 ms holds. Set 150 ms?".
6. About 17.5 s: agent reply at 6.0 s, click at 7.4 s, zoom at 7.9 s, mark 8.4 to 10.0 s, apply about
   0.6 s after the unzoom ends, end about 2.5 s after the change.
7. Park the pointer beside the "150 ms" cell before the agent applies; do not move it home after.
8. Caption 2: "The agent **replies** inside the Markdown file".

Then: new trial take, approval (`blocked approval: storyboard`, to the Chief of Staff), real take
with a VSIX of the PR head, clip files into `docs/demo-video/clips/comment-thread-in-file/` with
`clip.md` recording the approval, saying that the agent is scripted (also in the PR body). The clip
must show the highlight on the cell's text only (Amendment 1). No image may show the username or home
folder.

## Left in place, not mine to remove

- `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/r6-probe.mjs` and the earlier temp
  folders.
- Worktree `out/reports/r10/` and `out/reports/package/markdown-okf-schema-studio.vsix` (round 11,
  sha256 `a32717980b76cb7103e6ea8a1ce1f33e5e033bcdd9f229ebade40b494b4488f0`).

## Refusals and deviations (lease 2)

- `t3_background_wait` on a subagent ID, refused: "None of these IDs is running background work on
  this thread, so this request registers no wait for them. If the task already finished, read its
  output now. Otherwise pass the task ID of a background command or Monitor you started. Subagent,
  Agent tool, and Workflow runs already keep the thread working until they finish, and delegate_task
  IDs don't go here either."
- `chantier phase ... --note`, refused: "chantier: error: unrecognized arguments: --note r9 coder
  done: images and URLs marked outside; two forms have no safe place (footnote one-token, own <img>
  HTML block)". Recorded with `note` instead.
- Coders reported no refusal in rounds 9 to 11.
- Workers asked to run in the foreground ran in the background (round 10 coder and inspector, round
  11 coder); I ended turns while they ran, relying on T3 keeping the thread working.
- I sent messages to running workers: O-107 to the round 10 coder, O-108 to the round 10 inspector
  (which had just finished and was resumed by it, against the "never resumed" rule), the merge to the
  round 11 coder.
- The coders used `cd` into the CR folder a few times, against their card (r9 to r11 notes).
- `just package` in rounds 9 to 11: stray `out/` items were moved aside and moved back by the coders.
