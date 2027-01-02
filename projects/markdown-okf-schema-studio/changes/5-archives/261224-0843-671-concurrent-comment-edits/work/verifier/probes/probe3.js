// Verifier probe 3: the document changes while the save is being planned (each action).
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const at = (p) => require(path.join(root, "out", "test", "session", p));
const H = at("boxHarness.js");
const C = at("commentHarness.js");
const { DOCUMENT_ID } = C;
const last = (s) => s.posted.filter((m) => m.type === "previewCommentResult").at(-1);
const thread = "<!-- COMMENT:t_00000001:thread\n<comment id=\"c_00000001\" name=\"Bo\" date=\"2026-12-01T10:00:00.000Z\">\nolder\n</comment>\n-->\n";
const P = "# Title\n\nTop words.\n\nAlpha <!-- COMMENT:t_00000001:start -->beta<!-- COMMENT:t_00000001:end --> gamma.\n\n" + thread + "\nBottom words.\n";

/** Changes the document while editDocument plans, `times` times at most. */
function disturb(s, document, times) {
  const read = document.getText.bind(document);
  const state = { n: 0 };
  document.getText = (...a) => {
    const text = read(...a);
    if (state.n < times && new Error().stack.includes("editDocument")) {
      state.n += 1;
      const n = state.n;
      Promise.resolve().then(() => s.store.applyEdits(document, [{ start: read().length, end: read().length, text: `\nextra ${n}.\n` }]));
    }
    return text;
  };
  return state;
}

(async () => {
  for (const times of [1, 1000]) {
    const actions = [["previewCommentReply", { body: "my reply" }], ["previewCommentResolve", { resolved: true }],
      ["previewCommentResolve", { resolved: false }], ["previewCommentDelete", {}]];
    for (const [type, extra] of actions) {
      const s = C.setup();
      const document = s.openDocument(extra.resolved === false ? P.replace("t_00000001:thread", "t_00000001:thread resolved") : P);
      const preview = s.preview();
      H.render({ document, preview });
      const revision = Number(document.revision);
      const state = disturb(s, document, times);
      await s.send(type, { documentId: DOCUMENT_ID, threadId: "t_00000001", revision, ...extra }, preview);
      const a = last(s);
      console.log(`disturbed x${state.n} ${type} ${extra.resolved ?? ""} | ok=${a?.ok} ${a?.reason ?? ""}`);
    }
    const box = await H.openBox("# Title\n\nTop words.\n\nAlpha beta gamma.\n\nBottom words.\n", H.words("beta", "Alpha beta gamma."));
    const state = disturb(box.s, box.document, times);
    await box.s.send("previewCommentCreate", H.createMessage(box), box.preview);
    const a = last(box.s);
    console.log(`disturbed x${state.n} create | ok=${a.ok} conflict=${a.conflict} marked=${H.marked(box.document.getText())} ${a.reason ?? ""}`);
  }
})().catch((e) => { console.error(e); process.exit(1); });
