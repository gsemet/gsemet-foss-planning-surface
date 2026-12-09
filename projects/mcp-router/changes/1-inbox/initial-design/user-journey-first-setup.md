---
title: "MCP Router journey: first setup with two services"
description: Step by step, from installation to an agent connected to two services with one sign-in.
status: draft
date: 2026-12-09
---

# Journey: first setup with two services

Ada is a developer. She wants her coding agent to work with her team's issue tracker and with its
requirements tool. Both are behind her organisation's single sign-on, and each has an MCP server.
She has never used the router.

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example.
:::

```mermaid
flowchart LR
    A["1. Install"] --> B["2. Add two connectors"]
    B --> C["3. Sign in once"]
    C --> D["4. Add the team's skills"]
    D --> E["5. Plug the agent in"]
```

## 1. Install

```svg
<svg viewBox="0 0 760 162" width="760" role="img" aria-label="Terminal: installing the router with uv, then a first status with no connector and no skill source.">
  <rect x="1" y="1" width="758" height="160" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">uv tool install mcp-router</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">Installed 1 executable: mcp-router</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router status</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">daemon</tspan></text>
  <text x="109.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">running</tspan><tspan fill="var(--muted)">, started on demand</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">connectors</tspan></text>
  <text x="109.6" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">none</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">skills</tspan></text>
  <text x="109.6" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">no source</tspan></text>
</svg>
```

One package, with nothing to download at first run. The daemon starts by itself when a command
needs it.

## 2. Add the two connectors

```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: adding the tracker connector. The network test passes, the server asks for a sign-in, and the connector is added in the needs sign-in state.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router connector add tracker --url https://tracker-mcp.example.com/mcp</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">network</tspan></text>
  <text x="88" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="145.6" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">system proxy, system certificates</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">server</tspan></text>
  <text x="88" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="145.6" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">asks for a sign-in at login.example.com</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="88" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">added</tspan></text>
  <text x="145.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">state: </tspan><tspan fill="var(--orange)">needs sign-in</tspan></text>
</svg>
```

The second connector is added the same way:

```console
$ mcp-router connector add reqtool --url https://reqtool-mcp.example.com/mcp
```

The router tested each address through the system's proxy and certificates, and learned from the
server where to sign in. This is what the two commands wrote in the configuration file. It holds
no secret:

```yaml
connectors:
  tracker:
    description: Issue tracker
    url: https://tracker-mcp.example.com/mcp
    auth:
      type: oauth
      issuer: https://login.example.com/oauth2/default
      client_id: example-native-client
  reqtool:
    description: Requirements
    url: https://reqtool-mcp.example.com/mcp
    auth:
      type: oauth
      issuer: https://login.example.com/oauth2/default
      client_id: example-native-client
```

:::{tip} In an organisation
These definitions usually come from a pack: a git repository that the organisation publishes with
its connectors, its policy and its skills. Steps 2 and 4 then become one line of configuration.
:::

## 3. Sign in once

```plantuml
@startuml
actor Ada
participant Router
participant "System browser" as Browser
participant "Identity provider" as IdP
participant "Credential store" as Store
Ada -> Router: auth login tracker
Router -> Browser: open the sign-in page
Browser -> IdP: the organisation's sign-in, as usual
IdP --> Browser: authorization code
Browser --> Router: code, on the loopback redirect
Router -> IdP: exchange the code (PKCE)
IdP --> Router: tokens
Router -> Store: refresh token
Router -> IdP: access token for reqtool, same sign-in
Router --> Ada: tracker and reqtool are ready
@enduml
```

```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: one auth login command opens the browser, then both tracker and reqtool are signed in.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router auth login tracker</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">Opening your browser at login.example.com ...</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="88" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">signed in</tspan><tspan fill="var(--muted)"> as ada@example.com</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">signed in</tspan><tspan fill="var(--muted)"> with the same session</tspan></text>
</svg>
```

Ada typed no password into the router: the sign-in happened in her own browser, with the checks
her organisation requires. Both connectors use the same identity provider, so one sign-in serves
both, and each still gets a token of its own.

