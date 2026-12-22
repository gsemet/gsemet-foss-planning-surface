// Full page assignments, in-place patches and thread fallbacks of each journey, from the raw launch reports.
const root = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-663/out/reports/perf-campaign";
for (const run of ["20261222-191731-b25bc32e", "20261222-221429-50b826b5"]) {
  console.log(run);
  for (const name of ["2m-1", "2m-2", "2m-3", "500k-1", "500k-2", "500k-3"]) {
    const report = require(`${root}/${run}/launches/${name}.json`);
    const line = ["comment", "thread"].map((journey) => {
      const renders = report[journey]?.renders;
      if (!renders) return `${journey}: not recorded`;
      const delta = (key) => renders.after[key] - renders.before[key];
      return `${journey}: reloads ${delta("reloads")} patches ${delta("patches")} threadChangeFallbacks ${delta("threadChangeFallbacks")}`;
    });
    console.log(`  ${name}  ${line.join("  |  ")}`);
  }
}
