// Verifier probe of C20: the compiled web host at the head, over the fake application of its harness.
// Run: node --import <worktree>/scripts/register-myst-patches.mjs probe-create.cjs <worktree>
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const { fakeApp, fakeContainer, FakeFrame, MapPreferences, until } = require(path.join(root, "out/test/host-web/harness.js"));
const { createWebStudio } = require(path.join(root, "out/src/host-web/webStudio.js"));

const TEXT = "# T\n\n<!-- markspec:begin -->\n\n<!-- markspec:end -->\n\n<!-- a note -->\n";

async function create(value, given = true) {
  const app = fakeApp({ "doc.md": TEXT });
  const frame = new FakeFrame();
  const asked = [];
  const options = { path: "doc.md", text: TEXT, theme: "light", files: app.files, onChange() {}, onOpen() {} };
  if (given) options.hiddenComments = value;
  const studio = await createWebStudio(fakeContainer().container, options, {
    assets: (name) => { asked.push(name); return Promise.resolve(name === "render-worker" ? undefined : `/* ${name} */`); },
    frame,
    preferences: new MapPreferences(),
    clipboard: { writeText: () => Promise.resolve(), readText: () => Promise.resolve("") },
  }).catch((error) => error);
  const reads = app.calls.read.length + app.calls.list.length + app.calls.url.length + app.calls.find.length;
  return { studio, frame, asked, reads };
}

async function main() {
  console.log("== refused at creation");
  for (const [label, value] of [['"markspec:"', "markspec:"], ['""', ""], ["[1]", [1]], ['["markspec:", 1]', ["markspec:", 1]], ["{}", {}], ["null", null], ["0", 0]]) {
    const { studio, frame, asked, reads } = await create(value);
    console.log(label.padEnd(20), studio instanceof TypeError ? `TypeError: ${studio.message}` : `NOT REFUSED ${studio}`, `| app asks ${reads}, assets ${asked.length}, page loads ${frame.loads.length}`);
  }
  console.log("== accepted: titles of the chips in the page");
  for (const [label, value, given] of [["absent", undefined, false], ["undefined", undefined, true], ["[]", [], true], ['["", " "]', ["", " "], true], ['["markspec:"]', ["markspec:"], true]]) {
    const { studio, frame } = await create(value, given);
    if (studio instanceof Error) { console.log(label.padEnd(20), "REJECTED", studio.message); continue; }
    await until(frame, () => frame.html.includes("okf-chip"), "the page with chips");
    const titles = [...frame.html.matchAll(/class="okf-chip[^"]*"[^>]*?title="([^"]*)"/g)].map((m) => m[1]);
    console.log(label.padEnd(20), JSON.stringify(titles), "| okf-comment elements", (frame.html.match(/class="okf-comment\b/g) || []).length);
    await studio.dispose();
  }
}
main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
