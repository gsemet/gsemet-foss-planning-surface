# CR-663 verification: VERIFIED (delta pass after a restack)

Head: 15ed006076c0623f33758f885dea62c22f0acaaf
open: none
Base: 35c5321b (CR-665's branch, the PR's base); earlier passes: `verifier/verify-c4e0de3.md`, `verifier/verify-a26241b.md`
Judged now: rebased content, CHANGELOG, log entry, touched tests, claims against CR-665 and CR-666, posted PR body, CI
CI: PR checks success; heavy run 51298410936 pending when briefed, completed success when last read
Not re-run: the campaign, `just check`, the real flow (content unchanged)
Wording: none (the Verified and CI green boxes are left for the Driver, as briefed)

Paths below are relative to `work/`. No image in the PR or in my new files.
No long gate is configured (`handoff CR-663`: "none in chantier.yaml"), so I ran none.

## C1 The change's content is unchanged by the restack (15ed006): pass

- `git range-diff 46d72ce..c4e0de3 35c5321..15ed006`: third commit identical (`=`); the two others differ only in context of requirements/tiers/log.md (the base's new entries).
- Blob at c4e0de3 against blob at 15ed006 for each of the 13 files of `git diff --name-only 35c5321..15ed006`: 11 identical (3 `src/`, 5 `test/`, 3 SwRS); only CHANGELOG.md and requirements/tiers/log.md differ.
- `git diff --check 35c5321..15ed006`: exit 0. `git grep` for conflict markers in those two files: exit 1. `git status --short`: empty.
- `git ls-remote`: CR-665's branch at 35c5321b, this branch at 15ed0060. `git merge-base --is-ancestor` of origin/main and of 35c5321 in HEAD: 0 and 0.

## C2 CHANGELOG line and requirements log entry (15ed006): pass

- The `CR-663 perf-findings` line is identical to c4e0de3's and appears once; `git diff 35c5321..15ed006 -- CHANGELOG.md`: that one line added, at the end of `## Unreleased`.
- `git diff 35c5321..15ed006 -- requirements/tiers/log.md`: the CR-663 entry only, above CR-665's, blank line before the next heading.
- `python -I scripts/requirements_log.py --check requirements/tiers/log.md`: "requirements-log: passed", exit 0.

## C4 Cost and equality tests on the new base (15ed006): pass

- `npm run compile`, then `node --import ./scripts/register-myst-patches.mjs --test` on the compiled files of the four touched tests: tests 47, pass 47, fail 0, exit 0 (`verifier/tests-head-15ed006.log`). Run here because the change adds these tests.
- They fail on the base source (5 of 47): carried from a26241b: the 3 `src/` files and the test files have the same blobs (C1), and the base delta touches none of those `src/` files (C8).

## C5 Existing tests, Chromium ones included (15ed006): pass

PR run 51298351816 (headSha 15ed006, success), static job 158466779621: "check: unit passed (318.0 s)", "check: requirements-lint passed", "check: passed", "found 0 vulnerabilities". Assertions unchanged: carried from a26241b: same test blobs.

## C6 Real flow: pass

carried from a26241b: same three `src/` files (C1), and no file of `src/page` or imported by `rawCopyTree.ts` changed in the base (C8).

## C7 Campaign "Must hold" lines and figures: pass

carried from 50b826b: `git diff --stat 50b826b 18e6099` on the three `src/` files of the change: empty, and they are the same at 15ed006 (C1). NOT measured again on the new base; the PR body says the figures were measured before the `es-toolkit` update and the changes below this one. `git diff --name-only 18e6099..15ed006`: CHANGELOG.md, log.md, REVIEW-014, commentCompose.test.ts: "the later commits change no source file" holds.

## C8 CR-665 and CR-666 below break no claim of the change (15ed006): pass

- `git diff --name-only 46d72ce..35c5321 -- src/page src/core/mapping/rawCopyTree.ts src/core/mapping/rawCopyKinds.ts src/core/export CONTRIBUTING.md scripts test/perf package-lock.json justfile`: no output. The base changes host-side comment reading, `blankRuns.ts`, render and security code only.
- Known gap "one scan of the whole source per thread. Not fixed here": still true. `inFileSource.ts` `textBetween` still calls `scanSource(source)` for each thread, and `resolveStart` (`inFileStart.ts`, not in the base delta) still calls `findThreadComments(source)`. CR-665's new `readThreadBlocks` and faster `-->` search do not remove it. The 4.6 to 6.1 s figure was not measured again.
- "Parsing the document twice on each Save": still two (`mystParse` in `parseThreadSource` and in `topLevelBlocks`). The 250 ms estimate was not measured again.

## C9 Posted PR body (15ed006): pass

- `gh pr view 781`: headRefOid 15ed006, base CR-665's branch, draft, MERGEABLE; the body equals `pr-body.md` but for a final newline.
- SHAs named: `b25bc32`, `18e6099` (carried from `50b826b`, with the reason: C7), `15ed006`. No STALE mark, no 72df02e or c4e0de3 left.
- "Review: approved at 15ed006": Driver note "move c4e0de3..15ed006 (conflict) inspector approved at 15ed006076c0..." (`log CR-663`).
- "Verified" and "CI green": unchecked on purpose (brief). Proof for them: this file, C10.
- "Changelog": C2. "New or changed tests": C4. "Requirements": C1, C5. "Local gates": carried from c4e0de3: text unchanged.
- The other text: carried from c4e0de3: unchanged; C8 for the claims the new base could affect. No image; no gap or decision found missing.

## C10 CI at 15ed006, read from the forge: pass

- `gh pr view 781 --json statusCheckRollup` (run 51298351816): static, static-windows, security, embed, viewer-graph, visual-scope, visual, visual-2, visual-3, visual-4, report, checks: SUCCESS; real-window jobs SKIPPED on a pull request.
- Heavy run 51298410936 (workflow_dispatch, headSha 15ed006): first read in progress (gallery only, the rest success); last read `status: completed, conclusion: success`, no job other than success or skipped. `perf`, `integration (1-3)`, `stress (1-2)` and `acceptance (trust-security)`: success.
- Specification evidence 5 (`perf` green on a heavy run): met at 15ed006.
