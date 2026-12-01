# Release recipe stages the claims table with the release notes

One Driver, one PR, in the running batch (batch-33). Code read: `main` at `5776b305` (chantier
0.15.1). Short forms: `tests/` is `skills/chantier/scripts/cli/tests/`. Issue: none.

## Goal

In the owner's terms (answers 1 and 2): `just release` must leave the release PR's head, and so
`main`'s head once the PR is merged by rebase, as the one commit `release: vX.Y.Z`, so that `just
tag` passes with no manual step. Today it does not when the release's claims table is not yet
committed: the recipe commits with `-am`, which takes only tracked files, so
`evals/results/claims-vX.Y.Z.md` stays untracked. At v0.15.0 (CR-462) the Release driver added that
file as a second commit, origin/main's head was no longer `release: v0.15.0`, `just tag` stopped at
`check-tag`, and the Chief of Staff tagged main's head by hand on the user's word. CR-524 (v0.16.0)
waits for this CR.

The owner chose who stages (answer 2, release-Q1, option A): the recipe. `just release` adds the
files the release names itself. The Release driver does not commit them beforehand, and its card
does not change.

## What changes

### `justfile`, the `release` recipe, and one subcommand of `scripts/version.py`

Today the recipe is `release part="patch": (bump-version part) check`, then `git add
docs/release-notes`, then `git commit -am "release: v$(uv run --script scripts/version.py show)"`.

- **The staging.** The `git add` line also names the release's claims table,
  `evals/results/claims-vX.Y.Z.md`, X.Y.Z being what `uv run --script scripts/version.py show`
  prints after the bump. The path is written inside double quotes, with the same `$(...)` form as
  the commit line, `"evals/results/claims-v$(uv run --script scripts/version.py show).md"`; the spec
  claims no more than that: the repository already runs this form in `release` and `tag`, and no
  further proof that it behaves the same in both shells is offered. The two files the release names
  are `docs/release-notes` (the folder, images included) and that claims file, both staged before
  the commit, which stays the one commit `release: vX.Y.Z`.
- **Nothing else is staged.** No `git add -A`, no `.`, no other `evals/results/` file. A file the
  release does not name stays untracked or unstaged, as today.
- **Both states of the claims file work.** Already committed and unchanged: `git add` is a no-op
  for it. Untracked, or committed and edited: it is staged and lands in the release commit.
- **The early refusal** (answers: a missing claims file, Q1 of the Chief of Staff's questions).
  A missing claims file is refused before the version bump, with a plain message, no fallback: the
  recipe creates no file, skips none and has no flag to go without. Since the new version exists
  only after the bump, the check needs it before: `scripts/version.py` gets a subcommand
  `check-claims [patch|minor|major]` (the same `part` choices and default as `bump`). It computes the
  version `bump` would write (the existing `bump(current, part)`), writes nothing, and succeeds when
  `evals/results/claims-v<that version>.md` is a file under the repository root. Otherwise it exits 1
  and prints on stderr one line in the style of `check-tag`'s: `just release: evals/results/claims-v<version>.md
  is missing from this branch's tree: write it there, committed or untracked (evals/README.md,
  "Before a release: the claims"), then run just release again`. The check reads the working tree of
  the checkout the recipe runs in, the release branch's, not the main checkout: a claims file that
  exists only in another checkout does not satisfy it. The `release` recipe lists a new recipe before `(bump-version part)`: `release part="patch":
  (claims-file part) (bump-version part) check`, where `claims-file part="patch"` runs `uv run
  --script scripts/version.py check-claims {{part}}`, with a one-line comment above it like the other
  recipes. just runs the dependencies in the order written, so a refusal stops the recipe with the
  tree untouched (no bump, no notes check, no commit).
- `just tag`, `check-tag`, `ff-main`, `scripts/release_notes.py` and its checks are not changed:
  `check-tag` already demands that origin/main's subject is `release: vX.Y.Z`, which the recipe now
  guarantees.

### Documentation

- `CONTRIBUTING.md`, "Release", step 2: the sentence "It then stages `docs/release-notes/` and
  commits `release: vX.Y.Z`" also names the claims file (`evals/results/claims-vX.Y.Z.md`), says that
  the file must exist in the release branch's tree when `just release` runs (committed, or untracked
  there) and that `just release` refuses at its start when it does not, and that the version commit is
  the one that stays `main`'s head, which step 4's `just tag` relies on. Step 1 is unchanged.
- `evals/README.md`, "Before a release: the claims": keep "committed with the campaigns' reports"
  and add that `just release` stages the file if it is still untracked in the release branch, and
  refuses before the bump if it does not exist in that branch's tree (a copy in the main checkout
  only is not enough), so a claims table not yet committed is not a reason to commit it by hand.
- Search the cards (`skills/chantier/references/` and its `topics/`) and `docs/release-process.md`
  for any other sentence that says what `just release` stages, commits or needs; change one only
  where it became false (the batch's rule: a card sentence only where an old one becomes false). The
  Release driver card (`references/release-driver.md`) and its topics need no new rule. No
  `AGENTS.md` edit: no rule there becomes false.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01): `just release` leaves the new claims file untracked (`-am`), so
  the version commit is not main's head and `just tag` stops; CR-524 (v0.16.0) waits for this CR.
  The Goal and the staging above are that.
- Answer 2, release-Q1 (the owner, 2026-12-01): who stages is A, the recipe; `just release` adds the
  files the release names itself; the version commit stays main's head and `just tag` passes. The
  destination is the running batch, batch-33.
- Defaults for the night (2026-12-01, the Chief of Staff for the owner, taken for the owner): the
  recipe only; `docs/release-notes` and the version's claims file are staged by name, never `git add
  -A`; no Release driver card change; the recipe refuses before the version bump when the claims file
  is missing (an early check, no fallback); releases below 0.9.1 are a known gap, not handled; CR-524
  waits for this CR whatever happens, and if this CR blocks, the Release driver commits the claims
  file before `just release` (the request's own alternative). The batch's general rules apply:
  tests parametrized in existing files within `just test`'s allowance, a cause left unfound after a
  time-boxed look said in Known gaps.
- Answers to the spec-writer's two questions (the Chief of Staff): 1, a missing claims file is refused
  before the bump with a plain message (the early refusal above); 2, releases below 0.9.1 are not
  handled (Known gaps).
- Answer to the spec-writer's last question (the Chief of Staff, taken for the owner): the early
  refusal stands; the `check-claims` subcommand and the `claims-file` recipe are in scope, so a
  missing claims file never leaves a version bump in the tree.
- Spec critic's three fixes (the Chief of Staff, 2026-12-01), applied: the claims path in double
  quotes like the commit line, asserted by the structure test; the docs sentences and the refusal
  message say the file must exist in the release branch's tree; the question about dropping the
  early check is deleted.

## Out of scope

- The Release driver's card and procedure (option B, the Driver commits the files beforehand, was
  not chosen).
- `just tag` and its checks, the release-notes check, and what makes a claims file's content valid:
  the early check tests that the file exists, not what it says.
- A hand-made tag, a second release commit, or any file a release might name later.
- Changing when the claims file is written or committed.

## Known gaps

- Releases below 0.9.1 have no claims file (`FIRST_CLAIMS_VERSION` in `scripts/release_notes.py`).
  The recipe now always names one and refuses without it, so it would refuse a release prepared
  again below 0.9.1. Not handled: no one prepares one.

## Evidence

Each test reads the real `justfile` and `scripts/version.py` at the head under test, never a copy.

- `tests/test_release_tag.py`, next to `test_the_tag_recipe_fast_forwards_first`, a structure test:
  the `release:` recipe's dependencies are, in order, `(claims-file part)`, `(bump-version part)`,
  `check`; its `git add` line precedes the `git commit` line and names `docs/release-notes` and the
  claims path in the double-quoted form `"evals/results/claims-v$(uv run --script
  scripts/version.py show).md"`; the recipe has no `git add -A` nor `git add .`.
