// CR 686, description pass (Verifier): facts the posted PR text states that verify.md does not prove.
// usage: node --import <worktree>/scripts/register-myst-patches.mjs desc-probe.mjs <worktree> <probe> [size]
// Builds: <worktree>/out/verify-base/out (base commit) and <worktree>/out (head, checked by the caller).
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";

const worktree = resolve(process.argv[2]);
const probe = process.argv[3];
const require = createRequire(join(worktree, "package.json"));
const dirs = {
  base: join(worktree, "out", "verify-base", "out", "src", "core", "render"),
  head: join(worktree, "out", "src", "core", "render"),
};
const load = (name, file) => require(join(dirs[name], `${file}.js`));
const source = readFileSync(join(worktree, "src", "core", "render", "incrementalRender.ts"), "utf8");
const expression = (name) => {
  const match = new RegExp(`^const ${name} = /(.*)/([a-z]*);$`, "mu").exec(source);
  return new RegExp(match[1], match[2]);
};
const ms = (from) => Math.round(performance.now() - from);

if (probe === "expression") {
  // The neighbouring expressions of the table of Known gaps, each alone on one size.
  const name = process.argv[4];
  const size = Number(process.argv[5]) * 1024;
  const input = {
    FOOTNOTE_SYNTAX: () => "[^".repeat(size / 2),
    DIRECTIVE_NAME_OR_LABEL: () => `:name: a${" ".repeat(size - 9)}b`,
    BRACKET_TEXT: () => "[".repeat(size),
  }[name]();
  const re = expression(name);
  const from = performance.now();
  if (re.global) Array.from(input.matchAll(re));
  else re.exec(input);
  console.log(`${name} ${re} ${input.length} characters: ${ms(from)} ms`);
}

if (probe === "anchors") {
  // normalizeAnchors on 8,000 consecutive labels with no block between them.
  const { normalizeAnchors } = load("head", "mystInlineTransforms");
  for (const count of [4000, 8000]) {
    const root = {
      type: "root",
      children: Array.from({ length: count }, (_, i) => ({ type: "mystTarget", label: `l${i}`, identifier: `l${i}` })),
    };
    const from = performance.now();
    const labels = normalizeAnchors(root);
    console.log(`normalizeAnchors, ${count} labels: ${ms(from)} ms, ${labels.size} names returned`);
  }
}

if (probe === "preview") {
  // The whole render, first and after one typed character, for the two inputs of the Summary.
  const kind = process.argv[4];
  const size = Number(process.argv[5]);
  const document = kind === "labels"
    ? Array.from({ length: size }, (_, i) => `(l${i})=\nParagraph ${i}.`).join("\n\n")
    : [...Array.from({ length: 200 }, (_, i) => `## H ${i}\n\n${"Some words of a paragraph. ".repeat(4)}`),
      "<a ".repeat(size * 1024 / 3)].join("\n\n");
  for (const name of ["base", "head"]) {
    const { renderMyst } = load(name, "mystRenderer");
    const { splitIntoRenderChunks } = load(name, "incrementalRender");
    let from = performance.now();
    const chunks = splitIntoRenderChunks(document, 1);
    const split = ms(from);
    from = performance.now();
    await renderMyst(document);
    const first = ms(from);
    from = performance.now();
    await renderMyst(`${document}x`);
    console.log(`${name} ${kind} ${size}: ${chunks?.length ?? 1} chunk(s), split ${split} ms, first render ${first} ms, after one character ${ms(from)} ms`);
  }
}

if (probe === "overflow") {
  // "Thousands of unclosed tags still overflow the stack."
  for (const name of ["base", "head"]) {
    const { renderMyst } = load(name, "mystRenderer");
    for (const [what, document] of [
      ["one line of <span>", "<span>".repeat(20000)],
      ["one <div> per line", "<div>\n".repeat(20000)],
      ["one line of <b> after words", `Words ${"<b>".repeat(20000)}`],
    ]) {
      try {
        const { html, diagnostics } = await renderMyst(document);
        console.log(`${name} ${what} x20000: rendered, ${html.length} characters, diagnostics: ${JSON.stringify(diagnostics).slice(0, 200)}`);
      } catch (error) {
        console.log(`${name} ${what} x20000: ${error.constructor.name}: ${error.message}`);
      }
    }
  }
}

if (probe === "repeated") {
  // "A label written on two paragraphs, or on two headings, still repeats its id in the page, as before."
  for (const name of ["base", "head"]) {
    const { renderMyst } = load(name, "mystRenderer");
    for (const [what, document] of [
      ["two paragraphs", "(x)=\nOne.\n\n(x)=\nTwo.\n"],
      ["two headings", "(x)=\n## One\n\n(x)=\n## Two\n"],
    ]) {
      const { html } = await renderMyst(document);
      const tags = html.match(/<[a-z0-9]+[^>]* id="x"[^>]*>/gu) ?? [];
      console.log(`${name} ${what}: ${tags.length} elements with id="x" (${tags.map((tag) => tag.split(" ")[0]).join(", ")}>)`);
    }
  }
}

if (probe === "anchors-parsed") {
  // normalizeAnchors on the parsed tree of 8,000 consecutive label lines, timed inside a whole render.
  const transforms = load("head", "mystInlineTransforms");
  const normalize = transforms.normalizeAnchors;
  transforms.normalizeAnchors = (root) => {
    const from = performance.now();
    const labels = normalize(root);
    console.log(`normalizeAnchors on the parsed tree: ${ms(from)} ms, ${labels.size} names returned`);
    return labels;
  };
  const { renderMyst } = load("head", "mystRenderer");
  for (let run = 1; run <= 3; run += 1) {
    await renderMyst(`${Array.from({ length: 8000 }, (_, i) => `(r${run}l${i})=`).join("\n")}\n\nThe block.\n`);
  }
}
