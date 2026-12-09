---
title: "MCP Router journey: an agent works across two services"
description: What an agent and the router exchange to carry out one task on two services.
status: draft
date: 2026-12-09
---

# Journey: an agent works across two services

[TOC]

Ada asks her agent: "Which requirements of release 2.4 have no story? Create the missing ones."
The requirements are in the requirements tool and the stories in the issue tracker. The router is
the agent's only MCP server, set up as in [the first journey](user-journey-first-setup.md).

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example. Tool names
such as `tracker.create_issue` are whatever the upstream servers publish.
:::

```plantuml
@startuml
actor Ada
participant "Agent host" as Agent
participant Router
participant "Requirements MCP" as Req
participant "Tracker MCP" as Tracker
Ada -> Agent: which requirements of 2.4 have no story?
Agent -> Router: skills/list, then read one skill
Agent -> Router: search, describe
Agent -> Router: execute reqtool.search_items
Router -> Req: tools/call
Req --> Router: 3 requirements
Agent -> Router: execute tracker.search_issues
Router -> Tracker: tools/call
Tracker --> Router: no story for requirement 1042
Agent --> Ada: 1042 has no story. Create it?
Ada -> Agent: yes
Agent -> Ada: allow execute_write?
Ada --> Agent: allow
Agent -> Router: execute_write tracker.create_issue
Router -> Tracker: tools/call
Tracker --> Router: SHOP-311
Agent --> Ada: created SHOP-311
@enduml
```

## 1. Connection: four tools, whatever is behind

When the agent host connects, the router declares its capabilities and gives short instructions.
The instructions are the agent's index: they name the services, not their tools.

```json
{
  "capabilities": {
    "tools": {},
    "resources": {},
    "extensions": { "io.modelcontextprotocol/skills": {} }
  },
  "instructions": "This server gives access to these services: tracker (issue tracker), reqtool (requirements). To use one: call search with a few words, then describe for the tool you chose, then execute for a read or execute_write for a change. Tool names look like \"tracker.create_issue\". Skills explain how to carry out common tasks; search lists them too."
}
```

The answer to `tools/list` is the same with two connectors or with twenty. The input schemas are
left out here:

```json
{
  "tools": [
    { "name": "search", "description": "Find tools and skills from a few words.",
      "annotations": { "readOnlyHint": true } },
    { "name": "describe", "description": "Read one tool: its description and input schema.",
      "annotations": { "readOnlyHint": true } },
    { "name": "execute", "description": "Run a read-only tool.",
      "annotations": { "readOnlyHint": true } },
    { "name": "execute_write", "description": "Run a tool that may change something.",
      "annotations": { "readOnlyHint": false } }
  ]
}
```

The two upstream servers publish dozens of tools between them. None of their definitions is in the
agent's context yet. The fifth meta-tool, `skill`, is not listed because this host declared that it
supports skills through the protocol.

## 2. The skill arrives through the protocol

The host asks for the skills with `skills/list`. Each entry carries the skill's front matter and a
manifest of its files. One of the three entries is shown:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "resultType": "complete",
    "skills": [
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
            "digest": "sha256:93abf2e4c06d25d8b8e0f62843c1e878df279ca8420763020f384959c660645f",
            "size": 523
          },
          {
            "uri": "skill://requirement-traceability/references/story-template.md",
            "digest": "sha256:518fa01bbb4975ae42b8bbad549c8c777b383d041afe4b06571d9db2116d6a79",
            "size": 109
          }
        ]
      }
    ],
    "ttlMs": 300000,
    "cacheScope": "private"
  }
}
```

The agent picks this skill from its description. The host then reads the file with
`resources/read`, checks its size and digest against the manifest, and gives the text to the
model. This is the file, exactly as it is in the team's git repository:

```markdown
---
name: requirement-traceability
description: Check that every requirement has a story.
metadata:
  connectors: reqtool tracker
---

# Requirement traceability

1. List the requirements of the release with `reqtool.search_items`.
2. For each one, look for a story labelled `REQ-<id>` with `tracker.search_issues`.
3. Show the user the requirements that have no story. Create nothing yet.
4. When the user agrees, create each story with `tracker.create_issue`, using the fields given in
   `references/story-template.md`.
