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
- One machine, the hub, signs in and holds the credentials for all the user's machines.
- The hub need not be the machine the user sits at: agents elsewhere keep working when a laptop
  is closed.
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
  <text x="24" y="124" fill="var(--accent)" font-size="13">Router daemon of the hub</text>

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

One daemon per user does the work. Everything else is a thin client of that daemon: the command
line, the MCP endpoint an agent connects to, the tray icon and the web UI. The daemon is the only
component that holds secrets and the only one that talks to the outside.

With several machines, this picture is the hub. Every other machine runs the same program as a
satellite: the same command line and MCP endpoint in front, and a link to the hub in place of the
core services and the network layer (D10).

## Decisions

### D01. One daemon per user on each machine, thin clients around it

**Decision.** On each machine, a background process per user serves the agents of that machine. The
CLI starts it on demand when it is not running. One of the user's daemons, the hub, owns the state:
connections, tokens, catalog, skills. On the other machines, the daemon is a satellite: it keeps
the link to the hub and forwards the requests (D10).

**Why.** Sign-in sessions, upstream connections and stdio servers must outlive a single command.
A token refresh must happen in one place, or two processes race and one invalidates the other.
Starting on demand covers machines with no service manager.

**Rejected.** A self-contained CLI per call: it pays connection and sign-in checks on every call
and needs file locks around every secret. A daemon with its own state on every machine: each one
would need its own sign-in, and credentials would sit on every machine.

Serves `AGT-01`, `AUT-10`, `CON-02`, `UI-06`, `REM-22`.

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
Skills and connectors are independent: either can exist without the other. With several machines,
the hub clones the repositories, and a satellite serves what the hub holds.

**Why.** A skill installed on disk goes stale and must be installed per agent and per machine.
A skill served by the router has one source and one version for every agent. The extension is the
standard path; the fallback covers agent hosts that do not implement it yet.

Serves `SKL-01` to `SKL-07`, `REM-11`.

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
browser is available. A hub with no browser borrows the browser of a connected satellite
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
default and the policy. A hub with no browser cannot capture a session by itself: the capture
takes place on a connected satellite that has a browser, which passes the cookies to the hub and
keeps none.

**Rejected.** A bundled automation browser: a large download at first run, which `PKG-11` excludes.
Reading the cookies of the user's own browser profile: it would hand the router every session the
user has.

Serves `AUT-16`, `AUT-18`, `AUT-19`.

### D08. Secrets live in the daemon, and only there

**Decision.** Refresh tokens and passwords are stored in the operating system's credential store.
On a machine that has none, such as a Linux host with no screen, they go to an encrypted file once
the user has turned it on. Access tokens stay in memory. No secret is returned to an agent or
written to a log. A token is used only for the connector it was issued for. With several machines,
the secrets are on the hub and never leave it: a satellite holds none (D10, D15).

**Why.** An agent's context can leak through transcripts, logs and prompt injection. What the agent
never receives cannot leak that way.

Serves `AUT-06` to `AUT-10`, `SEC-07`, `REM-02`.

### D09. Network: system trust, one default proxy, exceptions per host

**Decision.** TLS is verified against the operating system's trust store. There is one default
proxy setting. A route rule can send a given host through a named proxy or directly, and it wins
over the default. Child processes receive the address of a small forwarding proxy inside the daemon,
which applies the same rules. These are the settings of the hub, which makes every call; a
satellite needs none. A server that runs on the calling machine (D18) is the exception: it uses
the settings of its own machine.

**Why.** Corporate certificate authorities are installed in the system store, so using it makes
custom certificates work with no configuration. Most users need one proxy; some services are
reachable through one proxy only, hence the exceptions. A child process only understands
`HTTPS_PROXY`, which cannot express per-host rules or Kerberos; the forwarding proxy gives it both.

Serves `NET-01` to `NET-10`.

### D10. One hub holds the access, and the other machines are satellites

