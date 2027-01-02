// Loaded with NODE_OPTIONS: records every process that runs npm-check-updates.
const fs = require("node:fs");
const path = require("node:path");
const script = process.argv[1] || "";
if (/npm-check-updates|[\\/]ncu$/.test(script)) {
  let folder = path.dirname(fs.realpathSync(script));
  while (!fs.existsSync(path.join(folder, "package.json"))) folder = path.dirname(folder);
  const manifest = JSON.parse(fs.readFileSync(path.join(folder, "package.json"), "utf8"));
  fs.appendFileSync(process.env.NCU_LOG,
    `${manifest.name}@${manifest.version} | ${script} | cwd=${process.cwd()} | ${process.argv.slice(2).join(" ")}\n`);
}
