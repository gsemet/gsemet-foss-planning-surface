# Cost study of batch-35 (2026-12-13)

Scripts run on the batch's Claude Code transcripts (`~/.claude/projects/C--Users-gaeta-Projets-chantier`, window 2026-12-10T10:20Z to 2026-12-12T19:52Z), priced with chantier's own table (`costs/transcripts.py`).

- `roles.py`: spend per role (first prompt `chantier <role> for`), split into cache reads, writes and output; writes `sessions.json` beside it.
- `miss.py`: cache writes split into session start, rewrites after an expiry and growth.
- `tools.py`: tool output volume per worker role and command (reads `sessions.json`).

Findings, by role: coder 60 sessions $76; verifier 88, $67; inspector 80, $37; Drivers 35, $68.5; Foreman 344 wakes, $24.5. By kind: writes about 47%, reads 29%, output 24%. Passes classified by keywords of their first prompt: verifier description-only 51 ($21), verifier after a move 12 ($15), inspector after a move 22 ($7.4, 20 passed, 2 stale `pr-body.md` figures).
