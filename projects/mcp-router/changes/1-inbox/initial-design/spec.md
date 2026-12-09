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
| Daemon | Every machine: the desktop and each remote host | Holds connections, tokens, catalog and skills; applies policy; talks to the outside |
| Command line | Everywhere | Thin client of the daemon; starts it on demand |
| MCP endpoint | Everywhere | What an agent host connects to: stdio bridge or loopback HTTP |
| Tray icon | Windows, macOS | State, prompts, opens the web page |
| Web page | Served by the daemon | Configuration and activity |
| Relay | Either side, as an option | Forwards the calls of chosen connectors to the daemon of another machine of the same user |

All of these are the same program in different modes.

## Command line

```text
mcp-router status                          Daemon, connectors and remote hosts at a glance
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
mcp-router remote list | sync [name]
mcp-router remote add | remove | status | connect | disconnect | ssh-config <name>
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
| 20 | Network error, or the other machine of a relayed connector is not connected | Run `doctor`, or reconnect; do not sign in again |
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
(local file tools), reqtool (requirements tool), labtool (lab booking).
To use one: call search with a few words, then describe for the tool you chose, then execute for
a read or execute_write for a change. Tool names look like "tracker.create_issue".
Skills explain how to carry out common tasks; search lists them too.
```

The endpoint declares the Skills over MCP extension and serves each skill's files as resources,
with their sizes and digests (`SKL-04`). A skill names the connectors it needs in its front matter,
under `metadata.connectors` (`SKL-08`).

## Configuration

One YAML file per user (`PKG-07`). Secrets are references to the credential store (`AUT-06`).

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
      issuer: https://login.example.com/oauth2/default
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
    env:
      API_TOKEN: {secret: files-token}
  reqtool:
    description: Requirements tool, with a browser-only sign-in
    url: https://reqtool-mcp.example.com/mcp
    auth:
      type: browser-session
      sign_in_url: https://reqtool.example.com/login
      cookies: [SESSIONID]    # the only cookies kept
  labtool:
    description: Lab booking, out of reach of this desktop
    url: https://labtool-mcp.lab.example.com/mcp
    through: buildbox         # reached through an enrolled host

policy:
  approval: host              # who asks for an "ask": host (the agent host) | router
  default:
    read_only: allow
    other: ask
  rules:
    - match: "tracker.delete_*"
      action: deny

remotes:
  buildbox:
    ssh: buildbox.example.com
    connectors: [tracker, files, labtool]   # enrolled: the host calls them by itself
    relay: [wiki]                  # optional: forwarded to this desktop while it is connected
    writes: host                   # host | ask-on-desktop | deny
    policy:                        # optional: rules for this host, on top of the general ones
      - match: "*.delete_*"
        action: deny
    # max_offline: 30d             # optional: the host deletes its secrets after this time

packs:
  - git: https://git.example.com/platform/mcp-router-pack.git
    ref: v1
