# CR-687 description check: NOT VERIFIED

Head: ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb
Base: 5d285785f5c73432efd659745e62b7ec5e3ca7c2. PR 817, posted body (equal to `work/pr-body.md`).
Failed: D1 Summary (highlighting), D2 Autonomous decisions (when the highlighter loads), D3 Impacts (re-highlighting).
Three sentences to reword; no code change asked. The title, figures, tables and boxes hold.

`<worktree>` is the CR worktree, `<work>` the CR's work folder.

## Failed claims, judged at ae90f3a

### D1. Summary: "Past 256 chunks, [...] every keystroke rendered, sanitized and highlighted the whole document"

Highlighting was not redone for a document of 400 code blocks or fewer: the highlight cache (400 entries) held them all.
The body's own example is one: `c9-before.txt` shows 400 entries, 121,560 characters, all of the 400-chunk document.

Command, base build (detached worktree `out/verify-base`, `tsc -p`, removed afterwards):
`node --import <base>/scripts/register-myst-patches.mjs <work>/verifier/desc-probe.mjs <base>/out/src`

```
400 chunks, 100 code blocks: cold 100 grammar runs, one-word edit 0
400 chunks, 400 code blocks: cold 400 grammar runs, one-word edit 0
```

Replace with: "so every keystroke rendered and sanitized the whole document again (about 2 s at 400 chunks, 44,800 lines); past 400 code blocks, it also highlighted them all again."

### D2. Autonomous decisions: "The highlighter still loads only for a document that has a code block."

Inline code alone loads it, at the base and at the head (both test `<code`, `mystRenderer.ts:86`). Not a regression.
Same probe, same output at `<base>/out/src` and at `<worktree>/out/src`:

```
no code at all: highlighter loaded false
inline code, no code block: highlighter loaded true
```

Replace with: "When the highlighter loads does not change: a document with no code, inline or in a block, does not load it."

### D3. Impacts: "Past 400 code blocks, the first edit in another chunk highlights that chunk's blocks again."

It happens only when that chunk's blocks were among the evicted ones.
Command, head: `node --import <worktree>/scripts/register-myst-patches.mjs <work>/verifier/desc-probe2.mjs <worktree>/out/src`

```
600 blocks: cold 600 runs; edit of chunk 150: 0; then first edit of chunk 299: 0
600 blocks: cold 600 runs; edit of chunk 150: 0; then first edit of chunk 1: 10
```

Replace "highlights that chunk's blocks again" with "can highlight that chunk's blocks again".

## What holds, judged at ae90f3a

- Head: `gh pr view 817 --json headRefOid` = ae90f3a; `git ls-remote` gives the same. Draft, base the CR-686 branch.
- Posted body = `work/pr-body.md`: `diff --strip-trailing-cr -B` empty.
- Renders: `gh api .../pulls/817` as `application/vnd.github.html+json` gives the headings, 2 tables, 6 checked boxes, the lists and one Mermaid block (source read, not drawn here). No image, so no look.
- Figures: both tables and the noisy-sample ranges equal `work/coder/c9-before.txt` and `c9-after.txt`; rerun recorded in `verify.md` C9.
- Changes: agree with `git diff 5d285785..ae90f3a -- src`.
- Old-code failures: `work/coder/before-c1-c4.txt` and `verifier/evidence/tests-before.log`: 5 of 5 fail, 270/270/420/1/270 as stated.
- Boxes: `just check` passed: `work/gates/check-ae90f3a.log`, first line the full SHA, `EXIT 0`. Review: CR log "r1 approved at 5d28578, committed as ae90f3a". CI: `gh pr view 817 --json statusCheckRollup`, every check SUCCESS or SKIPPED (real VS Code jobs skipped on a PR). Tests, requirements, changelog: in the diff.
- Known gaps: the three out-of-scope points and the campaign (`4-batch/1-pending/694-...`); 5 idle minutes = `DEFAULT_IDLE_MS = 300_000`; the stop rule agrees with `buildQueue.ts`; no real-window measure, as `verify.md` says.
- No `issue:` line in the CR's `STATUS.json`: no `Fixes` line owed. Internal ids only under Internal references.

## Wording

Wording: Known gaps: "the real case is the first render after the idle stop" -> "for example the first render after the idle stop"
Wording: Impacts: "renders the HEAD text with the same caches" -> "renders the last committed text (HEAD) with the same caches"
