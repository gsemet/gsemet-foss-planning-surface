// Verifier probe: the session controller of the worktree given as argv[2], with in-memory host.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const at = (p) => require(path.join(root, "out", "test", "session", p));
const H = at("boxHarness.js");
const { DOCUMENT_ID } = at("commentHarness.js");

const answers = (s) => s.posted.filter((m) => m.type === "previewCommentResult");
const last = (s) => answers(s).at(-1);

async function run(name, source, passage, changed, expect) {
  const box = await H.openBox(source, passage);
  await H.change(box, changed);
  await box.s.send("previewCommentCreate", H.createMessage(box), box.preview);
  const a = last(box.s);
  const now = box.document.getText();
  const saved = a.ok === true;
  const held = saved ? H.marked(now) : undefined;
  const got = saved ? "SAVED" : "REFUSED";
  const flag = got === expect ? "ok " : "XX ";
  console.log(`${flag}${name} | ${got}${saved ? ` markers around ${JSON.stringify(held)}` : ` conflict=${a.conflict} unchanged=${now === changed} reason=${JSON.stringify(a.reason)}`}`);
}

const P = "# Title\n\nTop words.\n\nAlpha beta gamma.\n\nBottom words.\n";
const beta = H.words("beta", "Alpha beta gamma.");

async function reported() {
  console.log("--- reported sequence");
  const { s, document, preview } = H.shown(P);
  const send = async (boxId, passage) => {
    H.render({ document, preview });
    const revision = Number(document.revision);
    await s.send("previewCommentBoxOpen", { boxId, documentId: DOCUMENT_ID, revision }, preview);
    return { s, document, preview, passage: passage(document.getText()), revision };
  };
  const first = await send("box-1", H.words("Top", "Top words."));
  await s.send("previewCommentCreate", H.createMessage(first, "box-1"), preview);
  console.log("first comment:", last(s).ok); console.log(s.logged.map(([m, e]) => m + " " + (e && e.stack)).join("\n").slice(0, 1500));
  const second = await send("box-2", beta);
  // another writer: a reply in thread 1, and a line above the passage
  const withReply = document.getText()
    .replace(/(<\/comment>\n)(-->)/u, '$1<comment id="c_copilot" name="Copilot" date="2026-12-24T10:00:00.000Z">\nDone, see above.\n</comment>\n$2')
    .replace("# Title\n\n", "# Title\n\nA new line added above.\n\n");
  await H.change(second, withReply);
  const before = document.getText();
  await s.send("previewCommentCreate", H.createMessage(second, "box-2"), preview);
  const a = last(s);
  const now = document.getText();
  console.log("second comment: ok=", a.ok, "reason=", a.reason);
  console.log("copilot reply kept:", now.includes("Done, see above."), "| threads:", (now.match(/:thread/g) || []).length,
    "| beta marked:", /:start -->beta<!--/.test(now), "| text changed:", now !== before);
  // rewritten passage, then Select again on the new one
  console.log("--- rewritten passage then Select again");
  const third = await send("box-3", H.words("Bottom", "Bottom words."));
  await H.change(third, document.getText().replace("Bottom words.", "Closing remarks."));
  const unchanged = document.getText();
  await s.send("previewCommentCreate", H.createMessage(third, "box-3"), preview);
  const c = last(s);
  console.log("save:", c.ok, "conflict=", c.conflict, "reason=", c.reason, "| unchanged:", document.getText() === unchanged);
  const again = await send("box-4", H.words("remarks", "Closing remarks."));
  await s.send("previewCommentCreate", H.createMessage(again, "box-4"), preview);
  console.log("after Select again:", last(s).ok, "| remarks marked:", /:start -->remarks<!--/.test(document.getText()));
  console.log("warnings:", JSON.stringify(s.warnings));
}

