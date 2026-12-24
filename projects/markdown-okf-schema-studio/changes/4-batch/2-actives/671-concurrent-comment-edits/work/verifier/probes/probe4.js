// Verifier probe 4: the message of each action whose document write fails, and a denied picture.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const at = (p) => require(path.join(root, "out", "test", "session", p));
const H = at("boxHarness.js");
const C = at("commentHarness.js");
const { DOCUMENT_ID } = C;

const SOURCE = '<!-- COMMENT:t_9:start -->One<!-- COMMENT:t_9:end --> two.\n\nAlpha beta gamma.\n\n<!-- COMMENT:t_9:thread\n<comment id="c_9" name="Bo" date="2026-12-01T10:00:00.000Z">\nolder\n</comment>\n-->\n';
const CODE = '<!-- COMMENT:t_9:start -->\n\n```py\nfirst = 1\n```\n\n<!-- COMMENT:t_9:end -->\n\n<!-- COMMENT:t_9:thread\n<target kind="code" block="1" start="1:1" end="1:5">\nfirst\n</target>\n<comment id="c_9" name="Bo" date="2026-12-01T10:00:00.000Z">\nolder\n</comment>\n-->\n';
const beta = H.words("beta", "Alpha beta gamma.");
const err = (code) => Object.assign(new Error(`${code}: nope, open 'D:\\hidden\\dir\\a.md'`), code === "UNCODED" ? {} : { code });

(async () => {
  const actions = [
    ["create", SOURCE, "previewCommentCreate", (s, r) => ({ ...beta(s), body: "x", revision: r })],
    ["reply", SOURCE, "previewCommentReply", () => ({ threadId: "t_9", body: "x" })],
    ["resolve", SOURCE, "previewCommentResolve", () => ({ threadId: "t_9", resolved: true })],
    ["reopen", SOURCE.replace(":thread\n", ":thread resolved\n"), "previewCommentResolve", () => ({ threadId: "t_9", resolved: false })],
    ["delete", SOURCE, "previewCommentDelete", () => ({ threadId: "t_9" })],
    ["move", CODE, "previewCommentRetarget", (s, r) => ({ threadId: "t_9", revision: r, target: { kind: "code", block: 1, start: { line: 1, column: 7 }, end: { line: 1, column: 7 }, text: "=" } })],
  ];
  for (const [name, source, type, message] of actions) {
    for (const code of ["EACCES", "ENOSPC", "UNCODED"]) {
      const { s, document, preview } = H.shown(source);
      s.store.applyEdits = async () => { throw err(code); };
      await s.send(type, { documentId: DOCUMENT_ID, ...message(source, Number(document.revision)) }, preview);
      const a = s.posted.filter((m) => m.type === "previewCommentResult").at(-1);
      console.log(`${name} ${code} | ${JSON.stringify(s.warnings)} | ok=${a?.ok} conflict=${a?.conflict} | unchanged=${document.getText() === source} | raw logged=${s.logged.some(([, e]) => String(e?.message ?? e).includes("hidden"))}`);
    }
  }
  const { s, document, preview } = H.shown("![A](a.png)\n");
  s.controller.manager.host.files.realpath = async () => { throw err("EACCES"); };
  await s.send("previewCommentCreate", { ...H.picture("a.png", 1)(), body: "x", documentId: DOCUMENT_ID, revision: document.revision }, preview);
  console.log(`denied picture | ${JSON.stringify(s.warnings)}`);
})().catch((e) => { console.error(e); process.exit(1); });
