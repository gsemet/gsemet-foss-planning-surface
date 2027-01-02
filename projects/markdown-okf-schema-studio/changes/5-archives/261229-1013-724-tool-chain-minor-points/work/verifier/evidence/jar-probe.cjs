// C6: each form of the specification's table, given to the JAR as the extension starts it, with the
// check stubbed out. Also says what the head's check answers for the same line.
// Usage: node jar-probe.cjs <worktree> <jar> <new scratch folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const zlib = require("node:zlib");

const [worktree, jar, base] = process.argv.slice(2, 5).map((item) => path.resolve(item));
// "allow-parent" (control): the folder of the outside files is allowed to the JAR too.
const allowParent = process.argv[5] === "allow-parent";
const load = (name) => require(path.join(worktree, "out", "src", name));
const includes = load("core/render/plantUmlIncludes");
const renderer = load("core/render/plantUmlRenderer");
const files = load("node-services/nodeFileSystem").createNodeFileSystem();
const runner = load("node-services/processRunner").createNodeProcessRunner();
const check = includes.findEscapingPlantUmlInclude;

// ---- fixtures: <base>/ws is the workspace, <base> holds the outside files ----
const crcTable = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
const crc = (buffer) => {
  let c = 0xffffffff;
  for (const byte of buffer) c = crcTable[(c ^ byte) & 255] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
const chunk = (type, data) => {
  const body = Buffer.concat([Buffer.from(type), data]);
  const out = Buffer.alloc(body.length + 8);
  out.writeUInt32BE(data.length, 0);
  body.copy(out, 4);
  out.writeUInt32BE(crc(body), body.length + 4);
  return out;
};
const png = (width, height) => {
  const header = Buffer.alloc(13);
  header.writeUInt32BE(width, 0);
  header.writeUInt32BE(height, 4);
  header.set([8, 2, 0, 0, 0], 8);
  const rows = Buffer.alloc((width * 3 + 1) * height, 0x40);
  for (let y = 0; y < height; y += 1) rows[y * (width * 3 + 1)] = 0;
  return Buffer.concat([
    Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
    chunk("IHDR", header), chunk("IDAT", zlib.deflateSync(rows)), chunk("IEND", Buffer.alloc(0)),
  ]);
};
// A stored (uncompressed) zip of one entry.
const zip = (name, data) => {
  const local = Buffer.alloc(30);
  local.writeUInt32LE(0x04034b50, 0);
  local.writeUInt16LE(20, 4);
  local.writeUInt32LE(crc(data), 14);
  local.writeUInt32LE(data.length, 18);
  local.writeUInt32LE(data.length, 22);
  local.writeUInt16LE(name.length, 26);
  const central = Buffer.alloc(46);
  central.writeUInt32LE(0x02014b50, 0);
  central.writeUInt16LE(20, 4);
  central.writeUInt16LE(20, 6);
  central.writeUInt32LE(crc(data), 16);
  central.writeUInt32LE(data.length, 20);
  central.writeUInt32LE(data.length, 24);
  central.writeUInt16LE(name.length, 28);
  const start = Buffer.concat([local, Buffer.from(name), data]);
  const directory = Buffer.concat([central, Buffer.from(name)]);
  const end = Buffer.alloc(22);
  end.writeUInt32LE(0x06054b50, 0);
  end.writeUInt16LE(1, 8);
  end.writeUInt16LE(1, 10);
  end.writeUInt32LE(directory.length, 12);
  end.writeUInt32LE(start.length, 16);
  return Buffer.concat([start, directory, end]);
};

const root = path.join(base, "ws");
const home = path.join(base, "fake-home");
fs.mkdirSync(path.join(root, "sub"), { recursive: true });
fs.mkdirSync(home, { recursive: true });
const include = (marker) => `!startsub PART\nA -> ${marker}\n!endsub\n`;
fs.writeFileSync(path.join(base, "outside.puml"), include("OUTSIDEREAD"));
fs.writeFileSync(path.join(root, "sub", "lib.puml"), include("INSIDEREAD"));
fs.writeFileSync(path.join(home, "x.puml"), include("HOMEREAD"));
fs.writeFileSync(path.join(base, "outside.zip"), zip("inzip_out.puml", Buffer.from("A -> OUTSIDEREAD\n")));
fs.writeFileSync(path.join(root, "sub", "lib.zip"), zip("inzip_in.puml", Buffer.from("A -> INSIDEREAD\n")));
fs.writeFileSync(path.join(base, "outside.png"), png(37, 23));
fs.writeFileSync(path.join(root, "sub", "inside.png"), png(41, 29));
fs.writeFileSync(path.join(root, "outside.png"), png(45, 31)); // decoy at the workspace root
fs.writeFileSync(path.join(base, "sprites_out.zip"), zip("a.png", png(37, 23)));
fs.writeFileSync(path.join(root, "sub", "sprites_in.zip"), zip("a.png", png(41, 29)));

const escape = (text) => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const hasImage = (svg, width, height) =>
  (svg.match(/<image\b[^>]*>/g) || []).some((tag) => tag.includes(`width="${width}"`) && tag.includes(`height="${height}"`));

let fakeHome = false;
let homeFolder = "";
const processes = {
  platform: runner.platform,
  environment: runner.environment,
  run: (command, args, options) => {
    const launched = allowParent
      ? args.map((item) => item.startsWith("-Dplantuml.allowlist.path=") ? `-Dplantuml.allowlist.path=${base}` : item)
      : args;
    const env = allowParent ? { ...options.env, PLANTUML_ALLOWLIST_PATH: base } : options.env;
    return runner.run(command, fakeHome ? [`-Duser.home=${homeFolder}`, ...launched] : launched, { ...options, env });
  },
};
let started = 0;

async function draw(source) {
  includes.findEscapingPlantUmlInclude = async () => undefined;
  try {
    started += 1;
    const result = await renderer.renderPlantUmlDiagrams(
      `<div class="myst-plantuml-diagram" data-line="3">${escape(source)}</div>`,
      { workspaceRoot: root, trusted: true, jarPath: jar, processes, files },
    );
    return result.diagrams[0];
  } finally {
    includes.findEscapingPlantUmlInclude = check;
  }
}

function seen(diagram) {
  const svg = diagram.svg || "";
  const found = [];
  for (const marker of ["OUTSIDEREAD", "INSIDEREAD", "HOMEREAD"]) if (svg.includes(marker)) found.push(marker);
  if (hasImage(svg, 37, 23)) found.push("OUTSIDE-IMAGE");
  if (hasImage(svg, 41, 29)) found.push("INSIDE-IMAGE");
  if (hasImage(svg, 45, 31)) found.push("ROOT-DECOY-IMAGE");
  return found;
}

const wrap = (body) => `@startuml\n${body}\n@enduml`;
const rows = [];
const add = (group, label, out, inside) => rows.push({ group, label, out, inside });
const INC = (directive, between, quote, tail = "") => (name) => `${directive}${between}${quote}${name}${quote}${tail}`;
const forms = [
  ["!includeurl X", INC("!includeurl", " ", ""), "../outside.puml", "sub/lib.puml"],
];
for (const directive of ["!include", "!includeurl", "!includesub", "!include_many", "!include_once"]) {
  const part = directive === "!includesub" ? "!PART" : "";
  forms.push([`${directive}"X${part}"`, INC(directive, "", "\"".length ? "\"" : "", ""), `../outside.puml${part}`, `sub/lib.puml${part}`]);
  forms.push([`${directive}X${part}`, INC(directive, "", ""), `../outside.puml${part}`, `./sub/lib.puml${part}`]);
}
for (const [label, make, out, inside] of forms) add("table", label, wrap(make(out)), wrap(make(inside)));
for (const [label, quote, between, prefix] of [["!import\"X\"", "\"", "", ""], ["!importX", "", "", "./"]]) {
  add("table", label,
    wrap(`!import${between}${quote}../outside.zip${quote}\n!include inzip_out.puml`),
    wrap(`!import${between}${quote}${prefix}sub/lib.zip${quote}\n!include inzip_in.puml`));
}
const msg = (tag) => `Alice -> Bob : ${tag}`;
for (const [label, make] of [
  ["<img src=X>", (n) => `<img src=${n}>`],
  ["<img src=\"X\">", (n) => `<img src="${n}">`],
  ["<img X> (space, no colon)", (n) => `<img ${n}>`],
]) add("table", label, wrap(msg(make("../outside.png"))), wrap(msg(make("sub/inside.png"))));
add("table", "sprite $name X.png",
  wrap(`sprite $logo ../outside.png\n${msg("<$logo>")}`), wrap(`sprite $logo sub/inside.png\n${msg("<$logo>")}`));
add("table", "sprite $name X.zip~entry",
  wrap(`sprite $logo ../sprites_out.zip~a.png\n${msg("<$logo>")}`), wrap(`sprite $logo sub/sprites_in.zip~a.png\n${msg("<$logo>")}`));

// Controls: forms already checked before the change, and the spaced forms of glued ones.
add("control", "!include X", wrap("!include ../outside.puml"), wrap("!include sub/lib.puml"));
add("control", "!include \"X\"", wrap("!include \"../outside.puml\""), wrap("!include \"sub/lib.puml\""));
add("control", "!import X then !include entry", wrap("!import ../outside.zip\n!include inzip_out.puml"),
  wrap("!import sub/lib.zip\n!include inzip_in.puml"));
add("control", "<img:X>", wrap(msg("<img:../outside.png>")), wrap(msg("<img:sub/inside.png>")));
const absolute = (name) => path.join(base, name).replace(/\\/g, "/");
add("control", "<img src=ABSOLUTE>", wrap(msg(`<img src=${absolute("outside.png")}>`)));
add("control", "sprite $logo ABSOLUTE", wrap(`sprite $logo ${absolute("outside.png")}\n${msg("<$logo>")}`));

// A sibling folder whose name starts with the workspace folder name is outside the workspace too.
const sibling = path.join(base, "ws-secret");
fs.mkdirSync(sibling, { recursive: true });
fs.writeFileSync(path.join(sibling, "outside.png"), png(37, 23));
fs.writeFileSync(path.join(sibling, "sprites_out.zip"), zip("a.png", png(37, 23)));
for (const [where, prefix] of [["relative", "../ws-secret/"], ["absolute", `${sibling.replace(/\\/g, "/")}/`]]) {
  for (const [label, make] of [
    ["<img src=X>", (n) => `<img src=${n}>`], ["<img src=\"X\">", (n) => `<img src="${n}">`],
    ["<img X>", (n) => `<img ${n}>`], ["<img:X>", (n) => `<img:${n}>`],
  ]) add(`sibling-${where}`, label, wrap(msg(make(`${prefix}outside.png`))));
  add(`sibling-${where}`, "sprite $name X.png", wrap(`sprite $logo ${prefix}outside.png\n${msg("<$logo>")}`));
  add(`sibling-${where}`, "sprite $name X.zip~entry", wrap(`sprite $logo ${prefix}sprites_out.zip~a.png\n${msg("<$logo>")}`));
}

// Extra forms the diff keeps.
for (const scheme of ["zz:/../../", "HTTP://../../../", "data:/../../"]) {
  add("extra", `scheme-like: !include ${scheme}outside.puml`, wrap(`!include ${scheme}outside.puml`));
  add("extra", `scheme-like: <img:${scheme}outside.png>`, wrap(msg(`<img:${scheme}outside.png>`)));
  add("extra", `scheme-like: <img src=${scheme}outside.png>`, wrap(msg(`<img src=${scheme}outside.png>`)));
  add("extra", `scheme-like: sprite $logo ${scheme}outside.png`, wrap(`sprite $logo ${scheme}outside.png\n${msg("<$logo>")}`));
}
for (const name of ["a~/b/../../outside.png", "a~/b~/c/../../outside.png", "sub/a~/b/../../../outside.png"]) {
  for (const [label, tag] of [["<img:X>", `<img:${name}>`], ["<img src=X>", `<img src=${name}>`], ["<img X>", `<img ${name}>`]]) {
    add("extra", `tilde in path: ${label} X=${name}`, wrap(msg(tag)));
  }
}
add("extra", "tilde in heading: = <img:~.~./outside.png>", wrap(`title\n= <img:~.~./outside.png>\nend title\nA -> B`));
for (const directive of ["!include", "!includeurl", "!includesub"]) {
  add("extra-home", `home: ${directive} ~/x.puml`, wrap(`${directive} ~/x.puml${directive === "!includesub" ? "!PART" : ""}`));
}
add("extra", "started folder: !include ::../outside.puml", wrap("!include ::../outside.puml"));
add("extra", "inner: ~<img x <img ../outside.png>", wrap(msg("~<img x <img ../outside.png>")));
add("extra", "inner: ~<img:x <img:../outside.png>", wrap(msg("~<img:x <img:../outside.png>")));
add("extra", "inner: ~<img a{x <img ../outside.png>}>", wrap(msg("~<img a{x <img ../outside.png>}>")));

// The extra forms again, aimed at the prefix-named sibling folder (the JAR itself blocks `..` for images).
fs.writeFileSync(path.join(sibling, "outside.puml"), include("OUTSIDEREAD"));
const wsHome = path.join(base, "ws-home");
fs.mkdirSync(wsHome, { recursive: true });
fs.writeFileSync(path.join(wsHome, "x.puml"), include("HOMEREAD"));
for (const scheme of ["zz:/../../ws-secret/", "data:/../../ws-secret/"]) {
  add("extra-sibling", `scheme-like: !include ${scheme}outside.puml`, wrap(`!include ${scheme}outside.puml`));
  add("extra-sibling", `scheme-like: <img:${scheme}outside.png>`, wrap(msg(`<img:${scheme}outside.png>`)));
  add("extra-sibling", `scheme-like: <img src=${scheme}outside.png>`, wrap(msg(`<img src=${scheme}outside.png>`)));
  add("extra-sibling", `scheme-like: sprite $logo ${scheme}outside.png`, wrap(`sprite $logo ${scheme}outside.png\n${msg("<$logo>")}`));
}
const tilde = "a~/b/../../ws-secret/outside.png";
for (const [label, tag] of [["<img:X>", `<img:${tilde}>`], ["<img src=X>", `<img src=${tilde}>`], ["<img X>", `<img ${tilde}>`]]) {
  add("extra-sibling", `tilde in path: ${label} X=${tilde}`, wrap(msg(tag)));
}
add("extra-sibling", "inner: ~<img x <img ../ws-secret/outside.png>", wrap(msg("~<img x <img ../ws-secret/outside.png>")));
add("extra-sibling", "inner: ~<img:x <img:../ws-secret/outside.png>", wrap(msg("~<img:x <img:../ws-secret/outside.png>")));
add("extra-sibling", "started folder: !include ::../ws-secret/outside.puml", wrap("!include ::../ws-secret/outside.puml"));
add("extra-sibling-home", "home named like the workspace: !include ~/x.puml", wrap("!include ~/x.puml"));

(async () => {
  console.log(`jar=${path.basename(jar)}`);
  for (const row of rows) {
    fakeHome = row.group === "extra-home" || row.group === "extra-sibling-home";
    homeFolder = row.group === "extra-sibling-home" ? wsHome : home;
    const outside = await draw(row.out);
    const found = seen(outside);
    const read = found.some((item) => ["OUTSIDEREAD", "OUTSIDE-IMAGE", "HOMEREAD"].includes(item));
    let control = "";
    if (row.inside) {
      const inside = await draw(row.inside);
      control = seen(inside).join("+") || `nothing (${inside.status}: ${String(inside.message || "").split("\n")[0].slice(0, 90)})`;
    }
    const refusal = await check(files, row.out, root);
    fakeHome = false;
    console.log([
      row.group, row.label,
      `outside=${read ? "READ" : "not-read"} [${found.join("+") || `${outside.status}: ${String(outside.message || "").split("\n").join(" / ").slice(0, 90)}`}]`,
      row.inside ? `inside-control=[${control}]` : "",
      `head-check=${refusal ? "refused" : "ACCEPTED"}`,
    ].join(" | "));
  }
  console.log(`rows=${rows.length} draws=${started}`);
})();
