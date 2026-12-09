---
title: "MCP Router requirements: sign-in and secrets"
description: Authentication methods toward upstream servers and the storage of secrets.
status: draft
date: 2026-12-09
---

# Requirements: sign-in and secrets

[TOC]

The router signs in to each upstream server on the user's behalf. Enterprise single sign-on is the
main case and gets the strictest treatment. Simple methods, such as basic authentication, are
supported for servers that use them. For a web application that offers nothing else, a browser
session can be reused.

```mermaid
flowchart TD
    A["A connector needs sign-in"] --> B{"Is this machine the hub?"}
    B -- no --> C["Ask the hub: every sign-in belongs to it"]
    C --> D
    B -- yes --> D{"Is a machine with a browser connected: the hub, or a satellite?"}
    D -- yes --> E["Authorization code with PKCE, in the browser where the user asks for it"]
    E --> J["The hub exchanges the code and keeps the tokens"]
    D -- no --> F{"Device flow allowed by policy?"}
    F -- yes --> G["Device flow: show the address and code, finish on any device"]
    F -- no --> H["The sign-in stays pending until a machine with a browser connects"]
```

With several machines, everything in this document happens on the hub: a satellite signs in to
nothing and stores no secret (`REM-02`).

## Methods

### AUT-01 · Must · OAuth in the system browser

The router shall sign in with the OAuth authorization code flow with PKCE, in the user's default
browser, with a redirect to the loopback interface.

- **Why:** The system browser applies the organisation's sign-in policy as it is: hardware keys,
  device checks and existing sessions. An embedded browser would bypass or break them.
- **Check:** Sign-in completes in the default browser, and no password is ever typed into the
  router.

### AUT-02 · Must · Device flow for machines without a browser

The router shall sign in with the OAuth device authorization flow: it shows an address and a code,
and the user completes the sign-in on any device.

- **Why:** A headless host has no browser.
- **Check:** Sign-in on a host with no display succeeds from a phone or another computer.

### AUT-03 · Must · The flow is chosen automatically and can be restricted

The router shall choose the browser flow when a browser is available, on the hub or on a connected
satellite (`REM-19`), and the device flow otherwise. A policy shall be able to forbid the device
flow.

- **Why:** The device flow asks the user to enter a code on a page opened elsewhere, which is what
  phishing imitates. It should be the exception, and an organisation may refuse it.
- **Check:** With the device flow forbidden, a hub with no browser and no such satellite reports
  the refusal and the alternatives, and starts no device flow.

### AUT-04 · Must · Basic authentication

The router shall authenticate to a server with a user name and a password.

- **Why:** Some servers support nothing else.
- **Check:** A connector with basic authentication calls tools; the password is not in the file.

### AUT-05 · Must · Static token or header

The router shall authenticate with a fixed bearer token or a custom header, and shall support
servers that need no authentication.

- **Why:** Personal access tokens and API keys are common.
- **Check:** The header is sent on every request to that connector, and to no other host.

### AUT-13 · Should · Discovery and registration

The router should discover the authorization server from the MCP server's metadata, register
itself dynamically when the server allows it, and accept a pre-registered client identifier from
the configuration.

- **Why:** Most connectors then need only an address; enterprise identity providers usually need a
  pre-registered client.
- **Check:** A server that publishes its metadata is configured with its address alone.

### AUT-16 · Should · Browser session capture

The router should sign in to a web application through a browser window and reuse the resulting
session, for applications that offer no token-based access. The method shall be off by default and
enabled per connector, and a policy shall be able to forbid it.

- **Why:** Some applications sit behind a browser-only single sign-on. A session is a broader
  credential than a token, so using one must be a visible choice.
- **Check:** With no connector that uses it, no browser is ever started. With the policy that
  forbids it, such a connector is refused, and the error gives the reason.

### AUT-18 · Should · Session capture uses a browser already installed

Session capture should drive a browser already installed on the machine, in a profile of its own,
separate from the user's browsing profile. The router shall bundle no browser and download none.
When the hub has no browser, the capture should take place on a connected satellite that has one,
which passes the cookies to the hub and keeps none.

