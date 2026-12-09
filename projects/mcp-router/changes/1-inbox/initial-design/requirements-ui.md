---
title: "MCP Router requirements: user interface"
description: Tray icon, local web UI and headless operation of the router.
status: draft
date: 2026-12-09
---

# Requirements: user interface

[TOC]

Setting up an MCP server should take a minute, with or without a screen. On a desktop, a tray icon
shows the state and opens a local web page for configuration. On a headless host, the command line
does everything the web page does. With several machines, every interface of a satellite shows
the state of the hub, through the link.

```svg
<svg viewBox="0 0 720 290" width="720" role="img" aria-label="Sketch of the web UI: a side menu with Connectors, Skills, Satellites, Network, Policy and Activity, and a list of connectors with a coloured state for each.">
  <rect x="6" y="6" width="708" height="278" rx="10" fill="var(--background)" stroke="var(--border)"/>
  <line x1="170" y1="6" x2="170" y2="284" stroke="var(--border)"/>

  <text x="26" y="40" fill="var(--text)" font-size="14">MCP Router</text>
  <rect x="16" y="56" width="144" height="28" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="28" y="75" fill="var(--accent)" font-size="13">Connectors</text>
  <text x="28" y="107" fill="var(--muted)" font-size="13">Skills</text>
  <text x="28" y="137" fill="var(--muted)" font-size="13">Satellites</text>
  <text x="28" y="167" fill="var(--muted)" font-size="13">Network</text>
  <text x="28" y="197" fill="var(--muted)" font-size="13">Policy</text>
  <text x="28" y="227" fill="var(--muted)" font-size="13">Activity</text>

  <text x="190" y="40" fill="var(--text)" font-size="15">Connectors</text>

  <rect x="190" y="56" width="510" height="42" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="210" cy="77" r="6" fill="var(--green)"/>
  <text x="228" y="82" fill="var(--text)" font-size="13">tracker</text>
  <text x="340" y="82" fill="var(--muted)" font-size="12">HTTP, single sign-on</text>
  <text x="688" y="82" text-anchor="end" fill="var(--muted)" font-size="12">Ready, 42 tools</text>

  <rect x="190" y="106" width="510" height="42" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="210" cy="127" r="6" fill="var(--orange)"/>
  <text x="228" y="132" fill="var(--text)" font-size="13">reqtool</text>
  <text x="340" y="132" fill="var(--muted)" font-size="12">HTTP, browser session</text>
  <text x="688" y="132" text-anchor="end" fill="var(--accent)" font-size="12">Sign in</text>

  <rect x="190" y="156" width="510" height="42" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="210" cy="177" r="6" fill="var(--red)"/>
  <text x="228" y="182" fill="var(--text)" font-size="13">wiki</text>
  <text x="340" y="182" fill="var(--muted)" font-size="12">HTTP, password, proxy "lab"</text>
  <text x="688" y="182" text-anchor="end" fill="var(--muted)" font-size="12">Unreachable: proxy refused</text>

  <rect x="190" y="214" width="150" height="32" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="265" y="235" text-anchor="middle" fill="var(--accent)" font-size="13">Add a connector</text>
  <rect x="352" y="214" width="110" height="32" rx="6" fill="var(--surface)" stroke="var(--border)"/>
  <text x="407" y="235" text-anchor="middle" fill="var(--text)" font-size="13">Run doctor</text>
</svg>
```

## Headless first

### UI-01 · Must · Everything can be done by command

Every setting and every action shall be available through the command line.

- **Why:** Remote and headless hosts have no screen, and scripts need it.
- **Check:** A full setup, from installation to a first call, is done with commands only.

### UI-06 · Must · One local API behind every interface

The web page, the tray icon and the commands shall use the same local API of the daemon. No
feature shall exist in the graphical interface only.

- **Why:** It keeps the interfaces consistent and guarantees `UI-01`.
- **Check:** Each action of the web page has a command that gives the same result.

### UI-04 · Must · No graphical dependency on Linux

On Linux, the router shall install and run without any graphical library. The web page shall be
reachable through an SSH port forward, and every prompt shall have a command-line form.

- **Why:** Servers have no display.
- **Check:** On a host with no display server, installation and every command succeed.

## Desktop

### UI-02 · Must · Tray icon on Windows and macOS

On Windows and macOS, a tray icon shall show the overall state, open the web page, start and stop
the daemon, and show pending sign-ins and approvals.

- **Why:** A background program needs a visible presence, and a place to ask the user something.
- **Check:** A connector that needs sign-in changes the icon, and the menu offers the sign-in.

### UI-03 · Must · Local web page for configuration

The daemon shall serve a web page, on the loopback interface only, to manage connectors, skill
sources, satellites, network settings, policy, and to view recent activity. On a satellite, the
page shall show the hub's state, and shall allow changes only on an administration machine
(`REM-25`).

- **Why:** One page works on every platform and through an SSH port forward.
- **Check:** Each of the six areas can be viewed and changed from the page.

### UI-05 · Must · Guided addition of a connector

Adding a connector shall be a guided sequence: give an address or a command, test the connection,
sign in if needed, see the tools.

- **Why:** This is the most frequent task, and the one where network and sign-in problems appear.
- **Check:** A new connector reaches the ready state without the user leaving the sequence.

### UI-07 · Must · Prompts reach the user where they are

A pending sign-in or approval shall be shown on the tray icon of every connected machine that has
one, in the command output, and in the result returned to the agent.

- **Why:** The user may be looking at the agent, not at the router, and may sit at another machine
  than the one that made the call.
- **Check:** The same pending sign-in is visible in all three places.

### UI-11 · Should · Start at sign-in

The router should offer to start with the user's session, from the interface and by command.

- **Why:** A gateway that must be started by hand is forgotten.
- **Check:** After a restart of the machine, the daemon is running.

### UI-12 · Could · Tray icon on Linux desktops

A tray icon could be offered on Linux desktops, as an optional component.

- **Why:** Linux desktop users expect the same comfort; servers must not pay for it.
- **Check:** The base installation still has no graphical dependency.

## Understanding what happens

### UI-08 · Should · Doctor in the interface

The web page should run the same staged diagnosis as the `doctor` command and show the failing
stage.

- **Why:** The person who sets up a connector is rarely a network specialist.
- **Check:** The page and the command report the same stage for the same failure.

### UI-10 · Should · Activity view

The web page should list recent calls with the connector, the tool, the caller, the decision and
the duration.

- **Why:** The user should be able to see what agents did with their access.
- **Check:** A call made by an agent appears within a few seconds.

### UI-09 · Should · The file stays editable by hand

Changes made through the interface or by command should keep the comments and the order of the
configuration file.

- **Why:** People who edit the file by hand should not lose their notes.
- **Check:** A comment in the file survives a change made by command.
