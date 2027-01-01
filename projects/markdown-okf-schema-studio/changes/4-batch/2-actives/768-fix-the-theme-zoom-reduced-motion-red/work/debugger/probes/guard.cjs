// In-memory trial of the proposed guard: wraps the compiled HostEvents, writes nothing.
// Usage (cwd = worktree): node --require <this file> ... ; set GUARD_ROOT is not needed,
// the module is resolved from process.cwd().
const path = require("node:path");
const out = path.join(process.cwd(), "out", "src", "session", "hostEvents.js");
const { HostEvents } = require(out);
const original = HostEvents.prototype.refreshReferencedPath;
HostEvents.prototype.refreshReferencedPath = function (session, filePath, canonical) {
  const state = session.queue.getState();
  const queued = !session.stage
    && (state.phase === "debouncing" || state.phase === "building")
    && session.document
    && state.request?.document.id === session.documentUri
    && state.request.documentVersion === session.document.revision
    && (canonical ?? this.manager.canonicalPath(filePath)) === this.canonicalActivePath(session);
  if (queued) {
    this.manager.sharedRenders.invalidate();
    session.probe.activePathChanges += 1;
    return undefined;
  }
  return original.call(this, session, filePath, canonical);
};

// Second variant (GUARD_THEME=1): the same guard on the colour-theme re-render of a first build.
if (process.env.GUARD_THEME === "1") {
  const { ViewStateController } = require(path.join(process.cwd(), "out", "src", "session", "features", "viewState.js"));
  const notify = ViewStateController.prototype.notifyTheme;
  ViewStateController.prototype.notifyTheme = function (preview) {
    const state = preview.queue.getState();
    const queued = !preview.stage
      && (state.phase === "debouncing" || state.phase === "building")
      && preview.document
      && state.request?.document.id === preview.documentUri
      && state.request.documentVersion === preview.document.revision;
    return queued ? undefined : notify.call(this, preview);
  };
}
