# Let a study end with a pull request

## Goal

Today (chantier 0.17.0) a study never has a pull request: "A study is a CR whose result is a report, never a PR" (`skills/chantier/references/concepts.md`, "Words"), and `round`, `gate`, `push`, `ship` and `handback ready` without `--no-pr` refuse a study (`core/no_pr.py` `refuse_study`). A study that should also put its report, or the tools it wrote, in the repository needs a second CR that depends on it.

After this CR, a study whose grill decided it may end with a pull request: its specification says what the PR delivers, the study Driver opens it at the end, the PR is checked as a normal CR's (green CI, an Inspector's review), and only the owner merges it. No second CR.

This CR is not itself a study: it changes the CLI and the cards, and opens a PR.

## Decisions (from `02-answers.md`)

- **study-pr-Q1**: decided at the grill. Whether a study ends with a PR is the grill's decision; the specification of that study says what the PR delivers; the study Driver opens it at the end. A study whose grill did not decide it stays as today: no PR.
- **study-pr-Q2** (what the PR may hold): left to this specification. Proposal below ("What a study's PR may hold"), to be confirmed (open question 1).
- **study-pr-Q3**: the PR is checked as a normal CR's: green CI, an Inspector's review, then the owner's merge (`order merged` on the user's word only, floor 1).
- **study-pr-Q4**: grilled enough; destination the running batch, batch-35.
- Spec critic: yes.

## Words

A **study with a PR**: a study (`kind: study`) whose specification also carries the line `pr: yes` under its title, next to `kind: study`. Every other study is a **plain study**, unchanged by this CR.

## What a study's PR may hold (proposal for Q2)

The study's specification names, in a section `## Delivered by the PR`, the repository paths the PR may add or change, each with one line saying what it is. The PR holds only:

