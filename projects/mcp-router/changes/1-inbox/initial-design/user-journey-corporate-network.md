---
title: "MCP Router journey: behind a corporate proxy"
description: Making two services work on a corporate network, one of them through a second proxy.
status: draft
date: 2026-12-09
---

# Journey: behind a corporate proxy

Ada's desktop is on a corporate network. Outbound traffic goes through an authenticating proxy,
and the services use certificates signed by the organisation's own authority. The issue
tracker works at once. The server of the requirements tool is in a lab network that only a second
proxy can reach.

:::{note} This is an illustration
The commands, keys and JSON shapes follow [spec.md](spec.md) and are proposals. The two
services stand for any services that have an MCP server, and every address is an example.
:::

```svg
<svg viewBox="0 0 760 236" width="760" role="img" aria-label="The router reaches the tracker server through the default proxy taken from the system. The default proxy cannot reach the reqtool server. A route sends that one host through the lab proxy.">
  <rect x="20" y="86" width="150" height="60" rx="8" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/>
  <text x="95" y="112" text-anchor="middle" fill="var(--accent)" font-size="13">Router daemon</text>
  <text x="95" y="130" text-anchor="middle" fill="var(--muted)" font-size="11">system certificates</text>

  <rect x="300" y="24" width="170" height="56" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <text x="385" y="48" text-anchor="middle" fill="var(--text)" font-size="13">Default proxy</text>
  <text x="385" y="66" text-anchor="middle" fill="var(--muted)" font-size="11">from the system, Kerberos</text>
  <rect x="300" y="152" width="170" height="56" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <text x="385" y="176" text-anchor="middle" fill="var(--text)" font-size="13">Lab proxy</text>
  <text x="385" y="194" text-anchor="middle" fill="var(--muted)" font-size="11">named in the configuration</text>

  <rect x="580" y="24" width="170" height="56" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <text x="665" y="48" text-anchor="middle" fill="var(--text)" font-size="13">Tracker MCP server</text>
  <text x="665" y="66" text-anchor="middle" fill="var(--muted)" font-size="11">office network</text>
  <rect x="580" y="152" width="170" height="56" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <text x="665" y="176" text-anchor="middle" fill="var(--text)" font-size="13">Reqtool MCP server</text>
  <text x="665" y="194" text-anchor="middle" fill="var(--muted)" font-size="11">lab network</text>

  <line x1="170" y1="104" x2="293" y2="56" stroke="var(--green)" stroke-width="2"/>
  <polygon points="300,53 291,52 294,60" fill="var(--green)"/>
  <line x1="470" y1="52" x2="572" y2="52" stroke="var(--green)" stroke-width="2"/>
  <polygon points="580,52 572,48 572,56" fill="var(--green)"/>

  <line x1="470" y1="70" x2="574" y2="150" stroke="var(--red)" stroke-width="2" stroke-dasharray="5 4"/>
  <text x="536" y="104" fill="var(--red)" font-size="12">no route</text>

  <line x1="170" y1="128" x2="293" y2="176" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="300,179 294,172 291,180" fill="var(--accent)"/>
  <line x1="470" y1="180" x2="572" y2="180" stroke="var(--accent)" stroke-width="2"/>
  <polygon points="580,180 572,176 572,184" fill="var(--accent)"/>
  <text x="205" y="192" text-anchor="middle" fill="var(--accent)" font-size="12">route for one host</text>
</svg>
```

## 1. Nothing to set for the first service

Ada adds the tracker connector as in [the first journey](user-journey-first-setup.md), and it works.
The router took the proxy from the system's settings, authenticated to it with her session, and
checked the server's certificate against the system's trust store, where the organisation's
authority is already installed. No environment variable, no certificate file.

## 2. The second service fails, and the router says where

```svg
<svg viewBox="0 0 760 234" width="760" role="img" aria-label="Terminal: doctor for reqtool. Name resolution passes, the proxy connection fails because the default proxy cannot reach the host, and the later stages are not tested.">
  <rect x="1" y="1" width="758" height="232" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router doctor reqtool</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">https://reqtool-mcp.example.com/mcp</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">1 name resolution</tspan></text>
  <text x="196" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="246.4" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">left to the proxy</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">2 proxy connection</tspan></text>
  <text x="196" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--red)">FAIL</tspan></text>
  <text x="246.4" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">proxy.example.com:3128 could not reach this host (502)</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 proxy authentication</tspan></text>
  <text x="196" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">4 TLS</tspan></text>
  <text x="196" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">5 HTTP</tspan></text>
  <text x="196" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">6 MCP initialisation</tspan></text>
  <text x="196" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">7 sign-in</tspan></text>
  <text x="196" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">-</tspan></text>
  <text x="16" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--orange)">hint</tspan></text>
  <text x="66.4" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">the default proxy does not serve this host. Does it need another proxy? Add a route.</tspan></text>
</svg>
```

The diagnosis stops at the first stage that fails. It is a network problem, so the router did not
ask Ada to sign in again, and an <!-- COMMENT:t_a9c3ad46:start -->agent that calls this connector<!-- COMMENT:t_a9c3ad46:end --> gets the same answer:

