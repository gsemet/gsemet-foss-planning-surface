---
title: "MCP Router requirements: skills"
description: How skills are loaded from git, kept up to date and served to agents on demand.
status: draft
date: 2026-12-09
---

# Requirements: skills

[TOC]

A skill is a folder with a `SKILL.md` file and optional supporting files. It tells an agent how to
carry out a task, often with a given set of tools. The router loads skills from git repositories and
serves them when an agent asks; nothing is copied into the agent's own folders.

With several machines, the hub clones the repositories, with the `git` program and the git
credentials found on the hub. A satellite clones nothing and serves what the hub holds (`REM-11`).

```mermaid
flowchart LR
    G["Git repository"] -->|"system git: clone, fetch"| C["Local clone"]
    C --> V["Validate each skill"]
    V --> M["Manifest: files, sizes, digests"]
    M --> X["Skills over MCP extension"]
    M --> T["Fallback meta-tool"]
    M --> L["Command line"]
```

## Sources

### SKL-01 · Must · Skills come from git repositories

The router shall load skills from one or more git repositories, each given by an address, a
reference (branch, tag or commit) and a folder inside the repository.

- **Why:** Git gives history, review and a single source for a whole team.
- **Check:** Skills of two repositories are listed together.

### SKL-02 · Must · The system's git does the work

The router shall use the `git` program installed on the machine, and shall not store git
credentials itself.

- **Why:** The user's credential helper, SSH keys, proxy and certificate settings then apply with
  no further setup.
- **Check:** A private repository that `git clone` can reach from the user's terminal is loaded
  with no credential in the router's configuration.

### SKL-12 · Could · Local folder as a source

A source could be a local folder.

- **Why:** Authors test a skill before pushing it.
- **Check:** An edit in the folder is served after a refresh.

## Updates

### SKL-03 · Must · Updates on a schedule and on demand

The router shall fetch each source at a configured interval and when asked. It shall switch to the
new version in one step, and keep serving the last good version when the fetch fails or when the
new version cannot be loaded at all. A single invalid skill is handled as in `SKL-09`.

- **Why:** Agents must never see a half-updated skill, and a network outage must not remove skills.
- **Check:** With the network cut, the skills served are unchanged; a commit with no loadable skill
  is not served.

### SKL-10 · Should · A source can be pinned

A source should accept a tag or a commit as its reference, and the router should show the commit
being served.

- **Why:** Skills are instructions given to an agent; some teams want to review before they change.
- **Check:** With a pinned commit, a new upstream commit changes nothing.

### SKL-14 · Could · Signed references

The router could require that the served commit or tag carries a valid signature.

- **Why:** It proves where the instructions come from.
- **Check:** An unsigned commit is refused when the option is on.

## Serving

### SKL-04 · Must · Served through the Skills over MCP extension

The MCP endpoint shall declare the Skills over MCP extension, list the skills with their
front matter and file manifest, and serve their files as resources, with a size and a digest for
each file.

- **Why:** This is the standard way for an agent host to discover and load skills from a server.
- **Check:** A host that implements the extension lists the skills and loads one, and the digests
  match the files.

### SKL-05 · Must · Fallback for hosts without the extension

The router shall return the same skill content through a meta-tool and through a command.

- **Why:** Not every agent host implements the extension, and agents that use the command line never
  will.
- **Check:** The text returned by the three paths is identical.

### SKL-06 · Must · Nothing is installed

The router shall not write skills into any agent host's skill or configuration folder.

- **Why:** Installed copies go stale and differ between agents. Serving has one version.
- **Check:** After loading a skill, no file was created outside the router's own cache.

### SKL-13 · Could · Skill folder on disk on request

The router could copy a skill folder to a temporary location and return its path, when a skill's
scripts must be run from disk.

- **Why:** Some skills carry scripts that an agent runs locally.
- **Check:** The folder exists, matches the manifest, and is removed afterwards.

## Skills and connectors

### SKL-07 · Must · Skills and connectors are independent

A skill shall be served whether or not it refers to a connector, and a connector shall work whether
or not a skill refers to it.

- **Why:** Some skills are pure method; some servers need no explanation.
- **Check:** A skill with no connector and a connector with no skill both work.

### SKL-08 · Should · A skill can name the connectors it needs

A skill should be able to list required connectors in its front matter. When one is missing or
disabled, the router should say so with the skill rather than hide the problem.

- **Why:** An agent that follows a skill without its tools wastes a turn.
- **Check:** The listing shows which requirement is not met.

## Quality

### SKL-09 · Should · Validation on load

The router should check that each skill has a `SKILL.md` with a name and a description, that the
folder name equals the name, and that sizes stay within limits. An invalid skill should be skipped
with a diagnostic and must not prevent the others from loading.

- **Why:** One broken skill in a shared repository should not break every agent.
- **Check:** A repository with one invalid skill serves all the others and reports the invalid one.

### SKL-11 · Should · Name clashes are resolved and reported

When two sources carry a skill of the same name, the first source in the configuration should win,
and the clash should be reported.

- **Why:** The result must be predictable.
- **Check:** The served skill comes from the first source, and the status shows the clash.
