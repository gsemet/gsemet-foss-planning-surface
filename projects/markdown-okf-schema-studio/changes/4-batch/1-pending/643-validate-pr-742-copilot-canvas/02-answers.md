# Answers

1. Scope: validation only (Verifier at the pushed head, CI read, guideline checks); a gap is reported, not fixed.
2. Start: only on the owner's "ready" for PR #742; the Chief of Staff holds the CR until then.
3. Branch: the PR's own branch; no push, rebase only after asking the owner.
4. Stack position: directly before CR-640.
5. Release: CR-640 waits for it; if the owner's PR is not ready in the morning, it leaves the stack and the release PR body names it.

## Answers of the Chief of Staff to the spec-writer's questions (2026-12-18)

6. Heavy CI: yes, after the owner says "ready", the Driver may dispatch `gh workflow run ci.yml --ref az02065-irn77543-studio-copilot-canvas -f heavy=true` (it pushes nothing).
7. Live Copilot App walkthrough: not decided; it is the owner's. The report names it as not done; the owner decides before the release.
8. Issue #605: add an `issue: #605` line; the comment is only proposed to the owner and posted only with his approved text.
9. CHANGELOG reference: stays `(PR #742, issue #605)`; no CR item.
10. "In the morning": 2026-12-19, 08:00 local time; the Chief of Staff checks and tells the owner.
