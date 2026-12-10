// Verifier probe of CR-588 claims, against the compiled code of the worktree given as argv[2].
// Run: node --import <wt>/scripts/register-myst-patches.mjs core-probe.js <wt> <before-wt>
const fs = require("node:fs");
const path = require("node:path");
const wt = process.argv[2];
const base = process.argv[3];
const out = (root, m) => require(path.join(root, "out", m));

const { readThreadSource } = out(wt, "src/core/comments/inFileSource.js");
const { serializeThreadBlock, markerText } = out(wt, "src/core/comments/inFileFormat.js");
const { codeTargetAt } = out(wt, "src/core/comments/codeTarget.js");
const { planMarkerRepair } = out(wt, "src/core/comments/inFileRepair.js");
const { renderMyst } = out(wt, "src/core/render/mystRenderer.js");
const { applyTextEdits } = out(wt, "src/core/edits/textEdit.js");
const { isPageToHostMessage } = out(wt, "src/core/protocol/pageToHost.js");

let failures = 0;
const check = (name, ok, detail = "") => {
  if (!ok) failures += 1;
  console.log(`${ok ? "PASS" : "FAIL"} ${name}${detail ? " :: " + detail : ""}`);
};
const msg = (body) => ({ id: "c_00000001", author: "Ada", createdAt: "2026-12-10T10:00:00.000Z", body });
const block = (id, target, eol = "\n") => serializeThreadBlock(id, false, [msg("why?")], eol, target);
const wrap = (inner, threadBlock, id = "t_00000001", eol = "\n") =>
  [markerText(id, "start"), "", ...inner.split("\n"), "", markerText(id, "end"), "", ...threadBlock.split(eol), ""].join(eol);
const fence = (code, info = "py") => "```" + info + "\n" + code + "\n```";
const read = async (source) => (await readThreadSource(source)).threads[0];

