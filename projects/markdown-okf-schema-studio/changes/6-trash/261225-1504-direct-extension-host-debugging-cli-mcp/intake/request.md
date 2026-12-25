# Direct Extension Host debugging through CLI and MCP

Origin: verbal request from the owner, 2026-12-08. No tracker issue.
Status: intake only; no product implementation authorized.

## Problem

Reproducing the source/Studio navigation bug through desktop accessibility
automation was slow and repeatedly interrupted. The owner previously had a fast
VS Code development workflow without Computer Use and requests an update to the
project's available debugging tools and agent guidance.

The project already has an Extension Host launch configuration,
`@vscode/test-electron`, integration tests using the VS Code API, and a
CDP-based exploratory QA helper. The generic agent `runTests` tool did not
discover the requested integration test; that is not evidence that the project
cannot run Extension Host tests.

## Requested outcome

- Document and make discoverable the supported CLI and MCP routes for developing
  and debugging Studio. Identify the exact tool, prerequisites, invocation and
  limits; do not treat all tools named "VS Code debugger" as equivalent.
- Prefer a focused programmatic Extension Host reproduction for file opening,
  commands, editor groups, editor types and document state. Reuse the existing
  runner and test helpers instead of starting with desktop click automation.
- Explain native debugger launch/attach, breakpoints and expression evaluation.
  Distinguish the extension's Node debugger (`--inspect-extensions` or
  `--inspect-brk-extensions`) from renderer/webview debugging.
- Assess a concrete MCP debugger bridge and document how to expose its tools to
  the agent harness when supported. Do not silently install a third-party
  extension or claim that a documented MCP server is available in every session.
- Explain when rendered-page validation still needs webview/browser automation
  or Computer Use; an API-level reproduction must not be presented as a click,
  layout or scroll test.
- Use isolated fixture workspaces and profiles, bounded runs, actionable errors,
  process ownership, loopback-only debugger endpoints and retained evidence.
  Do not disturb the owner's normal editor or expose credentials.

## Acceptance evidence

1. A fresh agent can select and run the documented targeted debugging route
   without discovering commands through desktop menus.
2. CLI and MCP availability checks distinguish missing tools, missing test
   discovery and actual test failures.
3. Demonstrate the source/Studio split-and-navigation reproduction using direct
   VS Code APIs; retain editor-group snapshots, extension/VS Code versions,
   command and wall-clock duration.
4. Document a verified debugger workflow and the selected MCP setup, or explicitly
   record why MCP is unsupported or deferred. Installing or configuring a bridge
   remains a separate approved execution step.
5. Update the project's relevant contributor and agent instructions to point to
   the verified commands. No linked-navigation feature change belongs to this CR.

## Initial feasibility evidence

The already installed `@vscode/test-electron` library was invoked from a small
CR-local Node CLI probe, without adding `@vscode/test-cli` or installing an MCP
extension. It launched the local VS Code `1.149.0` with Studio `1.15.1` in an
isolated profile and synthetic workspace, and reproduced the native split and
both focus-dependent navigation failures.

The scenario took 3499 ms; host launch, scenario and exit took 5410 ms. The host
closed and its temporary profile/workspace were cleaned up. This demonstrates
that a focused API route is feasible without desktop click automation; it is
not a completed tooling update or a validated MCP setup.

See the [reproduction and invocation](../../source-studio-split-and-linked-navigation/intake/request.md)
and [structured snapshots](../../source-studio-split-and-linked-navigation/work/host-probe-result.json).

Availability during this session: `code` and the project's test-electron library
were present; `vscode-test` was not on PATH or in the project's package binaries,
and no debugger MCP tools were exposed to the agent.

## References

- [Microsoft: testing extensions and custom runners](https://code.visualstudio.com/api/working-with-extensions/testing-extension).
- [Microsoft: debugging an extension](https://code.visualstudio.com/api/get-started/your-first-extension#debugging-the-extension).
- [VS Code CLI inspector flags](https://github.com/microsoft/vscode/blob/main/cli/src/commands/args.rs).
- [Example third-party debugger MCP bridge](https://github.com/fyuuki0jp/vscode-debugger-mcp)
  documents session control, breakpoints and expression evaluation. Its README
  was reviewed, not its implementation; it has not been installed or selected.
- [Navigation bug intake](../../source-studio-split-and-linked-navigation/intake/request.md).

The exact tooling from the owner's previous harness has not been identified.
