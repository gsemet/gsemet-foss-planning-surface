## Summary

On Windows, `just preflight` always failed, even on a clean checkout. Its unit tests and site tooling leave files under `out/`, and the security scan that runs next packaged them into the VSIX, where the package content check refused them. The published extension was not affected.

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

No visual change. Maintainers can run `just preflight` without deleting a folder between its stages; the package holds the same files as one built from a clean checkout.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green
