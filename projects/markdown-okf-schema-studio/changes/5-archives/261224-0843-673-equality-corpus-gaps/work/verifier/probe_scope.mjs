// Verifier probe, run from the CR worktree: `just ci-visual-scope`, the recipe CI runs, with the head's
// own lists, on branches of a scratch clone of the repository (out/verifier/scope-repo).
import { execFileSync, spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";

const root = process.cwd();
const HEAD = "462e7ae4a35dabd90b730eb52d62bfe29d8d4738";
const repo = path.join(root, "out", "verifier", "scope-repo");
fs.rmSync(repo, { recursive: true, force: true });
execFileSync("git", ["-c", "core.longpaths=true", "clone", "--quiet", "--shared", "--no-checkout", root, repo]);
const git = (...args) => execFileSync("git", ["-c", "user.name=probe", "-c", "user.email=probe@example.invalid", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null", ...args], { cwd: repo, encoding: "utf8" }).trim();
git("checkout", "--quiet", "--detach", HEAD);

const write = (file, text) => { fs.mkdirSync(path.dirname(path.join(repo, file)), { recursive: true }); fs.appendFileSync(path.join(repo, file), text); };
const commit = (message) => { git("add", "-A"); git("commit", "--quiet", "-m", message); };

function scope(base, event = "pull_request") {
  const env = { ...process.env, GITHUB_EVENT_NAME: event };
  delete env.GITHUB_BASE_REF;
  const result = spawnSync("just", ["ci-visual-scope", base], { cwd: repo, env, encoding: "utf8" });
  const stderr = result.stderr.split(/\r?\n/u).filter(Boolean);
  return `exit ${result.status}; stdout [${result.stdout.trim().split(/\r?\n/u).join(" ")}]; last: ${stderr.at(-1)}`;
}

function change(label, edit, { prepare, event } = {}) {
  git("checkout", "--quiet", "--force", "--detach", HEAD);
  git("clean", "-qfd");
  if (prepare) { prepare(); commit("prepare"); }
  const base = git("rev-parse", "HEAD");
  edit();
  commit("change");
  console.log(`${label}\n    ${scope(base, event)}`);
}

const note = "\nprobe\n";
change("visual list path (src/core/render/incrementalRender.ts)", () => write("src/core/render/incrementalRender.ts", "\n// probe\n"));
change("only docs/how-we-test.md", () => write("docs/how-we-test.md", note));
change("only docs/user/review-comments.md", () => write("docs/user/review-comments.md", note));
change("only scripts/equality-scope-paths.txt", () => write("scripts/equality-scope-paths.txt", "# probe\n"));
change("a document on neither list (CONTRIBUTING.md)", () => write("CONTRIBUTING.md", note));
change("a neighbour (docs/user/review-comments.mdx)", () => write("docs/user/review-comments.mdx", note));
change("shipped document renamed away (old path)", () => git("mv", "docs/how-we-test.md", "docs/how-we-tested.md"));
change("file renamed into a shipped path (new path)", () => git("mv", "docs/user/elsewhere.md", "docs/user/review-comments.md"),
  { prepare: () => git("mv", "docs/user/review-comments.md", "docs/user/elsewhere.md") });
change("shipped document deleted", () => git("rm", "--quiet", "docs/user/review-comments.md"));
change("visual path and shipped document", () => { write("src/core/render/incrementalRender.ts", "\n// probe\n"); write("docs/how-we-test.md", note); });
change("event push, document on neither list", () => write("CONTRIBUTING.md", note), { event: "push" });
change("event workflow_dispatch, document on neither list", () => write("CONTRIBUTING.md", note), { event: "workflow_dispatch" });

git("checkout", "--quiet", "--force", "--detach", HEAD);
console.log(`empty diff\n    ${scope(HEAD)}`);
console.log(`unknown base\n    ${scope("origin/no-such-branch")}`);
for (const list of ["scripts/equality-scope-paths.txt", "scripts/visual-scope-paths.txt"]) {
  const file = path.join(repo, list);
  const content = fs.readFileSync(file, "utf8");
  fs.rmSync(file);
  console.log(`${list} missing\n    ${scope(HEAD)}`);
  fs.writeFileSync(file, "# no entry\n\n");
  console.log(`${list} empty\n    ${scope(HEAD)}`);
  fs.writeFileSync(file, content);
}
