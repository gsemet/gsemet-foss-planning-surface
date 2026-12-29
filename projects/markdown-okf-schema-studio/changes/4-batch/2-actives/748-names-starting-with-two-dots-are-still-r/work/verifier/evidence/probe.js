// Calls the built code of one build on real files; prints one "site | case | result" line each.
// node probe.js <folder holding src/> <fixture folder (must not exist)>
const fs = require("node:fs");
const path = require("node:path");
const [build, fx] = process.argv.slice(2).map((p) => path.resolve(p));
const load = (m) => require(path.join(build, "src", m));

const { createNodeFileSystem } = load("node-services/nodeFileSystem");
const policy = load("core/security/resource-policy");
const { createPreviewNavigator } = load("session/previewNavigator");
const links = load("core/frontmatter/fileLinks");
const stems = load("core/frontmatter/stemIndex");
const { createConfLocator } = load("core/myst/confLocator");
const { HostEvents } = load("session/hostEvents");
const { HtmlExportController } = load("session/features/htmlExport");

const out = [];
const short = (v) => String(v).split(fx).join("<fx>").replace(/\\/g, "/");
const show = (site, name, result) => out.push(`${site} | ${name} | ${short(result)}`);
const at = (...p) => path.join(fx, ...p);
const write = (file, text = "# A\n") => { fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, text); };
const links_made = [];
const junction = (target, link) => { fs.symlinkSync(target, link, "junction"); links_made.push(link); };
const fileLink = (target, link) => {
  try { fs.symlinkSync(target, link, "file"); links_made.push(link); return true; }
  catch (e) { return e.code; }
};

