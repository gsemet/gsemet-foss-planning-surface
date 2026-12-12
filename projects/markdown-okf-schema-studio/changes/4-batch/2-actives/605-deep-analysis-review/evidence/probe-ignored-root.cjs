// usage: node probe-ignored-root.cjs <compiled fileLinks.js> <scratch dir>
const fs = require("node:fs"), path = require("node:path"), os = require("node:os");
const { ignoredLinkRoots } = require(path.resolve(process.argv[2]));
const files = {
  stat: async (p) => { const s = fs.statSync(p); return { kind: s.isDirectory() ? "directory" : s.isFile() ? "file" : "other", size: s.size }; },
  readFile: async (p) => fs.readFileSync(p), readDirectory: async () => [],
  isSymbolicLink: async () => false, realpath: async (p) => fs.realpathSync(p),
};
(async () => {
  const base = fs.realpathSync(fs.mkdtempSync(path.join(path.resolve(process.argv[3]), "p-")));
  const root = path.join(base, "studio-restricted-X"); const folder = path.join(root, "ws"), outside = path.join(root, "outside");
  fs.mkdirSync(folder, { recursive: true }); fs.mkdirSync(outside);
  const run = async (label, workspaceRoots) => console.log(label, JSON.stringify(await ignoredLinkRoots({
    files, filePath: path.join(folder, "doc.md"), bundleRoot: outside, bundleRootSource: "workspace", workspaceRoots })));
  // Windows layout: workspace folders are the checkout, studio-fixtures (a sub-folder), the test folder
  await run("windows-layout (folders: ws only, root not a folder):", [folder]);
  // Linux CI layout: the fixture folder is /tmp itself, which holds the test's root
  await run("linux-ci-layout (folders: tmp, ws):", [base, folder]);
})();