- **Why:** A bundled browser is a large download that fails behind a proxy. A separate profile
  keeps the router away from the user's other sessions.
- **Check:** After a capture, nothing was downloaded and the user's own profile is untouched.

### AUT-19 · Should · A captured session is bound to its application

The router should keep only the cookies named for the connector, store them as one secret, and
send them only to the hosts declared for that connector. When the session expires, the connector
shall move to the needs sign-in state.

- **Why:** A session cookie carries the user's full rights in the application. It must not travel
  further than the application it belongs to.
- **Check:** A request of the connector to another host carries no cookie, and an expired session
  gives the sign-in-required result of `AUT-12`.

### AUT-17 · Could · Sender-constrained tokens

The router could bind tokens to a key it holds (DPoP) when the identity provider supports it.

- **Why:** A stolen token is then useless without the key.
- **Check:** A token replayed without the proof is refused by the server.

## Secrets

### AUT-06 · Must · Secrets are in the operating system's credential store

Refresh tokens, passwords, static tokens and captured sessions shall be stored in the platform
credential store. The configuration file shall hold references only.

- **Why:** The file can then be shared, reviewed and synchronised without leaking anything.
- **Check:** A search for the secret value in the router's files finds nothing.

### AUT-07 · Must · Hosts without a credential store

On a host with no usable credential store, the router shall not fall back silently. It shall use
an encrypted file, readable by the user only, when the user enabled it by an explicit option. The
status shall show which store is in use, with a warning about the limits of the file.

- **Why:** An encrypted file whose key sits on the same disk protects against the other accounts of
  the host, not against its administrator. The user must choose it knowingly. A hub is often such
  a host; a satellite stores no credential and is not concerned.
- **Check:** Without the option, storing a secret on such a host fails and names the alternatives.

### AUT-08 · Must · Tokens never leave the daemon

No token, password or session cookie shall appear in a tool result, a command output, a log, an
error message, or the answer to a call forwarded from a satellite. The hub shall send no secret to
another machine (`REM-02`).

- **Why:** Whatever reaches an agent's context can leak through transcripts or prompt injection.
- **Check:** A test that greps every output and log for known secret values finds none.

## Token handling

### AUT-09 · Must · A token is bound to its connector

The router shall request each token for the connector's own resource, check the issuer and the
audience of what it receives, and never send a token to a host other than the one it was issued
for.

- **Why:** A token sent to the wrong server gives that server the user's access elsewhere.
- **Check:** A redirect to another host does not carry the authorization header.

### AUT-10 · Must · Refresh happens in one place

One daemon alone, the hub's when there are several machines, shall refresh tokens, one refresh at
a time per session, and shall support refresh token rotation. When refresh fails, the connector
shall move to the needs sign-in state.

- **Why:** Two concurrent refreshes with rotation invalidate each other.
- **Check:** Fifty parallel calls with an expired token cause one refresh.

### AUT-11 · Must · One sign-in per identity provider

Connectors that share an identity provider and a client shall share one sign-in, while each keeps
its own access token for its own resource.

- **Why:** The user should not sign in twice to the same provider for two services.
- **Check:** After signing in for one connector, a second connector of the same provider works
  without a new prompt.

### AUT-12 · Must · Expired sign-in is reported, never hidden

When a call needs a sign-in, the router shall return at once a structured result that says so and
gives the next step: the address to open and, for the device flow, the code. It shall also notify
the user through the tray icon of every connected machine that has one.

- **Why:** A call that hangs waiting for a browser nobody is watching blocks the agent. A clear
  result lets the agent tell the user what to do.
- **Check:** With an expired session, the call returns within a few seconds with the next step.

### AUT-14 · Should · Sign-out revokes

Signing out should revoke the tokens at the identity provider when it offers revocation, and
delete the local secrets in every case.

- **Why:** Deleting a local copy does not end the session on the server.
- **Check:** A refresh token saved before sign-out is refused afterwards.

### AUT-15 · Should · Status without secrets

The router should show, per connector, whether the user is signed in, as whom, and until when.

- **Why:** Most authentication problems are diagnosed by knowing which account is in use.
- **Check:** The status shows the account name and the expiry, and no token.
