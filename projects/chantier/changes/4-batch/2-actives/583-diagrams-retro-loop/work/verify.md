# CR-583 verification

Head: a00ef33a1f7cdbad4e1fce751ddfa5f6ded7dbc1

Base: origin/main 076a3dce82584ff32c58405b0deac0ebbf5fdd13. PR 588.
`<wt>` is the CR's worktree, `<work>` this work folder, `<base-svg>` is `<work>/scratch/verifier-base-svg`
(the base's drawings). Every claim is judged at a00ef33a. None is carried from an earlier judgment.

## Failed

### F1. The renders show no clipped or overlapping text ("Texts and form", Evidence): FAILED (a00ef33a)

Command: `python -I <work>/verifier/overlaps.py <wt>/docs <base-svg> <pages> <profile> <13 changed names>`
(headless Chrome measurement), output in `<work>/verifier/overlaps.log`:

```
== cr-lifecycle: 2 at head, 2 on base
  on base too  text/box edge: "then close --yes: each CR of 3-done/ → 5-archives/,"
  on base too  text/box edge: "👤 your go"
== surface-server: 1 at head, 1 on base
  on base too  text/box edge: "fetch · push"
```

Seen in the head's renders, crops opened:

- `<work>/verifier/evidence/overlap-cr-lifecycle-close-note.png`: the "your word" box's bottom border
  crosses the tops of "then close --yes ...", and the note's third line, "the batch's own files are
  deleted", lies below the PAUSE panel.
- `<work>/verifier/evidence/overlap-surface-server-fetch-push.png`: the server box's right border runs
  through "fetch" of "fetch · push".

Both are the same on base (not introduced here). Both are in drawings this CR changes, and Known gaps
names neither. ("👤 your go" is a box that straddles a band edge, not a defect.)

### F2. PR body, `cr-folder-lifecycle` row, "two overflowing texts fixed": FAILED (a00ef33a)

Command: `git -C <wt> diff -U0 076a3dce...a00ef33a -- docs/cr-folder-lifecycle.svg`. The only text
elements of the base that change are:

```
-📝 QA / Retro findings          +📝 QA findings                      (content change, section A)
-merged, named by the merge time · batches/batch-NN.json, .md
+merged, named by the merge time                                      (rest moved to the archive box)
```

Command: the same measure on the base, `<work>/verifier/overlaps-base.log`:

```
== cr-folder-lifecycle: 1 at head, 1 on base
  on base too  text/box edge: "merged, named by the merge time · batches/batch-NN.json, .md"
```

(there "head" is the base file, given as both arguments). The base render
`<work>/verifier/evidence/before/cr-folder-lifecycle.png` shows that one overflow, the 5-archives
subtitle, and no second one. One overflowing text was fixed, not two. `evidence/audit.md` line 29
says "two texts" as well.

## Passed

### P1. Diff scope: docs drawings and text versions only (a00ef33a)

`git -C <wt> diff --name-only 076a3dce...a00ef33a`: 23 files, all `docs/*.svg` (13) or
`docs/*-texts.md` (10). `--shortstat`: `23 files changed, 553 insertions(+), 166 deletions(-)`.
`README.md` is not in it; its image alt texts (lines naming `.svg`) are generic titles, none made false.
`git -C <wt> rev-parse HEAD` -> `a00ef33a1f7cdbad4e1fce751ddfa5f6ded7dbc1`;
`git -C <wt> status --porcelain` -> empty.

### P2. Gaps A to E are drawn, in the SVGs and their descriptions (a00ef33a)

Command: `git -C <wt> diff 076a3dce...a00ef33a -- docs` read for the 13 SVGs, and
`git -C <wt> grep -nE "retro critic|kept retro|Debugger|Demo explorer|Conflict resolver|T3 Code|Sonnet 5\.5|board's Griller|chantier login" a00ef33a -- 'docs/*.svg'`.
Output (drawn labels):

- A: retro critic in `cr-lifecycle` (retro-points.md, critic, `4-batch/retro.md`, kept points offered,
  your word, `1-inbox` or GitHub issue), `cr-lifecycle-simple`, `release-driver` ("no retro critic" for
  the owner's remarks; the loop is marked as not in the example; no figure changed),
  `batch-lifecycle` ("one read-only retro critic checks each ..."), `cr-folder-lifecycle`
  ("🔬 kept retro points", "filed on your word").
- B: `how-chantier-works` has "Retro critic", "Demo explorer", conflict resolver; both simple drawings
  have "🔬 Retro critic"; `batch-flow` and `batch-flow-server` have "🔬 Retro critic" and "🔧 Debugger".
  The mark 🔬 differs from the spec critic's 🧐.
- C: `how-chantier-works` lines 202 and 206 name T3 Code for both modes.
- D: `surface-server` has "The board's Griller, a headless run the server starts" (not on T3 Code) and
  "after chantier login, a client's chantier command runs on the server's machine"; the two absolute
  statements now carry their exceptions.
- E: "its configured model: Sonnet 5.5 by default" in `how-chantier-works` and the simple foreman one.

Sources read at the head: `references/retro-critic.md` ("Default: drop ... Check each point against the
sources", "Write, commit, push and post nothing"), `topics/retro-critic.md`, `topics/retro-route.md`
("offer only kept points, with no recommendation, ranking or preference"), `docs/hosts.md` (T3 Code in
both modes; "the headless board Griller is not implemented on T3 Code"), `topics/demo.md`,
`config/chantier.defaults.yml` (claude `foreman`: claude-sonnet-5-5, effort medium; copilot `foreman`:
claude-sonnet-5.5, no effort). The drawings agree.

### P3. Nothing absent from the base is drawn: no model lists, no fallback (a00ef33a)

Grep (case-insensitive) in `<wt>/docs`, `{*.svg,*-texts.md}`, for
`list of models|ordered list|model list|first choice|first preferred|fallback|Gemini|OpenAI|coming soon|\bcoming:`
-> no match. Grep for `Sonnet|Opus|Haiku|GPT-|claude-[a-z]+-[0-9]` -> two hits each in
`how-chantier-works` and `how-chantier-works-simple-foreman` (SVG and texts) only: the Foreman's model.
No model table. `config/chantier.defaults.yml` holds one model per role.

### P4. Each drawing parses; changed drawings keep a description and texts (a00ef33a)

Command: inline `python -I` with `xml.etree.ElementTree`, head against base, on the 15 SVGs. Output:

```
batch-flow-server parses, desc 1134 -> 1419 changed
batch-flow parses, desc 974 -> 1113 changed
batch-lifecycle parses, desc 2636 -> 3003 changed
batch-modes parses, file unchanged, desc 1226
batch-pace parses, file unchanged, desc 951
cr-folder-lifecycle parses, desc 1850 -> 1908 changed
cr-lifecycle-line parses, desc 592 -> 622 changed
cr-lifecycle-simple parses, desc 1785 -> 2055 changed
cr-lifecycle parses, desc 6020 -> 6904 changed
how-chantier-works-simple-direct parses, desc 819 -> 944 changed
how-chantier-works-simple-foreman parses, desc 827 -> 1057 changed
how-chantier-works parses, desc 1666 -> 2127 changed
planning-modes parses, desc 1427 -> 1427 same
release-driver parses, desc 3017 -> 3530 changed
surface-server parses, desc 1291 -> 2436 changed
```

`planning-modes` only moves a line and its "starts" label (`git diff -U0` of that file), so its
description and `planning-modes-texts.md` are rightly the same. Of the 11 changed drawings with a texts
file, the other 10 change it (P1); `batch-flow` and `batch-flow-server` have none and gain none.
Legends that list roles (read at their lines in `cr-lifecycle`, `cr-lifecycle-simple`, `release-driver`,
`batch-flow`, `batch-flow-server`) name the added retro critic; the Debugger and the Conflict resolver
fall under the legends' "worker" entry.

### P5. Renders: all 13 rendered at the head; no new overlap; no username or home folder (a00ef33a)

Renders in `<work>/verifier/evidence/renders/<name>.png`, each opened: none shows a username or a home
folder. `<work>/verifier/overlaps.log`: 0 findings for batch-flow, batch-flow-server, batch-lifecycle,
cr-folder-lifecycle, cr-lifecycle-line, cr-lifecycle-simple, how-chantier-works, both simple drawings and
planning-modes (base: 1 for cr-folder-lifecycle, 2 for planning-modes, both fixed). release-driver: 16 at
head, 16 on base, all "on base too" (faint timeline gridlines behind labels). No finding is new anywhere.
Grep of `<wt>/docs` for the username and home-folder path forms -> no match.

### P6. Tests and gates (a00ef33a)

- `just test skills/chantier/scripts/cli/tests/test_doc_pages.py`, run by me in `<wt>` ->
  `30 passed in 2.15s`; `status --porcelain` empty afterwards.
- `just check`, not run by me: log `<work>/scratch/just-check-prepush.log`, first line
  `uvx ruff@0.17.5 format --check skills scripts`, tail `3850 passed, 39 skipped in 302.17s (0:05:02)`
  then `release-notes: ... ok`. The log holds no SHA; the SHA is from the note in `handoff CR-583`:
  "before first push at a00ef33: just check: pass".
- No long gate pass at a00ef33 (`handoff CR-583`: "[ ] long gate passed"). `status`: "long gate owed:
  none". Documentation only, so none owed by the diff; not run. If CR-583 ends as the top of its part of
  the stack, `AGENTS.md` asks the local Windows `scenario` there. No eval dry run owed.
- CI was still running when read (`gh pr view 588`): not relied on.

### P7. PR description, apart from F2 (a00ef33a)

`gh pr view 588 --repo gsemet/chantier` body saved, then
`git diff --no-index --ignore-space-at-eol --ignore-blank-lines <work>/pr-body.md <saved>` -> exit 0;
posted head is a00ef33a. It has the audit table with the 15 drawings (13 changed, 2 not, matching P1),
the base commit `076a3dc`, the base-rule rows (matching P3 and the config), Known gaps whose three
bullets hold at the head, the Review box backed by the notes "r2 inspector approved at 4d16ebe..." and
"committed as 46c745eb, rebased ... as a00ef33a (clean, same patch)". Evidence, Verified and CI boxes are
unchecked.

## Notes (not failures)

- Known gaps does not itself name the change `model-lists-per-role`; the name is under Internal
  references. The specification asks for it in Known gaps.
- Images are not attached to the PR yet.

NOT VERIFIED