<!-- COMMENT:t_a9c3ad46:thread
<comment id="c_57c2a113" name="az02065" date="2026-12-10T09:10:17.178Z">
how does the agent calls? with a special parameter?
</comment>
-->

```json
{
  "error": {
    "code": "network_error",
    "stage": "network",
    "message": "proxy.example.com:3128 could not reach reqtool-mcp.example.com (502).",
    "next": {
      "hint": "This is not a sign-in problem. Run: mcp-router doctor reqtool",
      "failed_at": "proxy connection"
    }
  }
}
```

## 3. A route for that one host

Ada names the second proxy once, and tells the connector to use it:

```yaml
network:
  proxy:
    mode: system
    auth: negotiate
  proxies:
    lab:
      url: http://lab-proxy.example.com:8080

connectors:
  reqtool:
    url: https://reqtool-mcp.example.com/mcp
    proxy: lab
```

The same change by command, for a host with no editor at hand:

```console
$ mcp-router config set network.proxies.lab.url http://lab-proxy.example.com:8080
$ mcp-router config set connectors.reqtool.proxy lab
```

Every other host keeps using the default proxy. The rule wins over the system's settings and over
`NO_PROXY`.

## 4. Check again

```svg
<svg viewBox="0 0 760 234" width="760" role="img" aria-label="Terminal: doctor for reqtool after the change. All seven stages pass, through the lab proxy given by the route.">
  <rect x="1" y="1" width="758" height="232" rx="8" fill="var(--surface)" stroke="var(--border)"/>
  <circle cx="18" cy="16" r="5" fill="var(--red)"/>
  <circle cx="34" cy="16" r="5" fill="var(--orange)"/>
  <circle cx="50" cy="16" r="5" fill="var(--green)"/>
  <text x="380" y="20" text-anchor="middle" fill="var(--muted)" font-size="11">ada@laptop</text>
  <line x1="1" y1="31" x2="759" y2="31" stroke="var(--border)"/>
  <text x="16" y="52" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">$ </tspan><tspan fill="var(--text)">mcp-router doctor reqtool</tspan></text>
  <text x="16" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="70" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">https://reqtool-mcp.example.com/mcp</tspan></text>
  <text x="16" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">1 name resolution</tspan></text>
  <text x="196" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="88" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">left to the proxy</tspan></text>
  <text x="16" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">2 proxy connection</tspan></text>
  <text x="196" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="106" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">lab-proxy.example.com:8080, from the route for this host</tspan></text>
  <text x="16" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">3 proxy authentication</tspan></text>
  <text x="196" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="124" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">Negotiate, with your session</tspan></text>
  <text x="16" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">4 TLS</tspan></text>
  <text x="196" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="142" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">system trust store, issuer: Example Root CA</tspan></text>
  <text x="16" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">5 HTTP</tspan></text>
  <text x="196" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="160" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">200</tspan></text>
  <text x="16" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">6 MCP initialisation</tspan></text>
  <text x="196" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="178" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">the server answers</tspan></text>
  <text x="16" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">7 sign-in</tspan></text>
  <text x="196" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ok</tspan></text>
  <text x="232" y="196" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--muted)">ada@example.com, 45 tools</tspan></text>
  <text x="16" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--text)">reqtool</tspan></text>
  <text x="88" y="214" xml:space="preserve" font-family="monospace" font-size="12"><tspan fill="var(--green)">ready</tspan></text>
</svg>
```

## When the desktop cannot reach a service at all

Some services are out of reach of the desktop whatever the proxy, while a Linux host that Ada
uses can reach them. The hub then goes on that host, and the desktop becomes one of its
satellites:

```console
$ mcp-router hub join --ssh devbox.example.com --name laptop --admin --replace
```

Ada first copied her configuration file to `devbox`. `--replace` signs the desktop out and sets
its own file aside, and she signs in again once, for the hub. Every call now leaves from `devbox`,
with the network settings of `devbox`. The desktop only needs SSH, and Ada still signs in from the
desktop's browser (see [the journey with several machines](user-journey-remote-host.md)).

## On a Linux host

When the hub is a Linux host, the network settings are those of that host. There is no Kerberos
to the proxy on Linux: the proxy is given explicitly, or read from the environment.

::::{tab-set}
:::{tab-item} Proxy from the configuration
```yaml
network:
  proxy:
    mode: manual
    url: http://proxy.example.com:3128
```
:::
:::{tab-item} Proxy from the environment
```yaml
network:
  proxy:
    mode: env        # reads HTTPS_PROXY and NO_PROXY
```
:::
:::{tab-item} An authority missing from the system store
The system's store stays the base; the file is added to it. There is no option to turn the
verification off.

```yaml
network:
  tls:
    extra_ca:
      - /etc/ssl/local/example-root-ca.pem
```
:::
::::

## Requirements shown

| Step | Requirements |
| --- | --- |
| 1. Nothing to set | `NET-01`, `NET-04`, `NET-05`, `NET-06`, `NET-11` |
| 2. The failure is located | `NET-12`, `NET-13`, `SEC-07` |
| 3. A route for one host | `NET-08`, `NET-09`, `UI-01` |
| 4. Check again | `NET-12`, `CON-10` |
| The desktop cannot reach a service | `REM-13`, `REM-22` |
| On a Linux host | `NET-07`, `NET-02`, `NET-03` |
