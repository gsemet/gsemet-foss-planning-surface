---
title: "MCP Router: design"
description: Architecture of the MCP Router and the reasons for each architectural choice.
status: draft
date: 2026-12-09
---

# MCP Router: design

[TOC]

This document explains the architecture and why each choice was made. The needs it answers are in
the `requirements-*.md` files; a decision names the requirements it serves. The questions behind
these choices, with the options that were set aside, are in [open-questions.md](open-questions.md).

## Constraints that shape the design

- The agent's context must not grow with the number of MCP servers.
- Credentials are held by the router, never by an agent.
- No machine is a single point of failure: a remote host keeps working when the desktop is off.
- It must work behind corporate proxies and custom certificate authorities, with configuration only.
- It must work without a graphical interface, and on remote hosts.
- It is open source: no organisation-specific value in the code or its defaults.

## Architecture

```svg
<svg viewBox="0 0 760 412" width="760" role="img" aria-label="Agents on top, the router daemon in the middle with its agent interface, core services and network layer, upstream services at the bottom, and the admin surface on the side.">
  <rect x="20" y="12" width="180" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="110" y="42" text-anchor="middle" fill="var(--text)" font-size="13">Agent in an IDE</text>
  <rect x="205" y="12" width="180" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="295" y="42" text-anchor="middle" fill="var(--text)" font-size="13">Agent in a terminal</text>
  <rect x="390" y="12" width="180" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="480" y="42" text-anchor="middle" fill="var(--text)" font-size="13">Unattended agent</text>

  <line x1="110" y1="62" x2="110" y2="96" stroke="var(--muted)"/>
  <polygon points="110,104 106,96 114,96" fill="var(--muted)"/>
  <line x1="295" y1="62" x2="295" y2="96" stroke="var(--muted)"/>
  <polygon points="295,104 291,96 299,96" fill="var(--muted)"/>
  <line x1="480" y1="62" x2="480" y2="96" stroke="var(--muted)"/>
  <polygon points="480,104 476,96 484,96" fill="var(--muted)"/>

  <rect x="10" y="104" width="580" height="216" rx="10" fill="var(--background)" stroke="var(--accent)" stroke-width="2"/>
  <text x="24" y="124" fill="var(--accent)" font-size="13">Router daemon, one per user on each machine</text>

  <rect x="24" y="134" width="270" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="159" y="159" text-anchor="middle" fill="var(--text)" font-size="13">Command line</text>
  <rect x="306" y="134" width="270" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="441" y="159" text-anchor="middle" fill="var(--text)" font-size="13">MCP endpoint: meta-tools and skills</text>

  <rect x="24" y="188" width="130" height="56" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="89" y="212" text-anchor="middle" fill="var(--text)" font-size="12">Tool catalog</text>
  <text x="89" y="230" text-anchor="middle" fill="var(--muted)" font-size="11">search, describe</text>
  <rect x="166" y="188" width="130" height="56" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="231" y="212" text-anchor="middle" fill="var(--text)" font-size="12">Skill store</text>
  <text x="231" y="230" text-anchor="middle" fill="var(--muted)" font-size="11">git clones, manifests</text>
  <rect x="308" y="188" width="130" height="56" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="373" y="212" text-anchor="middle" fill="var(--text)" font-size="12">Policy and audit</text>
  <text x="373" y="230" text-anchor="middle" fill="var(--muted)" font-size="11">allow, ask, deny</text>
  <rect x="450" y="188" width="130" height="56" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="515" y="212" text-anchor="middle" fill="var(--text)" font-size="12">Sign-in and secrets</text>
  <text x="515" y="230" text-anchor="middle" fill="var(--muted)" font-size="11">OS credential store</text>

  <rect x="24" y="258" width="556" height="46" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="302" y="286" text-anchor="middle" fill="var(--text)" font-size="12">Network layer: system certificates, proxy with Kerberos, routes per host</text>

  <line x1="78" y1="320" x2="78" y2="344" stroke="var(--muted)"/>
  <polygon points="78,352 74,344 82,344" fill="var(--muted)"/>
  <line x1="226" y1="320" x2="226" y2="344" stroke="var(--muted)"/>
  <polygon points="226,352 222,344 230,344" fill="var(--muted)"/>
  <line x1="374" y1="320" x2="374" y2="344" stroke="var(--muted)"/>
  <polygon points="374,352 370,344 378,344" fill="var(--muted)"/>
  <line x1="522" y1="320" x2="522" y2="344" stroke="var(--muted)"/>
  <polygon points="522,352 518,344 526,344" fill="var(--muted)"/>

  <rect x="10" y="352" width="136" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="78" y="374" text-anchor="middle" fill="var(--text)" font-size="12">MCP servers</text>
  <text x="78" y="390" text-anchor="middle" fill="var(--muted)" font-size="11">over HTTP</text>
  <rect x="158" y="352" width="136" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="226" y="374" text-anchor="middle" fill="var(--text)" font-size="12">MCP servers</text>
  <text x="226" y="390" text-anchor="middle" fill="var(--muted)" font-size="11">started by the router</text>
  <rect x="306" y="352" width="136" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="374" y="374" text-anchor="middle" fill="var(--text)" font-size="12">Git repositories</text>
  <text x="374" y="390" text-anchor="middle" fill="var(--muted)" font-size="11">skills, packs</text>
  <rect x="454" y="352" width="136" height="50" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="522" y="374" text-anchor="middle" fill="var(--text)" font-size="12">Identity providers</text>
  <text x="522" y="390" text-anchor="middle" fill="var(--muted)" font-size="11">sign-in</text>

  <rect x="620" y="134" width="130" height="170" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="685" y="158" text-anchor="middle" fill="var(--text)" font-size="13">Admin surface</text>
  <text x="685" y="190" text-anchor="middle" fill="var(--muted)" font-size="12">Tray icon</text>
  <text x="685" y="214" text-anchor="middle" fill="var(--muted)" font-size="12">Local web UI</text>
  <text x="685" y="238" text-anchor="middle" fill="var(--muted)" font-size="12">Config commands</text>
  <text x="685" y="262" text-anchor="middle" fill="var(--muted)" font-size="12">Doctor</text>
  <line x1="620" y1="219" x2="598" y2="219" stroke="var(--muted)"/>
  <polygon points="590,219 598,215 598,223" fill="var(--muted)"/>
</svg>
```

