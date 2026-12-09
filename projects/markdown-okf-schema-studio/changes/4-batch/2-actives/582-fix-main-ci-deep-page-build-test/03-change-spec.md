# Fix the main CI: the 20,000-deep page-build test times out

## Goal

Main is red since 2026-12-09 19:45 UTC. In the jobs `static` and `static-windows`, the check step
`security` fails on one test of `test/security/trustReq.pageBuild.requirements.test.ts`:
"a 20,000-deep svg fence and a 20,000-deep context tag block build a page with the depth marker and
no foreign script" (`@tests_req SwRS-MDOKFSTUDIO-DIAG-125#S4` and `SwRS-MDOKFSTUDIO-MYST-013#S8`).
It runs 126.2 s on Linux and hits its own `timeout: 120_000` on Windows. It blocks every pull
request's static job, CR-579 and CR-581 (ask A-20) included.

After this change:

- main's CI is green again at the pushed head;
- the test still proves what it proves today: a picture and a context-tag block nested far deeper
  than 256 levels build a page, the content deeper than 256 levels is cut with the marker
  "[Content cut: nesting is too deep for the preview.]", and every `<script>` of the page except
  `type="application/json"` carries the page's nonce;
- it runs in a few seconds on the CI machines, far from its timeout;
- the preview behaves exactly as today for every document: same rendered HTML, same diagnostics,
  same bounds (256 levels split into panels, 257 parses at most for one block, 256 levels of page
  nesting).

## Decisions (from `02-answers.md`)

- **No behaviour question (Chief of Staff, 2026-12-09):** the fix keeps every behaviour and every
  check; the 256-level bounds and the depth marker stay proved. No SwRS text changes.
- **fix-deep-test-Q1 (Chief of Staff):** destination: the running batch batch-13, at once.
- **Spec critic: no** (a test and a performance fix with no behaviour change).
- Order of preference, from `01-intent.md`: make the code linear where the cost is real; only
  otherwise shrink the test input to a depth that still proves the bound, and say why.

## What is already known (read at `3c7d21ca`, CI logs of main)

These facts frame the work; the coder confirms them by measurement (area 1), they are not the
diagnosis.

