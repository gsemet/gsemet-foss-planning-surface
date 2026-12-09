---
title: "MCP Router: initial design"
description: Reading guide for the initial design documents of the MCP Router project.
status: draft
date: 2026-12-09
---

# MCP Router: initial design

MCP Router (working name) is a local gateway between coding agents and MCP servers. Agents see one
command-line program and one small MCP endpoint. The router holds the connections, the sign-ins,
the network settings and the skills that explain how to use each tool.

These documents are a first proposal, written before any code. The questions that shape version 1
were answered on 2026-12-09; the answers are in [open-questions.md](open-questions.md).

## Reading order

| Document | What it answers | Read it when |
| --- | --- | --- |
| [brief.md](brief.md) | What is it, for whom, what do we expect from it? | First, in five minutes |
| `user-journey-*.md` | What does it look like in use, step by step? | Right after the brief, to see it concretely |
| [open-questions.md](open-questions.md) | Which questions were asked, and what was decided? | Before reviewing the design |
| [design.md](design.md) | Which architecture, and why this one? | To challenge the choices |
| `requirements-*.md` | What must the product do, theme by theme? | To check that nothing is missing |
| [threat-model.md](threat-model.md) | What can go wrong, and what stops it? | Before trusting it with credentials |
| [spec.md](spec.md) | What would version 1 look like in practice? | Last; this one is disposable |

The requirements are split by theme:

| File | Prefix | Theme |
| --- | --- | --- |
| [requirements-agent-interface.md](requirements-agent-interface.md) | `AGT` | What the agent sees: the CLI and the MCP endpoint |
| [requirements-connectors.md](requirements-connectors.md) | `CON` | The upstream MCP servers behind the router |
| [requirements-skills.md](requirements-skills.md) | `SKL` | Skills loaded from git and served on demand |
| [requirements-auth.md](requirements-auth.md) | `AUT` | Sign-in methods and secret storage |
| [requirements-network.md](requirements-network.md) | `NET` | Certificates, proxies and routing |
| [requirements-remote.md](requirements-remote.md) | `REM` | Several machines: the hub, its satellites and the link |
| [requirements-ui.md](requirements-ui.md) | `UI` | Tray icon, web UI and headless use |
| [requirements-security.md](requirements-security.md) | `SEC` | Permissions, audit and protection of the router itself |
| [requirements-packaging.md](requirements-packaging.md) | `PKG` | Installation, platforms and open-source rules |

The user journeys show the main uses with terminal pictures and the JSON exchanged:

| File | Journey |
| --- | --- |
| [user-journey-first-setup.md](user-journey-first-setup.md) | From installation to two connected services, with one sign-in |
| [user-journey-agent-task.md](user-journey-agent-task.md) | An agent carries out one task on two services, guided by a skill |
| [user-journey-remote-host.md](user-journey-remote-host.md) | Several machines and one hub: agents keep working while the laptop is closed |
| [user-journey-corporate-network.md](user-journey-corporate-network.md) | Proxies and certificates, and a service behind a second proxy |
| [user-journey-skill-update.md](user-journey-skill-update.md) | A change to a skill in git reaches every agent |

## How the documents relate

```mermaid
flowchart LR
    B["brief"] --> R["requirements"]
    T["threat model"] --> R
    R --> D["design"]
    Q["questions and decisions"] --> D
    D --> S["spec"]
    S --> J["user journeys"]
```

The requirements are the stable part: they say what is needed and why. The design explains the
choices that satisfy them. The spec is derived from both and can be thrown away and rebuilt when the
requirements change. The user journeys illustrate the spec and are rebuilt with it.

## Conventions

- **Requirement IDs** are stable: a prefix and a number, such as `NET-06`. A removed requirement
  keeps its number; the number is never reused.
- **Priority** is one word: `Must` (version 1 is not usable without it), `Should` (expected in
  version 1, can slip), `Could` (wanted later).
- Each requirement has a **Why** (the reason, for the human reader) and a **Check** (how a person or
  an agent verifies it).
- **No organisation-specific value** appears in these documents: every host name, client ID and
  repository address is an example on `example.com`.
