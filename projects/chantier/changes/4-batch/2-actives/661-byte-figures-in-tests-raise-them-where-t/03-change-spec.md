# Select the byte tests on a card edit and name the figure to set

## Goal

A CR that grows a card, a brief or a help topic learns it from its own fast gate, in the round that grows the text, and is told which figure to raise and to what. Today the red shows only in CI: in batch-36, CR-642, CR-640 and CR-651 stopped at their round limit on these figures, and CR-654 stood on a red base.

## Today, at `1c951531`

- `skills/chantier/scripts/cli/tests/test_brief_bytes.py` holds one figure per role (`BRIEF_BYTES`). `skills/chantier/scripts/cli/tests/test_help_topics.py` holds two totals (`TOPICS_TOTAL`, `REFERENCES_TOTAL`).
- `just check-changed <base>` runs `scripts/changed_tests.py`, which follows Python imports only. Both test files import chantier modules, so they miss the rule "a test that imports no chantier module always runs". An edit of `references/coder.md`, `references/topics/lease.md`, `references/topics.json`, `references/hosts/t3code.json` or `roles.yaml` selects 40 test files and neither byte test. An edit of `commands/brief_facts.py` or `commands/brief_parts.py` does the same.
- A brief over its figure fails with `(role, total)` only. A total over its figure says to raise "the figure", without its name or the new value.

## What changes

### 1. The selection: `scripts/changed_tests.py`

A changed path in the list below selects both `test_brief_bytes.py` and `test_help_topics.py`, in addition to what the present rules select:

- any file under `skills/chantier/references/` (cards, `floor.md`, `topics/`, `topics.json`, `hosts/`, `forges/`), added, edited, deleted or renamed;
- `skills/chantier/roles.yaml`, which says what each brief holds;
- the modules that write a brief's text, under `skills/chantier/scripts/cli/src/chantier/`: `commands/brief*.py`, `commands/driver.py`, `commands/facts.py`, `commands/orders.py` and `playbook/lines.py`.

The list is one constant in the script. The present rules, the whole-suite causes, the options and the printed line keep their form. The module's docstring gains this rule, and its last sentence, which says a changed card selects nothing more, is corrected.

### 2. The failure messages

Each names the constant, its file, the measured size, the present figure and the figure to set:

- `test_brief_bytes.py`, for a role's brief, for example: `coder's brief is 4,455 bytes, past its figure 4,400: set BRIEF_BYTES["coder"] to 4_500 in test_brief_bytes.py in this PR, or remove as much text`.
- `test_help_topics.py`, one line per total passed, for example: `references/topics: 382,950 bytes, past its figure 382,900: set TOPICS_TOTAL to 383_000 in test_help_topics.py in this PR, or remove as much text elsewhere`. The other total names `REFERENCES_TOTAL`.

The figure to set is the measure rounded up to the next 100 bytes, the convention both files already state (question 1).

### 3. The figures

They stay a size guard, with no headroom added. This CR changes none of them: it adds no text to a card, a brief or a topic. The comparison stays "at or below the figure".

## Decisions

- D1 (the Chief of Staff's default, reviewed at the PR): no headroom; the figures stay an exact size guard; `scripts/changed_tests.py` selects both byte tests on any card, brief or topic edit; the failure says the figure to set, so the CR that grows the text raises it in the same round. Sections 1 to 3 apply it.

## Out of scope

- Headroom, a tool that rewrites the figures, or another way of measuring.
- The fixed limits `FLOOR_BYTES`, `AGENTS_LINES` and `AGENTS_BYTES`, with their messages. The `AGENTS.md` message says never to raise its limit.
- The cards, briefs and topics themselves, and what CI runs.
- Two parallel CRs that each raise the same figure from the same base: once one merges, the other may need a second raise after its rebase. Its gate then selects the tests and gives the new figure.

## Evidence

1. `test_changed_tests.py`, on the repository's real tree at the head under test: one changed path of each kind in section 1 (a card, `floor.md`, a topic, `topics.json`, a `hosts/` file, a `forges/` file, `roles.yaml`, and each listed module) selects both byte tests, without the whole suite. A deleted card's path does too. Every entry of the constant matches at least one existing file, and both test files exist, so a rename cannot empty the rule silently.
2. The existing cases of `test_changed_tests.py` pass unchanged: `clients/web/app.js` gains nothing, and a tree without the byte tests raises no error.
3. In the worktree, with a scratch edit of the shipped `references/coder.md` that takes the coder's brief and both totals past their figures: `just test-changed <base> --list` lists both tests, and `just test-changed <base>` fails with the three messages. Setting exactly the figures they name turns both files green. The edit and the figures are then reverted, and the output is kept as evidence.
4. `git diff <base>` shows no changed figure and no change under `skills/chantier/references/`.
5. `just check-changed <base>` passes, then the PR's `check` jobs on Linux, macOS and Windows.

The change touches no CLI command, card or scenario, so it owes no long gate.

## Questions for the Chief of Staff

1. D1 says "exact" and "no headroom", while both files round a measure up to the next 100 bytes, which leaves up to 99 bytes of slack. This specification keeps the rounding, since D1 says the figures "stay". Should the message name the exact measure instead?
2. An edit of `AGENTS.md` does not select `test_help_topics.py` either, though that file checks the size of `AGENTS.md`. D1 names cards, briefs and topics only, so it is left out. Add `AGENTS.md` to the list in this CR?
