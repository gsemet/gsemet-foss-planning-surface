# Verify CR-645 (pass 1)
Result: VERIFIED
Head: 77a1f1ea0d14bc0e7ecadc218ce6d40e2a46de63
Failed: none
UNVERIFIED: the Copilot App check (the owner's); `just requirements-lint` and `just check` unit step (env/base failures, CI static green)
open: none

## 1 Failing-first, webStudio test (judged 77a1f1e)
Detached base origin/main 531ed6e + the head's two test files; `node scripts/node-test.mjs unit out/test/host-web/webPanel.test.js out/test/host-web/webStudio.test.js` after `npm run compile`.
Base: tests 42, pass 39, fail 3; the CR-645 webStudio test fails with "the create is accepted ..." actual `[false, 'The document changed meanwhile. Try again.']` (evidence/base.log line 118-135).
Head: tests 42, pass 42, fail 0 (evidence/head.log).

## 2 Unit tests webPanel (judged 77a1f1e)
Both CR-645 webPanel tests (mapping, suffix, retry address, data/unknown/no-src unchanged, payload not mutated) fail on base, pass at head (same logs).

## 3 Existing tests (judged 77a1f1e)
The 39 other tests of webPanel and webStudio pass at head (42/42).

## 4 Requirements and changelog (judged 77a1f1e)
SwRS-MDOKFSTUDIO-EMBED-026 file and index entry exist; `@implements_req` in src/host-web/webPanel.ts:169; `@tests_req ...#S1/#S2/#S3` in both test files (grep). CHANGELOG line ends "PR #750". PR 750 head is 77a1f1ea (draft), CI green per the facts.