async function matrix() {
  console.log("--- removed, or removed and written elsewhere: all must be REFUSED");
  const W = (word, line, shown) => H.words(word, line, shown);
  await run("paragraph removed, word in a new paragraph", P, beta, "# Title\n\nTop words.\n\nBottom words.\n\nSome beta here.\n", "REFUSED");
  await run("paragraph removed, word in the previous paragraph", P, beta, "# Title\n\nTop beta words.\n\nBottom words.\n", "REFUSED");
  await run("one-word paragraph removed, same word elsewhere", "# T\n\nIntro text.\n\nDone.\n\nOutro text.\n",
    W("Done", "Done."), "# T\n\nIntro text.\n\nOutro text.\n\nDone.\n", "REFUSED");
  await run("one-word paragraph removed, word inside another", "# T\n\nIntro text.\n\nDone.\n\nOutro text.\n",
    W("Done", "Done."), "# T\n\nIntro text.\n\nOutro text. Done.\n", "REFUSED");
  await run("short paragraph removed, rewritten with its word", "# T\n\nIntro.\n\nUse beta.\n\nOutro.\n",
    W("beta", "Use beta."), "# T\n\nIntro.\n\nUse gamma, not beta.\n\nOutro.\n", "REFUSED");
  await run("short paragraph replaced by another using the word", "# T\n\nIntro.\n\nThe cat sat.\n\nOutro.\n",
    W("cat", "The cat sat."), "# T\n\nIntro.\n\nThe cat slept.\n\nOutro.\n", "REFUSED");
  await run("heading removed, same heading elsewhere", "# Doc\n\n## Alpha\n\nSetup\n\nbody one.\n\n## Beta\n\nbody two.\n",
    H.block(5), "# Doc\n\n## Alpha\n\nbody one.\n\n## Beta\n\nbody two.\n\nSetup\n", "REFUSED");
  await run("block removed; twin already elsewhere", "# T\n\nOne.\n\nSame line.\n\nTwo.\n\nSame line.\n\nThree.\n",
    H.block(5), "# T\n\nOne.\n\nTwo.\n\nSame line.\n\nThree.\n", "REFUSED");
  await run("passage in twin paragraph removed", "# T\n\nOne.\n\nPick the red key.\n\nTwo.\n\nPick the red key.\n\nThree.\n",
    (src) => ({ selection: { kind: "range", start: { line: 5, endLine: 5, text: "Pick the red key.", offset: 9 }, end: { line: 5, endLine: 5, text: "Pick the red key.", offset: 12 } } }),
    "# T\n\nOne.\n\nTwo.\n\nPick the red key.\n\nThree.\n", "REFUSED");
  await run("list item removed, word in sibling", "- use the key\n- open the door\n- leave\n",
    W("key", "use the key"), "- open the door with the key\n- leave\n", "REFUSED");
  await run("table row removed, value in another row", "| n | v |\n| - | - |\n| one | yes |\n| two | no |\n| three | no |\n",
    W("yes", "| one |", "oneyes"), "| n | v |\n| - | - |\n| two | yes |\n| three | no |\n", "REFUSED");
  await run("quote removed, word in text below", "Head.\n\n> keep the token safe\n\nTail stays.\n",
    W("token", "keep the token safe"), "Head.\n\nTail stays, token.\n", "REFUSED");
  await run("sentence removed from a paragraph, word added to another sentence", "Open the valve slowly. Check the gauge twice. Close the lid firmly.\n",
    W("gauge", "Open the valve slowly. Check the gauge twice. Close the lid firmly."),
    "Open the valve slowly. Close the lid firmly near the gauge.\n", "REFUSED");
  await run("french short sentence rewritten", "# T\n\nIntro.\n\nIl faut une clef.\n\nFin.\n",
    W("clef", "Il faut une clef."), "# T\n\nIntro.\n\nElle jette la clef.\n\nFin.\n", "REFUSED");
  await run("non-latin passage removed, written elsewhere", "# T\n\nIntro.\n\n\u{1F680} launch\n\nFin.\n",
    W("launch", "\u{1F680} launch"), "# T\n\nIntro.\n\nFin.\n\nlaunch\n", "REFUSED");
  await run("code line removed, same token elsewhere in block", "```js\nlet a = 1;\nlet token = a;\nreturn a;\n```\n",
    H.code("let a = 1;\nlet token = a;\nreturn a;", 15, 20, 1, 5), "```js\nlet a = 1;\nreturn token;\n```\n", "REFUSED");
  await run("block comment: paragraph edited", P, H.block(5), P.replace("gamma", "delta"), "REFUSED");
  await run("identical list items, one removed", "- item\n- item\n- item\n", H.block(2), "- item\n- item\n", "REFUSED");

  console.log("--- controls: untouched or moved passages must be SAVED");
  await run("line added above", P, beta, "# Title\n\nNew.\n\nTop words.\n\nAlpha beta gamma.\n\nBottom words.\n", "SAVED");
  await run("CRLF to LF only", P.replace(/\n/g, "\r\n"), beta, P, "SAVED");
  await run("whole block moved", "# T\n\nOne unique.\n\nThe block.\n\nTwo unique.\n\nEnd.\n", H.block(5),
    "# T\n\nEnd.\n\nOne unique.\n\nThe block.\n\nTwo unique.\n", "SAVED");
  await run("another word of the paragraph", P, beta, P.replace("gamma", "gamma delta"), "SAVED");
  await run("another line of the code block", "```js\nlet a = 1;\nlet token = a;\nreturn a;\n```\n",
    H.code("let a = 1;\nlet token = a;\nreturn a;", 15, 20, 1, 5), "```js\nlet a = 2;\nlet token = a;\nreturn a;\n```\n", "SAVED");
}

(async () => { await reported(); await matrix(); })().catch((e) => { console.error(e); process.exit(1); });
