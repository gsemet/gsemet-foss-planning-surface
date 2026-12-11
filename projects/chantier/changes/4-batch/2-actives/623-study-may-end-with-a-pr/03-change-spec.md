# Let a study end with a pull request

## Goal

Today (chantier 0.17.0) a study never has a pull request: "A study is a CR whose result is a report, never a PR" (`skills/chantier/references/concepts.md`, "Words"), and `round`, `gate`, `push`, `ship` and `handback ready` without `--no-pr` refuse a study (`core/no_pr.py` `refuse_study`). A study that should also put its report, or the tools it wrote, in the repository needs a second CR that depends on it.

After this CR, a study whose grill decided it may end with a pull request: its specification says what the PR delivers, the study Driver opens the PR at the end, the PR is checked as a normal CR's (an Inspector's review, the project's own review steps, a Verifier's verdict, green CI, the long gate when it covers the PR), the study reviewer reviews the report, and only the owner merges it. No second CR.

This CR is not itself a study: it changes the CLI and the cards, and opens a PR.

## Decisions (from `02-answers.md`)

- **study-pr-Q1**: decided at the grill. Whether a study ends with a PR is its grill's decision; that study's specification says what the PR delivers; the study Driver opens it at the end. A study whose grill did not decide it stays as today: no PR.
- **study-pr-Q2 / Q5** (what the PR may hold): only the report's copy and the study's own new tools (with their tests and recipe), at paths the study's specification lists; no existing behaviour changes. A behaviour change is a new CR. Detail below.
- **study-pr-Q3**: the PR is checked as a normal CR's: green CI, an Inspector's review, then the owner's merge (`order merged` on the owner's word only, floor 1).
- **study-pr-Q4**: grilled enough; destination the running batch, batch-35. Spec critic: yes.
- **study-pr-Q6**: a study with a PR also gets a Verifier, as a normal CR.
- **study-pr-Q7**: the study reviewer ask comes before the merge ask, as for any study.
- **study-pr-Q8**: a study with a PR whose Driver finds nothing to deliver ends without a PR, with a warning, as a plain study.
- **study-pr-Q9**: a study with a PR also passes the project's own review steps (its `Team:` lines), as any CR.
- Settled by the Chief of Staff (implementation): the Inspector alone holds the PR to its listed paths (no new CLI refusal); the study Driver rebases its own branch itself.

## Words

A **study with a PR**: a study (`kind: study`) whose specification also carries the line `pr: yes` under its title, next to `kind: study`. Every other study is a **plain study**, unchanged by this CR but for the refusal text below.

## What a study's PR may hold

The study's specification names, in a section `## Delivered by the PR`, the repository paths the PR may add or change, each with one line saying what it is. The PR holds only:

1. **The report's copy**, at the path that section names (for chantier, a file under `docs/` or `evals/results/`, as the project's rules place it). `04-study-report.md` in the CR's folder stays the study's result and the source of the copy; the copy may drop what the repository should not keep (scratch measures, the findings list), never add a conclusion the folder's report does not hold.
2. **The study's own new tools**: scripts, benchmarks, fixtures, measure harnesses, with their tests and the `justfile` recipe the project's rules ask for any new tool.
3. **The CR's cleaned archive**, at the path `take` prints, when the project asks for it (`plugin_files.py`), as any CR's.

Nothing else: no edit of an existing code path, card, agent file, CI file or configuration, beyond adding the new tool's recipe line and test file. A finding that wants such a change is filed as a new CR after the merge (`help no-pr-accept`, "Findings").

Who holds the PR to it: the Inspector, with a blocking item when the diff touches a path that is neither in `## Delivered by the PR` nor the archive's path, or changes existing behaviour. The CLI adds no rail for it.

## What changes

### The specification marker and the record

