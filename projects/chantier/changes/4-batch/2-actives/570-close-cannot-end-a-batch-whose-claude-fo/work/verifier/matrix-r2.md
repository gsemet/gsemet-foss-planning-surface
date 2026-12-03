# CR-570 matrix probe, round 2

Head: d0170fde001800c6949ffc52a1dfd6c7cbb8486f

Committed, not pushed. `git status --short` empty in the worktree, before and after. No `verdict`, no gate run for the CR, no long gate.

## How

- Command: `<worktree>/.venv/Scripts/python.exe probe_matrix.py <cell>` from this folder. It runs the head's own `chantier.exe` (the worktree's `.venv`, whose `.pth` points at the worktree's `src`) as a subprocess.
- One throwaway git repository per case under `work/scratch/` (removed after). States are built with the CLI's own commands: `file`, `open`, `foreman set|transcript`, `take`, `agents set`, `order drop|merged|done`, `cancel`, `pause`, `gate`.
- Made up: Claude transcripts, the T3 Code store (SQLite), the Copilot `events.jsonl` and usage helper (`scenario/fake_session_usage.py` of the head). `HOME`, the config folder and every transcript or store variable point into the scratch folder, so nothing real is read.
- A held Driver is `agents set <cr> held-1` then `order merged <cr>` with no hand-back. An expired lease uses the CLI's test seam `CHANTIER_LEASE_TEST_TTL=1`.
- Full outputs: `cell-1.log` … `cell-6.log` beside this file (`<rig>`, `<slug>` stand for the scratch paths; tracebacks cut to their last lines).

## Cells

### 1a. Foreman's transcript gone: refused with no flag, `--yes`, `--unpriced`, `--unpriced --yes`; names `--stopped <session id>` (d0170fd) — PASS

```text
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab cannot be read: the file is missing (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl). Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes`; add `--unpriced` if the final cost then cannot be priced.
$ chantier close --unpriced --yes   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab cannot be read: the file is missing (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl). Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes`.
$ chantier close   -> exit 2
$ chantier close --yes   -> exit 2
$ chantier close --unpriced   -> exit 2
$ chantier close --unpriced --yes   -> exit 2
planning files changed by the calls above: none (17 files)
```

### 1b. `--stopped <id>` (and with `--yes`) is refused on pricing, naming both flags (d0170fd) — PASS

```text
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
  err| error: cannot close batch-01: its final cost cannot be priced (Foreman transcript not found: <rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl). Nothing was deleted.
  err| Fix that cause and run `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab` again. Only on the user's yes, close it with its cost unknown: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes`.
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes   -> exit 2
planning files changed by the calls above: none (17 files)
```

### 1c. `--stopped <id> --unpriced --yes` closes; batch-01.json/.md hold no temp path, projects folder or session id (d0170fd) — PASS

```text
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced   -> exit 0
  out| declared stopped on the user's word: 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab: its transcript cannot be read: the file is missing (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl)
  out| Spent: unknown: the Foreman transcript is not found
  out| ask the user, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes`
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| declared stopped on the user's word: 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab: its transcript cannot be read: the file is missing (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl)
  out| Closed with its final cost unknown, on the user's word: the Foreman transcript is not found
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json: {"stopped_agents": [{"agent": "the current Foreman", "cause": "its transcript cannot be read: the file is missing", "declared": "2026-12-03T14:12:34Z"}], "closed_unpriced": {"cause": "the Foreman transcript is not found", "declared": "2026-12-03T14:12:34Z"}, "cost_usd": null, "cost_receipt": {"steering": {"label": "Foreman", "usd": null, "calls": 0, "unpriced": {}, "wakes": 0, "context_avg": null, "none": "the Foreman transcript is not found"}, "drivers": [], "split": [], "models": [], "outside": {"grill": {"usd": 0.0, "calls": 0, "unpriced": {}}, "steering": {"usd": null, "calls": 0, "unpriced": {}, "unknown": "calls without a time"}}, "unknown": ["the Foreman transcript is not found"]}}
  md| - Declared stopped on the user's word: the current Foreman (its transcript cannot be read: the file is missing)
```

