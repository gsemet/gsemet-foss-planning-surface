# CR-612 verification, second pass (the move eebf808..f2d87b8)

Head: f2d87b8b39d3b237e94f37f22f636888f8964e37

PR https://github.com/gsemet/chantier/pull/630 (draft, base main, head f2d87b8). The move is one
commit, `git diff eebf808 f2d87b8 --name-only`: `commands/no_pr.py`, `core/no_pr_record.py`
(comment), `history.py`, `tests/test_study.py`. `git merge-base origin/main HEAD` is ad127fdd, as
at the first pass: the base brought nothing.

Method: the worktree's CLI (`uv run --no-sync --project <wt> chantier`; `chantier.__file__` is under
`<wt>`) on scratch git repositories `<f>/p1`, `p2`, `p3` under `work/scratch/f` (in-project planning
folders, bare local `origin`, own HOME and CHANTIER_CONFIG_HOME, CHANTIER_HOST=claude, no board),
removed after the run. `<wt>` is the CR's worktree.

## 1. Holds now: a study reads "no verdict" nowhere (judged at f2d87b8)

Spec area 5; PR Impacts: "A study reads "no verdict" nowhere".

p1, one study: `open` -> `take CR-101 --epoch 1` ->
`handback CR-101 ready 04-study-report.md --no-pr --lease 1` -> `status`, `judge`, `next`,
`order accept CR-101 --note ok` -> `status`, `log`, `retro draft`.

    CR-101 STATUS.md, findings ready:  - [x] Handed back: findings ready, no PR: 04-study-report.md
    CR-101 STATUS.md, done:            - [x] Handed back: findings ready, no PR: 04-study-report.md
    CR-101 STATUS.json:                "verdict": ""
    events.jsonl:  {"kind": "handback", "cr": "CR-101", "result": "ready", "note": "04-study-report.md", "no_pr": true, "head": ""}
    history lines (chantier.history cr_entry + table_lines on the record on disk):
      - CR-101 done with no PR, "ok". Findings: 04-study-report.md
    sweep p1 planning folder at findings ready: 0 line(s) with 'no verdict'
    sweep p1 planning folder at the end:        0 line(s) with 'no verdict'
    sweep p1 command outputs:                   0 line(s) with 'no verdict'

p3, a study blocked, taken again, handed back ready: planning folder sweep 0 lines.

Control, p2 (stack): the same study CR-101 next to a change CR-102 handed back `--no-pr` the same
way. Every `no verdict` line found (6 in the folder at the end, 13 in the outputs) is CR-102's:

    - [x] Handed back no verdict: findings ready, no PR: 04-study-report.md      (CR-102 STATUS.md)
    - [x] Handed back: findings ready, no PR: 04-study-report.md                 (CR-101 STATUS.md)
    - CR-101 done with no PR, "ok". Findings: 04-study-report.md
    - CR-102 done with no PR, "ok". Findings: 04-study-report.md; verdict: no verdict
    CR-101 delivery.md: no Verdict line; CR-102 delivery.md: - Verdict: no verdict

