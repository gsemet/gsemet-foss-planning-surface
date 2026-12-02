## Summary

A Griller session started on T3 Code read its brief, went straight to the user's subject and never renamed its session, so its title stayed free instead of following the title rule (`[<code>] 💬 Project · Griller · <subject>`). The only line the brief held on this was a pointer to two help topics. The Griller's brief now prints the session's title, already built by the rule, and lists the start steps in order (seat, title, subject) as real steps.

## Deliverables

What `brief griller` now writes (T3 Code host, at `691f916`):

```text
## Start

1. **Seat.** Read it: `$CHANTIER seat` (`help seat` for what "live" means). A Griller takes no seat; it never acts as the Chief of Staff while the seat names another live session.
2. **Title.** Rename the session to the facts' `session title:` line by the host's means (the `set-own-title` row below); a host that cannot rename: nothing, no workaround. The rule's home: `help titles`.
3. **Subject.** Once the user's subject is known, add a few of their words (not a slug) after the title, ` · <subject>`, and rename the session again by the same means.
...
session title: [Battle] 💬 Chantier · Griller

=== host rows: t3code
set-own-title: Set a session's own title (proved)
  `t3_thread_update` with `action: "rename"` and `title: "<title>"` (omit `threadId` for the current thread).
```

| | Before | After |
|---|---|---|
| Title in the brief | pointer: "Your seat and title: `help seat`, `help titles`" | `session title:` line in the facts, built by the rule |
| Start | one sentence | three numbered steps: seat, title, subject |
| Rename means | not printed | the host's `set-own-title` row printed in the brief |

Choices:
- The code is the first label of the machine's name, cut to its first 6 characters (a hyphen counts), first letter uppercase; the project is its name with a first capital. The line stops at `Griller`: the Griller adds the subject once the user's subject is known.
- The Chief of Staff's brief is unchanged (its title carries other parts).
- A host that cannot rename: nothing is done, with no workaround.
- The Griller's brief byte ceiling in `tests/test_brief_bytes.py` goes from 6,500 to 7,300: the brief measures 7,244 bytes on the Claude Code host with a 6-character machine code (the worst case), at the base of this branch. What adds the difference: the three steps (+554 bytes of card, less the pointer they replace), the `session title:` line (about 50 bytes), and the `set-own-title` host row (about 250 bytes).

## Blast radius

Grade: 1. A Griller's brief gains a line, a short section and one host row; nothing else reads them. A plain `git revert` restores the previous brief and ceiling.

## Autonomous decisions

- The byte ceiling is raised to the measure rounded up to the next 100 rather than cutting card text, because the specification does not authorise cutting it and the host row is needed for the step to name a means the brief prints.
- A machine name that is empty gives `[]` in the title; the case is not covered, as no machine reports it.

## Known gaps

- A cloud session: the title rule says `Remote` replaces the machine's code there, but no host reference states how a Griller knows it is in one, so the line prints the machine's code only and the step does not mention it. To close: a host reference that says it.
- No run of a real Griller session renaming itself on a host was made: the host row is `proved` on T3 Code, `untested` elsewhere, and no mark moved here.
- The Griller's byte ceiling was measured at the base of this branch; the rewrites of other briefs below it in the stack can change the measure.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/scripts/cli/src/chantier/commands/brief.py`: `griller_title` builds the base title; `_facts` adds `session title: …` to the Griller's facts only.
- `skills/chantier/references/griller-skill.md`: the pointer becomes a `## Start` section of three numbered steps.
- `skills/chantier/roles.yaml`: the Griller's rows gain `set-own-title`.
- `skills/chantier/scripts/cli/tests/test_brief.py`: one parametrized test over five machine names (`mac`, `BattleStation`, `gaetans-macbook.local`, a 6-character name, `box.example.org`), the machine's name replaced by the test.
- `skills/chantier/scripts/cli/tests/test_brief_bytes.py`: the Griller's ceiling.

## Impacts

A Griller started by a session now renames itself to the rule's title at its start. No visual change in the product.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_a_grillers_brief_states_its_session_title_and_its_start_steps`, 5 cases.
- [x] Local gates at `691f916`: `just check` pass (3102 passed, 39 skipped); `just eval-dry-run` pass (26 of 26 cases).
- [x] Evidence: after at `691f916`: the brief's text above, regenerated and checked on three hosts
- [x] Review: approved at `691f916`
- [x] Verified at `691f916`
- [x] CI green at `691f916`: `gh pr checks 512`, all five jobs pass (just check on ubuntu, macOS and Windows; just eval-dry-run; just scenario)

## Internal references

CR-536 a-griller-s-brief-states-its-session-title-and-its-start-steps (batch-33).

</details>
