# CR-575 verification

Head: 27e32e2bdfdc1c20ca7a08703a94c66c048d42d8

Previous judgment: b1dc84e, NOT VERIFIED on claims 8 and 9. Move since: one wording commit in `docs/proofs/t3code.md`,
then a clean rebase onto f7d54c28 (CR-574, with c0f6675a). CR-575's commits: `f7d54c28..27e32e2`.
Evidence: `verifier/evidence/` (`head-27e32e2-*`). `<sub>` = a session's `subagents/` folder in the Claude project folder.

## The move

- At 27e32e2. `git patch-id --stable` of `git show e5cc027f` and `git show 27e32e2`: both `252d3c74...`.
  `git range-diff 6152bb78..e5cc027f f7d54c28..985bd731`: `b1dc84e6 = 985bd731`.
- At 27e32e2. `git diff --name-only 6152bb78 f7d54c28 -- <hosts rows> <cli src> <test_host_rows.py> <host-sessions-t3code.md>`: empty.

## Claims

1. PASS, at 27e32e2. Driver and worker told apart.
   `CHANTIER_HOST=t3code ... chantier host start-driver`: "A Driver, from the steering session: `delegate_task` ...";
   way `Agent (proved)`: `subagent_type: "chantier:<role>"`, `run_in_background: false`; way `delegate_task (untested)`.

2. PASS, at 27e32e2. `host model-at-start|start-generic-agent|fallback-start|agent-ids|models` send workers to `Agent`
   (`head-27e32e2-*.txt`). The scan of the other rows: carried from b1dc84e: rows file unchanged by the move.

3. PASS, at 27e32e2. `git diff --stat f7d54c28..HEAD -- agents com.github.copilot .../cr-workers.md`: empty.
   The one card in CR-575's diff is `topics/host-sessions-t3code.md`.

4. PASS, at 27e32e2. `git diff --stat f7d54c28..HEAD -- evals`: empty (the `evals/` changes are the base's).

5. PASS, carried from b1dc84e: cause read from the transcripts of runs 6 and 8; the move changes none of them.

6. PASS, at 27e32e2. `pytest .../test_host_rows.py -q`: `31 passed`. Same test over `git archive f7d54c28`:
   `1 failed, 30 passed` (`test_the_t3code_driver_starts_by_delegate_task_and_its_worker_by_agent`, AssertionError).

7. PASS, at 27e32e2 (`head-27e32e2-transcripts.txt`). Session `085e058f`:
   `agent-a06e80bfadf841004` meta `chantier:investigator`, `foreground`, `claude-sonnet-5-5`, `modelNotNamed: true`,
   parent call `Agent` with `run_in_background: False`, no `model`; first call reads `CR-575-investigator.md`.
   `agent-a26ea7239e82083dd` meta `chantier:coder`, `foreground`, `model: opus`; replies `claude-opus-5-5` (59); reads the coder brief.
   Parent replies all `claude-sonnet-5-5`; entrypoint `t3-code`.

8. PASS (failed at b1dc84e), at 27e32e2. The proof no longer rests "not the parent's" on the investigator start, and says that
   its model is also the parent's. It cites session `41d73ddb`, `agent-ad9fdb1e6401a1b51`; meta and transcript read:
   `chantier:retro-critic`, `foreground`, `claude-opus-5-5`, `modelNotNamed: true`, 18 child replies `claude-opus-5-5`,
   parent `Counter({'claude-sonnet-5-5': 260})`, call `Agent` without `model`, `run_in_background: False`,
   entrypoint `t3-code`, 2026-12-01. `grep ^model agents/retro-critic.md`: `claude-opus-5-5`.

9. PASS (failed at b1dc84e), at 27e32e2. `host start-driver|models` read against `docs/proofs/t3code.md`:
   - `Agent` way: `chantier:<role>`, foreground, a printed `opus`, no `model`: cited (claims 7, 8).
   - user-named agent: "Not tried: passing an agent the user named, as printed."
   - other provider's own subagent tool; `delegate_task` worker way: "never tried" / "untested".
   - `models`, `<provider>/<model>` on the parent's provider: "Not tried (CR-575, 2026-12-03)" under `## models`.
   - other aliases, explicit `inherit`, id with no alias, the model-list rule: listed under `## model-at-start`.
   - generic worker and fallback model: listed under their sections.
   The row marks stay `proved`; the untried parts are said in the proof file, as spec item 4 allows.

10. PASS, at 27e32e2. PR description: `gh pr view 568 --json body,headRefOid,baseRefName`: head `27e32e2`, base `main`,
    body equal to `work/pr-body.md`. Table, files, one test and Known gaps agree with the diff and claims 1 to 9.
    "approved ... carried from e5cc027": same patch-id (above). Gate line: `work/gates/check-27e32e2b.log`,
    `3773 passed, 39 skipped`. The "Every Driver seen..." sentence: carried from b1dc84e: claim 5.

11. PASS, at 27e32e2. `gh pr checks 568`: `just check` (ubuntu, macos, windows), `just scenario (ubuntu-latest)`,
    `just eval-dry-run (ubuntu-latest)`: pass. No gate run by the Verifier; no local Windows scenario at this head
    (stack batch, owed by the top of the stack; the PR's Known gaps says so).

Not provable before merge: that a Driver reading the new rows starts natively (the PR marks it UNVERIFIED).

VERIFIED
