// Prints, per editing SwRS, its scenarios and the code of every test that carries one of its markers.
// Usage: node dump.js <worktree> <EDIT-number | from-to>... [--size] [--markers] [--only=S1,S2]
"use strict";
const fs = require("fs");
const path = require("path");
const worktree = process.argv[2];
const parser = require(path.join(worktree, "node_modules/@babel/parser"));

const MARK = /SwRS-MDOKFSTUDIO-EDIT-(\d+)(?:#(S\d+))?/g;

function walk(dir, out) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === "fixtures" || entry.name === "node_modules" || entry.name.startsWith("__")) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else if (/\.(ts|py)$/.test(entry.name)) out.push(full);
  }
  return out;
}

const markers = []; // { id, fragment, file, line }
for (const full of walk(path.join(worktree, "test"), [])) {
  const rel = path.relative(worktree, full).split(path.sep).join("/");
  const lines = fs.readFileSync(full, "utf8").split(/\r?\n/);
  lines.forEach((text, index) => {
    if (!text.includes("@tests_req") && !/^\s*(\/\/|#|\*)\s*(SwRS|StRS)-/.test(text)) return;
    for (const match of text.matchAll(MARK)) {
      markers.push({ id: Number(match[1]), fragment: match[2] || "-", file: rel, line: index + 1 });
    }
  });
}

const TEST_NAMES = new Set(["test", "it", "describe", "suite"]);
function isTestCall(node) {
  if (!node || node.type !== "CallExpression") return false;
  let callee = node.callee;
  if (callee.type === "MemberExpression") {
    if (callee.property.name === "test") return true;
    callee = callee.object;
  }
  return callee.type === "Identifier" && TEST_NAMES.has(callee.name);
}
const isTestStatement = (node) =>
  node.type === "ExpressionStatement" && isTestCall(node.expression.type === "AwaitExpression" ? node.expression.argument : node.expression);

const cache = new Map();
function load(rel) {
  if (cache.has(rel)) return cache.get(rel);
  const text = fs.readFileSync(path.join(worktree, rel), "utf8").replace(/\r\n/g, "\n");
  const source = rel.endsWith(".ts") ? parser.parse(text, { sourceType: "module", plugins: ["typescript"], errorRecovery: true }).program : null;
  const lines = text.split("\n");
  const value = { text, source, lines };
  cache.set(rel, value);
  return value;
}

function children(node) {
  const out = [];
  for (const key of Object.keys(node)) {
    if (key === "leadingComments" || key === "trailingComments" || key === "innerComments" || key === "loc") continue;
    const value = node[key];
    if (Array.isArray(value)) {
      for (const item of value) if (item && typeof item.type === "string") out.push(item);
    } else if (value && typeof value.type === "string") out.push(value);
  }
  return out;
}

const isStatement = (node) => /Statement$|Declaration$/.test(node.type) && node.type !== "BlockStatement";

// The first node that starts after the marker line: a statement, an array element or a property.
function markedNode(file, markerLine) {
  const { source, lines } = file;
  let line = markerLine; // 1-based
  while (line < lines.length && /^\s*(\/\/|\/\*|\*)/.test(lines[line])) line += 1;
  while (line < lines.length && lines[line].trim() === "") line += 1;
  const trailing = !/^\s*(\/\/|\/\*|\*)/.test(lines[markerLine - 1]);
  const wanted = trailing ? markerLine : line + 1;
  let found = null;
  const visit = (node, ancestors) => {
    if (found) return;
    if (wanted < node.loc.start.line || wanted > node.loc.end.line) return;
    const parent = ancestors[ancestors.length - 1];
    const unit =
      isStatement(node) ||
      /^Class(Method|Property)$/.test(node.type) ||
      (parent && (parent.type === "ArrayExpression" || parent.type === "ObjectExpression"));
    if (unit && node.loc.start.line === wanted) {
      found = { node, ancestors };
      return;
    }
    for (const child of children(node)) visit(child, [...ancestors, node]);
  };
  for (const child of children(source)) visit(child, [source]);
  return found;
}

function compact(file, startLine, endLine) {
  const slice = file.lines.slice(startLine - 1, endLine).filter((line) => line.trim() !== "" && !/^\s*\/\/ @(tests|implements|accepts)_req/.test(line));
  const indents = slice.map((line) => line.match(/^ */)[0].length);
  const cut = slice.length ? Math.min(...indents) : 0;
  return slice.map((line) => line.slice(cut)).join("\n");
}

const range = (node) => ({ start: node.loc.start.line, end: node.loc.end.line });

// Blocks to print for one marker: [ { start, end, note } ]
function blocksFor(marker) {
  const file = load(marker.file);
  if (!file.source) {
    // Python: the def or statement block that follows the marker.
    let line = marker.line;
    while (line < file.lines.length && !/^\s*(def |async def |class )/.test(file.lines[line])) line += 1;
    const indent = file.lines[line] ? file.lines[line].match(/^ */)[0].length : 0;
    let end = line + 1;
    while (end < file.lines.length && (file.lines[end].trim() === "" || file.lines[end].match(/^ */)[0].length > indent)) end += 1;
    return [{ start: line + 1, end }];
  }
  const marked = markedNode(file, marker.line);
  if (!marked) return [{ start: marker.line, end: Math.min(file.lines.length, marker.line + 20), note: "no node" }];
  const { node, ancestors } = marked;
  if (isTestStatement(node)) return [range(node)];
  const test = [...ancestors].reverse().find((n) => isTestStatement(n));
  if (test) return [range(test)];
  const parent = ancestors[ancestors.length - 1];
  if (parent && (parent.type === "ArrayExpression" || parent.type === "ObjectExpression")) {
    const blocks = [{ ...range(node), note: "row" }];
    const declaration = [...ancestors].reverse().find((n) => n.type === "VariableDeclarator");
    if (declaration && declaration.id.type === "Identifier") {
      const name = declaration.id.name;
      for (const statement of file.source.body) {
        const text = file.lines.slice(statement.loc.start.line - 1, statement.loc.end.line).join("\n");
        const inner = statement.type === "ExportNamedDeclaration" ? statement.declaration : statement;
        const declares = inner && inner.type === "VariableDeclaration" && inner.declarations.some((d) => d.id.name === name);
        if (!declares && new RegExp(`\\b${name}\\b`).test(text) && /test\(/.test(text)) {
          blocks.push({ ...range(statement), note: `loop over ${name}` });
        }
      }
    }
    return blocks;
  }
  return [range(node)];
}

function requirement(number) {
  const name = `SwRS-MDOKFSTUDIO-EDIT-${String(number).padStart(3, "0")}`;
  const full = path.join(worktree, "requirements/tiers/swrs/editing", `${name}.md`);
  if (!fs.existsSync(full)) return null;
  let body = fs.readFileSync(full, "utf8").replace(/\r\n/g, "\n").split("<!-- okf:links:start -->")[0];
  body = body.replace(/^---\n[\s\S]*?\n---\n/, "");
  body = body.split("### Verification notes")[0].replace(/### Normative behavior[\s\S]*?(?=### )/, "");
  return body.replace(/\n{2,}/g, "\n").replace(/^## .*\n/m, "").trim();
}

const args = process.argv.slice(3);
const sizeOnly = args.includes("--size");
const markersOnly = args.includes("--markers");
const only = (args.find((a) => a.startsWith("--only=")) || "").slice(7).split(",").filter(Boolean);
const numbers = [];
for (const arg of args.filter((a) => !a.startsWith("--"))) {
  const [from, to] = arg.split("-").map(Number);
  for (let n = from; n <= (to || from); n += 1) numbers.push(n);
}

if (markersOnly && numbers.length === 0) {
  console.log(`${markers.length} markers, ${new Set(markers.map((m) => m.file)).size} files`);
}

const seen = new Map();
for (const number of numbers) {
  const body = requirement(number);
  if (body === null) continue;
  const mine = markers.filter((m) => m.id === number && (only.length === 0 || only.includes(m.fragment)));
  const blocks = new Map();
  for (const marker of mine) {
    blocksFor(marker).forEach((block) => {
      const key = `${marker.file}:${block.start}-${block.end}`;
      if (!blocks.has(key)) blocks.set(key, { ...block, file: marker.file, marks: new Map() });
      const marks = blocks.get(key).marks;
      if (!marks.has(marker.fragment)) marks.set(marker.fragment, marker.line);
    });
  }
  const out = [`########## EDIT-${String(number).padStart(3, "0")} (${mine.length} markers, ${blocks.size} blocks)`];
  out.push(body);
  for (const block of blocks.values()) {
    const marks = [...block.marks.entries()].map(([f, l]) => `${f}@${l}`).join(" ");
    out.push(`=== ${block.file.replace(/^test\//, "").replace(/\.test\.ts$/, "")}:${block.start} [${marks}]${block.note ? " " + block.note : ""}`);
    const key = `${block.file}:${block.start}`;
    if (seen.has(key)) out.push(`(code above, under EDIT-${seen.get(key)})`);
    else out.push(compact(load(block.file), block.start, block.end));
    seen.set(key, seen.get(key) || number);
  }
  const text = out.join("\n");
  if (sizeOnly) console.log(`${number} ${mine.length} ${text.length}`);
  else console.log(text);
}
