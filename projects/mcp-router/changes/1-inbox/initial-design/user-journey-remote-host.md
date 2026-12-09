---
title: "MCP Router journey: several machines and one hub"
description: A hub on a machine that stays on, a laptop and a build host as its satellites.
status: draft
date: 2026-12-09
---

# Journey: several machines and one hub

[TOC]

Ada works on a laptop and starts long tasks on `buildbox`, a Linux host she reaches over SSH. An
agent there needs the issue tracker and the requirements tool for hours. Ada closes her laptop in
the evening and expects the work to continue. She does not want to sign in on each machine, nor to
leave credentials on each of them.

She puts her hub on `devbox`, a Linux host of hers that stays on. The laptop and `buildbox` are
its satellites.

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example.
:::

```svg
<svg viewBox="0 0 760 238" width="760" role="img" aria-label="Timeline with three lanes. The laptop is connected, then closed, then connected again. The hub devbox is on the whole time and holds the sign-in. The build host works the whole time, except while the sign-in has expired. Six moments are marked: hub and sign-in, build host, laptop closed, sign-in expires, sign-in from a phone, laptop back.">
  <text x="150" y="24" text-anchor="middle" fill="var(--text)" font-size="12">1 Hub, sign-in</text>
  <text x="245" y="24" text-anchor="middle" fill="var(--text)" font-size="12">2 Build host</text>
  <text x="335" y="24" text-anchor="middle" fill="var(--text)" font-size="12">3 Laptop closed</text>
  <text x="440" y="24" text-anchor="middle" fill="var(--text)" font-size="12">4 Sign-in expires</text>
  <text x="540" y="24" text-anchor="middle" fill="var(--text)" font-size="12">5 Phone</text>
  <text x="660" y="24" text-anchor="middle" fill="var(--text)" font-size="12">6 Laptop back</text>
  <line x1="150" y1="32" x2="150" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="245" y1="32" x2="245" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="335" y1="32" x2="335" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="440" y1="32" x2="440" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="540" y1="32" x2="540" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>
  <line x1="660" y1="32" x2="660" y2="196" stroke="var(--border)" stroke-dasharray="3 3"/>

  <text x="12" y="75" fill="var(--text)" font-size="13">Laptop</text>
  <rect x="110" y="56" width="225" height="30" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="222" y="76" text-anchor="middle" fill="var(--text)" font-size="12">connected</text>
  <rect x="335" y="56" width="325" height="30" rx="6" fill="var(--background)" stroke="var(--border)" stroke-dasharray="6 4"/>
  <text x="497" y="76" text-anchor="middle" fill="var(--muted)" font-size="12">closed</text>
  <rect x="660" y="56" width="90" height="30" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="705" y="76" text-anchor="middle" fill="var(--text)" font-size="12">connected</text>

  <text x="12" y="125" fill="var(--accent)" font-size="13">Hub: devbox</text>
  <rect x="110" y="106" width="640" height="30" rx="6" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="290" y="126" text-anchor="middle" fill="var(--accent)" font-size="12">signed in, makes every call</text>
  <rect x="440" y="106" width="100" height="30" fill="var(--surface)" stroke="var(--orange)" stroke-width="2"/>
  <text x="490" y="126" text-anchor="middle" fill="var(--orange)" font-size="12">expired</text>
  <text x="645" y="126" text-anchor="middle" fill="var(--accent)" font-size="12">signed in</text>

  <text x="12" y="175" fill="var(--text)" font-size="13">Build host</text>
  <rect x="245" y="156" width="505" height="30" rx="6" fill="var(--surface)" stroke="var(--green)" stroke-width="2"/>
  <text x="342" y="176" text-anchor="middle" fill="var(--green)" font-size="12">the agent works</text>
  <rect x="440" y="156" width="100" height="30" fill="var(--surface)" stroke="var(--orange)" stroke-width="2"/>
  <text x="490" y="176" text-anchor="middle" fill="var(--orange)" font-size="12">waits for Ada</text>
  <text x="645" y="176" text-anchor="middle" fill="var(--green)" font-size="12">the agent works</text>

  <line x1="150" y1="86" x2="150" y2="98" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="150,106 146,98 154,98" fill="var(--accent)"/>
  <text x="380" y="222" text-anchor="middle" fill="var(--muted)" font-size="12">The laptop lends its browser at 1. After that, the build host depends on the hub only.</text>
</svg>
```

