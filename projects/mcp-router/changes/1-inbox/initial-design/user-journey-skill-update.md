---
title: "MCP Router journey: a team updates a skill"
description: How a change to a skill in git reaches every agent, with no installation.
status: draft
date: 2026-12-09
---

# Journey: a team updates a skill

Ben maintains the team's skills in a git repository. He improves `requirement-traceability`: the
agent must now check that a requirement is accepted before proposing a story. Ada and her
colleagues should get the change without doing anything.

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example.
:::

```plantuml
@startuml
actor Ben
participant "Git repository" as Git
participant "Ada's router" as Router
participant "Agent host" as Agent
actor Ada
Ben -> Git: push the reviewed change
Router -> Git: fetch, on schedule or on request
Router -> Router: validate, build the new manifest
Router -> Router: switch to the new version in one step
Agent -> Router: skills/list
Router --> Agent: same skill, new digests
Agent -> Ada: this skill changed. Use the new version?
Ada --> Agent: yes
Agent -> Router: resources/read
Router --> Agent: the new SKILL.md
@enduml
```

## 1. Ben pushes a change

A skill is a folder in the repository. The change goes through the team's usual review:

```diff
 # Requirement traceability

 1. List the requirements of the release with `reqtool.search_items`.
+   Keep only those whose status is Accepted.
 2. For each one, look for a story labelled `REQ-<id>` with `tracker.search_issues`.
```

## 2. The router picks it up

The router fetches each source at the interval set in the configuration, here every hour. Ada can
also ask for it:

```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: skills update fetches the team source, validates three skills of which one changed, and switches to the new commit.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router skills update</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="66.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">fetched</tspan></text>
  <text x="145.6" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3f9c2ab -&gt; 8d41e07</tspan></text>
  <text x="66.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">valid</tspan></text>
  <text x="145.6" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 skills, 1 changed: requirement-traceability</tspan></text>
  <text x="66.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">switched</tspan></text>
  <text x="145.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">now serving 8d41e07</tspan></text>
</svg>
```

The router used the system's `git`, validated every skill, and switched in one step. An agent
never sees half of an update.

## 3. The agent host sees a new manifest

The skill has the same address and new digests. One entry of `skills/list` after the update:

```json
{
  "uri": "skill://requirement-traceability/SKILL.md",
  "frontmatter": {
    "name": "requirement-traceability",
    "description": "Check that every requirement has a story.",
    "metadata": { "connectors": "reqtool tracker" }
  },
  "resources": [
    {
      "uri": "skill://requirement-traceability/SKILL.md",
      "digest": "sha256:4ada8d9f30163e9932dc5716056829fddd70ac3b0dabc8f1f1c858ea3b74dd28",
      "size": 568
    },
    {
      "uri": "skill://requirement-traceability/references/story-template.md",
      "digest": "sha256:518fa01bbb4975ae42b8bbad549c8c777b383d041afe4b06571d9db2116d6a79",
      "size": 109
    }
  ]
}
```

Only the first digest changed. An approval that Ada gave to the previous version does not cover
this one: the agent host asks her again, and she can see where the skill comes from.

```svg
<svg viewBox="0 0 760 144" width="760" role="img" aria-label="Terminal: the skill list shows requirement-traceability at the new commit and the other skills unchanged.">
  <rect x="1" y="1" width="758" height="142" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router skills list</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">NAME</tspan></text>
  <text x="210.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">SOURCE</tspan></text>
  <text x="275.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">COMMIT</tspan></text>
  <text x="347.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">NEEDS</tspan></text>
  <text x="484" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">CHANGED</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">issue-triage</tspan></text>
  <text x="210.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">8d41e07</tspan></text>
  <text x="347.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">tracker</tspan></text>
  <text x="484" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">requirement-traceability</tspan></text>
  <text x="210.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">8d41e07</tspan></text>
  <text x="347.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">tracker, reqtool</tspan></text>
  <text x="484" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--accent)">in 8d41e07, by Ben, 10 min ago</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">release-notes</tspan></text>
  <text x="210.4" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">8d41e07</tspan></text>
  <text x="347.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="484" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
</svg>
```

## 4. Every agent, every machine

Nothing was installed anywhere, so there is nothing to reinstall. Every agent connected to Ada's
router gets the new text at its next request. Her other machines are satellites of the same hub:
they clone nothing, and serve the same text with the same digest.

## When the update is broken

::::{tab-set}
:::{tab-item} One skill is invalid
The broken skill is skipped and reported. The others are served:

```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: skills update where one skill is invalid. It is skipped with a reason and two skills are served.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router skills update</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="66.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">fetched</tspan></text>
  <text x="145.6" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">8d41e07 -&gt; c07aa15</tspan></text>
  <text x="66.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--orange)">skipped</tspan></text>
  <text x="145.6" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">issue-triage: SKILL.md has no description</tspan></text>
  <text x="66.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">switched</tspan></text>
  <text x="145.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">now serving c07aa15, 2 skills</tspan></text>
</svg>
```
:::
:::{tab-item} The repository cannot be reached
The router keeps serving the last good version and says so in its status:

```svg
<svg viewBox="0 0 760 108" width="760" role="img" aria-label="Terminal: skills update when the repository cannot be reached. The router keeps serving the previous commit.">
  <rect x="1" y="1" width="758" height="106" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router skills update</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="66.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--red)">fetch failed</tspan></text>
  <text x="174.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">git.example.com: could not connect</tspan></text>
  <text x="66.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">still serving</tspan></text>
  <text x="174.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">8d41e07, fetched 3 hours ago</tspan></text>
</svg>
```
:::
::::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. Ben pushes a change | `SKL-01` |
| 2. The router picks it up | `SKL-02`, `SKL-03`, `SKL-09` |
| 3. A new manifest | `SKL-04`, `SEC-10` |
| 4. Every agent, every machine | `SKL-04`, `SKL-06`, `REM-11` |
| When the update is broken | `SKL-03`, `SKL-09` |
