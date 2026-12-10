# CR-615: rebase of 46c29c40 onto f2d87b8b (the CR-612 branch)

Result: `0539229eeb6c0fe8cab2bb2861f210e62af81fe6` on `f2d87b8b`; not pushed.

## Conflicted file: `skills/chantier/scripts/cli/tests/test_help_topics.py` (`_FIGURES`)

Hunk 1 (first four figure lines):

- `session-shell=2956`, `worker-shell=1949`, `spec-writer-extras=1655`, `steering-messages=1551`:
  the base's figures (CR-612 grew these topics; this CR does not touch their text).
- `inspector-audit=1114`: this CR's figure (it changed that text; the tree prints 1114).

Hunk 2 (last two figure lines):

- `no-pr-accept=2755`: the base's figure (CR-612 grew the topic).
- `pr-template=5133 pr-audit=1247`: this CR's two new topics (the tree prints both).

## Auto-merged files, checked

- `topics.json`: both sides kept (the base's `study-driver` and `study-reviewer` roles, this CR's
  `pr-template` and `pr-audit` topics).
- `CONTRIBUTING.md`: both sides kept (the study cards in the card list, the `pr-audit.md` lines).
- `cr-driver.md`, `cr-ship.md`, `inspector-audit.md`, `pr-template.md`: the base changed none of
  them; the pointer sentences are where the commit changes them.
- `test_brief_bytes.py`: the base's figures and docstring, `cr-driver` 8_500 from this CR.

## Sizes at the rebased tree

- `measure_sizes.py` (beside this file), 199 topics at `help <topic> --host claude`: every topic
  this CR adds or changes, and every figure in the two hunks, prints exactly its figure. Five
  topics print below their figure, none touched by this CR, left as the base has them:
  `host-turn-end` 1862/1867, `lease` 3025/3052, `merge-gaps` 2940/2963, `orders` 1354/1368,
  `sync` 7208/7222.
- `test_brief_bytes.py -s`: `cr-driver` 8452 (figure 8500), `inspector` 4562 (figure 4600); all 20
  briefs within their figures.

## Fast gate

`just check-changed origin/chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t` at
`0539229e`: pass (ruff format and check, mypy, uv lock, biome clean; 281 passed in 22 of 226 test
files; release-notes ok).

## Second rebase: 0539229e onto 2e706938 (CR-612's branch, which now holds CR-614)

Result: `58db6020527f3ba7d63b0c9ab20abe7fa200e456`, plus one uncommitted line (below); not pushed.

### `skills/chantier/references/topics/inspector-audit.md` (deleted by the base, edited by this CR)

Kept deleted (specification, section 4). The pointer edit moved to `references/inspector.md`, in the
`pr-body.md` bullet: `[references/pr-template.md](pr-template.md)`'s audit list is now the audit
list (`$CHANTIER help pr-audit`), and `pr-template.md`'s "Blocking:" line is now the list's. The rule
is otherwise unchanged.

### `skills/chantier/scripts/cli/tests/test_help_topics.py`

- `_FIGURES`: the base's figures (no `inspector-audit`, no `verifier-description`), with this CR's
  `cr-ship=3752`, `pr-template=5133`, `pr-audit=1247`.
- Test hunk: this CR's `_AUDIT` and its test, then the base's
  `test_the_verifier_holds_the_look_of_an_image_itself`. This CR's side of the hunk also held the
  old `test_the_verifier_names_pr_images_...`, which the base replaced: dropped.
- `MOVED_RULES["inspector.md"]` (CR-614's pins, not a conflict marker): the two phrases that quoted
  the old pointer now quote the new one.

### Checked

- Auto-merged `CONTRIBUTING.md`, `cr-driver.md`, `cr-ship.md`, `pr-template.md`, `topics.json`,
  `test_brief_bytes.py`: staged diff read, only this CR's changes over the base.
- No card, topic or doc names `inspector-audit` or links `pr-template.md` for its audit list
  (only the test that asserts the page is gone).
- Sizes (`measure_sizes.py`): `cr-ship`, `pr-template`, `pr-audit` print their figures. Six topics
  print below theirs, none changed by this CR. `test_brief_bytes.py -s`: 22 passed; `inspector`
  5473 (figure 5500, unchanged), `cr-driver` 8452 (8500).

### Fast gate

`just check-changed origin/chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t`:

- at `58db6020` as committed: FAIL, ruff `line-too-long` `test_help_topics.py:300` (103 > 100),
  the pinned phrase I had edited.
- with that string split in two (uncommitted in the worktree, to be committed or amended by the
  Driver): pass (ruff, mypy, uv lock, biome clean; 284 passed in 22 of 226 test files;
  release-notes ok).
