## Summary

The `viewer-graph` CI job failed at random: one of its browser tests loads the rendered `README.md` and waits until the network is quiet, so a slow badge on `github.com` or `img.shields.io` made it time out after 30 seconds, whatever the change under review. That test now lets its pages reach only its own local server, so its result depends only on the code.

## Deliverables

The site layout test (`test/site/siteLayout.browser.test.ts`) aborts every request to another origin before it opens a page:

```ts
await page.route("**/*", (intercepted) =>
  new URL(intercepted.request().url()).origin === origin ? intercepted.continue() : intercepted.abort());
await page.goto(`${origin}/${route}`, { waitUntil: "networkidle" });
```

| README picture table test (local run, Windows, one run each) | Before (`afff576`) | After (the change on top of `afff576`) |
| --- | --- | --- |
| Badge hosts never answer | fails at 30.1 s, `page.goto: Timeout 30000ms exceeded` | passes in 0.80 s |
| Network as it is | passes in 15.9 s | passes in 0.84 s |

## Changes

- `test/site/siteLayout.browser.test.ts`: the route above, for every page the file opens, and one sentence in the header comment. The timeout, the wait condition and every assertion are unchanged, and no retry is added.

## Impacts

No visual change: only a test changes. `README.md`, its badges and the published site stay as they are.

For the local runs, `github.com` and `img.shields.io` were made unreachable by resolving them in Chromium to a local socket that accepts connections and never answers (nothing of this is committed). Before the change that socket received 3 connections; after it, none, and all 7 tests of the file pass. The requests aborted are the three badges of `README.md`, which the test still renders. The other browser test that waits for a quiet network, `videoGallery.browser.test.ts`, is unchanged: every request its pages made in a logged run was on `127.0.0.1`.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The test is fixed, not the page: requests leaving its local server are aborted, and `README.md` keeps its badges.
- No raised timeout, no retry and no weakened assertion: any of these would hide a wait instead of removing it.
- The video gallery browser test gets the same rule only if its page loads outside resources; it loads none, so it is unchanged.
- No committed assertion on the aborted requests: the test checks the page layout, not what the README loads.

## Known gaps

- No committed assertion checks which requests are aborted; the proof is the local run above.

## Test plan

- [x] New or changed tests (they fail on the previous code): the changed test passes with the badge hosts unreachable, where the previous one timed out
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` and `just preflight` (static and security stages on Windows) passed at `5d5689d` (carried from `377d7db`); `just ci-viewer-graph` passed on the same change before it was committed (25 tests, 25 pass).
- [x] Review: approved; the commit was then rebased onto `main` unchanged, at `5d5689d` (carried from `377d7db`)
- [x] CI green at `5d5689d`: `checks`, `static`, `static-windows`, `security`, `viewer-graph` and `visual-scope` passed; the other jobs are skipped on this pull request. Before the rebase onto `main`, a run of the same change that also ran the jobs opening real VS Code windows passed: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/48012325533
