---
title: "MCP Router: threat model"
description: What the router protects, who can attack it, and which requirement answers each threat.
status: draft
date: 2026-12-09
---

# MCP Router: threat model

The router holds the user's access to many services and is driven by agents that read untrusted
text. This document lists what can go wrong and the requirement that answers each case. It is a
first pass, to be reviewed by someone whose job is security before any release.

## What is protected

- **Credentials:** refresh tokens, passwords, static tokens and sessions. They are on the hub, and
  on no other machine.
- **The user's authority:** the ability to act on upstream services in the user's name.
- **The data** returned by those services.
- **The agent's instructions:** skills and tool descriptions, which steer what the agent does.

## Trust boundaries

```svg
<svg viewBox="0 0 760 250" width="760" role="img" aria-label="Three zones: the agent zone, which reads untrusted text; the router daemon of the hub, which is trusted and holds the secrets; and the upstream zone, which is partly trusted. Calls go from left to right, and content comes back from right to left.">
  <rect x="10" y="30" width="230" height="200" rx="10" fill="var(--background)" stroke="var(--border)" stroke-dasharray="6 4"/>
  <text x="125" y="54" text-anchor="middle" fill="var(--text)" font-size="13">Agent zone</text>
  <text x="125" y="70" text-anchor="middle" fill="var(--muted)" font-size="11">reads untrusted text</text>
  <rect x="30" y="86" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="125" y="109" text-anchor="middle" fill="var(--text)" font-size="12">Model context</text>
  <rect x="30" y="132" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="125" y="155" text-anchor="middle" fill="var(--text)" font-size="12">Agent host and its prompts</text>
  <rect x="30" y="178" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="125" y="201" text-anchor="middle" fill="var(--text)" font-size="12">Agents on satellites</text>

  <rect x="265" y="30" width="230" height="200" rx="10" fill="var(--background)" stroke="var(--accent)" stroke-width="2"/>
  <text x="380" y="54" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon of the hub</text>
  <text x="380" y="70" text-anchor="middle" fill="var(--muted)" font-size="11">one per user</text>
  <rect x="285" y="86" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="380" y="109" text-anchor="middle" fill="var(--text)" font-size="12">Policy and approvals</text>
  <rect x="285" y="132" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="380" y="155" text-anchor="middle" fill="var(--text)" font-size="12">Credentials</text>
  <rect x="285" y="178" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="380" y="201" text-anchor="middle" fill="var(--text)" font-size="12">Audit log</text>

  <rect x="520" y="30" width="230" height="200" rx="10" fill="var(--background)" stroke="var(--border)" stroke-dasharray="6 4"/>
  <text x="635" y="54" text-anchor="middle" fill="var(--text)" font-size="13">Upstream zone</text>
  <text x="635" y="70" text-anchor="middle" fill="var(--muted)" font-size="11">partly trusted</text>
  <rect x="540" y="86" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="635" y="109" text-anchor="middle" fill="var(--text)" font-size="12">MCP servers and their tools</text>
  <rect x="540" y="132" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="635" y="155" text-anchor="middle" fill="var(--text)" font-size="12">Identity providers</text>
  <rect x="540" y="178" width="190" height="36" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="635" y="201" text-anchor="middle" fill="var(--text)" font-size="12">Git sources of skills</text>

  <line x1="240" y1="104" x2="257" y2="104" stroke="var(--muted)"/>
  <polygon points="265,104 257,100 257,108" fill="var(--muted)"/>
  <line x1="495" y1="104" x2="512" y2="104" stroke="var(--muted)"/>
  <polygon points="520,104 512,100 512,108" fill="var(--muted)"/>
  <line x1="520" y1="196" x2="503" y2="196" stroke="var(--muted)"/>
  <polygon points="495,196 503,192 503,200" fill="var(--muted)"/>
  <line x1="265" y1="196" x2="248" y2="196" stroke="var(--muted)"/>
  <polygon points="240,196 248,192 248,200" fill="var(--muted)"/>
</svg>
```

Calls go from left to right; content comes back from right to left. The two crossings are where
the controls sit: policy and approval on the way out, origin labels and redaction on the way back.

With several machines, the trusted daemon is the hub's. The daemon of a satellite sits in the
agent zone: it forwards requests through the link and holds no credential. What a satellite may
ask for is bounded by its policy on the hub.

## Threats and answers

