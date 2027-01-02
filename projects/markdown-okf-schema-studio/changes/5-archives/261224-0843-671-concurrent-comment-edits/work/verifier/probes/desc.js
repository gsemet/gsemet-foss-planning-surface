// Verifier probe, description pass: the "Known gaps" the pull request body states.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const H = require(path.join(root, "out", "test", "session", "boxHarness.js"));
const { mergeEdit } = require(path.join(root, "out", "src", "core", "comments", "mergeEdit.js"));

async function run(name, source, passage, next) {
  const box = await H.openBox(source, passage);
  await H.change(box, next);
  await box.s.send("previewCommentCreate", H.createMessage(box), box.preview);
  const a = box.s.posted.filter((m) => m.type === "previewCommentResult").at(-1);
  const now = box.document.getText();
  console.log(`${name} | ${a.ok ? `SAVED around ${JSON.stringify(H.marked(now))}` : `REFUSED conflict=${a.conflict} unchanged=${now === next}`}`);
}

const page = (line) => `# Title\n\nTop words.\n\n${line}\n\nBottom words.\n`;
const change = (name, before, after, word, cell) =>
  run(name, page(before), H.words(word, cell ?? before, ...(cell ? [word] : [])), page(after));

(async () => {
  const PIC = "# T\n\nIntro.\n\n![logo](a.png)\n\nOutro.\n";
  await run("picture, alternative text alone changed", PIC, H.picture("a.png", 5), PIC.replace("logo", "other"));
  await run("picture, own paragraph removed, another on the old line gains it", PIC, H.picture("a.png", 5),
    "# T\n\nIntro.\n\nOutro with ![logo](a.png) here.\n");

  const tight = "Alpha beta gamma delta.";
  await run("lines next to it changed too", `Top words.\n${tight}\nBottom words.\n`, H.words("beta", tight),
    "Upper line.\nAlpha beta gamma epsilon.\nLower line.\n");
  await change("most other words changed", "Alpha beta gamma delta epsilon.", "Zulu beta kappa lambda omega.", "beta");
  await change("Hello world to Hello there", "Hello world.", "Hello there.", "Hello");

  const table = (row, head = "| Name | Value |\n| --- | --- |") => page(`${head}\n${row}`);
  await run("two-column row, other cell changed", table("| apple | fruit |"), H.words("apple", "| apple |", "apple"), table("| apple | pome |"));
  const three = (row) => table(row, "| A | B | C |\n| --- | --- | --- |");
  await run("three-column row, first cell changed", three("| apple | fruit | orchard |"), H.words("fruit", "| apple |", "fruit"),
    three("| pear | fruit | orchard |"));

  await change("German common words count", "Der Hund schläft heute nicht.", "Der Kater frisst heute nicht.", "heute");
  await change("English common words do not count", "The dog will sleep today.", "The cat will play today.", "today");
  const link = "See the [guide](x.md).";
  await run("link alone, sentence appended", page(link), H.words("guide", "See the [guide]", "See the guide."), page(`${link} More text follows.`));

  const base = "Title\n\nOne.\n\nTwo.\n";
  console.log("canvas, Copilot added lines at the writer's insertion point |",
    JSON.stringify(mergeEdit(base, "Title\n\nOne.\n\nMine.\n\nTwo.\n", "Title\n\nOne.\n\nTheirs.\n\nTwo.\n")));
})();
