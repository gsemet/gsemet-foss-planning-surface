// first differing part of the two DOM strings of a result, local paths removed: node domdiff.cjs <result.json> <name...>
"use strict";
const [file, ...names] = process.argv.slice(2);
const strip = (s) => s.replace(/ data-sphinx-[a-z-]+="[^"]*"/g, "").replace(/ (data-sphinx-source-file|data-sphinx-preview-document)="[^"]*"/g, "")
  .replace(/(file:|[A-Za-z]:)[^"]*?(doc[.]md|a[.]png)/g, "$2");
for (const r of require(file)) {
  if (!names.includes(r.name) || !r.domDiff) continue;
  const a = strip(r.domDiff.before), b = strip(r.domDiff.after);
  let i = 0; while (i < a.length && a[i] === b[i]) i++;
  let j = 0; while (j < a.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
  console.log("##", r.name, "equal after stripping:", a === b);
  if (a !== b) { console.log("  src:", JSON.stringify(a.slice(Math.max(0, i - 120), Math.min(a.length, a.length - j + 80)).slice(0, 500)));
    console.log("  new:", JSON.stringify(b.slice(Math.max(0, i - 120), Math.min(b.length, b.length - j + 80)).slice(0, 500))); }
}
