
## 7. Description pass on the posted body of PR #602: PASS

SHA 51fb773e. A short pass on the description only: no take, render, preflight, gate or test was
run. Claims 0 to 6 above stand as judged at the same SHA.

- `gh pr view 602 --json ...`: open, draft, head 51fb773e768500c4828cf69926c98c528698f65d, base main,
  MERGEABLE, CLEAN. `git ls-remote`: main a24b009b, `refs/pull/602/head` 51fb773e,
  `refs/pull/598/head` fea10a48. The body judged is `<V>/evidence/pr-body-posted.md`
  (sha256 6e896ff5).
- Renders: `gh api repos/.../pulls/602` with the full media type, `body_html`
  (`<V>/evidence/pr-body-rendered.html`): every section, both tables, both code blocks, the six
  checked boxes, the inline GIF and the #598 links are there.
- Links: `curl -sL` of the GIF, MP4 and WebM at the head: HTTP 200, 2605404, 898091 and 552927
  bytes, sha256 42db5a92, 80622b6a, d96bf7ee, equal to the committed files. `clip.md` at the head and
  /pull/598: HTTP 200. The GIF is the one opened for claim 2.
- No internal reference or personal data: `grep -niE` of the body for CR ids, chantier, batch, role
  names, planning, worktree, the user name, drive paths, AppData, STALE and UNVERIFIED: no match
  (exit 1).
- New, the #598 paragraph: TRUE. `gh pr view 598`: open, not merged, head fea10a4, the draw.io and
  Excalidraw clip. `gh pr diff 598 --name-only` against `git diff --name-only origin/main...HEAD`:
  the shared files are `storyboard.test.mjs`, `check.test.mjs` and `siteClips.test.ts`.
  `git merge-tree --write-tree HEAD fea10a482f46...`: tree c248294c, exit 0, no conflict.
- New, "A second, separate take of the committed clip folder at `51fb773` also passes every check
  line": TRUE by claim 3. `<V>/evidence/retake-check.json`: passed true, 20 of 20 lines ok,
  marketplace 1.14.1, VS Code 1.147.0, verifyPassed true.
- New, the Windows row's proof cell ("the take and `check.json`; a second take at `51fb773`"): it
  now names the SHA, and both proofs exist (claims 2 and 3). This replaces the first note above
  about the "Proof" column.
- Review box: `chantier log CR-542`: "r4 inspector approved at a24b009b, committed as 51fb773e
  (3 commits)", which matches "Review at `51fb773` (the reviewed changes, committed unchanged)".
- CI line: `gh pr checks 602`: static, static-windows, security, viewer-graph, visual-scope and
  checks pass; visual, visual-2, integration, acceptance and stress skipping.
- Matches the diff: head and base are unchanged since claim 6.
- Known gaps: complete. No `UNVERIFIED` claim, no `before-after.md`, no failed claim accepted. The
  seven bullets cover the limits found in claims 3, 5 and 6 and in the notes above.

Wording notes that do not change the verdict:

- "both add tests to ... `check.test.mjs`": #598 adds no new `test(` there; it renames an existing
  test and adds two assertions for its clip (`git diff origin/main fea10a4 -- .../check.test.mjs`).
- "The same scenario was filmed five times": these are the five takes the kept one was chosen from
  (`coder/r4.md`). The separate take of claim 3 is a further one; its scroll was about as even
  (120 px against 121, the same still frames).

VERIFIED
