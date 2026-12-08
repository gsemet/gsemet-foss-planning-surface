# CR-587 verification

Head: 1f9e568ec1066ee3b15917b713e51d18c92372fa

All claims below were judged at `1f9e568` unless a claim says otherwise.
`W` = `C:/Users/gaeta/Projets/chantier.worktrees/batch-34-CR-587`.
`B` = `chantier/batch-34/cr-586-workers-test-what-they-changed-the-whole` (`5d6df653`).

## 0. Head

- `git -C W rev-parse HEAD` -> `1f9e568ec1066ee3b15917b713e51d18c92372fa`; `git -C W status --porcelain` -> empty.
- `gh pr view 589 --json headRefOid,baseRefName` -> head `1f9e568...`, base `B`.

## 1. The three cards hold the rule, as shipped (SHA 1f9e568)

Command: search for `rules ask only of the Driver` in `W/skills/chantier/references`, then each card read whole.

- `coder.md:26`: "A check the rules ask only of the Driver before the first push, or of CI, is not yours to run (no `Gate:` line), even if the spec, round note or evidence plan lists it; ..." It follows the "One `Gate:` line per gate run" sentence.
- `inspector.md:8`: same rule, "...its missing run or record is not blocking." The `just mod` bullet (line 9) keeps its meaning.
- `verifier.md:14`: same rule, "(not the long gate)", "Cite the Driver's `before first push at <sha7>: <command>: pass` note, its log and the forge's check list (an exception to "not proof", for these only), naming the SHA it ran at." It follows the "Cite the gate pass by its log's first line" sentence.
- No card names a command of this project (the rule lines above hold no `just` or `dry_run`).
- The rest of the three cards' diff (`git -C W diff B..HEAD`) was read sentence by sentence: tightened wording only, no rule dropped or changed.

## 2. No change to AGENTS.md, ci.yml, cr-driver.md, cr-ship.md or the agent files (SHA 1f9e568)

- `git diff --stat B..HEAD` -> 5 files: `CONTRIBUTING.md`, `evals/README.md`, `references/coder.md`, `inspector.md`, `verifier.md` (36 insertions, 27 deletions).
- `git diff --exit-code B..HEAD -- AGENTS.md .github/workflows/ci.yml skills/chantier/references/cr-driver.md skills/chantier/references/topics/cr-ship.md agents com.github.copilot` -> exit 0, no output (the paths exist).

## 3. The briefs carry the rule (SHA 1f9e568)

Command, for each of coder, inspector, verifier: `uv run --no-sync --project W chantier --project <surface>/projects/chantier brief <role> CR-587 --batch batch-34` (exit 0), then a search in `<surface>/.git/chantier/briefs/chantier/batch-34/CR-587-<role>.md`.

- `CR-587-coder.md:26`, `CR-587-inspector.md:8`, `CR-587-verifier.md:14` hold the rule lines of claim 1.
- Side effect: these three generated brief files now hold the head's cards.

## 4. test_brief_bytes.py passes, figures unchanged (SHA 1f9e568)

- In `W`: `uv run --no-sync python -m pytest skills/chantier/scripts/cli/tests/test_brief_bytes.py -v -p no:cacheprovider` -> `20 passed in 37.99s`, coder, inspector and verifier among them.
- `git diff --exit-code B..HEAD -- .../tests/test_brief_bytes.py` -> exit 0; the file holds coder `4_200`, inspector `4_500`, verifier `6_400`.

## 5. CONTRIBUTING.md and evals/README.md read as specified (SHA 1f9e568)

Command: both sections read whole.

- `CONTRIBUTING.md:338-343`: the kit and CLI `src/` sentences stand, "a cards-only change does not owe it" stands, then "In a batch, the CR's Driver runs it before the first push, and CI runs it; the Coder, the Inspector and the Verifier do not. On a CR that changes the kit or adds a case, the Coder and the Verifier may run single cases (`evals/kit/dry_run.py --case <name>`)."
- `CONTRIBUTING.md:354-356`: the output stays the Verifier's evidence for other jobs; for `eval-dry-run` the Driver does the empty-cache run before the push, output kept and quoted in the PR body.
- `evals/README.md:643-644`: the proof quoted in the PR body is CI's `just eval-dry-run (ubuntu-latest)` job at the pushed head.
- `evals/README.md:645-650`: for the `eval-dry-run` job's steps the Driver runs them with the empty cache before the push, "a proof of its own, beside the CI job of the bullet above".
- The command named exists: search for `--case` in `evals/kit/dry_run.py` -> line 2892 `parser.add_argument("--case", choices=CASES, help="one case only, after the steps it needs")`.