**Decision.** With several machines, the user chooses one as the hub. The hub holds the
configuration, the credentials and the skills; it alone signs in and calls the services. Every
other machine is a satellite: its daemon offers the same command line and the same MCP endpoint,
and forwards each request to the hub through a link (D17). A satellite keeps nothing but the way to
reach its hub. When a result has to be saved to a file, the satellite writes it, on the machine
where the agent runs. The hub may be any of the user's machines, with or without a screen.

**Why.** One sign-in then serves every machine, and the credentials exist in one place. A refresh
token is used from one place only, which identity providers that rotate tokens require. Because the
hub need not be the laptop, the laptop is not a single point of failure: with the hub on a machine
that stays on, agents on other hosts work through the night.

**Cost.** Every call from a satellite makes one more hop, and stops when the hub cannot be
reached: the satellite returns a clear error and falls back to nothing. The hub's network is the
network of every call. The machine chosen as the hub holds everything, so it should be the one the
user trusts most ([threat model](threat-model.md)).

**Rejected.** A daemon with its own credentials on every machine, set up from the desktop: each
machine works alone, but each one holds credentials that its administrator can read, each needs
its own grant, and passwords and captured sessions have to be copied. A hub fixed on the desktop:
nothing to choose, but closing the laptop stops every remote agent. Short-lived tokens handed to
the satellites: one hop fewer, but tokens then leave the hub.

Serves `REM-01` to `REM-03`, `REM-07` to `REM-09`, `REM-13`, `REM-18`, `REM-22`.

::::{tab-set}
:::{tab-item} One machine
The daemon, the agents and the browser are on the same machine. The daemon is its own hub. This
is the default and needs no configuration.
:::
:::{tab-item} Hub on a machine that stays on

```svg
<svg viewBox="0 0 760 290" width="760" role="img" aria-label="Three machines. The laptop and the build host are satellites: each holds an agent and a router daemon that forwards to the hub through a link. The laptop also has the browser. The hub, in the middle, holds the router daemon, the credentials and the skills, and is the only one that calls the services.">
  <rect x="10" y="20" width="220" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="24" y="42" fill="var(--text)" font-size="13">Laptop, a satellite</text>
  <rect x="270" y="20" width="220" height="200" rx="10" fill="var(--background)" stroke="var(--accent)" stroke-width="2"/>
  <text x="284" y="42" fill="var(--accent)" font-size="13">Hub, always on</text>
  <rect x="530" y="20" width="220" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="544" y="42" fill="var(--text)" font-size="13">Build host, a satellite</text>

  <line x1="216" y1="82" x2="276" y2="82" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="284,82 276,78 276,86" fill="var(--accent)"/>
  <text x="250" y="74" text-anchor="middle" fill="var(--accent)" font-size="11">link</text>
  <line x1="544" y1="82" x2="484" y2="82" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="476,82 484,78 484,86" fill="var(--accent)"/>
  <text x="510" y="74" text-anchor="middle" fill="var(--accent)" font-size="11">link</text>

  <rect x="24" y="60" width="192" height="44" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="120" y="87" text-anchor="middle" fill="var(--text)" font-size="12">Router daemon: forwards</text>
  <rect x="24" y="116" width="90" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="69" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Browser</text>
  <rect x="126" y="116" width="90" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="171" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Agent</text>
  <text x="120" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">May disconnect at any time</text>

  <rect x="284" y="60" width="192" height="44" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="380" y="87" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <rect x="284" y="116" width="90" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="329" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Credentials</text>
  <rect x="386" y="116" width="90" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="431" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Skills</text>
  <text x="380" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">Signs in, makes every call</text>

  <rect x="544" y="60" width="192" height="44" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="640" y="87" text-anchor="middle" fill="var(--text)" font-size="12">Router daemon: forwards</text>
  <rect x="544" y="116" width="192" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="640" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Agent</text>
  <text x="640" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">Works while the laptop is off</text>

  <line x1="380" y1="220" x2="380" y2="238" stroke="var(--muted)"/>
  <polygon points="380,246 376,238 384,238" fill="var(--muted)"/>
  <rect x="270" y="246" width="220" height="34" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="380" y="268" text-anchor="middle" fill="var(--text)" font-size="12">Services and identity providers</text>
</svg>
```

