---
title: "MCP Router requirements: hub and satellites"
description: Use of the router on several machines, with one hub that holds the access for all.
status: draft
date: 2026-12-09
---

# Requirements: hub and satellites

[TOC]

A developer often runs agents on several machines: a laptop, one or more remote hosts, a Linux
environment hosted on the desktop. Signing in on each of them, service by service, does not scale,
and it leaves credentials on every machine.

One machine is therefore the **hub**. It holds the configuration, the credentials and the skills,
and it alone signs in and calls the services. Every other machine is a **satellite**: it offers
agents the same commands and the same MCP endpoint, and forwards each request to the hub through a
**link** carried by SSH. A satellite holds no credential.

The hub is any machine the user chooses, and not necessarily the one they sit at. On a hub that is
always on, agents keep working when the laptop is closed. The browser needed to sign in is then
borrowed from the machine where the user sits.

```plantuml
@startuml
actor User
box "Laptop, a satellite"
participant "Laptop router" as L
participant Browser
end box
box "Hub"
participant "Hub router" as H
end box
box "Build host, a satellite"
participant Agent
participant "Host router" as S
end box
participant "Identity provider" as IdP
participant Service
== Sign-in, once ==
User -> L: auth login
L -> H: through the link
H -> L: sign-in request, prepared by the hub
L -> Browser: open the request
Browser -> IdP: existing session, or sign-in
IdP --> Browser: authorization code
Browser --> L: code, on the loopback redirect
L -> H: code
H -> IdP: exchange the code, with the hub's verifier
IdP --> H: tokens, kept on the hub only
== Later, with the laptop closed ==
Agent -> S: execute
S -> H: through the link
H -> Service: the call, with the hub's token
Service --> H: result
H --> S: result
S --> Agent: result
@enduml
```

The pictures of the machines are in [design.md](design.md), decision D10; D15 and D17 explain the
sign-in and the link. With a single machine, its daemon is its own hub and nothing here needs to
be configured.

## One hub

### REM-22 · Must · The hub can be any of the user's machines

The user shall choose which machine is the hub. It shall be able to run with no screen and no
browser, and shall not need to be the machine where the user sits. A machine with a configuration
of its own and no hub to join is its own hub.

- **Why:** A laptop gets closed. A hub on a machine that stays on keeps the agents of every other
  machine working.
- **Check:** With the hub on a host with no display, a laptop and a second host both make calls.

### REM-02 · Must · A satellite holds no credential

A satellite shall store no token, password, cookie or other secret of any connector. The hub shall
make every call to a service, and shall return the results only.

- **Why:** The fewer places hold a credential, the fewer places can leak one, and a refresh token
  used from two places is treated as stolen by identity providers that rotate it.
- **Check:** After use, no secret of any connector exists in any file or store of a satellite.

### REM-03 · Must · One sign-in serves every machine

A sign-in completed at the hub shall serve the calls of every satellite. Adding a satellite shall
need no sign-in and no credential typed on that machine.

- **Why:** Signing in once per machine, per service, does not scale.
- **Check:** With the hub signed in, a new satellite makes its first call with no prompt.

### REM-18 · Must · Configuration lives on the hub

Connectors, policy, skill sources and network settings shall be defined on the hub only. A
satellite shall keep nothing but what it needs to reach its hub. A change on the hub shall apply to
every satellite at its next request, with no copy step.

- **Why:** One place to configure, and nothing that can drift between machines.
- **Check:** After a connector is added on the hub, a satellite finds its tools at once.

### REM-09 · Must · A satellite depends on the hub only

A satellite shall keep working when any other satellite is disconnected or switched off,
including the one whose browser was used to sign in.

- **Why:** An agent that runs unattended on a remote host must not stop because a laptop was
  closed.
- **Check:** With the hub on a remote host and the laptop switched off, a second host still makes
  calls and reads skills.

### REM-08 · Must · An unreachable hub is a clear error

When a satellite cannot reach its hub, every call shall return at once an error that says so and
how to reconnect. The satellite shall not fall back to any other credential, route or copy.

- **Why:** A silent fallback would hide where the access comes from, and would need credentials on
  the satellite.