## 6. No sentence left asks one of the three workers to run the whole dry run (SHA 1f9e568)

- Search for `eval-dry-run|dry[ _-]run|dry_run` in `CONTRIBUTING.md`, `evals/README.md`, `AGENTS.md`, `skills/chantier/references/**`, `agents/`, `com.github.copilot/agents/`, `docs/*.md`, `chantier.yaml`, `scenario/README.md`, `justfile`: every hit read. The hits that ask for a run are `AGENTS.md:10` (the Driver), `CONTRIBUTING.md:339-343` and `evals/README.md:643-649` (claim 5). The others describe the kit, a recipe, or an unrelated `--dry-run` or `dry_run`. None asks a Coder, Inspector or Verifier for the whole run.

## 7. coder.md and verifier.md allow a single case, inspector.md does not (SHA 1f9e568)

- Search for `single case` in `W/skills/chantier/references` -> two hits only: `coder.md:26` and `verifier.md:14`, both "when the CR changes what it checks or adds a case". No hit in `inspector.md`.

## 8. just check passes (run at 1f9e568 by the Driver, cited, not rerun)

- Log `work/gates/just-check-1f9e568.log`, first line `uvx ruff@0.17.5 format --check skills scripts` (a direct run: the SHA is in the file name and the note, not in the first line); `Success: no issues found in 618 source files`; end `3865 passed, 39 skipped in 541.75s (0:09:01)` and `release-notes: ... ok`. Search for `FAILED|Error:|^error|recipe .* failed` -> no hit.
- `log CR-587`: `2026-12-08T22:39:51Z driver note note=before first push at 1f9e568: just check: pass`. The log file's time (23:39:45+01:00) agrees; the commit is from 22:30:21Z.
- `handoff CR-587` shows the same log as the last gate log.

## 9. Not run, not owed

- `just eval-dry-run`: not run here; the diff is cards and documents only (claim 2), which `AGENTS.md:10` says does not owe it. CI's job at this head: `just eval-dry-run (ubuntu-latest): COMPLETED SUCCESS` (`gh pr view 589 --json statusCheckRollup`, 22:43:36Z, run 48178862436).
- No new test: the diff holds no test file (claim 2).
- No host matrix, no visual change.

## 10. Not judged here: CI and the long gate

- At 22:43:36Z, at `1f9e568`: `just scenario (ubuntu-latest)` and `just check` (ubuntu, macos, windows) were `IN_PROGRESS`. They are not proved green by this note; the Driver watches them. The long gate was not run locally (the Driver's order: the long gate is CI's job).
- For the Driver: `gh pr list` shows #589 on top of #587 (CR-586). If CR-587 is the top of its stack, `AGENTS.md` ("Windows coverage") also asks a local `gate CR-587 scenario` before the PR is called ready to merge.

## 11. PR description (work/pr-body.md and the body posted on #589)

- The posted body and `work/pr-body.md` differ in one place: the local file adds the Known gaps bullet "The end-to-end `scenario` run was not run on Windows for this change; CI runs it on Linux." That bullet is true at this head (`handoff`: long gate unchecked). It is not posted yet.
- Deliverables table and Changes match the diff (claims 1, 5, 7); Driver and CI "as before" matches claim 2.
- "Instructions and documentation only, no code": claim 2. One commit over `B`, so a revert restores the base.
- Autonomous decisions match `02-answers.md` point 3; "no limit is raised": claim 4.
- "Local gates at 1f9e568 ... 3865 passed, 39 skipped": claim 8. "eval-dry-run not owed": claim 9.
- Review box "approved at `1f9e568` (carried from `58c3cb4`...)": `log CR-587` has `r2 inspector approved at 58c3cb41...` and `r2 approved at 58c3cb41..., committed as 746930a3, rebased to 1f9e568 ... (patch unchanged)`. `git show 746930a3 | git patch-id --stable` and the same for `1f9e568e` both give `105ecc1ab2b8483a6f06bdc148230aa836a06f2e`; the parent of `746930a3` is `58c3cb41`.
- No image, no `UNVERIFIED` or `STALE` mark. The Evidence, Verified and CI boxes are unchecked, left to the Driver.

No background task or server was started.

VERIFIED
