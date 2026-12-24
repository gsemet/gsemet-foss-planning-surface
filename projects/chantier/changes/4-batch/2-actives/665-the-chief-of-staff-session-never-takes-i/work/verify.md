# CR-665 verify: VERIFIED

Head: b7ea7036e3aeb01a7cc96caa4ad07e9e67f0fcd9

PR 706, base e8f7fb0 (CR-664's branch). Delta pass of the restack fce40a7..b7ea703. Claims 1 to 6 hold.
Claims 3, 4 and 6 are judged again, claims 1, 2 and 5 carried. macOS `just check` still pending at read time.
Not in the plan, not judged: whether an agent obeys the printed lines.

open: none

## Method

- Worktree at `b7ea7036`, clean (`git status --porcelain` empty). Previous judgment: `fce40a70`, base `19ec4d0`.
- `git range-diff 19ec4d0..fce40a70 e8f7fb0..b7ea7036`: commit 2 identical (`fce40a70 = b7ea7036`). Commit 1 (`1586fdcb ! e4811012`) differs only by an import context line in `brief.py` and by the resolved byte figures and docstrings of `test_brief_bytes.py` and `test_help_topics.py`.
- The base move also changed `brief.py` (a stderr warning when `--project` is absent), `chief-of-staff.md`, and model rows of the host files. Claims 3 and 4 were run again for that reason.
- Probe `work/scratch/v/delta.py`: the head's real CLI in throwaway repositories with their own `HOME`, and the base as a `git archive` of e8f7fb0. No board or watcher started. The throwaways and the base tree are removed.
- First run of the probe: 2 failed checks, both mine (it offered T3 Code the former `claude-sonnet-5-5`; the new base ships 5.6). With `claude-sonnet-5-6`: 32 ok, 0 failed.
- Outputs, user paths replaced: `verifier/evidence/delta-run-34.txt`, `delta-order-sizes.txt`; earlier `run-*.txt`.

## Claim 1: `seat take` with no `--title`, each host

Carried from fce40a7: the CR's `seat.py`, `session_title.py` and tests are unchanged, and the base changed no `set-own-title` row.

- `chantier seat take mcp:s-<host> --env Mac --link "[A thread](t3-thread://v2/env/demo)"`, on T3 Code, Claude and Copilot (`run-1.txt`, 39 ok, 0 failed): exit 0, the seat recorded with title `null`, then `title:`, `rename it now` (the first `means` of the host's row) and `then:` with the `--env` and `--link` given.
- `--title ""` counts as none; `--env Remote` gives `[Remote]`; with `--title` nothing new is printed; `seat get`, `seat leave` and the held-seat refusal are unchanged.
- Run again at b7ea703 (`delta-order-sizes.txt`): `seat take s-9 --env Mac` prints `seat s-9`, `batch-01: Chief of Staff transcript cl-other`, the three title lines, then the watch line. Exit 0.

## Claim 2: the printed `then:` line, run as printed

Carried from fce40a7: the code that prints and records the line is unchanged.

- `run-2.txt` (12 ok, 0 failed), by `sh` and Windows PowerShell 5.1: exit 0, no title line, title, env and link recorded unchanged.
- A `"` in `--link` is printed and recorded as `&quot;`, as the PR says. `pwsh`, Linux and macOS not run by me.

## Claim 3: only a direct batch, open or paused, numbers the Chief of Staff's title

Judged at b7ea703 (`delta-run-34.txt`, batches made by the real `open` and `close --yes`), `chantier seat take cl-demo --env Mac`:

| State | Title printed |
| --- | --- |
| foreman batch, paused | `[Battle] 💬 Demo · CoS` |
| direct batch, paused | `[Battle] 💬 Demo · CoS (Batch 01)` |
| either, closed | `[Battle] 💬 Demo · CoS` |
| second foreman batch | `[Battle] 💬 Demo · CoS` |
| second direct batch | `[Battle] 💬 Demo · CoS (Batch 02)` |

Running batches and a planning surface's project name: carried from fce40a7 (`run-34.txt`), same code.

## Claim 4: the briefs

Judged at b7ea703 (`delta-run-34.txt`): `brief chief-of-staff` and `brief foreman --epoch 1`, on Claude and, for batches opened on T3 Code, with `--offered claudeAgent/claude-sonnet-5-6`; all exit 0.

- Chief of Staff file: `session title: [Battle] 💬 Demo · CoS`, with ` (Batch 01)` on a direct batch.
- Foreman batch, output (just above `Read … whole, first.`) and file: `session title: [Battle] ⚙️ Demo · Foreman (Batch 01)`.
- Direct batch, output and file:

```text
session title (the Chief of Staff, steering): [Battle] 💬 Demo · CoS (Batch 01)
session title (a Foreman you start): [Battle] ⚙️ Demo · Foreman (Batch 01)
```

No title line with no batch, and the Griller's line unchanged: carried from fce40a7.

## Claim 5: the cards, host rows and code

Carried from fce40a7: the CR's lines in the cards, topics, host rows and code are unchanged by the range-diff.

- Checked again at b7ea703: `chief-of-staff.md` line 5 holds the start step and `titles` stays in "Rare cases" (now line 60); `git diff --quiet e8f7fb0..b7ea703 -- foreman.md AGENTS.md CONSTITUTION.md` exit 0; `foreman.md` line 6 keeps its title step; one `def session_title` (`commands/session_title.py:17`).
- A grep of the added source lines for host tool names, new arguments, network calls and writes matches only `import socket` and `socket.gethostname()`, the machine's name.
- `help titles first-turn foreman-start` and `host start-foreman` as judged at fce40a7.

## Claim 6: tests, byte figures and gates

Judged at b7ea703.

- Card totals, CRLF counted as LF, e8f7fb0 to b7ea703: `references/topics` 384,761 to 385,055, `references` 726,297 to 726,848. `TOPICS_TOTAL` 385_100 and `REFERENCES_TOTAL` 726_900 are those sizes rounded up to the next 100; the docstring gives the reason.
- Briefs, same repository: Chief of Staff 12,571 to 12,835 (+264), Foreman 8,043 to 8,101 (+58), only the card step and the `session title:` lines. Figures 12_700 to 12_900 and 8_172 to 8_300.
- No suite or gate run by me. `gh pr checks 706`, `headRefOid` b7ea7036, read after the probe:

```text
just check (ubuntu-latest)            pass
just check (windows-latest, 1/2, 2/2) pass
just check (macos-latest, 1/2, 2/2)   pending
just eval-dry-run (ubuntu, windows)   pass
just scenario (ubuntu-latest)         pass  run 51500795452, job 159158638816
```

- Long gate: the `just scenario (ubuntu-latest)` job, green at this head; `status` shows CR-665 `long gate exempt` on that rule, and `handoff CR-665` shows the head b7ea703. The local Windows `scenario` run is owed by the stack's top only, and CR-662 and others sit above CR-665.
- The tests of the specification's evidence 1 to 5 are in the diff (`test_session_titles.py`, `test_brief.py`).
