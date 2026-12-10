# Document the prefixed and unprefixed forms of chantier's skills

Short name: `skill-names`. Documentation only: the README, no code, card, agent or CLI change.

## Goal

A reader of the README learns that each chantier skill can reach them under two names, the
plugin's prefixed form (`/chantier:chief-of-staff`) and an unprefixed form (`/chief-of-staff`),
that which one their host offers depends on how it discovered the skill (from the installed
plugin, or from a personal skills folder), not only on the host's name, and how to tell which
form and which source they are using. The README's install, init and use examples then speak
with one voice.

## What changes

### `README.md`, a new short section on the skill names

Under `## Install`, after the paragraph that ends "...`forge-stack`." (today's "Then restart the
session and type one of the entries" paragraph) and before the init paragraph, or as a
`### Skill names` sub-heading there, the Coder adds a short passage that says:

1. chantier ships five skills: `chantier`, `chief-of-staff`, `griller`, `status`, `configure`
   (the folders under `skills/`, listed in `.github/plugin/plugin.json` and in
   `scripts/install_t3code_skills.py`'s `SKILLS`).
2. Two forms exist. Installed as a plugin, a skill can be offered with the plugin's prefix,
   `/chantier:<name>` (Claude Code names plugin skills this way). Discovered from a personal skills
   folder, such as `~/.agents/skills/`, which `just install-t3code-skills` fills with links to a
   checkout's `skills/<name>` folders for T3 Code, it is offered by its bare name, `/<name>`.
3. Which form a session offers depends on how its host discovered the skill, not only on the host:
   the same host can offer both, or only one, depending on what is installed where.
4. One observed case, stated as an observation and not a rule: in a GitHub Copilot session with
   the chantier plugin installed and personal skills of the same names, the personal skills were
   the ones selected, and only the plugin skill that had no personal copy appeared with the
   `chantier:` prefix. The passage does not claim that every host, or every Copilot version,
   resolves a name clash this way.
5. How to tell which one you have: look at the host's own list of skills (the completion list
   when typing `/`, or the host's skills listing where it has one); a `chantier:` prefix names the
   plugin; a bare name may be a personal copy, and the personal skills folder (for instance
   `~/.agents/skills/<name>`) shows whether one is there and where it points. To return to the
   plugin's copy of the T3 Code links, `just install-t3code-skills --uninstall` removes them.
6. Both forms run the same skill text when both point at the same chantier; a personal copy linked
   to another checkout runs that checkout's text.

The Coder writes the host facts only as far as they are verified here (Claude Code's
`/chantier:<name>` form, T3 Code's `~/.agents/skills/` links, the Copilot observation above); any
other host behaviour is left out rather than guessed. A command or path named must exist
(`just install-t3code-skills` and its `--uninstall` do, in `justfile` and
`scripts/install_t3code_skills.py`).

### `README.md`, the install, init and use examples made consistent

Today the README mixes forms without saying why: "How Chantier works" and "Seeing it from
outside" write `/chantier:chief-of-staff`, `/chantier:griller`, `/chantier:status`; the Install
paragraph writes `/chantier`, `/chief-of-staff`, `/griller` with "(on Claude Code,
`/chantier:<name>`)", which reads as a rule that other hosts never prefix; the init paragraph writes
`/chief-of-staff init` with the prefixed form for Claude Code; the Use table mixes
`(/chief-of-staff)`, `(/griller)` with `(/chantier:status)`, `(/chantier:configure)`.

The Coder rewrites these places so that:

- every example of a skill command in the README uses one written form, the prefixed
  `/chantier:<name>` (see Q1), and the Install paragraph, the init paragraph and the Use table's
  rows ("become chief of staff", "you are a griller", "status?", "configure", "chantier reload")
  follow it;
- the parenthesis "(on Claude Code, `/chantier:<name>`)" and "(on Claude Code,
  `/chantier:chief-of-staff init`)" are replaced by one pointer to the new passage ("or the bare
  name, depending on how your host found the skill: see Skill names"), so no sentence states a
  per-host rule the new passage does not support;
- the meaning of each example is unchanged (same arguments: `init`, `foreman`, `direct`,
  `reload`), and `/chantier-board`, a Claude Code mod and not a skill, is left as it is.

## Decisions (`02-answers.md`)

- Short name `skill-names`.
- Grilled enough with no question asked.
- No spec critic: documentation only.
- Destination: the running batch, batch-35.

Nothing else is decided by the answers; the choices above come from the request
(`intake/request.md`): the README, both forms, availability by discovery and not by host name,
the Copilot observation, how to tell form and source, no unverified universal clash rule, and
consistent install, init and use examples.

## Out of scope

- Any page but `README.md`: `docs/tutorial-claude-code.md`, `docs/use-cases*.md`,
  `docs/hosts.md` (where `docs/use-cases-foreman.md` line 12 writes `/chief-of-staff` unprefixed)
  stay as they are (see Q2).
- Any change to the skills, their names, `.github/plugin/plugin.json`, the Claude Code plugin
  manifest, `scripts/install_t3code_skills.py`, the cards or the CLI.
- A rule, a check or a CLI line that detects a name clash between a plugin and personal skills.
- Testing or asserting how hosts other than the observed ones resolve a clash.

## Evidence

- `just check-changed <base>` passes; it includes
  `skills/chantier/scripts/cli/tests/test_doc_pages.py::test_doc_pages_name_only_registered_commands_and_shipped_skills`,
  which reads `README.md` at the head under test and fails on any `/chantier:<name>` that is not a
  shipped skill, and on any `chantier <command>` in backticks the CLI does not register; and
  `test_command_names.py`, which also reads the README.
- At the PR's head, `grep -n -E '(^|[^A-Za-z-])/(chantier|chief-of-staff|griller|status|configure)\b' README.md`
  shows every skill example in the install, init and use parts in the one form chosen, the bare
  names appearing only in the new passage.
- The new passage, read at the PR's head, names: both forms, discovery as the cause, the Copilot
  observation worded as an observation, how to identify form and source, and no sentence of the
  form "host X always / never prefixes" beyond the facts listed above.
- The PR's description quotes the new passage and the before and after of the Install paragraph
  and the Use table's rows. No screenshot: nothing seen changes beyond Markdown text.

## Questions for the Chief of Staff

- Q1. Which form should the README's examples use throughout? This specification writes the
  prefixed `/chantier:<name>`, the form the rest of the README and the shipped-skill test already
  use, with the bare name explained once in the new passage. The other choice is the bare name in
  examples with the prefix explained, or both forms side by side in each example.
- Q2. Should the same consistency reach `docs/use-cases-foreman.md` (bare `/chief-of-staff`) and
  the other docs pages, or stay README only as the request says?