- **Check:** With the link closed, a call fails within a few seconds with that error.

### REM-19 · Must · Sign-in when the hub has no browser

A browser sign-in shall be completed in the browser of the machine where the user asks for it,
whether that machine is the hub or a connected satellite: the hub prepares the request and keeps
the tokens, and a satellite only opens the page and passes the code back. A call that needs a
sign-in shall return at once the sign-in-required result of `AUT-12`. When no machine with a
browser is connected, that result shall give the device flow as the next step if the policy allows
it; otherwise the sign-in shall stay pending until such a machine connects. The other connectors
shall keep working.

- **Why:** The strong sign-in needs a browser, the hub may have none, and the user may only have a
  phone at hand.
- **Check:** A hub with no display is signed in from a laptop's browser, and no token reaches the
  laptop. With one connector expired and the laptop off, the other connectors still answer.

### REM-11 · Must · The hub's skills on every machine

A satellite shall serve the skills of the hub, with the same list and the same digests. It shall
clone no repository.

- **Why:** A remote agent needs the same instructions as a local one, in the same version.
- **Check:** After an update on the hub, every satellite lists the new digests at once.

### REM-14 · Should · Independent of the agent product

The router on a satellite should work with any agent able to run a command or connect to an MCP
endpoint.

- **Why:** Different machines run different agents; the router is the common part.
- **Check:** Two different agent products on the same satellite use the same router.

### REM-01 · Must · Several satellites

The hub shall serve any number of satellites, each with a name, a list of connectors and a policy.

- **Why:** One developer commonly works on several machines at once.
- **Check:** Three satellites are paired and used at the same time.

## The link

### REM-15 · Must · Pairing in one command

One command shall make a machine a satellite of a hub: check the program on the other side, create
the pairing secret and open the link. Apart from installing the program, no step shall be needed
on the other machine.

- **Why:** Setting up each machine by hand does not scale.
- **Check:** After the one command, a first call on the satellite succeeds.

### REM-04 · Must · The link uses the system's ssh

Pairing and the link shall use the `ssh` program installed on the machine that opens them, and
shall honour the user's SSH configuration. No other port shall need to be opened on any machine.

- **Why:** The user's keys, jump hosts and options then apply unchanged, and security teams already
  know this channel.
- **Check:** A hub reachable only through a jump host is joined with no extra setting.

### REM-24 · Must · Either side can open the link

The link shall be opened by the satellite toward the hub, or by the hub toward the satellite, as
the user chooses for each satellite. What the link carries shall be the same in both cases.

- **Why:** A laptop behind a home router cannot be called, while a server can. The side that can
  reach the other opens the link.
- **Check:** One satellite that joined the hub and one that the hub called work the same way.

### REM-05 · Must · The link is private to the user

On every machine, the daemon's endpoints and the ends of the link shall be usable only by the same
user. Each satellite shall have its own pairing secret, which the hub can revoke. The pairing
secret gives access to no service. It shall be kept in the credential store when there is one,
and otherwise in a file readable by the user only.

- **Why:** Remote hosts are often shared. Another account must not reach the user's router. Over
  SSH, the pairing secret is useless without the link; on a loopback connection, it is the
  protection itself.
- **Check:** Another user of a shared machine cannot make a call, on the hub or on a satellite.

### REM-26 · Should · The link reopens by itself

The side that opens the link should reopen it after a network failure, a sleep or a restart, for
as long as SSH can authenticate without the user.

- **Why:** A link that must be reopened by hand stops unattended work at the first network cut.
- **Check:** After the network is cut for a minute, calls succeed again with no action.

### REM-27 · Should · An SSH key that only opens the link

The router should print the SSH settings for a key that can open the link and do nothing else on
the other machine.

- **Why:** A link that reopens unattended needs a key that works without the user. Such a key
  should not also give a shell on the hub.
- **Check:** With that key, the link opens and an interactive session is refused.

## Policy, approval and records

### REM-06 · Must · A policy per satellite

Each satellite shall have its own policy on the hub: the connectors it may use and the action for
each tool. By default, a write call from a satellite is approved as a call made on the hub is.
The policy shall be able to set, for one satellite, that the router asks the user itself, outside
the agent, on a tray icon or the web page of one of their connected machines; such a call shall be
refused, never approved silently, when nobody can be asked. The policy shall also be able to limit
a satellite to read-only tools.

