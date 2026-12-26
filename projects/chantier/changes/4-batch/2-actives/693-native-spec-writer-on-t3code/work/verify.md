# CR-693 verification (normal pass)

Result: VERIFIED (C1 to C6). C7 is not judged here.
Head: 8d2f77c5fe546572b9853a80cb5f5ffabfac07c0
Base: origin/main 72474399ac441a3310a5037b345778944fc04070 (also the merge base)
PR: https://github.com/gsemet/chantier/pull/752 (draft)

UNVERIFIED: "C7 gates" (the PR's CI, read by the Driver; six checks, one passed and five pending when read).
Note, not a failed claim: "C4 and one under-claim in the proof file" (native Fable 5.2 retro critics do exist on this machine).

## Setup

All at 8d2f77c5. `<wt>` is the CR's worktree, `<cr>` the CR folder, `<s>` = `<cr>/work/scratch`. CLI: `uv run --no-sync --project <wt> chantier`; `python -c "import chantier"` in that environment prints `<wt>/skills/chantier/scripts/cli/src/chantier/__init__.py`, so the worktree's code and rows ran. Scratch project `<s>/verifier-p` (own `git init`, demo CR in `changes/1-inbox/001-demo`, no `chantier.yaml`), removed at the end. `git -C <wt> status --short` empty after the pass.

## Claims

C1: PASS at 8d2f77c5. The three rows print as specified.

`chantier --project <s>/verifier-p host start-spec-writer` (session host T3 Code):

```text
host: t3code (this session)
start-spec-writer: Start the Spec-writer (proved)
  ... Several specifications at once: send their starts in one message.
  way: Agent (proved)
    `subagent_type: "chantier:spec-writer"`, also for a bare role name, and `run_in_background: false`: ...
    `model`: the printed one, by the alias `Agent` lists for it (`model-at-start`), always passed when one is printed.
    `effort`: the printed one; none printed: `high`.
  way: delegate_task (untested)
    Only for another provider's model, an id no listed `Agent` alias names, `inherit`, or a provider with no native subagent tool; say why.
    `delegate_task` with `role: "design"`, `mode: "async"`, `isolation: "shared"`, `task` carrying that prompt.
```

`host start-spec-critic`: same shape, `(proved)`, `chantier:spec-critic`, `run_in_background: false`, `delegate_task (untested)` with `role: "review"`, `mode: "async"`, the same limited cases.
`host start-retro-critic`: same shape, `(proved)`, `chantier:retro-critic`, `run_in_background: false`, `effort: see effort-at-start`, `delegate_task (untested)` with `role: "review"`, `mode: "wait"`, the same limited cases.

C2: PASS at 8d2f77c5. Both critic rows say `always passed when printed, so a critic never takes the parent's` (C1 output), and `brief` prints Fable 5.2.

`brief spec-critic <s>/verifier-p/changes/1-inbox/001-demo --offered claudeAgent/claude-fable-5-2 --provider claudeAgent`:

```text
=== start (not part of the prompt)
agent: spec-critic
model: claudeAgent/claude-fable-5-2 skipped=gemini-4-neon (not offered), gpt-6.2-astra (not offered), claude-opus-5-6 (not offered), gpt-6.1-sol (not offered)
```

`brief retro-critic --points <s>/verifier-p/points.md` with the same options: `agent: retro-critic`, the same `model:` line, `effort: medium`.
With Opus 5.6 and Sonnet 5.6 offered too, the spec critic still gets `claudeAgent/claude-fable-5-2 next=claudeAgent/claude-opus-5-6`. `brief spec-writer` prints `claudeAgent/claude-opus-5-6` and no effort. `chantier models` shows both critic lists from `(defaults)`, Fable 5.2 first.
`brief` wrote its brief files in the scratch project's `.git` only; no batch record or planning file of the live surface was touched.

C3: PASS at 8d2f77c5. The new test passes on the head's rows and fails on the base's. This is the one test run here, as the CR adds it.

`python -m pytest -p no:cacheprovider -q <wt>/.../tests/test_host_rows.py -k spec_writer_and_critics`:

```text
3 passed, 36 deselected in 2.43s
```

Same test through `work/verifier/run_base.py`, which points `host_rows.skill_dir` at a folder holding `git show origin/main:skills/chantier/references/hosts/t3code.json` (blob `e97604a5`, `git hash-object` of the copy matches):

```text
FAILED ...[spec-writer]  FAILED ...[spec-critic]  FAILED ...[retro-critic]
test_host_rows.py:234: ValueError: not enough values to unpack (expected 2, got 0)   (the base rows have no ways)
3 failed, 36 deselected in 1.77s
```

C4: PASS at 8d2f77c5. All four rows of section 3 match their records, read with `work/verifier/check_transcripts.py` (meta, transcript and the parent's tool call).

| Session, agent | type, shape, entrypoint | meta model / run | parent call (model, `run_in_background`, effort) | call to end | Code version |
|---|---|---|---|---|---|
| b3be5b00, agent-a8101c5517bf12a7f | spec-writer, foreground, t3-code | claude-opus-5-5 (not named) / claude-opus-5-5 | none, False, none; parent opus-5-5 | 248 s (reply at 170 s, `SendMessage` at 205 s) | 2.1.347 |
| ff244635, agent-a47f404ca070d5b90 | spec-critic, foreground, t3-code | fable / claude-fable-5-2 | fable, False, none; parent sonnet-5-5 | 160 s | 2.1.340 |
| ff244635, agent-aa9c52a0e9db62ba2 | spec-critic, foreground, t3-code | fable / claude-fable-5-2 | fable, False, none; parent sonnet-5-5 | 207.8 s (written 207) | 2.1.340 |
| 6a961e37, agent-af52c7e515931148d | retro-critic, foreground, t3-code | claude-opus-5-5 (not named) / claude-opus-5-5 | none, False, none; parent sonnet-5-5 | 51.8 s (written 51) | 2.1.336 |

Replies of all four ran at effort `medium`, on Windows. Counts in the chantier project's folder: 4 foreground spec-writers, 2 spec critics, 3 retro critics on T3 Code, as written. The earlier trial `41d73ddb` is still under `start-driver`. `agents/retro-critic.md` named `claude-opus-5-5` until 2026-12-08.

Under-claim (`work/verifier/check_fable_retro.py`): the `start-retro-critic` section says "Not seen: a native retro critic on Fable 5.2 on this host; a `model` or an `effort` passed at the start". Three such starts are on this machine, in eval workspaces and not in the chantier project's folder the specification read: sessions 36b91c73 (2026-12-09), 163df353 (2026-12-12), 9234448d (2026-12-17). Each: entrypoint `t3-code`, `Agent`, `chantier:retro-critic`, `model: "fable"`, `effort: "medium"`, `run_in_background: false`, parent sonnet-5-5, replies claude-fable-5-2. The sentence is the one section 3 of the specification asks for, and it claims less than was seen, so C4 holds; it is inaccurate and can be corrected.

C5: PASS at 8d2f77c5. Case-insensitive search for "in the background" over `*.md` and `*.json`, then `background` over `skills/**`.
In the cards, topics, `README.md`, `CONTRIBUTING.md` and `docs/use-cases.md`, no text says that on T3 Code the spec-writer or spec critic starts in the background. `grill-specify.md` and `grill-critic-steps.md` send to the host row ("says whether it runs in the background"). `docs/use-cases.md` keeps "in the background" and adds at once "On T3 Code with a Claude model it does not". The Claude Code and Copilot rows keep background starts, as intended.
Outside C5's scope, seen and not judged: `clients/web/js/i18n/en-help.js` lines 20 and 83 (the board's help) still say the spec-writer writes "in the background" and "you are not asked to wait for them"; the all-hosts diagram texts (out of scope by the specification) say the same.

C6: PASS at 8d2f77c5. `git diff --name-status origin/main HEAD -- .../hosts/claude-code.json .../hosts/copilot.json config/chantier.defaults.yml agents com.github.copilot/agents` prints nothing. `work/verifier/compare_rows.py` on the base and head `t3code.json`:

```text
other top-level keys equal: True
rows base/head: 61 61
same order of capabilities: True
changed rows: ['start-spec-writer', 'start-spec-critic', 'start-retro-critic']
(each) capability/name/roles unchanged: True
```

The 15 changed files are the docs, cards, topics, proofs, `t3code.json` and two tests; `concepts.md` (one sentence: a host row may name a default effort) goes with the settled `high` default.

C7: UNVERIFIED by this pass, on purpose: the gates are the PR's CI, read by the Driver. `gh pr checks 752` at 8d2f77c5: `just eval-dry-run (ubuntu-latest)` pass; `just check (ubuntu-latest)`, `just check (windows-latest, 1/2)`, `just check (windows-latest, 2/2)`, `just eval-dry-run (windows-latest)`, `just scenario (ubuntu-latest)` pending. `chantier log CR-693` records no long gate pass at this head, and none was run here.

## Matrix and settled points

T3 Code with a Claude model: `Agent`, foreground, model named (C1, C2). Other provider or `inherit`: `delegate_task`, stated by the rows (C1), not started here. Claude Code and Copilot: unchanged (C6). The defaults of `02-answers.md` are in the rows: `high` when no effort is printed (spec-writer, spec critic), several spec-writer starts in one message. No native start was made by this pass. No image captured.
