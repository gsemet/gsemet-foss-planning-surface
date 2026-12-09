# CR-588 verification

Head: a47bae167643c89dca910a2f0f38e090fefff9ca

Command: `git rev-parse HEAD` in the worktree. Output: `a47bae167643c89dca910a2f0f38e090fefff9ca`; `git status --short` printed nothing, at the start and at the end.
PR 595 `headRefOid` is the same SHA. Base: `7fc12a6de38de19adc96392c1698c07a2addc6c2` (`git merge-base HEAD <base branch>` and the forge's ref of the base branch agree).
Every claim below was judged at a47bae1. "BASE..HEAD" is `chantier/batch-34/cr-587-leave-the-eval-dry-run-to-the-driver-s-p...HEAD`.

## 1. Forge check list at the head: all eight jobs pass

Command: `gh pr checks 595`, and `gh api repos/gsemet/chantier/actions/runs/48193559232` (`head_sha` a47bae167643c89dca910a2f0f38e090fefff9ca, event `pull_request`, conclusion `success`).

| job | result | duration |
| --- | --- | --- |
| just check (ubuntu-latest) | pass | 6m38s |
| just check (macos-latest, 1/2) | pass | 12m28s |
| just check (macos-latest, 2/2) | pass | 15m8s |
| just check (windows-latest, 1/2) | pass | 11m2s |
| just check (windows-latest, 2/2) | pass | 16m12s |
| just scenario (ubuntu-latest) | pass | 7m57s |
| just eval-dry-run (ubuntu-latest) | pass | 2m36s |
| just eval-dry-run (windows-latest) | pass | 9m23s |

PASS. The Windows dry run is not the longest job of the run, so no Known gap is owed for its duration.

Job logs, `gh api --allow-escape-sequences repos/gsemet/chantier/actions/jobs/<id>/logs`:
- Windows (147927334728, image windows-2025-vs2026): `Resolved 7 packages`, `No lockfile changes detected`, `(took 529 s)`, `dry run: 35 of 35 cases as expected`, 35 `ok` lines, no `FAIL`, `skip` or error line.
- Ubuntu (147927334274): `(took 143 s)`, `dry run: 35 of 35 cases as expected`, 35 `ok` lines.

Branch protection unchanged: `gh api .../branches/main/protection/required_status_checks` answers `Required status checks not enabled (HTTP 404)`; `gh api .../rulesets` answers `[]`.

## 2. ci.yml holds both dry-run jobs with the same work steps

Command: `uv run --no-project --with pyyaml python -B work/verifier/ci_cmp.py` in the worktree.

```
jobs base: ['check', 'scenario', 'eval-dry-run']
jobs head: ['check', 'scenario', 'eval-dry-run', 'eval-dry-run-windows']
events: {'push': {'branches': ['main']}, 'pull_request': None} | same as base: True
top-level keys other than jobs same: True
every base job unchanged: True
just eval-dry-run (ubuntu-latest) | runs-on ubuntu-latest | keys ['name', 'runs-on', 'steps'] | continue-on-error anywhere: False
just eval-dry-run (windows-latest) | runs-on windows-latest | keys ['name', 'runs-on', 'steps'] | continue-on-error anywhere: False
both dry-run jobs have identical steps: True
```

Steps of both: checkout, setup-uv, setup-just, git identity, `uv lock --refresh --dry-run --directory evals/kit/sandbox`, `just eval-dry-run`. PASS.
No file of `evals/` is in the diff (`git diff --stat BASE..HEAD`), so no case was skipped or removed for Windows.

## 3. The shipped files read as the specification's "Changes" says

Command: `git diff BASE..HEAD`, read whole (10 files, 52 insertions, 27 deletions).

- `AGENTS.md`: the PR's CI is the pre-push gate; the Driver still rebases and runs neither command before the first push; the stand-in jobs, shards and both dry runs, read at the pushed head, macOS never fails the run; a red one of the CR is a round. First bullet: the Driver does not run `just check` for a CR with a PR; work with no PR is checked locally; worker clause, outside-a-batch clause and the three systems stay. The empty-cache exception is named. Only these two bullets change, so the long gate, `just mod` and merge rules are unchanged.
- `cr-driver.md`: exception `(rules making CI the pre-push gate: only those still asked)`; the second half (exempt CR) is unchanged.
- `cr-ship.md`: exception: no such run and no note for it; a pre-push check still named is run and noted. `rebase`, long gate, push, draft PR, `ship`, CI, `verifier` stay.
- `init-checks.md`: the fast gate is still declared; the exception covers only the second moment.
- `verifier.md`: cites the check list at the head, and any pre-push run's note and log, naming the SHA.
- `pr-template.md`: the box is never deleted; holds only local runs, else "None: the PR's CI is the pre-push gate"; CI results stay in the "CI green at" box; default text kept first.
- `docs/gates.md`: the exception, in the fast-gate bullet.
- `CONTRIBUTING.md` (lines 286-377): `just check` and `check-changed` lines no longer ask a local run before a CR's PR; dry run in a batch is CI alone on ubuntu and Windows, single cases still allowed to Coder and Verifier; protected `main` names the dry run on Linux and Windows and keeps the shard words; the CI-job empty-cache rule (lines 346-361) stays.
- Untouched: `git diff BASE..HEAD --name-only | grep -E "agents/|roles.yaml|/src/|evals/README"` prints nothing (exit 1).
- No added line under `skills/chantier/references` names a command of this project: `git diff ... | grep -E "^\+[^+]" | grep -c -E "just |eval-dry-run|chantier/chantier"` prints `0`.

PASS.

## 4. Search: nothing still asks the Driver for a pre-push or hand-back run

Command: `git grep -n -i -E "just check|first push|before any PR|before (a|the) (CR's )?PR|eval[- ]dry[- ]run|pre-push" HEAD -- <the eight files and ci.yml>`.

- No hit for "before any PR".
- Hits that ask a run before the push: the shipped defaults (`cr-driver.md:10`, `cr-ship.md:6-7`, `init-checks.md:3-4`, `docs/gates.md:9-12,32`), each with its exception or the project's own opt-in; `CONTRIBUTING.md:341` ("Outside a batch").
- For this project's Driver: `AGENTS.md:10-11` says neither is run; the only run left is the empty-cache run (`AGENTS.md:14-16`, `CONTRIBUTING.md:342-344,356-358`), the specified exception.
- Hand-back: `AGENTS.md:7-8`: the Driver does not run `just check` for a CR with a PR.
- `CONTRIBUTING.md:471` is the release procedure, out of scope. Long-gate lines are unchanged rules.

Wider search of the other tracked files found no sentence contradicting these. PASS.

## 5. The cr-driver and verifier briefs built from the worktree carry the new wording

Command (in the worktree): `uv run --locked --group dev pytest -q -s -p no:cacheprovider --basetemp=<CR folder>/work/scratch/b skills/chantier/scripts/cli/tests/test_brief_bytes.py -k "(cr-driver or verifier) and starts_with"`. The test runs the `brief` command on a scratch git repository with a batch of its own. `chantier.__file__` resolves under the worktree.

Output: `brief-bytes role=cr-driver bytes=8300`, `brief-bytes role=verifier bytes=6399`, `2 passed, 18 deselected`.

Then `grep` of the two generated files:
- `.../briefs/proj/batch-01/CR-101-cr-driver.md:10`: `before the first push, fast gate and pre-push checks at the rebased committed head (rules making CI the pre-push gate: only those still asked);`
- `.../briefs/proj/batch-01/CR-101-verifier.md:14`: ``Cite the forge's check list at the head, and any pre-push run's `before first push at <sha7>: <command>: pass` note and log (these only excepted from "not proof"), naming the SHA it ran at.``

`uv run --no-sync --project <worktree> chantier help cr-ship init-checks` prints both new exceptions.
The live batch's briefs were not written by me. The scratch folder was removed. PASS.

## 6. The two size tests pass in the worktree

Command: `uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_help_topics.py skills/chantier/scripts/cli/tests/test_brief_bytes.py`.
Output: `42 passed in 24.53s`. No brief figure rose (`test_brief_bytes.py` is not in the diff); the two topic figures rose (`cr-ship` 3388 to 3565, `init-checks` 1598 to 1646). In CI, the `check` jobs of claim 1 pass. PASS.

## 7. Matrix, read from the cards' text

| rules | before the first push | Verifier cites | "Local gates" box | result |
| --- | --- | --- | --- | --- |
| say nothing | `cr-ship.md:7`: "run the project's fast gate and any pre-push check its rules name"; `cr-driver.md:10` same | `verifier.md:14`: check list, and the pre-push run's note and log | `pr-template.md:105`: "the commands run and their results" | PASS |
| CI is the pre-push gate | `cr-driver.md:10`: "only those still asked"; `cr-ship.md:7`: "no such run and no note for it; a pre-push check they still name is run and noted so" | `verifier.md:14`: check list; "any pre-push run's" note, so only for a run that exists | `pr-template.md:105`: "only what did run locally at that SHA ..., else \"None: the PR's CI is the pre-push gate\"" | PASS |

Commands: the `git grep` of claim 4 and the diff of claim 3.

## 8. The Driver's pre-push runs (cited, not rerun)

This CR follows the rules of `main`, so its Driver owed them. Source: `chantier log CR-588`:
- `2026-12-09T00:09:47Z ... before first push at a47bae1: just check: pass`
- `2026-12-09T00:09:48Z ... before first push at a47bae1: empty-cache uv lock --refresh --dry-run and just eval-dry-run (35 of 35 cases): pass`

Logs:
- `work/gates/check-a47bae1.log`: ruff, mypy `Success: no issues found in 618 source files`, lock, biome, `3865 passed, 39 skipped in 256.73s`, release notes ok.
- `work/gates/empty-cache-a47bae1.log`: `Resolved 7 packages in 298ms`, `No lockfile changes detected`, 35 `ok` lines, `(took 387 s)`, `dry run: 35 of 35 cases as expected`.

Times agree: commit a47bae16 00:58:31+01:00, logs written 01:03 and 01:09, push event 00:10:09Z (01:10:09+01:00).
Limit: neither log prints the SHA or `UV_CACHE_DIR`; the SHA and the empty cache rest on the Driver's note, which the card admits for these runs. PASS.

## 9. The PR description

Command: `gh pr view 595 --json body,title,headRefOid,baseRefName,isDraft`, read whole; head a47bae1, draft.

- Sections, fold, table and code block are well formed in the source; no image; no `STALE` or `UNVERIFIED` mark.
- Summary, Deliverables (job, matrix, this repository's rules, the one run left), Changes: match the diff (claims 2, 3, 7). All ten changed files are covered.
- "no CLI code": no `/src/` file in the diff. "A plain git revert restores": the diff is CI, prose and two test figures, with no stored state or data migration (read from the diff, no revert was run).
- "size limits not raised" for the two briefs, "raised" for two help texts: claim 6.
- Local gates numbers and quoted output: claim 8. CI box and durations: claim 1.
- Review box `approved at a47bae1`: the log holds `r2 approved at 1f86b9f0..., committed as a47bae16`.
- Known gaps: the late-red price and unmeasured gain are in the specification; no `scenario` log is in `work/gates/`, so the Windows run is rightly listed as not made.
- Role names: "Driver" appears as the product term of a change to that role.
- Boxes "Evidence: before/after" and "Verified at" are unchecked with their `<sha7>` placeholders: no claim is made by them. For the Driver at closing: fill the Evidence line or say why there is none, and tick "Verified at" with its SHA.

PASS.

## Not claimed

- The local Windows long gate `chantier gate CR-588 scenario` was not run, by me or, per `work/gates/`, by the Driver. The long gate cited is the pipeline's `just scenario (ubuntu-latest)` job, pass at a47bae1 (claim 1). Whether this CR owes the Windows run as a stack top is not judged here.
- `just check` and `just eval-dry-run` were not rerun by me.
- The gain (15 min, 1.7 min) is not proved, as the specification says.
- `evals/README.md` "Changing the kit" still quotes only the ubuntu job as a kit change's proof; the specification leaves that file unchanged.
- One refusal during this pass: writing a probe script to the session scratchpad was refused (`is a script in the scratchpad, and a script is CR work; write it in a folder this agent may write in`). It was written in `work/verifier/ci_cmp.py` instead.
- No background task was started.

## 10. Description pass after the two boxes were filled (judged at a47bae1)

This pass judged only the posted description of PR 595. Claims 1 to 9 are carried from a47bae1: same head and same base, nothing rerun. Claim 9's last bullet (two unchecked boxes) is replaced by this claim.

- Head and base: `git rev-parse HEAD` and `gh pr view 595 --json headRefOid` both give `a47bae167643c89dca910a2f0f38e090fefff9ca`; `git status --short` prints nothing; `gh api .../git/ref/heads/<base branch> --jq .object.sha` gives `7fc12a6de38de19adc96392c1698c07a2addc6c2`.
- Only two lines changed since claim 9: `gh api graphql` `userContentEdits` of PR 595, the edit of 00:33:08Z against the one of 00:28:55Z: `- [ ] Evidence: before at <sha7>, after at <sha7>` and `- [ ] Verified at <sha7>` are now ticked and filled; the rest reads the same.
- Posted text equals the draft: `gh pr view 595 --json body --jq .body | diff --strip-trailing-cr - work/pr-body.md` differs by one trailing empty line only.
- Evidence box: `before at 7fc12a6` is the base above. "diff read file by file": claim 3. "the two dry-run jobs have identical steps": claim 2. "instruction texts built from the new files carry the exception": claim 5; `git diff 7fc12a6...HEAD -- .../cr-driver.md .../verifier.md` shows the Driver's text states it ("rules making CI the pre-push gate: only those still asked") and the Verifier's asks a note only of "any pre-push run". "the two size tests pass": claim 6. No image or before/after pair is claimed (`work/verifier/evidence/` is empty).
- "Verified at a47bae1": `chantier log CR-588`: `2026-12-09T00:32:49Z driver verdict result=VERIFIED head=a47bae167643c89dca910a2f0f38e090fefff9ca base=7fc12a6...`.
- CI box still true: `gh pr checks 595` lists the same eight jobs, all pass, ubuntu dry run 2m36s, Windows 9m23s.
- No `STALE` or `UNVERIFIED` mark; Known gaps keeps its three bullets; `ls work/gates` still holds no `scenario` log.

PASS.

VERIFIED
