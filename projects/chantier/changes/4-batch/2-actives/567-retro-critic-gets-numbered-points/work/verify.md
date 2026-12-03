# Verification of CR-567

Head: df020dad3e865c126cbf4835ac9b3eeb245f2c4c

Base: 0abd6260f56d0dfb950978a7dd407309fe5732a6 (= `origin/main`, an ancestor of the head). PR #554 head = the same SHA. Every claim below was judged at df020da unless it says "base".

Method: the head's own CLI (`uv run --project <head checkout> chantier`) on scratch projects of its own under the CR's `work/scratch/` (never the live surface), removed after the run. The base's CLI was the main checkout, at 0abd6260 and clean. Commands and whole outputs: `verifier/evidence/before-after.md`, `before.md`, `after.md`.

`brief --help` shows `[--points FILE]` at the head and no such option at the base, so no stale build answered.

## 1. Points numbered in the brief (df020da) - PASS

Command: `chantier brief retro-critic --points 4-batch/retro-points.md --batch batch-01`, two points, each with indented lines. Exit 0; the prompt is the same two lines as before and names `.../batch-01/none-retro-critic.md`. From the brief:

```text
batch: batch-01
planning folder: <demo>/.agents/changes

=== points
1. [chantier] the retro critic was given no point: pass the points file to brief
  evidence: `4-batch/events.jsonl`
  home: skills/chantier/scripts/cli
  count: 2
2. [project] two colour tests fail with NO_COLOR set: unset it in the test
  evidence: `4-batch/STATUS.md`
  count: 1

=== host rows: t3code
```

- The section sits between `=== facts` and `=== host rows`; further lines kept as written; the `## ` heading skipped.
- The call changed no file of the planning folder (sha1 of all files equal before and after): it records nothing.
- External planning surface, no batch, run from the code repository: exit 0, `planning folder: <surface>/projects/q/changes`, and `4-batch/retro-points.md` was found in that planning folder.

## 2. Refusals and paths (df020da) - PASS

Each of these: exit 2, 0 bytes on stdout (no prompt), one stderr line, 0 brief files, planning folder and git folder unchanged.

```text
brief retro-critic [--batch batch-01]   -> brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic
empty file; headings and comment only;
  bare "- " lines only                  -> brief: retro-critic: <path> holds no point to judge; start no critic: help retro-critic
prose line; indented line before the first point or after a heading; "* b";
  two-line comment                      -> brief: retro-critic: <path> line <n> is not a point: a point is a "- " item, its further lines indented
latin-1; UTF-16                         -> brief: cannot read <path>: not UTF-8 (...)
missing file                            -> brief: cannot read <path>: No such file or directory
a folder                                -> brief: cannot read <path>: Permission denied
--points with coder, chief-of-staff,
  spec-critic                           -> brief: --points is for retro-critic only, not <role>
```

A refused call also left an earlier brief byte for byte as it was.

- CRLF file with a byte-order mark: exit 0; `cat -A` of the section shows no `^M`, no BOM; trailing spaces and a tab kept; 0 CR bytes in the brief.
- Relative path with a file of that name in both the planning folder and the working folder: the planning folder's was taken. Working folder only: found. Absolute path: found. Run from a subfolder: the planning folder's file found.

## 3. The defect at the base (base 0abd6260) - PASS

```text
chantier brief retro-critic --batch batch-01            -> rc=0; "=== points" sections: 0; mentions of the first point: 0; no "planning folder:" line
chantier brief retro-critic --points 4-batch/retro-points.md ... -> chantier: error: unrecognized arguments: --points (rc=2)
chantier brief retro-critic 4-batch/retro-points.md ...  -> brief: retro-critic has no unit: give none (rc=2)
```

(with the points file present in `4-batch/`)

## 4. The new tests fail on the base's code - PASS

Detached worktree of 0abd6260 with the head's `test_brief_points.py`, `batch_helpers.py`, `test_brief.py`, `test_brief_bytes.py` copied in:

```text
uv run --locked python -m pytest test_brief_points.py test_brief.py test_brief_bytes.py
9 failed, 63 passed in 44.89s
FAILED test_brief_points.py::...numbers_the_points_of_its_file_or_refuses[claude|copilot|t3code]   (unrecognized arguments: --points)
FAILED test_brief.py (5 tests), test_brief_bytes.py::...[retro-critic]
```

At the head (the same three files and `test_card_homes.py`): `110 passed in 44.19s`.

Brief size of the retro critic as that test counts it: 2762 bytes at the base, 2847 at the head (+85); the figure went from 2800 to 2900.

## 5. Texts followed as written (df020da) - PASS

