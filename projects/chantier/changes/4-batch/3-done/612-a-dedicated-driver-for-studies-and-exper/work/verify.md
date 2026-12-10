# CR-612 verification, third pass (the move f2d87b8..2e706938, a conflict rebase)

Head: 2e706938f9791cd5f4e236e1611c6e2b72384803

PR https://github.com/gsemet/chantier/pull/630 (draft, MERGEABLE, base
`chantier/batch-35/cr-614-put-the-pages-every-worker-reads-into-it`, head 2e706938). The move
rebases the CR from main (ad127fdd) onto CR-614's branch (6481eb41), which also brought CR-607,
CR-609, CR-610 and CR-611.

Method: the worktree's CLI (the worktree venv's Python on `<wt>`'s source) on scratch git
repositories with bare local origins under the CR folder's `work/scratch/v` (own HOME,
CHANTIER_CONFIG_HOME and empty GH_CONFIG_DIR, CHANTIER_HOST=claude, no board), removed after the
run. The base CLI, where named, is a `git archive` of 6481eb41. `<wt>` is the CR's worktree, `<p>`
a scratch project. Unless a claim says carried, it was judged at 2e706938.

## 1. The move: conflict resolutions only (judged at 2e706938)

    git range-diff ad127fdd..f2d87b8 6481eb41..2e706938
    -> commit 1 differs by the conflict resolutions, their context and the study reviewer's Shell
       line (CR-614's wording); commit 2 identical
    git show <sha> | git patch-id   (f2d87b8 and 2e706938)  -> 39cc4b920dff for both
    git diff --stat 6481eb41 2e706938   -> 73 files, +907 -182
    git status --short                  -> empty

## 2. The conflicted places keep both sides (judged at 2e706938)

Files from `work/conflict-resolver/conflicts.md`.

- `griller-skill.md` lines 22-23 hold both bullets: the study (CR-612) and the isolated Griller
  (CR-610). No conflict marker in the tree; no reference to the topics CR-614 removed
  (`inspector-audit`, `verifier-description`).
- `commands/facts.py`: the `gate_lines` call (CR-607) sits under `not no_pr.is_study(c)`. On `<p>`,
  `take` of the change CR-103 prints `gates before handback ready` with the long gate and the
  verdict boxes; `take` of the study CR-101 prints none (claim 5).
- `status/advice.py`, `test_brief_bytes.py`, `test_help_topics.py`: covered by the tests of claim 9.
- CR-611: `help factory no-pr-accept` prints both topics.
- A batch with no study reads as on the base. Stack, two changes, long gate `scenario` named,
  CR-101 working: `status`, `status --since 0`, `handoff CR-101`, `handoff CR-102`,
  `judge --epoch 1`, `next`, `next --epoch 1`, base 6481eb41 CLI against head CLI -> identical
  output.

## 3. A `kind: study` specification joins as study, any other as change (judged at 2e706938)

    open <CR-101 study> <CR-102 change after it> <CR-103 change>  (stack)
    -> kinds in the record: study, change, change
    order add --note <later study>  -> CR-104 study ;  <plain add>  -> CR-105 change

carried from eebf808: a `kind: study` line below a `##` heading joins as change; `joining.py` and
`core/no_pr.py` were not touched by the move (claim 1).

## 4. A study is refused as a release, nothing changed (judged at 2e706938)

    order add --note <later study> --release   rc=2, record unchanged
    refused: CR-104 is a study (...); it cannot join as a release
    open <study> --release 1                   rc=2, no batch.json

The `--fix-for` refusal was not rerun through the CLI: `test_study.py` covers it and passes at this
head (claim 9).

## 5. `take`, the study Driver's brief, its refusals and its hand-back (judged at 2e706938)

    take CR-102 (study queued)   rc=2: waits for CR-101 queued
    take CR-101                  (study)
      worktree: <p>.worktrees\batch-01-CR-101 (detached, the study Driver's own, removed at its end)
      no gate, writes or workers lines
    brief study-driver  -> agent: chantier:study-driver; model: sonnet (claude-sonnet-5-5); effort: medium

`round`, `ship <url>`, `gate scenario`, `push`, `handback ready`, `handback ready --no-gate x`,
each rc=2 with the record's sha256 unchanged:

    refused: CR-101 is a study: it opens no PR; its Driver hands back with handback CR-101 ready <report> --no-pr

After `git worktree add --detach`:

    next CR-101 --lease 1 (no report): answer the question in your detached worktree, then write the report .../04-study-report.md
    next CR-101 --lease 1 (written):   remove your worktree, then `handback CR-101 ready "04-study-report.md" --no-pr --lease 1`, then send its line to the Foreman
    git branch                      -> main only

    handback CR-101 ready 04-study-report.md --no-pr --lease 1   rc=0
    CR-101 findings ready: it opens no PR; the user's `order accept CR-101` ends it done
    status:  long gate owed: none ; CR-101 findings ready ... long gate exempt: no PR: nothing is delivered | a study: its report is its result
    judge CR-101 --epoch 1:  ask: findings-ready CR-101 look-into-it findings: 04-study-report.md a study; its report: ...; accept: ...
    next --epoch 1:  take CR-102 due; CR-101 findings-ready, no ask yet
    order accept CR-101 --note ok  -> done, moved to 3-done, no `kept:` line
    record: no_pr verdict "" warnings [] ; planning folder sweep for "no verdict": 0 lines

## 6. The study reviewer's brief and the user's pick (judged at 2e706938)

On a project with no open batch, `brief study-reviewer <inbox study>`:

    t3code, no offer:  model: claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-5, gpt-6.1-sol; effort: medium
    t3code --offered p/claude-opus-5-5:  model: p/claude-opus-5-5 skipped=claude-fable-5-2 (not offered), ...
    claude, no offer:  model: fable (claude-fable-5-2) next=opus
    claude --offered:  rc=2, --offered and --provider are for T3 Code only: this host is Claude Code

A study's folder in `4-batch/1-pending` is accepted; a change's folder in `4-batch` is refused ("is
not a CR folder"). The brief's `Shell:` line carries CR-614's wording. `help --for study-driver`
lists session-shell, lease, steering-messages (no qa-results); `help --for study-reviewer` lists
worker-shell.

## 7. Stack and series leave a study out of the chain; a CR `after` it waits (judged at 2e706938)

    stack, after CR-101's findings ready:
      take CR-102   -> taken, base origin/main
      take stack    -> CR-102 -> CR-103
    series:
      take CR-103 (after the study)  refused: waits for CR-102 queued, CR-101 queued
      study CR-102 is taken while CR-101 below it is queued
      after the study's findings ready, CR-103 waits for CR-101 only

## 8. Cards (judged at 2e706938)

`griller.md`, `chief-of-staff.md` (line 5) and `foreman.md` (line 13) hold the study text after the
move. These are card texts, not run live.

## 9. Tests (judged at 2e706938)

    uv run --no-sync --project <wt> pytest -q -p no:cacheprovider <wt>/skills/chantier/scripts/cli/tests/
      {test_study, test_brief_bytes, test_help_topics, test_triage_moves, test_carry_restack,
       test_cli_units, test_gate_view, test_judge, test_next_advice, test_ready_line,
       test_roles_data, test_plugin_files, test_model_lists}.py
    -> 383 passed, 1 skipped in 163.24s ; worktree clean after

carried from eebf808: on the pre-change code (ad127fdd) `test_study.py` fails
(`10 failed, 2 passed`, first error `brief: unknown role 'study-reviewer'`); the move does not
change what that run shows. The whole suite is CI's.

## 10. PR, review, CI (judged at 2e706938)

- `gh pr view 630`: head 2e706938f9791cd5f4e236e1611c6e2b72384803, base CR-614's branch. PR 632
  (CR-615) bases on CR-612's branch, so CR-612 is not the stack's top and owes no local Windows
  long gate.
- `log CR-612`: "move f2d87b8..2e70693 (conflict) inspector approved at 2e706938...".
- The description matches the diff but for the Wording lines below.
- `gh pr checks 630`, last read: pass: just check ubuntu, windows 1/2 and 2/2; just eval-dry-run
  ubuntu and windows; just scenario ubuntu (the long gate). Pending: just check macos 1/2 and 2/2.

Wording: Summary: "Proved at `f2d87b8`" -> "Proved at `2e70693`"
Wording: Test plan: "Evidence: after at `f2d87b8`" -> "Evidence: after at `2e70693`"
Wording: Test plan: "Review: approved at `f2d87b8`" -> "Review: approved at `2e70693`"
Wording: Test plan: "Verified at `f2d87b8`" -> "Verified at `2e70693`"
Wording: Test plan: "CI green at `f2d87b8`" -> "CI green at `2e70693`"
Wording: Autonomous decisions: "required of every role" -> "which every worker card carries"

(The last one: the Driver cards, `study-driver.md` included, have no `Shell:` line.)

## UNVERIFIED

- CI `just check (macos-latest, 1/2 and 2/2)`: pending at the last read (macOS does not fail the
  run, AGENTS.md).
- The local Windows long gate `scenario`: not run, not owed while CR-615 sits on top.
- A real run of the study Driver and the study reviewer on any host (the PR's Known gaps).
- The Chief of Staff's review offer and the grill's kind question: card text, not run live.
- `close` completed on a batch holding a done study (refused in the first pass for a missing cost,
  and `--yes` is the user's word).
- An extra base-against-head comparison of shipped and gate-passed states was not run: on a scratch
  project, `ship` and `gate` stopped (rc=4) with the text below. No workaround was taken; no claim
  above rests on it.

      error: git rev-list --count b1565cd7ba6dd43f88e93b4466703b18fbabab6c..5bb03ea63cfd4d6bf5a549fffc68d84ba39e8815: fatal: failed to stat 'b1565cd7ba6dd43f88e93b4466703b18fbabab6c..5bb03ea63cfd4d6bf5a549fffc68d84ba39e8815': Filename too long

## Verdict

Every claim holds at 2e706938; the conflict resolutions break neither the study flow nor what
CR-607, CR-610, CR-611 and CR-614 brought in the places checked.

VERIFIED

## 11. Description pass on the posted body (judged at 2e706938; no code re-proof, claims 1-10 stand)

    gh pr view 630 --json headRefOid,body
    -> head 2e706938f9791cd5f4e236e1611c6e2b72384803; body kept in work/verifier/posted-body.md
    diff work/pr-body.md work/verifier/posted-body.md   -> one trailing empty line only
    gh pr checks 630   -> all 8 pass (macos 1/2 and 2/2 included; closes claim 10's pending read)
    log CR-612         -> move inspector approved at 2e706938 (Review box); verdict VERIFIED at 2e706938
    git diff --stat 6481eb41 HEAD -> 73 files, +907 -182 (the CR's own diff, as judged before)
    grep "^issue:" on the CR folder -> none, so no ticket is owed

- The six Wording lines of claim 10 are applied: every SHA reads 2e70693, and the `Shell:` bullet
  says "every worker card".
- Rendering: headings, the code block and the one fold are well formed; no image; no STALE mark.
- The price claim matches `chief-of-staff.md` line 5; the AGENTS.md bullet matches its diff.
- The `**UNVERIFIED:**` real-run claim and the Windows long gate are in Known gaps.

Outside the description (for the Driver): `git ls-remote origin` shows CR-614's branch now at
7c315408 (it was 6481eb41), and `gh pr view 630` reads `CONFLICTING` / `DIRTY`, 100 files against
that moved base. The PR's head has not moved; a restack is owed, and a move after it is a new
judgment.

VERIFIED