async function main() {
  if (fs.existsSync(fx)) throw new Error("fixture folder exists");
  const ws = at("ws");
  const drafts = at("ws", "..drafts");
  write(at("ws", "docs", "a.md"));
  write(at("ws", "a.md"));
  write(at("ws", "index.md"));
  write(at("ws", "..top.md"));
  write(at("ws", "plain.md"));
  write(path.join(drafts, "note.md"));
  write(path.join(drafts, "pic.png"), "png");
  write(path.join(drafts, "onlyindrafts.md"));
  write(path.join(drafts, "chapters", "x.md"));
  write(path.join(drafts, ".git", "HEAD"), "x");
  write(at("ws", "conf.py"), "extensions = ['myst_parser']\n");
  write(at("outside", "secret.md"));
  write(at("outside", "secret.txt"), "s");
  write(at("outside", "conf.py"), "x = 1\n");
  write(at("outside.md"));
  junction(at("outside"), path.join(drafts, "out"));
  const fileLinkState = fileLink(at("outside.md"), at("ws", "escapelink.md"));
  show("setup", "file symbolic link", fileLinkState === true ? "made" : `not made: ${fileLinkState}`);
  show("setup", "folder junction ws/..drafts/out -> outside", "made");

  const files = createNodeFileSystem();

  // 1. resource reads
  const res = async (from, request, restricted, image) => {
    const p = policy.createPreviewResourcePolicy(files, from, ws, restricted);
    const r = await p.resolveResourceDetailed(request, from, image ? { image: true } : {});
    return r.path ? `read ${r.path}` : `refused ${r.refusal}`;
  };
  const docs = at("ws", "docs");
  show("resource", "trusted image ../..drafts/pic.png from docs", await res(docs, "../..drafts/pic.png", false, true));
  show("resource", "trusted include ../..drafts/note.md from docs", await res(docs, "../..drafts/note.md", false));
  const inc = await policy.readBoundedText(policy.createPreviewResourcePolicy(files, docs, ws), "../..drafts/note.md", docs);
  show("resource", "trusted include text read", inc.ok ? `ok ${JSON.stringify(inc.source)}` : `refused ${inc.refusal}`);
  show("resource", "restricted image ../..drafts/pic.png from docs", await res(docs, "../..drafts/pic.png", true, true));
  show("resource", "restricted include ..drafts/note.md from the root document", await res(ws, "..drafts/note.md", true));
  show("resource", "restricted image ..drafts/pic.png from the root document", await res(ws, "..drafts/pic.png", true, true));
  show("resource", "restricted include ../..drafts/note.md outside the document folder", await res(docs, "../..drafts/note.md", true));
  show("resource", "control trusted ../../outside/secret.txt from docs", await res(docs, "../../outside/secret.txt", false));
  show("resource", "control trusted .. alone (parent of root)", await res(ws, "..", false));
  show("resource", "control trusted junction leaving, ..drafts/out/secret.txt", await res(ws, "..drafts/out/secret.txt", false));
  show("resource", "control trusted D:/x/secret.txt", await res(ws, "D:/x/secret.txt", false));
  show("resource", "control trusted %2e%2e%2foutside.md", await res(ws, "%2e%2e%2foutside.md", false));

  // home folder of a two-dot name
  write(at("homes", "..home", "k.txt"), "k");
  write(at("homes", "doc.txt"), "d");
  write(at("plainhomes", "me", "k.txt"), "k");
  write(at("sibling", "k.txt"), "k");
  const saved = process.env.USERPROFILE;
  for (const [label, home, dir] of [
    ["home ..home, its parent folder", at("homes", "..home"), at("homes")],
    ["home ..home, the home itself", at("homes", "..home"), at("homes", "..home")],
    ["control home me, its parent folder", at("plainhomes", "me"), at("plainhomes")],
    ["control home ..home, a sibling folder of the parent", at("homes", "..home"), at("sibling")],
  ]) {
    process.env.USERPROFILE = home;
    show("broad home", label, `broad=${await policy.isBroadRestrictedRoot(files, dir)}`);
  }
  process.env.USERPROFILE = at("homes", "..home");
  const hp = policy.createPreviewResourcePolicy(files, at("homes"), undefined, true);
  const hr = await hp.resolveResourceDetailed("doc.txt", at("homes"));
  show("broad home", "restricted preview in the folder containing ..home, include doc.txt", hr.path ? `read ${hr.path}` : `refused ${hr.refusal}`);
  process.env.USERPROFILE = saved;

  // 2. navigation
  const nav = createPreviewNavigator(files);
  const n = (r) => r.kind === "local" ? `opens ${r.path}` : `${r.kind}: ${r.reason}`;
  const src = at("ws", "docs", "a.md");
  show("navigation", "link ../..drafts/note.md", n(await nav.resolvePreviewNavigation("../..drafts/note.md", src, ws, async () => [])));
  show("navigation", "link ../..top.md", n(await nav.resolvePreviewNavigation("../..top.md", src, ws, async () => [])));
  show("navigation", "wikilink wiki:note found in ..drafts", n(await nav.resolvePreviewNavigation("wiki:note", src, ws, async () => [path.join(drafts, "note.md")])));
  show("navigation", "wikilink wiki:../..drafts/note", n(await nav.resolvePreviewNavigation("wiki:../..drafts/note", src, ws, async () => [])));
  show("navigation", "control ../../outside.md", n(await nav.resolvePreviewNavigation("../../outside.md", src, ws, async () => [])));
  show("navigation", "control .. alone from the root", n(await nav.resolvePreviewNavigation("..", at("ws", "a.md"), ws, async () => [])));
  show("navigation", "control junction leaving", n(await nav.resolvePreviewNavigation("../..drafts/out/secret.md", src, ws, async () => [])));
  show("navigation", "control D:/x/note.md", n(await nav.resolvePreviewNavigation("D:/x/note.md", src, ws, async () => [])));
  show("navigation", "control wikilink match outside the root", n(await nav.resolvePreviewNavigation("wiki:secret", src, ws, async () => [at("outside", "secret.md")])));

  // 3. frontmatter links
  const inspect = async (target, resolution, extra = {}, filePath = at("ws", "a.md")) => {
    const [r] = await links.inspectFrontmatterLinks({ target },
      { properties: { target: { "x-okf-link": { resolution, syntax: "plain" } } } },
      { files, filePath, workspaceRoots: [ws], bundleRoot: ws, projectRoot: ws, ...extra });
    return r.status === "valid" ? `valid ${r.resolvedPath}` : `${r.status} ${r.code}: ${r.message}`;
  };
  for (const resolution of ["document-relative", "bundle-relative", "project-relative"]) {
    show("frontmatter", `${resolution} ..drafts/note.md`, await inspect("..drafts/note.md", resolution));
    show("frontmatter", `control ${resolution} ../outside.md`, await inspect("../outside.md", resolution));
    show("frontmatter", `control ${resolution} ..`, await inspect("..", resolution));
    show("frontmatter", `control ${resolution} junction leaving`, await inspect("..drafts/out/secret.md", resolution));
    show("frontmatter", `control ${resolution} D:/x/a.md`, await inspect("D:/x/a.md", resolution));
  }
  const roots = (extra, filePath = at("ws", "a.md")) => links.resolveFrontmatterLinkRoots({ files, filePath, workspaceRoots: [ws], ...extra });
  const set = await roots({ bundleRoot: "..drafts", bundleRootSource: "workspace", projectRoot: "..drafts", projectRootSource: "workspace" });
  show("frontmatter", "workspace-set bundleRoot/projectRoot ..drafts",
    `bundle=${set.bundleRoot} project=${set.projectRoot} ignored=${set.ignoredRoots.map((r) => r.setting)}`);
  for (const value of ["..", "../outside", "D:\\elsewhere"]) {
    const r = await roots({ bundleRoot: value, bundleRootSource: "workspace" });
    show("frontmatter", `control workspace-set bundleRoot ${value}`, `ignored=[${r.ignoredRoots.map((x) => x.setting)}]`);
  }
  const def = await roots({ schemaDirectory: at("ws", "_schema") }, path.join(drafts, "note.md"));
  show("frontmatter", "default roots of a document in ..drafts (index.md in ws, .git in ..drafts)",
    `bundle=${def.bundleRoot} project=${def.projectRoot}`);

  // 4. filename stem
  stems.invalidateStemIndex();
  const index = await stems.MarkdownStemIndex.build(files, [ws]);
  const stem = async (s) => { const l = await index.lookup(files, s); return `paths=[${l.paths.join(",")}] escaped=${l.escaped}`; };
  show("stem", "..top (ws/..top.md)", await stem("..top"));
  show("stem", "control onlyindrafts (only inside ..drafts)", await stem("onlyindrafts"));
  show("stem", "control secret (behind the junction)", await stem("secret"));
  stems.invalidateStemIndex();
  show("stem", "frontmatter filename-stem ..top", await inspect("..top", "filename-stem"));
  if (fileLinkState === true) show("stem", "control escapelink (file link leaving the root)", await stem("escapelink"));

  // 5. conf.py
  const locate = async (doc, root) => (await createConfLocator({ files }).locate(doc, root)) ?? "none";
  show("conf.py", "document in ..drafts/chapters, conf.py at the root", await locate(path.join(drafts, "chapters", "x.md"), ws));
  write(at("ws2", "docs", "conf.py"), "x = 1\n");
  write(at("ws2", "..drafts", "x.md"));
  show("conf.py", "document in ..drafts, only docs/conf.py (common folder)", await locate(at("ws2", "..drafts", "x.md"), at("ws2")));
  write(at("out-of-ws", "x.md"));
  show("conf.py", "control document outside the workspace", await locate(at("out-of-ws", "x.md"), at("ws2")));
  write(at("parentconf", "conf.py"), "x = 1\n");
  write(at("parentconf", "ws3", "..drafts", "x.md"));
  show("conf.py", "control conf.py above the workspace root", await locate(at("parentconf", "ws3", "..drafts", "x.md"), at("parentconf", "ws3")));

  // 6. watched files: a render follows only when the event is not ignored
  const root = at("tmp", "book");
  const watch = (file) => {
    let rendered = 0;
    const manager = {
      sharedRenders: { invalidate() {} },
      canonicalPath: (p) => p,
      activePathOf: () => path.join(root, "index.md"),
      frontmatter: { watchesLinkedTarget: () => false },
      sourceAvailable: () => true,
      edits: { deferWhileEditing: () => { rendered += 1; } },
      rendering: {},
    };
    const session = { disposed: false, workspaceRoot: root, document: {}, plantUml: { includeWatch: new Set() }, queue: { dependsOn: () => true } };
    new HostEvents(manager).refreshReferencedPath(session, file);
    return rendered ? "renders again" : "ignored";
  };
  for (const [label, file] of [
    ["..drafts/include.md below <tmp>/book", path.join(root, "..drafts", "include.md")],
    ["chapter/include.md (ordinary)", path.join(root, "chapter", "include.md")],
    ["control ..drafts/out/include.md", path.join(root, "..drafts", "out", "include.md")],
    ["control outside the root, path with tmp", at("tmp", "other", "include.md")],
    ["control D:\\tmp\\include.md (another drive)", "D:\\tmp\\include.md"],
  ]) { write(label.includes("another") ? at("unused.md") : file); show("watch", label, watch(file)); }

  // 7. KaTeX fonts of the HTML export
  const bundle = at("bundle");
  write(at("bundle", "katex", "katex.min.css"), "a{src:url(fonts/a.woff2)}b{src:url(..two/b.woff2)}c{src:url(../c.woff2)}");
  write(at("bundle", "katex", "fonts", "a.woff2"), "a");
  write(at("bundle", "katex", "..two", "b.woff2"), "b");
  write(at("bundle", "c.woff2"), "c");
  const katex = await new HtmlExportController({ host: { files } }).readKatex({ panel: { bundleRoot: bundle } });
  show("katex", "fonts embedded (../c.woff2 is the control)", [...katex.fonts.keys()].sort().join(", "));

  // the shared test itself, forms no request can carry
  if (fs.existsSync(path.join(build, "src", "core", "path", "isWithin.js"))) {
    const { isWithin } = load("core/path/isWithin");
    for (const [label, c] of [["root", ws], ["..drafts", drafts], ["..", path.dirname(ws)], ["../outside.md", at("outside.md")],
      ["D:\\x", "D:\\x"], ["UNC \\\\server\\share\\x", "\\\\server\\share\\x"]]) show("isWithin", label, String(isWithin(ws, c)));
  }
}

main().catch((e) => { out.push(`PROBE ERROR ${short(e.stack)}`); process.exitCode = 1; }).finally(() => {
  // remove the links themselves first, then the fixtures
  for (const link of links_made) { try { fs.rmdirSync(link); } catch { fs.unlinkSync(link); } }
  console.log(out.join("\n"));
  const left = links_made.filter((l) => { try { fs.lstatSync(l); return true; } catch { return false; } });
  if (left.length === 0) fs.rmSync(fx, { recursive: true, force: true });
  else console.log("links left, fixtures kept");
});
