# CR-615 verification

Head: c981152369ae7fcb8fc5c26e738bca0bb406fe9d

Base: 2e706938f9791cd5f4e236e1611c6e2b72384803 (`chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t`).
All commands ran 2026-12-10. `W` = `C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-615` (clean at the head before and after). The CLI is the worktree's own: `uv run --locked --project W python -c "import chantier;print(chantier.__file__)"` printed `W\skills\chantier\scripts\cli\src\chantier\__init__.py`. `T` = `skills/chantier/scripts/cli/tests`.

## 1. The new test holds the two files, and fails on the base (c981152)

- Head: `pytest -q -s T/test_card_names.py T/test_help_topics.py T/test_handback_text.py T/test_brief_bytes.py` -> `94 passed in 62.97s`.
- Base: detached worktree at `2e70693`, the head's `test_help_topics.py` copied in, `pytest -q T/test_help_topics.py` -> `3 failed, 23 passed`: `test_the_pr_audit_list_has_its_own_file_beside_the_template` (`'## The audit' is contained here`), `test_every_topic_stays_within_its_figure` (`Extra items in the left set: 'pr-audit', 'pr-template'`), `test_the_audit_and_description_pages_are_in_their_cards` (inspector.md).
- A lost item fails it: item 5 removed from the head's `pr-audit.md` in that worktree, `pytest -k pr_audit_list` -> `AssertionError: assert ['5. Changes, ... a visual.'] == []`, `1 failed`. File restored, worktree removed (`git worktree remove`, exit 0; the one left by the earlier pass, no other base worktree made).
- The quoted before text against `git show 2e706938:.../pr-template.md`: the nine items and the `Blocking:` line are 10 of 10 identical and in order; the whole block (987 bytes) is a substring of `pr-audit.md`. `pr-template.md` minus the old `## The audit` section differs from the head's file on 2 lines only (the opening line, "A customised version"). "Scope and precedence" and "The rules" are identical.
- Fenced template: byte for byte identical at base and head (2,078 bytes).

## 2. `help` prints both files whole on each host (c981152)

- `chantier help <topic> --host <h>` for `pr-template`, `pr-audit` x `claude`, `copilot`, `t3code`: six exit 0, each holds the whole file (printed 5,133 / 1,247 bytes; files 5,005 / 1,155).
- `help --for inspector --host t3code` lists `pr-audit` (not `pr-template`); `--for cr-driver` lists both; `--for chief-of-staff` lists `pr-template`; `--for verifier`, `--for coder` list neither.
- The Inspector's call form, `chantier --project <surface>/projects/chantier help pr-audit --batch batch-35`, prints the nine items and `Blocking:`.
- Before (at `2e70693`): `help pr-template` -> `error: no topic pr-template (did you mean pr-images?)`, exit 2; `help pr-audit` -> `error: no topic pr-audit`, exit 2; `--for inspector` and `--for cr-driver` list neither.

## 3. Tests pass; no pointer to `pr-template.md` for the audit list (c981152)

- `test_card_names.py` and `test_help_topics.py` pass (in the 94 above).
- `git grep "audit list" HEAD -- skills/chantier/references`: two hits, `inspector.md` and `topics/cr-ship.md`, both followed by `` (`$CHANTIER help pr-audit`) ``. `topics/inspector-audit.md` is gone at the base; the pointer stands in `inspector.md` (specification section 4).
- `pr-audit.md` names no host tool and no forge command (read whole, section 2).
- `git grep -E "pr-template|The audit"` over the CLI's source, `scripts`, `evals/kit`, `hooks`: no reference to the file or the removed heading.

## 4. Sizes (c981152)

LF blob bytes from `git show`: `pr-template.md` 5,996 at `2e70693`, 5,005 at the head; `pr-audit.md` 1,155. Matches the PR's table. Briefs (`test_brief_bytes.py -s`): `cr-driver` 8452 (figure 8500), `inspector` 5473.

## 5. Fast gate (c981152)

`just check-changed chantier/batch-35/cr-612-a-study-driver-studies-and-experiments-t` -> exit 0: ruff format and check clean, mypy `Success: no issues found in 651 source files`, `uv lock --check`, biome clean, `22 of 226 test files selected`, `284 passed in 21.36s`, release-notes ok.

## Long gate and CI

Not run by me. `status`: `long gate owed: none`; CR-615 is not the top of the stack, so no local `scenario` is owed here; the long gate is CI's, read by the Driver. Forge check list at `c981152` at 18:00Z: ubuntu `just check`, `just scenario`, `eval-dry-run` and windows `just check 1/2` green, the rest running. Left out of the verdict, as the Driver asked.

## PR description (#632, posted body)

- The posted body equals `work/pr-body.md` (one trailing blank line aside); `body_html` renders headings, table, fold and task list; commit and file list match the head (1 commit, 9 files, no `.agents/changes/` path, no CLI source).
- Deliverables, table, Changes, Impacts, Blast radius: match the diff (sections 1, 2, 4). No visible page or coloured output, so no screenshot is owed.
- Decisions match `02-answers.md` (start on the user's word; own file; no `pr-body` alias) and the Coder's notes. Known gaps: 5.0 KB against 4.5 KB is true; the read saved is marked UNVERIFIED.
- Test plan: new test fails on the base (section 1); `check-changed` 284 passed (section 5); sizes (section 4); Review box: `log CR-615` has `move 0539229..c981152 (conflict) inspector approved at c981152369ae7fcb8fc5c26e738bca0bb406fe9d`. Verified and CI boxes unchecked.
- Summary's "Every reviewer": in the run-11 eval transcripts the specification cites, 11 Inspector agents, 14 whole-file `Read`s of `pr-template.md` (none partial); 9 of the 11 got the file (7 by `Read`), 2 conflict-resolution reviews never opened it. The card did require it, so a wording fault, not a failed claim.

Wording: Summary: "Every reviewer of a change read the whole default PR template only to get its short audit list." -> "A reviewer of a change had to read the whole default PR template only to get its short audit list."

## Note, no claim of the CR or the PR

`help pr-body` prints `error: no topic pr-body; nothing printed; help lists them all` (exit 2), with no near-miss suggestion. The specification's question 2 was settled in `02-answers.md` as "the unknown-topic suggestion is enough"; for this name there is none. No alias was in scope.

VERIFIED
