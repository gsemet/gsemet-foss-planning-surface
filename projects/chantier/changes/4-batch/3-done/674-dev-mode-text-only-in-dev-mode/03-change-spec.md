# Serve the dev-mode text only in dev mode

## Goal

A project that uses chantier is no longer served the instructions for syncing chantier's own checkout. A dev-mode session (chantier's checkout, on the chantier project) still gets them, unchanged.

Not grilled: there is no `02-answers.md`. The defaults below are the spec-writer's, for the Chief of Staff to confirm.

## Today, at `312e962a`

- The advisor counted 25 mentions in 7 files. Most are a condition or a sentence inside a page that every project needs. One file is dev-only from end to end: `skills/chantier/references/sync-checkout.md` (4,008 bytes).
- `topics/main-checkout.md` is **not** dev-only: it is the fast-forward after a merge, which every project runs.
- `chantier help sync` prints both files in either mode, about 7.2 KB. Its trigger, "a merge recorded, the main checkout behind", is listed to every Foreman and Chief of Staff by `help --for`, so a session of another project can follow it and read the 4 KB for nothing. How often this happens was not measured.
- The skills' `$CHANTIER` paragraph also carries dev-mode text at every skill load. `skills-use-the-launcher`, bound for the same batch, rewrites it.

## What changes

### 1. A dev-only reading: `commands/help.py`, `references/topics.json`

- A reading in `topics.json` may take the form `{"dev": "<file>"}` or `{"dev": "<file>#<heading>"}`, beside the plain string and the host map. It is checked at load like the others (the file exists, the section is not empty). A map with other keys is still refused, and the refusal names both permitted maps.
- In dev mode, `help` prints a dev reading exactly as it prints a plain one.
- In plugin mode, one line replaces the text: `--- references/<file>: only for chantier's own dev mode, not printed ---`.
- The mode comes from the existing `plugin_files.is_dev_mode(repo)`, with `repo` from `Repo.find(readonly=True)`. It is looked up only when a requested topic has a dev reading, and once per call. When no project is found, or the choice is ambiguous, the mode is plugin: `help` never fails for lack of a project.

### 2. The one topic that uses it: `sync`

`sync`'s second reading becomes `{"dev": "sync-checkout.md"}`. Its first, `topics/main-checkout.md`, stays plain. Its name, roles and trigger do not change.

### 3. The project's documents

- `CONSTITUTION.md`, "`help`": it still needs no project, but finds the session's project, read-only (git reads included), when a topic has a dev-only reading, to know the mode.
- The docstring of `commands/help.py` and the help text in `declare/help.py` say the same.
- `CONTRIBUTING.md`, where it describes `sync-checkout.md`: `help sync` prints it in dev mode only.

## Defaults taken

- D1: only `sync-checkout.md` becomes dev-only. The dev-mode sentences in `batch-plan.md`, `board-restart.md`, `main-checkout.md`, `host-allow-broad.md` and `hosts/claude-code.md` stay: each is short and states its own condition, and some also tell other projects what to do.
- D2: `sync-checkout.md` keeps its path and its text. The skills and `evals/README.md` name it, and `docs/protective-rules.md` quotes it (B19).
- D3: the mode is decided by `is_dev_mode`, the rule the CLI already applies, not by a new flag or environment variable.
- D4: plugin mode prints the one line above, not silence, so a session with the wrong mode can see what it lacks.

## Out of scope

- The `$CHANTIER` paragraph of the five `SKILL.md` files, and the launcher: `skills-use-the-launcher`.
- Merging or removing topics, and the cards' topic index: `help-topics-by-real-use`.
- Direct reads of `sync-checkout.md` as a file: the skills ask for one only in dev mode.
- Any change to when or how a sync runs.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, on the shipped `topics.json` and cards at the head under test:

1. `help sync` by mode, one line per cell. The expected text is read from the shipped files.

   | Checkout (`.git` at the plugin root) | Session's project | `sync-checkout.md` |
   |---|---|---|
   | yes | chantier | printed whole |
   | yes | another | the one line |
   | no (a plugin copy) | chantier | the one line |
   | no | another | the one line |
   | yes | none found | the one line, exit 0 |

   `topics/main-checkout.md` is printed whole in every cell.
2. A topic with no dev reading (`lease`) looks up no project.
3. Prepared `topics.json` files, for what the shipped one cannot hold: a dev reading whose file is missing, one whose section is empty, and a map with an unknown key are each refused, naming the topic.
4. The existing tests that walk the readings (`test_every_topic_resolves_on_every_host` among them) accept the new form and still check the dev file.
5. Real runs, output kept: `help sync` in chantier's checkout on the chantier project, and `uvx --from "<plugin root>" chantier --skill "<skill folder>" help sync` from a throwaway repository, with the byte count of each. The second is about 4 KB smaller.

The change touches the CLI, so it owes the long gate, and the local Windows run where `AGENTS.md` asks for it. If `REFERENCES_TOTAL` is passed by the few bytes added to `topics.json`, raise it in this PR.

## Questions for the Chief of Staff

1. The gain is small: about 4 KB, only when another project's session runs `help sync`. The text every session pays for is the skills' paragraph, in `skills-use-the-launcher`. Keep this as its own CR (the default), or fold it into that one?
2. Is D1 right, leaving the short conditional sentences where they are? Moving them would save a few hundred bytes a page and risks a missed step in dev mode.
