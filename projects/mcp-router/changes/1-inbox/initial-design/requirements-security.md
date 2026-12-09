---
title: "MCP Router requirements: security"
description: Permissions, audit and protection of the router's own interfaces.
status: draft
date: 2026-12-09
---

# Requirements: security

[TOC]

The router concentrates the user's access to many services, and it is driven by agents that read
untrusted text. This theme covers who may call what, what is recorded, and how the router protects
its own interfaces. Sign-in and secrets are in
[requirements-auth.md](requirements-auth.md); the reasoning behind these requirements is in
[threat-model.md](threat-model.md).

## Policy

### SEC-01 · Must · A policy per tool

Each tool shall have one of three actions: allow, ask, deny. The action shall be settable per
connector, per tool name pattern, and per caller (the hub itself or a named satellite).

- **Why:** Reading an issue and deleting a project do not carry the same risk.
- **Check:** A rule on one tool changes that tool's action and no other.

### SEC-02 · Must · Safe defaults

By default, a tool that its server declares read-only shall be allowed, and every other tool shall
be asked. The policy shall be able to override the server's declaration for any tool.

- **Why:** The declaration is a claim made by the server, not a guarantee. The default is useful,
  and the user keeps the last word.
- **Check:** A tool with no declaration is asked; a tool reclassified by the policy follows the
  policy.

### SEC-03 · Must · Approval is given by a person, with full information

For an asked call, the approval request shall show the connector, the tool and the complete
arguments. The policy shall choose where approval is given: by the agent host's own tool approval,
or by the router, outside the agent's control (tray icon, web page or terminal).

- **Why:** An agent must not be able to approve its own call. Hosts that already prompt per tool
  can keep doing so. Where the agent host cannot be relied on to ask, as with an unattended agent,
  the policy makes the router ask instead.
- **Check:** With approval by the router, a write call does not run until a person approves it
  outside the agent, and is refused when nobody can be asked.

### SEC-04 · Must · Deny wins, and a pack can lock the policy

A deny rule shall win over any other rule. A policy that comes from a pack shall be lockable, so
that the user's file cannot loosen it.

- **Why:** An organisation needs rules that a local edit does not remove.
- **Check:** A user rule that allows a tool denied by a locked pack has no effect, and the status
  says why.

### SEC-12 · Should · Limits per caller

The router should limit the rate of calls and the size of results per caller.

- **Why:** An agent in a loop can make thousands of calls with the user's identity.
- **Check:** Above the limit, calls are refused with an error that states the limit.

### SEC-13 · Could · A system-wide policy file

The router could read a policy file from a system location managed by administrators.

- **Why:** Managed machines distribute settings this way.
- **Check:** A rule in the system file applies to every user of the machine.

## Protecting the router

### SEC-05 · Must · The local API is private

The daemon's local socket or pipe shall be usable by its own user only. Its HTTP interface shall
listen on the loopback interface only, require a secret token, and check the `Host` and `Origin`
headers.

- **Why:** Any web page open in the user's browser can send requests to a loopback port. Without
  these checks, a page could drive the router.
- **Check:** A request from another user, from another origin, or without the token is refused.

### SEC-11 · Should · Child processes get a minimal environment

An MCP server started by the router should receive only the variables declared for it and the
network settings, not the daemon's environment or secrets. A server started on a calling machine
(`REM-23`) receives the variables declared for it and no secret.

- **Why:** A local server is third-party code. It should see only what it was given.
- **Check:** A secret of another connector is not visible to the child process.

### SEC-14 · Must · No unrequested outbound connection

The router shall connect only to the configured connectors, their identity providers, the
configured git sources, the configured proxies, and its hub or its satellites. It shall send no
usage data.

- **Why:** A credential holder that calls home is not acceptable on a corporate network, and it
  must be verifiable.
- **Check:** With an empty configuration, the daemon makes no outbound connection.

## Untrusted content

### SEC-08 · Must · Upstream content is data

Tool descriptions, tool results and skill text shall be treated as untrusted data. The router shall
never execute them or act on instructions they contain, and shall label what it returns with its
origin.

- **Why:** Text returned by a tool can try to instruct the agent. The origin label helps the agent
  host and the user tell data from instructions.
- **Check:** A result that contains an instruction changes nothing in the router's behaviour, and
  carries its connector's name.

### SEC-09 · Should · A changed tool is asked again

When a tool's description or schema changed since the user last approved it, the next call should
be asked, whatever the previous decision.

- **Why:** An approval was given for what the tool was, not for what it became.
- **Check:** After an upstream change, an always-allowed write tool prompts once more.

### SEC-10 · Should · Skills have a visible origin

The router should serve skills only from configured sources, and show for each skill its source
and commit. A changed skill should change its digest, so that an agent host can ask for approval
again.

- **Why:** A skill is a set of instructions given to the agent. The user should know who wrote it
  and when it changed.
- **Check:** After a new commit, the digest differs and the status shows the new commit.

## Records

### SEC-06 · Must · Audit log

The router shall record every call and every sign-in event: time, caller, connector, tool, decision
and outcome. Arguments shall be recorded only when the user enables it. The log shall rotate.

- **Why:** After an incident, the user must be able to see what was done with their access.
- **Check:** A call made on a satellite appears in the hub's log with that satellite's name and the
  decision taken.

### SEC-07 · Must · Secrets are redacted everywhere

Tokens, cookies, authorization headers and proxy credentials shall be removed from logs, error
messages and diagnostics.

- **Why:** Logs are copied into tickets and chats.
- **Check:** A test that injects known secret values finds none of them in any output.
