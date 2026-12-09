---
title: "MCP Router requirements: agent interface"
description: What an agent sees of the router, through the command line and the MCP endpoint.
status: draft
date: 2026-12-09
---

# Requirements: agent interface

[TOC]

This theme covers what the agent sees. The goal is a constant, small interface: the agent finds a
tool, reads its schema, then executes it. The cost in context does not depend on how many MCP
servers are configured.

The MCP endpoint exposes five meta-tools. The command line offers the same operations.

| Meta-tool | Purpose | Returns |
| --- | --- | --- |
| `search` | Find tools and skills by text | Names with a one-line summary each |
| `describe` | Read one tool | Its description and input schema |
| `execute` | Run a read-only tool | The tool's result |
| `execute_write` | Run a tool that may change something | The tool's result, after the policy check |
| `skill` | Load a skill, for hosts without skill support | The skill text or one of its files |

## One interface

### AGT-01 · Must · One command-line program

The router shall expose every configured connector through a single command-line program.

- **Why:** An agent that can run shell commands needs no MCP configuration at all, and the commands
  compose with pipes and files.
- **Check:** With three connectors configured, every tool of each can be listed, described and
  called with the one program.

### AGT-02 · Must · One MCP endpoint with a fixed set of tools

The router shall offer a single MCP endpoint whose tool list has the same entries whatever the
number of connectors.

- **Why:** The context cost of the router must be constant.
- **Check:** `tools/list` returns the same names with one connector and with ten.

### AGT-03 · Must · Upstream tools are not listed

The MCP endpoint shall not include upstream tool definitions in its tool list.

- **Why:** Listing them would bring back the context cost the router exists to remove.
- **Check:** No upstream tool name appears in `tools/list`.

### AGT-08 · Must · Same capabilities on both interfaces

Every operation available through the MCP endpoint shall be available through the command line with
the same name and the same result, and the reverse.

- **Why:** An agent, or a person debugging it, can switch interface without relearning.
- **Check:** For each meta-tool there is a command of the same name whose JSON output equals the
  meta-tool's result.

### AGT-12 · Should · Endpoint over stdio and over local HTTP

The MCP endpoint should be reachable over stdio and over HTTP on the loopback interface.

- **Why:** Agent hosts differ in the transports they accept and in which one supports skills.
- **Check:** The same session works over both transports.

## Finding and calling tools

### AGT-15 · Must · The endpoint explains how to use it

The MCP endpoint shall provide short instructions that describe the search, describe and execute
sequence and list the connectors that the caller may use, with one line each.

- **Why:** An agent uses only what it knows exists. Without this index it never searches.
- **Check:** The instructions name every enabled connector and stay under a fixed size limit.

### AGT-04 · Must · Search

The router shall search tools by name and description, across all connectors or one, and return for
each match its qualified name, a one-line summary and whether it is read-only. The same search
shall return the matching skills, with their name and description. The number of results shall be
bounded.

- **Why:** Search replaces the tool list. Its results must be cheap to read.
- **Check:** A query returns at most the requested number of matches, and no input schema.

### AGT-05 · Must · Describe

The router shall return the full description and input schema of one named tool.

- **Why:** The agent pays for a schema only when it intends to call the tool.
- **Check:** The schema returned equals the one the upstream server publishes.

### AGT-06 · Must · Execution with validation

The router shall accept a tool name and a JSON object of arguments, validate the arguments against
the tool's schema before contacting the upstream server, and name the invalid field when validation
fails.

- **Why:** The agent host cannot validate a tool it never saw. Precise errors let the agent correct
  itself in one step.
- **Check:** A call with a missing required field fails without any upstream request, and the error
  names the field.

### AGT-07 · Must · Reads and writes are separate operations

The router shall offer one operation that runs only read-only tools and another for all other
tools, as two meta-tools on the MCP endpoint and as two commands on the command line. The read
operation shall refuse a tool that is not classified as read-only.

- **Why:** Agent hosts approve tool calls per tool name, and shell commands by their first words.
  Two names let a host approve reads once and still prompt for writes, on both interfaces.
- **Check:** Calling a write tool through the read operation fails with an error that names the
  right operation, through the meta-tool and through the command.

### AGT-10 · Should · No clash between connector names and commands

Commands should use explicit verbs, so that a connector can have any name.

- **Why:** A connector named like a command would otherwise hide one or the other.
- **Check:** A connector named `search` can be listed and called.

## Results

### AGT-09 · Must · Machine-readable output

The commands that find and run tools and read skills shall print results as JSON on standard
output, diagnostics on standard error, and return a documented exit code per error class. Every
other command shall print the same JSON with a `--json` option, and may print a form made for a
person without it.

- **Why:** Agents and scripts parse the output; a mixed stream breaks them. A person who types
  `status` or `doctor` wants to read the answer.
- **Check:** Standard output of search, describe, execute, execute-write and skill parses as JSON,
  on success and on failure; so does the output of every other command with `--json`.

### AGT-14 · Should · Results pass through unchanged

Text and structured results should be returned as the upstream server sent them. Images and other
binary content should be saved to a file on the machine where the agent runs (`REM-07`), with the
path returned.

- **Why:** The router adds routing, not interpretation. Binary content has no place in a context.
- **Check:** A structured result is byte-identical to the upstream one after JSON parsing.

### AGT-11 · Should · Large results are bounded

A result above a configured size should be saved to a file on the machine where the agent runs
(`REM-07`), and the call should return the path, the size and the beginning of the content.

- **Why:** One oversized result can fill a context.
- **Check:** A result above the limit returns a path and a preview, not the full content.

### AGT-13 · Could · Flags generated from the schema

The command line could accept per-argument flags and print per-tool help generated from the input
schema, in addition to a JSON object.

- **Why:** Flags are easier for a person; JSON remains the reference for agents.
- **Check:** `--help` on a tool lists its arguments with types and required marks.
