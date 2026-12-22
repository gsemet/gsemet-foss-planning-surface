// Times of each round of each thread action, 2 MB launches of the after run, from the raw launch reports.
const root = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-663/out/reports/perf-campaign/20261222-221429-50b826b5/launches";
const median = (values) => { const s = [...values].sort((a, b) => a - b); const m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
const all = {};
for (const name of ["2m-1", "2m-2", "2m-3"]) {
  const thread = require(`${root}/${name}.json`).thread;
  for (const key of ["firstAction", "reply", "delete"]) {
    const value = thread[key];
    const times = Array.isArray(value) ? value : value.samples ?? value.times ?? value.values;
    console.log(name, key, JSON.stringify(times ?? value));
    if (times) times.forEach((time, round) => (((all[key] ??= [])[round] ??= []).push(typeof time === "number" ? time : time.ms)));
  }
}
for (const [key, rounds] of Object.entries(all)) console.log(key, "median per round:", rounds.map((r) => Math.round(median(r))).join(", "), "| min-max:", rounds.map((r) => `${Math.round(Math.min(...r))}-${Math.round(Math.max(...r))}`).join(", "));