### 2a. Cut last line: needs both flags, then closes (d0170fd) — PASS

```text
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab cannot be read: its last line is not complete JSON (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl). Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes`; add `--unpriced` if the final cost then cannot be priced.
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
  err| error: cannot close batch-01: its final cost cannot be priced (unreadable Claude transcript record <rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl:2). Nothing was deleted.
  err| Fix that cause and run `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab` again. Only on the user's yes, close it with its cost unknown: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes`.
$ chantier close --unpriced --yes   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab cannot be read: its last line is not complete JSON (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl). Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes`.
$ chantier close   -> exit 2
$ chantier close --yes   -> exit 2
$ chantier close --unpriced   -> exit 2
$ chantier close --unpriced --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced   -> exit 0
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes   -> exit 0
planning files changed by the calls above: none (17 files)
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
  md| - Declared stopped on the user's word: the current Foreman (its transcript cannot be read: its last line is not complete JSON)
  md| - Closed with its final cost unknown, on the user's word: the Foreman transcript has an unreadable record
```

### 2b. Held Driver with no file, named `held-1`: closes with `--stopped` alone, total `at least` naming the unit, no path (d0170fd) — PASS

```text
record: status=paused stack_agent=None foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "merged", "agent": "held-1", "lease": {"n": 1, "taken": "2026-12-03T14:12:43Z", "renewed": "2026-12-03T14:12:43Z", "expires": "2026-12-03T14:12:44Z", "ended": null}}]
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript of held-1 (CR-101) cannot be read: no transcript found; if it is not running, `--stopped held-1` on the user's word, or clear it: agents set CR-101 - --epoch <n>. Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped held-1` shows what goes, then `chantier close --stopped held-1 --yes`; add `--unpriced` if the final cost then cannot be priced.
$ chantier close --stopped held-1 --yes   -> exit 0
  out| closed batch-01: its files are deleted, 1 CRs archived
  out| declared stopped on the user's word: held-1: its transcript cannot be read: no transcript found
  out| Total: at least $0.01, no budget; unknown: the Driver of CR-101: its transcript cannot be read: not found
  out| Most: CR-101 unknown
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json crs: [{"cr": "CR-101", "title": "Held", "result": "merged", "archive": "5-archives/261203-1412-101-held", "pr": null, "rounds": 0, "cost_usd": null, "cost_unpriced": {"unknown: the Driver of CR-101: its transcript cannot be read: not found": 1}, "order": 1, "after": [], "kind": "change", "ended": "2026-12-03T14:12:44Z", "shipped": null, "version": null}]
  md| - Total: at least $0.01, no budget; unknown: the Driver of CR-101: its transcript cannot be read: not found
  md| - Declared stopped on the user's word: held-1 (its transcript cannot be read: not found)
```

### 2b. Held Driver with no file, named `agent-held-1`: closes with `--stopped` alone, total `at least` naming the unit, no path (d0170fd) — PASS

```text
record: status=paused stack_agent=None foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "merged", "agent": "held-1", "lease": {"n": 1, "taken": "2026-12-03T14:12:50Z", "renewed": "2026-12-03T14:12:50Z", "expires": "2026-12-03T14:12:51Z", "ended": null}}]
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript of held-1 (CR-101) cannot be read: no transcript found; if it is not running, `--stopped held-1` on the user's word, or clear it: agents set CR-101 - --epoch <n>. Nothing was deleted. Run `close` again once none of these runs. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped held-1` shows what goes, then `chantier close --stopped held-1 --yes`; add `--unpriced` if the final cost then cannot be priced.
$ chantier close --stopped agent-held-1 --yes   -> exit 0
  out| closed batch-01: its files are deleted, 1 CRs archived
  out| declared stopped on the user's word: held-1: its transcript cannot be read: no transcript found
  out| Total: at least $0.01, no budget; unknown: the Driver of CR-101: its transcript cannot be read: not found
  out| Most: CR-101 unknown
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json crs: [{"cr": "CR-101", "title": "Held", "result": "merged", "archive": "5-archives/261203-1412-101-held", "pr": null, "rounds": 0, "cost_usd": null, "cost_unpriced": {"unknown: the Driver of CR-101: its transcript cannot be read: not found": 1}, "order": 1, "after": [], "kind": "change", "ended": "2026-12-03T14:12:51Z", "shipped": null, "version": null}]
  md| - Total: at least $0.01, no budget; unknown: the Driver of CR-101: its transcript cannot be read: not found
  md| - Declared stopped on the user's word: held-1 (its transcript cannot be read: not found)