## 4. Add the team's skills

```console
$ mcp-router skills sources add team \
    --git https://git.example.com/team/agent-skills.git --path skills
```

```svg
<svg viewBox="0 0 760 144" width="760" role="img" aria-label="Terminal: the list of skills with their source, their commit and the connectors each one needs.">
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
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">issue-triage</tspan></text>
  <text x="210.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3f9c2ab</tspan></text>
  <text x="347.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">tracker</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">requirement-traceability</tspan></text>
  <text x="210.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3f9c2ab</tspan></text>
  <text x="347.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">tracker, reqtool</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">release-notes</tspan></text>
  <text x="210.4" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">team</tspan></text>
  <text x="275.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3f9c2ab</tspan></text>
  <text x="347.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
</svg>
```

The router cloned the repository with the system's `git`, so Ada's usual git credentials applied.
Nothing was copied into any agent's folders: the skills are served on request.

## 5. Plug the agent in

::::{tab-set}
:::{tab-item} An agent host that speaks MCP
One entry in the agent host's MCP configuration, the same on every machine:

```json
{
  "mcpServers": {
    "router": {
      "command": "mcp-router",
      "args": ["serve", "--stdio"]
    }
  }
}
```

The agent now sees four tools and the team's skills, whatever the number of connectors. A host
that cannot load skills through the protocol sees a fifth tool, `skill`, which returns them.
:::
:::{tab-item} An agent that runs commands
Nothing to configure. The agent runs `mcp-router search`, `describe`, `execute` and
`execute-write` like any other command. One line in its instructions is enough: "to reach the
issue tracker or the requirements tool, start with `mcp-router search`".
:::
::::

## Variant: a web application with a browser-only sign-in

Some web applications give no token: the only way in is a sign-in page, and the session that
follows. The router can reuse such a session. This method is off by default: Ada enables it for
one connector, and her organisation's policy can forbid it.

```yaml
connectors:
  reqtool:
    url: https://reqtool-mcp.example.com/mcp
    auth:
      type: browser-session
      sign_in_url: https://reqtool.example.com/login
      cookies: [SESSIONID]
```

`mcp-router auth login reqtool` then opens a window of a browser already installed on the
machine, in a profile that belongs to the router, on that page. Ada signs in as usual. The router
keeps the named cookie in the credential store, like any other secret, and sends it to this
application only. The agent sees no difference.

## Result

```svg
<svg viewBox="0 0 760 162" width="760" role="img" aria-label="Terminal: final status. The daemon runs, both connectors are ready for the same account, three skills are served and one agent is connected.">
  <rect x="1" y="1" width="758" height="160" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router status</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">daemon</tspan></text>
  <text x="109.6" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">running</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">connectors</tspan></text>
  <text x="109.6" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="181.6" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="239.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="368.8" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:40</tspan></text>
  <text x="109.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="181.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="239.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="368.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:40</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">skills</tspan></text>
  <text x="109.6" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="203.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 skills at 3f9c2ab, checked 2 min ago</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">agents</tspan></text>
  <text x="109.6" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">1 MCP session</tspan></text>
</svg>
```

:::{card} What Ada did not have to do
:footer: The next journey shows the agent at work: user-journey-agent-task.md
Set a proxy variable. Point to a certificate bundle. Sign in a second time for the second service.
Install a skill. Repeat any of this for another agent on the same machine.
:::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. Install | `PKG-01`, `PKG-11`, `UI-01` |
| 2. Add two connectors | `CON-01`, `CON-04`, `AUT-13`, `NET-01`, `NET-05`, `UI-05` |
| 3. Sign in once | `AUT-01`, `AUT-06`, `AUT-11`, `AUT-15` |
| 4. Add the team's skills | `SKL-01`, `SKL-02`, `SKL-06`, `SKL-08` |
| 5. Plug the agent in | `AGT-01`, `AGT-02`, `AGT-12` |
| Variant: browser-only sign-in | `AUT-16`, `AUT-18`, `AUT-19` |
