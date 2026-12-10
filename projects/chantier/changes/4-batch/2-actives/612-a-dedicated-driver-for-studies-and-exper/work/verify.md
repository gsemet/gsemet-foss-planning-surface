# CR-612 verification, first full pass

Head: eebf80887d961b0e157ed9816b1d75318708aee1

All claims below were judged at SHA eebf808. PR https://github.com/gsemet/chantier/pull/630 (draft, base main, head eebf808).

Method: the worktree's CLI (`uv run --no-sync --project <wt> chantier`) run from inside scratch git
repositories `<vf>/p1` .. `<vf>/p6` (in-project planning folders, each with a bare local `origin`,
own CHANTIER_HOST, config and home folders, no board started). `<vf>` was
`<CR folder>/work/scratch/vf`, removed after the run. `<wt>` is the CR's worktree.

## 1. FAILED: a study still reads "no verdict" at findings ready and after

Spec area 5 (a study has no Verifier by design; it reads `findings ready` with no `no verdict`
qualifier) and PR Impacts: "A study reads findings ready with no "no verdict" qualifier."

p3, after `handback CR-101 ready 04-study-report.md --no-pr --lease 1`, the CR's own `STATUS.md`:

    # CR-101 Look into it
    🔵 findings ready Notify 1/3 · [batch-01](../../STATUS.md)
    **Now:** Findings ready: no PR; a study; it waits for the user's acceptance.
    ## Progress
    - [x] Handed back no verdict: findings ready, no PR: 04-study-report.md

Its `STATUS.json` line 34: `"verdict": "no verdict"`; `events.jsonl`:
`{"actor": "driver", "kind": "handback", "cr": "CR-101", "result": "ready", ..., "no_pr": true, "verdict": "no verdict", "head": ""}`.
The same Progress line stays in p1 after `order accept` (done).

The batch history written at close says it too. Rendered read-only from p1's record with
`chantier.history.cr_entry` and `_words_lines` (`close` itself was not run: it was unpriced and
needs `--yes`):

    - CR-101 done with no PR, "ok, keep the cache finding". Findings: 04-study-report.md; verdict: no verdict

Cause: `core/no_pr.py` `qualifier` and `verdict_words` skip a study, but `status/steps.py`
(`("Handed back", str(e.verdict or ""), ...)`) and `history.py` (`_fate`, `_words_lines`) print the
raw recorded value `no verdict`. No test in `test_study.py` reads either.

The `status` line, the handed-back line, `delivery.md`, `next` and `judge` do read clean (claim 5).

## 2. A `kind: study` specification joins as study, any other as change: holds

    open .agents/changes/1-inbox/look-into-it .../change-it --default-branch main   (p1)
    -> record: CR-101 study (CRLF spec), CR-102 change (its `kind: study` sits below a `##` heading)
    order add --note <words> .../later-study      -> CR-104 study
    order add --note <words> .../plain-add        -> CR-105 change

## 3. A study is refused as a release or a fix, with one line, nothing changed: holds

    order add --note <words> .../later-study --release          rc=2, record hash unchanged
    refused: CR-103 is a study (kind: study in its specification); it cannot join as a release
    order add --fix-for CR-103 --note <words> .../later-study   rc=2, record hash unchanged
    refused: CR-104 is a study (kind: study in its specification); it cannot join as a fix
    open ... --release 1   (p2)                                  rc=2, no batch.json
    refused: CR-101 is a study (kind: study in its specification); it cannot join as a release

A study fix file inside a release's folder is refused the same way.

