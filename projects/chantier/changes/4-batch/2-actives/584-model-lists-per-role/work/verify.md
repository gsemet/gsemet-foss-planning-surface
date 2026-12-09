# Verification of CR-584 (PR 593)

Head: c607c3f82411699c72d8abdecd9476032af34158

Verdict in one line: the restack onto CR-588 (ab5e3ca) keeps the patch but for one test figure hunk,
and the local gate passes at the head; the PR's description still names d09f50a for its proofs, with
no carry mark for the move, so NOT VERIFIED until the Driver updates it.

`<worktree>` is the CR's worktree, `<CR>` the CR folder, `<ev3>` is `<CR>/work/verifier/evidence/`.
The previous judgment (at d09f50a) is kept whole in `<CR>/work/verifier/verify-d09f50a.md`; its
claims C1 to C11 are carried below. The worktree was left clean at c607c3f.

## Judged at c607c3f

### M2. The move: restack from CR-587's 7fc12a6 onto CR-588's ab5e3ca (c607c3f)

Commands: `git -C <worktree> range-diff d09f50aa~2..d09f50aa ab5e3ca..HEAD`;
`git -C <worktree> diff --stat d09f50aa~2 ab5e3ca`

```text
1:  6f99a2b3 ! 1:  13b28b1e feat: ordered model lists per role
    @@ skills/chantier/scripts/cli/tests/test_help_topics.py: _FIGURES = """
    --cr-ship=3388 ... stack-restack=3551 ...      (context: base's cr-ship 3388 -> 3565)
    -+cr-ship=3388 ... stack-restack=3605 ...
    ++cr-ship=3565 ... stack-restack=3605 ...
    - host-driver-silence=1428 host-heartbeat=1481 init-checks=1598 init-tools=1619
    + host-driver-silence=1428 host-heartbeat=1481 init-checks=1646 init-tools=1619
2:  d09f50aa = 2:  c607c3f8 test: raise the coder and verifier brief figures

base move: .github/workflows/ci.yml, AGENTS.md, CONTRIBUTING.md, docs/gates.md, cr-driver.md,
pr-template.md, topics/cr-ship.md, topics/init-checks.md, verifier.md, test_help_topics.py
(10 files, 52 insertions, 27 deletions; no CLI source, config, agent file or web client file)
```

The patch's only change is the conflict hunk: the CR's line keeps the base's new `cr-ship=3565`
and `init-checks=1646` figures with its own `stack-restack=3605`. Touched by the move: the local
gate (cards' byte figures, brief sizes of cr-driver and verifier) and the PR description (C12);
the AGENTS.md and CONTRIBUTING.md hunks of the CR are byte-identical in the range-diff.

### F1 judged again. The local gate passes at the head: YES (c607c3f)

Command (the worker's gate, AGENTS.md): `just check-changed ab5e3ca` in `<worktree>`.
Full output: `<ev3>/check-changed-c607c3f.log`.

```text
877 files already formatted
All checks passed!
Success: no issues found in 619 source files
Checked 190 files in 137ms. No fixes applied.
base ab5e3ca: 72 of 215 test files selected
1364 passed, 1 skipped in 167.38s (0:02:47)
release-notes: docs/release-notes/2026-12-04-v0.16.0/release-notes.md ok
[exit 0]
```

And the files the move touches, run directly:
`uv run --no-sync pytest -q tests/test_brief_bytes.py tests/test_help_topics.py tests/test_model_lists.py tests/test_card_homes.py`
(under `skills/chantier/scripts/cli/`): `111 passed in 38.64s`.

### C11 judged again. The rules at the head (c607c3f)

- `git grep -n "No model outside the role" HEAD -- AGENTS.md skills/chantier/references/floor.md`:
  `AGENTS.md:422` and `floor.md:7: 3. No model outside the role's list without the user's yes to that model; no look-alike tool or agent.`
- `git grep -nE fallback HEAD -- AGENTS.md CONTRIBUTING.md`: three lines left, each "not a
  fallback" about the server's port and file notifications; no `fallback` list wording.
- `git diff --stat ab5e3ca HEAD -- verifier.md cr-driver.md topics/cr-ship.md topics/init-checks.md ci.yml docs/gates.md`:
  empty (the CR leaves the base's changes as they are).

### C12 judged again. The PR's description, as posted: FAILED (c607c3f)

Commands: `gh pr view 593 --repo gsemet/chantier --json headRefOid,baseRefName,isDraft,state`;
`gh pr view 593 --json body -q .body` saved as `<ev3>/pr-body-c607c3f.md`, diffed with
`<CR>/work/pr-body.md` (one trailing empty line apart, identical).

```text
{"baseRefName":"main","headRefOid":"c607c3f82411699c72d8abdecd9476032af34158","isDraft":true,"state":"OPEN"}
107:- [x] Local gates at `d09f50a`: `just check` (3860 passed, 39 skipped); `just eval-dry-run` (35 cases) at `d09f50a` (carried from `b76c21b`)
108:- [x] Evidence: host and default matrix of `playbook` and `brief` output at `d09f50a` (carried from `b76c21b`)
109:- [x] Real Gemini start on T3 Code at `d09f50a` (carried from `b76c21b`) ...
110:- [x] Real Fable start under Claude Code at `d09f50a` (carried from `b76c21b`) ...
```

The proofs name `d09f50a`, which is no longer the head, and carry no mark for the move to
`c607c3f` (a restack whose patch changed by one conflict hunk, M2, not a clean carry). Per
`help verifier-description`, "a proof names no SHA: the head, or `carried from <sha7>` with its
reason" makes the description NOT VERIFIED. The fix is the body only: name `c607c3f` (this note's
F1, or CI at c607c3f once green) or write `carried from d09f50a: restack onto CR-588, one test figure
hunk`. The rest of the description (changes, Known gaps, Review box at 6f99a2b, carried from
d09f50a below) still stands.

## Carried

### C1 to C10

carried from d09f50a: the move touched no CLI source, configuration, agent file, web client file or
card the CR changes (M2: only the test_help_topics figure hunk in the patch; the base brought ci.yml,
docs and cards that the probes of C1 to C10 do not run). The claims and their commands and outputs
are in `<CR>/work/verifier/verify-d09f50a.md` (shipped lists, the host and default matrix 480 PASS,
`fallback` refused, live lists after `open`, old record readable, team lines, format refusals, board
view and Models tab in a browser, `fallback` change refused).

## Not proven by me

- The two real starts (Gemini investigator on T3 Code, retro critic on Fable under Claude Code): the
  Driver's record `<CR>/evidence/real-starts.md`, made at b76c21b; not rerun.
- CI at c607c3f (run 48247147002): all 8 checks pending when read. The full `just check` on three
  systems is CI's; I ran the worker's gate only.
- `just scenario` long gate: not run; the local Windows run is owed by the stack's top (CR-589);
  `chantier handoff CR-584` still shows `[ ] long gate passed` and `PR: ...; head d09f50a`.

## Background tasks

None started.

NOT VERIFIED