On each machine, one daemon per user does the work. Everything else is a thin client of that
daemon: the command line, the MCP endpoint an agent connects to, the tray icon and the web UI. The
daemon is the only component that holds secrets and the only one that talks to the outside.

The picture is the same on a remote host: it runs its own daemon, which the desktop sets up once and
which then works alone (D10).

## Decisions

### D01. One daemon per user on each machine, thin clients around it

**Decision.** On each machine, a background process per user owns the state: connections, tokens,
catalog, skills. The CLI starts it on demand when it is not running. Daemons on different machines
do not depend on each other: a remote host has its own (D10).

**Why.** Sign-in sessions, upstream connections and stdio servers must outlive a single command.
A token refresh must happen in one place, or two processes race and one invalidates the other.
Starting on demand covers machines with no service manager.

**Rejected.** A self-contained CLI per call: it pays connection and sign-in checks on every call
and needs file locks around every secret. One daemon for all of a user's machines: every remote
host would stop when the desktop disconnects.

Serves `AGT-01`, `AUT-10`, `CON-02`, `UI-06`, `REM-09`.

### D02. Two agent interfaces with the same capabilities

**Decision.** The router offers a CLI and an MCP endpoint. Both expose the same operations with the
same names.

**Why.** Some agents work best with shell commands, which compose with pipes and files and cost no
context until used. Others only accept MCP tools, and only the MCP endpoint can serve skills through
the protocol. Offering both lets each agent use what it supports.

Serves `AGT-01`, `AGT-02`, `AGT-08`.

### D03. Progressive disclosure through meta-tools

**Decision.** The MCP endpoint lists a fixed set of meta-tools: `search`, `describe`, `execute`,
`execute_write` and `skill`. Upstream tools are never listed to the agent host.

**Why.** This keeps the context cost constant. The agent pays for a tool definition only when it
reads one.

**Cost.** One more round trip before the first call of a tool, and the agent host no longer
validates arguments against a schema. The router validates them instead and returns precise errors.
Discovery depends on good search and on short, accurate descriptions.

Serves `AGT-03` to `AGT-06`, `AGT-15`.

```plantuml
@startuml
actor User
participant Agent
participant Router
participant "Upstream MCP server" as Up
Agent -> Router: search("create issue")
Router --> Agent: 3 matches, name and one line each
Agent -> Router: describe("tracker.create_issue")
Router --> Agent: input schema
Agent -> User: approval of execute_write, with the tool and its arguments
User --> Agent: approve
Agent -> Router: execute_write("tracker.create_issue", arguments)
Router -> Router: validate arguments, check policy
Router -> Up: tools/call
Up --> Router: result
Router --> Agent: result, labelled with its origin
@enduml
```

