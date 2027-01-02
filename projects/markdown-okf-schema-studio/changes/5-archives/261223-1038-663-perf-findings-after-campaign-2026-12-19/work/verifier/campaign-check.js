// Recomputes the campaign figures from the two kept report.json files.
const root = "C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/663-perf-findings-after-campaign-2026-12-19/work";
const reports = { before: require(`${root}/debugger/before/report.json`), after: require(`${root}/after/report.json`) };

const figures = {};
for (const [name, report] of Object.entries(reports)) {
  console.log(`${name}: commit ${report.commit.sha.slice(0, 8)} dirty=${report.commit.dirty} failures=${report.failures.length}`);
  console.log(`  campaign options: ${JSON.stringify(report.options.documents)} ${JSON.stringify(report.options.journeys)} launches=${report.options.launches}`);
  console.log(`  load before (%): ${report.launches.map((l) => `${l.name}=${l.loadBefore}`).join(" ")}; exits ${report.launches.map((l) => l.exit).join("")}`);
  for (const document of report.documents) {
    for (const figure of document.figures) {
      const key = `${document.name} ${figure.journey}.${figure.key}`;
      (figures[key] ??= {})[name] = figure;
    }
  }
}
const first = reports.before.documents[0].figures[0];
console.log(`figure fields: ${Object.keys(first).join(",")}`);

console.log("\nfigure | before median/p95 (n) | after median/p95 (n) | median change");
for (const [key, { before, after }] of Object.entries(figures)) {
  const stats = (f) => `${f.median}/${f.p95} (${f.count ?? f.samples?.length})`;
  console.log(`${key} | ${stats(before)} | ${stats(after)} | ${(((after.median - before.median) / before.median) * 100).toFixed(1)}%`);
}

// Full page assignments and fallbacks, per launch, wherever the report holds them.
for (const [name, report] of Object.entries(reports)) {
  for (const document of report.documents) {
    for (const field of Object.keys(document)) {
      if (["name", "journeys", "launches", "counts", "sha256", "figures", "memory", "cpu"].includes(field)) continue;
      console.log(`${name} ${document.name} ${field}: ${JSON.stringify(document[field]).slice(0, 600)}`);
    }
  }
}