async function main() {
  console.log("== shipped examples");
  for (const file of ["docs/user/review-comments.md", "skills/writing-for-markdown-okf-schema-studio/references/examples.md"]) {
    const text = fs.readFileSync(path.join(wt, file), "utf8").replace(/\r\n/g, "\n");
    const examples = [...text.matchAll(/^(````)markdown\n([\s\S]*?)\n\1$/gm)].map((m) => m[2]).filter((s) => s.includes("<target "));
    check(`${file}: one example with a target`, examples.length === 1, `found ${examples.length}`);
    for (const example of examples) {
      const t = await read(example);
      check(`${file}: thread valid and target found at start`, !!t && !t.reason && t.found?.exact === true,
        JSON.stringify({ reason: t?.reason, found: t?.found, target: t?.target }));
    }
  }

  console.log("== round trip of hostile text");
  const hostile = "a --> b </comment> </target> &amp; <x>\n\ttab  trailing  \n\u{1F600} end";
  for (const eol of ["\n", "\r\n"]) {
    const code = "zero\n" + hostile + "\nlast";
    const from = code.indexOf("a -->");
    const target = codeTargetAt(code, 1, from, from + hostile.length);
    const source = wrap(fence(code), block("t_00000001", target, eol), "t_00000001", eol).replace(/\r\n|\n/g, eol);
    const t = await read(source);
    check(`round trip eol=${JSON.stringify(eol)}`, !t.reason && JSON.stringify(t.target) === JSON.stringify(target) && t.found?.exact === true,
      JSON.stringify({ reason: t.reason, end: t.target?.end, found: t.found }));
  }
  const emoji = "x = '\u{1F600}' + y";
  const e = codeTargetAt(emoji, 1, emoji.indexOf("+"), emoji.indexOf("+") + 1);
  check("an emoji counts one column", e.start.column === 9, JSON.stringify(e.start));

  console.log("== unreadable <target> forms make the thread block not valid, never rewritten");
  const code = "answer = 42";
  const good = '<target kind="code" block="1" start="1:1" end="1:6">\nanswer\n</target>';
  const comment = '<comment id="c_00000001" name="Ada" date="2026-12-10T10:00:00.000Z">\nwhy?\n</comment>';
  const raw = (...parts) => wrap(fence(code), ["<!-- COMMENT:t_00000001:thread", ...parts.join("\n").split("\n"), "-->"].join("\n"));
  check("control: well formed is anchored", !(await read(raw(good, comment))).reason);
  const bad = {
    "unknown attribute": good.replace('kind="code"', 'kind="code" extra="1"'),
    "unknown kind": good.replace('"code"', '"image"'),
    "block 0": good.replace('block="1"', 'block="0"'),
    "position not line:column": good.replace('start="1:1"', 'start="1"'),
    "end before start": good.replace('end="1:6"', 'end="1:0"'),
    "end line before start": good.replace('start="1:1" end="1:6"', 'start="2:1" end="1:6"'),
    "empty body": good.replace("answer\n", ""),
    "over long body": good.replace("answer\n", "x".repeat(10001) + "\n"),
    "second target": good + "\n" + good,
  };
  for (const [name, target] of Object.entries(bad)) {
    const source = raw(target, comment);
    const t = await read(source);
    const repaired = applyTextEdits(source, await planMarkerRepair(source));
    check(`${name}: not valid and not rewritten`, !!t.reason && repaired === source, JSON.stringify(t.reason));
  }
  const after = await read(raw(comment, good));
  check("target after a comment: not valid", !!after.reason, JSON.stringify(after.reason));
  const none = await read(raw(comment));
  check("no target: whole-block thread, anchored", !none.reason && !none.target);
  const exact10000 = await read(raw(good.replace("answer\n", "x".repeat(10000) + "\n"), comment));
  check("body of exactly 10000 is valid", !exact10000.reason);

  console.log("== finding the target again");
  const aim = (codeText, needle, line) => {
    const lines = codeText.split("\n");
    const from = lines.slice(0, line - 1).join("\n").length + (line > 1 ? 1 : 0) + lines[line - 1].indexOf(needle);
    return codeTargetAt(codeText, 1, from, from + needle.length);
  };
  const find = async (now, target) => (await read(wrap(fence(now), block("t_00000001", target)))).found;
  const lineOf = (now, found) => now.slice(0, found.from).split("\n").length;
  const t2 = aim("a\nfoo\nb", "foo", 2);
  let now = "a\nfoo\nb";
  check("found at start", (await find(now, t2))?.exact === true);
  now = "n1\nn2\nn3\na\nfoo\nb";
  let f = await find(now, t2);
  check("found once elsewhere after lines inserted above", f && lineOf(now, f) === 5 && !f.exact, JSON.stringify(f));
  // stored 10:1; occurrences before and after, none at start
  const stored = { kind: "code", block: 1, start: { line: 5, column: 1 }, end: { line: 5, column: 3 }, text: "foo" };
  now = "x\nx\nx\nfoo\nx\nx\nx\nx\nfoo";
  f = await find(now, stored);
  check("two occurrences, nearer one before is used", f && lineOf(now, f) === 4, JSON.stringify(f && lineOf(now, f)));
  now = "foo\nx\nx\nx\nx\nfoo";
  f = await find(now, stored);
  check("two occurrences, nearer one after is used", f && lineOf(now, f) === 6, JSON.stringify(f && lineOf(now, f)));
  // stored offset of 3:1 in "foo\nz\nz..": make two equal distances
  now = "foo\nq\nfoo"; // offsets 0 and 6
  const mid = { kind: "code", block: 1, start: { line: 1, column: 4 }, end: { line: 1, column: 6 }, text: "foo" };
  now = "fooabcfoo"; // occurrences at 0 and 6, stored at column 4 = offset 3
  f = await find(now, mid);
  check("equal distance: the one after is used", f && f.from === 6, JSON.stringify(f));
  check("not found when deleted", (await find("a\nbar\nb", t2)) === undefined);
  const named = { ...t2, block: 2 };
  check("not found when the rank names no code block", (await find("a\nfoo\nb", named)) === undefined);
  const two = ":::{note}\n" + fence("a\nbar\nb") + "\n\n" + fence("a\nfoo\nb") + "\n:::";
  check("same text in another code block is never used", (await read(wrap(two, block("t_00000001", t2)))).found === undefined);
  check('block="2" in an admonition with two code blocks', (await read(wrap(two, block("t_00000001", named)))).found?.exact === true);

  console.log("== which blocks count in the rank");
  const aimed = (n) => ({ ...aim("target_here", "target_here", 1), block: n });
  const uncounted = ["```mermaid\ngraph TD; A-->B\n```", "```{mermaid}\ngraph TD; A-->B\n```", "$$\nx=1\n$$",
    "```{math}\nx=1\n```", "```{literalinclude} nothing.py\n```", "```{code-block} mermaid\ngraph TD; A-->B\n```"];
  for (const other of uncounted) {
    const inner = "::::{note}\n" + other + "\n\n" + fence("target_here") + "\n::::";
    const t = await read(wrap(inner, block("t_00000001", aimed(1))));
    check(`not counted: ${JSON.stringify(other.split("\n")[0])}`, !t.reason && t.found?.exact === true, JSON.stringify({ r: t.reason, f: t.found }));
  }
  const counted = ["```{code} py\nzz\n```", "```{code-block} py\nzz\n```", "```{sourcecode} py\nzz\n```",
    "```{code-cell} python\nzz\n```", "~~~py\nzz\n~~~", "    zz"];
  for (const other of counted) {
    const inner = "::::{note}\n" + other + "\n\ntext\n\n" + fence("target_here") + "\n::::";
    const t = await read(wrap(inner, block("t_00000001", aimed(2))));
    check(`counted: ${JSON.stringify(other.split("\n")[0])}`, !t.reason && t.found?.exact === true, JSON.stringify({ r: t.reason, f: t.found, codes: t.codes }));
    const self = await read(wrap(other.replace("zz", "target_here"), block("t_00000001", aimed(1))));
    check(`takes a target itself: ${JSON.stringify(other.split("\n")[0])}`, !self.reason && self.found?.exact === true, JSON.stringify({ r: self.reason, f: self.found }));
  }

  console.log("== render invariance (thread vs no thread, marker elements removed)");
  const norm = (html) => html.replace(/<span[^>]*data-okf-comment-(start|end)="[^"]*"[^>]*><\/span>/g, "")
    .replace(/<div[^>]*data-okf-comment-(start|end)="[^"]*"[^>]*><\/div>/g, "")
    .replace(/<!--[\s\S]*?-->/g, "").replace(/\s*data-(source-)?(end-)?line(-end)?="\d+"/g, "").replace(/\n+/g, "\n").trim();
  const constructs = {
    fenced: fence("target_here"), tilde: "~~~py\ntarget_here\n~~~", indented: "    target_here",
    "code-block": "```{code-block} py\ntarget_here\n```", code: "```{code} py\ntarget_here\n```",
    sourcecode: "```{sourcecode} py\ntarget_here\n```", "code-cell": "```{code-cell} python\ntarget_here\n```",
    "list item": "- item\n\n  ```py\n  target_here\n  ```", admonition: ":::{note}\n" + fence("target_here") + "\n:::",
  };
  for (const [name, inner] of Object.entries(constructs)) {
    const withThread = wrap(inner, block("t_00000001", aimed(1)));
    const a = norm((await renderMyst(withThread)).html);
    const b = norm((await renderMyst(inner + "\n")).html);
    const t = await read(withThread);
    check(`render invariance + found: ${name}`, a === b && t.found?.exact === true, a === b ? "" : JSON.stringify({ a, b }).slice(0, 500));
  }

  console.log("== code holding comments and the documented marker example");
  for (const [name, codeText] of Object.entries({
    "html comment in code": "<!-- hello --> world",
    "marker example in code": "<!-- COMMENT:t_99999999:start -->x<!-- COMMENT:t_99999999:end --> world",
    "todo in code": "<!-- TODO: x --> world",
  })) {
    const target = aim(codeText, "world", 1);
    const source = wrap(fence(codeText, "html"), block("t_00000001", target));
    const all = (await readThreadSource(source)).threads;
    check(name, all.length === 1 && !all[0].reason && all[0].found?.exact === true, JSON.stringify(all.map((x) => [x.id, x.reason, x.found])));
  }

  console.log("== older Studio (base build) on a file with a target");
  if (base) {
    const old = out(base, "src/core/comments/inFileSource.js");
    const oldRepair = out(base, "src/core/comments/inFileRepair.js");
    const source = wrap(fence(code), block("t_00000001", aim(code, "answer", 1)));
    const t = (await old.readThreadSource(source)).threads[0];
    const repaired = applyTextEdits(source, await oldRepair.planMarkerRepair(source));
    check("base build: orphaned, thread block not valid, file not rewritten", !!t.reason && repaired === source, JSON.stringify(t.reason));
  }

  console.log("== repair keeps the <target> byte for byte (a misplaced start marker before a heading)");
  {
    const target = aim(code, "answer", 1);
    const threadBlock = block("t_00000001", target);
    const misplaced = "Intro " + markerText("t_00000001", "start") + "\n\n## Head\n\n" + fence(code) + "\n\n" + markerText("t_00000001", "end") + "\n\n" + threadBlock + "\n";
    const edits = await planMarkerRepair(misplaced);
    const repaired = applyTextEdits(misplaced, edits);
    check("repair moves the marker and keeps the thread block, target included", edits.length > 0 && repaired !== misplaced && repaired.endsWith(threadBlock + "\n"), "edits=" + edits.length);
  }

  console.log("== create message validation");
  const message = { type: "previewCommentCreate", documentId: "d", revision: 1, requestId: 1,
    selection: { kind: "block", line: 1, endLine: 3 }, target: aim(code, "answer", 1), body: "q" };
  check("valid message accepted", isPageToHostMessage(message) === true);
  check("message without target accepted", isPageToHostMessage({ ...message, target: undefined }) === true);
  for (const target of [null, "x", { ...message.target, kind: "text" }, { ...message.target, block: 0 },
    { ...message.target, text: "" }, { ...message.target, text: "x".repeat(10001) }, { ...message.target, end: { line: 1, column: 0 } }]) {
    check(`dropped: ${JSON.stringify(target).slice(0, 60)}`, isPageToHostMessage({ ...message, target }) === false);
  }

  console.log(`\n${failures} failure(s)`);
  process.exitCode = failures ? 1 : 0;
}
main().catch((error) => { console.error(error); process.exitCode = 2; });