### D04. Reading and writing are two different meta-tools

**Decision.** `execute` runs only tools classified as read-only. Every other tool goes through
`execute_write`. The command line has the same two verbs: `execute` and `execute-write`.

**Why.** An agent host approves tool calls per tool name, and shell commands by their first words.
With a single tool for every call, the user would have to approve everything or nothing. Two names
let the host auto-approve reads and prompt for writes, which keeps the host's own permission model
useful, on both interfaces.

**Limit.** The read-only classification comes first from the upstream server's own hint, which is a
claim, not a guarantee. The policy can override it per tool.

Serves `AGT-07`, `SEC-01` to `SEC-03`.

### D05. Skills come from git and are served live

**Decision.** Skills are folders in git repositories. The router clones them, builds a manifest and
serves them three ways: the Skills over MCP extension, a fallback meta-tool, and a CLI command.
Skills and connectors are independent: either can exist without the other.

**Why.** A skill installed on disk goes stale and must be installed per agent and per machine.
A skill served by the router has one source and one version for every agent. The extension is the
standard path; the fallback covers agent hosts that do not implement it yet.

Serves `SKL-01` to `SKL-07`.

### D06. A connector is an MCP server, nothing else

**Decision.** The router connects to MCP servers over HTTP, or starts them as child processes over
stdio. It loads no plug-in code. Custom logic, such as format conversion or multi-step exports, is
written as an MCP server of its own, which the router starts like any other.

**Why.** A router that holds every credential should not run third-party code in its own process.
The MCP protocol is already the extension interface, and existing servers work unchanged.

**Rejected.** In-process plug-ins: faster to write, but they share the daemon's memory and secrets.

Serves `CON-01`, `CON-02`, `SEC-11`.

### D07. Sign-in is modular, and the browser comes first

**Decision.** Each connector names an authentication type: OAuth, basic, static header, browser
session (D16), or none.
For OAuth, the router uses the authorization code flow with PKCE in the system browser when a
browser is available. A remote host borrows the desktop's browser while the desktop is connected
(D15). The device flow is used only when no browser can be reached, and a policy can forbid it.

**Why.** The system browser keeps the organisation's sign-in policy intact: hardware keys, device
checks and existing sessions all apply. The device flow asks the user to type a code on a page
opened elsewhere, which is the pattern that phishing imitates, so it stays the exception.

Serves `AUT-01` to `AUT-05`.

### D16. Browser session capture is built in, off by default, and uses an installed browser

**Decision.** For a web application with no token-based access, the router opens a window of a
browser already installed on the machine, in a profile of its own. The user signs in there, and the
router keeps the cookies named in the connector's configuration. The method is part of version 1.
It is off by default and enabled per connector, and a policy can forbid it.

**Why.** Some applications that teams depend on can be reached in no other way. Driving an
installed browser needs no download, and the organisation's sign-in applies as it is.

**Cost.** A session cookie carries the user's full rights in the application, with no scope and
often no way to revoke it. It is the method an organisation is most likely to forbid, hence the
default and the policy. A remote host cannot renew such a session by itself: the desktop captures
it and sends it at the next sync.

**Rejected.** A bundled automation browser: a large download at first run, which `PKG-11` excludes.
Reading the cookies of the user's own browser profile: it would hand the router every session the
user has.

Serves `AUT-16`, `AUT-18`, `AUT-19`.

### D08. Secrets live in the daemon, and only there

**Decision.** Refresh tokens and passwords are stored in the operating system's credential store.
Access tokens stay in memory. No secret is returned to an agent or written to a log. A token is used
only for the connector it was issued for. A secret leaves a daemon in one case only: toward the
daemon of a remote host that it enrolled, at enrolment or at a sync, for the connectors chosen for
that host (D15).

**Why.** An agent's context can leak through transcripts, logs and prompt injection. What the agent
never receives cannot leak that way.

Serves `AUT-06` to `AUT-10`, `SEC-07`, `REM-17`.

### D09. Network: system trust, one default proxy, exceptions per host

**Decision.** TLS is verified against the operating system's trust store. There is one default
proxy setting. A route rule can send a given host through a named proxy or directly, and it wins
over the default. Child processes receive the address of a small forwarding proxy inside the daemon,
which applies the same rules.

**Why.** Corporate certificate authorities are installed in the system store, so using it makes
custom certificates work with no configuration. Most users need one proxy; some services are
reachable through one proxy only, hence the exceptions. A child process only understands
`HTTPS_PROXY`, which cannot express per-host rules or Kerberos; the forwarding proxy gives it both.

