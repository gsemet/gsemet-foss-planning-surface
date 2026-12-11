# Verification of CR-595 "Embeddable Studio 2/4: a standalone, self-contained editor page"

Head: f959e14c8738a08fa6a7630bacd03a708fbb9826
Base: f74dea28aaec6a4f85013a4ff6b57237d1cb8562
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/685 (draft, base main, one commit, 64 files)
Verdict: VERIFIED

I ran everything in my own detached worktree `markdown-okf-schema-studio.worktrees/verify-595` (own `npm ci`, own
`.venv`), at the head, and at the base where a comparison needed it. Chromium was required
(`STUDIO_REQUIRE_CHROMIUM=1`). Host matrix of the evidence plan: VS Code page (unchanged, compared byte for byte) and
a sandboxed `srcdoc` frame in Chromium, the parent served over http. Probes I wrote are in `verifier/` (`shoot.cjs`,
`html-dump.cjs`, `negative.cjs`); they are not part of the repository.

## Claims, each at f959e14c unless said

1. Build. `npm run compile` (tsc) and `npm run bundle` succeed. `out/embed/page/` holds the nine assets (runtime,
   styles, katex, mermaid, plantuml, vega, excalidraw, drawio, render-worker) as `.js` with a `.packages.json` each,
   `index.js` (a lazy `import()` for all nine) and the licence folders of drawio, excalidraw, katex, plantuml. Packages
   listed: KaTeX 0.19.1 MIT, `@plantuml/core` 1.2026.10 MIT, draw.io v32.7.10 Apache-2.0, d3 for Vega. Pass.
2. Unit glob (`out/test/{build,core,host,host-memory,host-vscode,node-services,page,session,site}/**/*.test.js`):
   6459 tests, 6454 pass, 4 skipped (POSIX process groups and one requirements-report test, unrelated), 1 fail. The
   one failure, `visualScope.test.ts`, was caused by my own junction of `node_modules` to the Driver's worktree; after
   `npm ci` it passes 5 of 5. The PR's "6455 pass, 0 fail" is consistent. Pass.
