---
title: "MCP Router: specification (version 1 sketch)"
description: A concrete, disposable sketch of version 1, derived from the requirements and design.
status: draft
date: 2026-12-09
---

# MCP Router: specification (version 1 sketch)

[TOC]

:::{important} This document is disposable
It shows one concrete shape for version 1, derived from the `requirements-*.md` files and from
[design.md](design.md). When a requirement or a decision changes, rebuild this document rather than
patch it. Names of commands, keys and tools are proposals.
:::

## Scope of version 1

Version 1 covers every `Must`, and the `Should` items listed with each milestone below. The `Could`
items are left for later. It follows the answers given in [open-questions.md](open-questions.md).

## Components

| Component | Runs on | Role |
| --- | --- | --- |
| Daemon | Every machine | On the hub: holds connections, tokens, catalog and skills; applies policy; talks to the outside. On a satellite: keeps the link and forwards |
| Command line | Everywhere | Thin client of the daemon; starts it on demand |
| MCP endpoint | Everywhere | What an agent host connects to: stdio bridge or loopback HTTP |
| Tray icon | Windows, macOS | State, prompts, opens the web page |
| Web page | Served by the daemon | Configuration and activity |
| Link | Between a satellite and its hub | Carries the satellite's requests to the hub, over the system's `ssh` |

All of these are the same program in different modes.

## Command line

```text
mcp-router status                          Daemon, connectors, hub or satellites at a glance
mcp-router connectors                      List connectors with their state
mcp-router tools <connector>               List a connector's tools, one line each
mcp-router search <text> [--connector C] [--limit N]
                                           Search tools and skills
mcp-router describe <connector.tool>       Show a tool's description and input schema
mcp-router execute <connector.tool> [--input JSON | @file | -]
                                           Run a read-only tool
mcp-router execute-write <connector.tool> [--input JSON | @file | -] [--dry-run]
                                           Run a tool that may change something
mcp-router skill <name> [file]             Print a skill, or one of its files
mcp-router skills list | update | sources [add | remove]
mcp-router auth login | logout | status [connector]
mcp-router connector add | remove | enable | disable | test <name> [options]
mcp-router hub status | join | leave | connect | disconnect | ssh-config | allow <connector>
                                           On a satellite: the hub it uses
mcp-router satellite list | add | remove | status | connect | disconnect | ssh-config <name>
                                           On the hub or an administration machine: the satellites
mcp-router config path | show | get | set | validate
mcp-router daemon start | stop | restart | status | install | uninstall
mcp-router serve [--stdio | --http]        MCP endpoint for an agent host
mcp-router ui                              Open the web page
mcp-router doctor [connector]              Staged diagnosis
```

Commands use explicit verbs, so a connector may have any name (`AGT-10`). The commands that find
and run tools and read skills (`search`, `describe`, `execute`, `execute-write`, `skill`) print JSON
on standard output and diagnostics on standard error. The other commands print a form made for a
person, and the same JSON with `--json` (`AGT-09`).

The command line has the same two verbs as the MCP endpoint (`AGT-07`, `AGT-08`). `execute` refuses
a tool that is not read-only and names `execute-write`. An agent host that approves shell commands
by their first words can then allow `mcp-router execute` once and keep asking for
`mcp-router execute-write`, where the prompt shows the tool and its arguments. `--dry-run` prints
the call without making it. When the policy says the router approves, the command waits for the
approval given in the tray icon, the web page or a terminal; when nobody can be asked, it fails with
code 2.

| Exit code | Meaning | What the caller should do |
| --- | --- | --- |
| 0 | Success | Use the result |
| 1 | Unexpected error | Report it |
| 2 | Wrong command, tool name, arguments or operation; or an approval that could not be obtained | Fix the command, or approve where the result says |
| 10 | Sign-in required | Show the user the address and code from the result |
| 20 | Network error, or the hub cannot be reached from this satellite | Run `doctor`, or reconnect; do not sign in again |
| 30 | The upstream tool returned an error | Read the tool's message |
| 40 | Denied by policy | Do not retry |
| 50 | Local error: configuration or file system | Fix the local problem |

## MCP endpoint

The endpoint lists four tools, and a fifth, `skill`, for the hosts that need it (`AGT-02`,
`AGT-03`, `SKL-05`).