The arrows show where the requests go. The laptop lends its browser for the sign-in and can then
be closed: the build host depends on the hub only.
:::
:::{tab-item} Hub on the desktop

```svg
<svg viewBox="0 0 760 240" width="760" role="img" aria-label="Two machines. The desktop is the hub: it holds the router daemon, the credentials and the browser. The remote host is a satellite: it holds the agent and a router daemon that forwards the calls to the desktop through an SSH link, and no credential.">
  <rect x="10" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--accent)" stroke-width="2"/>
  <text x="24" y="42" fill="var(--accent)" font-size="13">Your desktop, the hub</text>
  <rect x="450" y="20" width="300" height="200" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <text x="464" y="42" fill="var(--text)" font-size="13">Remote host, a satellite</text>

  <line x1="470" y1="82" x2="298" y2="82" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="290,82 298,78 298,86" fill="var(--accent)"/>
  <rect x="335" y="68" width="90" height="28" rx="14" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="380" y="87" text-anchor="middle" fill="var(--accent)" font-size="12">SSH link</text>

  <rect x="30" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="160" y="87" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <rect x="30" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="92" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Credentials</text>
  <rect x="166" y="116" width="124" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="228" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Browser</text>
  <text x="160" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">Every call leaves from here</text>

  <rect x="470" y="60" width="260" height="44" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="600" y="87" text-anchor="middle" fill="var(--text)" font-size="13">Router daemon: forwards the calls</text>
  <line x1="600" y1="116" x2="600" y2="112" stroke="var(--muted)"/>
  <polygon points="600,104 596,112 604,112" fill="var(--muted)"/>
  <rect x="470" y="116" width="260" height="40" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="600" y="141" text-anchor="middle" fill="var(--text)" font-size="12">Agent</text>
  <text x="600" y="196" text-anchor="middle" fill="var(--muted)" font-size="12">No credential, stops with the desktop</text>
</svg>
```

The simplest setup with a remote host: the machine that is already configured stays the hub. The
remote host stops answering when the desktop disconnects, which suits work that the user follows.
:::
:::{tab-item} Linux environment on Windows
The Linux environment is a satellite like any other, with its own name and policy on the hub. It
is paired from the Windows side, over a loopback connection instead of SSH. When the Windows
daemon is itself a satellite, it only carries the environment's link to the hub (`REM-10`).
:::
:::{tab-item} Desktop without outbound access
Some desktops cannot reach a service at all, while a Linux host can. The hub is then placed on
that host, and the desktop is one of its satellites. The desktop remains the place where the user
signs in (`REM-13`).
:::
::::

### D15. The hub signs in, with the browser of the machine where the user sits

**Decision.** Every sign-in belongs to the hub. For an OAuth connector, the hub prepares the
request with its own verifier. The request opens in the browser of the machine where the user asks
for it, by typing the sign-in command or by clicking the tray icon. That machine is the hub, or a
connected satellite: the page then redirects to the satellite's loopback address, and the
satellite passes the code to the hub through the link. The hub exchanges the code and keeps the
tokens. A password typed on a satellite, and a browser session captured there, take the same path
and are not kept on the satellite.

**Why.** The user signs in once, where they sit, in the browser that carries the organisation's
sign-in policy and their open session. The code is useless without the verifier, which never
leaves the hub, so the machine that lends its browser sees no token.

**Rejected.** A grant per machine through the same exchange: every machine then holds tokens.
Copying a refresh token from the desktop to the hub: an identity provider that rotates refresh
tokens treats a second use as theft and ends every session.

