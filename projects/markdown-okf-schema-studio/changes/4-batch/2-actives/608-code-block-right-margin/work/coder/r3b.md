# CR-608 code-block-right-margin, Coder round 3, follow-up

## Checklist

| Item | State |
| --- | --- |
| Add `PR #682` to the CR-608 line under `## Unreleased` of `CHANGELOG.md` | done |
| Change nothing else, do not commit | done |
| Check only what a one-line CHANGELOG edit needs | done |

## Change

- `CHANGELOG.md`: the references of the CR-608 line are now `(CR-608 code-block-right-margin, PR #682)`
  ("CHANGELOG line" of `pull-request.guidelines.md`). One line, uncommitted.

## Gate

- `just release-notes-check`: pass. It reads the notes of the current version (1.16.0), not
  `## Unreleased`; the form of the line is checked by review only.
- `just check` not run, as ordered.

## Hand-over

- Commit `CHANGELOG.md` on the CR branch and push before PR #682 is marked ready.