## 4. `take` and the study Driver's brief: holds

    take CR-101 --epoch 1
    took CR-101 (1 of 4 slots held), lease 1 ...
    worktree: <vf>\p1.worktrees\batch-01-CR-101 (detached, the study Driver's own, removed at its end)
    PR: none; head -

No branch, `not created yet`, writes, Team, Rewrites or gate line.

    brief study-driver CR-101 --lease 1 --batch batch-01   (host claude)
    chantier study-driver for CR-101 "Look into it" of batch batch-01, in the project <vf>/p1.
    === start: agent: chantier:study-driver; model: sonnet (claude-sonnet-5-5); effort: medium

The brief file holds the study Driver card, the floor, the facts and the host rows.
`models`: `study-driver: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra (defaults)` on t3code.
`help --for study-driver` lists session-shell, lease, steering-messages and no qa-results.
The card's `git worktree add --detach <path> main` and `git worktree remove` were run: no branch
is made, removal is refused while an untracked file remains and succeeds once it is deleted.

## 5. Commands on a study: refusals, hand-back, next, judge, accept: holds (but for claim 1)

    round | ship | gate | push | handback ready (also with --no-gate x), each --lease 1: rc=2, record hash unchanged
    refused: CR-101 is a study: it opens no PR; its Driver hands back with handback CR-101 ready <report> --no-pr

    next CR-101 --lease 1   (no report)
    next: answer the question in your detached worktree, then write the report .../04-study-report.md
    next CR-101 --lease 1   (report written)
    next: remove your worktree, then `handback CR-101 ready "04-study-report.md" --no-pr --lease 1`, then send its line to the Foreman

    handback CR-101 ready 04-study-report.md --no-pr --lease 1   (no worktree on disk)   rc=0
    record no_pr: {head: "", findings: "04-study-report.md", commits: [], uncounted: false, pr: null, warnings: []}
    status: CR-101 findings ready r0/3 - | long gate exempt: no PR: nothing is delivered | a study: its report is its result
    judge CR-101 --epoch 1
    ask: findings-ready CR-101 look-into-it findings: 04-study-report.md a study; its report: <vf>/p1/.../101-look-into-it/04-study-report.md; accept: `order accept CR-101 --note ...`
    order accept CR-101 --note "ok, keep the cache finding"   rc=0, folder in 3-done, delivery.md with no Verdict line

After the other CRs were dropped: `cleanup: CR-101 worktree and branch already gone`, no `kept:` line.

## 6. The study reviewer's brief and the user's pick: holds

p6 (inbox item with `kind: study`), `brief study-reviewer .agents/changes/1-inbox/look-into-it`:

    t3code, no offer:   model: claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-5, gpt-6.1-sol; effort: medium
    t3code --offered p/claude-opus-5-5:
        model: p/claude-opus-5-5 skipped=claude-fable-5-2 (not offered), gemini-4-neon (not offered), gpt-6.2-astra (not offered), gpt-6.1-sol (not offered)
    t3code --offered p/claude-sonnet-5-5:  error: role "study-reviewer": none of its models is available: ...
    claude, no offer:   model: fable (claude-fable-5-2) next=opus (claude-opus-5-5); effort: medium
    claude --offered:   error: --offered and --provider are for T3 Code only: this host is Claude Code   (rc=2)

p3: a study's folder in `4-batch/2-actives` is accepted (brief written under `briefs/p3/batch-01/`);
a change's folder there is refused (rc=2, "... is not a CR folder of 1-inbox, 2-backlog/P1..P4 or 3-ready").
The brief holds the Study reviewer card and the floor.

## 7. Stack and series leave a study out of the chain; a CR `after` it waits: holds

p3, stack, CR-101 study, CR-102 change `after` the study, CR-103 change:

    take CR-102 (study working)  -> error: CR-102 waits for CR-101 working: it starts once each is handed back ready or merged
    take stack                   -> the stack of batch batch-01: CR-102 → CR-103
    (study handed back findings ready)  take CR-102 -> took CR-102, base origin/main

p4, series, change, study, change `after` the study: the study is taken before the change below it
(not required); CR-103 waits for `CR-102 working, CR-101 working`; after the study's hand-back it
waits for `CR-101 working` only. p5, series, study first and not taken: the change above it is taken.

## 8. Tests

At the head: `pytest skills/chantier/scripts/cli/tests/test_study.py -q` -> `12 passed`.
Same file on a detached copy of the base (ad127fdd, since removed): `10 failed, 2 passed`
(first error: `brief: unknown role 'study-reviewer'`), so the PR's "they fail on the previous
code" holds for the new behaviour.

## 9. PR, CI, gates

- Posted description = `work/pr-body.md` (diff: one trailing blank line).
- `gh pr checks 630` at eebf808: pass for just check (ubuntu; windows 1/2, 2/2; macos 1/2, 2/2),
  just eval-dry-run (ubuntu, windows), just scenario (ubuntu).
- `handoff CR-612`: no local long gate pass recorded. Not run: batch-35 is a stack and CR-612 is not
  its top (CR-613 to CR-618 are above it), so it owes no local run (AGENTS.md).
- Review box: `log CR-612` has "r2 approved at ad127fddb9..., committed as eebf8088".
- AGENTS.md diff: the two model-choice rules name the user's pick at a study's review ask.

## UNVERIFIED

- A real run of the study Driver and the study reviewer on any host (the PR says so under Known gaps).
- The Chief of Staff's review offer with prices and the grill's kind question: card text, read only,
  not run in a live session.
- `close` on a batch holding a done study (only its history line was rendered, claim 1).

## Verdict

Claim 1 fails.

NOT VERIFIED
