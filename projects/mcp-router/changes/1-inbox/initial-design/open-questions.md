---
title: "MCP Router: questions and decisions"
description: The questions that shape version 1, the answer to each, and the options set aside.
status: draft
date: 2026-12-09
---

# MCP Router: questions and decisions

[TOC]

These questions were answered on 2026-12-09. For each one, the selected option is the decision,
and the design, the requirements and the spec follow it. Clicking another option still changes the
answer in this file; the other documents must then be brought into line.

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

- (x) The agent host approves, on the desktop and on remote hosts; a confirmation on the desktop
  is an option per host
- ( ) The router always asks, for every caller
- ( ) Calls from remote hosts are always confirmed on the desktop

Why: a remote host must keep working when the desktop is off, and an approval that
needs the desktop would stop it. It also avoids two prompts for one call. The policy per host
bounds what happens without a person: a host that runs unattended agents can be limited to
read-only tools, or put under confirmation. See `SEC-03` and `REM-06`.

## Q04. When the device flow is allowed

The device flow is convenient on a headless host and is the flow most exposed to phishing.

- (x) Only when no browser is available on the machine
- ( ) Always, at the user's choice
- ( ) Never, unless a policy enables it

Why: desktops get the stronger flow with no extra step, and headless hosts still work.
An organisation can tighten it with a policy. See `AUT-03`.

## Q05. Secrets on a Linux host without a credential store

Headless Linux hosts often have no usable credential store.

- (x) Use the credential store when there is one; otherwise an encrypted file, enabled by the
  enrolment or by an explicit option
- ( ) An encrypted file only with an explicit option set on that host
- ( ) Refuse to store any secret on such a host: relay only

Why: a host that works alone needs its credentials at rest, and enrolling a host is
already the decision to put credentials there. The file protects against the other accounts of the
host, not against its administrator; the status says which store is in use. A host that should hold
nothing can be a relay. See `AUT-07` and `REM-02`.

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

Why: it is the same relay as for a remote host, over loopback instead of SSH, so there is one
code path to test. The second option needs no network at all and may prove simpler; it deserves a
prototype. See `REM-10`.

## Q09. Desktop without outbound access

In this topology the desktop reaches a connector through an enrolled host that has outbound
access.

- (x) In version 1
- ( ) After version 1

Why: it is the relay used in the other direction, so it costs little once the relay exists, and
it unblocks the desktops that cannot reach a service by themselves. See `REM-13`.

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

## Q12. Local MCP servers on a remote host

A server started as a child process runs on the machine of the daemon that starts it, and writes
its files there.

- (x) An enrolled connector of this kind is started by the host's own daemon, and the user installs
  the server program on the host
- ( ) The desktop also installs the server program on the host during enrolment

Why: the host's daemon starts child processes exactly as the desktop's does, so files
land where the agent works. Installing programs on a host is a packaging task with many variants,
better left to the user's own tools in version 1. A relayed connector of this kind runs on the
desktop and writes its files there; that limit is documented.

## Q13. Lifetime of the credentials on a remote host

An enrolled host holds credentials that work without the desktop. A host can be forgotten.

- (x) No limit beyond the identity provider's own; an optional maximum time without contact with
  the desktop, per host
- ( ) A default limit, for example 30 days without a sync, that the user can change
- ( ) No such mechanism

Why: a limit that fires while the user is away would stop the unattended work that
enrolment exists for. Those who want one set it per host, and an organisation can set it in a pack.
See `REM-21`.
