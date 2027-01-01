// CR-768 probe: which host events, fired while the FIRST render builds, give a second full page.
// Usage (cwd = the worktree, after `npm run compile`):
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <none|create|change|theme> [after-first-page]
"use strict";
const path = require("node:path");

const [worktree, event, when] = process.argv.slice(2);
const load = (relative) => require(path.join(worktree, "out", relative));
const { mock } = require("node:test");

const fakeModule = load("test/host/fakeVscode.js");
const create = fakeModule.createFakeVscode;
let fake;
Object.defineProperty(fakeModule, "createFakeVscode", {
  configurable: true,
  value: (options) => {
    fake = create(options);
    // Keep the pattern of each watcher, so an event goes only where VS Code would send it.
    const make = fake.vscode.workspace.createFileSystemWatcher;
    fake.vscode.workspace.createFileSystemWatcher = (glob) => {
      const watcher = make(glob);
      watcher.pattern = typeof glob === "string" ? glob : String(glob.pattern);
      return watcher;
    };
    return fake;
  },
});
const harness = load("test/host/hostHarness.js");

async function main() {
  const real = mock.timers;
  let fired = false;
  const firedState = {};
  const rendered = () => fake.controls.panels.at(-1)?.htmlAssignments
    .filter((html) => harness.identityOfDocument(html) !== undefined) ?? [];
  const fire = () => {
    fired = true;
    firedState.pagesAssigned = rendered().length;
    const uri = fake.vscode.window.activeTextEditor.document.uri;
    // An event of a Markdown file matches the folder watch ("*") and the stem watch ("**/*.md").
    const live = fake.controls.watchers.filter((watcher) => !watcher.disposed && ["*", "**/*.md"].includes(watcher.pattern));
    firedState.liveWatchers = live.map((watcher) => watcher.pattern);
    if (event === "create") live.forEach((watcher) => watcher.created.fire(uri));
    if (event === "change") live.forEach((watcher) => watcher.changed.fire(uri));
    if (event === "theme") fake.controls.events.changeColorTheme.fire({ kind: 2 });
  };
  const timers = {
    enable: (options) => real.enable(options),
    reset: () => real.reset(),
    tick: (ms) => {
      real.tick(ms);
      if (!fired && event !== "none" && when !== "after-first-page" && fake.controls.panels.length > 0) fire();
    },
  };
  const session = await harness.openPreview(timers, "# Theme readings\n\nReading 1.\n");
  if (!fired && event !== "none" && when === "after-first-page") fire();
  for (let step = 0; step < 20; step += 1) {
    real.tick(50);
    await session.settle();
  }
  console.log(JSON.stringify({
    event,
    when: when ?? "first-build",
    ...firedState,
    fullPages: rendered().map((html) => harness.identityOfDocument(html).requestId),
    patches: session.posted.filter((message) => message.type === "previewContentPatch").length,
  }));
  harness.closeHost(timers);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
