# CR-587 verification

Head: cf4a429c31ee5a3467d73788f8b74c0c4ba0bc40

Description pass at `cf4a429`. Claims 1 to 9 were judged at `1f9e568` and are carried; claims 0, 10 and 11 were judged at `cf4a429`.
`W` = `C:/Users/gaeta/Projets/chantier.worktrees/batch-34-CR-587`.
`B` = the base at `1f9e568`, `5d6df653` (branch of CR-586); the base at `cf4a429` is `origin/main`, `99d463eb`.

Carry reason, for every claim marked "carried" below (proved in claim 0): the tree of `cf4a429` is the tree of `1f9e568`, and the tree of its base is the tree of `5d6df653`.

## 0. Head and carry (SHA cf4a429)

- `git -C W rev-parse HEAD origin/main` -> `cf4a429c31ee5a3467d73788f8b74c0c4ba0bc40`, `99d463ebf37c3118f08e0aebf7eef09e6cbe1448`; `git -C W status --porcelain` -> empty.
- `gh pr view 589 --json headRefOid,baseRefName,commits` -> head `cf4a429...`, base `main`, one commit.
- `git -C W rev-parse 1f9e568^{tree} cf4a429^{tree}` -> `eb2d269823beb572e446170ceb6b41cccb7d8dd6` twice.
- `git -C W rev-parse 5d6df653^{tree} 99d463eb^{tree}` -> `9c0d6f579c51bc8a469e32837a6f6ed6c3ff6e22` twice.
- `git -C W range-diff 1f9e568~1..1f9e568 cf4a429~1..cf4a429` -> `1: 1f9e568e = 1: cf4a429c`.
- `git diff --stat origin/main...HEAD` -> the same 5 files, 36 insertions, 27 deletions.

## 1. The three cards hold the rule, as shipped (SHA 1f9e568; carried from 1f9e568: identical tree and base tree)

Command: search for `rules ask only of the Driver` in `W/skills/chantier/references`, then each card read whole.

- `coder.md:26`: "A check the rules ask only of the Driver before the first push, or of CI, is not yours to run (no `Gate:` line), even if the spec, round note or evidence plan lists it; ..." It follows the "One `Gate:` line per gate run" sentence.
- `inspector.md:8`: same rule, "...its missing run or record is not blocking." The `just mod` bullet (line 9) keeps its meaning.
- `verifier.md:14`: same rule, "(not the long gate)", "Cite the Driver's `before first push at <sha7>: <command>: pass` note, its log and the forge's check list (an exception to "not proof", for these only), naming the SHA it ran at." It follows the "Cite the gate pass by its log's first line" sentence.
- No card names a command of this project (the rule lines above hold no `just` or `dry_run`).
- The rest of the three cards' diff (`git -C W diff B..HEAD`) was read sentence by sentence: tightened wording only, no rule dropped or changed.

## 2. No change to AGENTS.md, ci.yml, cr-driver.md, cr-ship.md or the agent files (SHA 1f9e568; carried from 1f9e568: identical tree and base tree)

- `git diff --stat B..HEAD` -> 5 files: `CONTRIBUTING.md`, `evals/README.md`, `references/coder.md`, `inspector.md`, `verifier.md` (36 insertions, 27 deletions).
- `git diff --exit-code B..HEAD -- AGENTS.md .github/workflows/ci.yml skills/chantier/references/cr-driver.md skills/chantier/references/topics/cr-ship.md agents com.github.copilot` -> exit 0, no output (the paths exist).

## 3. The briefs carry the rule (SHA 1f9e568; carried from 1f9e568: identical tree)

Command, for each of coder, inspector, verifier: `uv run --no-sync --project W chantier --project <surface>/projects/chantier brief <role> CR-587 --batch batch-34` (exit 0), then a search in `<surface>/.git/chantier/briefs/chantier/batch-34/CR-587-<role>.md`.

- `CR-587-coder.md:26`, `CR-587-inspector.md:8`, `CR-587-verifier.md:14` held the rule lines of claim 1.
- Brief files are overwritten at each `brief` run: the verifier brief of this description pass was written from the main checkout's cards, which do not hold the change before the merge.

## 4. test_brief_bytes.py passes, figures unchanged (SHA 1f9e568; carried from 1f9e568: identical tree)

- In `W`: `uv run --no-sync python -m pytest skills/chantier/scripts/cli/tests/test_brief_bytes.py -v -p no:cacheprovider` -> `20 passed in 37.99s`, coder, inspector and verifier among them.
- `git diff --exit-code B..HEAD -- .../tests/test_brief_bytes.py` -> exit 0; the file holds coder `4_200`, inspector `4_500`, verifier `6_400`.

## 5. CONTRIBUTING.md and evals/README.md read as specified (SHA 1f9e568; carried from 1f9e568: identical tree)

Command: both sections read whole.

- `CONTRIBUTING.md:338-343`: the kit and CLI `src/` sentences stand, "a cards-only change does not owe it" stands, then "In a batch, the CR's Driver runs it before the first push, and CI runs it; the Coder, the Inspector and the Verifier do not. On a CR that changes the kit or adds a case, the Coder and the Verifier may run single cases (`evals/kit/dry_run.py --case <name>`)."
- `CONTRIBUTING.md:354-356`: the output stays the Verifier's evidence for other jobs; for `eval-dry-run` the Driver does the empty-cache run before the push, output kept and quoted in the PR body.
- `evals/README.md:643-644`: the proof quoted in the PR body is CI's `just eval-dry-run (ubuntu-latest)` job at the pushed head.
- `evals/README.md:645-650`: for the `eval-dry-run` job's steps the Driver runs them with the empty cache before the push, "a proof of its own, beside the CI job of the bullet above".
- The command named exists: search for `--case` in `evals/kit/dry_run.py` -> line 2892 `parser.add_argument("--case", choices=CASES, help="one case only, after the steps it needs")`.