**Limit.** When no machine with a browser is connected, the device flow is the only way to sign in
again, if the policy allows it; otherwise the sign-in stays pending until such a machine connects.
The calls return at once in both cases. A browser session can be captured only on a machine that
has a browser.

Serves `REM-03`, `REM-19`, `AUT-03`.

### D17. The link is an SSH forward that either side can open

**Decision.** A satellite and its hub talk through a forward between two sockets private to the
user, carried by the system's `ssh`. The satellite opens it toward the hub, or the hub toward the
satellite, as chosen when the two are paired. Each satellite has a pairing secret, which the hub
can revoke. The side that opens the link reopens it when it drops. A Linux environment hosted on
the desktop uses a loopback connection instead of SSH.

**Why.** SSH is already there, with the user's keys and jump hosts, and no port has to be opened.
A laptop cannot be called from a server, and some servers cannot call out, so neither direction
can be the only one.

**Cost.** A link that reopens unattended needs an SSH key that works without the user. The router
prints the settings for a key limited to the link (`REM-27`).

Serves `REM-04`, `REM-05`, `REM-10`, `REM-15`, `REM-24`, `REM-26`, `REM-27`.

### D18. A local server runs on the hub, or on the calling machine when marked

**Decision.** A server started as a child process runs on the hub, like every other connector.
The configuration can mark one to run on the calling machine: the satellite's daemon starts it and
connects its streams to the hub through the link. The hub still holds the catalog, applies the
policy and writes the audit log. A connector marked this way receives no secret, and a satellite
starts its command only after the user agreed to it on that machine.

**Why.** A file tool is only useful on the machine whose files the agent works on. Keeping the hub
in charge means one policy and one log, and the rule on secrets keeps the credentials where they
are. The agreement keeps the hub from running anything it likes on the user's other machines.

Serves `REM-23`, `CON-02`.

### D19. The hub decides what each satellite may do

**Decision.** The policy of every satellite is part of the hub's configuration: the connectors it
may use, the rules on tools, who approves its writes. The hub records each call with the name of
the satellite it came from. A satellite cannot change the hub's configuration, unless the hub
marks it as an administration machine; the mark is off by default. Removing a satellite revokes
its pairing secret.

**Why.** An agent on a build host must not be able to widen its own rights, while the user needs
to manage a hub that has no screen from their laptop. One log on the hub shows what was done from
every machine.

**Cost.** An administration machine is trusted like the hub: whoever controls it can change what
the hub connects to and what it starts.

Serves `REM-06`, `REM-12`, `REM-20`, `REM-21`, `REM-25`, `SEC-01`, `SEC-06`.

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
| SSH agent forwarding | Other machines ask for operations; the secret stays in one place | That place is a hub the user chooses, not necessarily the machine they sit at, so that agents work when the laptop is off |

## Known limits

- **Discovery.** An agent uses only what it knows exists. A vague description means a tool that is
  never called.
- **Agent host support.** Serving skills through the protocol depends on each agent host. The
  fallback tool covers the others.
- **Protocol features beyond tools.** Prompts, sampling and server-initiated requests do not pass
  through meta-tools in version 1.
- **The hub is needed for every call.** A satellite does nothing without its hub. A hub on a laptop
  stops the other machines when the laptop is closed; a hub on a machine that stays on does not.
- **The hub's network is the network of every call.** A service that only another machine can
  reach is out of reach in version 1 (`NET-14`).
- **Local servers.** A stdio server runs on the hub and works on the hub's files, unless it is
  marked to run on the calling machine, where it must be installed and receives no secret. See
  [open-questions.md](open-questions.md), Q12.
- **Trust in the hub's machine.** An administrator of the machine that hosts the hub can read the
  credentials stored there. An administrator of a satellite can use the router within that
  satellite's policy while the link is open, and can read no credential. See
  [threat-model.md](threat-model.md).
- **Moving the hub.** Version 1 does not move credentials from one hub to another: the
  configuration file is copied, and the user signs in again.
