# CR-687 description check, second pass: VERIFIED

Head: ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb
Base: 5d285785f5c73432efd659745e62b7ec5e3ca7c2. PR 817, draft, posted body.
open: none

`<worktree>` is the CR worktree, `<work>` the CR's work folder. Scope: D1, D2, D3 of the first pass, and what changed
since its copy (`work/scratch/pr-body.checked-1.md`).

## Posted text, judged at ae90f3a

`gh pr view 817 --json headRefOid,isDraft,baseRefName,title,body` (saved `work/scratch/pr-817-pass2.json`): head
ae90f3a, draft, base the CR-686 branch, body equal to `work/pr-body.md` (line endings aside).
`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: five sentences changed (D1, D2, D3 and the
two wordings of the first pass), no heading, table, diagram or box.

## D1. Summary (highlighting): holds, judged at ae90f3a

Posted: "every keystroke rendered and sanitized the whole document again (about 2 s at 400 chunks, 44,800 lines);
past 400 code blocks, it also highlighted them all again."
Base and head, 400 chunks (counted by `splitIntoRenderChunks`), one word edited:
`node --import ./scripts/register-myst-patches.mjs <work>/verifier/desc-probe3.mjs ./out/src`, run at the root of a
detached base worktree (`out/verify-base`, `tsc -p .`, removed afterwards), then at `<worktree>`.

```
base
400 chunks, 400 code blocks: cold 400 grammar runs, one-word edit 0
400 chunks, 401 code blocks: cold 401 grammar runs, one-word edit 401
400 chunks, 600 code blocks: cold 600 grammar runs, one-word edit 600
head
400 chunks, 400 code blocks: cold 400 grammar runs, one-word edit 0
400 chunks, 401 code blocks: cold 401 grammar runs, one-word edit 0
400 chunks, 600 code blocks: cold 600 grammar runs, one-word edit 0
```

The timing: carried from ae90f3a: `work/coder/c9-before.txt`, unchanged.

Correction to the first pass's probes: the documents of `desc-probe.mjs` and `desc-probe2.mjs` had sections under 60
lines, which the renderer merges, so they were not 400 or 300 chunks (`desc-probe.mjs`: 50 at 400 blocks). Their
"chunk N" is "section N". The output above replaces the first for D1; the second still shows what D3 says.

## D2. Autonomous decisions (when the highlighter loads): holds, judged at ae90f3a

Posted: "When the highlighter loads does not change: a document with no code, inline or in a block, does not load it."
`git diff 5d285785..ae90f3a -- src/core/render/mystRenderer.ts`: the new code loads it on the same `<code` test as
`highlightCodeBlocks`, and otherwise only reads an already loaded one (`loadedHighlighter()`).
Head, `desc-probe.mjs <worktree>/out/src`:

```
no code at all: highlighter loaded false
inline code, no code block: highlighter loaded true
```

Base output, the same: carried from ae90f3a: first pass, base 5d28578 unchanged.

## D3. Impacts (re-highlighting): holds, judged at ae90f3a

Posted: "Past 400 code blocks, the first edit in another chunk can highlight that chunk's blocks again."
Carried from ae90f3a: first pass, `desc-probe2.mjs` at head, same code: one first edit 0 runs, another 10.

## Other changed sentences, judged at ae90f3a

- Impacts "renders the last committed text (HEAD)" and Known gaps "for example the first render after the idle
  stop": posted as the first pass proposed (diff above); same facts as it checked.
- Everything else in the body: carried from ae90f3a: unchanged text, unchanged head.