- The test input went from 4,000 to 20,000 context-tag levels in `86b55034` "fix(render): keep very
  deep context-tag blocks from overflowing the stack" (CR-577, PR #656); the same commit raised
  `test/core/render/contextTagDepth.test.ts` ("20,000 nested context tag pairs in one block render,
  with at most 257 parses", `timeout: 60_000`) from 4,000 to 20,000. The svg part was 20,000 from
  `de21fbdc` on.
- Main at `61ad844b` (CR-577 merged, CI run 48343209136) was green; the whole `security` check
  step took 99.7 s on Linux and 108.6 s on Windows, so this test alone was already close to its
  120 s timeout.
- Main at `f264ace5` (CR-580 merged, run 48389630179) is red: the test took 126,187 ms (Linux) and
  120,010 ms (Windows); the `security` step took 139.8 s. CR-580 (`4ff1faab`) changes no render,
  sanitizer or page-build code; it adds tests to other check steps (`lifeReq`, page runtime tests)
  that `just check` runs in parallel with `security` (`scripts/run-steps.sh`). The likely reading:
  CR-577 made the test slow, CR-580 only added the load that pushed it over. Run 48402213250 at
  `3c7d21ca` (CR-578 merged) is red too.
- `test/security/svgSanitizer.test.ts` "a picture of 20,000 nested groups returns a tree cut at 256
  levels" passes under a 10 s timeout, so the svg walk of `sanitizeSvg`
  (`src/core/security/svgSanitizer.ts`) alone is not the main cost.
- `splitGroupedContextTagHtml` in `src/core/render/mystContextTags.ts` re-parses, at each of up to
  `MAX_CONTEXT_TAG_SPLIT_DEPTH = 256` levels, the whole body between the outer tag lines with
  `mystParse` (plus `expandGithubAlertsWithLines`, `mapAlertSourceLines` and `offsetNodeLines` on
  it). For 20,000 levels, each body is about 40,000 lines, so the split costs about 256 parses of a
  block of 40,000 lines: work proportional to depth bound × block size.
- Past level 256, the remaining block (about 19,744 levels of raw `<ctx-x>` lines) goes into the
  rendered HTML as raw HTML and is parsed again by the page sanitizer (`rewriteSphinxHtml`,
  `walkChildren` in `src/core/security/html-sanitizer.ts`) and by the page build
  (`buildPreviewWebviewHtml` in `src/session/webview.ts`, which also parses the page for the policy
  in `injectContentSecurityPolicyInTree`). Whether parse5 and these walks are linear on that depth
  is not known.
- The SwRS name the depths: DIAG-125 S4 "an svg fence of 20,000 nested `g` elements"; MYST-013 S8's
  table "4,000 nested context tag pairs with no blank line between them".

## What changes

### 1. Measure where the time goes

On one machine, with the test run alone (`node --import ./scripts/register-myst-patches.mjs --test
out/test/security/trustReq.pageBuild.requirements.test.js --test-name-pattern "20,000-deep"` after
`just compile`, or the equivalent):

- the test's duration at `61ad844b`, at `f264ace5` and at the base of the branch, to say which
  merged change made it slow (expected: `86b55034`, CR-577) and whether CR-580 or CR-578 changed its
  own duration;
- the split of the time at the base between: the svg fence (`sanitizeSvg` and the picture render),
  the context-tag split (`repairGroupedContextTagHtml`), the rest of `renderPreviewDocument` on the
  leftover deep block (page sanitizer), and `buildPreviewWebviewHtml`. A temporary timer or a
  `--cpu-prof` profile is fine; nothing of it is committed.
- the duration of `contextTagDepth.test.ts`'s 20,000 test at the base, since it runs the same split
  twice.

The round report gives these figures in a table; the PR body repeats them.

### 2. Make the costly part linear (preferred)

For each part that area 1 shows to cost more than linear time in the input (for example the
context-tag split re-parsing the whole block at each of 256 levels, or a sanitizer or page-build
step quadratic in the nesting depth), change the code so its work grows linearly with the input,
with the same output:

- the bounds stay where they are: `MAX_CONTEXT_TAG_SPLIT_DEPTH` (256 split levels, at most 257
  parses counted by the `contextTagDepth.test.ts` counter), `MAX_SANITIZER_DEPTH` (256),
  `MAX_SOURCE_LENGTH` of the picture sanitizer;
- the result is the same for every input, not only the test's: same mdast after
  `repairGroupedContextTagHtml` (positions, alert lines and literalized tags included), same
  rendered HTML, same diagnostics. A change in `mystContextTags.ts` comes with a unit test that
  compares the new result with the result of today's algorithm (kept in the test as the reference)
  on: a shallow pair, nested pairs with blank lines between them, mismatched names, a GitHub alert
  inside, Markdown between the tags, CRLF line ends, and a block deeper than 256;
- the `@implements_req` markers stay on the code that produces the behaviour (MYST-013 and CORE-012
  on `splitGroupedContextTagHtml`, DIAG-125 and TRUST-036 where they are today); no SwRS text
  changes.

### 3. Shrink the test input only where the code cannot be made linear

If a part stays costly after area 2 (its cost is not superlinear, or making it linear needs a
behaviour change), shrink only the input of that part, to a depth that still proves the bound:

- the context-tag block: back to 4,000 levels, the input of MYST-013 S8's own table, well past the
  256-level split bound and the 256-level page cut; the test name says the new depth;
- the svg fence: DIAG-125 S4 names 20,000 levels, so it stays at 20,000 (it is not expected to be the
  cost, see "What is already known"); if area 1 shows it is the cost and it cannot be made linear,
  the coder stops and the Chief of Staff decides (question 2);
- the assertions do not change: the marker, the nonce of every script except the JSON data
  scripts. The round report and the PR body say why the shrunk depth still proves the bound.

### 4. The sibling unit test

`test/core/render/contextTagDepth.test.ts` "20,000 nested context tag pairs in one block render,
with at most 257 parses" runs the same split twice under a 60 s timeout. Its duration is measured
before and after (area 1 and Evidence 2). A linear fix of area 2 speeds it up with no test change;
see question 1 for the shrink path.

### 5. Changelog and requirements

- `CHANGELOG.md`: one line in the unreleased section, by the project's convention: when only tests
  change, a "Test-only:" line; when render code changes, a line saying a very deeply nested
  context-tag block (or picture) renders faster, with the measured figure. The CR and PR are named
  as in the other lines.
- `just requirements-update`; no SwRS text change, so no `requirements/tiers/log.md` entry unless a
  requirement file changes (then a dated entry for this CR).

## Out of scope

- Any change of a bound (256 split levels, 257 parses, 256 page levels, the picture source length),
  of the marker text, of a diagnostic or of the rendered HTML.
- Raising a test's timeout, skipping the test, or moving it out of the `security` step or out of
  `just check`.
- Changing CI jobs, their parallelism or `scripts/run-steps.sh`.
- Other slow tests not on this path.

## Evidence

1. The table of area 1: the test's duration at `61ad844b`, `f264ace5` and the base, then at the
   branch head, on the same machine, and the split of the time at the base; the cause named (which
   commit, which function).
2. The duration of the `contextTagDepth.test.ts` 20,000 test at the base and at the head, on the
   same machine.
3. At the head, the test passes in a few seconds locally (under 10 s on a developer machine) with
   the same assertions; if area 3 was used, its diff shows only the depth and the test name changed.
4. If area 2 was used: the equivalence unit test of area 2 passes at the head and fails if the new
   code is broken (for example by dropping a level or a position offset; shown once in the round
   report).
5. `just check` passes locally; on the PR, the jobs `static`, `static-windows` and `security` are
   green, with the test's duration read from the `security` step log (expected: a few seconds, the
   whole `security` step far below 99.7 s on Linux).
6. The heavy jobs green on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`), and
   after the merge, the whole CI of main green at the merged head.
7. `just preflight` passes (on Windows: its static and security stages).

## Decided by the Chief of Staff (2026-12-09)

- If the split cannot be made linear and the page-build test drops to 4,000 levels, `contextTagDepth.test.ts` drops to 4,000 too (same MYST-013 S8 reason).
- The svg fence stays at 20,000 levels (DIAG-125 S4). If it turns out to be the cost and cannot be made linear, stop and report: changing S4 is the owner's.
- The test timeout stays 120 s.

## Owner's instruction (2026-12-09): optimise

The owner: the code has to be optimised here. This overrides the shrink fallback above (item 3 and the
`contextTagDepth.test.ts` rule): make the costly part linear (first suspect: the context-tag split, which
parses the whole block again at each of its 256 levels; then the later parses of the leftover deep HTML),
with the same output and the same bounds, and keep the 20,000-level inputs. If a linear version cannot be
had, stop and report with the timings; do not shrink the test input.
