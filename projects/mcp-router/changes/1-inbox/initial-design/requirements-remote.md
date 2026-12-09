---
title: "MCP Router requirements: remote hosts"
description: Use of the router on remote hosts that are set up from the desktop and then work alone.
status: draft
date: 2026-12-09
---

# Requirements: remote hosts

[TOC]

A developer often runs agents on several remote hosts. The browser needed to sign in is on the
desktop, and the desktop may be switched off while the agents keep working: a laptop is closed, and
an agent on a remote host carries on with the work it was given.

Each remote host therefore runs its own router, with its own copy of the configuration and its own
credentials. The desktop sets it up once, over SSH: this is the enrolment. After that, the host
does not need the desktop.

```plantuml
@startuml
actor User
box "Desktop"
participant "Desktop router" as D
participant Browser
end box
box "Remote host"
participant "Host router" as H
end box
participant "Identity provider" as IdP
User -> D: remote add buildbox
D -> H: over SSH: pair, send the configuration
H -> D: sign-in request, one per identity provider
D -> Browser: open the request
Browser -> IdP: existing session, or sign-in
IdP --> Browser: authorization code
Browser --> D: code, on the loopback redirect
D -> H: code
H -> IdP: exchange the code, with the host's own verifier
IdP --> H: tokens for this host only
D -> H: the other secrets of the chosen connectors
H --> D: enrolled
note over H: From here on, the host works without the desktop
@enduml
```

The picture of the two machines is in [design.md](design.md), decisions D10 and D15. A relay, where
the host holds no credential and forwards its calls to the desktop, remains available as an option.

## Hosts that work alone

### REM-01 · Must · Several remote hosts

The router shall manage any number of remote hosts, each with a name, an SSH target, a list of
connectors and a policy.

- **Why:** One developer commonly works on several hosts at once.
- **Check:** Three hosts are configured and used at the same time.

### REM-09 · Must · A remote host works without the desktop

A remote host shall run its own daemon, with its own copy of the configuration, its own credentials
and its own skills. It shall keep serving calls when the desktop is disconnected or switched off.

- **Why:** The desktop must not be a single point of failure. An agent that runs unattended on a
  remote host must not stop because a laptop was closed.
- **Check:** With the desktop switched off, an enrolled host still makes calls and serves skills.

### REM-15 · Must · Enrolment from the desktop

One command on the desktop shall set up a remote host over SSH: pair with it, send its
configuration and give it its credentials. Apart from installing the program, and the server
programs of the connectors that the host starts itself, no step shall be needed on the host.

- **Why:** Setting up each host by hand, service by service, does not scale.
- **Check:** After the one command, a first call on the host succeeds.

### REM-03 · Must · One sign-in serves every host

Enrolling a host shall not require the user to enter credentials on that host. A sign-in for a host
shall take place in the desktop's browser, where the existing session with the identity provider
applies.

- **Why:** Signing in once per host, per service, does not scale, and remote hosts have no browser.
- **Check:** With a session open on the desktop, two hosts are enrolled without typing a password.

### REM-16 · Must · Each host has its own grant

For an OAuth connector, each host shall obtain its own tokens from the identity provider. The
desktop's tokens shall not be copied to a host, and a host's tokens shall not be stored on the
desktop.

- **Why:** Identity providers that rotate refresh tokens invalidate a token used from two places.
  A grant per host also lets one host be revoked without touching the others.
- **Check:** A refresh on one host leaves the desktop and the other hosts signed in; revoking one
  host leaves the others working.

### REM-17 · Must · Only the chosen secrets are copied

Passwords, static tokens, captured browser sessions and other secrets that are not OAuth tokens
shall be copied to a host only for the connectors chosen for that host, through the SSH channel,
into the host's own secret store.

- **Why:** A host should hold what it needs and nothing else.
- **Check:** A host enrolled with one connector holds no secret of another connector.

### REM-18 · Must · Configuration is managed from the desktop

The desktop shall send each host the connectors, the policy and the skill sources chosen for it,
and shall update them with one command. The host's network settings shall stay local to the host.

- **Why:** The user configures every host from one place, yet each host has its own proxy and
  certificates.
- **Check:** After a change on the desktop and a sync, the host uses the new definition, and its
  proxy setting is unchanged.

### REM-19 · Must · A sign-in that expires while the desktop is away

When a host's sign-in expires and the desktop is not connected, the host shall return the
sign-in-required result of `AUT-12` for that connector, with the device flow as the next step when
the policy allows it. When the device flow is not allowed, and for a captured browser session,
which only a desktop can renew, the sign-in shall be completed at the next sync. The other
connectors shall keep working.

- **Why:** One expired session must not stop the host, and the user may only have a phone at hand.
- **Check:** With one connector expired and the desktop off, the other connectors still answer.

### REM-11 · Should · The same skills on every host