```

### 3a. Foreman gone, held agent running: `--stopped <foreman>` with and without `--unpriced` / `--yes` is refused naming that agent; no file changes (d0170fd) — PASS

```text
record: status=paused stack_agent=None foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "merged", "agent": "held-1", "lease": {"n": 1, "taken": "2026-12-03T14:08:33Z", "renewed": "2026-12-03T14:08:33Z", "expires": "2026-12-03T14:08:34Z", "ended": null}}]
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab agent-held-1 still runs: its last call stopped on null (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\subagents\agent-held-1.jsonl). Nothing was deleted. Run `close` again once none of these runs. an agent stopped without its hand-back (an app restart, the user's stop) passes only on the user's word: `close --stopped <name>` for each.
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes   -> exit 2
planning files changed by the calls above: none (17 files)
planning files changed by the calls above: none (17 files)
planning files changed by the calls above: none (17 files)
planning files changed by the calls above: none (17 files)
```

### 3b. Same state, no `--stopped`: all four flag sets refused, both causes, 'First settle every other cause' (d0170fd) — PASS

```text
$ chantier close   -> exit 2
$ chantier close --yes   -> exit 2
$ chantier close --unpriced   -> exit 2
$ chantier close --unpriced --yes   -> exit 2
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab cannot be read: the file is missing (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab.jsonl); transcript 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab agent-held-1 still runs: its last call stopped on null (<rig>\p\<slug>\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\subagents\agent-held-1.jsonl). Nothing was deleted. Run `close` again once none of these runs. an agent stopped without its hand-back (an app restart, the user's stop) passes only on the user's word: `close --stopped <name>` for each. First settle every other cause named here: these commands refuse until then. Only on the user's word that each agent that cannot be read is stopped: `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab` shows what goes, then `chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes`; add `--unpriced` if the final cost then cannot be priced.
planning files changed by the calls above: none (17 files)
```

### 3c. Recorded stack agent (`agents set stack stacker`): refused with every flag, named or not; no file changes (d0170fd) — PASS

```text
record: status=paused stack_agent=stacker foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "cancelled", "agent": null, "lease": {"n": 1, "taken": "2026-12-03T14:08:41Z", "renewed": "2026-12-03T14:08:41Z", "expires": "2026-12-03T14:18:41Z", "ended": "2026-12-03T14:08:41Z"}}]
$ chantier close --unpriced --yes   -> exit 2
  err| error: cannot close batch-01, something still runs: stack agent stacker is recorded. Nothing was deleted. Run `close` again once none of these runs.
$ chantier close --stopped stacker --unpriced --yes   -> exit 2
  err| error: close --stopped stacker: the stack agent is a record cause no flag passes; clear it: `agents set stack - --epoch <n>`. Nothing was deleted.
$ chantier close --stopped agent-stacker --unpriced --yes   -> exit 2
  err| error: close --stopped agent-stacker: the stack agent is a record cause no flag passes; clear it: `agents set stack - --epoch <n>`. Nothing was deleted.
