# CR-729: before and after

After: `b00798bbcc1d360d19fa00fcc4bf08da188d85ff`. Before: `c83b8613fa95ea9d98b5671aff1dfc8179dbcc00` (origin/main), on a
detached worktree `out/verifier-base`. C6 and C8 also run `1b846272`, extracted with `git archive` into
`out/verifier-1b8`. The files the claims touch are identical at `1b846272` and `c83b8613`. Windows, Node 24.22.2,
one busy machine, no VS Code window.

How to reproduce: in the worktree at the after SHA, `npx tsc -p .` and `npx tsc -p out/verifier-base`
(`-p out/verifier-1b8 --noEmitOnError false` for `1b846272`), then
`node --import ./scripts/register-myst-patches.mjs ../<script> <args>`. Each script of the folder above states its
arguments on its first lines.

No image was captured: each pair is text.

| Pair | Script (folder above) | Output (this folder) | Shows |
| --- | --- | --- | --- |
| Dollar amounts | `c1-dollars.cjs` | `c1-dollars.txt` | time per input size, base against head, equal output |
| Auto mode, first measure | `c2-width.cjs`, `c2b-width.cjs`, `c2c-width.cjs` | same names, `.txt` | 2000 tables in Chromium, three table shapes |
| Auto mode, serialisations | `c3-serialise.cjs` | `c3-serialise.txt` | reads per element: 2 before, 1 after |
| Author name | `c4-name.cjs` | `c4-name.txt` | Git config calls per render and per event |
| Render worker | `c5-worker.cjs`, `c5-figure.cjs`, `c5-memory.cjs` | same names, `.txt` | thread kept, edit time after the delay, memory |
| Footnotes | `c6-notes.cjs`, `c6b-small.cjs` | same names, `.txt` | render time and HTML hashes |
| Deep nesting | `c7-deep.cjs`, `c7b-marker.cjs`, `c7c-knowngap.cjs` | same names, `.txt` | error before, cut page after; the named gap is as slow before |
| Unchanged HTML | `c8-same.cjs`, `c8-compare.cjs` | `c8-compare.txt` | 1832 documents, head against base and `1b846272` |
| Bundled patch | `c9-bundle.cjs` | `c9-bundle.txt` | after only: the built bundles and the refusals |