| Tool | Input | Output |
| --- | --- | --- |
| `search` | `query`; optional `connector`, `limit` | Matching tools: qualified name, one-line summary, read-only flag. Matching skills: name, description |
| `describe` | `tool` | Description, input schema, read-only flag, policy action |
| `execute` | `tool`, `arguments` | The tool's result. Refuses a tool that is not read-only |
| `execute_write` | `tool`, `arguments` | The tool's result, after the policy check |
| `skill` | `name`; optional `file` | The `SKILL.md` text, or a supporting file. Hidden when the host supports the skills extension |

The endpoint's instructions are short and generated (`AGT-15`):

```text
This server gives access to these services: tracker (issue tracker), wiki (team wiki), files
(local file tools), reqtool (requirements tool).
To use one: call search with a few words, then describe for the tool you chose, then execute for
a read or execute_write for a change. Tool names look like "tracker.create_issue".
Skills explain how to carry out common tasks; search lists them too.
```

The endpoint declares the Skills over MCP extension and serves each skill's files as resources,
with their sizes and digests (`SKL-04`). A skill names the connectors it needs in its front matter,
under `metadata.connectors` (`SKL-08`).

## Configuration

One YAML file per user, on the hub (`PKG-07`). Secrets are references to the credential store
(`AUT-06`).

```yaml
version: 1

network:
  proxy:
    mode: system              # system | manual | env | none
    # url: http://proxy.example.com:3128    # with mode: manual
    auth: negotiate           # none | negotiate (Windows and macOS)
  proxies:                    # optional, for route rules
    lab:
      url: http://lab-proxy.example.com:8080
  routes:                     # optional exceptions; first match wins
    - host: "*.lab.example.com"
      via: lab
    - host: login.example.com
      via: direct
  tls:
    extra_ca: []              # added to the system trust store

secrets:
  store: system               # system | file: an encrypted file, for a host with no credential store

skills:
  sources:
    - name: team
      git: https://git.example.com/team/agent-skills.git
      ref: main
      path: skills
      update: 1h

connectors:
  tracker:
    description: Issue tracker
    url: https://tracker-mcp.example.com/mcp
    auth:
      type: oauth
      issuer: https://login.example.com
      client_id: example-native-client
      flow: auto              # auto | browser (never the device flow)
  wiki:
    description: Team wiki
    url: https://wiki-mcp.example.com/mcp
    proxy: lab                # shorthand for a route on this connector's host
    auth:
      type: basic
      username: reader
      secret: wiki-password   # name of an entry in the credential store
  files:
    description: Local file tools
    command: [files-mcp-server, --stdio]
    run_on: caller            # hub (default) | caller: the machine that makes the call
  reqtool:
    description: Requirements tool, with a browser-only sign-in
    url: https://reqtool-mcp.example.com/mcp
    auth:
      type: browser-session
      sign_in_url: https://reqtool.example.com/login
      cookies: [SESSIONID]    # the only cookies kept

policy:
  approval: host              # who asks for an "ask": host (the agent host) | router
  default:
    read_only: allow
    other: ask
  rules:
    - match: "tracker.delete_*"
      action: deny

satellites:                        # the machines that use this hub
  laptop:                          # it joined by itself, and opens the link
    admin: true                    # may change this configuration
  buildbox:
    ssh: buildbox.example.com      # the hub opens the link
    connectors: [tracker, files]   # default: every connector
    approval: host                 # host | router; default: the value of policy.approval
    # read_only: true              # optional: only read-only tools
    policy:                        # optional: rules for this satellite, on top of the general ones
      - match: "*.delete_*"
        action: deny
    # max_idle: 30d                # optional: unpaired after this time without contact

packs:
  - git: https://git.example.com/platform/mcp-router-pack.git
    ref: v1
```

With `type: browser-session`, `auth login` opens a window of an installed browser, in the router's
own profile, on `sign_in_url`. It waits for the named cookies, stores them as one secret and closes
the window. The cookies are sent only to the connector's own hosts (`AUT-16`, `AUT-18`, `AUT-19`).

On a satellite, the file holds the link and nothing else (`REM-18`):

```yaml
version: 1
hub:
  name: devbox                # how this machine calls its hub
  ssh: devbox.example.com     # absent when the hub opens the link
  as: laptop                  # the name of this machine on the hub
  local: [files]              # servers that this machine agreed to start for the hub
```

A pack is a git repository with a configuration fragment of the same structure and, optionally, a
`skills` folder. Fragments are merged under the user's file; a pack may lock its policy (`SEC-04`).