1. **The report**, in the repository at the path that section names (for chantier, a file under `docs/` or `evals/results/`, as the project's rules place it). `04-study-report.md` in the CR's folder stays the study's result and the source of the copy; the copy may drop what the repository should not keep (scratch measures, the findings list), never add a conclusion the folder's report does not hold.
2. **The tools the study wrote and kept**: scripts, benchmarks, fixtures, measure harnesses, with the tests and the `justfile` recipe the project's rules ask for any new tool.

It never holds a change to existing behaviour: no edit of shipped code paths, cards, agent files, CI files or configuration beyond what a new tool needs to be found and run (a `justfile` recipe, a test file). A finding that wants such a change is filed as a new CR after the merge, as findings are today (`help no-pr-accept`, "Findings").

Who checks it: the Inspector, as a blocking item when the diff touches a path the section does not name, or changes existing behaviour. The CLI adds no rail for it (open question 2).

## What changes

### The specification marker and the record

- `core/no_pr.py`: a second marker beside `STUDY_LINE`, `pr: yes` in the same header (under the title, before the first `##` section), read by a function beside `says_study` (for instance `says_study_pr`). The marker counts only with `kind: study`; `pr: yes` with no `kind: study` is ignored by the marker and named by `validate` as a line with no effect.
- `core/records.py` `CrEntry`: one new field, `study_pr: bool = False`, recorded by `open` and `order add` (`commands/joining.py`, `lifecycle/stages.py` `PreparedCR`) from the specification, like `kind: study`. A study taken back (`take <cr> --note`) keeps it; the user may change it only by editing the specification before the CR joins.
- `core/no_pr.py`: `refuse_study(c)` refuses a plain study only. A study with a PR passes it. One predicate names both: `opens_pr(c)` (true for every CR but a plain study), read by every place that today tests `is_study` to mean "no branch, no PR".

### Its worktree and branch

- A study with a PR works in a worktree on its own branch, `chantier/<slug>` like any CR, made by the study Driver from the default branch's head (`git -C <main checkout> worktree add -b <branch> <path> <default branch>`), not a detached one. Its prototypes live there while it works; before the commit it restores what it changed and deletes what it added outside the paths of `## Delivered by the PR`, as the card says today for the detached worktree.
- `commands/facts.py` `_worktree_line`: for a study with a PR, the branch and its base (the default branch), and the sentence that the Driver makes it; a plain study keeps its detached line. Its workers line names the Inspector alone (no Coder, Verifier, Investigator, Debugger or Conflict resolver: the study Driver writes its own files, as today).
- `stacks.py`, `board/crs.py`, `rails.py`: a study with a PR stands in no stack's or series' chain, like any study; its base is the default branch; no CR's base is its branch. In a stack batch it is merged apart, like a CR apart (`apart`).
- `commands/driver_checks.py` line 56 and `commands/conflicts.py`: a study with a PR handed back ready counts among the CRs ready with a PR on the default branch (the conflict check pairs it; a shipped head reads it). A plain study stays out.
- `plugin_files.py` (archive in the PR): a study with a PR carries its cleaned archive in its PR when the project asks for it, as any CR; a plain study none.
- `commands/tidy.py` and the batch's end cleanup: a study with a PR is cleaned as a merged CR (its worktree and branch removed once merged and its Driver ended).

### The study Driver's end with a PR

In order, after `04-study-report.md` is written:

1. Keep only the paths of `## Delivered by the PR` in the worktree (the copy of the report, the tools), commit, `chantier push <cr> --lease <n>`.
2. Open the PR on the default branch with the project's PR template (`skills/chantier/references/pr-template.md`), the report's path named in its body.
3. `round <cr> --lease <n>` (now allowed for a study with a PR), then start an Inspector on that round, like a CR Driver; on `FIX-REQUIRED` the study Driver fixes its own files and runs a new round, within the batch's round limit.
4. `ship <cr> <pr link> --lease <n>`, then follow the PR's CI as a CR Driver does (`help ci`); a red job that is the study's is a new round.
5. `gate <cr>` when the project's long gate covers the PR (for chantier: a change to the CLI, the cards or the scenario; a PR of docs and eval kit alone needs none, per `AGENTS.md`).
6. `handback <cr> ready <pr link> --lease <n>`; the CLI refuses it while `04-study-report.md` is missing from the CR's folder (the refusal names the file and the way out: write it, or `handback <cr> blocked <reason>`).

`core/driver_steps.py` and `status/advice.py` `study_step`: `next <cr>` on a study with a PR gives these steps (report, then the PR's steps, then the hand-back), and on a plain study the two steps of today.

### The steering session and the user

- A study with a PR handed back ready is a ready CR with a PR: `judge`, `status`, the board and `ready_line.py` read it so ("ready to merge" only when the forge says mergeable, as for any CR), never `findings ready`. `judge`'s ask names the report's path in the CR's folder and its copy in the PR.
- The study reviewer ask (`help no-pr-accept`) comes before the merge ask for a study with a PR, as it comes before `order accept` for a plain study (open question 3).
- The owner's word is `order merged <cr>`: it ends merged. After it the Chief of Staff lists the report's findings and files those the user keeps, as after `order accept` today; a filed finding names the CR and `04-study-report.md` in its folder.

### The cards and the agents

- `skills/chantier/references/concepts.md`, "Words": the study sentence says a study ends findings ready then done, or, with `pr: yes` under its title, with a PR checked as a CR's and merged by the owner; the role table's `study-driver` row unchanged.
- `skills/chantier/references/study-driver.md`: one sentence for a study with a PR (its own branch instead of the detached worktree; its end is `help study-pr`), the "Never" line on commit, push and PR narrowed to a plain study. The PR's end goes in a new help topic `references/topics/study-pr.md`, listed in `topics.json` for `study-driver`, so the card's size stays under the cards' total size test (`cd0e3b22`).
- `skills/chantier/roles.yaml`, `study-driver`: `commands` gains `round`, `gate`, `push` and `ship`; `rows` gains `effort-at-start` and `write-guard` as the CR Driver's. Its `description` drops "opens no PR" for "opens a PR only when its specification asks for one".
- `agents/study-driver.md` and `com.github.copilot/agents/chantier-study-driver.agent.md`: the tools gain the CR Driver's means to start an Inspector (`Agent` on Claude Code, `agent` on Copilot); their descriptions follow `roles.yaml`; the two bodies stay identical.
- `skills/chantier/references/griller-skill.md` and `skills/chantier/references/chief-of-staff.md`: when a CR is a study, also ask whether it ends with a PR, and, on a yes, what the PR delivers (the paths, for `## Delivered by the PR`).
- `skills/chantier/references/topics/spec-writer-extras.md`: for a study whose `02-answers.md` decides a PR, and only then, put `pr: yes` under `kind: study`, and the `## Delivered by the PR` section; the plain study bullet ("opens no PR") stays for the others.
- `skills/chantier/references/inspector.md`: one line: a study's PR that touches a path its `## Delivered by the PR` does not name, or changes existing behaviour, is blocking.
- The refusal text of `refuse_study` names the plain study and the way to a PR: `refused: <cr> is a study with no PR (no "pr: yes" in its specification): its Driver hands back with handback <cr> ready <report> --no-pr`.

## Out of scope

- A Verifier on a study's PR (Q3 lists green CI and the Inspector; open question 4).
- A study with a PR in a stack's or series' chain, or a CR standing on it.
- A study with a PR that delivers changes to existing behaviour: that stays a new CR.
- Any change to a plain study's path, words or refusals but the refusal text above.
- Filing findings automatically; a CLI check of the PR's paths (open question 2).
- A Copilot or Claude Code trial of the study Driver starting an Inspector: the host rows say what is proved.

## Host and default matrix

| Host | Default (no `pr: yes`) | `pr: yes` |
| --- | --- | --- |
| Claude Code | plain study, detached worktree, no PR | own branch, PR; the study Driver starts the Inspector with `Agent` |
| Copilot | plain study, detached worktree, no PR | own branch, PR; the study Driver starts the Inspector with `agent` (row `start-generic-agent`, as proved for the CR Driver) |
| T3 Code | plain study, detached worktree, no PR | own branch, PR; the Inspector started as the CR Driver starts it on T3 Code |

## Evidence

- `skills/chantier/scripts/cli/tests/test_study.py`, parametrized over a plain study and a study with a PR (a specification with `kind: study` and, for the second, `pr: yes`):
  - `open` and `order add` record `study_pr` from the specification; `pr: yes` with no `kind: study` records nothing, and `validate` names it.
  - `round`, `push`, `ship`, `gate` and `handback ready <pr link>` refuse the plain study with the new text, and do not refuse the study with a PR for being a study.
  - `handback ready <pr link>` of a study with a PR is refused while `04-study-report.md` is missing, then accepted; the CR reads ready with a PR, not `findings ready`.
  - `brief study-driver` for each: the worktree line (detached, or the branch on the default branch), the workers line (none, or the Inspector), `next <cr>`'s steps.
  - `chain`, `next_merge` and the board's `_open_after`: a study with a PR is in no chain, its base is the default branch.
- The structure tests read the shipped files at the head under test: `roles.yaml`'s `study-driver` commands and rows, the two wrappers' identical bodies and their tools, `topics.json` listing `study-pr` for `study-driver`, and the cards' total size test.
- `just check` green; the long gate `scenario` green at the PR's head (the CR changes the CLI and the cards), and, before the PR is called ready to merge, the local `chantier gate <cr> scenario` on Windows.

## Open questions for the Chief of Staff

1. Q2's proposal: the PR holds the report's copy and the study's own new tools only, at paths the study's specification names in `## Delivered by the PR`, never a change to existing behaviour. Does the owner accept this limit?
2. Is the Inspector's judgement enough to hold a study's PR to those paths, or does the owner want a CLI check at `ship` (a refusal, or a warning line naming the files outside the paths)?
3. Does the study reviewer ask (another model reviews the whole report) also come before the merge ask of a study with a PR?
4. Q3 names green CI and the Inspector; a normal CR also has a Verifier. Does a study's PR get a Verifier too?
5. A study with `pr: yes` whose Driver finds nothing worth delivering: may it hand back `--no-pr` (findings ready, then `order accept`), with a warning that its specification asked for a PR, or must it hand back blocked for the user's word?
