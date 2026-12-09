# CR-574 restack onto CR-572 (1e9c6e17), old head 157ae45a

Rebase finished with `git rebase --continue`; new head 524872a0 (2 commits, no merge commit).

## Conflicts (first commit, 4f152fbb, now 8cc93903)

- `CHANGELOG.md` (Unreleased list): kept both. CR-573 and CR-572 lines stay first, then the CR-574 review skill line. No BOM, no CRLF.
- `requirements/tiers/swrs/review-annotations/index.md`: kept both. SwRS-REVIEW-232, 233, 234 (CR-574) placed before SwRS-REVIEW-235 (CR-572), in id order.
- Second commit (157ae45a, now 524872a0): applied without conflict; the CHANGELOG line now reads `(CR-574 review-skill, PR #651)`.
- `requirements/tiers/log.md`: no conflict; the CR-574 entry keeps its blank lines between entries.

## Fast gate

The project's rules name no fast gate. Run as a check: `just requirements-lint` -> exit 0 (main paths: 100 StRS, 663 SwRS citations, all valid; use case diagrams: 98 StRS, all parse). Not run: `just check`, tests, `requirements-ids-check`.
