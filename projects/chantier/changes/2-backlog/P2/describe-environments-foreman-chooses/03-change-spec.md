# Describe the environments; the Foreman chooses within their slots

## Goal

The user describes each machine that can run Drivers: a name, tags in their own words, a number of
slots, and a sentence if they like. When a CR is to start, the Foreman reads what the work needs and
what the machines offer, and chooses. It never goes over a machine's slots. When the only machine
that fits is off or full, the CR waits, the user is told why, and the other CRs go on.

With nothing described, chantier works as before this CR.

## Words, and what is there already

- **Main machine**: the one that runs the Chantier Board. **Environment**: a machine under its name,
  the main one included. **Elsewhere**: on an environment that is not the main machine.
- Code paths are under `skills/chantier/scripts/cli/src/chantier/`, cards under
  `skills/chantier/references/`.

`run-drivers-on-other-t3-code-environment` (`depends.json`) gives `login --environment <name>`, the
Board's list of logged-in machines, `take <cr> --environment <name>` for a CR of kind `change` or
`fix`, the machine on the CR's record, the topic `remote-driver` and the host capability
`start-driver-elsewhere`. Until this CR, any name that logged in is taken, on the user's word.

`surface.slots`, the limit on Drivers across the whole surface, exists (`core/surface_slots.py`).

## Decisions of the user

The answers are in the `02-answers.md` of `run-drivers-on-other-t3-code-environment`.

| Decision | Answers |
|---|---|
| The Foreman always decides: it judges what the task needs, the tags and the free slots. Nothing is chosen automatically, by load or otherwise | Q2, Q43 (replaces Q38) |
| The user describes each environment: name, free tags in their own words, number of slots | Q41, Q42, Q43 |
| chantier ships no tag, hardcodes none and guesses none. Tags advise: nothing matches them, and no project or CR carries a mandatory tag | Q42, Q43 |
| Slots are a hard limit | Q44 |
| Each environment's slots and the surface's limit both count (2 + 2 + 1 slots with a limit of 4: at most 4 Drivers) | Q46.1 |
| When the only environment that fits is off or full, the CR waits, the Foreman tells the user why and goes on with the others. It tries none that does not fit | Q46.2 |
| An optional free sentence per environment, which the Foreman reads | Q46.3 |
| The Foreman gives its reason, in one line, only when a Driver goes elsewhere (`CR-612 -> Mac, needs the GPU`) | Q46.4 |
| The Griller, when the grill shows a need, writes it in the CR in plain words | Q43 |
| In a stack, the Foreman judges whether the main machine can build and test the project; the CLI compares nothing | Q52.1 |

**The rest is a choice of means**, by the Griller (Q52) or the Spec-writer, to review at the PR.

## What changes

### 1. The description

A new key, `environments`, in the surface root's `chantier.yaml`, beside `surface`. A project that
plans in its own repository puts it in that repository's root file. The user edits the file by hand;
the Configuration page's section is a later CR.

```yaml
environments:
  - name: Battle Station
    main: yes
    tags: [windows]
    slots: 2
  - name: Mac
    tags: [mac, gpu]
    slots: 1
    about: my laptop, often closed in the evening, no CUDA
```

- `name`: required, unique. Names compare without regard to case. It is the name used at `login` and
  `take`.
- `slots`: required, a whole number, 0 or more. 0 keeps the description and sends no one there.
- `tags`: optional, any words. `about`: optional, one line.
- `main`: `yes` on one entry at most, the machine that runs the Board. With none marked, the main
  machine has no limit of its own.
- The shipped defaults set none of it. A new file, `playbook/environments_check.py`, refuses a wrong
  form with its file and line, in the style of `surface_check.py`. In a project's file on a surface
  the key is refused, as `surface` is.
- The surface's file is published with the surface: `help config` says to put no address, path or
  personal detail in it.

### 2. The limits

A new module, `core/environment_slots.py`, counts each environment's workers over every open batch of
the surface, as `core/surface_slots.py` does: a CR in `working` counts on its environment, and an open
QA order on the main machine.

- `take`, and `order qa` for the main machine, need a free slot of the batch, of the surface and of
  the environment. The check and the write are under one lock, so two projects cannot take the last
  slot. The lock is taken when environments are described, even with no `surface.slots`.
- Full: exit 2, nothing recorded, the others named with no choice made:
  `no slot on Mac for CR-101: 1 of 1 (okf-schema 1); other environments: Battle Station 1 of 2 free [windows]`.
- Once some environments are described, `take` refuses a name that is not, though it logged in:
  `Mac is not described: add it under environments in <file> (name, slots)`.
- Slots lowered below what runs stop nobody; they only refuse the next `take`.
- There is no option to go over.

### 3. What the Foreman sees

- `chantier environments` (new, read-only): one line per environment, with its name, tags, slots held
  and free, sentence, and whether it has logged in for this project. It recommends nothing. With
  nothing described it says so and names the key.