## 1. The laptop joins the hub, and signs it in

The program is installed on the three machines (`uv tool install mcp-router`). `devbox` has no
screen, so Ada manages it from her laptop:

```svg
<svg viewBox="0 0 760 144" width="760" role="img" aria-label="Terminal on the laptop: hub join pairs the laptop with devbox over SSH as an administration machine, and the link is open.">
  <rect x="1" y="1" width="758" height="142" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router hub join --ssh devbox.example.com --name laptop --admin</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ssh</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">mcp-router found on devbox</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">pairing</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">devbox knows this machine as laptop, administration allowed</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">link</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">open; it reopens by itself when it drops</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">laptop</tspan></text>
  <text x="95.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">satellite of devbox</tspan></text>
</svg>
```

From now on, the commands Ada types on the laptop are answered by `devbox`. That host has no
credential store, so she first turns on the encrypted file there. She then adds the two services
and signs in once:

```svg
<svg viewBox="0 0 760 252" width="760" role="img" aria-label="Terminal on the laptop: the encrypted file is turned on for devbox, two connectors are added there, then one auth login opens the laptop's browser and both connectors are signed in, with the tokens kept on devbox.">
  <rect x="1" y="1" width="758" height="250" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router config set secrets.store file</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">secrets</tspan></text>
  <text x="88" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">encrypted file</tspan><tspan fill="var(--muted)"> on devbox, which has no credential store</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router connector add tracker --url https://tracker-mcp.example.com/mcp</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="88" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">added</tspan><tspan fill="var(--muted)"> on devbox</tspan></text>
  <text x="217.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">state: </tspan><tspan fill="var(--orange)">needs sign-in</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router connector add reqtool --url https://reqtool-mcp.example.com/mcp</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">added</tspan><tspan fill="var(--muted)"> on devbox</tspan></text>
  <text x="217.6" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">state: </tspan><tspan fill="var(--orange)">needs sign-in</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router auth login tracker</tspan></text>
  <text x="16" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">devbox has no browser: opening yours at login.example.com ...</tspan></text>
  <text x="16" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="88" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">signed in</tspan><tspan fill="var(--muted)"> as ada@example.com</tspan></text>
  <text x="16" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">signed in</tspan><tspan fill="var(--muted)"> with the same session</tspan></text>
  <text x="88" y="232" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">the tokens are on devbox; nothing is stored on this machine</tspan></text>
</svg>
```

The sign-in line is the important one. The hub prepared the request, Ada's browser completed it
with the session she already had, and the hub exchanged the code itself. Two messages crossed the
link, and neither is a token:

```json
{
  "type": "sign_in_request",
  "provider": "https://login.example.com",
  "serves": ["tracker", "reqtool"],
  "authorization_url": "https://login.example.com/authorize?response_type=code&client_id=example-native-client&code_challenge=pZ3k...&code_challenge_method=S256&state=9f1c..."
}
```

```json
{
  "type": "sign_in_code",
  "state": "9f1c...",
  "code": "Kq7b..."
}
```

The code is useless without the verifier, which never left `devbox`. The laptop stores no token.
The full exchange is drawn in [requirements-remote.md](requirements-remote.md). Ada adds the
team's skill source with the same command as in the first journey; `devbox` clones it with its own
`git`.

:::{tip} Coming from the first journey
A laptop set up as in [the first journey](user-journey-first-setup.md) is its own hub. To move the
hub to `devbox`, Ada copies the configuration file there and joins with `--replace`. Version 1
does not move the sign-ins: she signs in again, once.
:::

## 2. The build host becomes a satellite

