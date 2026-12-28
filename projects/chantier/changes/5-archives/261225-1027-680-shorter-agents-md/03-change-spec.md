# Shorter AGENTS.md: the detail of two bullets moves to CONSTITUTION.md

## Goal

Every agent of every role re-reads chantier's own `AGENTS.md` at each call. Two of its bullets are more than half of it, and few changes need their detail. That detail moves to `CONSTITUTION.md`, which has the same rank and is read by section. In `AGENTS.md`, two short bullets stay, each naming when to read its section. No rule changes.

Computed gain: $0.21 per CR (study `study-fuse-command-sequences`, proposal 4).

## Today, at `98be76df`

Sizes are in bytes, with LF line ends.

| Part of `AGENTS.md` | Bytes |
| --- | ---: |
| "The plugin must work with no setup" | 6,185 |
| "The CLI is one Python package" | 3,125 |
| Everything else | 7,402 |
| Total | 16,712 (6,163 tokens in the study) |

## What changes

### 1. `CONSTITUTION.md`: two new sections

They go right after "The scope of the CLI and how a tool is added", in the text and in the index:

- `## No setup, the files written and the network`: the whole text of the "no setup" bullet.
- `## The package and how it runs`: the whole text of the "one Python package" bullet.

The text is taken from `AGENTS.md` at the CR's base, so it includes what the CRs below it added. It moves word for word. Only these edits are allowed:

- line wrapping, and paragraph breaks between sentences;
- the three "see `CONSTITUTION.md`" of the "no setup" bullet, which would point at their own file, become the section's name: "`login` and `logout`" (the profiles), "The forge calls of the batch's commands" (the forge calls), "The end of a batch's last CR" (the worktree cleanup).

The file's introduction also names the two new subjects among what it holds and when to read it. `CONSTITUTION.md` stays named as code in `AGENTS.md`, never as a link: a link would make `chantier rules` load it at each start.

### 2. `AGENTS.md`: two short bullets, and one pointer

The two bullets become:

> - The plugin must work with no setup. Before you add or change a configuration file or key, a file or setting that chantier (or an agent for it) writes, a use of the network or a tool to install, read `CONSTITUTION.md`, "No setup, the files written and the network".
> - The CLI is one Python package, run by one method, and stays portable (POSIX and Windows, UTF-8 everywhere). Before you sync the checkout, run chantier by any command but the `$CHANTIER` you were given, or change the launcher, the launch modes, `pyproject.toml`, `uv.lock` or a dependency, read `CONSTITUTION.md`, "The package and how it runs".

In the bullet "The CLI's scope", the last sentence sends a new written file or use of the network to "the 'no setup' bullet". It now sends it to that section of `CONSTITUTION.md`.

The other bullets and the `## chantier` section do not change. The file comes to about 8,100 bytes.

### 3. Texts that name `AGENTS.md` as the home of the moved rules

- `evals/README.md`: "Who syncs it, and when, is AGENTS.md's rule".
- `CONTRIBUTING.md`, "Release", step 4: "after a merge that changes `uv.lock`, as AGENTS.md says".
- The docstring of `skills/chantier/scripts/cli/src/chantier/launcher.py`: "the one method AGENTS.md describes".

Each names `CONSTITUTION.md`, "The package and how it runs", as code and not as a link. `CONTRIBUTING.md`'s own copies of the launch rules stay.

### 4. Tests in `skills/chantier/scripts/cli/tests/`

These assert the moved words in `AGENTS.md`. They now read them in `CONSTITUTION.md`, with the same words and counts:

- `test_card_homes.py`: `test_the_rules_name_the_configure_session_and_no_page_says_four_skills` and `test_an_eval_launch_is_a_sync_moment_and_its_build_check_the_one_uvx_exception`.
- `test_launch_modes.py`: `test_the_shipped_docs_state_the_dev_mode_rule_and_the_checkout_build`, for both of its `AGENTS.md` checks.

`test_command_names.py` judges line by line: in the moved text, the old command names must stay on a line that says `the old form`, as today.

One small test is added: each of the two section names is in `AGENTS.md`, and is a heading and an index line of `CONSTITUTION.md`. A renamed section would otherwise leave a pointer to nothing.

## Order in the batch

This CR goes above every batch-37 CR that edits `AGENTS.md`. Those merged are already in its base. Still open: CR-675 (adds to the "no setup" bullet), CR-676 and CR-677 (edit other parts). Moving the text before CR-675 lands would conflict with it.

`initialise-a-new-project-on-a-planning-s` also adds to the "no setup" text; its specification already says that, if this CR lands first, it writes in the new section. `skills-use-the-launcher` may touch the launch text: whichever lands second writes in the new section.

## Decisions applied

- Kept for batch-37 by the owner (`eleven-answer`), with the scope of `intake/request.md`.
- The detail moves to `CONSTITUTION.md`, same rank, and two lines stay, each naming when to read its section (`short-agents-open`, the recommendation applied on the owner's word). What is left to the owner is the reading of the result: the PR shows what stays.
- Accepted risk: an agent changes what the CLI writes without opening the section. The Inspector's check of the project's rules is the net; no new check is built for it.

## Out of scope

- The memory index ($0.07 per CR): the Griller reduces it on the user's word.
- Rewording, shortening or restructuring the moved rules, or any other bullet of `AGENTS.md`.
- The copies of these rules in `CONTRIBUTING.md`, the skills and the cards.
- Any change of the CLI's behaviour.

## Evidence

All checks read the shipped files at the head under test.

- **C1**: nothing is lost or added in the move. A word-by-word comparison (whitespace ignored) of the two bullets at the CR's base with the two new sections shows only the edits that part 1 allows. Its output is kept.
- **C2**: `AGENTS.md` holds the two bullets of part 2 and the changed pointer. Its diff against the base touches nothing else.
- **C3**: the byte count of `AGENTS.md` (LF) before and after is given; after, it is at most 9,000.
- **C4**: both sections are in the index and the text of `CONSTITUTION.md` under the names `AGENTS.md` gives; the new test passes, and fails when a heading is renamed.
- **C5**: `chantier rules` lists the same project files before and after, and not `CONSTITUTION.md`.
- **C6**: no text in the repository still sends to `AGENTS.md` for a moved rule (a search for the three texts of part 3 and for "no setup" bullet), release notes and past results aside.
- **C7**: the tests of part 4 pass with their asserted words and counts unchanged.
- **C8**: the PR description shows the owner the two bullets that stay, word for word, and the sizes before and after.

Gates: `just check` as `AGENTS.md` asks. `launcher.py` is part of the CLI, even for a docstring, so the CR owes the long gate: the `just scenario (ubuntu-latest)` job green at the PR's head, and the local Windows `scenario` run when the CR is on top of its part of the stack.

Not provable in the PR: the gain itself. The next real batch shows it in a worker's first call; the cost eval cannot, since its sandbox has its own short `AGENTS.md`. The study's "21,000 to about 16,500 tokens" also counts the halved memory index. This CR alone should give about 17,800 (computed: 56 % of 6,163 tokens, less the two bullets that stay).

## Question for the Chief of Staff

1. `test_agents_md_stays_short` caps `AGENTS.md` at 18,000 bytes, which would let it grow back to twice its new size unseen. Lower the cap in this CR, to 10,000 for instance? The answers do not mention it, so this specification leaves the cap as it is. Recommended: yes.
