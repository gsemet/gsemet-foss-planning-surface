// The host side of a page message, through the real CommentsController over the in-memory store.
// Run: node --import <wt>/scripts/register-myst-patches.mjs host.js <wt> create <in.md> <message.json> <out.md>
//      node ... host.js <wt> post <in.md>
const fs = require("node:fs");
const path = require("node:path");
const [wt, action, input, a, b] = process.argv.slice(2);
const harness = require(path.join(wt, "out/test/session/commentHarness.js"));
const { setup, postNow, lastThreads, results } = harness;

async function main() {
  const s = setup();
  const document = s.openDocument(fs.readFileSync(input, "utf8"));
  const preview = s.preview();
  const out = {};
  if (action === "create") {
    const message = JSON.parse(fs.readFileSync(a, "utf8"));
    // The shape check of the product, then the handler, for the current render of this document.
    const { isPageToHostMessage } = require(path.join(wt, "out/src/core/protocol/pageToHost.js"));
    out.validMessage = isPageToHostMessage(message);
    await s.send("previewCommentCreate", { ...message, revision: document.revision }, preview);
    out.results = results(s);
    out.undoSteps = s.store.applied.length;
    fs.writeFileSync(b, document.getText());
  }
  await postNow(s, preview);
  // A refused create posts no thread list: nothing to read then.
  try { out.threads = lastThreads(s); } catch { out.threads = []; }
  s.controller.clear(preview);
  process.stdout.write(JSON.stringify(out));
}
main().catch((error) => { console.error(error); process.exitCode = 2; });
