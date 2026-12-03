# CR-575 verification

Head: b1dc84e6a882690bf513519c1a6684149df0a39a

All claims judged at b1dc84e. Base: 6152bb78. Evidence files are in `verifier/evidence/`.
`<sub>` = the main checkout's Claude project folder, session `085e058f-...`, `subagents/`.

## Claims

1. PASS. Item 1, Driver and worker told apart in `start-driver`.
   Command: `CHANTIER_HOST=t3code uv run --no-sync --project <worktree> chantier host start-driver` (`after-start-driver.txt`).
   Output: "A Driver, from the steering session: `delegate_task` ..."; way `Agent` (proved): `subagent_type: "chantier:<role>"`,
   `run_in_background: false`; way `delegate_task` (untested): only another provider's model, an id no alias names, or no native tool; "say why in the Driver's note".
   Before (base source via `git archive 6152bb78`, `before-start-driver.txt`): one `delegate_task` mean for Drivers and workers.
   The id-with-no-alias and no-native-tool cases go beyond the spec's "only another provider's model"; the PR states the first two choices.

2. PASS. Item 2, the other rows. Commands: `host model-at-start|start-generic-agent|fallback-start|agent-ids|models` (`after-*.txt`, `before-*.txt`).
   Workers go to `Agent` in each; before, each sent them to `delegate_task` or said "inherits the active thread".
   A scan of `t3code.json` for rows naming `delegate_task`/`task_*`/`t3_thread*` shows the rest serve Drivers, the Foreman,
   the Spec-writer, Spec critic or Retro critic (started by steering sessions), not a Driver's worker.

3. PASS. Item 3. `git diff 6152bb78..HEAD`: the one card touched is `topics/host-sessions-t3code.md` (host-specific), now native `Agent`.
   `cr-workers.md` and `agents/` unchanged (`git diff --stat 6152bb78..HEAD -- agents .../cr-workers.md`: empty).

4. PASS. Item 5, no audit rule change: `git diff --stat 6152bb78..HEAD -- evals`: empty.

5. PASS. Cause confirmed from runs 6 and 8 (spot check of the transcripts of 03f17eb8, cdbb7d0a, a58a1a80):
   each reads a start row before its first `delegate_task` (4, 8 and 5 delegations). Counts match `investigator/investigation.md`.

6. PASS. The new test fails on the base's rows and passes at head.
   Base: head's `test_host_rows.py` over the base source, `pytest -k t3code_driver_starts`: `1 failed`,
   AssertionError on `start.means[0].startswith("A Driver, from the steering session: ...")`.
   Head: `pytest skills/chantier/scripts/cli/tests/test_host_rows.py -q`: `31 passed`.

7. PASS. Spec evidence, a real native start with a chantier agent type reading its brief.
   `<sub>/agent-a06e80bfadf841004` meta: `chantier:investigator`, `foreground`, `claude-sonnet-5-5`, `modelNotNamed: true`;
   first call `Read .../CR-575-investigator.md`, result not an error (starts "# Investigator").
   `<sub>/agent-a26ea7239e82083dd`: `chantier:coder`, `foreground`, `model: opus`, 59 replies all `claude-opus-5-5`; first call reads the coder brief, no error.
   The Driver's `Agent` calls pass `run_in_background: False` (`driver-agent-calls.txt`). This Verifier run is one more
   (`agent-a4339c45efbf542a0`, `chantier:verifier`, foreground, `native-workers.txt`).
   The Driver session's agent listing names `general-purpose` among its types: listed, still never started.

8. FAIL. `docs/proofs/t3code.md`, `## start-driver`: `model: "claude-sonnet-5-5"` "(the agent file's, not the parent's)".
   The cited start cannot show "not the parent's": the parent Driver also ran `claude-sonnet-5-5`.
   Command: count of `message.model` in `085e058f-....jsonl`: `Counter({'claude-sonnet-5-5': 99})`;
   `agents/investigator.md`: `model: claude-sonnet-5-5`; `agents/cr-driver.md`: the same.
   `## model-at-start` rests the "no `model`" case on the same start ("see `start-driver`").
   The behaviour itself is true, shown elsewhere on T3 Code (entrypoint `t3-code`): session `41d73ddb`,
   `agent-ad9fdb1e6401a1b51`, `chantier:retro-critic`, `modelNotNamed: true`, parent `claude-sonnet-5-5`,
   child `claude-opus-5-5` = `agents/retro-critic.md`'s model (`model-without-name.txt`). The proof does not cite it.

9. FAIL. Item 4, "`proved` only for what was tried for real; otherwise say what was not".
   - Way `Agent`, marked proved, says "An agent the user named is passed as printed". Neither start used a user-named agent
     (both `chantier:<role>`, `native-workers.txt`), and `grep -n "user named|as printed|named agent" docs/proofs/t3code.md`: no match.
     The PR's "Not tried" list omits it too.
   - Row `models`, marked proved, gained the `<provider>/<model>` native route. `## models` still reads only
     "Proved (2026-11-29, macOS, T3 Code): `orchestrator_capabilities` returned ..."; `grep -n "<provider>"`: no match.
     The PR's Known gaps admits it; the row and the proof file do not.

10. PASS. PR description, apart from claim 9: `gh pr view 568`: head `b1dc84e6`, base `6152bb78`; summary, table and test claim match claims 1, 2, 6.

11. CI, read with `gh pr view 568` at b1dc84e: `just scenario (ubuntu-latest)`, `just check (ubuntu-latest)`,
    `just eval-dry-run (ubuntu-latest)` SUCCESS; `just check` macos and windows IN_PROGRESS then. No gate run by the Verifier.

Not provable before merge: that a Driver reading the new rows starts natively (the batch's closing cost eval).

Fix for 8 and 9, wording only in `docs/proofs/t3code.md`: drop "not the parent's" or cite the `41d73ddb` start;
say that a user-named agent and the same-provider `<provider>/<model>` route were not tried.

NOT VERIFIED
