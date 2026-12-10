# Flaky unit tests on Windows: wikilink search and missing source

Two unit tests each failed one 'just preflight' run on Windows at bc4ec7e (CR-566's branch, docs only); the third run passed (2026-12-08): 'one search per wikilink name runs at a time' (test/session/toolbarReq.requirements.test.ts) and 'a missing source that comes back renders again by itself'. Cause unknown.