```

With `type: browser-session`, `auth login` opens a window of an installed browser, in the router's
own profile, on `sign_in_url`. It waits for the named cookies, stores them as one secret and closes
the window. The cookies are sent only to the connector's own hosts (`AUT-16`, `AUT-18`, `AUT-19`).

With `through`, the desktop forwards the connector's calls to the daemon of that enrolled host,
over SSH (`REM-13`).

A pack is a git repository with a configuration fragment of the same structure and, optionally, a
`skills` folder. Fragments are merged under the user's file; a pack may lock its policy (`SEC-04`).

| What | Windows | macOS | Linux |
| --- | --- | --- | --- |
| Configuration | `%APPDATA%\mcp-router` | `~/Library/Application Support/mcp-router` | `~/.config/mcp-router` |
| Cache: catalogs, skill clones | `%LOCALAPPDATA%\mcp-router\cache` | `~/Library/Caches/mcp-router` | `~/.cache/mcp-router` |
| State: audit log | `%LOCALAPPDATA%\mcp-router\state` | `~/Library/Application Support/mcp-router/state` | `~/.local/state/mcp-router` |
| Secrets | Credential Manager | Keychain | Secret Service; otherwise the encrypted file, enabled by enrolment or by option |

## Errors

Every failure returns a structured object with a code, a stage, a message for a person and the
next step.

| Code | Stage | Typical cause | Next step in the result | Exit code |
| --- | --- | --- | --- | --- |
| `invalid_arguments` | Validation | A field is missing or of the wrong type | The field and what was expected | 2 |
| `unknown_tool` | Catalog | Wrong name, or a disabled connector | Closest names | 2 |
| `not_read_only` | Validation | A tool that may change something was sent to `execute` | Use `execute_write` | 2 |
| `approval_required` | Policy | The router must approve and nobody can be asked | Where to approve | 2 |
| `denied` | Policy | A deny rule matched | The rule's origin | 40 |
| `auth_required` | Sign-in | No session, or it expired | The address to open; the code, for the device flow | 10 |
| `network_error` | Network | Proxy, TLS or reachability | The failing stage; run `doctor` | 20 |
| `upstream_error` | Upstream | The tool reported an error | The tool's message | 30 |
| `relay_unreachable` | Relay | A relayed connector is called while the other machine is not connected | How to reconnect | 20 |

The object has the same shape everywhere. `next` always holds a `hint` in plain words, and the
fields that the code needs, such as `url`, `user_code` or `failed_at`. The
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

## Remote hosts

1. On the remote host: install the program (`uv tool install mcp-router`).
2. On the desktop: `mcp-router remote add buildbox --ssh buildbox.example.com --connectors
   tracker,files`. The desktop runs the host's program through the system's `ssh`, with no port to
   open, and then:
   - creates a pairing secret for this host and a policy with the defaults;
   - sends the host its configuration: connectors, policy and skill sources;
   - completes, in the desktop's browser, the sign-in that the host prepared for each identity
     provider (`REM-16`);
   - copies the passwords, static tokens and captured sessions of the chosen connectors
     (`REM-17`).
3. On the remote host: the daemon starts on demand, as on the desktop. `mcp-router status` shows
   "enrolled by" with the desktop's name and the time of the last sync.
4. The desktop can now disconnect. The agent on the remote host uses the same commands and the same
   MCP endpoint.
5. Later, on the desktop: `mcp-router remote sync [buildbox]` sends configuration changes, completes
   the sign-ins the host is waiting for and collects its audit log. `mcp-router remote remove
   buildbox` revokes the host's grants and makes it delete its secrets.

The host keeps its own `network` section, which a sync never overwrites (`REM-18`).

A Linux environment hosted on the Windows desktop is paired with `mcp-router remote add <name>
--wsl <distribution>`: no SSH, a loopback connection protected by the pairing secret, and its
connectors relayed by default (`REM-10`).

For the connectors listed under `relay`, `mcp-router remote connect buildbox` opens an SSH forward
to a Unix socket in the user's own directory on the remote host. As an alternative, `mcp-router
remote ssh-config buildbox` prints the forward to add to the user's SSH configuration, so that any
SSH session to that host carries it. Where socket forwarding is not available, a loopback port with
the pairing secret is used instead (`REM-05`).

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
:::{grid-item-card} M5: Remote hosts
Enrolment and sync over SSH. A grant per host. Policy per host. Relay as an option, in both
directions. Linux environment on Windows.
:::
::::

The order puts first what proves the main idea (constant context cost), and last what depends on
everything else. M4 can be brought forward if the first users are behind a corporate proxy.

## Test doubles

| Double | What it proves |
| --- | --- |
| Identity provider with browser and device flows, rotation and revocation | `AUT-01` to `AUT-03`, `AUT-09` to `AUT-14`, `REM-16` |
| Proxy that requires authentication | `NET-04`, `NET-06`, `NET-08`, `NET-12` |
| Private certificate authority | `NET-01` to `NET-03` |
| MCP servers over HTTP and stdio, with read-only and write tools | `AGT-*`, `CON-*`, `SEC-01` to `SEC-03` |
| Git server with a skills repository | `SKL-*` |
| SSH server in a container | `REM-*` |
| Web application with a sign-in page and a session cookie | `AUT-16`, `AUT-18`, `AUT-19` |

## Not specified yet

- The wire format of the local API between the clients and the daemon.
- The protocol between the desktop and a remote host during enrolment and sync.
- How Kerberos to the proxy is tested without a real Kerberos realm.
- The exact merge rules between the user's file and several packs.
- How an installed browser is found and driven on each platform for session capture.