A host should serve the skills of the sources chosen for it, cloned and updated by the host itself.

- **Why:** A remote agent needs the same instructions as a local one.
- **Check:** After an update on both sides, the skill list and the digests are identical.

### REM-14 · Should · Independent of the agent product

The router on a remote host should work with any agent able to run a command or connect to an MCP
endpoint.

- **Why:** Remote hosts run different agents; the router is the common part.
- **Check:** Two different agent products on the same host use the same router.

## Channel

### REM-04 · Must · The channel uses the system's ssh

Enrolment, sync and relay shall use the `ssh` program installed on the desktop, and shall honour
the user's SSH configuration. No other port shall need to be opened on the host.

- **Why:** The user's keys, jump hosts and options then apply unchanged, and security teams already
  know this channel.
- **Check:** A host reachable only through a jump host is enrolled with no extra setting.

### REM-05 · Must · The host's endpoints are private to the user

On the remote host, the daemon's endpoints shall be usable only by the same user. Each remote host
shall have its own pairing secret, which the desktop can revoke.

- **Why:** Remote hosts are often shared. Another account must not reach the user's router.
- **Check:** Another user of the remote host cannot make a call.

## Policy, approval and records

### REM-06 · Must · A policy per remote host

Each remote host shall have its own policy: the connectors it may use and the action for each tool.
By default, a write call on a host is approved as on the desktop, by the agent host. The policy
shall be able to require a confirmation on the desktop instead; such a call shall then be refused,
never approved silently, when the desktop is not connected.

- **Why:** A host that must work alone cannot wait for the desktop. A host that runs unattended
  agents can be limited to read-only tools, or put under confirmation, by its policy.
- **Check:** A host limited to one connector cannot call another. With confirmation on the desktop
  required and the desktop off, a write call is refused.

### REM-07 · Must · Files are written on the remote host

When a result must be saved to a file, the router shall write it on the host where the agent runs.

- **Why:** The agent works on the remote host's files. A file saved on the desktop is out of its
  reach.
- **Check:** A large result called from a remote host is saved on that host.

### REM-12 · Should · Remote hosts are visible and revocable

The desktop should show each remote host with its connectors, their sign-in state and the time of
its last sync. It should revoke a host in one action: revoke the host's grants at the identity
provider when it offers revocation, and make the host delete its secrets when it is reachable.

- **Why:** The user must be able to see where their access lives, and withdraw it.
- **Check:** After revocation, the host's next call fails with a sign-in error.

### REM-20 · Should · Activity on hosts reaches the desktop

A host should keep its own audit log, and the desktop should collect it at each sync.

- **Why:** The user reviews what was done with their access in one place.
- **Check:** After a sync, a call made on a host while the desktop was off appears on the desktop.

### REM-21 · Should · A limit on unattended credentials

A host should be able to have a maximum time without contact with the desktop, after which it
deletes its secrets.

- **Why:** A host that was forgotten, reinstalled or handed over should not keep working
  credentials for ever.
- **Check:** With a limit of one day and no sync, the host's secrets are gone the next day.

## Relay, as an option

### REM-02 · Should · A relayed connector leaves no credential on the host

The user should be able to mark a host, or some connectors of a host, as relayed. The host then
forwards the calls of these connectors to the desktop daemon through SSH, and stores no token,
password or cookie for them.

- **Why:** Some services are reachable from the desktop's network only, and some hosts are not
  trusted enough to hold a credential.
- **Check:** After use, no secret of a relayed connector exists in any file of the remote host.

### REM-08 · Must · An absent desktop is a clear error for a relayed connector

When the desktop is not connected, a call to a relayed connector shall return an error that says
so and how to reconnect. It shall not fall back to any other credential or route. The connectors
that the host serves by itself shall not be affected.

- **Why:** A silent fallback would hide where the access comes from.
- **Check:** With the desktop off, a relayed connector fails with that error and the others work.

## Other topologies

### REM-10 · Should · A local Linux environment on Windows

A Linux environment running on a Windows desktop should be paired with the Windows daemon by one
command and with no manual tunnel. This is the one case where connectors are relayed by default.

- **Why:** It is the most common "remote" host. It stops when the desktop stops, so it gains
  nothing from holding credentials of its own, and the Windows side has the proxy support that
  Linux lacks.
- **Check:** After that one command, calls from the Linux environment succeed.

### REM-13 · Should · A desktop without outbound access

The desktop should be able to reach a connector through an enrolled host that has outbound access:
it forwards the calls to that host's daemon over SSH, and the host calls the service with its own
grant. The user shall still sign in from the desktop's browser. When that host cannot be reached,
the call shall fail with a clear error, as in `REM-08`.

- **Why:** Some desktops cannot reach a service, while a Linux host can. This is the relay used in
  the other direction.
- **Check:** Calls from the desktop succeed while it has no direct route to the service.
