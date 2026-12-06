// Compares the posted pull request body with work/pr-body.md and prints the facts the body cites.
// Usage: node prcheck.cjs <pr.json> <pr-body.md>
const fs = require("node:fs");
const [jsonPath, bodyPath] = process.argv.slice(2);
const pr = JSON.parse(fs.readFileSync(jsonPath, "utf8"));
const norm = (s) => s.replace(/\r\n/gu, "\n").replace(/\n+$/u, "");
const file = fs.readFileSync(bodyPath, "utf8");
console.log("posted body equals work/pr-body.md (line ends and final newline aside):", norm(pr.body) === norm(file));
console.log("posted chars", norm(pr.body).length, "file chars", norm(file).length);
console.log("title:", pr.title);
console.log("state:", pr.state, "draft:", pr.isDraft, "merge state:", pr.mergeStateStatus);
console.log("base:", pr.baseRefOid, "head:", pr.headRefOid);
console.log("commits:", pr.commits.map((c) => c.oid.slice(0, 8) + " " + c.messageHeadline).join(" | "));
console.log("files:", pr.files.map((f) => `${f.path} +${f.additions} -${f.deletions}`).join(" | "));
console.log("reviews:", pr.reviews.length, "review requests:", pr.reviewRequests.length, "comments:", pr.comments.length);
const checks = {};
for (const c of pr.statusCheckRollup) (checks[c.conclusion || c.state] ??= []).push(c.name || c.context);
for (const [k, v] of Object.entries(checks)) console.log("checks " + k + ":", [...new Set(v)].sort().join(", "));
const refs = pr.body.match(/\bCR-?\d+\b|change request|chantier|batch|planning|SwRS-fix|round[- ]?\d|Inspector|Verifier|Coder|work\/|C:[\\/]|\/Users\/|gsemet-foss/giu);
console.log("internal references found in the body:", refs ? refs.join(", ") : "none");
const titleRefs = pr.title.match(/\bCR-?\d+\b|chantier|batch/giu);
console.log("internal references found in the title:", titleRefs ? titleRefs.join(", ") : "none");
console.log("#numbers in the body:", (pr.body.match(/#\d+/gu) || []).join(", ") || "none");