- `core/no_pr.py`: a second marker beside `STUDY_LINE`, `pr: yes` in the same header (under the title, before the first `##` section), read by a function beside `says_study` (`says_study_pr`). It counts only with `kind: study`; `pr: yes` with no `kind: study` records nothing and `validate` names it as a line with no effect.
- `core/records.py` `CrEntry`: one new field, `study_pr: bool = False`, recorded by `open` and `order add` (`commands/joining.py`, `lifecycle/stages.py` `PreparedCR`) from the specification, as `kind: study` is. A study taken back (`take <cr> --note`) keeps it; it changes only by editing the specification before the CR joins.
- `core/no_pr.py`: one predicate, `opens_pr(c)`, true for every CR but a plain study; each place that today tests `is_study` to mean "no branch, no PR" reads it instead (the list below). `refuse_study(c)` refuses a plain study only. Its text names the way to a PR: `refused: <cr> is a study with no PR (no "pr: yes" in its specification): its Driver hands back with handback <cr> ready <report> --no-pr`.
- `core/no_pr.py` `qualifier`, `verdict_words`, `summary`: a study with a PR handed back with `--no-pr` (Q8) reads as a plain study; one handed back with a PR has no `no_pr` record and reads as any ready CR.

### Its worktree, branch and rebase

- A study with a PR works in a worktree on its own branch, `chantier/<slug>` like any CR, made by the study Driver as `cr-path` says (`git -C <main checkout> fetch <remote> <default branch>`, then `worktree add -b <branch> <path> <default branch>`), not a detached one. Its prototypes live there while it works; before its commit it restores what it changed and deletes what it added outside the delivered paths, as the card says today for the detached worktree.
- The study Driver rebases its own branch itself (`phase <cr> rebase`, fetch, `rebase <default branch>`, then `chantier push <cr> --lease <n>`), as a CR Driver does; on a conflict it resolves it itself (it starts no Conflict resolver: its files are its own).
- `commands/facts.py` `_worktree_line`: for a study with a PR, the branch and its base (the default branch) and the sentence that the Driver makes it; a plain study keeps its detached line. `_workers_line` (line 108, today skipped for every study): a study with a PR gets one naming the Inspector and the Verifier, and no other worker (no Coder, Investigator, Debugger or Conflict resolver).
- The Driver prompt's template lines (`concepts.md`, "A Driver's prompt", read by the CLI): for a study with a PR, `writes:` is the CR folder, then the absolute archive path when `take` prints one (as `cr-driver`), `Team:` is filled by `brief` as for `cr-driver` (the `team:` lines and the project's review steps, `plugin_files.py` `review_steps`, Q9), and `Rewrites:` is `own branch`; a plain study keeps `none`, `none` and `none`. `commands/brief.py` reads the row per CR (a study with a PR, or a plain study), not per kind alone.
- `stacks.py`, `board/crs.py`, `rails.py`: a study with a PR stands in no stack's or series' chain, like any study; its base is the default branch; no CR's base is its branch. In a stack batch it is merged apart, like a CR apart.
- `commands/driver_checks.py` line 56 and `commands/conflicts.py`: a study with a PR handed back ready counts among the CRs ready with a PR on the default branch (the conflict check pairs it; a shipped head reads it). A plain study stays out (`opens_pr`).
- `commands/tidy.py` line 38 and the batch's end cleanup: a study with a PR is cleaned as a merged CR (its worktree and branch removed once merged and its Driver ended).

### The study Driver's path with a PR

The steps follow `cr-path`'s order, the study Driver doing the Coder's part itself:

1. **Round**: `round <cr> --note "<one line>" --lease <n>` (allowed for a study with a PR; the round limit applies). A study's round records the phase `study` (a new entry of `core/phases.py` `PHASES`, read by `phase`, the board and `status`), not `coder`, since no Coder starts.
2. **Write**: the study Driver answers the question in its worktree, writes `04-study-report.md` in the CR's folder, then puts the delivered paths in the worktree (the report's copy, the tools, their tests and recipe), and writes `work/pr-body.md` from the project's PR template, else the shipped one (`help pr-template`), naming the report's path.
3. **Inspector, then the review steps**: each review step its `Team:` lines name runs where `cr-path` runs it, with the same records (Q9); `brief inspector <cr>`, started with its `=== start` block as a CR Driver starts it; on `FIX-REQUIRED`, the study Driver fixes its own files in a new round (a blocking item on `pr-body.md` alone: same round, a new Inspector, as `cr-path` says). Each `APPROVE` is recorded as `cr-path` says.
4. **Commit** by name, as `cr-path` says.
5. **Rebase**, then the **checks before the first push**, then the long **gate** (`gate <cr> <name> --lease <n>`) when the project's long gate covers the PR (for chantier: a change to the CLI, the cards or the scenario; a PR of docs and eval kit alone needs none, per `AGENTS.md`).
6. **Push**: `chantier push <cr> --lease <n>`.
7. **PR**: `gh pr create --draft --body-file <work folder>/pr-body.md` (`glab mr create --draft`) on the default branch.
8. **Ship**: `ship <cr> <link> --hold --lease <n>`, then **CI** as a CR Driver follows it (`help ci`); a red job that is the study's is a new round.
9. **Verifier**: `brief verifier <cr>`, at the pushed head, as for a CR; `NOT VERIFIED` is a new round.
10. **Closing** as `cr-path` says: post the body, the description pass, turn the PR ready (`gh pr ready`, `glab mr update --ready`), `ship`, then `handback <cr> ready <link> --lease <n>`. `commands/driver_checks.py` requires of it what it requires of any ready CR with a PR (head shipped, clean, pushed, gated, a verdict VERIFIED at the head), and in addition `04-study-report.md` in the CR's folder: missing, the refusal names the file and the ways out (write it, or `handback <cr> blocked <reason>`).

