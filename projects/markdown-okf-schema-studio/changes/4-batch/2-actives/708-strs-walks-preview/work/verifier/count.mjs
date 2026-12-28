// Verifier C1, C11, C14, C15: counts from git objects of two revisions. Run from the worktree root:
// node <this file> <base> <head>
import { execFileSync } from "node:child_process";

const git = (...args) => execFileSync("git", args, { encoding: "utf8", maxBuffer: 128 * 1024 * 1024 });
const [base, head] = process.argv.slice(2);

function read(rev) {
  const files = git("ls-tree", "-r", "--name-only", rev, "requirements/tiers").split("\n").filter((f) => /\/(St|Sw)RS-.*\.md$/.test(f));
  const reqs = files.map((file) => {
    const text = git("show", `${rev}:${file}`).replaceAll("\r\n", "\n");
    const front = text.split("\n---\n")[0];
    const id = /^id: (\S+)/m.exec(front)[1];
    const lifecycle = /^req_lifecycle: (\S+)/m.exec(front)?.[1];
    const block = /^scenarios:\n((?:[- ] .*\n?)+)/m.exec(front)?.[1] ?? "";
    const fromFront = [...block.matchAll(/^- id: (S\d+)/gm)].map((m) => m[1]);
    const fromBody = [...text.matchAll(/^### Scenario (S\d+)/gm)].map((m) => m[1]);
    const scenarios = id.startsWith("StRS") ? fromFront : [...new Set([...fromFront, ...fromBody])];
    return { id, file, lifecycle, scenarios, exempt: /^acceptance_exemption: true/m.test(front), text };
  });
  const marks = [];
  let lines = "";
  try {
    lines = git("grep", "-n", "-E", "@(tests|accepts)_req", rev, "--", "test", "sphinx", "scripts", "src");
  } catch (error) { lines = error.stdout; }
  for (const line of lines.split("\n")) {
    const m = /^[^:]+:([^:]+):(\d+):\s*(?:\/\/|#|\*|\/\*\*)\s*@(tests|accepts)_req\s+(.*)$/.exec(line);
    if (!m) continue;
    for (const ref of m[4].matchAll(/((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)#(S\d+)/g)) marks.push({ file: m[1], line: +m[2], verb: m[3], key: `${ref[1]}#${ref[2]}` });
  }
  return { reqs, marks };
}

const summary = {};
for (const [name, rev] of [["base", base], ["head", head]]) {
  const { reqs, marks } = read(rev);
  const live = reqs.filter((r) => r.lifecycle !== "deprecated" && r.lifecycle !== "retired");
  const paths = live.filter((r) => r.id.startsWith("StRS")).flatMap((r) => r.scenarios.map((s) => `${r.id}#${s}`));
  const tested = new Set(marks.filter((m) => m.verb === "tests" && !m.file.startsWith("test/integration/")).map((m) => m.key));
  const accepted = new Set(marks.filter((m) => m.verb === "accepts").map((m) => m.key));
  const preview = paths.filter((p) => p.includes("-PREVIEW-"));
  const strs = live.filter((r) => r.id.startsWith("StRS-MDOKFSTUDIO-PREVIEW-"));
  console.log(`== ${name} ${rev}`);
  console.log(`preview StRS ${strs.length}, paths ${preview.length}, tested ${preview.filter((p) => tested.has(p)).length}, accepted ${preview.filter((p) => accepted.has(p)).length}`);
  summary[name] = { noTest: paths.filter((p) => !tested.has(p)).length, noAccept: paths.filter((p) => !accepted.has(p)).length, strs: live.filter((r) => r.id.startsWith("StRS")) };
  console.log(`all scopes: paths ${paths.length}, without Tested by ${summary[name].noTest}, without Accepted by ${summary[name].noAccept}`);
  const swrs = live.filter((r) => r.id.startsWith("SwRS-MDOKFSTUDIO-PREVIEW-"));
  const scen = swrs.flatMap((r) => r.scenarios.map((s) => `${r.id}#${s}`));
  const any = new Set(marks.map((m) => m.key));
  const unmarked = scen.filter((s) => !any.has(s));
  console.log(`preview SwRS ${swrs.length}, scenarios ${scen.length}, with no test marker ${unmarked.length} ${unmarked.join(" ").replaceAll("SwRS-MDOKFSTUDIO-", "")}`);
  console.log(`StRS with acceptance_exemption: true: ${reqs.filter((r) => r.exempt).length}`);
  if (name === "head") {
    for (const p of preview) {
      const where = (verb) => [...new Set(marks.filter((m) => m.key === p && m.verb === verb).map((m) => m.file.replace("test/", "")))].join(", ");
      console.log(`${p.replace("StRS-MDOKFSTUDIO-", "")} | tests: ${where("tests")} | accepts: ${where("accepts")}`);
    }
  }
}
// C15: written text of the StRS, generated links block left out.
const written = (r) => r.text.replace(/<!-- okf:links:start[\s\S]*?okf:links:end -->/g, "").replace(/^(derived_by|tested_in_files|implemented_in_files|accepted_in_files):\n(?:- .*\n)+/gm, "");
const before = new Map(summary.base.strs.map((r) => [r.id, written(r)]));
console.log(`StRS whose written text differs: ${summary.head.strs.filter((r) => before.get(r.id) !== written(r)).map((r) => r.id).join(" ")}`);
