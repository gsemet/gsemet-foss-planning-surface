## Summary

On Windows, `just preflight` always failed, even on a clean checkout. One of its unit tests leaves two card templates in `out/site-cards/`, and the security scan that runs next packaged them into the VSIX, where the package content check refused them. The published extension was not affected.

## Deliverables

| Folder under `out/` | Before | After |
| --- | --- | --- |
| `site-cards/` (social card templates left by a unit test) | packaged, content check fails | left out of the VSIX |
| `requirements-chunks/` (requirements site data) | packaged if present | left out of the VSIX |

## Changes

- `.vscodeignore` excludes `out/site-cards/**` and `out/requirements-chunks/**`.
- The packaging tests expect both to be left out, and fail if either line is removed.
- The packaging requirement names both folders. The content allowlist does not change.

## Impacts

No visual change. Maintainers can run `just preflight` without deleting a folder between its stages; those leftovers no longer reach the package.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: the packaging tests fail without either ignore line and pass with both (at ae64179)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`, `just requirements-lint` passes (at ae64179)
- [x] Changelog: No user-facing change
- [x] Local gates on Windows (at ae64179): `just check` passes; one `just preflight` passes with no folder deleted by hand, its log reads `373 entries checked, all on the allowlist` while `out/site-cards/` holds its two files
- [x] Review: no findings, committed as ae64179
- [x] CI green (at ae64179)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
