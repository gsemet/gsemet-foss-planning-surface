# CR-536 conflicts: rebase of 691f916c onto CR-535 (6d3e09b9)

Rebase: `git rebase --onto 6d3e09b9 a11c696f` (replays only CR-536's own commit; CR-534's old
a11c696f dropped, its patch is in the base). origin's CR-535 branch (f5901816) is the pre-rebase
copy; the local branch 6d3e09b9 is current and was used. New head: 5706c3d9.

## Hunks

1. `skills/chantier/references/griller-skill.md`, the opening paragraph. Base (CR-520) added the
   host pointers `$CHANTIER host start-spec-writer`, `start-spec-critic` and the closing sentence
   "Your seat and title: `help seat`, `help titles`". CR-536 added the `## Start` section (Seat,
   Title, Subject) and dropped that sentence. Kept: the base's host pointers, CR-536's Start
   section, the sentence dropped (the Start steps name `help seat` and `help titles`, and CR-536's
   test asserts it is gone). Step 2 said "the `set-own-title` row below"; the base now prints a
   steering role's rows as one line of names, so it reads "(`$CHANTIER host set-own-title`)",
   the base's own form.
2. `skills/chantier/roles.yaml`, griller: CR-536's `rows:` (with `set-own-title` first) and the
   base's new `commands:` line, both kept.
3. `skills/chantier/scripts/cli/tests/test_brief_bytes.py`, docstring: the base's CR-520/CR-533
   text, then CR-536's Griller clause appended.
4. Same file, figures: the base's cut figures (chief-of-staff 8,900, foreman 6,700) kept; griller
   set to 5,700 (measured 5,614 after the merge; CR-536 had raised it by 800 over the old base).

Not a conflict, adapted to the base: `tests/test_brief.py` asserted `"set-own-title: "` in the host
rows (the printed row); with the one-line row list it asserts `"set-own-title"`. Folded into the
rebased commit.

Left in the worktree, uncommitted (the resolver does not commit): `tests/test_brief.py` grew to 402
lines with both sides, over `test_code_targets`'s 400-line cap; two lines of CR-536's test were
joined (the `project` local inlined, the `marks` list replaced by one chained `find` assert), same
checks, 400 lines. The Driver commits it (amend into 5706c3d9 or a fixup).

## Fast gate

`just check` in the worktree at 5706c3d9 plus that uncommitted change: pass (3219 passed, 39
skipped; release-notes ok). At 5706c3d9 alone it failed only on
`test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle`
("tests\test_brief.py: over 400 lines"), which the change above fixes.
Log: work/scratch/just-check-rebase.log.
