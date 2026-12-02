## Summary

A Griller session started on T3 Code read its brief, went straight to the user's subject and never renamed its session, so its title stayed free instead of following the title rule (`[<code>] 💬 Project · Griller · <subject>`). The only line the brief held on this was a pointer to two help topics. The Griller's brief now prints the session's title, already built by the rule, and lists the start steps in order (seat, title, subject) as real steps.

## Deliverables

What `brief griller` now writes (T3 Code host, at `6bf92dc`):

```text
## Start

1. **Seat.** Read it: `$CHANTIER seat` (`help seat` for what "live" means). A Griller takes no seat; it never acts as the Chief of Staff while the seat names another live session.
2. **Title.** Rename the session to the facts' `session title:` line by the host's means (`$CHANTIER host set-own-title`); a host that cannot rename: nothing, no workaround. The rule's home: `help titles`.
3. **Subject.** Once the user's subject is known, add a few of their words (not a slug) after the title, ` · <subject>`, and rename the session again by the same means.
...
session title: [Battle] 💬 Chantier · Griller

=== host rows: t3code
`$CHANTIER host <capability>` prints one: set-own-title, start-spec-critic, end-turn-background, compact, reload-after-compact
```

`$CHANTIER host set-own-title` (T3 Code) prints the row itself: `t3_thread_update` with `action: "rename"` and `title: "<title>"`.

| | Before | After |
|---|---|---|
| Title in the brief | pointer: "Your seat and title: `help seat`, `help titles`" | `session title:` line in the facts, built by the rule |
| Start | one sentence | three numbered steps: seat, title, subject |
| Rename means | not printed | `set-own-title` named in the brief's one-line list of host rows; `$CHANTIER host set-own-title` prints it |

Choices:
- The code is the first label of the machine's name, cut to its first 6 characters (a hyphen counts), first letter uppercase; the project is its name with a first capital. The line stops at `Griller`: the Griller adds the subject once the user's subject is known.
- The Chief of Staff's brief is unchanged (its title carries other parts).
- A host that cannot rename: nothing is done, with no workaround.
- The Griller's brief byte ceiling in `tests/test_brief_bytes.py` goes from 5,100 to 5,700: the brief measures 5,614 bytes on the Claude Code host with a 6-character machine code (the worst case), at the head `6bf92dc`. What adds the difference: the card grows by 518 bytes net (3,749 to 4,267; its `## Start` section is 567 bytes, less the pointer it replaces), the `session title:` line is 49 bytes and the host row's name adds 15 (5,614 bytes in all); the host row is named on one line, not printed.

## Blast radius

Grade: 1. A Griller's brief gains a line, a short section and one name in its list of host rows; nothing else reads them. A plain `git revert` restores the previous brief and ceiling.

## Autonomous decisions

- The byte ceiling is raised to the measure rounded up to the next 100 rather than cutting card text, because the specification does not authorise cutting it and the step names its means, `$CHANTIER host set-own-title`, and the brief lists that row's name.
- A machine name that is empty gives `[]` in the title; the case is not covered, as no machine reports it.

## Known gaps

- A cloud session: the title rule says `Remote` replaces the machine's code there, but no host reference states how a Griller knows it is in one, so the line prints the machine's code only and the step does not mention it. To close: a host reference that says it.
- No run of a real Griller session renaming itself on a host was made: the host row is `proved` on T3 Code, `untested` elsewhere, and no mark moved here.
- The Griller's byte ceiling was first measured at the base of this branch (6,500 to 7,300, 7,244 bytes); a cut of card text that landed below it on the base changed the measure, and the ceiling was set again at the head: 5,100 to 5,700, 5,614 bytes.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/scripts/cli/src/chantier/commands/brief.py`: `griller_title` builds the base title; `_facts` adds `session title: …` to the Griller's facts only.
- `skills/chantier/references/griller-skill.md`: the pointer becomes a `## Start` section of three numbered steps.
- `skills/chantier/roles.yaml`: the Griller's rows gain `set-own-title` (the brief names it on its one-line list of host rows).
- `skills/chantier/scripts/cli/tests/test_brief.py`: one parametrized test over five machine names (`mac`, `BattleStation`, `gaetans-macbook.local`, a 6-character name, `box.example.org`), the machine's name replaced by the test.
- `skills/chantier/scripts/cli/tests/test_brief_bytes.py`: the Griller's ceiling.

## Impacts

A Griller started by a session now renames itself to the rule's title at its start. No visual change in the product.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_a_grillers_brief_states_its_session_title_and_its_start_steps`, 5 cases; carried from `691f916` for the fail-on-previous-code check: conflict-resolved restack, patch unchanged except step 2's wording, the host-row assertion of `test_brief.py` (`"set-own-title"`, not the printed row) and the ceiling (5,700); the tests pass at `6bf92dc` (87 passed over `test_brief.py`, `test_brief_bytes.py`, `test_card_names.py`, `test_card_homes.py`)
- [x] Local gates at `6bf92dc`: `just check` pass (3219 passed, 39 skipped); `just eval-dry-run` pass (CI job `just eval-dry-run (ubuntu-latest)` at `6bf92dc`; the local log of `691f916` is not carried)
- [x] Evidence: after at `6bf92dc`: the brief's text above, regenerated at `6bf92dc` on the T3 Code and Claude Code hosts (one run, batch host `t3code`)
- [x] Review: approved at `691f916`; carried from `691f916`: conflict-resolved restack, patch unchanged except step 2's wording, the host-row assertion of `test_brief.py` and the ceiling (5,700)
- [ ] Verified: re-verification pending at `6bf92dc`
- [x] CI green at `6bf92dc`: `gh pr checks 512`, all five jobs pass (just check on ubuntu, macOS and Windows; just eval-dry-run; just scenario)

## Internal references

CR-536 a-griller-s-brief-states-its-session-title-and-its-start-steps (batch-33).

</details>
