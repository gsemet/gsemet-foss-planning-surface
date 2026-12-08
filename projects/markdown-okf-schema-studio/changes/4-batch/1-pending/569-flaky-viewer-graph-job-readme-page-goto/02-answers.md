# Answers

Short name: `viewer-graph`

Owner, 2026-12-08: "ajoute viewer-graph" (sent by quoting the Chief of Staff's offer: add the fix of
this flaky test to the running batch).

Destination: running batch batch-12.

Chief of Staff:
1. Fix the test, not the page: no request to an origin other than the test's local server leaves the
   browser in the site layout test. README badges stay as they are.
2. No raised timeout, no added retry, no weakened assertion.
3. `test/site/videoGallery.browser.test.ts` (about line 111) also waits for `networkidle`: apply the
   same rule there only if its page loads outside resources; say what was found.
4. Test-only change.
5. Writer question (check in the committed test that requests were aborted): no, leave the specification as it is; the local evidence runs prove the route.