- `help retro-critic`: points written to `4-batch/retro-points.md`, then `brief retro-critic --points <that file> --batch <batch>`: run exactly so in claim 1, exit 0. "never your argument, ranking or preference" is kept.
- A `retro draft` block with filled points and its markers, then a release's `- [project] ... (release)` line: accepted, numbered 1 and 2.
- `help retro-route` (another list, no batch open): `brief retro-critic --points <own file>`: exit 0, brief under `.../none/`; the brief still holds the points after the file is removed.
- `host start-retro-critic` on claude, copilot, t3code: each prints `$CHANTIER brief retro-critic --points <file>`; marks and start means unchanged in the diff.
- `retro.md` (topic): draft points go to the points file first, `4-batch/retro.md` gets the kept points after the critic.
- `close --yes` on the scratch batch removed `4-batch/retro-points.md` (only the three state folders and `.`, `..` remain).
- `git diff 0abd6260 HEAD --stat -- skills/chantier/references/retro-critic.md hooks types`: empty (criteria and verdict form untouched; no `just mod` owed).
- `AGENTS.md`'s `brief` paragraph names the points file.

## 6. Eval kit (df020da) - PASS

- `work/gates/prepush-eval-dry-run-df020da.log` (first line the head's SHA): `ok audit-cos-prompt: the retro critic's brief passes [J1] and [J2] ...`, `dry run: 34 of 34 cases as expected`.
- `quiz.brief_boot("retro-critic")`, with `quiz.ROOT` pointed at a scratch project (no model call): booted; the brief held `1. [chantier] a staged point`.

## 7. Gates and CI - PASS (cited, not re-run)

- Long gate: `work/gates/20261203-093923.log`: `gate CR-567 branch chantier/batch-33/cr-567-... head df020dad3e865c126cbf4835ac9b3eeb245f2c4c`, `result: pass at df020dad...`.
- `work/gates/prepush-just-check-df020da-bash.log`: `3593 passed, 39 skipped`. (The earlier PowerShell log has 2 colour tests of `test_live_ready.py` failing under `NO_COLOR`; not touched by this diff.)
- `gh pr checks 554`: just check (ubuntu, macos, windows), just eval-dry-run (ubuntu), just scenario (ubuntu): pass.

## 8. PR description (df020da) - PASS

- Posted body against `work/pr-body.md`: they differ only in the CI box (posted `[ ] CI green at df020da`, file `[x]`; CI is green) and a trailing blank line.
- Sections and fold are well formed; no image; no user name or home path; each claimed change is in `git diff 0abd6260 HEAD` (17 files) and each delivered change is mentioned.
- "400-line limit": `test_brief.py` 400 lines at base and head, `commands/brief.py` 395 at base, 399 at head.
- Review box `approved at df020da`: `log CR-567` has `r2 approved at 0abd6260..., committed as df020dad...`.
- Known gap (`retro draft` still offers `retro.md`) is true: its `next:` line says ``retro draft --write --epoch 0` appends this block to 4-batch/retro.md``.
- Finding 5 is in `evals/results/real-foreman-2026-12-03-run7.md` at line 122.

## 9. Description pass after the re-post (df020da) - PASS

Claims 1 to 7 are carried from df020da: the head has not moved; nothing there was re-run. This pass replaces claim 8's first bullet.

- `gh pr view 554 --json headRefOid,body`: head `df020dad3e865c126cbf4835ac9b3eeb245f2c4c`; the body equals `work/pr-body.md` but for one trailing blank line.
- GraphQL `userContentEdits`, last edit (2026-12-03T09:25:36Z) against the one before: only the points sample and the refusal in Deliverables, one Known gaps bullet (no real critic has judged), and the Test plan boxes.
- Points sample and refusal line: the same text as `verifier/evidence/after.md` (claims 1 and 2), with the head's SHA.
- Test plan: "9 fail on `0abd626`" = claim 4; gate figures = claim 7 and `prepush-eval-dry-run-df020da.log`; "Evidence" = `before.md`, `after.md`; `before-after.md` names no pair as not captured; CI box: `gh pr checks 554` all five checks pass.
- New Known gaps bullet: agrees with "Not proved" below; a new real eval is out of the specification's scope.
- Rendered (`body_html`): sections, mermaid, table, task list and fold well formed; no image, no user name or home path, no `STALE` or `UNVERIFIED` mark.
- The three "For the Driver" points of the earlier judgment on the body are done.

## Not proved

- A real critic judging the numbered points (no model run).
- Linux and macOS were not run by me: the CI checks above.

## For the Driver (none changes the verdict)

- The specification asks for the `=== points` section and the no-`--points` refusal in the PR: not in the body yet. Text with paths replaced: `verifier/evidence/after.md`.
- The boxes "New or changed tests (they fail on the previous code)" (claim 4), "Evidence" and "Verified" can now be filled; re-post the body so the CI box shows.
- `retro draft`'s whole printed output is not a points file (its header lines are refused, loudly); only its block between the markers is.

VERIFIED
