// Compares what the test checks and does between origin/main and HEAD, from the syntax tree.
// usage: node compare.js <worktree>
const path = require("node:path");
const { execFileSync } = require("node:child_process");

const tree = path.resolve(process.argv[2]);
const parser = require(path.join(tree, "node_modules", "@babel", "parser"));
const FILE = "test/integration/findInPreview.test.ts";

function facts(rev) {
  const text = execFileSync("git", ["-C", tree, "show", `${rev}:${FILE}`], { encoding: "utf8" });
  const file = parser.parse(text, { sourceType: "module", plugins: ["typescript"] });
  const out = { asserts: [], waits: [], keyboard: [], actions: [], numbers: [], markers: [], bareFrame: [] };
  const src = (node) => text.slice(node.start, node.end);
  const flat = (node) => src(node).replace(/\s+/g, " ");
  const callee = (node) => node?.type === "CallExpression" ? src(node.callee).replace(/\s+/g, "") : "";
  const walk = (node, parents) => {
    if (node.type === "NumericLiteral") out.numbers.push(src(node));
    if (node.type === "CallExpression") {
      const name = callee(node);
      if (/^assert(\.|$)/.test(name)) out.asserts.push(flat(node));
      if (name === "settle" || name === "waitFor" || name === "shows") out.waits.push(`${name}(${flat(node.arguments[0])}${node.arguments.length > 2 && name !== "shows" ? `, timeout ${flat(node.arguments[2])}` : ""})`);
      if (name.startsWith("page.keyboard.")) out.keyboard.push(flat(node));
      else if (/\.(click|fill|press)$/.test(name) || ["click", "fill", "clickTitle"].includes(name)) out.actions.push(flat(node));
      if (name === "liveFrame") {
        // the closest wait or retry that holds this call, or the named helper it sits in
        let holder = "NONE";
        for (let i = parents.length - 1; i >= 0; i--) {
          const at = parents[i];
          if (["settle", "waitFor", "onLiveFrame"].includes(callee(at))) { holder = callee(at); break; }
          if (at.type === "VariableDeclarator" && at.init?.type === "ArrowFunctionExpression") { holder = `helper ${at.id.name}`; break; }
          if (at.type === "FunctionDeclaration") { holder = `function ${at.id.name}`; break; }
        }
        out.bareFrame.push(holder);
      }
    }
    for (const [key, value] of Object.entries(node)) {
      if (["leadingComments", "trailingComments", "innerComments"].includes(key)) continue;
      for (const child of Array.isArray(value) ? value : [value]) {
        if (child && typeof child.type === "string") walk(child, [...parents, node]);
      }
    }
  };
  walk(file.program, []);
  out.markers = text.split("\n").map((l) => l.trim()).filter((l) => /@(tests|accepts|implements)_req/.test(l));
  // who refers to a helper that reads a frame outside its own body
  out.helperUses = {};
  for (const helper of ["findFieldFocused", "readNote"]) {
    out.helperUses[helper] = text.split("\n").map((l) => l.trim()).filter((l) => l.includes(helper) && !l.startsWith(`const ${helper}`));
  }
  return out;
}

const base = facts("origin/main");
const head = facts("HEAD");
const count = (list) => list.reduce((m, x) => m.set(x, (m.get(x) ?? 0) + 1), new Map());
for (const key of ["asserts", "waits", "keyboard", "actions", "numbers", "markers"]) {
  const a = count(base[key]);
  const b = count(head[key]);
  const gone = [...a].filter(([k, n]) => (b.get(k) ?? 0) < n).map(([k, n]) => `${n - (b.get(k) ?? 0)}x ${k}`);
  const added = [...b].filter(([k, n]) => (a.get(k) ?? 0) < n).map(([k, n]) => `${n - (a.get(k) ?? 0)}x ${k}`);
  console.log(`== ${key}: base ${base[key].length}, head ${head[key].length}`);
  for (const line of gone) console.log(`  - ${line}`);
  for (const line of added) console.log(`  + ${line}`);
}
console.log("== liveFrame(page) calls at head, by what holds them", Object.fromEntries(count(head.bareFrame)));
console.log("== uses of the frame-reading helpers at head", head.helperUses);
