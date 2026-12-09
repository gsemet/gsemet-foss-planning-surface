---
title: "MCP Router requirements: connectors"
description: How the router connects to upstream MCP servers and keeps their tool catalog.
status: draft
date: 2026-12-09
---

# Requirements: connectors

[TOC]

A connector is one upstream MCP server known to the router, with its transport, its sign-in and its
policy. The router reaches it over HTTP, or starts it as a child process.

```mermaid
stateDiagram-v2
    [*] --> Disabled
    Disabled --> NeedsLogin: enable
    Disabled --> Ready: enable, no sign-in needed
    NeedsLogin --> Ready: sign-in succeeds
    Ready --> NeedsLogin: token rejected or refresh fails
    Ready --> Unreachable: network error
    Unreachable --> Ready: retry succeeds
    Ready --> Disabled: disable
    NeedsLogin --> Disabled: disable
    Unreachable --> Disabled: disable
```

## Transports

### CON-01 · Must · MCP servers over HTTP

The router shall connect to MCP servers over the protocol's HTTP transport.

- **Why:** Shared and hosted servers are reached this way.
- **Check:** A connector defined by a URL lists and calls tools.

### CON-02 · Must · MCP servers started by the router

The router shall start an MCP server as a child process over stdio, start it on first use, stop it
after a period without use, and restart it after a crash.

- **Why:** Local servers are the extension point for custom logic, and they should not run when
  nobody uses them. With several machines, the server runs on the hub, or on the calling machine
  when the connector is marked so (`REM-23`).
- **Check:** The process is absent before the first call, present after it, and absent again after
  the idle period.

### CON-13 · Could · One upstream session per caller

For servers that keep state between calls, the router could keep a separate upstream session per
caller.

- **Why:** Two agents sharing one stateful session would see each other's state.
- **Check:** State set by one caller is not visible to another.

## Definition

### CON-03 · Must · Defined in YAML

A connector shall be defined in the configuration file by a name, a short description, a transport,
an authentication type and, optionally, a proxy and a policy.

- **Why:** One readable definition replaces one configuration per agent product.
- **Check:** A connector written by hand in the file is usable after a reload.

### CON-04 · Must · Managed by command

A connector shall be added, removed, enabled, disabled and tested by commands, without editing the
file by hand.

- **Why:** Headless hosts and scripts need it, and it is what the web UI calls.
- **Check:** Each operation exists as a command and changes the file accordingly.

### CON-07 · Should · Qualified tool names

A tool should be addressed as `connector.tool`, unique across the router.

- **Why:** Two servers may publish tools with the same name.
- **Check:** Two connectors with a tool of the same name are both callable.

### CON-08 · Should · Import is explicit

The router should offer to import server definitions from other tools' configuration files, and
shall never read them without an explicit import command.

- **Why:** A server that appears without being asked for is a surprise, and can be a risk.
- **Check:** With an empty configuration, the router lists no connector, whatever other tools are
  installed.

### CON-09 · Should · Environment for child processes

A stdio connector should declare its arguments and environment variables, with secrets given by
reference to the credential store. The router should add the proxy and certificate variables. A
connector that runs on the calling machine names no secret (`REM-23`).

- **Why:** Secrets stay out of the file, and child processes work on the same network as the router.
- **Check:** The child process receives the secret and the proxy address; the file holds neither.

### CON-11 · Could · Hide tools

A connector could list tools to hide or the only tools to expose.

- **Why:** Some servers publish tools a team never wants an agent to find.
- **Check:** A hidden tool is absent from search and cannot be called.

## Catalog and state

### CON-05 · Must · Cached tool catalog

The router shall keep each connector's tool catalog in a cache, refresh it when it expires or when
the server signals a change, and answer searches from the cache when the server is unreachable.

- **Why:** Search must be fast and must not require every server to be up.
- **Check:** With the hub's network cut, search still returns tools; a call fails with a network
  error.

### CON-06 · Must · A connector needs no skill

A connector shall be fully usable through search, describe and execute when no skill refers to it.

- **Why:** Skills are help, not a prerequisite.
- **Check:** A connector with no skill is listed, searched and called.

### CON-10 · Should · Visible state

Each connector should report one state among disabled, needs sign-in, ready and unreachable, with
the last error.

- **Why:** The user and the agent need to know what to do next, not only that something failed.
- **Check:** The state shown matches the diagram above in each situation.

### CON-12 · Should · Changed definitions are flagged

The router should detect that a tool's description or schema changed since it was last seen, and
report it.

- **Why:** A tool approved once can later be redefined by its server. See `SEC-09`.
- **Check:** After an upstream change, the tool is marked as changed until acknowledged.