$ chantier close   -> exit 2
$ chantier close --yes   -> exit 2
$ chantier close --unpriced   -> exit 2
$ chantier close --unpriced --yes   -> exit 2
$ chantier close --stopped stacker   -> exit 2
$ chantier close --stopped stacker --yes   -> exit 2
$ chantier close --stopped stacker --unpriced   -> exit 2
$ chantier close --stopped stacker --unpriced --yes   -> exit 2
$ chantier close --stopped agent-stacker   -> exit 2
$ chantier close --stopped agent-stacker --yes   -> exit 2
$ chantier close --stopped agent-stacker --unpriced   -> exit 2
$ chantier close --stopped agent-stacker --unpriced --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --unpriced --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --stopped stacker   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --stopped stacker --yes   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --stopped stacker --unpriced   -> exit 2
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab --stopped stacker --unpriced --yes   -> exit 2
planning files changed by the calls above: none (17 files)
planning files changed by the calls above: none (17 files)
# 3c, stack agent recorded AND the Foreman's transcript gone
$ chantier close --stopped 7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab   -> exit 2
  err| error: cannot close batch-01, something still runs: stack agent stacker is recorded. Nothing was deleted. Run `close` again once none of these runs.
```

### 4a. Held agent, no file, lease live by its expiry: refused with every flag, its own `--stopped` (both spellings) included; names the lease, no `agents set` (d0170fd) — PASS

```text
record: status=paused stack_agent=None foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "merged", "agent": "held-1", "lease": {"n": 1, "taken": "2026-12-03T14:11:48Z", "renewed": "2026-12-03T14:11:48Z", "expires": "2026-12-03T14:21:48Z", "ended": null}}]
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript of held-1 (CR-101) cannot be read: no transcript found; lease 1 of CR-101: live until 14:21:48 (renewed 14:11:48); run `close` again once the lease is no longer live. Nothing was deleted. Run `close` again once none of these runs.
$ chantier close --stopped held-1 --unpriced --yes   -> exit 2
  err| error: close --stopped held-1: its transcript cannot be read (no transcript found) and its unit holds a live lease: lease 1 of CR-101: live until 14:21:48 (renewed 14:11:48); run `close` again once the lease is no longer live. Nothing was deleted.
planning files changed by the calls above: none (17 files)
over 12 calls: exit codes [2]; all name 'lease 1 of CR-': True; all say 'once the lease is no longer live': True; any holds 'agents set': False; any holds 'chantier close --stopped': False; all say 'gate running': False; any says 'gate running': False
```

### 4b. Lease past its expiry, kept by a running long gate: same, and the text says `gate running` (d0170fd) — PASS

```text
gate process alive: True; now 2026-12-03T14:12:00Z
record: status=paused stack_agent=None foreman_transcripts=['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab'] crs=[{"id": "CR-101", "status": "merged", "agent": "held-1", "lease": {"n": 1, "taken": "2026-12-03T14:11:56Z", "renewed": "2026-12-03T14:11:57Z", "expires": "2026-12-03T14:11:58Z", "ended": null}}]
$ chantier close   -> exit 2
  err| error: cannot close batch-01, something still runs: transcript of held-1 (CR-101) cannot be read: no transcript found; lease 1 of CR-101: live until 14:11:58 (renewed 14:11:57), gate running; run `close` again once the lease is no longer live. Nothing was deleted. Run `close` again once none of these runs.
$ chantier close --stopped held-1 --unpriced --yes   -> exit 2
  err| error: close --stopped held-1: its transcript cannot be read (no transcript found) and its unit holds a live lease: lease 1 of CR-101: live until 14:11:58 (renewed 14:11:57), gate running; run `close` again once the lease is no longer live. Nothing was deleted.
planning files changed by the calls above: none (20 files)
over 12 calls: exit codes [2]; all name 'lease 1 of CR-': True; all say 'once the lease is no longer live': True; any holds 'agents set': False; any holds 'chantier close --stopped': False; all say 'gate running': True; any says 'gate running': True
gate process still alive after the calls: True
$ chantier gate CR-101 --stop   -> exit 0
  out| stopped the long gate of CR-101 at 4550440 (pg24256)