`close` was not completed: `close` refused in p1 and p2 (rc=2, "its final cost cannot be priced
(no Foreman transcript recorded). Nothing was deleted."), and `--yes` is the user's word. The
history line is the CLI's own history functions on the real record.

## 5. Commands on a study: refusals, hand-back, next, judge, accept: holds (judged at f2d87b8)

p3, each with `--lease 1`: `round`, `ship <url>`, `gate scenario`, `push`, `handback ready`,
`handback ready --no-gate x`: each rc=2, record hash unchanged (e066b03f708f -> e066b03f708f):

    refused: CR-101 is a study: it opens no PR; its Driver hands back with handback CR-101 ready <report> --no-pr

    next CR-101 --lease 1  (no report):  next: answer the question in your detached worktree, then write the report .../04-study-report.md
    next CR-101 --lease 1  (written):    next: remove your worktree, then `handback CR-101 ready "04-study-report.md" --no-pr --lease 1`, ...

p1, hand-back with no worktree on disk, rc=0, no warning line:

    CR-101 findings ready: it opens no PR; the user's `order accept CR-101` ends it done
    status: CR-101 findings ready r0/3 - | long gate exempt: no PR: nothing is delivered | a study: its report is its result | -
    judge:  ask: findings-ready CR-101 look-into-it findings: 04-study-report.md a study; its report: <f>/p1/.../04-study-report.md; accept: `order accept CR-101 --note ...`
    next --epoch 1: due: CR-101 handed back findings-ready, no ask yet

p1 `order accept CR-101 --note ok` -> done, `4-batch/3-done/101-look-into-it`; p2: `done CR-101:
accepted with no PR (ok)`, `cleanup: CR-101 worktree and branch already gone`, no `kept:` line for
it (the change CR-102's is kept, as before).

## 2. A `kind: study` specification joins as study, any other as change: holds

carried from eebf808: the move touches no joining code (`take` at f2d87b8 still prints
`CR-101 "Look into it" (study)` and `CR-102 "Change it" (change)`, p2).

    open <look-into-it> <change-it> --default-branch main
    -> record: CR-101 study (CRLF spec), CR-102 change (its `kind: study` sits below a `##` heading)
    order add --note <words> <later-study> -> CR-104 study;  <plain-add> -> CR-105 change

## 3. A study is refused as a release or a fix, one line, nothing changed: holds

carried from eebf808: the move touches no joining or order code.

    order add --note <words> <later-study> --release          rc=2, record hash unchanged
    refused: CR-103 is a study (kind: study in its specification); it cannot join as a release
    order add --fix-for CR-103 --note <words> <later-study>   rc=2, record hash unchanged
    refused: CR-104 is a study (...); it cannot join as a fix
    open <study> --release 1                                  rc=2, no batch.json
    refused: CR-101 is a study (...); it cannot join as a release

A study fix file inside a release's folder is refused the same way.

## 4. `take` and the study Driver's brief: holds

carried from eebf808: no brief, card or take code moved (`take` output at f2d87b8 shows the same
`worktree: <path> (detached, the study Driver's own, removed at its end)`, no branch, p1).

    take CR-101 --epoch 1 -> no branch, `not created yet`, writes, Team, Rewrites or gate line
    brief study-driver CR-101 --lease 1 --batch batch-01   (claude)
    chantier study-driver for CR-101 "Look into it" of batch batch-01, ...
    === start: agent: chantier:study-driver; model: sonnet (claude-sonnet-5-5); effort: medium

The brief holds the card, floor, facts, host rows. `models` (t3code): `study-driver:
claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra (defaults)`. `help --for study-driver` lists
session-shell, lease, steering-messages, no qa-results. The card's `git worktree add --detach` and
`git worktree remove` were run: no branch made, removal refused while an untracked file remains.

## 6. The study reviewer's brief and the user's pick: holds

carried from eebf808: no brief, model-choice or configuration file moved.

    brief study-reviewer <inbox study>
    t3code, no offer:   model: claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-5, gpt-6.1-sol; effort: medium
    t3code --offered p/claude-opus-5-5:
        model: p/claude-opus-5-5 skipped=claude-fable-5-2 (not offered), gemini-4-neon (...), gpt-6.2-astra (...), gpt-6.1-sol (...)
    t3code --offered p/claude-sonnet-5-5: error: role "study-reviewer": none of its models is available
    claude, no offer:   model: fable (claude-fable-5-2) next=opus (claude-opus-5-5); effort: medium
    claude --offered:   error: --offered and --provider are for T3 Code only: this host is Claude Code  (rc=2)

A study's folder in `4-batch/2-actives` is accepted; a change's folder there is refused (rc=2,
"... is not a CR folder of 1-inbox, 2-backlog/P1..P4 or 3-ready"). The brief holds card and floor.

## 7. Stack and series leave a study out of the chain; a CR `after` it waits: holds

carried from eebf808: stacks, rails and `holds_no_place` did not move; the move changes only the
verdict word recorded for a study, which none of them reads.

    stack, CR-101 study, CR-102 change after it, CR-103 change:
    take CR-102 (study working) -> error: CR-102 waits for CR-101 working: ...
    take stack                  -> the stack of batch batch-01: CR-102 -> CR-103
    (study findings ready) take CR-102 -> took CR-102, base origin/main

Series: a study not taken does not hold the CR above it; a CR `after` it waits until its hand-back.

## 8. Tests

At f2d87b8: `pytest .../tests/test_study.py::test_a_study_reads_no_verdict_on_its_page_or_in_the_history_and_a_change_does`
-> `1 passed in 1.95s` (the case the move adds). Its study assertions are what eebf808 failed
(first pass, claim 1: that head printed `Handed back no verdict` for a study).

carried from eebf808: the rest of `test_study.py` (12 passed there; on the base ad127fdd
`10 failed, 2 passed`, first error `brief: unknown role 'study-reviewer'`), including the board
excerpt case (`_first_paragraph` skips the `kind:` line; `board/backlog.py` did not move). The
whole suite is CI's.

## 9. PR description, review, gates (judged at f2d87b8)

- `gh pr view 630 --json body -q .body | diff - work/pr-body.md` -> one trailing blank line only.
- Against the diff (73 files from origin/main): the move's change is what Changes ("records no
  verdict or worktree warning") and Impacts ("reads "no verdict" nowhere", claim 1) say. Checked
  at this head: the card's restore-and-delete step before `git worktree remove`; the reviewer
  card's `Shell:` line; `commands/brief_folder.py`; size figures changed in `test_brief_bytes.py`
  and `test_help_topics.py`; `start-study-reviewer` rows on three hosts, not marked proved.
- Review box checked "approved at f2d87b8": `handoff CR-612` notes "r3 approved at eebf8088...,
  committed as f2d87b8". "Verified" and "CI green" are unchecked.
- `gh pr view 630 --json headRefOid` -> f2d87b8b39d3b237e94f37f22f636888f8964e37.

Wording: Autonomous decisions: "Where a host cannot choose a model at the start (all but T3 Code)" -> "On a host where `--offered` is refused (all but T3 Code)"

## UNVERIFIED

- **CI at f2d87b8**: `gh pr checks 630`, last read: `just eval-dry-run (ubuntu-latest)` pass;
  the 7 others `pending` (just check ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2; just
  eval-dry-run windows; just scenario ubuntu, the project's long gate). Not judged.
- The local Windows long gate `scenario` was not run: `handoff CR-612` records no pass. AGENTS.md
  asks it of the top CR of a stack only; PR 630's base is still main (`gh pr list`), not yet on the
  batch's stack. If it is stacked on top, it owes the run at that head.
- A real run of the study Driver and the study reviewer on any host (the PR's Known gaps).
- The Chief of Staff's review offer and the grill's kind question: card text, not run live.
- `close` completed on a batch holding a done study (see claim 1).

## Verdict

Claim 1 holds at this head; claim 5 judged again, holds; claims 2, 3, 4, 6, 7 carried.

VERIFIED
