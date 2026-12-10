# CR-608 verification

Head: 37f6922db0915a4ff004e8eeaae7f4487527b966

Base: 39568d209de53500e5ce1b81d7e54c0fad81e0bf (CR-604's branch). All claims below are judged at 37f6922 unless a line says otherwise. Commands run in the worktree.

## 0. Head and diff

- `git rev-parse HEAD` -> `37f6922db0915a4ff004e8eeaae7f4487527b966`; `git status --porcelain` empty; `git ls-remote origin` for the CR's branch gives the same SHA.
- `git diff --stat <base>...HEAD`: `scenario/README.md | 7`, `scenario/run_scenario.py | 10`, 2 files, 11 insertions, 6 deletions. No card, AGENTS.md or CONTRIBUTING.md change (welcome-ops-Q2).

## 1. No hard-coded figure is left (spec evidence 1) - proved

- `grep -n "== 28\|== 8\b\|28 ops\|8 topics" scenario/run_scenario.py scenario/README.md` -> no output, `grep exit=1`.
- Same pattern at the base (`git grep ... 39568d20`) finds `README.md:651` and `run_scenario.py:2053-2055`, so the pattern does match the old text.

## 2. The condition reads protocol from the checkout under test (spec evidence 3) - proved

`git diff <base>...HEAD`, `board_api`:

```
+    src = str(SKILL / "scripts" / "cli" / "src")
+    if src not in sys.path:
+        sys.path.insert(0, src)
+    from chantier.board.api import protocol
...
+          welcome.get("protocol") == 1 and len(welcome.get("ops", [])) == len(protocol.OPS)
+          and len(welcome.get("topics", [])) == len(protocol.TOPICS) and "board.get" in welcome["ops"]
           and welcome["server"]["pid"] == seen.get("pid"), str(welcome)[:300])
```

- The check's text names no number; `protocol == 1`, `board.get` and the PID comparison are unchanged.
- The same import, run with `uv run --locked python -c "... from chantier.board.api import protocol ..."`, resolves to `skills\chantier\scripts\cli\src\chantier\board\api\protocol.py` under this worktree: `OPS 28 TOPICS 8` (`protocol.OPS`/`TOPICS` are `tuple(sorted(OP_ARGS/TOPIC_ARGS))`).
- README paragraph now says "the ops and topics counted are those of `protocol.OPS` and `protocol.TOPICS`, the probe's PID".

## 3. The real flow passes the welcome check at this head (spec evidence 2 and 4) - proved

- `gh api repos/gsemet/chantier/actions/jobs/149207116792`: `just scenario (ubuntu-latest)`, `head_sha` 37f6922db0915a4ff004e8eeaae7f4487527b966, `completed`, `success`.
- Job log (`work/scratch/artifacts-48562155170/scenario-ubuntu.log`): `HEAD is now at 3e5a8fa Merge 37f6922... into 39568d20...` (the base is the head's parent, so the tree is the head's); `just scenario` runs every unit; `ok  surface-board (github): 401/401 checks, 477.9 s` (budget 780 s); all nine units ok.
- The job log prints unit totals, not check lines. The welcome check is among the 401: `board_api` is called with no condition in that unit (`run_scenario.py:4426`), a failed `check()` counts as a fail, and the local transcript of the same patch shows `- [x] the WebSocket with the cookie from the board's own origin gets `welcome`: protocol 1, the ops and topics of `protocol.OPS` and `protocol.TOPICS`, the server's PID as the probe's` (carried from 20b1037: same `git patch-id --stable` 6737241368e8e3b615c99164f1ab78a76474839c as 37f6922; log `work/gates/scenario-surface-board-r1.log`, `401/401`, line 379; unit files `scenario/results/20261210-140950-37564`).
- No local run of the unit was made by the Verifier: the CI job above is at this head.

## 4. Fast gate - proved

`just check-changed 39568d209de53500e5ce1b81d7e54c0fad81e0bf` at 37f6922: ruff format and check pass, mypy `no issues found in 647 source files`, `uv lock --check` ok, biome ok, `232 passed in 7.87s` (20 of 225 test files), release notes ok, exit 0.

## 5. CI check list at the head (`gh pr checks 621`)

pass: ubuntu check, windows check 1/2 and 2/2, macOS check 1/2, eval-dry-run ubuntu and windows, scenario ubuntu. pending at the time of writing: `just check (macos-latest, 2/2)`. Not the long gate; "CI green" is unchecked in the PR body.

## 6. Long gate

The project's long gate is the CI job of claim 3: green at the head. No local `chantier gate CR-608 scenario` pass exists at 37f6922 and none is claimed (`handoff CR-608` shows the box unchecked; `status` reads `long gate owed: none`). Windows was not run on the whole scenario at this head.

## 7. PR description (as posted on PR 621) - proved

- `gh pr view 621 --json body` equals `work/pr-body.md` (only a trailing newline differs); head 37f6922, base CR-604's branch.
- Summary, Deliverables, Changes, Impacts match the diff (claims 1, 2).
- "just check-changed passed, surface-board 401/401" before the commit and rebase: Driver's note `coder r1 done: surface-board unit 401/401, check-changed pass`, gate log; patch unchanged (claim 3).
- "Review: approved at `37f6922` (carried from `acba73e`)": `log CR-608` has `r1 inspector approved at acba73e9...` (the base HEAD the diff was reviewed on), `committed as 20b1037`, `moved e5e0b67..37f6922 (clean rebase onto CR-604)`; patch-id of 20b1037 equals 37f6922's.
- Known gaps: 1061.3 s against 780 s is the local gate log's `over budget` line; the diff adds no `check` or step to the unit; "ran in CI on Linux only" holds at this head.
- Verified and CI green boxes unchecked, as they should be before this note.

VERIFIED