gate process (the probe's own) ended: True
```

### 5a. Claude Code, `.meta.json` not valid JSON: `close` still raises (no flag, `--yes`); `--unpriced --yes` closes with `closed_unpriced`, no path (d0170fd) — PASS

```text
$ chantier close   -> exit 1
  err| json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
$ chantier close --yes   -> exit 1
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: a subagent's metadata in the Foreman session cannot be read
  out| Closed with its final cost unknown, on the user's word: a subagent's metadata in the Foreman session cannot be read
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json: {"closed_unpriced": {"cause": "a subagent's metadata in the Foreman session cannot be read", "declared": "2026-12-03T14:13:01Z"}, "cost_usd": null, "cost_receipt": {"steering": {"label": "Foreman", "usd": null, "calls": 0, "unpriced": {}, "wakes": 0, "context_avg": null, "none": "a subagent's metadata in the Foreman session cannot be read"}, "drivers": [], "split": [], "models": [], "outside": {"grill": {"usd": 0.0, "calls": 0, "unpriced": {}}, "steering": {"usd": null, "calls": 0, "unpriced": {}, "unknown": "calls without a time"}}, "unknown": ["a subagent's metadata in the Foreman ses
```

### 5a. Claude Code, `.meta.json` not decodable: `close` still raises (no flag, `--yes`); `--unpriced --yes` closes with `closed_unpriced`, no path (d0170fd) — PASS

```text
$ chantier close   -> exit 1
  err| UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
$ chantier close --yes   -> exit 1
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: a subagent's metadata in the Foreman session cannot be read
  out| Closed with its final cost unknown, on the user's word: a subagent's metadata in the Foreman session cannot be read
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json: {"closed_unpriced": {"cause": "a subagent's metadata in the Foreman session cannot be read", "declared": "2026-12-03T14:13:07Z"}, "cost_usd": null, "cost_receipt": {"steering": {"label": "Foreman", "usd": null, "calls": 0, "unpriced": {}, "wakes": 0, "context_avg": null, "none": "a subagent's metadata in the Foreman session cannot be read"}, "drivers": [], "split": [], "models": [], "outside": {"grill": {"usd": 0.0, "calls": 0, "unpriced": {}}, "steering": {"usd": null, "calls": 0, "unpriced": {}, "unknown": "calls without a time"}}, "unknown": ["a subagent's metadata in the Foreman ses
```

### 5a. Claude Code, `.meta.json` cannot be opened: `close` still raises (no flag, `--yes`); `--unpriced --yes` closes with `closed_unpriced`, no path (d0170fd) — PASS

```text
$ chantier close   -> exit 1
  err| PermissionError: [Errno 13] Permission denied: '<rig>\\p\\<slug>\\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\\subagents\\agent-other.meta.json'
$ chantier close --yes   -> exit 1
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: a subagent's metadata in the Foreman session cannot be read
  out| Closed with its final cost unknown, on the user's word: a subagent's metadata in the Foreman session cannot be read
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json: {"closed_unpriced": {"cause": "a subagent's metadata in the Foreman session cannot be read", "declared": "2026-12-03T14:13:13Z"}, "cost_usd": null, "cost_receipt": {"steering": {"label": "Foreman", "usd": null, "calls": 0, "unpriced": {}, "wakes": 0, "context_avg": null, "none": "a subagent's metadata in the Foreman session cannot be read"}, "drivers": [], "split": [], "models": [], "outside": {"grill": {"usd": 0.0, "calls": 0, "unpriced": {}}, "steering": {"usd": null, "calls": 0, "unpriced": {}, "unknown": "calls without a time"}}, "unknown": ["a subagent's metadata in the Foreman ses
```

### 5b. T3 Code, same file beside the Foreman thread's session: raises with no flag; `--unpriced --yes` closes with `closed_unpriced`, no path or thread id (d0170fd) — PASS

```text
record: host=t3code chief_transcripts=['thread-chief'] foreman_transcripts=['thread-steer']
$ chantier close   -> exit 1
  err| json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
$ chantier close --yes   -> exit 1
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: a subagent's metadata in the Foreman session cannot be read
  out| Closed with its final cost unknown, on the user's word: a subagent's metadata in the Foreman session cannot be read
scan batch-01.json for 10 strings (paths, slug, user, ['thread-steer', 'thread-chief', 'uuid-steer', 'uuid-chief']): found none
scan batch-01.md for 10 strings (paths, slug, user, ['thread-steer', 'thread-chief', 'uuid-steer', 'uuid-chief']): found none
```

### 5c. Chief of Staff's subagent only, priceable Foreman-steered batch: raises with no flag; `--unpriced --yes` keeps the total and marks only the Chief of Staff's lines unknown (d0170fd) — PASS

```text
# control: same batch, good metadata
$ chantier close --unpriced   -> exit 2
  err| error: cannot close batch-01 with --unpriced: the flag covers only a batch whose final cost cannot be priced, and this one's can (or it has nothing to price); run `chantier close` without it. Nothing was deleted.
# the unread one
$ chantier close   -> exit 1
  err| json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Total: $0.01, no budget
  out| Chief of Staff, steering the batch (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  out| Chief of Staff, grill and specifications with the user (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  out| Chief of Staff, whole session: unknown (a subagent's metadata in the Chief of Staff session cannot be read)
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
batch-01.json: {"cost_usd": 0.013, "cost_receipt": {"steering": {"label": "Foreman", "usd": 0.01, "calls": 1, "unpriced": {}, "wakes": 0, "context_avg": null}, "drivers": [], "split": [{"part": "steering", "usd": 0.01, "calls": 1, "unpriced": {}}, {"part": "drivers", "usd": 0.0, "calls": 0, "unpriced": {}}, {"part": "workers", "usd": 0.0, "calls": 0, "unpriced": {}}], "models": [{"model": "claude-sonnet-5-5", "calls": 1, "usd": 0.01, "unpriced": 0}], "outside": null, "outside_unknown": "a subagent's metadata in the Chief of Staff session cannot be read"}}
closed_unpriced in record: False; 'final cost unknown' in page: False
# batch-01.md, control (-) against unread (+), every changed line
  --- 
  +++ 
  @@ -3 +3 @@
  -Opened 2026-12-03T14:13:19Z, closed 2026-12-03T14:13:24Z, parallel, steered by Foreman, no budget, final cost $0.01. [batch-01.json](batch-01.json)
  +Opened 2026-12-03T14:13:25Z, closed 2026-12-03T14:13:30Z, parallel, steered by Foreman, no budget, final cost $0.01. [batch-01.json](batch-01.json)
  @@ -16,4 +16,3 @@
  -- Chief of Staff, steering the batch (outside the budget): $0.01 since the batch opened (1 calls)
  -- Chief of Staff, grill and specifications with the user (outside the budget): $0.00 since the batch opened (0 calls, 0 spec-writers, 0 spec critics)
  -- Chief of Staff, whole session: $0.03, context 22,010 tokens; not counted: 0 compactions since the batch opened, which leave no record (about $0.12 each)
  -- Chief of Staff: 1 calls without a time, not placed
  +- Chief of Staff, steering the batch (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  +- Chief of Staff, grill and specifications with the user (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  +- Chief of Staff, whole session: unknown (a subagent's metadata in the Chief of Staff session cannot be read)
```

### 5d. Extra, same case on T3 Code (d0170fd) — PASS

```text
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Total: $0.01, no budget
  out| Chief of Staff, steering the batch (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  out| Chief of Staff, grill and specifications with the user (outside the budget): unknown (a subagent's metadata in the Chief of Staff session cannot be read)
  out| Chief of Staff, whole session: unknown (a subagent's metadata in the Chief of Staff session cannot be read)
scan batch-01.json for 10 strings (paths, slug, user, ['thread-steer', 'thread-chief', 'uuid-steer', 'uuid-chief']): found none
scan batch-01.md for 10 strings (paths, slug, user, ['thread-steer', 'thread-chief', 'uuid-steer', 'uuid-chief']): found none
closed_unpriced in record: False
```

### 6. Copilot, `events.jsonl` cannot be decoded: refused as unpriced; closed with `--unpriced --yes`; no path kept (d0170fd) — PASS

```text
$ chantier close --yes   -> exit 2
  err| error: cannot close batch-01: its final cost cannot be priced (cannot read Copilot session events <rig>\cop\session-state\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\events.jsonl: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte). Nothing was deleted.
  err| Fix that cause and run `chantier close` again. Only on the user's yes, close it with its cost unknown: `chantier close --unpriced` shows what goes, then `chantier close --unpriced --yes`.
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: the events of a steering session cannot be read
  out| Closed with its final cost unknown, on the user's word: the events of a steering session cannot be read
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
  md| - Closed with its final cost unknown, on the user's word: the events of a steering session cannot be read
```

### 6. Copilot, `events.jsonl` cannot be opened (extra): refused as unpriced; closed with `--unpriced --yes`; no path kept (d0170fd) — PASS

```text
$ chantier close --yes   -> exit 2
  err| error: cannot close batch-01: its final cost cannot be priced (cannot read Copilot session events <rig>\cop\session-state\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\events.jsonl: [Errno 13] Permission denied: '<rig>\\cop\\session-state\\7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab\\events.jsonl'). Nothing was deleted.
  err| Fix that cause and run `chantier close` again. Only on the user's yes, close it with its cost unknown: `chantier close --unpriced` shows what goes, then `chantier close --unpriced --yes`.
planning files changed by the calls above: none (17 files)
$ chantier close --unpriced --yes   -> exit 0
  out| closed batch-01: its files are deleted, 0 CRs archived
  out| Spent: unknown: the events of a steering session cannot be read
  out| Closed with its final cost unknown, on the user's word: the events of a steering session cannot be read
scan batch-01.json for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
scan batch-01.md for 8 strings (paths, slug, user, ['7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab', '5b2d8e40-dddd-4eee-8fff-ba9876543210']): found none
  md| - Closed with its final cost unknown, on the user's word: the events of a steering session cannot be read
```

## Observations (none fails a cell)

1. The archived CR folders' `STATUS.md` / `STATUS.json` and the root `STATUS.json` hold the repository's or worktree's full path (`Worktree:`, `"project_path"`). The lines are there on the paused batch before any `close` (`leak.log`, from `probe_leak.py`), and they are not a transcript path. The scan of every file left in the planning folder (cells 1, 2, 5, 6: `files left` lines) hits only those repository paths and the user name in them: no session or thread id and no projects-folder slug; in `leak.log` the one `.jsonl` match is `.gitignore`.
```text
paused batch, before any close: root STATUS.json:55: "project_path": "<rig>/r",
paused batch, before any close: STATUS.md:19: - Worktree: `<rig>\r.worktrees\batch-01-CR-101`
paused batch, before any close: STATUS.json:42: "worktree": "<rig>\\r.worktrees\\batch-01-CR-101",
after the forced close: root STATUS.json:29: "project_path": "<rig>/r",
after the forced close: STATUS.md:19: - Worktree: `<rig>\r.worktrees\batch-01-CR-101`
after the forced close: STATUS.json:42: "worktree": "<rig>\\r.worktrees\\batch-01-CR-101",
.gitignore holds .jsonl
```
2. In 3a and 3b the running agent's hint still prints `close --stopped <name>`. The text is unchanged from 4e5c55ff (`git grep STOPPED_HINT`), and the spec keeps it ("A running agent keeps its own hint").
3. The refusals and previews on screen name full transcript or events paths. The spec allows it for the session's text; `batch-01.json` / `.md` hold none.
4. The stop with no flag on a bad `.meta.json` is a Python traceback that names no command, as the spec says (open point 2).
5. `order merged` stops a long gate already running for the CR (`STOPPED … no pass`): my first 4b try was invalid for that reason. 4b above starts the gate after the merge is recorded, and the process was alive before and after the 12 calls.

## Not covered

- A long gate *queued* (`gate queued`); the matrix asks only for a gate keeping the lease.
- A real host's transcripts, T3 Code store or Copilot helper: all made up, as instructed.
- `just check`, `just eval-dry-run`, `just scenario` and the in-process tests: not in this probe.

VERIFIED
