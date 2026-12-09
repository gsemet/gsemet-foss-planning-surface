---
title: "MCP Router: questions and decisions"
description: The questions that shape version 1, the answer to each, and the options set aside.
status: draft
date: 2026-12-09
---

# MCP Router: questions and decisions

[TOC]

These questions were answered on 2026-12-09. For each one, the selected option is the decision,
and the design, the requirements and the spec follow it. Q14 to Q17 came later the same day and
replaced an earlier model, in which each remote host held its own credentials; Q03, Q05, Q09, Q12
and Q13 were adjusted to the new model. Clicking another option still changes the answer in this
file; the other documents must then be brought into line.

## Q01. Implementation language

The program must ship as prebuilt packages for three operating systems, start fast, and use the
system's certificate store and Kerberos libraries.

- (x) A compiled language (Rust), packaged as platform wheels
- ( ) Python, with its dependencies

Why: one self-contained package and nothing to resolve at install time, a fast start
for a command that agents call often, and a small dependency tree for a program that holds
credentials. The cost is a slower first version and some code per operating system. Python is the
better choice if a prototype is needed within days or if nobody on the project writes Rust.

## Q02. Name of the product and of the command

"MCP Router" describes what it does, but the name may already be used by other projects.

- (x) Keep `mcp-router` as a working name and decide before the first public release
- ( ) Choose the final name now

Why: the name affects nothing in the design, and checking for conflicts takes time
better spent later.

## Q03. Where a write call is approved

An agent host already asks the user before some tool calls. The router can also ask, outside the
agent's control.

- (x) The agent host approves, on every machine; a confirmation by the user outside the agent is
  an option per satellite
- ( ) The router always asks, for every caller
- ( ) Calls from satellites are always confirmed by the user on another machine

Why: an agent on a remote host must keep working when the user is away, and an approval that
needs the user's desktop would stop it. It also avoids two prompts for one call. The policy per
satellite bounds what happens without a person: a satellite that runs unattended agents can be
limited to read-only tools, or put under confirmation. See `SEC-03` and `REM-06`.

## Q04. When the device flow is allowed

The device flow is convenient on a headless host and is the flow most exposed to phishing.

- (x) Only when no browser can be reached, on the hub or on a connected satellite
- ( ) Always, at the user's choice
- ( ) Never, unless a policy enables it

Why: a user at a desktop gets the stronger flow with no extra step, and a hub left alone still
works.
An organisation can tighten it with a policy. See `AUT-03`.

## Q05. Secrets on a Linux host without a credential store

Headless Linux hosts often have no usable credential store, and such a host can be the hub.

- (x) Use the credential store when there is one; otherwise an encrypted file, enabled by an
  explicit option on that machine
- ( ) An encrypted file as soon as there is no credential store, with no option
- ( ) Refuse to store any secret on such a host: it cannot be a hub

Why: a hub on a machine that stays on is the reason the hub is not tied to the desktop, and such
a machine is often a headless Linux host. The file protects against the other accounts of the
host, not against its administrator, so the user turns it on knowingly, and the status says which
store is in use. Only the hub is concerned: a satellite stores no credential. See `AUT-07`.

## Q06. Browser session capture

Some web applications offer no token-based access: the only way in is a browser sign-in whose
session is then reused.

- (x) Include the module in version 1
- ( ) Later, as a separate optional package
- ( ) Never

Why: some applications that teams depend on can be reached in no other way, and without this
method they stay outside the router. It is also the method an organisation is most likely to
forbid, so it is off by default, enabled per connector, and a policy can forbid it. It drives a
browser already installed, so the package stays self-contained. See `AUT-16`, `AUT-18`, `AUT-19`
and decision D16 in [design.md](design.md).

## Q07. Packs

A pack is a git repository that brings connector definitions, policy and skills together.

- (x) In version 1
- ( ) After version 1; skills from git only at first

Why: without packs, each user copies the organisation's connector definitions by
hand, which is the repeated setup the router is meant to remove.

## Q08. Pairing a Linux environment hosted on Windows

The Linux environment and the Windows desktop are on the same machine, but their network link
depends on the system's settings.

