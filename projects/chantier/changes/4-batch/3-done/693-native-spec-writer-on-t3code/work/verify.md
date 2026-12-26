# CR-693 verification (repeat pass: restack with a resolved conflict)

Result: VERIFIED (C1 to C6, and the restack). C7 is not judged here.
Head: d46ebab577566a51c183d66ec5393cd9bb61592a
Base: 129930463329c37f593bb51de5f1b95b2da1904e (CR-692's branch); previous pass: 8d2f77c on 7247439
PR: https://github.com/gsemet/chantier/pull/752 (draft)

UNVERIFIED: "C7 gates" (the PR's checks at d46ebab: one passed, five pending; no local `scenario` pass at this head).
Note, not a failed claim: "C4 and one under-claim in the proof file" (native Fable 5.2 retro critics do exist on this machine).
open: none but the two above

## Setup

`<wt>` is the CR's worktree, `<cr>` the CR folder, `<s>` = `<cr>/work/scratch`. This pass: judged at d46ebab, worktree code (`python -c "import chantier"` in `<wt>`'s environment prints `<wt>/skills/chantier/scripts/cli/src/chantier/__init__.py`); `git -C <wt> status --short` empty after the pass. Claims carried from 8d2f77c were proved there with `uv run --no-sync --project <wt> chantier` on a scratch project `<s>/verifier-p`, removed at the end of that pass.

## Restack and resolved conflict (d46ebab)

PASS at d46ebab577566a51c183d66ec5393cd9bb61592a.

`git range-diff 7247439..8d2f77c 1299304..d46ebab`: one commit, `8d2f77c5 ! d46ebab5`. The only changed lines are in `test_help_topics.py`, the two size figures and their comment; every other hunk of the CR's patch is the same.

```text
+-TOPICS_TOTAL = 396_100
 -REFERENCES_TOTAL = 749_800
++# CR-693 raised REFERENCES_TOTAL by the ways of the T3 Code rows of the spec-writer and the critics,
++# and, stacked on CR-692, TOPICS_TOTAL by the lines of its own three topics.
++TOPICS_TOTAL = 396_500
 +REFERENCES_TOTAL = 753_200
```

The CR changes what the budget check covers, so that one test was run here (the card's exception), with the CR's new test beside it; nothing else of the suite. `python -m pytest -p no:cacheprovider -v <wt>/.../test_help_topics.py::test_the_cards_stay_within_their_totals <wt>/.../test_host_rows.py::test_the_t3code_spec_writer_and_critics_start_by_a_foreground_agent`:

```text
test_the_cards_stay_within_their_totals PASSED
...start_by_a_foreground_agent[spec-writer] PASSED  [spec-critic] PASSED  [retro-critic] PASSED
4 passed in 20.13s
```

Sizes measured apart (CRLF as LF): `references/topics 396437` (figure 396_500), `references 752658` (figure 753_200). The topics figure is on neither side of the conflict and is needed: 396_437 exceeds CR-692's 396_100.

## Claims

C1: PASS, carried from 8d2f77c: the CR's `t3code.json` hunks are identical in the range-diff, and the new base changes no host file.

`chantier --project <s>/verifier-p host start-spec-writer` (session host T3 Code), at 8d2f77c:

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

C2: PASS, carried from 8d2f77c: the CR's rows are unchanged and the restack touches no model list.

Both critic rows say `always passed when printed, so a critic never takes the parent's` (C1 output). `brief spec-critic <s>/verifier-p/changes/1-inbox/001-demo --offered claudeAgent/claude-fable-5-2 --provider claudeAgent`, at 8d2f77c:

```text
=== start (not part of the prompt)
agent: spec-critic
model: claudeAgent/claude-fable-5-2 skipped=gemini-4-neon (not offered), gpt-6.2-astra (not offered), claude-opus-5-6 (not offered), gpt-6.1-sol (not offered)
```

`brief retro-critic --points <s>/verifier-p/points.md`, same options: `agent: retro-critic`, the same `model:` line, `effort: medium`. With Opus 5.6 and Sonnet 5.6 offered too, the spec critic still gets `claudeAgent/claude-fable-5-2 next=claudeAgent/claude-opus-5-6`.

C3: PASS. Head side judged again at d46ebab (3 passed, above). Base side carried from 8d2f77c: the new base leaves `hosts/t3code.json` as the old base had it.

At 8d2f77c, the same test through `work/verifier/run_base.py`, on `git show origin/main:skills/chantier/references/hosts/t3code.json` (blob `e97604a5`):

```text
FAILED ...[spec-writer]  FAILED ...[spec-critic]  FAILED ...[retro-critic]
test_host_rows.py:234: ValueError: not enough values to unpack (expected 2, got 0)   (the base rows have no ways)
3 failed, 36 deselected in 1.77s
```

C4: PASS, carried from 8d2f77c: the CR's proof-file hunks are unchanged and the transcripts are past records.

All four rows of section 3 match their records, read with `work/verifier/check_transcripts.py` (meta, transcript and the parent's tool call).

| Session, agent | type, shape, entrypoint | meta model / run | parent call (model, `run_in_background`, effort) | call to end | Code version |
|---|---|---|---|---|---|
| b3be5b00, agent-a8101c5517bf12a7f | spec-writer, foreground, t3-code | claude-opus-5-5 (not named) / claude-opus-5-5 | none, False, none; parent opus-5-5 | 248 s (reply at 170 s, `SendMessage` at 205 s) | 2.1.347 |
| ff244635, agent-a47f404ca070d5b90 | spec-critic, foreground, t3-code | fable / claude-fable-5-2 | fable, False, none; parent sonnet-5-5 | 160 s | 2.1.340 |
| ff244635, agent-aa9c52a0e9db62ba2 | spec-critic, foreground, t3-code | fable / claude-fable-5-2 | fable, False, none; parent sonnet-5-5 | 207.8 s (written 207) | 2.1.340 |
| 6a961e37, agent-af52c7e515931148d | retro-critic, foreground, t3-code | claude-opus-5-5 (not named) / claude-opus-5-5 | none, False, none; parent sonnet-5-5 | 51.8 s (written 51) | 2.1.336 |

Replies of all four ran at effort `medium`, on Windows. Counts in the chantier project's folder: 4 foreground spec-writers, 2 spec critics, 3 retro critics on T3 Code, as written.

Under-claim (`work/verifier/check_fable_retro.py`): the `start-retro-critic` section says "Not seen: a native retro critic on Fable 5.2 on this host; a `model` or an `effort` passed at the start". Three such starts are on this machine, in eval workspaces the specification did not read: sessions 36b91c73 (2026-12-09), 163df353 (2026-12-12), 9234448d (2026-12-17), each `t3-code`, `chantier:retro-critic`, `model: "fable"`, `effort: "medium"`, `run_in_background: false`, replies claude-fable-5-2. The sentence claims less than was seen, so C4 holds.

C5: PASS, carried from 8d2f77c: the CR's text hunks are unchanged; what the base changed alone touches no claim.

At 8d2f77c, case-insensitive search for "in the background" over `*.md` and `*.json`, then `background` over `skills/**`: no card, topic, `README.md`, `CONTRIBUTING.md` or `docs/use-cases.md` text says that on T3 Code the spec-writer or spec critic starts in the background. `grill-specify.md` and `grill-critic-steps.md` send to the host row. `docs/use-cases.md` keeps "in the background" and adds "On T3 Code with a Claude model it does not". Outside C5's scope, seen and not judged: `clients/web/js/i18n/en-help.js` lines 20 and 83 and the all-hosts diagram texts still say "in the background".

C6: PASS at d46ebab. `git diff --name-status 1299304 d46ebab -- skills/chantier/references/hosts/claude-code.json skills/chantier/references/hosts/copilot.json config/chantier.defaults.yml agents com.github.copilot/agents` prints nothing.

The other T3 Code rows, carried from 8d2f77c (same CR hunks, `t3code.json` not changed by the new base): `work/verifier/compare_rows.py`:

```text
other top-level keys equal: True
rows base/head: 61 61
same order of capabilities: True
changed rows: ['start-spec-writer', 'start-spec-critic', 'start-retro-critic']
(each) capability/name/roles unchanged: True
```

C7: UNVERIFIED. `gh pr checks 752` at d46ebab: `just eval-dry-run (ubuntu-latest)` pass; `just check (ubuntu-latest)`, `just check (windows-latest, 1/2)`, `just check (windows-latest, 2/2)`, `just eval-dry-run (windows-latest)`, `just scenario (ubuntu-latest)` pending (run 51896877048). The pass of all six noted at 8d2f77c is not a proof for this head. `handoff CR-693` shows `[ ] long gate passed` at d46ebab; the local `scenario` run was not made by this pass: `status` of the batch reads `long gate owed: CR-693 (the Foreman)`.

## Matrix and settled points

T3 Code with a Claude model: `Agent`, foreground, model named (C1, C2). Other provider or `inherit`: `delegate_task`, stated by the rows (C1), not started. Claude Code and Copilot: unchanged (C6). Defaults of `02-answers.md`: `high` when no effort is printed, several spec-writer starts in one message. No native start was made. No image captured.
