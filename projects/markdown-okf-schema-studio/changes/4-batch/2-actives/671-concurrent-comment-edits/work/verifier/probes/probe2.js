// Verifier probe 2: pictures, repeated cells, several changes, no held text, messages.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const at = (p) => require(path.join(root, "out", "test", "session", p));
const H = at("boxHarness.js");
const C = at("commentHarness.js");
const { DOCUMENT_ID, SIDECAR, thread, sidecarOf, w } = C;

const answers = (s) => s.posted.filter((m) => m.type === "previewCommentResult");
const last = (s) => answers(s).at(-1);
const report = (name, box, changedText) => {
  const a = last(box.s);
  const now = box.document.getText();
  console.log(`${name} | ${a.ok ? `SAVED around ${JSON.stringify(H.marked(now))}` : `REFUSED conflict=${a.conflict} unchanged=${now === changedText} ${JSON.stringify(a.reason)}`}`);
};
async function run(name, source, passage, ...changes) {
  const box = await H.openBox(source, passage);
  for (const text of changes) await H.change(box, text);
  await box.s.send("previewCommentCreate", H.createMessage(box), box.preview);
  report(name, box, changes.at(-1));
}

(async () => {
  const PIC = "# T\n\nIntro.\n\n![logo](a.png)\n\nOutro.\n";
  await run("picture, lines added above", PIC, H.picture("a.png", 5), PIC.replace("Intro.", "Intro.\n\nMore."));
  await run("picture, address changed", PIC, H.picture("a.png", 5), PIC.replace("a.png", "b.png"));
  await run("picture removed", PIC, H.picture("a.png", 5), PIC.replace("![logo](a.png)\n\n", ""));

  const rows = (f) => `Intro.\n\n| Case | Ok |\n| --- | --- |\n${["a1", "b2", "c3", "d4", "e5", "f6", "g7", "h8", "i9", "j10"].map((n) => `| ${n} | ${f(n)} |\n`).join("")}`;
  const CELLS = rows((n) => (n === "e5" ? "Yes" : "No"));
  const yes = H.words("Yes", "| e5 |", "Yes");
  await run("one Yes among ten, change elsewhere", CELLS, yes, CELLS.replace("Intro.", "Intro, edited."));
  await run("Yes cell turned No, another row turned Yes", CELLS, yes, rows((n) => (n === "f6" ? "Yes" : "No")));
  await run("row of the Yes removed, another turned Yes", CELLS, yes, rows((n) => (n === "f6" ? "Yes" : "No")).replace("| e5 | No |\n", ""));

  const P = "# Title\n\nTop words.\n\nAlpha beta gamma.\n\nBottom words.\n";
  const beta = H.words("beta", "Alpha beta gamma.");
  await run("five changes while the box is open", P, beta, P + "\nOne.\n", P + "\nOne.\n\nTwo.\n",
    "# Head\n\n" + P, "# Head\n\nx\n\n" + P, "# Head\n\n" + P.replace("Bottom", "Last"));
  await run("passage changed then restored", P, beta, P.replace("beta", "zeta"), P);

  // No boxOpen: the host never held the text of the render.
  for (const [name, text] of [["no held text, passage moved", "# Title\n\nNew.\n\n" + P.slice(9)], ["no held text, passage unchanged in place", P + "\nMore.\n"]]) {
    const { s, document, preview } = H.shown(P);
    const revision = Number(document.revision);
    await H.change({ s, document }, text);
    H.render({ document, preview });
    const box = { s, document, preview, passage: beta(P), revision };
    await s.send("previewCommentCreate", H.createMessage(box), preview);
    report(name, box, text);
  }

  // Messages: every action on a thread of the comments file, with errors whose text holds a path.
  console.log("--- messages");
  const err = (code) => Object.assign(new Error(`${code}: boom, open 'C:\\secret\\folder\\a.comments.json'`), code === "none" ? {} : { code });
  for (const code of ["EACCES", "EBUSY", "ENOSPC", "none"]) {
    for (const [type, extra] of [["previewCommentReply", { body: "r" }], ["previewCommentResolve", { resolved: true }],
      ["previewCommentResolve", { resolved: false }], ["previewCommentDelete", {}]]) {
      const s = C.setup();
      const document = s.openDocument("needle here.\n");
      s.files.set(SIDECAR, sidecarOf("a.md", [thread("t_1", 1)]));
      const preview = s.preview();
      H.render({ document, preview });
      s.hooks.failWrite = () => err(code);
      const revision = Number(document.revision);
      await s.send(type, { documentId: DOCUMENT_ID, threadId: "t_1", revision, ...extra }, preview);
      console.log(`${code} ${type} ${extra.resolved ?? ""} | ${JSON.stringify(s.warnings)} | alert=${JSON.stringify(last(s)?.reason)} | logged raw=${s.logged.some(([, e]) => String(e?.message ?? e).includes("secret"))}`);
    }
  }
  // Unreadable comments file and unreadable picture.
  {
    const s = C.setup();
    const document = s.openDocument("needle here.\n");
    s.files.set(SIDECAR, sidecarOf("a.md", [thread("t_1", 1)]));
    const preview = s.preview();
    H.render({ document, preview });
    s.hooks.readFile = (p) => (p === SIDECAR ? Promise.reject(err("EACCES")) : undefined);
    await s.send("previewCommentDelete", { documentId: DOCUMENT_ID, threadId: "t_1", revision: Number(document.revision) }, preview);
    console.log("denied read of the comments file |", JSON.stringify(s.warnings), JSON.stringify(last(s)?.reason));
  }
  // Reply to a removed thread.
  {
    const s = C.setup();
    const document = s.openDocument("needle here.\n");
    const preview = s.preview();
    H.render({ document, preview });
    await s.send("previewCommentReply", { documentId: DOCUMENT_ID, threadId: "t_gone", body: "r", revision: Number(document.revision) }, preview);
    console.log("reply to a removed thread |", JSON.stringify(s.warnings), JSON.stringify(last(s)));
  }
  void w;
})().catch((e) => { console.error(e); process.exit(1); });
