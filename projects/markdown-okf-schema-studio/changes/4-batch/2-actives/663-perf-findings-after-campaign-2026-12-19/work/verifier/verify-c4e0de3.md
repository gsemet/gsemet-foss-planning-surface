# CR-663 verification: VERIFIED (delta pass)

Head: c4e0de3c629624d2d3490380fa89092c2b480ca6
open: none
Base: 46d72ceb (CR-662's branch, the PR's base); earlier full pass at a26241bb (`verifier/verify-a26241b.md`)
Judged now: rebased content, CHANGELOG, log entry, touched tests, claims on the new base, posted PR body, PR checks
Pending: heavy run 51287521148 (its `perf` job included), not finished when read; not waited for
Not re-run: the campaign, `just check`, the real flow (content unchanged)
Wording: 1, at the end

Paths below are relative to `work/`. No image in the PR or in my new files.
No long gate is configured (`handoff CR-663`: "none in chantier.yaml"), so I ran none.

## C1 The change's content is unchanged by the rebase (c4e0de3): pass

- `git range-diff 99fb2d83..5bd8b351 46d72ce..c4e0de3`: two commits differ only in context and in the place of the CHANGELOG line and log entry; one new commit (a blank line).
- Blob of each of the 13 files of `git diff --name-only 46d72ce..HEAD` against a26241bb: 11 identical (3 `src/`, 5 `test/`, 3 SwRS); only CHANGELOG.md and requirements/tiers/log.md differ (they carry the base's entries).
- `git diff --check 46d72ce..HEAD`: exit 0. No conflict marker in CHANGELOG.md or log.md (`git grep`: exit 1). `git status --short`: empty.
- `git ls-remote`: CR-662's branch at 46d72ceb, this branch at c4e0de3c, main at 99fb2d83; `git merge-base --is-ancestor origin/main HEAD`: 0.

## C2 CHANGELOG line intact (c4e0de3): pass

- The `CR-663 perf-findings` line is byte-identical to a26241bb's (`diff`: no output) and appears once.
- `git diff 46d72ce..HEAD -- CHANGELOG.md`: that one line added, nothing removed; it ends the `## Unreleased` list, above `## 1.18.0`.

## C3 Blank line in the requirements log (c4e0de3): pass

- `git diff de8ccbee..c4e0de3c`: one empty line before the CR-663 heading of requirements/tiers/log.md.
- `python -I scripts/requirements_log.py --check requirements/tiers/log.md`: "requirements-log: passed", exit 0.

## C4 Cost and equality tests (c4e0de3): pass

- `npm run compile`, then `node --import ./scripts/register-myst-patches.mjs --test` on the four touched test files: tests 47, pass 47, fail 0 (`verifier/tests-head-c4e0de3.log`).
- They fail on the base source (5 of 47): carried from a26241bb: the 3 `src/` files and the test files are identical (C1), and `git diff b25bc32e..46d72ce` touches none of those `src/` files.

## C5 Existing tests, Chromium ones included (c4e0de3): pass

PR static job 158415927779 (run 51283281659, headSha c4e0de3c): "check: unit passed (404.7 s)", "check: requirements-lint passed", "check: passed", "found 0 vulnerabilities". Assertions unchanged: carried from a26241bb: same test blobs.

## C6 Real flow: pass

carried from a26241bb: same three `src/` files (C1). `git grep diagramQueue` in them: no match (exit 1).

## C7 Campaign "Must hold" lines and figures: pass

carried from 50b826b: no file of `src/` of this change differs since. NOT measured again on the new base, which changes `src/page/modules/diagramQueue.ts`, es-toolkit and the campaign itself; the PR body says the figures were measured before those. `git diff --name-only 72df02e2..HEAD`: CHANGELOG.md, log.md, REVIEW-014, commentCompose.test.ts: "the later commits change no source file" holds.

## C8 The change's claims on the new base (c4e0de3): pass

- `git diff b25bc32e..46d72ce --stat -- src package-lock.json justfile`: diagramQueue.ts, the es-toolkit bump, a justfile comment on the campaign.
- CONTRIBUTING.md at this base still documents `--document 2m,500k`, `--journey comment,thread` and `--launches`. CR-662 moved the load limit from 20 to 25 %; the PR body's "above the 20 % limit" is about the runs made with the earlier campaign, as the specification asks.

## C9 Posted PR body (c4e0de3): pass

- `gh pr view 781`: headRefOid c4e0de3c, base CR-662's branch; the body equals `pr-body.md` but for a final newline.
- SHAs named: `b25bc32`, `72df02e` (stated as carried from `50b826b`, with the reason), `c4e0de3`. No STALE mark.
- "Local gates": Driver note "before first push at 50b826b: just check: pass"; `conflict-resolver/check.log` (bundle step on the stale es-toolkit, release-tests shim, unit 8229 pass and 1 fail), `conflict-resolver/render-test.log` (that file alone: 4 of 4).
- "Changelog": C2. "New or changed tests": C4. "Requirements": diff, C3, C5.
- "Review: approved at c4e0de3": Driver note "move 5bd8b35..c4e0de3 (conflict) inspector approved at c4e0de3c" (`log CR-663`).
- "CI green at c4e0de3 (pull request checks)": C10. "Verified": unchecked (see Wording).
- Text outside Test plan and the SHAs: carried from a26241bb (`verify-description.md`: C7, C8 and the three Wording lines of then); its four Wording lines are posted as proposed. No image; no gap or decision found missing.

## C10 CI at c4e0de3, read from the forge: pass for the pull request checks; heavy run pending

- `gh pr view 781 --json statusCheckRollup`: static, static-windows, security, embed, viewer-graph, visual-scope, visual, visual-2, visual-3, visual-4, report, checks: SUCCESS. The real-window jobs, perf included, are SKIPPED on a pull request.
- Heavy run 51287521148 (headSha c4e0de3c), in progress: success so far visual-scope, embed, acceptance (trust-security); perf, integration, stress and the other jobs still running. PENDING.
- Specification evidence 5 (`perf` green on a heavy run): pending at c4e0de3. It was success at 5bd8b35 (run 51270863789, headSha and job read from the forge), on the earlier base.

## Wording

Wording: Test plan: "- [ ] Verified" -> "- [x] Verified at `c4e0de3`"
