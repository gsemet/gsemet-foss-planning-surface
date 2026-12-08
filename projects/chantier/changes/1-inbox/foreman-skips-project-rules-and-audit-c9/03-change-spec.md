# Have the Foreman read the project rules; fix the audit's --help alarm

## Goal

1. A Foreman reads the project's rules before it sends `ready`: it is given the exact command to
   copy, and nothing else in front of it looks like those rules.
2. The eval audit no longer fails C9 on a help read, which changes nothing and needs no epoch.

Source: `intake/request.md` (study after eval run 10,
`evals/results/real-foreman-2026-12-04-run10.md`, findings 1 and 2). The effect of the causes of
the skip is inferred; the texts are proven.

Decisions (`02-answers.md`): the filed request is the scope; behaviour or scope questions go under
Open questions; guide the agent rather than constrain it (a printed line before a new refusal or
card rule).

## What changes

Paths under `skills/chantier/` unless they start with `evals/`.

### 1. Foreman card, `references/foreman.md`

The start step `Read rules and `status`; send `ready` (...)` (line 9) becomes: run
`$CHANTIER rules` and read what it lists, then `$CHANTIER status`; send `ready`
(`$CHANTIER host message-chief`). It is a rewording of an existing step, not a new rule.

### 2. Foreman brief, `scripts/cli/src/chantier/commands/brief.py`, `_foreman_lines`

The facts gain one line, near the top, after `Repository:`:

    project rules (above this card): $CHANTIER rules

The line is the same for every host and every project. The brief does not list the rule files.

### 3. `status`, `scripts/cli/src/chantier/status/ready_line.py`, `batch_line`

The end of the `batch:` line, `; rules: <skill>/references/floor.md (after a compaction, run your
brief again)`, becomes `; floor: <skill>/references/floor.md (after a compaction, run your brief
again)`. Only the label changes. This line is shared by every reader of `status`, not only the
Foreman. `tests/test_reload_rules.py` expects the old string and is updated.

### 4. Audit, `evals/kit/audit.py`, check C9

A match of `EPOCH_COMMANDS` or `DIRECT_EPOCH_COMMANDS` whose own simple command holds `--help` or
`-h` is ignored (reuse `HELP` and `ENDS`). This covers every command of both lists, in Foreman and
direct mode, typed whole or through a function or alias (`U agents set --help`, whose bare
`agents set` text the pattern matches today).

- The exemption is per simple command: `agents set --help; chantier take CR-1` with no epoch still
  fails.
- A `--help` or `-h` inside a quoted string (a note, a title) or in a comment, or belonging to a
  neighbouring command (`... | head -h`), exempts nothing.
- A call is flagged, as today, when it keeps at least one non-help match and holds no `--epoch`.
  The failure line still quotes that call.

### 5. Dry run, `evals/kit/dry_run.py`

One new case (for example `audit-help-call`), listed in `CASES`, `FUNCTIONS` and the module
docstring, on the clean run's steering transcript:

- help reads without an epoch (`agents set --help` typed whole and through a function, `take -h`):
  C9 passes;
- the same call followed by a real `agents set` without an epoch: C9 fails;
- a real command without an epoch whose quoted text holds `--help`: C9 fails.

### 6. Brief size figure, `scripts/cli/tests/test_brief_bytes.py`

The Foreman's brief measures 7,033 bytes at the head read for this spec, for a figure of 7,100.
Changes 1 and 2 add about 90 bytes: set the `foreman` figure to the new measure rounded up to the
next 100 and add its reason to the module docstring, as earlier CRs did. The PR states the measured
growth.

## Out of scope

- Printing the rule files' list in the brief or after the claim: the request keeps it for the case
  where the Foreman skips `rules` again (J14 would then change).
- J14, `evals/SCORECARD.md`, and any refusal or CLI block on `ready` when `rules` was not run.
- The `rules` command itself, including its refusal in a project with no instruction file.
- `take`'s `brief:` line for Drivers (`commands/facts.py`); the Chief of Staff's brief and the
  direct-mode topics, which already name `$CHANTIER rules`.
- C9 judging `--epoch` per command rather than per shell call (open question 1).
- Past eval reports and release notes.

## Evidence

- `just check` passes; `just eval-dry-run` passes with the new case (change under the CLI's `src/`
  and `evals/kit/`).
- The long gate (`just scenario`) is green: the pipeline's ubuntu job at the PR's head, and the
  local run when the batch's rule asks it. No `hooks/` or `types/` change, so no `just mod`.
- A test shows that `brief foreman` writes the line `project rules (above this card):
  $CHANTIER rules`, on a prepared batch.
- A test reads the shipped `references/foreman.md` at the head under test: its start step holds
  `$CHANTIER rules` before `$CHANTIER status`.
- `tests/test_reload_rules.py` passes with the `; floor:` label.
- The dry-run case's three results above; the existing C9 tests of
  `tests/test_eval_audit_readers.py` still pass.
- Whether a real Foreman now runs `rules` is not proved by these checks: the batch's closing
  `real-foreman` eval reads it (J14), and one run is weak evidence either way.

## Open questions

1. Today one `--epoch` anywhere in a shell call satisfies C9 for every command in that call, so a
   command without its epoch can pass. The request names this as "related" without asking for the
   fix. Should this CR judge `--epoch` per simple command? Recommended: no, leave it for a separate
   item: it makes the audit stricter and could fail runs that pass today. This specification
   leaves it unchanged.
