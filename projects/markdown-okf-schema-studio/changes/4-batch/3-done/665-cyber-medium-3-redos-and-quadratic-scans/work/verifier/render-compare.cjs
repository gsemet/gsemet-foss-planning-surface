// Verifier, CR-665, claim 1: whole output and time of hostile and mixed documents, base against head.
// Usage (from the worktree): node --import <register-myst-patches.mjs> render-compare.cjs <builds folder> [case filter]
// Each (build, case) runs in its own process, so that a slow or out-of-memory base run harms nothing else.
const path = require("node:path");
const crypto = require("node:crypto");
const { spawnSync } = require("node:child_process");

const [builds, ...rest] = process.argv.slice(2);
const loader = (side) => (module) => require(path.join(builds, side, "dist", "src", module));

const DATE = "2026-12-03T13:00:00.000Z";
const element = (id, body = "hi", eol = "\n") => `<comment id="${id}" name="Ada" date="${DATE}">${eol}${body}${eol}</comment>`;

/** Valid threads (plain, code target, resolved) around groups of overlapping openings. */
function mixed(load, groups) {
  const { markerText, serializeThreadBlock } = load("core/comments/inFileFormat.js");
  const message = (id, body) => ({ id, author: "Ada", createdAt: DATE, body });
  const aim = { kind: "code", block: 1, start: { line: 1, column: 1 }, end: { line: 1, column: 4 }, text: "abc" };
  const S = (id) => markerText(id, "start");
  const E = (id) => markerText(id, "end");
  const parts = [
    "---\ntitle: Mixed\n---\n\n# Heading",
    `${S("t_1")}A passage${E("t_1")} of text.`,
    serializeThreadBlock("t_1", false, [message("c_1", "why <this> & that?\n\nsecond paragraph  "), message("c_2", "-- > reply")], "\n"),
    "\n\n\n",
    `${S("t_2")}\n\n\`\`\`js\nabc def\n\`\`\`\n\n${E("t_2")}`,
    serializeThreadBlock("t_2", false, [message("c_3", "about the code")], "\n", aim),
    "\n\n- item\n\n\n  still the item\n\n> quote\n>\n>\n> more",
    `${S("t_3")}Third${E("t_3")}.`,
    serializeThreadBlock("t_3", true, [message("c_4", "done")], "\n"),
  ];
  for (let index = 0; index < groups; index += 1) {
    parts.push(
      `<!-- COMMENT:t_9${index}:thread\n<!-- COMMENT:t_8${index}:thread resolved\n<!-- COMMENT:t_7${index}:start\n<!-- COMMENT:t_6${index}:thread\n${element(`c_9${index}`, "shared")}\n-->`,
      "\n\n\ntext after an overlapping group\n\n\n",
      `<!-- COMMENT:u_1${index}:thread\n<target kind="code" block="1" start="1:1" end="1:4">\nabc\n</target>\n<!-- COMMENT:u_2${index}:thread\n${element(`c_8${index}`)}\nbroken line\n<comment id="x">\n</comment>\n\n\n-->`,
      "\n\nmore\n\n\n\nstill more",
      `<!-- COMMENT:v_1${index}:thread\n<!-- COMMENT:v_2${index}:thread\n<target>\n<comment id="c_1">\n-->\n\n\n`,
    );
  }
  parts.push(serializeThreadBlock("t_4", false, [message("c_5", "an orphan block")], "\n"), "");
  return parts.join("\n\n");
}
const ends = {
  lf: (text) => text,
  crlf: (text) => text.replace(/\n/g, "\r\n"),
  cr: (text) => text.replace(/\n/g, "\r"),
  mixed: (text) => { let n = 0; return text.replace(/\n/g, () => ["\n", "\r\n", "\r"][n++ % 3]); },
};

const long = " ".repeat(200_000);
const overlap = (unit, eol = "\n") => `${`${unit}${eol}`.repeat(3_000)}-->${eol}`;
const svg = (style) => `<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"><rect style="${style}"/></svg>`;