Serves `NET-01` to `NET-10`.

### D10. A remote host is set up from the desktop, then works alone

**Decision.** Each remote host runs its own daemon, with its own copy of the configuration, its own
credentials and its own skills. The desktop enrols the host once, over SSH, and keeps it up to date
with a sync command. Once enrolled, the host does not need the desktop.

**Why.** Agents on remote hosts run for hours, often unattended, while the desktop is a laptop that
gets closed. If every call went through the desktop, closing it would stop every remote agent. With
a daemon per host, the desktop is needed to set up and to change things, not to work.

**Cost.** Credentials now exist on each enrolled host, where its administrator can read them. The
answers are in D15, in the policy per host and in the [threat model](threat-model.md). A host that
should hold nothing can still be a relay.

**Rejected.** Relay as the only model, where every host forwards its calls to the desktop: no secret
on the hosts, but the desktop becomes a single point of failure. It stays as an option, per host or
per connector, for services that only the desktop can reach and for hosts that are not trusted with
credentials. It is the default in one case only: a Linux environment hosted on the desktop itself,
which stops when the desktop stops (`REM-10`).

Serves `REM-01`, `REM-02`, `REM-08` to `REM-10`, `REM-13`, `REM-15`, `REM-18`.

::::{tab-set}
:::{tab-item} One machine
The daemon, the agents and the browser are on the same machine. This is the default and needs no
remote configuration.
:::
:::{tab-item} Desktop and remote hosts

```svg
<svg viewBox="0 0 760 240" width="760" role="img" aria-label="The desktop and the remote host each hold a router daemon with its own credentials. The desktop also has the browser. The desktop enrols and syncs the remote host over SSH, and may then disconnect.">
  <rect x="10" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="24" y="42" fill="var(--text)" font-size="13">Your desktop</text>
  <rect x="450" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="464" y="42" fill="var(--text)" font-size="13">Remote host</text>

  <line x1="290" y1="82" x2="462" y2="82" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="470,82 462,78 462,86" fill="var(--accent)"/>
  <rect x="318" y="68" width="124" height="28" rx="14" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="380" y="87" text-anchor="middle" fill="var(--accent)" font-size="12">SSH: enrol, sync</text>

  <rect x="30" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="160" y="87" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <rect x="30" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="92" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Credentials</text>
  <rect x="166" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="228" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Browser</text>
  <text x="160" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">May disconnect at any time</text>

  <rect x="470" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="600" y="87" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <rect x="470" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="532" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Own credentials</text>
  <rect x="606" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="668" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Agent</text>
  <text x="600" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">Calls the services by itself</text>
</svg>
```

The desktop enrols each host once and syncs it when something changes. Each host has its own grant
and its own policy, and keeps working when the desktop is off.
:::
:::{tab-item} Relay, as an option

```svg
<svg viewBox="0 0 760 240" width="760" role="img" aria-label="The desktop holds a router daemon, the credentials and the browser. The remote host holds the agent and its own router daemon, which keeps no credential for the relayed connectors and forwards their calls to the desktop through an SSH tunnel.">
  <rect x="10" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="24" y="42" fill="var(--text)" font-size="13">Your desktop</text>
  <rect x="450" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="464" y="42" fill="var(--text)" font-size="13">Remote host</text>

  <line x1="470" y1="82" x2="298" y2="82" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="290,82 298,78 298,86" fill="var(--accent)"/>
  <rect x="330" y="68" width="100" height="28" rx="14" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="380" y="87" text-anchor="middle" fill="var(--accent)" font-size="12">SSH tunnel</text>

  <rect x="30" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="160" y="87" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <rect x="30" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="92" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Credentials</text>
  <rect x="166" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="228" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Browser</text>
  <text x="160" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">Relayed calls leave from here</text>

  <rect x="470" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="600" y="87" text-anchor="middle" fill="var(--text)" font-size="13">Router daemon: forwards the calls</text>
  <line x1="600" y1="116" x2="600" y2="112" stroke="var(--muted)"/>
  <polygon points="600,104 596,112 604,112" fill="var(--muted)"/>
  <rect x="470" y="116" width="260" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="600" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Agent</text>
  <text x="600" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">No credentials for relayed connectors</text>
</svg>
```

A relayed connector leaves nothing on the host, and stops answering when the desktop disconnects.
It suits a service that only the desktop can reach, or a host that should hold no credential.
:::
:::{tab-item} Desktop without outbound access
Some desktops cannot reach a service at all, while a Linux host can. The desktop then marks the
connector as reached through an enrolled host: its calls go to that host's daemon over SSH, and the
host calls the service with its own grant. The desktop remains the place where the user signs in.
This is the relay used in the other direction, and it is part of version 1 (`REM-13`).
:::
::::