3. Chromium tests, `node scripts/node-test.mjs breakout` on `standaloneFrameInChromium`, `standaloneEnginesInChromium`,
   `standaloneThemeInChromium`: 13 of 13 pass. They cover the runtime boot and ready envelope, the parent-only message
   filter (a sibling frame's message is ignored), `setState` round trip, the status page, no request leaving the frame,
   Mermaid, KaTeX with `data:` fonts, Vega, PlantUML, Excalidraw and draw.io drawn in light and dark, no engine element
   for a plain document, the missing-asset states, the theme switch with no reload and Cream on top. The asset sizes
   printed match the PR table exactly. Pass.
4. Negative controls of the harness (`negative.cjs`, 5 of 5 as expected): a clean page reports no unexpected problem;
   a nonce-less inline script, a `fetch` to the network, an `eval` and an external image are each reported
   (`script-src`, `connect-src 'none'`, `script-src eval`, `img-src data:`). The frame tests can fail. Pass.
5. VS Code page HTML, base against head, nonces normalized (`html-dump.cjs`): with and without bundles, with and
   without context, plus the pending, missing-source and failure status pages (7 pages, 541094 bytes each side):
   `cmp` reports identical, and no `x-studio-asset` placeholder appears in them. Pass.
6. VSIX file list, `vsce ls --no-dependencies`, sorted, base against head: both 261 entries, `diff` empty, none under
   `out/embed`, although `out/embed/page` holds 23 files after the bundle. Pass.
7. Screenshots (`verifier/evidence/`, 14 images plus `before-after.md`): light, dark, cream, the light-then-dark switch
   with no reload, and each of the five engines in light and dark. All looked at: Light Modern and Dark Modern palettes,
   Cream on top, figures drawn, no user name or home path (frame element only). Pass.
8. The new tests fail on the previous code: the head's `test/` against the base's `src/` gives 27 `tsc` errors (missing
   `standalonePage`, `framePage`, `frameTransport`, `STANDALONE_THEMES`, `inlineBundles`, ...), see
   `verifier/base-with-head-tests.txt`. Pass.
9. Requirements: `just requirements-lint` exits 0 (only the W2 broken cross-link warnings of PALETTE and REVIEW SwRS
   that were there before). The six SwRS (TRUST-096, TRUST-097, DIAG-144, MYST-103, THEME-057, THEME-058) are
   `proposed` under existing StRS, indexes updated, a dated entry in `requirements/tiers/log.md`, markers in code and
   tests (`@tests_req ...TRUST-096#S6` on the `.vscodeignore` contract). Pass.
10. Docs: `CONTRIBUTING.md` "The theme of a page" matches the code read (tokens, standalone sets, body class,
    specificity 0,1,1 against 0,1,2, shell key). Pass.
11. CI at the head: static, static-windows, security, visual-scope, visual 1 to 4, viewer-graph, report, checks pass.
    The heavy dispatch run 48856993818 completed successfully at the same head (integration 1 to 3, acceptance
    trust-security, perf, stress 1 and 2, gallery). Python `test_workflows.py` is covered by the `static` job (pytest is
    not installed in my environment). `just preflight` is the Driver's, not waited on.
12. PR body against the diff and `pull-request.guidelines.md`: the Mermaid diagram is valid; the "Changes" list
    matches the 64 files; sizes match; Impacts holds the line "No visual change in VS Code and no user-facing change"
    with its reason, which claims 5 and 6 confirm; the standalone page has no host yet, so no before picture exists
    (see `evidence/before-after.md`); "Autonomous decisions" and "Known gaps" are present; Internal references holds
    only the part number and the overlap note. Pass.

## Commands behind the claims (judged SHA in brackets)

| Claim | Judged SHA | Command, in verify-595 | Output |
| --- | --- | --- | --- |
| 1 | f959e14c | `npm run compile`; `npm run bundle`; `ls out/embed/page` | exit 0; 23 files (9 assets, 9 package lists, index.js, 4 more) |
| 2 | f959e14c | `STUDIO_REQUIRE_CHROMIUM=1 node --test out/test/{build,core,host,host-memory,host-vscode,node-services,page,session,site}/**/*.test.js` | 6459 tests, 6454 pass, 1 fail (junction artifact, 5 of 5 after `npm ci`), 4 skipped |
| 3 | f959e14c | `node scripts/node-test.mjs breakout` on the three standalone test files, `STUDIO_REQUIRE_CHROMIUM=1` | 13 pass, 0 fail |
| 4 | f959e14c | `WT=. node --import ./scripts/register-myst-patches.mjs --test verifier/negative.cjs` | 5 pass; each injected violation reported |
| 5 | f74dea28 and f959e14c | `html-dump.cjs` at each, then `cmp verifier/html-base.json verifier/html-head.json` | no output, exit 0: identical |
| 6 | f74dea28 and f959e14c | `node_modules/.bin/vsce ls --no-dependencies`, sorted, at each, `diff` | 261 lines each, diff empty |
| 7 | f959e14c | `shoot.cjs` (see `evidence/before-after.md`) | 14 images; `verifier/shoot-problems.json` lists console problems per shot |
| 8 | f74dea28 sources, f959e14c tests | `git checkout f959e14c -- test` on the base, `npx tsc -p . --noEmit` | 27 error lines, saved in `verifier/base-with-head-tests.txt` |
| 9 | f959e14c | `uv sync --frozen --only-group requirements`; `just requirements-lint` | exit 0, W2 warnings of other SwRS only |
| 11 | f959e14c | `gh pr view 685 --json statusCheckRollup`; `gh run view 48856993818 --json conclusion,headSha,jobs` | checks as listed; run success, headSha f959e14c |
| 12 | f959e14c | `gh pr view 685 --repo gsemet/markdown-okf-schema-studio --json title,body` read against `git diff f74dea28 f959e14c --stat` | as claim 12 |

Gate state: the CLI `handoff CR-595` and `log CR-595` show the Driver note "before first push at f959e14c: just check:
pass", the round-2 approval at 77370537 (committed as 0cbe6dd8, then rebased to the pushed head), no long gate in
`chantier.yaml`, and a Review box left unticked. `just preflight` is the Driver's and was not waited on.

## Deviation from the specification, judged not a failure

Evidence 1 and 2 say "no CSP violation". The tests allow `style-src` violations for Mermaid and PlantUML only
(`KNOWN.style` in the harness; my screenshot run saw `style-src-attr` and `style-src-elem` for those two, and the
`unload` permissions-policy message everywhere). This is disclosed under "Autonomous decisions" and "Known gaps" in the
PR. For Mermaid it is the existing allowance of `test/page/chartCsp.test.ts` (`assertOnlyMeasureStyleReports`) under
VS Code's policy; for PlantUML it follows from VS Code's policy having the same nonce-only `style-src`, which I did not
run (analysis only). Every other engine and the status page report nothing, and the harness catches a real script,
connection, eval or image violation (claim 4). The figures draw (claim 7).

## Wording

- Wording: the Test plan leaves "New or changed tests (they fail on the previous code)" and "Requirements: six SwRS
  added..." unticked although claims 8 and 9 prove them; tick them. "Review" and "CI green" stay for their owners
  (CI is green at this head, claim 11).
- Wording: "Local gates ... earlier at the same tree: ... full unit glob (6455 pass, 0 fail)" is right; I count 6454
  pass and 4 skipped in the 6459 (see claim 2). No change needed.
- Wording: the spec's "No CSP violation in any of them" is stricter than what the tests assert; the PR already says
  so. Consider the same sentence in the spec's Evidence list if it is kept as a reference.

## Left behind

No process or port of mine is left (every Chromium and http host was closed by its test). The worktree `verify-595` is
removed (`git worktree list` no longer shows it).

VERIFIED
