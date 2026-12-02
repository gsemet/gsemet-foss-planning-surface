# Conflicts: CR-538 rebased on CR-536 (8e939141)

Command: `git -C <worktree> rebase --onto chantier/batch-33/cr-536-a-griller-s-brief-states-its-session-tit 691f916c`
(replays only fd6529ab). Result: 5a669cba, on 8e939141.

## skills/chantier/references/concepts.md, "Starting an agent"

- Base (CR-520) rewrote the line "An agent's prompt is the short prompt ...": it now ends "the host rows
  (a worker's whole; the other roles' names, `$CHANTIER host <capability>` prints one):".
- CR-538 added the "A limit and the user's `fallback` list" paragraph and its seven bullets just before that line.
- Choice: kept CR-538's paragraph whole, followed by the base's version of the line. Both intents survive.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py

- Docstring: kept the base's history (CR-520's cut, CR-533, CR-536) and added CR-538's clause
  (floor 3's exception, the `fallback-start` row and the own-session sentence); wrote "at most 9,000 then"
  for CR-520's figure, since the Chief of Staff's brief now goes past it.
- Figures: CR-538's side held figures measured on the cards from before CR-520 (cr-driver 11,200, chief-of-staff
  26,700, ...): dropped. Kept the base's figures and measured the rebased briefs again:
  chief-of-staff 9,089 (base figure 8,900, raised to 9,100), foreman 6,703 (6,700, raised to 6,800);
  debugger 3,800 and verifier 5,600 from the auto-merged hunk hold (3,720; 5,521). The others fit under the base's figures.
  Note: the Chief of Staff's brief now goes past CR-520's 9,000 by 89 bytes because of CR-538's own-session sentence.

## Fix after the rebase (left uncommitted)

- `just check` failed: `test_host_pointers.py::...[bare]` (CR-520's check) rejected concepts.md's
  "a quota; host row `fallback-start`)": a host-row pointer must name the command that prints it.
  Changed it to "a quota; `$CHANTIER host fallback-start`)" (the row exists in all three host files).

## Fast gate

- `just check` at 5a669cba (before the fix): exit 1, `FAILED skills/chantier/scripts/cli/tests/test_host_pointers.py::test_every_host_pointer_names_a_row_and_no_line_points_at_a_row_without_one[bare]` ("1 failed, 3249 passed, 39 skipped"). Log: work/scratch/check-5a669cba.log
- `just check` at 5a669cba plus the uncommitted fix: exit 0, "3250 passed, 39 skipped". Log: work/scratch/check-5a669cba-fix.log