Still from the laptop, which is an administration machine:

```svg
<svg viewBox="0 0 760 162" width="760" role="img" aria-label="Terminal on the laptop: satellite add makes buildbox a satellite of devbox. The hub reaches it over SSH, pairs with it and opens the link. There is nothing to sign in.">
  <rect x="1" y="1" width="758" height="160" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router satellite add buildbox --ssh buildbox.example.com --connectors tracker,reqtool</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ssh</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">devbox reaches buildbox, mcp-router found there</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">pairing</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secret created for buildbox</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">link</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">opened by devbox</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">policy</tspan></text>
  <text x="95.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="131.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">2 connectors, writes approved by the agent host</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="95.2" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">satellite of devbox</tspan><tspan fill="var(--muted)">, nothing to sign in</tspan></text>
</svg>
```

There is no sign-in step, because there is nothing to sign in on a satellite. On `buildbox`:

```svg
<svg viewBox="0 0 760 180" width="760" role="img" aria-label="Terminal on the build host: status shows a satellite daemon, the link to the hub devbox, two ready connectors, the skills served by the hub, and no credential on this machine.">
  <rect x="1" y="1" width="758" height="178" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@buildbox</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router status</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">daemon</tspan></text>
  <text x="116.8" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">running</tspan><tspan fill="var(--muted)">, satellite</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">hub</tspan></text>
  <text x="116.8" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">devbox</tspan></text>
  <text x="188.8" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">link open</tspan><tspan fill="var(--muted)">, opened by the hub</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">connectors</tspan></text>
  <text x="116.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="188.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="246.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="376" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:40</tspan></text>
  <text x="116.8" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="188.8" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="246.4" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="376" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:40</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">skills</tspan></text>
  <text x="116.8" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">team</tspan></text>
  <text x="188.8" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 skills at 3f9c2ab, served by the hub</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">credentials</tspan></text>
  <text x="116.8" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">none on this machine</tspan></text>
</svg>
```

The agent on `buildbox` uses the router exactly as in
[the previous journey](user-journey-agent-task.md): the same four tools, the same skills, the same
commands. Each request goes to `devbox` through the link, and the answer comes back.

## 3. The laptop closes

Nothing changes for `buildbox`: its link goes to `devbox`, not to the laptop. A call made at
night is forwarded to the hub, which calls the service with its own token:

```json
{
  "origin": { "connector": "reqtool", "tool": "get_item" },
  "result": { "id": 1042, "name": "Export orders as CSV", "status": "Accepted" }
}
```

By default a write is approved on a satellite as on the hub, by the agent host. Ada narrowed what
this machine may do without her, with a rule of its own in the hub's configuration:

```yaml
satellites:
  laptop:
    admin: true
  buildbox:
    ssh: buildbox.example.com
    connectors: [tracker, reqtool]
    approval: host
    policy:
      - match: "*.delete_*"
        action: deny
```

## 4. The sign-in expires while Ada is away

The hub has no browser, and no machine with a browser is connected. The call does not hang: it
returns the next step, which the agent passes on to Ada, for example in the chat she follows on
her phone.

```json
{
  "error": {
    "code": "auth_required",
    "stage": "sign-in",
    "message": "The sign-in at login.example.com expired, and no machine with a browser is connected. It serves tracker and reqtool.",
    "next": {
      "hint": "Open the address on any device and enter the code.",
      "flow": "device",
      "url": "https://login.example.com/activate",
      "user_code": "WDJB-MJHT",
      "expires_in": 600
    }
  }
}
```

## 5. Ada signs in from her phone

Ada opens the address on her phone, enters the code and signs in. The hub holds a session again,
and `buildbox` resumes. Connectors that use another sign-in, or none, never stopped. If the
organisation forbids the device flow, the connectors wait for step 6 instead: the laptop's tray
icon then shows the pending sign-in. So does a connector that uses a captured browser session,
which needs a real browser.

## 6. The laptop comes back

The laptop reopens its link by itself. One place shows what was done with Ada's access during the
night, since every call went through the hub:

```svg
<svg viewBox="0 0 760 198" width="760" role="img" aria-label="Terminal on the laptop the next morning: the link to devbox reopened by itself, both connectors are ready, and the build host made 41 calls during the night.">
  <rect x="1" y="1" width="758" height="196" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router status</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">daemon</tspan></text>
  <text x="116.8" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">running</tspan><tspan fill="var(--muted)">, satellite</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">hub</tspan></text>
  <text x="116.8" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">devbox</tspan></text>
  <text x="196" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">link open</tspan><tspan fill="var(--muted)">, reopened 1 min ago</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">connectors</tspan></text>
  <text x="116.8" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">tracker</tspan></text>
  <text x="196" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="253.6" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="383.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:20</tspan></text>
  <text x="116.8" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="196" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
  <text x="253.6" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com</tspan></text>
  <text x="383.2" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">session until 18:20</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">secrets</tspan></text>
  <text x="116.8" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">encrypted file, on devbox</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">satellites</tspan></text>
  <text x="116.8" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">laptop</tspan></text>
  <text x="196" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">connected</tspan></text>
  <text x="116.8" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="196" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">connected</tspan></text>
  <text x="282.4" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">41 calls since yesterday 18:02: 38 reads, 3 writes</tspan></text>
</svg>
```

## Variants

::::{tab-set}
:::{tab-item} The hub on the laptop
With no machine that stays on, the laptop of the first journey remains the hub, and one command
there adds the build host: `mcp-router satellite add buildbox --ssh buildbox.example.com`. This
suits work that Ada follows. With the laptop closed, the build host says so and does nothing else:

```json
{
  "error": {
    "code": "hub_unreachable",
    "stage": "link",
    "message": "This machine is a satellite of laptop, which is not connected.",
    "next": { "hint": "Open laptop: it reopens the link by itself." }
  }
}
```
:::
:::{tab-item} Writes confirmed by Ada
With `approval: router` for this satellite, a write from `buildbox` waits for Ada's click on the
tray icon of a machine she sits at, or in the web page. While nobody can be asked, such a call is
refused with `approval_required`, never approved silently.
:::
:::{tab-item} A file tool where the agent works
A local server normally runs on the hub. One that works on local files is marked to run on the
machine that makes the call, where it must be installed. It receives no secret, and each machine
starts it only after Ada agreed there, with `mcp-router hub allow files`:

```yaml
connectors:
  files:
    command: [files-mcp-server, --stdio]
    run_on: caller
```
:::
:::{tab-item} Withdrawing a satellite
```svg
<svg viewBox="0 0 760 126" width="760" role="img" aria-label="Terminal on the laptop: satellite remove revokes the pairing of buildbox on the hub and closes the link. No sign-in is affected.">
  <rect x="1" y="1" width="758" height="124" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router satellite remove buildbox</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">pairing</tspan></text>
  <text x="95.2" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">revoked</tspan><tspan fill="var(--muted)"> on devbox</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">link</tspan></text>
  <text x="95.2" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">closed</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">buildbox</tspan></text>
  <text x="95.2" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">removed</tspan><tspan fill="var(--muted)">; no sign-in was affected</tspan></text>
</svg>
```

There is nothing to revoke at the identity provider and no password to change: `buildbox` never
held a credential.
:::
::::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. The laptop joins the hub | `REM-22`, `REM-15`, `REM-24`, `REM-25`, `REM-19`, `AUT-07` |
| 2. The build host | `REM-15`, `REM-04`, `REM-24`, `REM-03`, `REM-02`, `REM-11`, `REM-18` |
| 3. The laptop closes | `REM-09`, `REM-06` |
| 4. The sign-in expires | `REM-19`, `AUT-12` |
| 5. From a phone | `AUT-02`, `AUT-03` |
| 6. The laptop comes back | `REM-26`, `REM-20`, `REM-12` |
| Variants | `REM-08`, `REM-06`, `REM-23`, `REM-12` |
