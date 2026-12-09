# Verification CR-574

Head: 157ae45ac9651b0c96fe157161f0232979329713

Previous pass at b84d5f4 kept in verifier/verify-b84d5f4.md. Scratch: work/scratch/v4.

1. Code unchanged by the second rebase (on origin/main dc6771aa). `git range-diff`: feat commit shows `!` only for a CHANGELOG.md context hunk (the CSP bullet of CR-576 now precedes the new bullet), the changelog-PR commit likewise. `git diff dc6771aa HEAD -- . ':!CHANGELOG.md' | git patch-id --stable` = 3bc4e365e6e5...; `git diff 0269b5f0 b84d5f4 -- . ':!CHANGELOG.md' | git patch-id --stable` = 3bc4e365e6e5... Identical: the CR's code diff outside CHANGELOG.md is the same. PASS. Worktree clean at 157ae45; `gh pr view 651`: headRefOid 157ae45a, base main.
2. CHANGELOG.md at head: line 7 `Test-only: a guard-rail test ... (CR-576, PR #655)`, lines 8-10 `A new agent skill, review ... (CR-574 review-skill, PR #651)`; both under Unreleased (`git diff dc6771aa HEAD -- CHANGELOG.md` adds only the 3-line review bullet). PASS.
3. Tests at 157ae45: `uv run --no-sync python -m pytest test/build/test_review_skill.py -q`: 42 passed in 76 s. (test_plugin_manifests.py is a review-skill file too: no manifest change since b84d5f4, `git diff --stat b84d5f4 HEAD` touches only CHANGELOG.md, requirements/tiers/log.md, TRUST-012 and trustReq test from the base; rerun not needed beyond CI static.) After `npx tsc -p .`: `node scripts/node-test.mjs unit out/test/core/comments/reviewSkillReply.test.js`: tests 2, pass 2, fail 0. PASS.
4. Real flow once, shipped scripts, scratch CRLF doc with one open Ada thread, state dir work/scratch/v4/state:
   - `watch.py doc --fresh --delay 2 --timeout 20`, line appended after 1 s: `changed:` + diff with `+New writer line.`, exit 0.
   - `comment.py reply doc t_1a2b3c4d --name Claude --body 'Done: week 4 <ok> & "fine" -->'`: `replied: t_1a2b3c4d c_70fb8fa3`, exit 0.
   - `comment.py list`: thread open, both messages, body unescaped, exit 0.
   - Bytes: 13 CRLF, 0 bare LF; new `<comment name="Claude">` before the thread's `-->`, body escaped (`&lt;ok&gt; &amp; "fine" --&gt;`).
   - Next watch: diff holds only the reply element, exit 0; the following one: `no change in 3 s`, exit 3.
   - `watch.py nope.md`: `watch: cannot read ...nope.md: No such file or directory`, exit 2.
   PASS. (My fixture put `passage=` on the comment, so list printed an empty passage; the b84d5f4 pass covered the thread-header form.)
5. Carried from b84d5f4 (unchanged code, claim 1): `claude plugin validate . --strict` passed; okfreq validate 0 errors; SKILL.md self-contained and carries SwRS-REVIEW-234.
6. CI: `gh pr checks 651` at 157ae45 (run 48317142241): checks, report, security, static, static-windows, viewer-graph, visual, visual-2/3/4, visual-scope pass (11); the heavy jobs skipping; none red. Long gate: none configured; not run.
7. Manual run in a live agent session with a Studio screenshot: UNVERIFIED, carried from 29292c7 (no agent session or Studio window for me); the PR body's Known gaps says so. Not a blocker.
8. PR body (`gh pr view 651`, posted): summary, deliverables, blast radius 1 and Known gaps match the diff. Wording issues, not code: the Test-plan lines say "pass at 29292c7 (carried to b84d5f4)", "inspector approved at 29292c7 (carried to b84d5f4)" and "CI green at b84d5f4 (11 checks pass...)": true statements, but the head is now 157ae45 (carried through two rebases, claim 1; CI is green at 157ae45, claim 6). The CI box is already ticked, not unchecked as the brief expected. The body does not say a rebase changed only the changelog line for the second rebase.

VERIFIED
