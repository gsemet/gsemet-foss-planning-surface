---
title: "MCP Router journey: a remote host that works while the laptop is closed"
description: Enrolling a remote host from the desktop, then letting an agent work there unattended.
status: draft
date: 2026-12-09
---

# Journey: a remote host that works while the laptop is closed

[TOC]

Ada starts a long task on `buildbox`, a Linux host she reaches over SSH. An agent there needs the
issue tracker and the requirements tool for hours. Ada closes her laptop in the evening and expects
the work to continue.

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example.
:::

```svg
<svg viewBox="0 0 760 214" width="760" role="img" aria-label="Timeline with two lanes. The desktop is connected, then closed, then connected again. The remote host works the whole time. Five moments are marked: enrol, laptop closed, sign-in expires, sign-in from a phone, sync.">
  <text x="150" y="24" text-anchor="middle" fill="var(--text)" font-size="12">1 Enrol</text>
  <text x="290" y="24" text-anchor="middle" fill="var(--text)" font-size="12">2 Laptop closed</text>
  <text x="420" y="24" text-anchor="middle" fill="var(--text)" font-size="12">3 Sign-in expires</text>
  <text x="540" y="24" text-anchor="middle" fill="var(--text)" font-size="12">4 Phone</text>
  <text x="650" y="24" text-anchor="middle" fill="var(--text)" font-size="12">5 Sync</text>
  <line x1="150" y1="32" x2="150" y2="172" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="290" y1="32" x2="290" y2="172" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="420" y1="32" x2="420" y2="172" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="540" y1="32" x2="540" y2="172" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="650" y1="32" x2="650" y2="172" stroke="var(--border)" stroke-dasharray="3 3"/>

  <text x="12" y="75" fill="var(--text)" font-size="13">Desktop</text>
  <rect x="110" y="56" width="180" height="30" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="200" y="76" text-anchor="middle" fill="var(--accent)" font-size="12">connected</text>
  <rect x="290" y="56" width="360" height="30" rx="6" fill="var(--background)" stroke="var(--border)" stroke-dasharray="6 4"/>
  <text x="470" y="76" text-anchor="middle" fill="var(--muted)" font-size="12">closed</text>
  <rect x="650" y="56" width="100" height="30" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="700" y="76" text-anchor="middle" fill="var(--accent)" font-size="12">connected</text>

  <text x="12" y="145" fill="var(--text)" font-size="13">Remote host</text>
  <rect x="150" y="126" width="600" height="30" rx="6" fill="var(--surface)" stroke="var(--green)" stroke-width="2"/>
  <text x="285" y="146" text-anchor="middle" fill="var(--green)" font-size="12">the agent works</text>
  <rect x="420" y="126" width="120" height="30" fill="var(--surface)" stroke="var(--orange)" stroke-width="2"/>
  <text x="480" y="146" text-anchor="middle" fill="var(--orange)" font-size="12">waits for Ada</text>
  <text x="645" y="146" text-anchor="middle" fill="var(--green)" font-size="12">the agent works</text>

  <line x1="150" y1="86" x2="150" y2="118" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="150,126 146,118 154,118" fill="var(--accent)"/>
  <line x1="650" y1="86" x2="650" y2="118" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="650,126 646,118 654,118" fill="var(--accent)"/>
  <text x="380" y="198" text-anchor="middle" fill="var(--muted)" font-size="12">The desktop is needed at 1 and 5 only. Between them, the host calls the services by itself.</text>
</svg>
```

## 1. Enrol the host, from the desktop

The program is already installed on `buildbox` (`uv tool install mcp-router`). Everything else is
one command on the laptop:

```svg
<svg viewBox="0 0 760 198" width="760" role="img" aria-label="Terminal: remote add enrols buildbox over SSH. Pairing, configuration, sign-in through the laptop's browser and secret storage all succeed.">
  <rect x="1" y="1" width="758" height="196" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router remote add buildbox --ssh buildbox.example.com --connectors tracker,reqtool</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ssh</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">mcp-router found on buildbox</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">pairing</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secret created for this host</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">config</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">2 connectors, 1 skill source, default policy</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">sign-in</tspan></text>
  <text x="95.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">completed in your browser with your open session</tspan></text>
  <text x="131.2" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox now holds its own grant for login.example.com</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secrets</tspan></text>
  <text x="95.2" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">kept on buildbox in an encrypted file: no credential store there</tspan></text>
  <text x="16" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="95.2" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">enrolled</tspan></text>
</svg>
```

The sign-in line is the important one. The host prepared its own request, Ada's browser completed
it with the session she already had, and the host exchanged the code itself. Two messages crossed
the SSH channel, and neither is a token:

```json
{
  "type": "sign_in_request",
  "host": "buildbox",
  "provider": "https://login.example.com/oauth2/default",
  "serves": ["tracker", "reqtool"],
  "authorization_url": "https://login.example.com/oauth2/default/authorize?response_type=code&client_id=example-native-client&code_challenge=pZ3k...&code_challenge_method=S256&state=9f1c..."
}
```

```json
{
  "type": "sign_in_code",
  "state": "9f1c...",
  "code": "Kq7b..."
}
```

The code is useless without the verifier, which never left `buildbox`. The laptop's own tokens
were not copied, and the laptop does not hold the host's tokens. The full exchange is drawn in
[requirements-remote.md](requirements-remote.md).

