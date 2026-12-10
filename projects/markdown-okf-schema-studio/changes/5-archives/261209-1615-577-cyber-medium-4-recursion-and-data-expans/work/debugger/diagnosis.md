# Diagnosis, CR-577 red `security` check (worktree at a08da944)

Cause: `containsRawTable` (src/core/render/mystNode.ts:129, `node.tagName === "table" || childNodes.some(containsRawTable)`)
recurses once per nesting level (2 frames per level: itself + Array.some) over the parse5 fragment of a raw
HTML block. Called by `normalizeRawHtmlTable` (src/core/render/mystTables.ts:112) on every `html` node, and
by src/core/directives/tables.ts:61.

Why the CR's bound does not cover it: MAX_CONTEXT_TAG_SPLIT_DEPTH=256 stops the re-parse split, but the html
node left at depth 256 still holds the remaining ~3,744 nested `<ctx-x>` lines as one raw string. parseFragment
builds a 3,744-deep tree (parse5 is not bounded), and containsRawTable walks it recursively. The sanitizer's
256 cut happens later, on the output; this walk is before it. The svg fence is NOT involved.

Proof (probes in this folder; run from the worktree):
- real stack of the RangeError (hook on `error instanceof Error` in the pipeline's catch, probe-hook.cjs):
  `node --stack-size=600 --require <W>/probe-hook.cjs --import ./scripts/register-myst-patches.mjs <W>/probe-stack.cjs ctx`
  -> the only frames are `containsRawTable mystNode.js:94` / `Array.some`, repeated.
- depth sweep, ctx only, default stack (984 KB): 4000 ok, 6000 FAIL. Stack sweep at depth 4000: 984/900 ok,
  800/700 FAIL. So 4000 sits ~10-15% above the limit: any difference in frame size (interpreter vs optimized
  frames, a warmed-up or colder JIT, other tests run first in the same process) flips it. That is the
  "passes alone, fails in the full run" flake; it is not random, it is depth-linear and marginal.
- svg only, 20,000 deep, `--stack-size=200`: OK (svgSanitizer iterative; no recursion on that path).
- control: preload probe-patch.cjs (containsRawTable made iterative, in memory only) -> ctx 4000 OK at
  stack 300; ctx 20000 OK at 984; both fences (20000 + 4000) OK at stack 200. No other recursion shows up
  in this input once it is iterative (checked to depth 20,000 at default stack).

Spec design verdict: the 256 split bound and iterative svgSanitizer are fine for what they cover, but the
design leaves one depth-scaling recursion: any pass that walks the parse5 tree of the unsplit remainder.
Depth is unbounded by the split (the input can be 100k lines; probe at 100000 got very slow, unfinished).

Place to fix: make `containsRawTable` iterative (explicit stack), the minimal change. Also review the other
recursive parse5 walkers reached only when a table is present (mystTables.ts rawHtmlChildren, mystRawHtml.ts,
mystBlockTransforms.ts) since a `<table>` placed at the bottom of a deep block would reach them; not probed.
Alternative/extra: skip `parseFragment` for html nodes whose value has no `<table` substring (cheap guard),
which also avoids building the deep tree. Add a test with depth well above 4000 (e.g. 20,000 ctx lines) so
the margin does not depend on stack size.
