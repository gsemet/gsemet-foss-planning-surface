# An Environments section in the Configuration page

## Goal

On Chantier Web's Configuration page, the user describes the machines that can run Drivers, for every
project of the planning surface: add one, change its name, tags, slots or sentence, remove one, and
say which one runs the Board. Until now they edit the surface's `chantier.yaml` by hand; both ways
write the same thing.

## What is there already

Two CRs come first (`depends.json`):

- `config-page-roles-as-flows-one-focused-c`, the page's redesign. It owns the page's layout,
  components and words: one page with no tab bar, "Team" and "Settings" as jump links, sections under
  "Settings", and one Save bar.
- `describe-environments-foreman-chooses`, which defines the `environments` key of the surface root's
  `chantier.yaml`, its checks (`playbook/environments_check.py`) and what it does.

**If the redesign moved something, follow the page as it is at the branch's base**: this section goes
where the shared settings of all projects are, with the page's own components.

Code paths: `web/` is `skills/chantier/scripts/cli/src/chantier/clients/web/`, `cli/` is
`skills/chantier/scripts/cli/src/chantier/`.

Visual reference: the "Environments" section of the redesign's mock,
`../../../1-inbox/config-page-roles-as-flows-one-focused-c/prototypes/02-one-page/index.html`, with
`page.png` beside it. That folder moves with its CR: find it by its name. The mock's rows are
examples, and its README says that only the section's place is drawn there; the meaning is here.

## Decisions of the user

The answers are in the `02-answers.md` of `run-drivers-on-other-t3-code-environment`, but for the page
itself.

| Decision | Answers |
|---|---|
| The page says which environments the Foreman has, as the user describes them | Q40 |
| Per environment: a name, free tags in the user's words, a number of slots, an optional free sentence. chantier offers and guesses no tag | Q41, Q42, Q43, Q46.3 |
| The redesign goes first and owns the layout, navigation and components. This is a small CR after it: under "Settings", section "Environments", after "All projects" | Q47 |

Q47 says "tab Settings"; the redesign then chose one page with no tab, so "Settings" is a part of the
page here. **The rest is a choice of means**, to review at the PR.

## What changes

### 1. The section

"Environments", under "Settings", after "All projects" and before "Waiting", with the subtitle "The
machines Drivers can run on, for every project."

- One row per environment, in the file's order: Name, Tags, Slots, Note (optional). "Note" is the
  file's `about`. Tags are typed as words separated by commas.
- One row may be marked "Runs the Board" (`main` in the file). The mark can be set on another row or
  taken off; setting it moves it.
- "Add an environment" adds an empty row. "Remove" takes a row away; the marked row has none, as in
  the mock: the mark is moved or taken off first.
- With none described, one sentence says what the section is for, above "Add an environment".
- A line says that the file is published with the planning surface, so no address, path or personal
  detail belongs there.
- When a name changes, a line says that the machine must log in again under the new name
  (`chantier login … --environment <name>`).
- Like "All projects", the section is absent with no planning surface. Those projects edit their own
  file by hand.
- A read-only page disables every control. On a phone a row stacks and nothing overflows sideways. All
  controls work by keyboard and have a label.

### 2. What is saved

- Every change goes through the page's dry run and Save bar. The Save bar names "Environments".
- `config.put` takes one more key, `environments`, whose value is the whole list, or null to remove it.
  It belongs to the surface root's file: it joins `surface.slots` and `surface.reservation`
  (`SURFACE_CHANGES` in `cli/playbook/edit_write.py`), is saved with them in one request, and never
  with the project's keys. That is the page's rule for "All projects", with the same handling of a
  refusal and of a stale file.
- `config.get` gives the list and whether the file is writable, with the surface's file and hash.
- The checks are those of the hand-written file, word for word, on the row concerned.
- The file's other keys and their comments are kept, and an untouched list is never written. A comment
  inside the list can be lost when the list changes: the CR keeps those of the untouched entries if
  the YAML library allows it, else the section says so.
- The planning sync publishes the file, as it does for `surface`. A change counts from the next `take`
  and stops no Driver.
- One `config@1` journal line for the key when its value changed, as for the surface keys, with the
  names only.

### 3. Words and documents

- `web/js/i18n/en-board.js` and `fr-board.js`: every word in both languages.
- `web/DESIGN.md`: the section. No new token, and no new component if the page's rows are enough.
- `AGENTS.md`, "no setup" bullet, and `CONSTITUTION.md` ("The Chantier Board", "Third exception" and
  "`environments`"): the page also writes `environments` in the surface root's `chantier.yaml`.
- `docs/chantier-web.md`, `docs/server-api.md` (`config.get`, `config.put`), and
  `docs/configuring-a-project.md`: by the page or by hand. The `config` images of
  `docs/chantier-web/` are retaken.

## Differences from the mock

1. The "Runs the Board" mark can be moved. The mock only draws it.
2. The two notes, on publication and on a new name, and the sentence when nothing is described.

## Out of scope

- What the description does: limits, the Foreman's choice, the wait.
- Showing slots in use, whether a machine is on or has logged in, or a Driver's machine in other pages.
- Starting, stopping or moving a Driver, and logging a machine in.
- Suggested tags, and a project's own list of environments.
- Any other change of the page.

## Evidence

Checks on a shipped file read it at the head under test.

- **C1**: the section is under "Settings", after "All projects", and absent with no planning surface.
- **C2**: adding, changing and removing an environment each make a dry run that leaves the file
  unchanged. Save then writes the `environments` list expected, and keeps the other keys and their
  comments. Cancel writes nothing.
- **C3**: the list written by the page and the same list written by hand give the same result in
  `chantier environments`. A file written by hand shows on the page as written.
- **C4**: each refusal of the hand-written file is shown on the page with the server's text, and nothing
  is written: no name, two equal names, slots that are not a number, two marks sent by a client.
- **C5**: with a project's key, `surface.slots` and an environment all changed, one Save writes the two
  files. When the surface's file is refused or stale, the project's is written, and the page says so
  and keeps the rest pending.
- **C6**: one journal line for a changed list, none for an untouched one.
- **C7**: a read-only key and a read-only page change nothing. The section works by keyboard, and at
  375 px wide nothing overflows sideways.
- **C8**: captures on the demo project, PC and phone, before and after. The after is compared with the
  mock's section, and each difference is one listed above.
- **C9**: every word exists in English and French, and `tests/test_board_design.py` passes with no new
  token.
- **C10**: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, and the Windows
  run of `scenario` by the batch's shape. `just mod` is not owed.

## Questions for the Chief of Staff

None.
