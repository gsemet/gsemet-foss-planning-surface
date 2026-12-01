# A Griller's brief states its session title and its start steps

## Goal

A Griller session started by the Chief of Staff (observed 2026-12-01, T3 Code host) read its
brief whole, then went straight to its subject and never renamed its session. Its title stayed
free, against the rule of `help titles` (`[<code>] 💬 Project · Griller · <subject>`). The only
line the Griller's brief holds on this is a pointer: "Your seat and title: `help seat`,
`help titles`" (`skills/chantier/references/griller-skill.md`, second paragraph).

After this change a Griller's brief does the work the pointer left to the Griller: it prints the
session's current title, built by the rule, and lists the start steps in order (seat, title,
then the subject) as explicit steps. A structure test checks it. The Foreman does not have the
gap (its prompt carries its title), and is not touched.

This CR goes in the running batch, `after CR-521` (the briefs and their byte ceilings are
rewritten by CR-516 to CR-521). It was filed by the Chief of Staff on the owner's word
(2026-12-01: « Ok met cette CR directement dans le batch en cours »), with no grill session:
the points marked *default* below are the Chief of Staff's cautious defaults, taken for the
owner on their « Stop les questions » (2026-12-01), as `02-answers.md` records.

## What changes

### 1. The brief prints the session's current title (`brief griller`)

- `skills/chantier/scripts/cli/src/chantier/commands/brief.py`: in `_facts`, the branch that
  builds the facts of `chief-of-staff` and `griller` (`_chief_lines`) adds one line to the
  Griller's facts only, `session title: [<code>] 💬 <Project> · Griller`, and not to the Chief
  of Staff's (its title carries `CoS` and, with a batch, ` (Batch <nn>)`: not the same line).
  The brief file holds it under `=== facts`, with the CLI line and the repository.
- The line is the base title by the rule of `skills/chantier/references/topics/titles.md`, with
  the machine's code resolved:
  - `<code>`: the first label of the machine's `hostname`; as is when it has 6 characters or
    fewer, else its first 6 characters; its first letter uppercase (`Mac`, `Battle`).
  - the icon `💬`, after one space;
  - `<Project>`: the project's name as `project_name(repo)` gives it (the project's folder in a
    surface, else the repository folder), first letter uppercase;
  - ` · ` and `Griller`. No subject: the Griller adds it (step 3 below).
- The code and the line come from one small function in the CLI, with no other reader but this
  brief; the rule stays in `titles.md`, which the line's step names once. The function reads the
  machine's name through the standard library's `socket.gethostname()` (UTF-8, portable on
  POSIX and Windows, no network, nothing written).
- A brief file stays stable between two runs of the same command on one machine (the
  existing stability check of `tests/test_brief.py`): the line holds no clock-relative value.

### 2. The start steps, in order, in the card

- `skills/chantier/references/griller-skill.md`: the sentence "Your seat and title: `help seat`,
  `help titles`." becomes three numbered steps, in this order, ahead of the grilling, each a
  real step and not a pointer:
  1. **Seat.** Read it: `$CHANTIER seat` (`help seat` for what "live" means). A Griller takes no
     seat; it never acts as the Chief of Staff while the seat names another live session.
  2. **Title.** Rename the session to the brief's `session title:` line by the host's means
     (the `set-own-title` row below); a host that cannot rename: nothing, no workaround.
  3. **Subject.** Once the user's subject is known, add a few of their words (not a slug) after
     the title, ` · <subject>`, and rename the session again by the same means.
  The rules of the code, the icon, the project and a cloud session stay in `help titles`, named
  once in step 2 as the rule's home.
- Only the card sentence that becomes false changes: the pointer above. `concepts.md`'s line on
  titles, `titles.md` and `chief-of-staff.md` stay true and are not edited.

### 3. The host row for renaming (`roles.yaml`)

- `skills/chantier/roles.yaml`, role `griller`: `rows` gains `set-own-title`, so the brief's
  `=== host rows: <host>` prints the host's way to rename a session (the row already lists
  `griller` among its roles on the `claude`, `copilot` and `t3code` hosts: `references/hosts/
  claude-code.json`, `copilot.json`, `t3code.json`). Without it the step names a means the brief
  does not print.
- No host row is written or edited, and no mark changes: a host that cannot rename keeps its
  row's own wording ("the tool … is not recorded on this host", Copilot), and step 2 says
  nothing then, with no workaround.

### 4. Other roles

The brief of any other role is searched for the same pointer, `help titles` as its only line on
the title. The search finds none whose change is the same one line: the Chief of Staff's card
names `titles` only in its list of rare cases and its title takes `CoS` and the batch suffix;
the Foreman's prompt already carries its title; the Drivers and workers name no title. None is
changed.

## Decisions of `02-answers.md`

- **Answer 1, the owner (2026-12-01).** The observed case and the wanted change are
  `intake/request.md`'s three points: (1) `brief griller` prints, in the brief itself, the
  session's current title by the rule and says to add the user's few words once the subject is
  known and to rename the session then, by the host's means (a host that cannot rename:
  nothing); (2) the brief names the start steps in order (seat, title, then the subject) as
  explicit steps, not a pointer; (3) a structure test checks that a Griller's brief carries a
  title line built by the rule. Destination: the running batch, batch-33. Done in sections 1 to
  3 above and the test below.
