# Description pass CR-618

Head: 215d894f9a4375cad45f20a9faadeeb6d805717f
Read from the forge (gh pr view 718): headRefOid = 215d894f9a4375cad45f20a9faadeeb6d805717f (head unmoved). verify.md proof kept.

Claims checked against verify.md and the forge checks at the head:
- Behaviour, key chords, Cmd+Y/IME stopped: verify.md items 1-2 (base red 4 fail, head 214/214).
- Changes list (shared module, extra fields, block/cell boxes kept): items 2, 7.
- Tests line (page tests, real-window scenario, Chromium test): items 2, 3, 4, 5.
- Requirements, docs, changelog: item 6. Boxes checked match recorded proof.
- Local gates line: `just check` at c2cb57f (note), 215d894f test-only (note); heavy run 49872435908 success at 215d894f (item 4); preflight and macOS not run: true (item 8, macOS section).
- Review box: notes "r2 approved", "r3 approved at c2cb57f, committed as 215d894f": matches the wording.
- CI green: forge checks at head all SUCCESS or expected SKIPPED (heavy), heavy dispatch success.
- Known gaps: macOS custom editor and side preview waiting for the owner: matches. Renders: sections, mermaid, lists ok.
- No issue: line needed; no internal references, no STALE mark, no invented decision.

Wording: 0

VERIFIED
