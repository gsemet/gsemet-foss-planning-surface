# Verification CR-574

Head: 29292c70fac96f41f643bfbe9f119dca91439a01

All claims judged at 29292c70 (worktree clean, `git status --short` empty).

1. Real flow with the shipped scripts (scratch doc, CRLF, one open thread, state dir in the CR scratch folder; removed after).
   - `watch.py doc.md --fresh --delay 2 --timeout 20`, writer save after 1 s: exit 0, `changed: doc.md` with unified diff. PASS.
   - `comment.py reply doc.md t_1a2b3c4d --name Claude --body 'Done: week 4 <ok> & "fine" -->'`: `replied: t_1a2b3c4d c_523cf708`, exit 0. PASS.
   - `comment.py list` (text and `--json`): both messages, thread `open`; body unescaped. PASS.
   - File bytes: 14 CRLF, 0 bare LF; element sits just before the thread's `-->`, body escaped (`&lt;ok&gt; &amp; ... --&gt;`). PASS.
   - Next `watch.py` (no --fresh): reports only the agent's reply plus the earlier writer line since last report (the reply diff), exit 0; the wait after: `no change in 3 s`, exit 3. PASS.
   - `watch.py nope.md`: `watch: cannot read nope.md: No such file or directory`, exit 2. PASS.
2. Tests at head: `uv run --no-sync python -m pytest test/build/test_review_skill.py test/build/test_plugin_manifests.py -q`: 85 passed. `node scripts/node-test.mjs unit out/test/core/comments/reviewSkillReply.test.js` (after `tsc -p .`): 2 pass, 0 fail (Studio's `readThreadSource` reads the reply, LF and CRLF). PASS.
3. `claude plugin validate . --strict`: "Validation passed"; lists `skills: markdown-okf-schema-studio:review` and `...:writing-for-markdown-okf-schema-studio` (only an ICON_MISSING directory warning, not a failure). PASS.
4. `just security-scan`: "security-scan: passed for commit 29292c70... (blocking findings 0, failures 0)"; detect-secrets new 0, plugin-scanner new 0, gitleaks all allowed; no allow-list file in the diff (`git diff HEAD~1 --stat`). `okfreq validate --check-links --project-root .`: 1263 requirements, 0 errors, 41 warnings, none on REVIEW-019/232/233/234 (grep empty). PASS.
5. SKILL.md: 87 lines (<=160), front matter `name: review`, `argument-hint: "[inline] [file ...]"`, no `src/ test/ requirements/ .agents/` path or outside link (grep empty); ends with `@implements_req SwRS-MDOKFSTUDIO-REVIEW-234`. PASS.
6. Manual run in a real agent session with a Studio preview screenshot of the replied thread: UNVERIFIED (no agent session or Studio window available to me; the PR body `work/pr-body.md` has no mention of it). Not a verdict blocker here: `reviewSkillReply.test.ts` proves Studio's own reader parses the reply, but the owner should know the spec's manual evidence is absent from the PR.
7. PR claim: `gh pr checks 651` at head: 11 pass, 10 skipping (heavy real-window jobs), none red; matches the handoff note. Long gate: no pass at this head recorded (handoff shows the box unchecked), not run by me.

VERIFIED
