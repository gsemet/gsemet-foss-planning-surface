// CR-688 C8: the preview page of every Markdown file of docs/ and of the test fixtures, built with
// the sanitizer of the base commit and with that of the change, compared with the nonce set aside.
// Run in the worktree after `npm run compile`:
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> [base commit]
import { execFileSync } from "node:child_process";
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const root = path.resolve(process.argv[2]);
const base = process.argv[3] ?? "0a076aa7";
const require = createRequire(path.join(root, "package.json"));
const esbuild = require("esbuild");
const { parse } = require("parse5");
const git = (...args) => execFileSync("git", ["-C", root, ...args], { encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });

const SANITIZER = "src/core/security/html-sanitizer";
const baseOut = path.join(root, "out", "c8-base");
fs.rmSync(baseOut, { recursive: true, force: true });
fs.cpSync(path.join(root, "out", "src"), path.join(baseOut, "src"), { recursive: true });
const compiled = esbuild.transformSync(git("show", `${base}:${SANITIZER}.ts`), { loader: "ts", format: "cjs", target: "es2022" });
fs.writeFileSync(path.join(baseOut, `${SANITIZER}.js`), compiled.code);

const out = (...parts) => require(path.join(root, "out", ...parts));
const { renderPreviewDocument } = out("src/core/render/renderPipeline.js");
const { createNodeFileSystem } = out("src/node-services/nodeFileSystem.js");
const { pageText } = out("src/core/preview/pageParts.js");
const { fakeAssetResolver } = out("test/shared/fakeAssets.js");
const builders = {
  base: out("c8-base/src/session/webview.js").buildPreviewWebviewHtml,
  change: out("src/session/webview.js").buildPreviewWebviewHtml,
};

const assets = fakeAssetResolver({ cspSource: "file:", url: (file) => pathToFileURL(file).href, extensionRoot: root });

/** The two pages and diagnostics of one document; `appendedHtml` goes to the sanitizer past the renderer. */
async function pages(documentPath, markdown, appendedHtml = "") {
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => markdown },
    workspaceRoot: root,
    requestId: 1,
    isWorkspaceTrusted: () => true,
    plantUmlEngine: "builtin",
  });
  const context = {
    activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision: 1, requestId: 1,
    previewThemeMode: "current",
    initialViewPreferences: { zoom: 100, widthMode: "auto", toc: false, incomingChanges: true, comments: true, toolbarCollapsed: false },
  };
  const result = {};
  for (const [name, build] of Object.entries(builders)) {
    const built = await build(createNodeFileSystem(), rendered.html + appendedHtml, path.dirname(documentPath), assets, context, root,
      undefined, undefined, [], "builtin");
    const text = pageText(built);
    const nonce = /'nonce-([^']+)'/u.exec(text)?.[1];
    if (!nonce) throw new Error(`no nonce in the page of ${documentPath}`);
    result[name] = { text: text.replaceAll(nonce, "NONCE"), diagnostics: JSON.stringify(built.diagnostics ?? []) };
  }
  rendered.dispose?.();
  return result;
}

/** The SVG attributes the change reads anew, counted in a page. */
function svgAttributes(html, counts) {
  const stack = [parse(html)];
  while (stack.length > 0) {
    const node = stack.pop();
    if (node.namespaceURI === "http://www.w3.org/2000/svg") {
      for (const entry of node.attrs) {
        if (["fill", "stroke", "clip-path", "mask"].includes(entry.name)) counts[entry.name] = (counts[entry.name] ?? 0) + 1;
        if (entry.name === "href" && (node.tagName === "image" || node.tagName === "use")) counts[`${node.tagName} href`] = (counts[`${node.tagName} href`] ?? 0) + 1;
      }
    }
    stack.push(...(node.childNodes ?? []), ...(node.content ? [node.content] : []));
  }
}

const documents = git("ls-files", "*.md").split("\n").filter((file) =>
  file.startsWith("docs/") || (/^(?:tests?|sphinx\/tests)\//u.test(file) && file.includes("fixtures")));
const counts = {};
const differing = [];
const failed = [];
for (const file of documents) {
  const documentPath = path.join(root, file);
  try {
    const { base: before, change: after } = await pages(documentPath, fs.readFileSync(documentPath, "utf8"));
    svgAttributes(before.text, counts);
    if (before.text !== after.text || before.diagnostics !== after.diagnostics) differing.push(file);
  } catch (error) {
    failed.push(`${file}: ${error.message.split("\n")[0]}`);
  }
}

// Controls: the comparison must see the change where the page sanitizer is what reads an attribute.
// An SVG block on its own goes through the picture sanitizer first, which already removes these.
const paint = '<path d="M0 0" fill="url(https://remote.test/a.svg#a)"></path><image href="https://remote.test/b.png"></image>';
const controls = {
  "svg block": `<svg viewBox="0 0 10 10">${paint}</svg>`,
  "svg in a div": `<div>\n<svg viewBox="0 0 10 10">${paint}</svg>\n</div>`,
  "svg in a paragraph": `Text <svg viewBox="0 0 10 10">${paint}</svg> text.`,
  "svg in a table cell": `<table><tr><td><svg viewBox="0 0 10 10">${paint}</svg></td></tr></table>`,
};
controls["svg appended to the rendered HTML"] = "";
const controlLines = [];
for (const [name, markup] of Object.entries(controls)) {
  const { base: before, change: after } = await pages(path.join(root, "docs", "control.md"), `# Control\n\n${markup}\n`,
    markup === "" ? `<svg viewBox="0 0 10 10">${paint}</svg>` : "");
  const content = (text) => /<main[^]*<\/main>/u.exec(text)?.[0] ?? "";
  controlLines.push(`control, ${name}: differs ${before.text !== after.text}; remote.test in the base content ${content(before.text).split("remote.test").length - 1}, `
    + `in the changed content ${content(after.text).split("remote.test").length - 1}`);
}

console.log(`documents: ${documents.length}; rendered: ${documents.length - failed.length}; differing: ${differing.length}`);
console.log(`SVG attributes read in the base pages: ${JSON.stringify(counts)}`);
for (const line of controlLines) console.log(line);
for (const file of differing) console.log(`differs: ${file}`);
for (const line of failed) console.log(`failed: ${line}`);
fs.rmSync(baseOut, { recursive: true, force: true });
