// Read-only: the judge of scripts/audit-shipped.mjs on an `npm audit --json` report and the package
// lists of earlier builds (no build here).
//   node judge-audit.mjs <worktree> <report.json> <vsix.json> <embed.json> <canvas.json>
import { readFileSync } from "node:fs";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const [worktree, reportFile, ...listFiles] = process.argv.slice(2);
const audit = await import(pathToFileURL(path.join(worktree, "scripts/audit-shipped.mjs")).href);
const read = (file) => readFileSync(file, "utf8");
const lists = listFiles.map((file) => ({ label: path.basename(file, ".json"), packages: JSON.parse(read(file)).packages }));
const { failures, notes } = audit.judge({
  report: audit.parseReport(read(reportFile)),
  lists,
  installed: audit.lockedVersions(JSON.parse(read(path.join(worktree, "package-lock.json")))),
  records: audit.parseRecords(read(path.join(worktree, audit.RECORDS))),
});
for (const note of notes) console.log(`note: ${note}`);
for (const failure of failures) console.log(`FAILURE: ${failure}`);
console.log(`failures: ${failures.length}`);
