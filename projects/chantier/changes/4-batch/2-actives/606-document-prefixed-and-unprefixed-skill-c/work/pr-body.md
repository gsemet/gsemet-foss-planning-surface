## Summary

Each chantier skill can reach a user under two names, the plugin's prefixed form (`/chantier:chief-of-staff`) and a bare form (`/chief-of-staff`), depending on how the host discovered it. The README mixed both without saying why, and read as if only Claude Code used the prefix. It now explains the two forms once and writes every skill example with the prefix.

## Deliverables

A new "Skill names" passage under `## Install` in `README.md`:

> **Skill names.** chantier ships five skills: `chantier`, `chief-of-staff`, `griller`, `status` and
> `configure`. A session can offer each one under two names:
>
> - `/chantier:<name>`, with the plugin's prefix, when it comes from the installed plugin (Claude Code
>   names plugin skills this way);
> - `/<name>`, the bare name (`/chief-of-staff`), when it comes from a personal skills folder such as
>   `~/.agents/skills/`, which `just install-t3code-skills` fills for T3 Code with links to a
>   checkout's `skills/<name>` folders.
>
> Which form you get depends on how your host discovered the skill, not only on the host: the same
> host can offer both, or only one, depending on what is installed where. One observed case, not a
> rule: in a GitHub Copilot session with the chantier plugin installed and personal skills of the same
> names, the personal skills were the ones selected, and only the plugin skill that had no personal
> copy appeared with the `chantier:` prefix.
>
> To tell which one you have, look at your host's own list of skills (the completion list when you
> type `/`, or its skills listing where it has one). The `chantier:` prefix means the plugin. A bare
> name may be a personal copy: your personal skills folder (`~/.agents/skills/<name>`, for instance)
> shows whether one is there and where it points. Both forms run the same skill text when both point
> at the same chantier; a personal copy linked to another checkout runs that checkout's text. To go
> back from the T3 Code links to the plugin's copy, run `just install-t3code-skills --uninstall` in
> the checkout they point at: it removes them.

Install paragraph, before:

> Then restart the session and type one of the entries (on Claude Code, `/chantier:<name>`):
> `/chantier` asks Chief of Staff or Griller, `/chief-of-staff` makes it the Chief of Staff, its
> mode following the surface (`/chief-of-staff foreman` or `/chief-of-staff direct` to force one),
> `/griller` makes it a Griller, [...]

After:

> Then restart the session and type one of the entries, written here with the plugin's prefix (or the
> bare name, depending on how your host found the skill: see Skill names, below):
> `/chantier:chantier` asks Chief of Staff or Griller, `/chantier:chief-of-staff` makes it the Chief
> of Staff, its mode following the surface (`/chantier:chief-of-staff foreman` or
> `/chantier:chief-of-staff direct` to force one), `/chantier:griller` makes it a Griller, [...]

Use table, the two rows that change (first column only):

| Before | After |
| --- | --- |
| "become chief of staff" (`/chief-of-staff`) | "become chief of staff" (`/chantier:chief-of-staff`) |
| "you are a griller" (`/griller`) | "you are a griller" (`/chantier:griller`) |

The "status?", "configure" and "chantier reload" rows already used the prefix.

No screenshot: only Markdown text changes.

## Blast radius

One Markdown page; no code, skill, agent or CLI change. A plain `git revert` restores the previous text.

Grade: 1

## Autonomous decisions

- Examples use the prefixed form `/chantier:<name>`, the form the rest of the README already used; the bare name is explained once.
- Only `README.md` changes, as the request asks.

## Known gaps

- `docs/use-cases-foreman.md` still writes `/chief-of-staff` bare.
- Only the Claude Code prefixed form, the T3 Code links and one GitHub Copilot session are described; how other hosts resolve a name clash is not stated.

<details>
<summary>Details</summary>

## Changes

- `README.md`: the new "Skill names" passage; the Install paragraph, the `init` paragraph and two Use table rows now use the prefixed form; the two "on Claude Code" parentheses are gone, one pointer to the new passage stands in their place. `/chantier-board` is unchanged.

## Impacts

Readers see one written form for skill commands and learn why their host may show another.

## Test plan

- [x] No behaviour change
- [x] Local gates at `acba73e`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `912219f`, after at `acba73e`
- [x] Review: approved at `acba73e`
- [x] Verified at `acba73e`
- [ ] CI green at `acba73e`: every job passed but `just check (macos-latest, 1/2)`, still running when this was written

</details>

## Internal references

- CR-606 "Document the prefixed and unprefixed forms of chantier's skills" (`skill-names`).
