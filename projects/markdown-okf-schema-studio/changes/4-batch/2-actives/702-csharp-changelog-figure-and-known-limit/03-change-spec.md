# State the true time of slow C# lines, and the limit that remains

## Goal

A user who reads the changelog learns what is true: the hostile C# lines now colour in milliseconds, and one kind of line can still take several seconds, as before.

Today, on `main` (`98d52a9f`), the changelog says that the slowest C# line of 3,000 characters "takes under a second and a half". The verification of CR-684 disproved it: with a very long name in a non-Latin script, such a line takes 4.1 to 7.2 s. The published grammar of Shiki takes the same time, so it is not a regression.

Text only: the behaviour of the extension does not change.

## Where the decisions come from

This CR has no `02-answers.md`. Its decisions are in `intake/request.md` and in "Round 5" of the answers of CR-684, both by the Chief of Staff.

| Decision | Source |
| --- | --- |
| Apply the diff of local commit `e07a25de` on `main`: four files, text only | request |
| Very long names in a non-Latin script are an accepted limit, not a regression; no further speed work | CR-684, round 5 |
| The texts say only what was measured | CR-684, round 5 |

`e07a25de` was approved by the Inspector of CR-684 and never pushed. It sits on the local branch `chantier/batch-16/cr-684-colour-every-c-line-in-a-fraction-of-a-s`. Its parent is `f97fa210`, the head that was merged as `98d52a9f`; the four files are the same in both. The diff applies to `98d52a9f` without a conflict (`git apply --check`).

## What changes

The texts below are those of `e07a25de`. They are given in full so that the change can be made without that commit.

### 1. `CHANGELOG.md`

The CR-684 line under `## Unreleased` is replaced in place. No line is added.

```text
- fix: some lines of C# no longer hold up the preview: a line such as `f(var .var .var …` of 140 characters, or `((((a<(a)>v)x){} ((a<(a)>v)x){} …` of 240, took a minute or more to colour, as did a short binary literal such as `0b1_1_1_…z`, and now takes milliseconds, as do lines with several long runs of spaces, which took over 15 seconds; a line of 3,000 characters, the longest that is coloured, with a very long name in a non-Latin script can still take several seconds, as before (4.1 to 7.2 s measured on a loaded machine); the colours are unchanged (CR-684 csharp-line)
```

The reference stays `(CR-684 csharp-line)`: the line still describes that fix.

### 2. `requirements/tiers/log.md`

In the entry "A hostile C# line no longer holds up the preview" of 2026-12-25, the bullet on SwRS-MDOKFSTUDIO-GFM-007 is replaced in place:

```text
- SwRS-MDOKFSTUDIO-GFM-007 (proposed): S13 states that such lines are coloured in seconds at most, with the colours of the C# grammar of Shiki; the known issue on C# is narrowed to very long names in a non-Latin script (4.1 to 7.2 s for one 3,000-character line, as with the published grammar), which S13 does not cover; statement unchanged.
```

### 3. `requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-007.md`

One bullet is added at the end of "Verification notes", after "Criteria", where the earlier C# known issue stood. The statement and the scenarios, S13 included, do not change.

```text
- Known issue: a very long name in a non-Latin script can still make a C# line take several seconds: `struct S { catch (` then `ж` repeated, 3,000 characters in all, takes 4.1 to 7.2 s on a loaded machine, as with the published grammar of Shiki. S13 does not cover this shape.
```

### 4. `src/core/render/highlight.ts`

Only the end of the comment of `MAX_COLOURED_LINE_LENGTH` changes:

```text
 * takes about 30 s. At the lengths below, the slowest shapes found take about 3 s on a loaded
 * machine, except C# with a very long name in a non-Latin script: 4.1 to 7.2 s, as with the
 * published grammar.
 */
```

### 5. Commit and pull request

- The type is `docs`, with no scope. The subject of `e07a25de` can be kept: `docs: name the C# lines that can still take seconds to colour`. The `Assisted-by:` trailer names the model that makes this commit; it is not copied from `e07a25de`.
- In the pull request, the Changelog item says that the existing CR-684 line is corrected and that no line is added.
- The pull request says that the release step needs care: `just changelog-refs` finds a line's commit with `git blame`, so it will give this line the commit and pull request of this correction. Whoever prepares the release checks it by hand, as step 5 of `.agents/guidelines/release-process.guidelines.md` asks, and refers to `98d52a9f` and PR #819, which made the fix.

## Out of scope

- Making these lines faster, or changing the coloured length of C#.
- Any change of code, of a test, of S13 or of the statement of GFM-007.
- The merged pull request #819: its title, its description and its commit message.
- The slow lines of other languages.
- New measurements. The figures are those of the CR-684 verification, on Windows 11 on a loaded machine.

## Evidence

- **C1**: `git diff origin/main...HEAD` changes only the four files above. Its added and removed lines are those of `git show e07a25de`, or, if that commit is gone, the texts of this specification.
- **C2**: in `src/core/render/highlight.ts`, the diff touches only lines of the comment.
- **C3**: at the head under test, a search for "second and a half" and for "the known issue on C# is removed" in `CHANGELOG.md`, `requirements/` and `src/` finds nothing.
- **C4**: the CR-684 line, the log bullet, the known issue and the comment all name the same limit (a very long name in a non-Latin script) and the same figure (4.1 to 7.2 s). This figure is the one that `work/verify.md` of CR-684 records for `struct S { catch (` then `ж` repeated: 5.6 to 7.2 s, then 4.1 to 4.8 s through `renderMyst`.
- **C5**: `just requirements-update` leaves nothing more to commit, and `just requirements-lint` passes.
- **C6**: `just check` passes on the rebased head, before the push. The log kept for `e07a25de` (`work/gates/just-check-e07a25de.log` of CR-684) does not count: it stops before the unit tests, the release tests and `requirements-lint` report a result.
- **C7**: the CI of the pull request is green at the same commit. The visual jobs run too, although only a comment changes, because `src/core/` is in `scripts/visual-scope-paths.txt`.

No new test: no behaviour changes, and the constitution asks for a failing test only for a behaviour change.

## Questions for the Chief of Staff

None.
