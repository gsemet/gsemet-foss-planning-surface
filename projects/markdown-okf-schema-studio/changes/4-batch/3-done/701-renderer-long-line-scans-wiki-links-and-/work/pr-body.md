## Summary

One very long line of `[^` or of `[`, or a very long citation key followed by a line break, still held the preview for seconds in two places: the search for `[[wiki links]]` and the citation rule of the `markdown-it-myst` package. Both now do an amount of reading that grows in proportion to the length of the text. Pages are unchanged.

## Deliverables

Times on one Windows 11 machine, Node 24.22.2, medians of three runs: whole render of a 260-line document that holds the line, before (the base of this change) and after.

| Line | 50 KB | 100 KB |
| --- | --- | --- |
| `[^` repeated | 1.4 s → 164 ms | 5.0 s → 227 ms |
| `[` repeated | 2.9 s → 168 ms | 10.8 s → 216 ms |
| `[@`, a long key, a line break, ` b]` | 5.6 s → 121 ms | 24.5 s → 124 ms |

The scans alone:

| Scan | Line | 50 KB | 100 KB |
| --- | --- | --- | --- |
| Wiki link search | `[` | 1.4 s → 0.1 ms | 5.6 s → 0.1 ms |
| Parse with the citation rule | `[^` | 1.4 s → 89 ms | 5.0 s → 175 ms |
| Parse with the citation rule | `[` | 1.4 s → 99 ms | 4.9 s → 193 ms |
| Parse with the citation rule | key | 5.5 s → 5.2 ms | 22.2 s → 6.9 ms |

The wiki link search and the two paths that load the patched package:

```mermaid
flowchart LR
  R["renderMyst"] --> W["expandWikiLinks<br/>tests ]] in code"]
  R --> P["parser with the citations rule"]
  S["myst-patches.mjs<br/>new patch of citations.js"] --> B["esbuild plugin: the bundle"]
  S --> H["Node load hook: the tests"]
  B --> P
  H --> P
```

## Changes

- `expandWikiLinks`: the closing `]]` is tested after each match instead of inside the expression, so each `[[` no longer reads the rest of the line again.
- A fifth source patch in `scripts/myst-patches.mjs`, on `dist/citations.js` of `markdown-it-myst` 1.1.0: the rule looks at the character first, reads each word once, and refuses a citation part that holds a line break before running the citation expression. It applies only to the reviewed version and content. No package or lock file changes, nothing is written to `node_modules`.
- Tests: one cost test per scan, which counts what is read and uses no clock; seeded comparisons of the results with the previous wiki link code and with the unpatched package; the patch tests.
- Requirements, changelog and "Dependency overrides" in `CONTRIBUTING.md`.

## Impacts

No visual change: the same documents give the same HTML. Every tracked Markdown file of the repository was rendered before and after and the results compared byte for byte.

## Blast radius

Grade: 2. The citation rule runs on every document, so a fault in the patch would show as missing or wrong citations. A plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): the four cost checks are red on the previous code (characters read per character double with the line) and green at 5203c73; seeded comparisons on 40,000 wiki link texts (4,356 with a link) and 40,000 citation texts (16,047 with a citation)
- [x] Requirements: two SwRS scenarios added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`; the older line about long lines no longer says these still take seconds
- [x] Local gates: `just check` passed at 5203c73
- [x] Review: approved, committed as 5203c73
- [x] CI green at 5203c73 (jobs that only run on `main` were skipped)

## Known gaps

- A long line of brackets still takes time that grows with its length, mostly in the Markdown parser: parsing 200 KB of `[^` or `[` takes about half a second (519 and 559 ms, best of three) and 400 KB about 1.1 s, with the citation rule.
- Two smaller scans of the dollar amount step are not changed: the search for the closing fence on a line of code spans in a text with a `$` (0.4 s at 50 KB, 1.1 s at 100 KB, measured before this change) and the search for `>` on `<a ` repeated in a text with a `$` (18 ms at 50 KB, 0.2 s at 100 KB).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
