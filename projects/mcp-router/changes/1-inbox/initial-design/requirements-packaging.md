---
title: "MCP Router requirements: packaging and project rules"
description: Installation, supported platforms, configuration format and open-source rules.
status: draft
date: 2026-12-09
---

# Requirements: packaging and project rules

[TOC]

The router must be simple to install on a locked-down machine, and the project must stay generic:
whatever an organisation needs is expressed as configuration, never as code.

| Platform | Architectures | Tray icon | Kerberos proxy |
| --- | --- | --- | --- |
| Windows | x86_64 | Yes | Yes |
| macOS | arm64, x86_64 | Yes | Yes |
| Linux, including headless hosts | x86_64, aarch64 | Optional, later | No |

## Installation

### PKG-01 · Must · Installable with uv

The router shall be installed with `uv tool install` and run with `uvx`, from a public package
index or from a mirror of it.

- **Why:** One command, the same on every platform, and it works with the package mirrors that
  organisations already run.
- **Check:** On a clean machine of each platform, one command gives a working program.

### PKG-02 · Must · Prebuilt for every supported platform

A prebuilt package shall exist for each platform and architecture of the table above.

- **Why:** Building from source needs a toolchain that most machines do not have.
- **Check:** Installation on each target downloads a binary package and compiles nothing.

### PKG-03 · Must · Self-contained

The installation shall need no compiler and no additional runtime, and shall pull as few packages as
possible: one, ideally.

- **Why:** On a corporate network, every extra download is a possible certificate or mirror
  failure. A program that holds credentials should also have few dependencies to trust.
- **Check:** The number of packages installed is recorded and does not grow without a decision.

### PKG-11 · Should · Nothing is downloaded at first run

After installation, the router should work without downloading anything else.

- **Why:** A download at first run fails later, and in a less visible way, than a failed
  installation.
- **Check:** With the network cut after installation, every command that needs no service works
  on a hub.

### PKG-14 · Should · Fast start

A command should spend little time before it reaches the daemon; the proposed budget is 50 ms on a
current laptop.

- **Why:** Agents call the command line many times per task.
- **Check:** The measured start time is tracked in the test suite.

### PKG-13 · Could · Other channels

The router could also be distributed through system package managers and as a standalone download.

- **Why:** Not everyone has uv.
- **Check:** Each channel installs the same version.

## Platforms

### PKG-04 · Must · Native on each platform

The router shall run natively on Windows, with no Linux environment and no Unix shell, on macOS,
and on Linux, including headless hosts and Linux environments hosted on Windows.

- **Why:** Requiring a particular shell or subsystem excludes part of the users.
- **Check:** The test suite passes in a plain Windows console.

### PKG-10 · Should · Clean upgrades

The configuration should carry a version. After an upgrade, the daemon should restart cleanly, and
a command and a daemon of different versions should detect it and say what to do. So should a
satellite and a hub of incompatible versions.

- **Why:** A background process outlives the upgrade of the program that started it.
- **Check:** After an upgrade, the first command restarts the daemon or explains how. A satellite
  paired with a hub of an incompatible version says so at its first call.

## Configuration

### PKG-07 · Must · Configuration in YAML

The configuration shall be a YAML file with a documented structure, and a command shall validate
it and report errors with their location.

- **Why:** YAML is readable, reviewable and familiar. Validation catches mistakes before a call
  does.
- **Check:** A misspelt key is reported with its line.

### PKG-09 · Should · A schema for editors

The project should publish a JSON Schema of the configuration.

- **Why:** Editors then complete and check the file as it is typed.
- **Check:** The published schema accepts the documented examples and rejects a misspelt key.

### PKG-06 · Must · Organisation specifics are data

Everything specific to an organisation shall be expressed in the configuration or in a pack:
addresses, client identifiers, proxies, certificate files, policy and skills.

- **Why:** One build then serves everyone, and an organisation's settings can stay private.
- **Check:** A fictional organisation is fully set up in the test suite with a pack alone.

## Open-source rules

### PKG-05 · Must · Nothing specific in the project

The project shall be published under an open-source licence. Its code, defaults, documentation and
tests shall contain no address, identifier, host name or policy of a real organisation.

- **Why:** The project is public, and a hard-coded value is both a leak and a limit.
- **Check:** Examples use `example.com`; a review of each release confirms it.

### PKG-08 · Must · Corporate features are tested in public

The test suite shall exercise the corporate features against local doubles: an identity provider
with the browser and device flows, a proxy that requires authentication, a private certificate
authority, MCP servers over HTTP and stdio, a git server, an SSH server, and a web application with
a browser-only sign-in.

- **Why:** A public project cannot test against a real corporate network, and what is not tested
  stops working.
- **Check:** Each double is started by the test suite, and each `Must` of the network and sign-in
  themes has a test that uses one.

### PKG-12 · Could · Verifiable releases

Release packages could be signed and published with a list of their components.

- **Why:** Users of a credential holder want to verify what they install.
- **Check:** The signature of a downloaded package verifies against the published key.