```

Nothing was written to the agent's skill folders. The supporting file is read only if the agent
reaches step 4.

## 3. Search

The agent follows the skill and looks for the first tool. The complete message is shown once; the
next steps show only the arguments and the result.

```json
{
  "jsonrpc": "2.0",
  "id": 12,
  "method": "tools/call",
  "params": {
    "name": "search",
    "arguments": { "query": "requirements of a release", "connector": "reqtool", "limit": 2 }
  }
}
```

```json
{
  "tools": [
    { "name": "reqtool.search_items", "summary": "Search items with a query.",
      "read_only": true },
    { "name": "reqtool.list_releases", "summary": "List the releases of a project.",
      "read_only": true }
  ],
  "skills": [
    { "name": "requirement-traceability",
      "description": "Check that every requirement has a story." }
  ]
}
```

One line per tool, and no schema: a search costs little context.

## 4. Describe

```json
{ "tool": "reqtool.search_items" }
```

```json
{
  "name": "reqtool.search_items",
  "description": "Search items of a project with a query. Returns at most `limit` items.",
  "input_schema": {
    "type": "object",
    "properties": {
      "project": { "type": "string" },
      "query": { "type": "string" },
      "limit": { "type": "integer", "default": 50 }
    },
    "required": ["project", "query"]
  },
  "read_only": true,
  "policy": "allow"
}
```

This is the only upstream definition the agent has paid for so far.

## 5. Execute: reads on both services

The agent host can approve `execute` once and for all: it only ever runs read-only tools.

```json
{
  "tool": "reqtool.search_items",
  "arguments": { "project": "Shop", "query": "type = Requirement AND release = '2.4'" }
}
```

```json
{
  "origin": { "connector": "reqtool", "tool": "search_items" },
  "result": {
    "items": [
      { "id": 1040, "name": "Pay by card", "status": "Accepted" },
      { "id": 1041, "name": "Cancel an order", "status": "Accepted" },
      { "id": 1042, "name": "Export orders as CSV", "status": "Accepted" }
    ],
    "total": 3
  }
}
```

The router validated the arguments against the schema, added Ada's token for the requirements
tool, and labelled the result with its origin. The agent never saw a token. It then reads the
issue tracker the same way:

```json
{
  "tool": "tracker.search_issues",
  "arguments": { "query": "project = SHOP AND labels = REQ-1042" }
}
```

```json
{
  "origin": { "connector": "tracker", "tool": "search_issues" },
  "result": { "issues": [], "total": 0 }
}
```

## 6. Execute_write: Ada decides

The skill told the agent to ask first. Ada agrees, and the agent calls the other meta-tool. The
agent host asks for this one each time, and shows what will be done:

```svg
<svg viewBox="0 0 560 214" width="560" role="img" aria-label="Approval prompt drawn by the agent host. It names the tool execute_write of the server router, shows the upstream tool tracker.create_issue and its arguments, and offers three buttons: Allow once, Always allow, Deny.">
  <rect x="1" y="1" width="558" height="212" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="20" y="30" fill="var(--text)" font-size="14" font-weight="bold">Allow this tool call?</text>
  <text x="20" y="54" fill="var(--muted)" font-size="12">Server: router</text>
  <text x="140" y="54" fill="var(--accent)" font-size="12">Tool: execute_write</text>
  <rect x="20" y="68" width="520" height="88" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="32" y="90" font-family="monospace" font-size="12" fill="var(--text)">tool:       tracker.create_issue</text>
  <text x="32" y="108" font-family="monospace" font-size="12" fill="var(--muted)">project:    SHOP</text>
  <text x="32" y="126" font-family="monospace" font-size="12" fill="var(--muted)">type:       Story</text>
  <text x="32" y="144" font-family="monospace" font-size="12" fill="var(--muted)">summary:    Export orders as CSV</text>
  <rect x="20" y="170" width="110" height="28" rx="6" fill="var(--accent)"/>
  <text x="75" y="189" text-anchor="middle" fill="var(--surface)" font-size="12">Allow once</text>
  <rect x="142" y="170" width="110" height="28" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="197" y="189" text-anchor="middle" fill="var(--text)" font-size="12">Always allow</text>
  <rect x="264" y="170" width="110" height="28" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="319" y="189" text-anchor="middle" fill="var(--text)" font-size="12">Deny</text>