- **Default 1, scope.** The Griller's brief. The same one line for another role whose brief
  only points at `help titles`, only if there is one and the change is identical: section 4,
  none found.
- **Default 2, the line.** The base title by the rule with the machine's code resolved
  (`[<code>] 💬 Project · Griller`); the Griller adds the subject once known and renames by the
  host's means; a host that cannot rename: nothing, no workaround. Section 1 and steps 2 and 3.
- **Default 3, the steps.** Seat, title, then the subject, as explicit steps: section 2.
- **Default 4, the size of the change.** One parametrized structure test in an existing file; a
  card sentence only where an old one becomes false; no `AGENTS.md` edit unless a rule becomes
  false (see "The byte figure" for what the budget cannot avoid). `AGENTS.md` stays as is: the
  brief's facts already come from the CLI, and the line adds a fact, not a role's contract.
- **Default 5, the order.** The CR goes `after CR-521`, which rewrites the briefs and their byte
  ceilings (CR-516 to CR-521): it applies on top of their result, and the figure below is read
  again then.

## The byte figure

The Griller's brief on the `claude` host measures 6,441 bytes against its figure of 6,500 in
`tests/test_brief_bytes.py` (`BRIEF_BYTES["griller"]`), at head `5776b305`: 59 bytes of room.
The title line, the three steps (less the pointer they replace) and the `set-own-title` row
(a few hundred bytes) do not fit in it. The raise is therefore not avoided by this CR. The
Coder measures the brief after the change on the `claude` host (the figure's host), at the head
it rebased onto, and sets `BRIEF_BYTES["griller"]` to the measure rounded up to the next 100,
in this CR and no other figure; the PR says the old figure, the new one and what adds the
difference. Whether the room could be found elsewhere in the Griller card is a question below.

## Tests

One parametrized structure test, in `skills/chantier/scripts/cli/tests/test_brief.py` (it
already builds a world per host and runs `brief griller`), parametrized over the machine's
name, `socket.gethostname` replaced by the test (never the machine's own):

- a short name (`mac` gives `Mac`): the code as is, its first letter uppercase;
- a long name (`BattleStation` gives `Battle`; `gaetans-macbook.local` gives `Gaetan`: the first
  label, then its first 6 characters);
- a name of exactly 6 characters, kept whole;
- a name with a domain (`box.example.org` gives `Box`).

For each case the brief file of `griller` (claude host) is read and the test asserts:

1. its `=== facts` part holds the line `session title: [<code>] 💬 <Project> · Griller`, built
   from the case, the project being the test world's;
2. the card part holds the three steps in the order seat, title, subject (the steps' markers
   found at increasing positions), and no longer holds the bare pointer
   `Your seat and title: `help seat`, `help titles``;
3. the `=== host rows:` part holds `set-own-title` (the existing assertion that a brief's rows
   are exactly the role's `rows` covers the rest, on both hosts the test already runs);
4. `brief chief-of-staff` holds no `session title:` line.

`tests/test_brief_bytes.py`'s figure moves as said above; its existing test still ends the
check. `just check` runs the test and the structure tests on the cards
(`test_card_names.py`, `test_card_homes.py`) with the rest. The expected title in the test is
written in the test's cases, not computed by the function under test.

## Out of scope

- The Chief of Staff's and the Foreman's titles, `help titles`'s text, the rule itself.
- Any host row's wording or mark, or a trial of renaming on a host (the `set-own-title` row is
  already `proved` on T3 Code and `untested` elsewhere: no mark moves here).
- The `seat take --title` flow, the seat itself and the board's Griller (headless, takes no
  title: `roles.yaml`'s `board-griller`, `griller.md`'s "Started from the board").
- A check that a running session's title follows the rule after the brief (the request asks for
  the brief to state it, and for a structure test of the brief).

## Evidence that proves it

- `just check` green (Linux, macOS, Windows), with the parametrized test above and the moved
  byte figure.
- `just eval-dry-run` is owed: the change touches the CLI's `src/` (`brief.py`).
- The long gate `scenario` is owed for a change to the CLI and the cards, at the PR's head
  (`AGENTS.md`).
- The brief file `brief griller` writes on the PR's head, read whole, shows the `session title:`
  line and the three steps (pasted in the PR's Deliverables).

## Questions for the Chief of Staff

1. **The byte figure.** The brief needs more than the 59 bytes of room (the `set-own-title`
   row alone is a few hundred). Is raising `BRIEF_BYTES["griller"]` to the measured figure
   acceptable, or must the room come out of the Griller card or CR-516 to CR-521's rewrite
   first? Default 4 says "no ceiling change if it can be avoided"; it cannot be avoided without
   either dropping the host row (the step would name a means the brief does not print) or
   cutting card text, which the answers do not authorize.
2. **A cloud session.** `help titles` says `Remote` replaces the code in a cloud session "(host
   reference)", but no host reference states it (`references/hosts/*.json` name only Remote
   Control). The brief's line prints the machine's code only. Should the step also say to put
   `Remote` for a cloud session, or is that a gap to file apart?
3. **The six characters.** The rule says "first 6 letters". The spec reads it as the first 6
   characters of the first label (so a hyphen counts: `gaet-macbook.local` would give `Gaet-m`). Is that the intended reading, or
   do hyphens and digits not count?
