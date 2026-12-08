# viewer-graph must not depend on outside hosts

The `viewer-graph` CI job fails at random: `test/site/siteLayout.browser.test.ts` (about line 113)
opens each page with `waitUntil: "networkidle"`, and `index.html`, built from `README.md`, loads
three live badges from outside hosts. A slow badge fails the README picture table test with
`page.goto: Timeout 30000ms exceeded`, on any head (`intake/request.md`).

Proof and proposed place of the fix:
`../../4-batch/2-actives/564-integration-checkbox-toggle-render-timeo/work/debugger/diagnosis.md`
(CR-564 of batch-12, blocked by this failure).