- (x) A loopback connection protected by a pairing secret
- ( ) The Linux side starts the Windows program directly

Why: it is the same link as for any satellite, over loopback instead of SSH, so there is one code
path to test. The second option needs no network at all and may prove simpler; it deserves a
prototype. See `REM-10`.

## Q09. Desktop without outbound access

Some desktops cannot reach a service at all, while another machine of the user can.

- (x) In version 1: the hub is placed on a machine that has the access, and the desktop is one of
  its satellites
- ( ) After version 1

Why: it comes with the hub model at no extra cost, since the hub can be any machine, and the user
still signs in from the desktop's browser. A service that only one satellite can reach, while the
hub is elsewhere, is left for later (`NET-14`). See `REM-13`.

## Q10. When the fallback `skill` meta-tool is listed

Hosts that implement the Skills over MCP extension do not need the fallback tool.

- (x) Hide it when the host declares support for the extension; list it otherwise
- ( ) Always list it

Why: one tool fewer in the context when it is not needed. If hosts turn out not to
declare their support reliably, the second option is the safe one.

## Q11. Graphical interface

- (x) A local web page for configuration, and a minimal native tray icon
- ( ) A full native application per platform

Why: one web page serves every platform and works through an SSH port forward. The
native part stays small.

## Q12. Where a local MCP server runs

A server started as a child process runs on the machine of the daemon that starts it, and works on
that machine's files.

- (x) On the hub by default; a connector can be marked to run on the calling machine, where the
  user installs the server program
- ( ) Always on the hub

Why: most local servers only wrap an API and belong with the credentials, on the hub. A file tool
is different: it is useful only on the machine where the agent works. A connector that runs on
the calling machine receives no secret, so the rule that credentials stay on the hub holds.
Installing programs on a machine is left to the user's own tools in version 1. See `REM-23`.

## Q13. Lifetime of a pairing

A satellite holds no credential, but its pairing lets it use the hub. A machine can be forgotten.

- (x) No limit by default; an optional maximum time without contact with the hub, per satellite
- ( ) A default limit, for example 30 days without contact, that the user can change
- ( ) No such mechanism

Why: a limit that fires while the user is away would stop unattended work. A forgotten satellite
holds nothing that works without the link, and the hub can remove it at any time. Those who want
a limit set it per satellite, and an organisation can set it in a pack. See `REM-21`.

## Q14. Where the credentials live when several machines are used

Agents run on a laptop and on remote hosts. Something has to sign in for them.

- (x) One hub, on any machine the user chooses, signs in and makes every call; the other machines
  are satellites and hold nothing
- ( ) Each machine holds its own credentials, set up from the desktop
- ( ) The hub is always the desktop

Why: one sign-in and one place for the credentials. The second option was the first answer to
this question: every machine works alone, but each one holds credentials that its administrator
can read, and each one has to be signed in. The third stops every remote agent when the laptop is
closed. With a hub that can be a machine that stays on, the laptop is needed to sign in, not to
work. See decision D10 in [design.md](design.md), `REM-02` and `REM-22`.

## Q15. What the hub gives a satellite

- (x) Results only: the hub makes the calls, and the credentials never leave it
- ( ) Short-lived tokens: each machine then calls the services itself

Why: a token handed out is a token that can leak from the machine that received it, and the
network settings would then be needed on every machine. The cost is one more hop per call. See
`REM-02`.

## Q16. When a satellite cannot reach its hub

- (x) The call fails at once with a clear error; nothing is done locally
- ( ) The satellite can sign in by itself as a fallback

Why: a fallback needs credentials on the satellite, which the model exists to avoid, and it hides
where the access comes from. See `REM-08`.

## Q17. Who opens the link, and what a satellite keeps

- (x) Either side opens the SSH link; a satellite keeps only the way to reach its hub
- ( ) The satellite always opens the link
- ( ) A satellite also keeps a read-only copy of the configuration and of the skills

Why: a laptop cannot be called from a server, and some servers cannot call out, so both
directions are needed. A copy on the satellite would be useless without the hub, which makes the
calls, and it could drift. See `REM-18` and `REM-24`.