## 6. No sentence left asks one of the three workers to run the whole dry run (SHA 1f9e568; carried from 1f9e568: identical tree)

- Search for `eval-dry-run|dry[ _-]run|dry_run` in `CONTRIBUTING.md`, `evals/README.md`, `AGENTS.md`, `skills/chantier/references/**`, `agents/`, `com.github.copilot/agents/`, `docs/*.md`, `chantier.yaml`, `scenario/README.md`, `justfile`: every hit read. The hits that ask for a run are `AGENTS.md:10` (the Driver), `CONTRIBUTING.md:339-343` and `evals/README.md:643-649` (claim 5). The others describe the kit, a recipe, or an unrelated `--dry-run` or `dry_run`. None asks a Coder, Inspector or Verifier for the whole run.

## 7. coder.md and verifier.md allow a single case, inspector.md does not (SHA 1f9e568; carried from 1f9e568: identical tree)

- Search for `single case` in `W/skills/chantier/references` -> two hits only: `coder.md:26` and `verifier.md:14`, both "when the CR changes what it checks or adds a case". No hit in `inspector.md`.

## 8. just check passes (run at 1f9e568 by the Driver, cited, not rerun; carried from 1f9e568: identical tree)

- Log `work/gates/just-check-1f9e568.log`, first line `uvx ruff@0.17.5 format --check skills scripts` (a direct run: the SHA is in the file name and the note, not in the first line); `Success: no issues found in 618 source files`; end `3865 passed, 39 skipped in 541.75s (0:09:01)` and `release-notes: ... ok`. Search for `FAILED|Error:|^error|recipe .* failed` -> no hit.
- `log CR-587`: `2026-12-08T22:39:51Z driver note note=before first push at 1f9e568: just check: pass`. The log file's time (23:39:45+01:00) agrees; the commit is from 22:30:21Z.
- `handoff CR-587` shows the same log as the last gate log.

## 9. Not run, not owed (SHA 1f9e568; carried from 1f9e568: identical tree)

- `just eval-dry-run`: not run here; the diff is cards and documents only (claim 2), which `AGENTS.md:10` says does not owe it. CI's job: claim 10.
- No new test: the diff holds no test file (claim 2).
- No host matrix, no visual change.

## 10. CI and the long gate (SHA cf4a429)

- `gh pr checks 589` -> 5 of 5 `pass`: `just check` (ubuntu, macos, windows), `just eval-dry-run (ubuntu-latest)`, `just scenario (ubuntu-latest)`.
- `gh run view 48184707277 --json headSha,conclusion,status` -> `cf4a429c31ee5a3467d73788f8b74c0c4ba0bc40`, `success`, `completed`.
- The long gate was not run locally: `handoff CR-587` -> `[ ] long gate passed`, and `log CR-587` holds no gate pass.
- For the Driver: if CR-587 is the top of its stack or of its part, `AGENTS.md` ("Windows coverage") asks a local `gate CR-587 scenario` before the PR is called ready to merge. `gh pr list` shows #589 on base `main` with no PR on its branch. Not a claim of the description.

## 11. PR description as posted on #589 (SHA cf4a429)

- Renders: `gh api repos/gsemet/chantier/pulls/589` with the HTML accept header, field `body_html` -> headings, the role table, the `<details>` fold and the six checked boxes render; no image.
- `diff --strip-trailing-cr work/pr-body.md <posted body>` -> one trailing empty line only.
- Summary: the figures behind "several minutes" and the repeated runs are in `03-change-spec.md`, "Why" (443 s a run on Windows; Coder, Inspector, Verifier shares).
- Deliverables table, Changes: match `git diff --word-diff origin/main...HEAD`, read whole (claims 1, 5, 7); "Driver and CI as before" matches claim 2. No claimed change missing, no delivered one unmentioned.
- Blast radius: five Markdown files, one commit over `main`.
- Autonomous decisions match `02-answers.md` point 3, Human decisions point 1; "no limit is raised": claim 4.
- Known gaps: the dry-run bullets match the specification's "What this gives up" and Evidence; the Windows `scenario` bullet matches claim 10. No `UNVERIFIED` claim, no uncaptured pair, no accepted failed claim.
- Test plan: local gates and evidence "at `cf4a429` (carried from `1f9e568`)" match claims 8, 2, 3, 4 and 0; "Verified" matches `log CR-587` `carry head=cf4a429... verdict_from=1f9e568...`; "CI green at `cf4a429`" matches claim 10.
- Review box "approved at `cf4a429` (carried from `58c3cb4`...)": `log CR-587` has `r2 inspector approved at 58c3cb41...` and `r2 approved at 58c3cb41..., committed as 746930a3, rebased to 1f9e568 ... (patch unchanged)`. `git show <c> | git patch-id --stable` for `746930a3`, `1f9e568`, `cf4a429` -> `105ecc1ab2b8483a6f06bdc148230aa836a06f2e` each.
- No `STALE` mark. Role names appear only as the terms of a change to those roles.

No background task or server was started.

VERIFIED