</svg>
```

```json
{
  "tool": "tracker.create_issue",
  "arguments": {
    "project": "SHOP",
    "type": "Story",
    "summary": "Export orders as CSV",
    "labels": ["REQ-1042"]
  }
}
```

```json
{
  "origin": { "connector": "tracker", "tool": "create_issue" },
  "result": { "key": "SHOP-311", "url": "https://tracker.example.com/issues/SHOP-311" }
}
```

After the host's approval, the router still applies its own policy: a deny rule would have stopped
the call here. It then records the call, without the arguments unless Ada enabled them:

```json
{
  "time": "2026-12-09T10:42:07Z",
  "caller": "local",
  "connector": "tracker",
  "tool": "create_issue",
  "operation": "execute_write",
  "decision": "ask: approval left to the agent host",
  "outcome": "ok",
  "duration_ms": 412
}
```

## The same task on the command line

An agent that runs commands does the same steps with the same names, and reads the same JSON. Its
host can allow `mcp-router search`, `describe` and `execute` once, and keep asking for each
`mcp-router execute-write`.

```svg
<svg viewBox="0 0 760 234" width="760" role="img" aria-label="Terminal: the same task with commands. search returns tools and skills as JSON, execute reads the tracker, and execute-write creates the story.">
  <rect x="1" y="1" width="758" height="232" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router search "requirements of a release" --connector reqtool --limit 2</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">{"tools":[</tspan></text>
  <text x="30.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">{"name":"</tspan><tspan fill="var(--text)">reqtool.search_items</tspan><tspan fill="var(--muted)">","summary":"Search items with a query.","read_only":true},</tspan></text>
  <text x="30.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">{"name":"</tspan><tspan fill="var(--text)">reqtool.list_releases</tspan><tspan fill="var(--muted)">","summary":"List the releases of a project.","read_only":true}],</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)"> "skills":[{"name":"</tspan><tspan fill="var(--text)">requirement-traceability</tspan><tspan fill="var(--muted)">",</tspan></text>
  <text x="102.4" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">"description":"Check that every requirement has a story."}]}</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router execute tracker.search_issues --input '{"query":"project = SHOP AND labels = REQ-1042"}'</tspan></text>
  <text x="16" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">{"origin":{"connector":"tracker","tool":"search_issues"},"result":{"issues":[],"total":</tspan><tspan fill="var(--text)">0</tspan><tspan fill="var(--muted)">}}</tspan></text>
  <text x="16" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router execute-write tracker.create_issue --input @story.json</tspan></text>
  <text x="16" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">{"origin":{"connector":"tracker","tool":"create_issue"},"result":{"key":"</tspan><tspan fill="var(--green)">SHOP-311</tspan><tspan fill="var(--muted)">"}}</tspan></text>
</svg>
```

## When something goes wrong

Every failure is a structured result that tells the agent what to do next. On the MCP endpoint it
is returned as a tool error.

::::{tab-set}
:::{tab-item} Wrong arguments
The router refuses before any upstream request, and names the field:

```json
{
  "error": {
    "code": "invalid_arguments",
    "stage": "validation",
    "message": "reqtool.search_items: the field \"project\" is required.",
    "next": { "hint": "Read the schema with describe, then repeat the call." }
  }
}
```
:::
:::{tab-item} A write sent to execute
```json
{
  "error": {
    "code": "not_read_only",
    "stage": "validation",
    "message": "tracker.create_issue may change data.",
    "next": { "hint": "Use execute_write." }
  }
}
```
:::
:::{tab-item} The sign-in expired
The call returns at once instead of waiting for a browser, with a short local address that leads
to the sign-in page. The tray icon shows the same request.

```json
{
  "error": {
    "code": "auth_required",
    "stage": "sign-in",
    "message": "The sign-in at login.example.com expired. It serves tracker and reqtool.",
    "next": {
      "hint": "Open the address to sign in, or run: mcp-router auth login tracker",
      "flow": "browser",
      "url": "http://127.0.0.1:8765/sign-in/7c1e9a"
    }
  }
}
```
:::
::::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. Connection | `AGT-02`, `AGT-03`, `AGT-15` |
| 2. The skill | `SKL-04`, `SKL-06`, `SKL-08`, `SEC-10` |
| 3. Search | `AGT-04` |
| 4. Describe | `AGT-05` |
| 5. Execute | `AGT-06`, `AGT-07`, `AUT-08`, `SEC-08` |
| 6. Execute_write | `AGT-07`, `SEC-01` to `SEC-03`, `SEC-06` |
| Command line | `AGT-01`, `AGT-08`, `AGT-09` |
| Failures | `AGT-06`, `AGT-07`, `AUT-12` |
