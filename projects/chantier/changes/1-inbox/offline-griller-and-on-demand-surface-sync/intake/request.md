# Offline grilling and on-demand surface publication

Origin: verbal request from the owner, 2026-12-08. No tracker issue.

## Problem

A Griller currently stops when neither the surface backend nor its watcher is
running. During a Markdown OKF-Schema Studio bug-reporting session, `chantier seat`
reported `writer: not running: writes to the surface are refused`, and the Griller
would not record the report or continue the grill.

Filing and refining a change request should not require a running board, a backend
connection, a watcher, or a Chief of Staff session.

## Requested behaviour

- Allow a Griller to start and work offline, without connecting to the backend or
  starting a watcher or server.
- In offline mode, write ordinary Markdown files directly into the project's
  existing change-request folders, respecting Chantier's naming and document
  conventions. Keep intake and interview answers durable rather than only in chat.
- Preserve the same request when returning online: no manual import, duplicate
  request, or separate offline format.
- Provide publication after local recording: either the Griller publishes
  autonomously through a supported Chantier workflow, or it invokes an explicit
  synchronization command.
- Reuse an existing writer/watcher synchronization command if it meets this need;
  otherwise add one. Publication must also be possible when no persistent watcher
  or backend is running, without asking the owner to start a Chief of Staff.
- Distinguish an offline/local save from successful remote publication. If the
  network or forge is unavailable, preserve the files, report publication as
  pending, and allow a later retry without blocking further grilling.

## Acceptance examples

1. With the backend and watcher stopped, a Griller records a new inbox request and
   subsequent interview answers in the normal Markdown layout.
2. The Griller does not stop merely because the surface writer is absent.
3. With the network available but no running watcher/backend, the supported
   publication workflow publishes the local request without manual Git commands
   or a persistent service prerequisite.
4. With the network unavailable, the request remains readable locally and is
   explicitly reported as unpublished; a later synchronization publishes it.
5. If a writer is already running, publication coordinates with it rather than
   creating competing Git writers. Existing uncommitted work is preserved;
   conflicts are surfaced, never silently overwritten or force-pushed.

## Scope and open decisions

This is an inbox request, not approval to implement or change the current
publication rules. It covers the Griller's offline workflow, the instructions
that currently prohibit it, and the supported publication/synchronization path.
It does not request an offline board or offline batch execution.

The project's own grill should settle whether publication happens automatically
at a checkpoint or through an explicit Griller-invoked command, and how existing
`chantier sync now` behaviour should evolve when no service is running.