Nothing to deliver (Q8): the study Driver hands back as a plain study, `handback <cr> ready "04-study-report.md" --no-pr --lease <n>`; the CLI accepts it and prints `warning: <cr>'s specification asks for a PR ("pr: yes"); handed back with none`, and the steering session's `judge` and `status` carry that warning. Its branch, if made, holds no commit of its own and is removed at the batch's end like a done CR's.

`core/driver_steps.py` and `status/advice.py` `study_step`: `next <cr>` on a study with a PR gives these steps (from `cr-path`'s due list where they are a CR's); `STUDY_WRITE` reads "answer the question in your worktree" for a study with a PR ("detached worktree" stays for a plain study); a plain study keeps today's two steps.

### The steering session and the owner

- A study with a PR handed back ready is a ready CR with a PR: `judge`, `status`, the board and `ready_line.py` show the readiness word of any ready CR with a PR (`ready to merge`, or `PR in draft` while it is a draft, `commands/delivery.py` line 350; "ready to merge" only when the forge says mergeable), never `findings ready`. `judge`'s ask names the report's path in the CR's folder and its copy's path in the PR.
- Before that merge ask, the Chief of Staff makes the study reviewer ask (`help no-pr-accept`), as before `order accept` for a plain study (Q7).
- The owner's word is `order merged <cr>`: it ends merged. After it the Chief of Staff lists the report's findings and files those the owner keeps, as after `order accept`; a filed finding names the CR and `04-study-report.md` in its folder.

### The cards and the agents

- `skills/chantier/references/concepts.md`:
  - "Words", the study sentence: a study ends findings ready then done, or, with `pr: yes` under its title, with a PR checked as a CR's and merged by the owner.
  - "A Driver's prompt", the `study-driver` row: `writes:`, `Team:` and `Rewrites:` as above (a study with a PR: the CR folder and archive path, yes, own branch; else none, none, none).
  - "Escalation" (line 151, "a CR with no rounds (release, study, QA order, `fix:`)"): "a plain study" in place of "study"; a study with a PR, which has rounds, follows a CR's route but for the Coder's escalation, which it has none of (the study Driver never escalates).
- `skills/chantier/references/study-driver.md`: one sentence for a study with a PR (its own branch instead of the detached worktree, it starts an Inspector and a Verifier and rebases its own branch; its path is `help study-pr`), the sentence "You start no child … and run no round, gate, ship or push" and the "Never: commit, push, open a PR" line narrowed to a plain study. The path itself goes in a new help topic `references/topics/study-pr.md`, listed in `topics.json` for `study-driver`, pointing at `cr-path` for each step it shares rather than copying it.
- `skills/chantier/roles.yaml`, `study-driver`: `commands` gains `round`, `gate`, `push` and `ship`; `rows` gains `effort-at-start` (no `write-guard`); `description` reads "… hands back a report; opens a PR only when its specification asks for one." in place of "; opens no PR.", and no longer says "in its own detached worktree" alone ("in its own worktree").
- `agents/study-driver.md` and `com.github.copilot/agents/chantier-study-driver.agent.md`: the tools gain the CR Driver's means to start a worker (`Agent` on Claude Code, `agent` on Copilot); their descriptions follow `roles.yaml`; the two bodies stay identical.
- `skills/chantier/references/griller-skill.md` and `skills/chantier/references/chief-of-staff.md` (or the grill topic that holds the study question): when a CR is a study, also ask whether it ends with a PR, and, on a yes, what the PR delivers (the paths, for `## Delivered by the PR`).
- `skills/chantier/references/topics/spec-writer-extras.md`: for a study whose `02-answers.md` decides a PR, and only then, put `pr: yes` under `kind: study` and the `## Delivered by the PR` section; the plain study bullet stays for the others.
- `skills/chantier/references/inspector.md`: one line: a study's PR that touches a path neither its `## Delivered by the PR` nor the archive's path names, or that changes existing behaviour, is a blocking item.
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: `TOPICS_TOTAL` and `REFERENCES_TOTAL` raised by this CR's measured growth, each rounded up to the next 100 bytes, with a comment line naming this CR, or as many bytes removed elsewhere.

