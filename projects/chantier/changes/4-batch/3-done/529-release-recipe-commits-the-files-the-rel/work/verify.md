# Verify CR-529 "Release recipe stages the claims table with the release notes"

Head: 007cfe7518971424805d2fba5ccce6c4a978404b

All commands ran in the CR's worktree (clean, HEAD at that SHA, `git status --short` empty before and after each
step) unless said. `just release` was run once, with the claims file missing: it stops at the first dependency.
No bump was run. The extra scripts are in `verifier/`, outputs in `verifier/evidence/`.

## 1. Recipe order and staging line (judged at 007cfe7)
`just --dry-run release` (and `release minor`):
```
uv run --script scripts/version.py check-claims patch
uv run --script scripts/version.py bump patch
uvx ruff@0.17.5 format --check ... (check: lint, test, release-notes)
uv run --script scripts/release_notes.py --check
git add docs/release-notes "evals/results/claims-v$(uv run --script scripts/version.py show).md"
git commit -am "release: v$(uv run --script scripts/version.py show)"
```
`just --show release`: `release part="patch": (claims-file part) (bump-version part) check`. The `git add` precedes the
`git commit`, names `docs/release-notes` and the double-quoted claims path; `grep "git add -A\|git add \." justfile`: no match. PASS.

## 2. check-claims (judged at 007cfe7)
Missing (no `claims-v0.15.2/0.16.0/1.0.0.md` in the tree), `check-claims patch|minor|major`: each exit 1, stderr:
`just release: evals/results/claims-v0.15.2.md is missing from this branch's tree: write it there, committed or untracked (evals/README.md, "Before a release: the claims"), then run just release again`
(0.16.0 and 1.0.0 for minor and major). `git status --short`: empty, nothing written.
Present: `touch evals/results/claims-v0.15.2.md`: `check-claims patch` exit 0, `check-claims` (default) exit 0; removed after (status clean).
A directory of that name: exit 1 (is_file). `just release` with the file missing: runs `check-claims patch`, prints the line,
`error: recipe claims-file failed on line 99 with exit code 1`, exit 1; `git status` empty, HEAD unchanged, `show` still 0.15.1:
the refusal comes before bump, check and commit. PASS.

## 3. The real add/commit lines in throwaway repos (judged at 007cfe7)
`python verifier/release_lines.py justfile` (reads the `release` recipe's two lines from the real justfile, replaces
`$(uv run --script scripts/version.py show)` with 9.9.9, runs them as argument lists; evidence in `verifier/evidence/release-lines.txt`):
```
== untracked : subject release: v9.9.9 | commits 2 | A notes; A claims-v9.9.9.md; M tracked.txt | status ?? unrelated.txt
== edited    : subject release: v9.9.9 | commits 2 | A notes; M claims-v9.9.9.md; M tracked.txt | status ?? unrelated.txt
== unchanged : subject release: v9.9.9 | commits 2 | A notes; M tracked.txt (claims not in commit)  | status ?? unrelated.txt
```
One new commit each, subject `release: v9.9.9`, notes, tracked change and the claims change if any; the unrelated file stays untracked. PASS.

## 4. Tests (judged at 007cfe7)
`uv run --locked python -m pytest skills/chantier/scripts/cli/tests/test_release_tag.py -q`: `18 passed in 9.08s`. The file holds
the structure test, the three-state behaviour test and the parametrized `check_claims` test (patch/minor/major, present/missing)
the spec's Evidence section names; read them: they read the real justfile and `scripts/version.py`. PASS.

## 5. Documentation (judged at 007cfe7)
`CONTRIBUTING.md` step 2 names `evals/results/claims-vX.Y.Z.md`, the one commit that stays main's head for step 4's `just tag`, the file must exist in
the release branch's tree (committed or untracked), refusal at the start before the bump; step 1 unchanged. `evals/README.md` keeps "committed with the
campaigns' reports", adds the staging if untracked, the refusal before the bump, "a copy in the main checkout only is not enough", and no need to commit by hand.
`grep` of `just release`/stages/`git add`/`commit -am` over `references/`, `topics/`, `docs/release-process.md`: no sentence made false; `release-driver.md`, `AGENTS.md` unchanged. PASS.

## Not proved here (spec's own Known gaps)
`just tag` passing at the next release (v0.16.0, CR-524). Claims-file-path double-quote form under both shells is not claimed by the spec.
CI at the head: not re-proved (given green).

VERIFIED
