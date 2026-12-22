# Verify description CR-660 (PR #774 body as posted), second pass
Result: VERIFIED
Head: c21476f6c8a586918f2fc8db55fecc9d6e364fb9
open: none

## Judged at c21476f6 (command: gh pr view 774 --repo gsemet/markdown-okf-schema-studio --json body -q .body; coder/r2.md l.5, 20, 39-41)
- Test plan box 1 (checked): body says mutation was done by the Coder at an earlier head and marks "**UNVERIFIED:** not re-run at this head". Matches coder/r2.md l.39-41. Accepted as marked.
- Impacts "about 3.3 s": body says measured alone by the Coder at an earlier head, **UNVERIFIED** at this head, whole `just check` not timed. Matches coder/r2.md l.20. Accepted as marked.
- Test plan box 4 (unchecked): "69 pass ... earlier head, **UNVERIFIED** at this head". Matches coder/r2.md l.5. Accepted as marked.
- Review box: "approved at 3df3e5e, committed as c21476f" matches the Driver notes (r3 approved at 3df3e5e, committed as c21476f6); round and role reference gone.
- Earlier passes' other items carried from the first pass (unchanged).