const documents = {
  // Finding 1ef4152e
  "1ef4-fence": () => `\`\`\`svg\n${svg(`fill: a${long}b; stroke: red !IMPORTANT`)}\n\`\`\`\n`,
  "1ef4-raw-crlf": () => `Text.\r\n\r\n${svg(`fill: red${long}!important; stroke: a${" ".repeat(60_000)}b`)}\r\n`,
  // Finding 500a08b6
  "500a-spaces-blank-crlf": () => `Text.\r\n\r\n<!-- THREAD\r\nAda (2026-10-17 08:00):\r\n  a${" ".repeat(60_000)}b\r\n${"\r\n".repeat(60_000)}  c \t\r\n-->\r\n`,
  "500a-blank-lf": () => `Text.\n\n<!-- THREAD\nAda (2026-10-17 08:00):\n  a\n${"\n".repeat(150_000)}  b\n-->\n`,
  // Finding 4769e3b7
  "4769-openings": () => overlap("<!--COMMENT:a:thread"),
  "4769-openings-target-cr": () => overlap("<!--COMMENT:a:thread\r<target>", "\r"),
  "4769-openings-comment-crlf": () => overlap(`<!--COMMENT:a:thread\r\n<comment id="c_1" name="Ada" date="${DATE}">`, "\r\n"),
  "4769-openings-markers": () => overlap("<!-- COMMENT:a:start\n<!-- COMMENT:a:thread"),
  "4769-openings-40000": () => `${"<!--COMMENT:a:thread\n".repeat(40_000)}-->\n`,
  // Finding 186a2498
  "186a-line-spaces-crlf": () => `<!--COMMENT:t_1:thread\r\na${long}b\r\n-->\r\n`,
  "186a-no-close": () => `<!--COMMENT:t_1:thread\n${"<target>\n".repeat(30_000)}-->\n`,
  "186a-no-close-comment-cr": () => `<!--COMMENT:t_1:thread\r${`<comment id="c_1" name="Ada" date="${DATE}">\r`.repeat(8_000)}-->\r`,
  // Valid threads together with overlapping ones, each line ending
  "mixed-lf": (load) => ends.lf(mixed(load, 3)),
  "mixed-crlf": (load) => ends.crlf(mixed(load, 3)),
  "mixed-cr": (load) => ends.cr(mixed(load, 3)),
  "mixed-mixed": (load) => ends.mixed(mixed(load, 3)),
  "mixed-large-crlf": (load) => ends.crlf(mixed(load, 120)),
};

async function one(side, name) {
  const load = loader(side);
  const { renderPreviewDocument } = load("core/render/renderPipeline.js");
  const { readThreadSource } = load("core/comments/inFileSource.js");
  const { createNodeFileSystem } = load("node-services/nodeFileSystem.js");
  const folder = path.join(builds, "docroot");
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
  const source = documents[name](load);
  await render("# Warm up\n");
  await readThreadSource("# Warm up\n");
  const started = performance.now();
  const rendered = await render(source);
  const read = await readThreadSource(source);
  const took = Math.round(performance.now() - started);
  const hash = crypto.createHash("sha256");
  hash.update(rendered.html);
  for (const comment of read.seen) hash.update(JSON.stringify(comment));
  hash.update("|");
  for (const thread of read.threads) hash.update(JSON.stringify(thread));
  const valid = read.threads.filter((thread) => !thread.reason).length;
  const invalid = read.threads.filter((thread) => thread.reason === "the thread block is not valid").length;
  process.stdout.write(JSON.stringify({ size: source.length, took, html: rendered.html.length, seen: read.seen.length, threads: read.threads.length, valid, invalid, digest: hash.digest("hex").slice(0, 16) }));
}

if (rest[0] === "--child") {
  one(rest[1], rest[2]).catch((error) => { console.error(error.stack); process.exit(1); });
} else {
  const names = Object.keys(documents).filter((name) => !rest[0] || name.startsWith(rest[0]));
  console.log("case | chars | base ms | head ms | seen/threads/anchored/invalid (head) | html chars | base digest | head digest | same");
  for (const name of names) {
    const results = {};
    for (const side of ["base", "head"]) {
      const child = spawnSync(process.execPath, [...process.execArgv, __filename, builds, "--child", side, name], { encoding: "utf8", timeout: 240_000, maxBuffer: 1 << 24 });
      results[side] = child.status === 0 ? JSON.parse(child.stdout)
        : { failed: /heap out of memory/.test(child.stderr ?? "") ? "heap out of memory" : (child.error?.code ?? `exit ${child.status}: ${(child.stderr ?? "").slice(0, 300)}`) };
    }
    const { base, head } = results;
    console.log([name, head.size, base.failed ?? base.took, head.failed ?? head.took, `${head.seen}/${head.threads}/${head.valid}/${head.invalid}`, head.html, base.digest ?? "-", head.digest ?? "-", base.digest ? String(base.digest === head.digest) : "base did not finish"].join(" | "));
  }
}
