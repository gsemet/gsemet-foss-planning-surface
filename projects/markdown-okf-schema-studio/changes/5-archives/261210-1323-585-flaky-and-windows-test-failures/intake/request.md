# Flaky and Windows test failures

Find and fix the root cause of six test failures seen once or only on Windows (list below).

Owner decisions (grill of 2026-12-10):
- tests-Q1: one change and one pull request for the six, with a diagnosis per failure.
- tests-Q2: when a failure cannot be reproduced, record what was tried and change nothing for it: no longer timeout and no automatic retry added blind.

Done when each failure below has either a proven cause and its fix, or a written record of the attempts to reproduce it; `just preflight` passes.

## From flaky-integration-1-open-at-line-active-

### Flaky integration (1) open-at-line: active Studio tab not ready

Push run 47771371770 on main at 0577cef failed once in job integration (1), step open-at-line: 'Timed out waiting for the active Studio tab to be ready' (32 s). Attempt 2 of the failed jobs, same commit, passed (2026-12-08). Seen once; cause unknown. Run: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/47771371770

## From flaky-site-browser-tests-video-gallery-a

### Flaky site browser tests: video gallery and requirements-home load

Reported by CR-569's Driver, outside its change (2026-12-08): the video gallery browser test 'the picture moves' failed once locally (24/25, then 25/25); the site layout requirements-home page load hit 30 s once on a machine at full CPU. Cause unknown.

## From flaky-unit-tests-integrationrunend

### Flaky unit tests: integrationRunEnd

Two tests of CR-550 in test/build/integrationRunEnd.test.ts failed once in 'just check' then passed, reported by CR-564's Driver (2026-12-08). Cause unknown.

## From flaky-unit-tests-on-windows-wikilink-sea

### Flaky unit tests on Windows: wikilink search and missing source

Two unit tests each failed one 'just preflight' run on Windows at bc4ec7e (CR-566's branch, docs only); the third run passed (2026-12-08): 'one search per wikilink name runs at a time' (test/session/toolbarReq.requirements.test.ts) and 'a missing source that comes back renders again by itself'. Cause unknown.

## From local-windows-test-failures-seen-by-cr-5

### Local Windows test failures seen by CR-567

Seen locally on Windows only, outside CR-567's change (details in CR-567 work/coder/r1.md): preview-editing 'outside-root document-relative link' wait timed out 4 of 4; real-input and stepLinkTooltips each failed once. CR-568 already names the outside-root link checks and the real-input first-block timeout: check against it before any new work.

## From windows-just-check-under-load-and-review

### Windows: just check under load and review-comments EBUSY

Left by CR-568 (2026-12-08): 'just check' fails with 64 added busy processes on 16 CPUs, and one of two concurrent 'just check' runs failed on a speed budget. On Windows the review-comments integration step failed with EBUSY at fs.writeFileSync just after document.save() in 2 of 4 runs (reviewComments.test.ts); not run on the base. Details: CR-568 work/verify.md.
