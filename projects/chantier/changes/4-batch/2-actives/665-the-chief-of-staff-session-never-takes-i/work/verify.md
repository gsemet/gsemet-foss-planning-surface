# CR-665 verify: VERIFIED

Head: fce40a70e667cf301df60846f184ba007ebe940d

PR 706, base 19ec4d0 (CR-661's branch). Claims 1 to 6 are proved by the head's real CLI, its diff and the forge's check list.
Not in the plan, not judged: whether an agent obeys the printed lines.

open: none

## Method

All claims are judged at `fce40a70e667cf301df60846f184ba007ebe940d` (worktree clean, `git status --porcelain` empty).
The CLI is the head's (`<head>/.venv` console script, source in `<head>`), run in throwaway git repositories under `scratch:`, each with its own `HOME`, config folders and a local bare `origin`. The host is detected from the host's own variables (`T3CODE_THREAD_ID`, `CLAUDE_CODE_ENTRYPOINT`, `COPILOT_CLI`), not from `CHANTIER_HOST`. The base for before and after is a `git archive` of 19ec4d0 in scratch. No board or watcher was started. The real `seat.json` has the same SHA-256 before and after. The throwaways are removed; the two probe scripts stay in `work/scratch/v/`.

Raw outputs, user paths replaced, in `verifier/evidence/`: `run-1.txt`, `run-2.txt`, `run-34.txt`, `run-34b.txt`, `run-order-sizes.txt`.

`run-34.txt` ends with 8 failed checks, all from my probe, none from the CR: T3 Code's `--offered` on a batch recorded on Claude (exit 2), and `pause` and `close` refused while a CR was queued, so the paused and closed states were never reached. `run-34b.txt` reruns those cases by valid routes: 32 ok, 0 failed.

## Claim 1: `seat take` with no `--title`, each host (fce40a7)

Command: `chantier seat take mcp:s-<host> --env Mac --link "[A thread](t3-thread://v2/env/demo)"` (`run-1.txt`, 39 ok, 0 failed). T3 Code:

```text
seat mcp:s-t3code
title: none given; this session's title is "[Battle] 💬 Demo · CoS"
rename it now ($CHANTIER host set-own-title): `t3_thread_update` with `action: "rename"` and `title: "[Battle] 💬 Demo · CoS"` (omit `threadId` for the current thread).
then: $CHANTIER seat take mcp:s-t3code --env Mac --title "[Battle] 💬 Demo · CoS" --link "[A thread](t3-thread://v2/env/demo)"
watch: (watcher start line)
exit 0
seat.json: session mcp:s-t3code, env Mac, title null, link as given
```

- Claude and Copilot give the same, each with the first `means` of `set-own-title` read from the head's `claude-code.json` and `copilot.json`. Copilot prints the row's sentence as is.
- `--title ""` on each host: the three lines, title recorded `null`, `then:` without `--env` and `--link`.
- `--env Remote`: `[Remote] 💬 Demo · CoS`.
- With `--title` (the exact one, and `anything else`): `seat s-t` and the watch line only, the same lines as the base CLI; the title is recorded as given. Base with no title prints no title line.
- Unchanged: a seat held by another exits 2 with its text and keeps the seat; `seat get` and `seat leave` print no title line.
- Order with a transcript line (`run-order-sizes.txt`): `seat`, `batch-01: Chief of Staff transcript …`, the three lines, then the watch line. On a planning surface the planning sync line stays last (`run-34.txt`).

## Claim 2: the printed `then:` line, run as printed (fce40a7)

`$CHANTIER` alone replaced by the head's CLI; the rest of the line untouched; run by `sh` and by Windows PowerShell 5.1 (`run-2.txt`, 12 ok, 0 failed). Each run exits 0, prints no title line and records title, env and link.

```text
then: $CHANTIER seat take mcp:demo-thread --env Mac --title "[Battle] 💬 Demo · CoS" --link "[L'état](t3-thread://v2/env/demo)"
seat.json (sh and PowerShell): env "Mac", title "[Battle] 💬 Demo · CoS", link "[L'état](t3-thread://v2/env/demo)"
```

- Also: a curly apostrophe with `$HOME`, backticks and `$(id)`; `& | ; %PATH% < > !` with env `My Mac's`; no env and no link; a project folder named ``my $pro's `x``. All recorded unchanged.
- One difference, by design and named in the PR's Autonomous decisions: a `"` in `--link` is printed, and then recorded, as `&quot;`.
- Not run by me: `pwsh` (not installed here), Linux and macOS. CI's `just check` passes there (below); its log was not read for the shells found.

## Claim 3: the Chief of Staff's title names only a direct batch, open or paused (fce40a7)

Batches opened by the real `open`, `pause` not needed: a batch opened with no CR is born paused (`run-34.txt`, `run-34b.txt`).

| State, as `batch.json` reads | Title printed by `seat take` |
| --- | --- |
| no batch | `[Battle] 💬 Demo · CoS` |
| running, steering foreman | `[Battle] 💬 Demo · CoS` |
| paused, steering foreman | `[Battle] 💬 Demo · CoS` |
| running, steering direct | `[Battle] 💬 Demo · CoS (Batch 01)` |
| paused, steering direct | `[Battle] 💬 Demo · CoS (Batch 01)` |
| direct batch closed by `close --yes` | `[Battle] 💬 Demo · CoS` |
| second direct batch | `[Battle] 💬 Demo · CoS (Batch 02)` |

On a planning surface, `--project myproj seat take s-p` gives `[Battle] 💬 Myproj · CoS`.

## Claim 4: the briefs (fce40a7)

`brief chief-of-staff` and `brief foreman --epoch 1` (on T3 Code with `--offered`), batches recorded on Claude and on T3 Code, read with each host's variables.

- `brief chief-of-staff` file: `session title: [Battle] 💬 Demo · CoS`, with ` (Batch 01)` on a direct batch, open and paused.
- Foreman batch, output (just above `Read … whole, first.`) and file: `session title: [Battle] ⚙️ Demo · Foreman (Batch 01)`.
- Direct batch, output and file:

```text
session title (the Chief of Staff, steering): [Battle] 💬 Demo · CoS (Batch 01)
session title (a Foreman you start): [Battle] ⚙️ Demo · Foreman (Batch 01)
```

- No batch: `brief foreman` prints no `session title` line, in output or file.
- `brief griller`: `session title: [Battle] 💬 Demo · Griller` at head and at base.

## Claim 5: the cards, host rows and code (fce40a7)

- `references/chief-of-staff.md` line 5 holds the start step; `titles` stays in "Rare cases" (line 58). `references/foreman.md` has no diff (`git diff --quiet 19ec4d0..HEAD` exit 0) and keeps its title step (line 6).
- `help titles first-turn foreman-start` prints: the sentence "`brief` and `seat take` print the exact title."; the first-turn line before the introduction; step 4 copying the title from `brief foreman`'s line, in direct mode the `(a Foreman you start)` one.
- `host start-foreman` on each host prints `title:` the brief's session title.
- `session_title` is defined once (`commands/session_title.py`); `brief.py`, `brief_issue.py` and `seat.py` use that module. A grep of the added source lines for host tool names, new arguments, network calls and file writes finds none (exit 1). `AGENTS.md` and `CONSTITUTION.md` are not in the diff.

## Claim 6: tests, byte figures and gates (fce40a7)

- No suite or gate run by me. `gh pr checks 706` at head fce40a70 (`gh pr view` `headRefOid` confirms), read after the probes:

```text
just check (ubuntu-latest)            pass
just check (windows-latest, 1/2, 2/2) pass
just check (macos-latest, 1/2, 2/2)   pass
just eval-dry-run (ubuntu, windows)   pass
just scenario (ubuntu-latest)         pass  run 51480454230, job 159091467368
```

- Long gate: the project's rules name the `just scenario (ubuntu-latest)` job, green at the head. `handoff CR-665` at that head shows `long gate -` (no local pass recorded). The local Windows `scenario` run is owed by the stack's top only; CR-667 and others sit above CR-665 in the recorded order, so none was run.
- The tests named by the specification's evidence 1 to 5 are in the diff (`test_session_titles.py`, and the changed assertions of `test_brief.py`).
- Byte figures: measured in one repository, the Chief of Staff's brief grows 264 bytes (11,998 to 12,262) and the Foreman's 58 (8,167 to 8,225), only by the card step and the `session title:` lines. The figures move to 12,400 and 8,300, and the docstring says why. `TOPICS_TOTAL` and `REFERENCES_TOTAL` rise by 100 and 300.