- **Why:** A satellite that runs unattended agents can be limited to read-only tools, or put under
  confirmation, without limiting the machine the user sits at.
- **Check:** A satellite limited to one connector cannot call another. With the router's approval
  required and no machine with a screen connected, a write call is refused.

### REM-25 · Must · Administration from a satellite must be granted

A satellite shall not change the hub's configuration (connectors, policy, skill sources, network
settings, satellites) nor sign out of a service, unless the hub marks it as an administration
machine. The mark shall be off by default.

- **Why:** The user needs to manage a hub that has no screen from their laptop. An agent on a
  build host must not be able to widen its own rights.
- **Check:** `connector add` fails on a plain satellite and succeeds on an administration machine.

### REM-07 · Must · Files are written on the calling machine

When a result must be saved to a file, the router shall write it on the machine where the agent
runs.

- **Why:** The agent works on that machine's files. A file saved on the hub is out of its reach.
- **Check:** A large result called from a satellite is saved on that satellite.

### REM-20 · Must · Every call is recorded on the hub, with its satellite

The hub's audit log shall record each call with the name of the satellite it came from.

- **Why:** The user reviews what was done with their access in one place.
- **Check:** A call made on a satellite while the laptop was off appears in the hub's log with the
  satellite's name.

### REM-12 · Should · Satellites are visible and revocable

The hub should show each satellite with the state of its link, its connectors and the time of its
last call. It should remove a satellite in one action, which revokes its pairing secret.

- **Why:** The user must be able to see which machines use their access, and withdraw one.
- **Check:** After removal, the satellite's next call fails, and no sign-in was affected.

### REM-21 · Should · A limit on unused pairings

A satellite should be able to have a maximum time without contact with the hub, after which its
pairing secret is revoked.

- **Why:** A machine that was forgotten, reinstalled or handed over should not stay paired for
  ever.
- **Check:** With a limit of one day and no contact, the satellite is refused the next day.

## Local servers and other topologies

### REM-23 · Should · A local server can run on the calling machine

A connector whose server is started as a child process should run on the hub by default. The hub's
configuration should be able to mark it to run on the calling machine instead: the satellite then
starts the server, and the hub talks to it through the link and applies the catalog, the policy and
the audit log as for any other connector. Such a connector shall receive no secret from the hub,
and reaches the network, if it needs to, with the proxy settings found in the environment of the
machine it runs on. A satellite shall start such a server only after the user agreed to its
command on that machine; a changed command needs a new agreement.

- **Why:** A server that reads or writes local files must run where the agent works. A server that
  needs a credential must stay where the credentials are.
- **Check:** A file tool called from a satellite lists that satellite's files. A connector marked
  this way that names a secret is refused when the configuration is loaded. A command that the
  user did not agree to on a satellite is not started there.

### REM-10 · Should · A local Linux environment on Windows

A Linux environment running on a Windows desktop should become a satellite with one command on the
Windows side and with no manual tunnel. It shall have its own name and its own policy on the hub,
like any satellite. When the Windows daemon is itself a satellite, it only carries the
environment's link to the hub.

- **Why:** It is the most common second machine, and it should need no SSH setup of its own. When
  Windows is the hub, a loopback connection is enough. When Windows is a satellite, its link to
  the hub is already there.
- **Check:** After that one command, calls from the Linux environment succeed, and the hub's log
  shows them under the environment's own name.

### REM-13 · Should · A desktop without outbound access

A desktop that cannot reach the services should be usable as a satellite of a hub placed on a
machine that can. The user shall still sign in from the desktop's browser.

- **Why:** Some desktops have no outbound route to a service, while a Linux host has one. The hub
  goes where the network access is.
- **Check:** Calls from the desktop succeed while it has no direct route to the service.

## Retired

`REM-16` (a grant per host) and `REM-17` (secrets copied to a host) belonged to an earlier model in
which each remote host held its own credentials. They are withdrawn, and their numbers are not
reused. The reasons are in [open-questions.md](open-questions.md), Q14.
