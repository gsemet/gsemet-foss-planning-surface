// Verifier probe for C1, C2 and C3, independent of the CR's tests.
// Usage: node probe.js <checkout under test> <new scratch folder>
// git runs with no system or global configuration, attributes or excludes of this machine.
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const [repo, scratch] = process.argv.slice(2).map((p) => path.resolve(p));
fs.rmSync(scratch, { recursive: true, force: true });
fs.mkdirSync(path.join(scratch, "template"), { recursive: true });
fs.writeFileSync(path.join(scratch, "empty"), "");
const env = Object.fromEntries(Object.entries(process.env).filter(([n]) => !n.startsWith("GIT_")));
Object.assign(env, { GIT_CONFIG_NOSYSTEM: "1", GIT_CONFIG_GLOBAL: path.join(scratch, "empty"), GIT_ATTR_NOSYSTEM: "1", XDG_CONFIG_HOME: path.join(scratch, "xdg") });
const git = (cwd, ...args) => spawnSync("git", args, { cwd, env, encoding: "utf8", maxBuffer: 1e8 });

console.log("checkout HEAD", git(repo, "rev-parse", "HEAD").stdout.trim());

console.log("\n== C1: git check-attr on every tracked file of vendor/");
const files = git(repo, "ls-files", "-z", "--", "vendor").stdout.split("\0").filter(Boolean);
const fields = git(repo, "check-attr", "-z", "diff", "text", "linguist-vendored", "--", ...files).stdout.split("\0");
const values = {};
for (let i = 0; i + 2 < fields.length; i += 3) (values[fields[i]] ??= {})[fields[i + 1]] = fields[i + 2];
for (const f of files) console.log(`${f}  diff=${values[f].diff} text=${values[f].text} linguist-vendored=${values[f]["linguist-vendored"]}`);
console.log(`files=${files.length} diff-unset=${files.filter((f) => values[f].diff === "unset").length}`);

console.log("\n== C2: temporary repository with this checkout's .gitattributes, real vendor files");
const work = path.join(scratch, "c2");
git(scratch, "init", "--quiet", `--template=${path.join(scratch, "template")}`, work);
const copy = (f) => { fs.mkdirSync(path.dirname(path.join(work, f)), { recursive: true }); fs.copyFileSync(path.join(repo, f), path.join(work, f)); };
copy(".gitattributes");
files.forEach(copy);
git(work, "add", "--all");
git(work, "-c", "user.name=probe", "-c", "user.email=probe@example.invalid", "commit", "--quiet", "-m", "base");
const edit = (f, from, to) => { const t = fs.readFileSync(path.join(work, f), "latin1"); if (!from.test(t)) throw new Error(`no match in ${f}`); fs.writeFileSync(path.join(work, f), t.replace(from, to), "latin1"); };
edit("vendor/drawio/SOURCE.json", /"sha256": "[0-9a-f]{64}"/, `"sha256": "${"0".repeat(64)}"`);
edit("vendor/gitleaks/SOURCE.json", /"tag": "[^"]*"/, '"tag": "v0.0.0-changed"');
fs.appendFileSync(path.join(work, "vendor/drawio/viewer-static.min.js"), "\n/* changed */\n");
fs.appendFileSync(path.join(work, "vendor/drawio/stencils.min.js"), "\n/* changed */\n");
for (const f of ["vendor/drawio/SOURCE.json", "vendor/gitleaks/SOURCE.json", "vendor/drawio/viewer-static.min.js", "vendor/drawio/stencils.min.js"]) {
  const out = git(work, "diff", "--no-color", "--no-ext-diff", "--", f).stdout.split("\n").filter((l) => !/^ /.test(l)).map((l) => l.slice(0, 150));
  console.log(`--- ${f}\n${out.join("\n").trimEnd()}`);
}
console.log("numstat:\n" + git(work, "diff", "--numstat").stdout.trimEnd());

console.log("\n== C3: temporary repository with this checkout's .gitignore files, git check-ignore");
const ig = path.join(scratch, "c3");
git(scratch, "init", "--quiet", `--template=${path.join(scratch, "template")}`, ig);
const rules = git(repo, "ls-files", "-z").stdout.split("\0").filter((f) => path.posix.basename(f) === ".gitignore");
for (const f of rules) { fs.mkdirSync(path.dirname(path.join(ig, f)), { recursive: true }); fs.copyFileSync(path.join(repo, f), path.join(ig, f)); }
console.log("ignore files copied:", rules.join(", "));
for (const f of [".env", ".env.local", "examples/embed-vite/.env", "examples/embed-vite/.env.local", "src/core/.env", "example.env", "examples/embed-vite/example.env"]) {
  const r = git(ig, "check-ignore", "-v", "--no-index", "--", f);
  console.log(`${f}  exit=${r.status}  ${r.status === 0 ? "ignored by " + r.stdout.split("\t")[0] : "not ignored"}`);
}
console.log("tracked files matching .env:", git(repo, "ls-files", "--", ".env", ".env.*", "**/.env", "**/.env.*").stdout.trim() || "none");
fs.rmSync(scratch, { recursive: true, force: true });