## 2. On the host: the same commands, its own daemon

```svg
<svg viewBox="0 0 760 180" width="760" role="img" aria-label="Terminal on the remote host: status shows the daemon running, the desktop that enrolled it, two ready connectors with their own grant, and the skills.">
  <rect x="1" y="1" width="758" height="178" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@buildbox</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router status</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">daemon</tspan></text>
  <text x="116.8" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">running</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">enrolled by</tspan></text>
  <text x="116.8" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada-laptop, last sync 2 min ago</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">connectors</tspan></text>
  <text x="116.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="188.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="246.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="376" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">own grant</tspan></text>
  <text x="116.8" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="188.8" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="246.4" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="376" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">own grant</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">skills</tspan></text>
  <text x="116.8" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="210.4" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 skills at 3f9c2ab</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secrets</tspan></text>
  <text x="116.8" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">encrypted file</tspan></text>
</svg>
```

The agent on `buildbox` uses the router exactly as in
[the previous journey](user-journey-agent-task.md): the same four tools, the same skills, the same
commands. The host cloned the skills itself and uses its own network settings.

## 3. The laptop closes

Nothing changes on the host. A call made at night goes from `buildbox` straight to the service:

```json
{
  "origin": { "connector": "reqtool", "tool": "get_item" },
  "result": { "id": 1042, "name": "Export orders as CSV", "status": "Accepted" }
}
```

By default a write is approved on the host as on the desktop, by the agent host. Ada narrowed
what this host may do without her, with a rule of its own:

```yaml
remotes:
  buildbox:
    ssh: buildbox.example.com
    connectors: [tracker, reqtool]
    writes: host
    policy:
      - match: "*.delete_*"
        action: deny
```

## 4. The sign-in expires while Ada is away

The host cannot borrow the laptop's browser now. The call does not hang: it returns the next step,
which the agent passes on to Ada, for example in the chat she follows on her phone.

```json
{
  "error": {
    "code": "auth_required",
    "stage": "sign-in",
    "message": "The sign-in at login.example.com expired and the desktop is not connected. It serves tracker and reqtool.",
    "next": {
      "hint": "Open the address on any device and enter the code.",
      "flow": "device",
      "verification_uri": "https://login.example.com/activate",
      "user_code": "WDJB-MJHT",
      "expires_in": 600
    }
  }
}
```

Ada opens the address on her phone, enters the code and signs in. The host resumes. Connectors
that use another sign-in, or none, never stopped. If the organisation forbids the device flow, the
connectors wait for step 5 instead. So does a connector that uses a captured browser session: only
the desktop can renew it.

## 5. The laptop comes back

```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: remote sync. The configuration is sent, no sign-in is pending, and the calls made during the night are collected.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router remote sync</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">config</tspan></text>
  <text x="174.4" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">sent</tspan></text>
  <text x="260.8" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">1 change: policy</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">sign-in</tspan></text>
  <text x="174.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">nothing pending</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">activity</tspan></text>
  <text x="174.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">collected</tspan></text>
  <text x="260.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">41 calls since yesterday 18:02: 38 reads, 3 writes</tspan></text>
</svg>
```

The sync sent the configuration changes Ada made meanwhile, completed any sign-in that was
waiting, and brought back the record of what was done with her access during the night.

## Variants

::::{tab-set}
:::{tab-item} A connector that only the desktop can reach
Ada later adds a wiki that only her office network can reach, and marks it as relayed for this
host:

```yaml
remotes:
  buildbox:
    connectors: [tracker, reqtool]
    relay: [wiki]
```

The host holds nothing for the wiki and forwards its calls to the laptop. With the laptop closed,
the error says so, and the other connectors are not affected:

```json
{
  "error": {
    "code": "relay_unreachable",
    "stage": "relay",
    "message": "wiki is relayed through ada-laptop, which is not connected.",
    "next": { "hint": "On the desktop, run: mcp-router remote connect buildbox" }
  }
}
```
:::
:::{tab-item} Writes confirmed on the desktop
With `writes: ask-on-desktop`, a write from the host waits for Ada's click on the laptop's tray
icon. While the laptop is closed such a call is refused, never approved silently.
:::
:::{tab-item} Withdrawing the host
```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal: remote remove revokes the host's grant at the identity provider and makes the host delete its secrets.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router remote remove buildbox</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">grant</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">revoked</tspan><tspan fill="var(--muted)"> at login.example.com</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secrets</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">deleted</tspan><tspan fill="var(--muted)"> on buildbox</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">removed</tspan></text>
</svg>
```

The copied passwords and static tokens, if any, cannot be revoked for one host: they have to be
changed at the service.
:::
::::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. Enrol | `REM-15`, `REM-03`, `REM-16`, `REM-17`, `REM-04`, `AUT-07` |
| 2. On the host | `REM-09`, `REM-11`, `REM-14`, `REM-18` |
| 3. The laptop closes | `REM-09`, `REM-06` |
| 4. The sign-in expires | `REM-19`, `AUT-02`, `AUT-03`, `AUT-12` |
| 5. The laptop comes back | `REM-18`, `REM-20`, `REM-12` |
| Variants | `REM-02`, `REM-08`, `REM-06`, `REM-12` |