| What | Windows | macOS | Linux |
| --- | --- | --- | --- |
| Configuration | `%APPDATA%\mcp-router` | `~/Library/Application Support/mcp-router` | `~/.config/mcp-router` |
| Cache: catalogs, skill clones | `%LOCALAPPDATA%\mcp-router\cache` | `~/Library/Caches/mcp-router` | `~/.cache/mcp-router` |
| State: audit log | `%LOCALAPPDATA%\mcp-router\state` | `~/Library/Application Support/mcp-router/state` | `~/.local/state/mcp-router` |
| Secrets | Credential Manager | Keychain | Secret Service; otherwise the encrypted file, enabled by option |

The cache, the state and the secrets exist on the hub. A satellite uses its configuration folder,
for the link, and keeps its pairing secret in the credential store or, without one, in a file
readable by the user only (`REM-05`).

## Errors

Every failure returns a structured object with a code, a stage, a message for a person and the
next step.

| Code | Stage | Typical cause | Next step in the result | Exit code |
| --- | --- | --- | --- | --- |
| `invalid_arguments` | Validation | A field is missing or of the wrong type | The field and what was expected | 2 |
| `unknown_tool` | Catalog | Wrong name, or a disabled connector | Closest names | 2 |
| `not_read_only` | Validation | A tool that may change something was sent to `execute` | Use `execute_write` | 2 |
| `approval_required` | Policy | The router must approve and nobody can be asked | Where to approve | 2 |
| `denied` | Policy | A deny rule matched; the connector is not allowed to this satellite; or the satellite may not change the hub | The rule's origin | 40 |
| `auth_required` | Sign-in | No session, or it expired | The address to open; the code, for the device flow | 10 |
| `network_error` | Network | Proxy, TLS or reachability | The failing stage; run `doctor` | 20 |
| `upstream_error` | Upstream | The tool reported an error | The tool's message | 30 |
| `hub_unreachable` | Link | A satellite cannot reach its hub | How to reconnect | 20 |

The object has the same shape everywhere. `next` always holds a `hint` in plain words, and the
fields that the code needs, such as `url`, `user_code` or `failed_at`. For `auth_required`,
`next.url` is the address to open: a short local address on the calling machine for the browser
flow, or the identity provider's page for the device flow, with `next.user_code`. When the calling
machine has no browser and another connected machine has one, `next.machines` names those machines
instead: their tray icons show the request, and `auth login` typed there completes it. The
[user journeys](README.md) show more examples:

```json
{
  "error": {
    "code": "invalid_arguments",
    "stage": "validation",
    "message": "tracker.search_issues: the field \"project\" is required.",
    "next": { "hint": "Read the schema with describe, then repeat the call." }
  }
}
```

A sign-in needed during a call does not block: the call returns `auth_required` at once, and the
tray icon shows the same request (`AUT-12`, `UI-07`).

## Hub and satellites

Every machine has the program (`uv tool install mcp-router`). A machine that joins no hub is its
own hub, and nothing in this section applies to it.

::::{tab-set}
:::{tab-item} The satellite opens the link
On the satellite:

```console
$ mcp-router hub join --ssh devbox.example.com --name laptop --admin
```

The satellite runs the hub's program through the system's `ssh`, with no port to open. The hub
registers the satellite, with a pairing secret and the default policy. The satellite's daemon then
keeps an SSH forward open between a socket of its own and a socket of the hub, both private to the
user. `--admin` marks the machine as an administration machine (`REM-25`). It is accepted here
because whoever can open a session on the hub as the user already controls it.
:::
:::{tab-item} The hub opens the link
On the hub, or on an administration machine:

```console
$ mcp-router satellite add buildbox --ssh buildbox.example.com --connectors tracker,files
```

The hub runs the satellite's program through `ssh`, writes the link there and keeps the forward
open from its side. Nothing is typed on the satellite.
:::
:::{tab-item} A Linux environment on Windows
On the Windows side:

```console
$ mcp-router satellite add ubuntu --wsl Ubuntu
```

No SSH: a loopback connection protected by the pairing secret. `ubuntu` is a satellite of the
hub, with its own name and policy. When the Windows machine is itself a satellite, it must be an
administration machine to add one, and its daemon only carries the link of `ubuntu` to the hub
(`REM-10`).
:::
::::

Then, on any satellite:

1. The agent uses the same commands and the same MCP endpoint as on the hub. `mcp-router status`
   shows the hub, the state of the link and the connectors this satellite may use.
