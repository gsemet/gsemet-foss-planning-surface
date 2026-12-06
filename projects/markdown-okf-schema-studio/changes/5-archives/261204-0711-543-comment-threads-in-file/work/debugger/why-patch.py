# CR-543, order O-94: writes a copy of live.cjs whose head page bundle logs, at each width measure, whether the
# kept verdicts still hold and which root attribute differs (in memory; no project file is changed).
# Usage: python why-patch.py live.cjs <scratch>/why.cjs ; then run why.cjs as live.cjs (cases a,chead).
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def swap(old, new):
    global s
    if old not in s:
        raise SystemExit("missing: " + old)
    s = s.replace(old, new, 1)
plugin = r'''
  const why = { name: "why", setup(build) { build.onLoad({ filter: /widthVerdicts[.]ts$/ }, (args) => {
    const source = fs.readFileSync(args.path, "utf8");
    const marker = "    keep(wrappers) {";
    const contents = source.replace(marker, marker + `
      {
        const now = surroundings();
        const kept = verdicts.size === 0 ? 0 : wrappers.filter((w) => verdicts.has(w) && verdictSource(w) === verdicts.get(w)).length;
        let diff: string[] = [];
        if (environment && now !== environment) {
          const a = JSON.parse(environment) as unknown[], b = JSON.parse(now) as unknown[];
          const sa = a.map(String), sb = b.map(String);
          diff = [...sb.filter((x) => !sa.includes(x)).map((x) => "+" + x.slice(0, 90)), ...sa.filter((x) => !sb.includes(x)).map((x) => "-" + x.slice(0, 90))];
        }
        (window as any).__why?.push(JSON.stringify({ wrappers: wrappers.length, stored: verdicts.size, sameContent: kept, environment: now === environment ? "same" : "differs", diff }));
      }`);
    if (contents === source) throw new Error("no keep() to instrument");
    return { contents, loader: "ts" };
  }); } };
'''
call = "  const bundle = await esbuild.build({ plugins, "
swap(call, plugin.strip("\n") + "\n" + "  const bundle = await esbuild.build({ plugins: [...plugins, why], ")
swap("    const cpuBefore = cpuTimes();\n", "    await page.evaluate(() => { window.__why = []; });\n    const cpuBefore = cpuTimes();\n")
swap("    // checks: the action did what it names\n", "    console.log(`== ${kind} ${mode} git=${GIT || \"no\"}`);\n    for (const line of await page.evaluate(() => window.__why)) console.log(\"   \" + line);\n")
swap("    // warm-up, discarded: module loading, JIT and the renderer's caches of both trees\n    for (const kind of CASES) await measure(browser, kind, MODES[0]);\n", "")
open(dst, "w", encoding="utf-8").write(s)
