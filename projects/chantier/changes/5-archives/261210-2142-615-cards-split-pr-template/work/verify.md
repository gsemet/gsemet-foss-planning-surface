# CR-615 verification

Head: 14b78cd278c3b979413e6509f45c44d9589efc4f

Base: 4dbf79ff45599701b03eb0254f2c01eab841a3c1 (`chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t`).
This pass: a short pass on the posted description of #632 (2026-12-10). `W` = `C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-615` (clean at the head). `T` = `skills/chantier/scripts/cli/tests`.

## 0. Why the proofs of c981152 carry (14b78cd)

`git -C W rev-parse "2e706938^{tree}" "4dbf79f^{tree}" "c981152^{tree}" "14b78cd^{tree}"` -> `bc9f5d74... bc9f5d74... f42b8113... f42b8113...`: the old and new base have the same tree, and so have the old and new head. `git range-diff 2e706938..c981152 4dbf79f..14b78cd` -> `1: c9811523 = 1: 14b78cd2`. Sections 1 to 5 are therefore `carried from c981152: identical trees at base and head`; their base `2e70693` reads as `4dbf79f`.

## 1. The new test holds the two files, and fails on the base (carried from c981152: identical trees)

- Head: `pytest -q -s T/test_card_names.py T/test_help_topics.py T/test_handback_text.py T/test_brief_bytes.py` -> `94 passed in 62.97s`.
- Base: detached worktree at `2e70693`, the head's `test_help_topics.py` copied in, `pytest -q T/test_help_topics.py` -> `3 failed, 23 passed`: `test_the_pr_audit_list_has_its_own_file_beside_the_template` (`'## The audit' is contained here`), `test_every_topic_stays_within_its_figure` (`Extra items in the left set: 'pr-audit', 'pr-template'`), `test_the_audit_and_description_pages_are_in_their_cards` (inspector.md).
- A lost item fails it: item 5 removed from `pr-audit.md` in that worktree, `pytest -k pr_audit_list` -> `AssertionError: assert ['5. Changes, ... a visual.'] == []`, `1 failed`. File restored, worktree removed.
- The quoted before text against `git show 2e706938:.../pr-template.md`: the nine items and the `Blocking:` line are 10 of 10 identical and in order; the whole block (987 bytes) is a substring of `pr-audit.md`. `pr-template.md` minus the old `## The audit` section differs from the head's file on 2 lines only (the opening line, "A customised version").
- Fenced template: byte for byte identical at base and head (2,078 bytes).

## 2. `help` prints both files whole (14b78cd)

- `uv run --locked --project W chantier help pr-audit --host claude` -> exit 0, `topic pr-audit: auditing pr-body.md (inspector, cr-driver)`, then the title, the opening line, items 1 to 9 and the `Blocking:` paragraph.
- Same for `help pr-template --host claude` -> exit 0, `(cr-driver, chief-of-staff)`, then "Scope and precedence", "The rules", "The template", "A customised version"; no "The audit".
- Carried from c981152: both topics on `claude`, `copilot`, `t3code`; `help --for inspector` lists `pr-audit`, `--for cr-driver` both. Before: `help pr-template` -> `error: no topic pr-template (did you mean pr-images?)`, exit 2; `help pr-audit` -> `error: no topic pr-audit`, exit 2.

## 3. Tests pass; no pointer to `pr-template.md` for the audit list (carried from c981152: identical trees)

- `test_card_names.py` and `test_help_topics.py` pass (in the 94 above).
- `git grep "audit list" HEAD -- skills/chantier/references`: two hits, `inspector.md` and `topics/cr-ship.md`, both followed by `` (`$CHANTIER help pr-audit`) ``.

## 4. Sizes (14b78cd)

`git ls-tree -l 4dbf79f` and `14b78cd` on the two files: `pr-template.md` 5,996 -> 5,005; `pr-audit.md` absent -> 1,155. Matches the PR's table.

## 5. Fast gate (carried from c981152: identical trees)

`just check-changed chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t` -> exit 0: ruff format and check clean, mypy `Success: no issues found in 651 source files`, `uv lock --check`, biome clean, `22 of 226 test files selected`, `284 passed in 21.36s`, release-notes ok.

## CI (14b78cd)

`gh pr checks 632` at 2026-12-10T18:44:12Z, and `gh api .../commits/14b78cd.../check-runs` (every run's `head_sha` is 14b78cd): ubuntu `just check`, `just scenario`, `eval-dry-run`, windows `just check 1/2`, `2/2`, `eval-dry-run` -> pass; macOS `just check 1/2`, `2/2` -> pending. macOS never fails the run (project rules).

## 6. The posted description (14b78cd)

Read with `gh pr view 632` and `gh api -H "Accept: application/vnd.github.html+json" .../pulls/632 --jq .body_html`.

- Renders: headings, two lists, the table, the fold (`<details>`), six checked task items, Internal references after the fold. No image.
- Same text as `work/pr-body.md`. `.../pulls/632`: 1 commit, 9 files, head 14b78cd, base 4dbf79f; the file list is the diff's (no CLI source, no `.agents/changes/` path).
- Template: no project PR template (`git ls-files` shows none), so the shipped one; sections in its order; Issues References left out, and the spec has no `issue:` line.
- Summary, Deliverables ("nine items and Blocking: paragraph unchanged": sections 1, 2), table (section 4), Blast radius, Changes, Impacts: match the diff read in full (`git diff 4dbf79f..14b78cd`). Nothing delivered is left unmentioned.
- Autonomous decisions: the "Blocking:" pointer wording is in the diff (`inspector.md`) and `work/coder/r1.md` item 5; the own file and no alias are `02-answers.md` "Settled". Human decisions: `02-answers.md` cards-template-Q1. None invented or dropped.
- Known gaps: 5.0 KB against "about 4.5 KB" is true (section 4; only the audit section and two lines changed); the read saved is marked `**UNVERIFIED:**`.
- Test plan: tests fail on the base (section 1); local gates 284 passed (section 5, carried); evidence before `4dbf79f` / after `14b78cd` (sections 0, 2, 4); Review box: `log CR-615` has `move 0539229..c981152 (conflict) inspector approved at c981152...` and `carry head=14b78cd base=4dbf79f verdict_from=c981152`; Verified: `verdict result=VERIFIED head=c981152...` then the same carry; CI box: the CI section above, with the macOS jobs said to be queued.
- Screenshots: none owed (plain help text, no page, diagram or coloured output).

Wording: Changes: "The pointers in the reviewer's and the CR Driver's pages and `CONTRIBUTING.md`." -> "The pointers in the reviewer's and the PR author's pages and `CONTRIBUTING.md`."

The wording line of the c981152 pass (Summary, "Every reviewer") is applied in the posted body.

## Note, no claim of the CR or the PR

`help pr-body` prints `error: no topic pr-body; nothing printed; help lists them all` (exit 2), with no near-miss suggestion (c981152).

VERIFIED