| ID | Threat | Consequence | Answer |
| --- | --- | --- | --- |
| T01 | Text in a tool result, a tool description or a skill instructs the agent to call a write tool | An action the user never asked for, done in their name | `SEC-01` to `SEC-03`, `SEC-08`, `AGT-07` |
| T02 | A token is read from a file, a log or a transcript | Access to the service until the token expires or is revoked | `AUT-06` to `AUT-08`, `SEC-07` |
| T03 | A token is sent to a server other than the one it was issued for | That server can act as the user elsewhere | `AUT-09` |
| T04 | A web page in the user's browser sends requests to the router's loopback port | The page drives the router | `SEC-05` |
| T05 | Another account on a shared machine uses the user's router there, or the end of a link | That account acts as the user | `REM-05`, `SEC-05` |
| T06 | An administrator of a satellite drives its router | Use of the connectors allowed to that satellite, while the link is open and until the satellite is removed; no credential is exposed, unless it is an administration machine (T20) | `REM-02`, `REM-06`, `REM-12`, `REM-25` |
| T07 | A phishing page imitates the device flow and collects a code | The attacker obtains the user's session | `AUT-03`, `AUT-01` |
| T08 | A skill repository is compromised or carries hostile instructions | Agents follow the attacker's instructions | `SKL-10`, `SKL-14`, `SEC-10` |
| T09 | A server redefines a tool after it was approved | An approval is reused for something else | `CON-12`, `SEC-09` |
| T10 | TLS interception, or verification turned off to "make it work" | Credentials sent to the wrong party | `NET-01` to `NET-03` |
| T11 | A local MCP server reads secrets from its environment | Secrets of other connectors leak | `SEC-11`, `CON-09` |
| T12 | A dependency of the router is compromised | Everything the router holds | `PKG-03`, `PKG-12` |
| T13 | An agent loops and makes thousands of calls | Load, cost, or lockout on the upstream service | `SEC-12` |
| T14 | A satellite is forgotten, reinstalled or handed over while still paired | A machine that nobody watches can still use the hub | `REM-12`, `REM-20`, `REM-21` |
| T15 | The sign-in of the hub is intercepted on the satellite that lends its browser, or on the link | An authorization code in the wrong hands | `REM-19`, `REM-04` |
| T16 | A captured browser session is stolen, or sent to another host | The user's full rights in that application, with no scope | `AUT-16`, `AUT-18`, `AUT-19`, `AUT-06` |
| T17 | An administrator of the machine that hosts the hub reads its credential store | Every credential of the user, until each is revoked at its service | `REM-22`, `AUT-06`, `AUT-07`, `AUT-14` |
| T18 | An SSH key kept without a passphrase, so that a link reopens unattended, is stolen | A session on the machine at the other end of the link | `REM-27`, `REM-04` |
| T19 | An agent on a satellite changes the hub's configuration to widen its own rights | A policy that no longer protects | `REM-25`, `SEC-04` |
| T20 | An administration machine is compromised | Control of the hub's configuration, including the commands the hub starts | `REM-25`, `REM-12`, `SEC-04` |
| T21 | A compromised hub asks a satellite to start a command | Code running on the satellite as the user | `REM-23` |

## What remains

- **T01 is reduced, not removed.** A policy and an approval stop unwanted writes. They do not stop
  an agent from reading data it was allowed to read and then misusing it elsewhere. The origin label
  helps; it is not a barrier.
- **T17 is the main thing the user decides.** The hub holds every credential, so whoever
  administers its machine can read them. A hub on the user's own desktop is exposed to nobody else;
  a hub on a shared server that stays on is exposed to that server's administrators. The router
  cannot remove this: it shows which store is in use, and leaves the choice of the machine to the
  user.
- **An administration machine is trusted like the hub (T20).** It can change what the hub connects
  to and what it starts. The mark is off by default, and belongs on the machine the user sits at,
  not on a build host.
- **T06 is bounded, not removed.** Whoever administers a satellite can use the router as the user
  would from that machine, within the satellite's policy and for as long as the link is open. They
  obtain no credential, and removing the satellite ends it.
- **T18 depends on the user's SSH setup.** The router proposes a key limited to the link; it
  cannot stop the user from using an unrestricted one.
- **A captured browser session is broader than a token.** The router cannot narrow it. It keeps
  the method off by default, binds the session to its application, and lets a policy forbid it.
- **T15 is reduced by design.** The code is useless without the verifier, which never leaves the
  hub, and it travels inside the SSH channel.
- **The user's own machine is trusted.** Malware running as the user can use the credential store
  as the router does. The router does not defend against it.
- **Upstream servers are trusted with what is sent to them.** The router does not inspect or
  filter the arguments of a call.

## Out of scope

- The security of the upstream servers and of the identity providers themselves.
- The agent host's own handling of prompts, memory and transcripts.
- Physical access to an unlocked machine.