- Same file, a behaviour test, parametrized: in a throwaway git repository with a tracked file
  changed as the bump does, an untracked `docs/release-notes/<folder>/release-notes.md`, an unrelated
  untracked file, and the claims file in three states (untracked, committed and edited, committed
  and unchanged). It takes the `git add` and `git commit` lines from the real justfile, replaces
  `$(uv run --script scripts/version.py show)` with a fixed `9.9.9`, splits the line and runs it as
  an argument list, not through a shell, so the test is the same on the three systems. Expected: the
  new commit's subject is `release: v9.9.9` (what `check-tag` reads), it holds the notes, the
  tracked change and the claims file's change if any, and the unrelated file is still untracked.
- Same file, a parametrized test of `check-claims` through the script's function, in a temporary
  root: the claims file present, the claims file missing, for `patch`, `minor` and `major` (the file
  named after the bumped version). Missing: exit 1, the message names the file and the evals README,
  and no file is written. Present: exit 0. The message says the file must exist in the release
  branch's tree.
- The existing `just check` stays green on Linux, macOS and Windows (AGENTS.md). A change to the
  justfile, a script of `scripts/`, the docs and tests only: no `just eval-dry-run` (the CLI's `src/`
  and the eval kit are not touched) and no long gate `scenario` (AGENTS.md: it is owed to a change of
  the CLI, the cards or the scenario). No `just mod`: no change to `hooks/` or `types/`.
- At v0.16.0 (CR-524), after the merge, `just tag` passes with no hand-made tag. That proof comes
  with the next release, not from this PR.

## Questions for the Chief of Staff

None open.
