---
title: "MCP Router: brief"
description: Summary of the problem, the main features and the expected results of the MCP Router.
status: draft
date: 2026-12-09
---

# MCP Router: brief

MCP Router is a local gateway that sits between coding agents and MCP servers. An agent sees one
command-line program and one MCP endpoint with a handful of tools, whatever the number of servers
behind it. The router owns the connections, the sign-ins, the proxy and certificate settings, and
it serves the skills that tell the agent how to use each tool.

## The problem

- **Context cost.** Every MCP server puts all its tool definitions in the agent's context, used or
  not. Ten servers can mean hundreds of definitions before the first question is asked.
- **Repeated setup.** Each agent product has its own MCP configuration and its own sign-in. The same
  server is configured, and authenticated, once per agent and once per machine.
- **Corporate networks.** Custom certificate authorities, authenticating proxies and services that
  are reachable through one proxy only make each MCP client fail in its own way.
- **Several machines.** Agents increasingly run on remote hosts, for hours and unattended. Signing
  in on each machine leaves credentials everywhere, and the browser needed to sign in is on a
  laptop that may be closed in the meantime.
- **Tools without instructions.** A tool definition says what a tool accepts, not how a team uses
  it. That knowledge lives in skills, which today are installed by hand on every machine.

## The idea

```svg
<svg viewBox="0 0 760 300" width="760" role="img" aria-label="Today every agent connects to every MCP server. With the router every agent connects to the router only.">
  <text x="190" y="26" text-anchor="middle" fill="var(--muted)" font-size="14">Today</text>
  <text x="570" y="26" text-anchor="middle" fill="var(--accent)" font-size="14">With the router</text>
  <line x1="380" y1="14" x2="380" y2="286" stroke="var(--border)" stroke-dasharray="4 4"/>

  <line x1="70" y1="84" x2="58" y2="210" stroke="var(--muted)"/>
  <line x1="70" y1="84" x2="142" y2="210" stroke="var(--muted)"/>
  <line x1="70" y1="84" x2="226" y2="210" stroke="var(--muted)"/>
  <line x1="70" y1="84" x2="310" y2="210" stroke="var(--muted)"/>
  <line x1="185" y1="84" x2="58" y2="210" stroke="var(--muted)"/>
  <line x1="185" y1="84" x2="142" y2="210" stroke="var(--muted)"/>
  <line x1="185" y1="84" x2="226" y2="210" stroke="var(--muted)"/>
  <line x1="185" y1="84" x2="310" y2="210" stroke="var(--muted)"/>
  <line x1="300" y1="84" x2="58" y2="210" stroke="var(--muted)"/>
  <line x1="300" y1="84" x2="142" y2="210" stroke="var(--muted)"/>
  <line x1="300" y1="84" x2="226" y2="210" stroke="var(--muted)"/>
  <line x1="300" y1="84" x2="310" y2="210" stroke="var(--muted)"/>

  <rect x="25" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="70" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent A</text>
  <rect x="140" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="185" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent B</text>
  <rect x="255" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="300" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent C</text>

  <rect x="22" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="58" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 1</text>
  <rect x="106" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="142" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 2</text>
  <rect x="190" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="226" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 3</text>
  <rect x="274" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="310" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 4</text>

  <text x="190" y="270" text-anchor="middle" fill="var(--muted)" font-size="12">12 connections to set up, every tool list in every context</text>

  <line x1="455" y1="84" x2="520" y2="128" stroke="var(--muted)"/>
  <line x1="570" y1="84" x2="570" y2="128" stroke="var(--muted)"/>
  <line x1="685" y1="84" x2="620" y2="128" stroke="var(--muted)"/>
  <line x1="520" y1="172" x2="443" y2="210" stroke="var(--muted)"/>
  <line x1="553" y1="172" x2="527" y2="210" stroke="var(--muted)"/>
  <line x1="587" y1="172" x2="611" y2="210" stroke="var(--muted)"/>
  <line x1="620" y1="172" x2="695" y2="210" stroke="var(--muted)"/>

  <rect x="410" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="455" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent A</text>
  <rect x="525" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="570" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent B</text>
  <rect x="640" y="50" width="90" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="685" y="72" text-anchor="middle" fill="var(--text)" font-size="13">Agent C</text>

  <rect x="470" y="128" width="200" height="44" rx="8" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="570" y="155" text-anchor="middle" fill="var(--accent)" font-size="15">MCP Router</text>

  <rect x="407" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="443" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 1</text>
  <rect x="491" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="527" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 2</text>
  <rect x="575" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="611" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 3</text>
  <rect x="659" y="210" width="72" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="695" y="232" text-anchor="middle" fill="var(--text)" font-size="13">MCP 4</text>

  <text x="570" y="270" text-anchor="middle" fill="var(--muted)" font-size="12">One interface per agent, one sign-in per provider, tools loaded on demand</text>
</svg>
```

The agent never receives the full list of upstream tools. It searches, reads the schema of the one
tool it needs, and calls it through the router. This is progressive disclosure: the context holds
what the task needs, nothing more.

## Main features

::::{grid} 1 2 3 3
:::{grid-item-card} One interface
A single CLI and a single MCP endpoint with a fixed, small set of tools, for any number of MCP
servers behind them.
:::
:::{grid-item-card} Tools on demand
Search, then describe, then execute. Upstream tool definitions enter the context only when the agent
asks for one.
:::
:::{grid-item-card} Skills served live
Skills come from git repositories and are served by the router. Nothing is installed in the agent's
folders, and an update reaches every agent at once.
:::
:::{grid-item-card} One sign-in
The router signs in once per identity provider, for every agent, every machine and every service
behind it, and keeps the secrets in the operating system's credential store. Agents never see a
token.
:::
:::{grid-item-card} Corporate networks
System certificates by default, system proxy with Kerberos on Windows and macOS, and a route per
host when a service is reachable through one proxy only.
:::
:::{grid-item-card} Several machines
One machine, the hub, signs in and makes the calls for all the others, which hold no credential and
reach it over SSH. The hub can be a machine that stays on, so agents keep working when the laptop
is closed.
:::
::::

## Who it is for

- **A developer** who uses several coding agents, on a desktop and on remote hosts, and wants to set
  up each MCP server once.
- **A team** that wants to publish its skills in one git repository and have every agent use the
  current version.
- **An organisation** with custom certificates, authenticating proxies and single sign-on, which
  needs these to work without a special build of each agent.

## What we expect

- An agent with ten connectors configured starts with the same small number of tool definitions as
  an agent with one.
- The first machine is ready after one installation command and one sign-in per identity provider.
  Each further machine needs one installation command and one pairing command, and no sign-in.
- A change to a skill in git reaches every agent at the next update, with no reinstallation.
- With the hub on a machine that stays on, an agent on a remote host keeps working when the laptop
  is closed, and no credential is stored outside the hub.
- The same binary works on a home network and behind a corporate proxy, with configuration only.
- Everything can be configured without a graphical interface.

## Out of scope

- Hosting or writing MCP servers: the router only connects to them.
- Being an agent, a model gateway or a prompt manager.
- A central, multi-user server: the router runs per user, on the user's machines. A hub serves one
  user, not a team.
- Replacing the agent host's own permission prompts: the router adds its own policy on top.

## Next step

The [questions and decisions](open-questions.md) record the choices that shape version 1. The user
journeys, listed in the [reading guide](README.md), show the product in use. The next step is to
cut the milestones of [spec.md](spec.md) into change requests.
