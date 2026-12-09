---
title: "MCP Router requirements: network"
description: Certificates, proxies, Kerberos and per-host routing for the router's connections.
status: draft
date: 2026-12-09
---

# Requirements: network

[TOC]

The router must reach its upstream servers from a home network and from a corporate one, with
configuration only. The design is deliberately simple: the operating system's certificates, one
default proxy, and an exception per host when a service is reachable through one proxy only.

With several machines, these are the settings of the hub, which makes every call. A satellite
only needs to reach its hub over SSH (`REM-04`).

```mermaid
flowchart TD
    A["Request to host H"] --> B{"A route rule matches H?"}
    B -- yes --> C["Use the rule: a named proxy, or direct"]
    B -- no --> D{"Default proxy mode"}
    D -- system --> E["Operating system proxy settings"]
    D -- manual --> F["Host and port from the configuration"]
    D -- env --> G["HTTPS_PROXY and NO_PROXY"]
    D -- none --> H["Direct connection"]
    C --> I["TLS verified against the system trust store"]
    E --> I
    F --> I
    G --> I
    H --> I
```

What each platform supports:

| Platform | Default proxy source | Kerberos to the proxy | Trust store |
| --- | --- | --- | --- |
| Windows | System settings, automatic configuration included | Yes, with the user's session | Windows certificate store |
| macOS | System settings, automatic configuration included | Yes, with the user's ticket | Keychain |
| Linux | Configuration, or `HTTPS_PROXY` | No | Distribution's certificate store |

## Certificates

### NET-01 · Must · The system trust store is the default

The router shall verify TLS certificates against the operating system's trust store on every
platform, and shall not ship its own list of certificate authorities.

- **Why:** Organisations install their own authorities in the system store. Using it makes them
  work with no configuration; a bundled list would reject them.
- **Check:** A server whose certificate is signed by an authority present only in the system store
  is reached with an empty configuration.

### NET-02 · Must · Extra authorities are additive

The configuration shall accept additional certificate authority files, used in addition to the
system store.

- **Why:** Some hosts cannot change their system store.
- **Check:** With an extra file, both that authority and the system ones are trusted.

### NET-03 · Must · Verification cannot be turned off

The router shall offer no option, global or per connector, to skip certificate verification.

- **Why:** The router carries credentials. An option to skip verification ends up enabled and
  forgotten.
- **Check:** No setting, flag or environment variable makes a connection to a server with an
  untrusted certificate succeed.

## Proxy

### NET-04 · Must · One default proxy

One proxy setting shall apply to every connector, sign-in request and skill fetch made by the
router, unless a route rule says otherwise.

- **Why:** Most users have one proxy. One setting is enough for them.
- **Check:** With only the default set, all outbound requests use it.

### NET-05 · Must · System proxy on Windows and macOS

On Windows and macOS, the default mode shall follow the operating system's proxy settings,
including automatic proxy configuration.

- **Why:** These settings are managed centrally and change with the network the machine is on.
- **Check:** Changing the system setting changes the router's route without a restart of the
  machine.

### NET-06 · Must · Kerberos to the proxy on Windows and macOS

On Windows and macOS, the router shall authenticate to a proxy with Kerberos (the Negotiate
scheme), using the session of the signed-in user. It shall neither ask for nor store a password.

- **Why:** Corporate proxies commonly require it, and without it nothing is reachable.
- **Check:** Through a proxy that requires Negotiate, a call succeeds for a user with a valid
  session and no proxy credential in the configuration.

### NET-07 · Must · Explicit or environment proxy on Linux

On Linux, the proxy shall come from a host and port in the configuration, or from the
`HTTPS_PROXY`, `HTTP_PROXY` and `NO_PROXY` variables.

- **Why:** Linux hosts have no single system proxy setting, and these two sources are the
  convention.
- **Check:** Each source, alone, routes the requests as stated.

### NET-15 · Could · Proxy with a user name and password

The router could authenticate to a proxy with a user name and a password kept in the credential
store.

- **Why:** Some proxies use basic authentication.
- **Check:** The password is not in the configuration file.

## Routes

### NET-08 · Must · A route per host

A route rule shall send requests for a host, or a host pattern, through a named proxy or directly.
A rule shall win over the default proxy and over `NO_PROXY`. A connector may name a proxy; this is
shorthand for a rule on the connector's own host.

- **Why:** Some services are reachable through one proxy only, and a broad `NO_PROXY` entry can
  cover a host that does need a proxy. The connector's server and its identity provider may also
  need different routes.
- **Check:** With a rule for one host, that host uses the named proxy and every other host uses the
  default.

### NET-09 · Should · Named proxies

Proxies should be defined once, by name, and referred to by route rules.

- **Why:** An address repeated in several rules drifts.
- **Check:** Changing a named proxy's address changes every rule that uses it.

### NET-14 · Could · Route through a satellite

A route could send a host's traffic through the link, so that the connection leaves from a named
satellite while TLS still ends on the hub.

- **Why:** A service is sometimes reachable from one machine only, which is not the hub. Version 1
  answers the common case by placing the hub where the access is (`REM-13`); such a route would
  cover the rest and keep the credentials on the hub.
- **Check:** A call succeeds through the satellite while the hub has no direct route.

## Child processes

### NET-10 · Should · A forwarding proxy for child processes

The router should run a small forwarding proxy on the loopback interface that applies the route
rules and the proxy authentication, and give its address to the MCP servers it starts. A server
started on a calling machine (`REM-23`) is outside this rule: it uses the settings of its own
machine.

- **Why:** A child process only reads `HTTPS_PROXY`. It cannot follow per-host rules or use
  Kerberos by itself.
- **Check:** A child process with no proxy logic of its own reaches a host that needs a Kerberos
  proxy.

## Diagnosis

### NET-11 · Must · Settings do not depend on the starting shell

The network settings shall come from the configuration and the operating system. Environment
variables shall be read only in the environment mode, and the values in use shall be visible.

- **Why:** A daemon started by a tray icon, a service manager or an agent's shell inherits three
  different environments. The behaviour must not change with who started it.
- **Check:** The route chosen for a host is the same whichever way the daemon was started.

### NET-12 · Must · Diagnosis by stage

A `doctor` command shall test each connector and report the first stage that fails: name
resolution, proxy connection, proxy authentication, TLS, HTTP, MCP initialisation, sign-in. On a
satellite, it shall first test the link to the hub. It shall print no secret and no proxy
credential.

- **Why:** On a corporate network, "connection failed" hides seven different causes with seven
  different fixes.
- **Check:** For each stage, an induced failure is reported at that stage.

### NET-13 · Should · Network errors are not sign-in errors

Unreachable hosts, proxy refusals and gateway errors should be reported as network errors, with
bounded retries, and should never start a sign-in.

- **Why:** Asking the user to sign in again when the network is down wastes their time and hides
  the cause.
- **Check:** With the network cut, a call returns a network error and opens no browser.
