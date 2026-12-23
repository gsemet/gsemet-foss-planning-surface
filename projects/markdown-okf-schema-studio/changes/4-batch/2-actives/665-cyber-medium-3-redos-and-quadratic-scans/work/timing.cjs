// End-to-end time of one document: preview render (threads and blank lines included) and comment list.
// Usage: node --import file:///<worktree>/scripts/register-myst-patches.mjs timing.cjs <compiled root> <case>
const os = require("node:os");
const path = require("node:path");
const fs = require("node:fs");
const crypto = require("node:crypto");

const [root, name] = process.argv.slice(2);
const load = (module) => require(path.join(root, module));

const { renderPreviewDocument } = load("src/core/render/renderPipeline.js");
const { readThreadSource } = load("src/core/comments/inFileSource.js");
const { markerText, serializeThreadBlock } = load("src/core/comments/inFileFormat.js");
const { createNodeFileSystem } = load("src/node-services/nodeFileSystem.js");

const spaces = " ".repeat(200_000);
const element = '<comment id="c_1" name="Ada" date="2026-12-03T13:00:00.000Z">';
const overlap = (unit) => `${unit.repeat(3_000)}-->\n`;

const documents = {
  "openings": () => overlap("<!--COMMENT:a:thread\n"),
  "openings-target": () => overlap("<!--COMMENT:a:thread\n<target>\n"),
  "openings-comment": () => overlap(`<!--COMMENT:a:thread\n${element}\n`),
  "openings-40000": () => `${"<!--COMMENT:a:thread\n".repeat(40_000)}-->\n`,
  "svg-important": () => `\`\`\`svg\n<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"><rect style="fill: a${spaces}b"/></svg>\n\`\`\`\n`,
  "message-spaces": () => `Text.\n\n<!-- THREAD\nAda (2026-10-17 08:00):\n  a${spaces}b\n-->\n`,
  "block-line-spaces": () => `<!--COMMENT:t_1:thread\na${spaces}b\n-->\n`,
  "ordinary": () => Array.from({ length: 200 }, (_, index) => {
    const id = `t_${index + 1}`;
    const messages = [{ id: `c_${index + 1}`, author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "A remark." }];
    return `## Part ${index + 1}\n\n${markerText(id, "start")}A passage${markerText(id, "end")} of ordinary text.\n\n${serializeThreadBlock(id, false, messages, "\n")}\n`;
  }).join("\n"),
};

async function main() {
  const source = documents[name]();
  const folder = fs.mkdtempSync(path.join(os.tmpdir(), "okf-timing-"));
  const file = path.join(folder, "doc.md");
  const render = (text) => renderPreviewDocument({
    document: { uri: { scheme: "file", fsPath: file }, languageId: "markdown", getText: () => text },
    workspaceRoot: folder,
    requestId: 1,
    documentIdentity: "file:///doc.md",
    revision: 1,
    isWorkspaceTrusted: () => true,
    files: createNodeFileSystem(),
  });
  await render("# Warm up\n");
  await readThreadSource("# Warm up\n");
  const times = [];
  let digest;
  const runs = name === "ordinary" ? 7 : 1;
  for (let run = 0; run < runs; run += 1) {
    const started = performance.now();
    const rendered = await render(source);
    const read = await readThreadSource(source);
    times.push(performance.now() - started);
    const html = rendered.html.split(folder).join("");
    digest = crypto.createHash("sha256").update(html).update(JSON.stringify(read.threads)).digest("hex").slice(0, 12);
  }
  times.sort((a, b) => a - b);
  console.log(`${name}\t${source.length}\t${Math.round(times[Math.floor(times.length / 2)])} ms\t${digest}`);
  fs.rmSync(folder, { recursive: true, force: true });
}

main().catch((error) => {
  console.error(name, error.message);
  process.exit(1);
});
