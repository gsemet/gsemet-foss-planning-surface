// In-memory trial of the proposed guard: wraps the compiled HostEvents, writes nothing.
// Usage (cwd = the worktree, after `npm run compile`): node --require <this file> ... ;
// GUARD_THEME=1 adds the theme guard. Modules are resolved from process.cwd()/out.
const path = require("node:path");
const out = path.join(process.cwd(), "out", "src", "session", "hostEvents.js");
const { HostEvents } = require(out);
const original = HostEvents.prototype.refreshReferencedPath;
HostEvents.prototype.refreshReferencedPath = function (session, filePath, canonical) {
  // Only the active document's own file, and only before the first page (where the fix would sit).
  const own = !session.stage && session.document
    && (canonical ?? this.manager.canonicalPath(filePath)) === this.canonicalActivePath(session);
  const state = own ? session.queue.getState() : undefined;
  const queued = state !== undefined
    && (state.phase === "debouncing" || state.phase === "building")
    && state.request?.document.id === session.documentUri
    && state.request.documentVersion === session.document.revision;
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