### D15. Each remote host gets its own grant, through the desktop's browser

**Decision.** For an OAuth connector, the remote host prepares its own sign-in request. The desktop
opens it in the system browser, where the user's existing session usually completes it with no
prompt, and passes the resulting code to the host. The host exchanges the code itself. Passwords,
static tokens and captured browser sessions are copied over the SSH channel, for the chosen
connectors only.

**Why.** The user signs in once, on the desktop, yet every host ends up with tokens of its own. The
code is useless without the verifier that only the host holds, so the desktop never sees the host's
tokens. A host can then be revoked alone.

**Rejected.** Copying the desktop's refresh token to every host: it needs no browser step, but an
identity provider that rotates refresh tokens treats a second use as theft and ends every session.
One leak would also expose every machine at once.

**Limit.** A password or a static token copied to a host cannot be revoked for that host alone: it
has to be changed at the service. When the desktop is away and a host's session expires, the device
flow is the only way to sign in again, if the policy allows it. A captured browser session can be
renewed from the desktop only.

Serves `REM-03`, `REM-16`, `REM-17`, `REM-19`.

### D11. Configuration is YAML, layered, and editable by command

**Decision.** One YAML file per user, plus optional packs fetched from git. A pack is a repository
that brings connector definitions, policy and skills, so that an organisation distributes one
address. Every setting can be changed by a command; the web UI calls the same local API.

**Why.** YAML is readable and reviewable. Packs keep organisation-specific values out of the
open-source code. Command parity is what makes headless use possible.

Serves `PKG-05` to `PKG-07`, `UI-01`, `UI-06`.

### D12. Use the system's git and ssh

**Decision.** The router calls the `git` and `ssh` programs installed on the machine.

**Why.** They already carry the user's credentials, keys, proxy and certificate settings, and
security teams already know them. A built-in git or SSH library would need all of this configured a
second time.

Serves `SKL-02`, `REM-04`.

### D13. One self-contained package, installable with uv

**Decision.** The router ships as prebuilt packages on a Python package index, one per platform,
with no dependency to resolve at install time. It is written in a compiled language, Rust
([open-questions.md](open-questions.md), Q01).

**Why.** On a corporate network, each extra dependency is one more download that can fail on a
certificate or a missing mirror entry. A program that holds credentials also benefits from a small
dependency tree. A compiled executable starts fast, which matters because agents call the CLI
often.

Serves `PKG-01` to `PKG-04`, `PKG-11`.

### D14. Corporate features are tested with local doubles

**Decision.** The test suite runs its own identity provider, authenticating proxy, private
certificate authority, MCP servers, git server, SSH server and web application with a browser-only
sign-in.

**Why.** A public project cannot test against any organisation's infrastructure, and features that
are not tested in public rot.

Serves `PKG-08`.

## Prior art

| Project or standard | What we take from it | What differs here |
| --- | --- | --- |
| [mcpx](https://github.com/lydakis/mcpx) | MCP servers as a CLI: list servers, list tools, call a tool | An MCP endpoint, skills, sign-in, proxy and remote support; servers are never picked up from other tools' configuration without an explicit import |
| [Skills over MCP](https://modelcontextprotocol.io/extensions/skills/overview) | The protocol to list and read skills, with file digests | The router is the server, and aggregates skills from git |
| MCP gateways and proxies | One endpoint in front of many servers | Runs per user on the user's machines; upstream tools are not re-exported |
| SSH agent forwarding | Remote hosts ask for operations; the secret stays at home | Kept as the relay option; by default a host holds its own grant, so that it works when the desktop is off |

## Known limits

- **Discovery.** An agent uses only what it knows exists. A vague description means a tool that is
  never called.
- **Agent host support.** Serving skills through the protocol depends on each agent host. The
  fallback tool covers the others.
- **Protocol features beyond tools.** Prompts, sampling and server-initiated requests do not pass
  through meta-tools in version 1.
- **Local servers on remote hosts.** A stdio server runs on the machine of the daemon that starts
  it, and must be installed there. A relayed one runs on the desktop and writes its files there.
  See [open-questions.md](open-questions.md), Q12.
- **Trust in the remote host.** An administrator of an enrolled host can read the credentials
  stored there. The list of connectors, the policy and the revocation per host bound what they can
  do. See [threat-model.md](threat-model.md).