## Host matrix

Only the starts of the two new workers differ by host; a plain study's path and every CLI step are host-free.

| Host | Inspector and Verifier start (study with a PR) | Flow that proves it |
| --- | --- | --- |
| Claude Code | `Agent`, `subagent_type: chantier:inspector` / `chantier:verifier` (row `start-driver`, marked proved for a CR Driver's workers) | `brief inspector` and `brief verifier` on a study with a PR print the same `=== start` block as for a CR; the wrapper `agents/study-driver.md` lists `Agent` |
| Copilot | `task` with `agent_type: chantier-inspector` / `chantier-verifier` (row `start-driver`, marked untested) | the same `brief` output; the wrapper lists `agent` |
| T3 Code | the CR Driver's way: a native `chantier:<role>` subagent, else `delegate_task` (row `start-driver`, its worker means, which say the native subagent was never tried here); `start-generic-agent` (untested) when the start block prints `(generic)` | the same `brief` output with `--offered` and `--provider` |

No cell is a real run on a host; the rows keep their marks.

## Out of scope

- A study with a PR in a stack's or series' chain, or a CR standing on it.
- A study with a PR that delivers a change to existing behaviour: that stays a new CR.
- A CLI check of the PR's paths at `ship` (the Inspector holds them).
- A Coder, Investigator, Debugger or Conflict resolver for a study.
- Filing findings automatically.
- Any change to a plain study's path, words or refusals but the refusal text above.
- A real host trial of the study Driver starting an Inspector or a Verifier.

## Evidence

- `skills/chantier/scripts/cli/tests/test_study.py`, parametrized over a plain study and a study with a PR (a specification with `kind: study` and, for the second, `pr: yes`):
  - `open` and `order add` record `study_pr` from the specification; `pr: yes` with no `kind: study` records nothing, and `validate` names it.
  - `round`, `push`, `ship`, `gate` and `handback ready <pr link>` refuse the plain study with the new text, and do not refuse the study with a PR for being a study; `round` on the study with a PR records the phase `study`.
  - `handback ready <pr link>` of a study with a PR is refused while `04-study-report.md` is missing, and refused with no verdict VERIFIED at its head; with both, accepted; the CR reads ready with a PR (`PR in draft` or `ready to merge`), not `findings ready`.
  - `handback ready "04-study-report.md" --no-pr` of a study with a PR is accepted with the warning line, and reads `findings ready`.
  - `brief study-driver` for each, in a project with one review step: the worktree line (detached, or the branch on the default branch), the workers line (none, or the Inspector and the Verifier), the `writes:`, `Team:` (absent, or the review step's line) and `Rewrites:` lines, `next <cr>`'s steps and `STUDY_WRITE`'s words.
  - `chain`, `next_merge` and the board's `_open_after`: a study with a PR is in no chain, its base is the default branch; `conflicts` pairs it once ready with a PR.
- The structure tests read the shipped files at the head under test: `roles.yaml`'s `study-driver` commands, rows (with `effort-at-start`, without `write-guard`) and description, the two wrappers' identical bodies and their tools, `topics.json` listing `study-pr` for `study-driver`, `concepts.md`'s Driver prompt table as the CLI reads it, and the cards' total size test with its raised figures.
- `just check` green; the long gate `scenario` green at the PR's head (the CR changes the CLI and the cards), and, before the PR is called ready to merge, the local `chantier gate <cr> scenario` on Windows.

## Open questions for the Chief of Staff

None.
