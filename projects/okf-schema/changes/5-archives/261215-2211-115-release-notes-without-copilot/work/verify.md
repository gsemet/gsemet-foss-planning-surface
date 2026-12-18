Head: 4a2c6166f8e435f1dd3239b18037e13e1e746d93

All claims judged at 4a2c616 (worktree HEAD = PR 90 head, status clean). Scratch copies were made with `git archive HEAD` under the CR scratch folder (deleted afterwards); UV_PYTHON=3.13.

## Gates and CI
- Long gate: log 20261215-224229.log first line `gate CR-115 ... head 4a2c6166f8e435f1dd3239b18037e13e1e746d93`, result pass at that head; `chantier log CR-115` shows `gate result=pass head=4a2c616... command=just preflight`. Not rerun.
- `gh pr checks 90` at 4a2c616: preflight (3.12) pass, preflight (3.13) pass, cross-platform macos pass, cross-platform windows pass, tag-release skipping (main-only, by design). Judged at 4a2c616.
- `uv run pytest tests/test_release_notes.py`: 32 passed (the "95% coverage" failure is only from running one file). 4a2c616.

## 1. --check at the head
`uv run python scripts/release_notes.py --check` -> `release-notes: docs/releases-notes/2026-11-26-v0.19.0/release-notes.md ok`, exit 0. PROVED at 4a2c616.

## 2. --prepare v0.19.0
`--prepare v0.19.0 --output <scratch>/out.md` exit 0; `cmp out.md docs/releases-notes/2026-11-26-v0.19.0/release-notes.md` -> identical. PROVED at 4a2c616.

## 3. Disposable copy (version bumped to 0.20.0)
- No notes file: `just release-notes-check` -> `release-notes: Expected one docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md, found 0`, recipe failed exit 1.
- Two dated folders (2026-12-01, 2026-12-02): `... found 2`, exit 1.
- One valid file: `release-notes: docs/releases-notes/2026-12-01-v0.20.0/release-notes.md ok`, exit 0.
- Invalid files (all exit 1, message carries the path `docs/releases-notes/2026-12-01-v0.20.0/release-notes.md: ...`): heading `## Misc` -> "Invalid, repeated, or empty release-note section"; empty section -> same; repeated bullet -> "Duplicate release-note bullet"; Maintenance + Bug Fixes -> "Empty notes or maintenance mixed with user-facing changes".
- `--prepare` with an invalid file: exit 1, no output file created.
- `--prepare 1.2.3`, `v1.2`, `v1.2.3rc1`: each `release-notes: Expected a stable vX.Y.Z tag`, exit 1, output file absent.
- Non-ASCII notes (`Corrigé ✓ 日本`): `cmp` output vs source identical bytes (UTF-8 kept). CRLF source -> LF output. PROVED at 4a2c616.

## 4. publish.yml (parsed with pyyaml, plus `git diff origin/main...HEAD`)
- Step order: 0 checkout, 1 setup-uv, 2 Verify release tag, 3 Prepare the reviewed release notes (`uv run python scripts/release_notes.py --prepare "$RELEASE_TAG"`, no `if`, no `continue-on-error`), 4 Upload validated notes, 5 uv build, 6 Publish to PyPI (skip-existing true), 7 Attach distributions (no `if`, `body_path: release-notes.md`, `draft: false`, `files: dist/okf_schema-*`). Prepare precedes build and PyPI.
- workflow_dispatch inputs: `['tag']` only. The only trigger difference versus origin/main is that removed input (diff hunk `@@ -19,4 +18,0`); other hunks touch steps only. permissions equal, job environment `pypi` and `runs-on` unchanged, Verify release tag step untouched. PROVED at 4a2c616.

## 5. Copilot removal
- `.github/workflows/` holds only ci.yml and publish.yml (release-notes.yml existed on origin/main, absent at head).
- `grep -rniE 'COPILOT_GITHUB_TOKEN|gh copilot' .github/workflows scripts justfile CONTRIBUTING.md` -> no match (exit 1). Repo-wide grep for `release-notes.yml`, `just release-notes `, `--validate/--to-ref/--from-ref`, `release_notes:` outside the new test file -> no match.
- justfile `preflight`: `just lint`, `just requirements-lint`, `just release-notes-check`, `just changelog`, ... (right after requirements-lint). PROVED at 4a2c616.

## 6. v0.19.0 notes vs GitHub release
`gh release view v0.19.0 --repo gsemet/okf-schema --json body --jq .body` compared with the committed file (CRLF normalised, trailing newlines stripped): equal, 3130 bytes each; committed file has no CR. PROVED at 4a2c616.

## 7. Docs and scope
- CONTRIBUTING.md: How to Release (new step 3 notes file, step 4 preflight and PR with the same notes in the description, step 6 new publish.yml behaviour), GitHub Configuration (secret and gh copilot paragraph removed; pypi environment, Trusted Publisher, token rules kept), Recovery and Release Notes (same file, `gh workflow run publish.yml --ref main -f tag=vX.Y.Z`, no tag move, PyPI skip, older tag refused) match spec area 6.
- release-process.guidelines.md: location/format, notes for users, same notes in PR description and updated in review, user's merge publishes, points to CONTRIBUTING. Front matter mirrors the other guidelines.
- AGENTS.md: guideline registered; preflight line now "style-check -> lint -> requirements lint -> release notes check -> typecheck -> test".
- `git diff --name-only origin/main...HEAD` lists 9 files; none of scripts/version.py, ci.yml, CHANGELOG.md, src/, skills/, docs/source/, requirements/, examples/ is touched; the justfile copilot-cli-eval recipe remains. PROVED at 4a2c616.

## 8. PR description (as posted, `gh pr view 90 --json body`)
- Posted body equals work/pr-body.md apart from one trailing blank line; sections render as plain Markdown.
- Each bullet matches the diff (notes file, script modes, preflight recipe, publish.yml, removed workflow, docs). Secret `COPILOT_GITHUB_TOKEN` statement and the maintainer action are present. Product surfaces left unchanged are stated. 32 tests confirmed.
- UNVERIFIED, stated plainly: the real run of `.github/workflows/publish.yml` (ubuntu-latest, `pypi` environment, Trusted Publishing, release creation) is NOT verified by this CR or by me; only the next real release proves it. The PR's "Known gaps" says so.
- Review line "approved at 4a2c616 (carried from 5823bda)": log has `r1 approved at 5823bda, committed as 1db7ffc`, then phase rebase, gate and push at 4a2c616; `git patch-id --stable` of 1db7ffc and 4a2c616 are identical (9104257a...), so the approved change is unchanged by the rebase. The log has no literal `carried from` note; accepted on that proof (Driver may add one).
- "Verified" box unchecked (pending), correct at this time. No STALE marks, no image in the PR.

Wording: Checklist: "- [ ] My changes generate no new warnings" -> "- [x] My changes generate no new warnings (`just preflight` at `4a2c616`: pass)"

No background task or probe was started by me.

VERIFIED

## 9. Description pass (posted body, PR 90 headRefOid 4a2c6166f8e435f1dd3239b18037e13e1e746d93)
Every SHA in the body (4a2c616, 5823bda) matches the head or the log; 32 tests confirmed by pytest at 4a2c616; no CR/batch/round/chantier-role reference; UNVERIFIED publish.yml run is marked in Known gaps and Test plan. Review line backed by log `approved at 5823bda, committed as 1db7ffc` plus identical patch-id at 4a2c616. VERIFIED at 4a2c616.
Wording: Action for the maintainer after the merge: "so no session deleted it" -> "so it was not deleted"
Wording: Related Issues: "No related issue." -> ""
