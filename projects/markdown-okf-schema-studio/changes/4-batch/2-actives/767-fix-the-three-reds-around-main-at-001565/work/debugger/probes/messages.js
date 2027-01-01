// Probe for CR-767 red 1: logs what the host receives from the page, and the render it holds then.
// Preloaded with --require before held-click.js; STUDIO_ROOT is the worktree. Writes nothing.
"use strict";
const path = require("node:path");
const { PreviewManager } = require(path.join(process.env.STUDIO_ROOT, "out", "src", "session", "previewManager.js"));
const start = Date.now();
const original = PreviewManager.prototype.handlePageMessage;
PreviewManager.prototype.handlePageMessage = function handlePageMessage(session, value) {
  if (value && (value.type === "previewEditSave" || value.type === "previewLink")) {
    const stage = session.stage;
    process.stdout.write(`  +${Date.now() - start} ms host got ${value.type}: message revision ${String(value.revision).slice(-12)} request ${value.requestId}; `
      + `stage revision ${String(stage?.activeDocumentRevision).slice(-12)} request ${stage?.requestId}; accepted by the gate: ${this.matchesCurrent(session, value)}\n`);
  }
  return original.call(this, session, value);
};