2. Every command is answered by the hub, except `hub`, `daemon`, `serve` and `ui`, which concern
   the machine itself. The commands that change the hub are refused with `denied` unless the
   satellite is an administration machine: `connector`, `config set`, `skills sources`,
   `satellite` and `auth logout`.
3. `mcp-router auth login`, typed on a machine that has a browser, opens the sign-in there,
   whether that machine is the hub or a satellite. The hub prepared the request and receives the
   code; the tokens stay on the hub (`REM-19`).
4. When the link is closed, every call fails with `hub_unreachable`. The side that opened the link
   reopens it by itself (`REM-26`); `hub connect` and `satellite connect <name>` do it by hand.
5. `mcp-router doctor` first checks the link, then runs its stages on the hub.
6. A result that must be saved to a file comes back through the link and is written by the
   satellite's daemon, on the machine where the agent runs (`REM-07`).
7. A satellite and a hub of incompatible versions say so at the first call, with what to upgrade
   (`PKG-10`).

`mcp-router hub ssh-config` and `mcp-router satellite ssh-config <name>` print what to add to the
user's SSH configuration: the forward, so that any SSH session to that machine carries the link,
and the options for a key that can open the link and nothing else (`REM-27`). Pairing itself needs
an ordinary session. Where socket forwarding is not available, a loopback port with the pairing
secret is used instead (`REM-05`).

On the hub, `mcp-router satellite remove buildbox` revokes the pairing secret. On the satellite,
`mcp-router hub leave` does the same from the other side. No sign-in is affected.

`hub join` is refused on a machine that still has connectors of its own, since there is no merge.
With `--replace`, it first signs out of them and sets the local file aside.

A connector with `run_on: caller` is started by the daemon of the machine that makes the call, on
first use, and must be installed there. The hub keeps one catalog per machine for it. Its
definition may not name a secret. On a satellite, the user first agrees to the command with
`mcp-router hub allow files`, which shows it; a changed command needs a new agreement (`REM-23`).

## Milestones

::::{grid} 1 2 3 3
:::{grid-item-card} M1: Core
Daemon, command line and MCP endpoint. HTTP and stdio connectors. Catalog, search, describe,
execute. YAML configuration. System trust store. Proxy from configuration or environment. Basic and
static authentication.
:::
:::{grid-item-card} M2: Sign-in and policy
OAuth in the browser and by device flow. Browser session capture. Credential store. Shared sign-in.
`auth_required` results. Policy, approvals and audit log.
:::
:::{grid-item-card} M3: Skills
Git sources, validation, updates. Skills over MCP extension, fallback tool and command. Packs.
:::
:::{grid-item-card} M4: Corporate desktops
System proxy and Kerberos on Windows and macOS. Routes per host. Forwarding proxy for child
processes. `doctor`. Tray icon and web page.
:::
:::{grid-item-card} M5: Several machines
Hub and satellites. Pairing and link over SSH, opened from either side; the link reopens by
itself, and a key can be limited to it. Sign-in through a satellite's browser. Policy per
satellite, list and removal of satellites, optional limit on unused pairings. Local servers on the
calling machine. Linux environment on Windows.
:::
::::

The order puts first what proves the main idea (constant context cost), and last what depends on
everything else. M4 can be brought forward if the first users are behind a corporate proxy.

## Test doubles

| Double | What it proves |
| --- | --- |
| Identity provider with browser and device flows, rotation and revocation | `AUT-01` to `AUT-03`, `AUT-09` to `AUT-14`, `REM-19` |
| Proxy that requires authentication | `NET-04`, `NET-06`, `NET-08`, `NET-12` |
| Private certificate authority | `NET-01` to `NET-03` |
| MCP servers over HTTP and stdio, with read-only and write tools | `AGT-*`, `CON-*`, `SEC-01` to `SEC-03` |
| Git server with a skills repository | `SKL-*` |
| SSH server in a container | `REM-*`, except `REM-10`, which is tested on a Windows machine |
| Web application with a sign-in page and a session cookie | `AUT-16`, `AUT-18`, `AUT-19` |

## Not specified yet

- The wire format of the local API between the clients and the daemon.
- The protocol carried by the link between a satellite and its hub.
- How a hub is moved to another machine without signing in again.
- How Kerberos to the proxy is tested without a real Kerberos realm.
- The exact merge rules between the user's file and several packs.
- How an installed browser is found and driven on each platform for session capture.