- `next --epoch` ends with the same lines when a CR can be taken and environments are described.
- **The need**: the Griller writes it in the CR in plain words. The Spec-writer copies it under the
  specification's title as `machine: this application needs a GPU`, and `next --epoch` shows it
  beside the CR. It is a sentence to read: nothing compares it with a tag.

### 4. The choice and the wait

- **Elsewhere**: `take <cr> --environment <name> --why "<reason>" --epoch <n>`. `--why` is one line; a
  `take` elsewhere without it is a usage error that gives the form. `take` prints the ask to send,
  ready made: `started CR-612 -> Mac: needs the GPU`.
- **On the main machine**, with or without its name: no reason is asked and no line printed.
- **The wait**: `take <cr> --environment <name> --later --why "<reason>" --epoch <n>` starts nothing and
  takes no slot. It records that the CR waits for that environment and prints the ask:
  `CR-612 waits for Mac: off; needs Xcode`.
  - The CR keeps its status. `next` leaves it out of the CRs to take now, names the following ones,
    and shows `CR-612 waits for Mac` with its reason. `status` shows the same.
  - `next` names the CR again when a slot frees there. For any other reason, it asks the Foreman at
    each heartbeat to check that machine, by the host's means.
  - Any later `take` of the CR ends the wait.
  - A CR that waits is not ready for the surface's reservation of a freed slot
    (`surface_slots._load`), so it holds back no other project.
- In a series or stack batch, the order rules still decide whether a following CR can start.

The reason and the wait are kept in the batch's record and events, which are never published.

### 5. Cards, rules and documents

- `foreman.md`: choose by need, tags, sentences and free slots; the wait; the one-line reason. It
  replaces the first CR's rule that a Driver goes elsewhere on the user's word. "Only an unmet
  `after`, a hold or a park keeps a CR back" gains the wait for an environment, there and in
  `status/due.py`.
- `remote-driver`: how to choose, what a stack needs, what to do with a machine that is off.
- `griller-skill.md`, `griller.md`: write a machine's need in plain words. `spec-writer.md`: the
  `machine:` line. `config`: the key. `concepts.md`, "Words": environment, slots, tags.
- `AGENTS.md`, "no setup" bullet: the key in the surface root's `chantier.yaml`, written by hand.
- `CONSTITUTION.md`: a new "`environments`" section. Reason to cite: the user's answers Q41 to Q46,
  with no measured cost.
- `docs/configuring-a-project.md`, `docs/agents-and-models.md` if it lists the keys,
  `docs/protective-rules.md`, `scenario/README.md`.

## Out of scope

- Any choice, order or advice made by the CLI from tags, sentences, needs or load.
- The Configuration page, Chantier Web and `chantier live`.
- `surface.slots` itself, only counted beside the new limit.
- Finding out from chantier that a machine is off: the Foreman reads it by the host's means.
- Counting two surfaces that share one machine together: each counts its own Drivers. The help says so.
- Drivers other than a CR's elsewhere.

## Evidence

`tests/` in one new file, `test_environments.py`, in-process on prepared states. Checks on cards and
defaults read the shipped files at the head under test.

- **C1**: the example above is read as written. Each wrong form is refused with its file and line: no
  name, two names equal but for the case, no slots, slots not a number, two `main`, an unknown key.
  In a project's file on a surface the key is refused; in a repository that plans for itself it works.
- **C2**: the limits, by `take` on a real record:

  | Environments | `surface.slots` | Result |
  |---|---|---|
  | none described (shipped) | not set | output and record as before this CR |
  | none described | 4 | as before this CR |
  | 2 + 2 + 1 | not set | a full environment refuses, the others take |
  | 2 + 2 + 1 | 4 | the fifth Driver is refused by the surface |
  | one at 0 slots | not set | it takes no one |

- **C3**: two projects asking at once for a machine's last slot: one gets it. An open QA order counts
  on the main machine.
- **C4**: a logged-in name that is not described is refused, with the key to add. A described name that
  never logged in keeps the first CR's refusal.
- **C5**: `environments` and `next --epoch` show the tags, sentence, slots and `machine:` line. A tag and
  a need with the same word change neither the order nor the result, and no text recommends a machine.
- **C6**: `--why` is asked for elsewhere only; the ask line is printed only then.
- **C7**: `--later` takes no slot. `next` goes on with the following CR, names the first again when a
  slot frees, and asks to check a machine that was off. A later `take` ends the wait.
- **C8**: a waiting CR gets no reservation of a freed surface slot, and another project takes it.
- **C9**: slots lowered under the running number stop no Driver and refuse the next one.
- **C10** (scenario, the second machine's unit): with that machine described at one slot, a first CR
  runs there, a second waits with `--later`, a third runs on the main machine, and the second is
  named and taken once the first hands back.
- **C11**: the Foreman's, Grillers' and Spec-writer's cards say the rules above, the card bodies of the
  two hosts stay identical, and the byte figures of the briefs are updated.
- **C12**: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, and the Windows
  run of `scenario` by the batch's shape. `just mod` is not owed.

## Questions for the Chief of Staff

None.
