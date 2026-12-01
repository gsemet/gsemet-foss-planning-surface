# Release recipe stages the claims table with the release notes

One Driver, one PR, in the running batch (batch-33). Code read: `main` at `5776b305` (chantier
0.15.1). Short forms: `tests/` is `skills/chantier/scripts/cli/tests/`. Issue: none.

## Goal

In the owner's terms (answers 1 and 2): `just release` must leave `main`'s head, once the release
PR is merged by rebase, as the commit `release: vX.Y.Z`, so that `just tag` passes with no manual
step. Today it does not when the release's claims table is new: the recipe commits with `-am`,
which takes only tracked files, so `evals/results/claims-vX.Y.Z.md` stays untracked. At v0.15.0
(CR-462) the Release driver added that file as a second commit, origin/main's head was no longer
`release: v0.15.0`, `just tag` stopped at `check-tag`, and the Chief of Staff tagged main's head
by hand on the user's word. CR-524 (v0.16.0) waits for this CR.

The owner chose who stages (answer 2, release-Q1, option A): the recipe. `just release` adds the
files the release names itself. The Release driver does not commit them beforehand, and its
card does not change.

## What changes

### `justfile`, the `release` recipe (the only code change)

Today, after `(bump-version part) check`, the recipe runs `git add docs/release-notes`, then
`git commit -am "release: v$(uv run --script scripts/version.py show)"`.

- The `git add` also names the release's claims table, `evals/results/claims-vX.Y.Z.md`, with X.Y.Z
  the version `uv run --script scripts/version.py show` prints after the bump, the same way the
  commit message already takes it. The two files the release names are then
  `docs/release-notes` (the folder, images included) and that claims file, both staged before the
  commit, which stays the one commit `release: vX.Y.Z`.
- Nothing else is staged: no `git add -A`, no `.`, no other `evals/results/` file. A file the
  release does not name stays untracked or unstaged, as today.
- A claims file already committed and unchanged makes `git add` a no-op for it; one committed and
  edited is staged (the `-am` would take it anyway). The recipe must work in both states.
- A missing claims file stops the recipe at that `git add`, with git's own text, before the
  commit; the recipe creates no file, skips none and has no flag to go without (no fallback). The
  bump and the notes stay in the working tree, as at any later failure of the recipe.
- The line must run in the two shells the justfile already serves (`sh`, and PowerShell through
  `windows-shell`): the `$(...)` form of the commit line already does, and the claims line uses
  the same form.
- `just tag`, `scripts/version.py` (`check-tag`, `ff-main`) and `scripts/release_notes.py` are not
  changed: `check-tag` already demands that origin/main's subject is `release: vX.Y.Z`, which the
  recipe now guarantees.

### Documentation

- `CONTRIBUTING.md`, "Release", step 2: the sentence "It then stages `docs/release-notes/` and
  commits `release: vX.Y.Z`" names the claims file too, and says the version commit is the one
  that stays `main`'s head, which step 4's `just tag` relies on. Step 1 (the notes) is unchanged.
  Search the cards (`skills/chantier/references/` and its `topics/`) and `docs/release-process.md`
  for any other sentence that says what `just release` stages or commits; keep each true. The
  Release driver card (`references/release-driver.md`) and its topics need no new rule.
- `evals/README.md`, "Before a release: the claims": the claims file is "committed with the
  campaigns' reports"; keep that sentence and add that the release recipe stages the file if it
  is still untracked when `just release` runs, so a claims table not yet committed is not a
  reason to commit it by hand.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01): grilled in the night's lot, restatement without objection:
  `just release` leaves the new claims file untracked (`-am`), so the version commit is not main's
  head and `just tag` stops; CR-524 (v0.16.0) waits for this CR. The Goal and the recipe change
  above are that, and nothing else.
- Answer 2, release-Q1 (2026-12-01, the owner): who stages is A, the recipe; `just release` adds
  the files the release names itself; the version commit stays main's head and `just tag` passes.
  The destination is the running batch, batch-33.

## Out of scope

- The Release driver's card and procedure (option B, the Driver commits the files before `just
  release`, was not chosen).
- `just tag` and its checks, the release-notes check (`scripts/release_notes.py --check`), and
  what makes a claims file valid or required: no new check that the file exists before the bump.
- A tag by hand, a second release commit, or any other file a release might add later.
- Changing the claims file's content or when it is written and committed.

## Evidence

- A structure test in `tests/test_release_tag.py`, next to `test_the_tag_recipe_fast_forwards_first`,
  that reads the real `justfile` at the head under test (not a copy) and takes the `release:`
  recipe's lines: the `git add` precedes the `git commit`, names `docs/release-notes` and
  `evals/results/claims-v` followed by the version command's output and `.md`, and the recipe
  holds no `git add -A` nor `git add .`.
- A behaviour test in the same file: in a throwaway git repository holding a tracked file changed
  by the bump, an untracked `docs/release-notes/<folder>/release-notes.md`, an untracked
  `evals/results/claims-vX.Y.Z.md` and an untracked unrelated file, it runs the recipe's `git add`
  and `git commit` lines taken from the real justfile with the version command stubbed to print
  `X.Y.Z`. The commit `release: vX.Y.Z` contains the notes, the claims file and the tracked
  change, the unrelated file is still untracked, and `git log -1 --format=%s` is the commit's
  subject (what `check-tag` reads). A second case with the claims file absent fails at the add,
  with no commit made. Parametrize the two cases; keep the test fast (AGENTS.md's `just test`
  budget).
- `just check` passes on Linux, macOS and Windows (AGENTS.md); the test must not rely on a
  shell-only construct. The cost of a change to the justfile and the docs only: no `just
  eval-dry-run` and no long gate `scenario` (AGENTS.md: a change to the docs or the eval kit
  alone needs none, and the CLI's `src/` and the cards' rules are not touched).
- At v0.16.0 (CR-524), after the merge, `just tag` passes with no hand-made tag. That proof comes
  with the next release, not from this PR.

## Questions for the Chief of Staff

1. A missing claims file: the spec lets `git add` fail after the bump and the notes check, with
   git's text. Should the recipe instead refuse before the bump (a check at its start)? The
   answers leave it open; the spec takes the git failure, the smallest change.
2. Releases older than 0.9.1 carry no claims file (`FIRST_CLAIMS_VERSION` in
   `scripts/release_notes.py`). The recipe now always names one. This matters only if a release
   below 0.9.1 were prepared again, which no one does; the spec does not handle it. Confirm.
