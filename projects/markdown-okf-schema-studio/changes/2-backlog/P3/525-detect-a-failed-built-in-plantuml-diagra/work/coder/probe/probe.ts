/**
 * CR-525 probe: draws the corpus (corpus.ts) with the bundled PlantUML engine, in the real preview
 * page in headless Chromium (as test/page/plantumlErrorPicture.test.ts does), in the light and dark
 * modes, twice (the second run in reverse order), and tests every mark of the SVG string, other than
 * the text content of <text>, as a candidate failure signal.
 *
 * Not a repository file: copy probe.ts and corpus.ts to the git-ignored out/cr525/src/ of the
 * worktree, bundle with esbuild to out/cr525/page/probe.js and run it from the worktree root:
 *   node --import ./scripts/register-myst-patches.mjs out/cr525/page/probe.js --out <folder>
 * Options: --extra <file.json> adds sources: [{ "id", "group": "fail"|"drawn", "kind"?, "expect"?, "source" }].
 * --smoke runs a few cases only (a check of the probe, not a result).
 */
import { execFileSync } from "node:child_process";
import * as crypto from "node:crypto";
import * as fs from "node:fs";
import * as path from "node:path";
import { pathToFileURL } from "node:url";
import * as zlib from "node:zlib";

import { build } from "esbuild";
import { chromium, type Browser, type Page } from "playwright-core";

import type { ExportSnapshot } from "../../../src/core/export/exportSnapshot";
import { buildHtmlExport } from "../../../src/core/export/htmlExport";
import { openPreviewPage } from "../../../test/page/chartPage";
import { BANNER_MSG, chromiumTestCases, fixtureCases, staticCases, themeCases, type Case, type Kind, type State } from "./corpus";

const ROOT = path.resolve(__dirname, "../../..");
const BATCH = 150;
const WAIT = { timeout: 900_000, polling: 250 };
const MODES = ["light", "dark"] as const;
type Mode = (typeof MODES)[number];
const KINDS: readonly Kind[] = ["banner", "unsupported", "json", "yaml", "ebnf"];

interface Render {
  state: string | null;
  engineDark: string | null;
  svg: string | null;
  message: string | null;
}
type Run = Map<string, Render>; // key: "<id>@<mode>"

const argument = (name: string): string | undefined => {
  const at = process.argv.indexOf(name);
  return at < 0 ? undefined : process.argv[at + 1];
};
const clean = (text: string): string => text.replace(/file:\/\/\/[^\s'")]+/gu, "<file>");
const sha = (text: string | Buffer): string => crypto.createHash("sha256").update(text).digest("hex");

// ---- Drawing ----------------------------------------------------------------------------------

const markdownOf = (cases: readonly Case[]): string => ["# CR-525", "", ...cases.flatMap((entry) => entry.file
  ? [`\`\`\`{uml} ${entry.file}`, "```", ""] : ["```plantuml", ...entry.lines, "```", ""])].join("\n");

/** Adds a last diagram and waits for its picture: the render queue is serial, so all before it are shown. */
async function settle(page: Page, name: string): Promise<void> {
  await page.evaluate((id) => {
    const sentinel = document.createElement("div");
    sentinel.className = "myst-plantuml-diagram";
    sentinel.id = id;
    sentinel.setAttribute("data-cr525-sentinel", "true");
    sentinel.textContent = `@startuml\n${id} -> B\n@enduml`;
    document.body.appendChild(sentinel);
    document.dispatchEvent(new CustomEvent("studio:content-replaced"));
  }, name);
  await page.waitForFunction((id) => document.getElementById(id)?.hasAttribute("data-render-state") === true, name, WAIT);
  await page.evaluate((id) => document.getElementById(id)!.remove(), name);
}

const figures = (page: Page): Promise<Render[]> => page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((diagram) => {
  const source = diagram.querySelector("img.myst-plantuml-image")?.getAttribute("src");
  return {
    state: diagram.getAttribute("data-render-state"),
    engineDark: diagram.getAttribute("data-plantuml-dark"),
    svg: source ? decodeURIComponent(source.slice(source.indexOf(",") + 1)) : null,
    message: diagram.querySelector("p.myst-plantuml-error")?.textContent ?? null,
  };
}));

const waitStates = (page: Page, count: number): Promise<unknown> => page.waitForFunction(
  (expected) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === expected, count, WAIT);

async function exportScript(): Promise<string> {
  const taken = await build({
    stdin: { contents: 'import { takeExportSnapshot } from "./src/page/modules/exportSnapshot"; globalThis.__snapshot = () => takeExportSnapshot(document, window);', resolveDir: ROOT, loader: "ts" },
    bundle: true, write: false, platform: "browser", format: "iife", logLevel: "silent",
  });
  return taken.outputFiles[0]!.text;
}

interface ExportCheck { batch: string; pictures: number; different: string[] }

async function drawBatch(cases: readonly Case[], mode: Mode, run: Run, script: string, label: string, exports_: ExportCheck[]): Promise<void> {
  const files = Object.fromEntries(cases.filter((entry) => entry.file).map((entry) => [entry.file!, `${entry.lines.join("\n")}\n`]));
  const opened = await openPreviewPage(markdownOf(cases), files, mode, undefined, "plantuml");
  if (!opened) throw new Error("no Chromium can start here");
  try {
    const { page, browser } = opened;
    await waitStates(page, cases.length);
    await settle(page, "cr525Sentinel");
    const drawn = await figures(page);
    if (drawn.length !== cases.length) throw new Error(`${label}: ${drawn.length} figures for ${cases.length} cases`);
    cases.forEach((entry, index) => {
      const figure = drawn[index]!;
      if (figure.engineDark !== String(mode === "dark")) throw new Error(`${label} ${entry.id}: drawn in the wrong mode`);
      run.set(`${entry.id}@${mode}`, figure);
    });
    // The HTML export receives the same SVG as the preview.
    const snapshot = await page.evaluate(`${script}\n__snapshot()`) as ExportSnapshot;
    const { html } = buildHtmlExport(snapshot, { stem: "cr525", maxContentWidth: 0, imageData: () => undefined });
    const exported = await browser.newPage();
    await exported.setContent(html, { timeout: 120_000 });
    const copies = await figures(exported);
    const different = cases.filter((_, index) => copies[index]?.svg !== drawn[index]!.svg || copies[index]?.state !== drawn[index]!.state)
      .map((entry) => `${entry.id}@${mode}`);
    exports_.push({ batch: label, pictures: copies.filter((copy) => copy.svg !== null).length, different });
  } finally {
    await opened.close();
  }
}

// ---- Includes: S8's last row, the include alarm of KI line 149 and include-only failures ------

interface IncludeCase { id: string; kind: Kind; lines: string[]; file: string; first: string; then: string; expect: State; alarm?: boolean }

const INCLUDES: readonly IncludeCase[] = [
  { id: "inc_uml", kind: "banner", file: "a.iuml", lines: ["@startuml", "!include a.iuml", "@enduml"], first: "Alice -> -> Bob", then: "Alice -> Bob", expect: "error" },
  { id: "inc_json", kind: "json", file: "b.json", lines: ["@startjson", "!include b.json", "@endjson"], first: "[1, 2,, ]", then: '{"a": 1}', expect: "error" },
  { id: "inc_yaml", kind: "yaml", file: "c.yaml", lines: ["@startyaml", "!include c.yaml", "@endyaml"], first: "\t- : : :\n  x", then: "a: 1", expect: "error" },
  { id: "inc_ebnf", kind: "ebnf", file: "d.ebnf", lines: ["@startebnf", "!include d.ebnf", "@endebnf"], first: 'a = [ "x" ;', then: 'a = "x" ;', expect: "error" },
  { id: "inc_alarm_uml", kind: "banner", file: "e.iuml", alarm: true, lines: ["@startuml", "!include e.iuml", "Alice -> Bob", "@enduml"], first: `title ${BANNER_MSG}`, then: "title T", expect: "error" },
  { id: "inc_alarm_ebnf", kind: "ebnf", file: "f.ebnf", alarm: true, lines: ["@startebnf", "!include f.ebnf", 'a = "x" ;', "@endebnf"], first: "title Syntax error!", then: "title T", expect: "error" },
];

function includeCases(): Case[] {
  return INCLUDES.flatMap((entry): Case[] => {
    const spec = entry.alarm ? ["KI149", "KI149-include"] : ["S8-13", "INCLUDE"];
    const first = (step: string): Case => ({
      id: `${entry.id}_${step}`, group: entry.alarm ? "drawn" : "fail", expect: entry.expect,
      ...(entry.alarm ? { writes: true } : { kind: entry.kind }), spec, lines: entry.lines, included: { [entry.file]: entry.first },
    });
    const changed: Case = { id: `${entry.id}_changed`, group: "drawn", expect: "rendered", spec, lines: entry.lines, included: { [entry.file]: entry.then } };
    return [first("first"), first("memory"), changed];
  });
}

async function drawIncludes(mode: Mode, run: Run, requests: Record<string, number[]>): Promise<void> {
  const cases: Case[] = INCLUDES.map((entry) => ({ id: entry.id, group: "fail", expect: entry.expect, spec: [], lines: entry.lines }));
  const opened = await openPreviewPage(markdownOf(cases), {}, mode, undefined, "plantuml");
  if (!opened) throw new Error("no Chromium can start here");
  try {
    const { page } = opened;
    await waitStates(page, cases.length);
    await settle(page, "cr525First");
    // The host's answers, given by the probe: the page itself has no editor to ask.
    await page.evaluate((files) => {
      const state = window as unknown as { __files: Record<string, string>; __requests: number };
      state.__files = files;
      state.__requests = 0;
      document.addEventListener("studio:plantuml-file-request", (event) => {
        const detail = (event as CustomEvent).detail as { request: { path: string }; accepted: boolean; respond: (answer: unknown) => void };
        detail.accepted = true;
        state.__requests += 1;
        detail.respond({ ok: true, id: `/cr525/${detail.request.path}`, text: state.__files[detail.request.path] });
      });
    }, Object.fromEntries(INCLUDES.map((entry) => [entry.file, entry.first])));
    const asked = (): Promise<number> => page.evaluate(() => (window as unknown as { __requests: number }).__requests);
    const changed = async (name: string): Promise<Render[]> => {
      await page.evaluate(() => document.dispatchEvent(new CustomEvent("studio:plantuml-includes-changed")));
      await settle(page, name);
      return figures(page);
    };
    const first = await changed("cr525Second");
    const afterFirst = await asked();
    // Drawn again from memory: new elements with the same sources.
    await page.evaluate((sources) => {
      const originals = [...document.querySelectorAll(".myst-plantuml-diagram")];
      originals.forEach((original, index) => {
        const copy = original.cloneNode(false) as HTMLElement;
        for (const name of ["data-render-state", "data-plantuml-includes", "data-plantuml-engine", "data-plantuml-dark"]) copy.removeAttribute(name);
        copy.setAttribute("data-cr525-copy", "true");
        copy.textContent = sources[index]!;
        document.body.appendChild(copy);
      });
      document.dispatchEvent(new CustomEvent("studio:content-replaced"));
    }, INCLUDES.map((entry) => entry.lines.join("\n")));
    await settle(page, "cr525Third");
    const memory = (await figures(page)).slice(INCLUDES.length);
    const afterMemory = await asked();
    await page.evaluate((files) => {
      (window as unknown as { __files: Record<string, string> }).__files = files;
      document.querySelectorAll("[data-cr525-copy]").forEach((copy) => copy.remove());
    }, Object.fromEntries(INCLUDES.map((entry) => [entry.file, entry.then])));
    const after = await changed("cr525Fourth");
    requests[mode] = [afterFirst, afterMemory, await asked()];
    INCLUDES.forEach((entry, index) => {
      run.set(`${entry.id}_first@${mode}`, first[index]!);
      run.set(`${entry.id}_memory@${mode}`, memory[index]!);
      run.set(`${entry.id}_changed@${mode}`, after[index]!);
    });
  } finally {
    await opened.close();
  }
}

// ---- Features of one SVG string ---------------------------------------------------------------

interface Parsed { features: string[]; text: string; parseError: boolean; piData: string[]; elements: string[] }

/** Runs in the browser: every mark of the SVG but the text content of <text>. */
function readSvg(svg: string): Parsed {
  const document_ = new DOMParser().parseFromString(svg, "image/svg+xml");
  const features = new Set<string>();
  const counts = new Map<string, number>();
  const piData: string[] = [];
  const elements: string[] = [];
  let depth = 0;
  const walk = (node: Node, parent: string, level: number): void => {
    if (node.nodeType === Node.COMMENT_NODE) {
      features.add("comment");
      features.add(`comment-in:${parent}`);
      features.add(`comment=${(node as Comment).data}`);
    } else if (node.nodeType === Node.PROCESSING_INSTRUCTION_NODE) {
      const instruction = node as ProcessingInstruction;
      features.add(`pi:${instruction.target}`);
      features.add(`pi-in:${parent}>${instruction.target}`);
      piData.push(`${instruction.target} ${instruction.data}`);
    } else if (node.nodeType === Node.CDATA_SECTION_NODE) {
      features.add(`cdata-in:${parent}`);
    }
    // A text or CDATA node outside <text> (in a <title>, for one) is a mark like the others.
    if ((node.nodeType === Node.TEXT_NODE || node.nodeType === Node.CDATA_SECTION_NODE) && !node.parentElement?.closest("text")) {
      features.add(`textin:${parent}`);
      features.add(`textin:${parent}=${(node as CharacterData).data}`);
    }
    if (node.nodeType !== Node.ELEMENT_NODE) return;
    const element = node as Element;
    const tag = element.localName;
    counts.set(tag, (counts.get(tag) ?? 0) + 1);
    features.add(`el:${tag}`);
    features.add(`tree:${parent}>${tag}`);
    if (tag === "g") depth = Math.max(depth, level);
    const root = parent === "#document";
    const attributes = [...element.attributes];
    features.add(`attrset:${tag}[${attributes.map((attribute) => attribute.name).sort().join(" ")}]`);
    for (const { name, value } of attributes) {
      features.add(`attr:${tag}@${name}`);
      features.add(`val:${tag}@${name}=${value}`);
      features.add(`anyattr:${name}`);
      features.add(`anyval:${name}=${value}`);
      if (root) {
        features.add(`root@${name}`);
        features.add(`root@${name}=${value}`);
      }
      if (name === "style") {
        for (const part of value.split(";").map((item) => item.trim()).filter(Boolean)) {
          features.add(`style:${tag}:${part}`);
          if (root) features.add(`root-style:${part}`);
        }
      }
    }
    if (tag !== "text") elements.push(`${tag} ${attributes.map((attribute) => `${attribute.name}="${attribute.value}"`).join(" ")}`);
    else elements.push(`${tag} ${attributes.map((attribute) => `${attribute.name}="${attribute.value}"`).join(" ")} >${element.textContent}<`);
    if (tag === "defs") {
      features.add(element.children.length === 0 ? "defs:empty" : "defs:filled");
      for (const inner of element.querySelectorAll("*")) features.add(`defs>${inner.localName}`);
    }
    const children = [...element.children].map((child) => child.localName);
    if (children.length === 0) features.add(`childless:${tag}`);
    else {
      features.add(`first:${tag}>${children[0]}`);
      features.add(`last:${tag}>${children[children.length - 1]}`);
    }
    for (let at = 0; at + 1 < children.length; at += 1) features.add(`bigram:${tag}:${children[at]},${children[at + 1]}`);
    for (let at = 0; at + 2 < children.length; at += 1) features.add(`seq3:${tag}:${children[at]},${children[at + 1]},${children[at + 2]}`);
    if (tag === "g" || root) features.add(`childcount:${tag}=${children.length}`);
    // The text content of <text> is never a candidate: its text nodes are not walked.
    if (tag !== "text") for (const child of element.childNodes) walk(child, tag, level + (tag === "g" ? 1 : 0));
    else for (const child of element.childNodes) if (child.nodeType !== Node.TEXT_NODE) walk(child, tag, level);
  };
  for (const node of document_.childNodes) walk(node, "#document", 0);
  features.add(`gdepth=${depth}`);
  for (const [tag, count] of counts) features.add(`count:${tag}=${count}`);
  const text = [...document_.getElementsByTagName("text")].map((element) => element.textContent).join("").replace(/\s+/gu, "");
  return { features: [...features].sort(), text, parseError: document_.getElementsByTagName("parsererror").length > 0, piData, elements };
}

/** PlantUML's text encoding: its own base64 alphabet over raw deflate. */
function decodeSource(data: string): string | undefined {
  const alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_";
  const bytes: number[] = [];
  for (let at = 0; at < data.length; at += 4) {
    const [a, b, c, d] = [0, 1, 2, 3].map((offset) => Math.max(0, alphabet.indexOf(data[at + offset] ?? "0")));
    bytes.push((a! << 2) | (b! >> 4), ((b! & 15) << 4) | (c! >> 2), ((c! & 3) << 6) | d!);
  }
  try {
    return zlib.inflateRawSync(Buffer.from(bytes)).toString("utf8");
  } catch {
    return undefined;
  }
}

/** The kinds whose error picture the SVG's texts show: verification of the corpus, not a candidate. */
function shownKinds(text: string): Kind[] {
  const found: Kind[] = [];
  if (/\[From[^[\]]*\(line\d+\)\]/u.test(text) && text.includes("Unknowncompiletime")) found.push("banner");
  if (text.includes("DiagramnotsupportedbythisreleaseofPlantUML") && text.includes("Possiblecauses")) found.push("unsupported");
  if (text.includes("YourdatadoesnotsoundlikeJSONdata")) found.push("json");
  if (text.includes("YourdatadoesnotsoundlikeYAMLdata")) found.push("yaml");
  if (text.includes("Syntaxerror!")) found.push("ebnf");
  return found;
}

// ---- Analysis ---------------------------------------------------------------------------------

const GEOMETRY = /(?:^(?:val|anyval|root@)|^root@)|^(?:style|root-style)/u;
const GEOMETRY_NAMES = new Set(["x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "rx", "ry", "r", "width", "height", "viewBox", "points", "d", "textLength"]);
/** A feature that holds a position or a size (left out of the "structure and style only" refuters). */
function isGeometry(feature: string): boolean {
  if (!GEOMETRY.test(feature)) return false;
  const value = /(?:@|^anyval:)([\w:-]+)=/u.exec(feature)?.[1];
  if (value !== undefined) return GEOMETRY_NAMES.has(value) || value === "style";
  return /(?<!stroke-)(?:width|height):/u.test(feature);
}

const GROUPS = ["root attributes", "data-*, class, id", "other attributes and style", "comments and processing instructions", "defs", "group structure and element order", "text outside <text>"] as const;
function groupOf(feature: string): (typeof GROUPS)[number] {
  // First: the text a mark of this family holds can look like any other mark.
  if (/^textin/u.test(feature)) return "text outside <text>";
  if (/^root/u.test(feature)) return "root attributes";
  if (/^(?:comment|pi|cdata)/u.test(feature)) return "comments and processing instructions";
  if (/^defs/u.test(feature) || /(?:^|[>:,])defs(?:[>@[,=]|$)/u.test(feature)) return "defs";
  if (/(?:@|^anyattr:|^anyval:|[\s[])(?:data-[\w-]+|class|id)(?=[=\s\]]|$)/u.test(feature)) return "data-*, class, id";
  if (/^(?:attr|val|anyattr|anyval|attrset|style):?/u.test(feature)) return "other attributes and style";
  return "group structure and element order";
}

interface Picture { key: string; features: Set<string>; spec: string[] }

function analyse(pictures: Record<Kind, Picture[]>, drawings: Picture[], imitations: Picture[]): object {
  const union = (list: Picture[]): Set<string> => new Set(list.flatMap((picture) => [...picture.features]));
  const drawnUnion = union(drawings);
  const allUnion = new Set([...drawnUnion, ...union(imitations)]);
  const report: Record<string, unknown> = {};
  for (const kind of KINDS) {
    const failures = pictures[kind];
    const everyFailure = failures.length === 0 ? [] : [...failures[0]!.features].filter((feature) => failures.every((failure) => failure.features.has(feature)));
    const failureUnion = union(failures);
    const survivors = everyFailure.filter((feature) => !drawnUnion.has(feature));
    const survivorsAll = everyFailure.filter((feature) => !allUnion.has(feature));
    // Absence of a mark: in no failure of the kind, in every drawing.
    const absences = drawings.length === 0 ? [] : [...drawings[0]!.features].filter((feature) => !failureUnion.has(feature) && drawings.every((drawing) => drawing.features.has(feature)));
    const holds = (drawing: Picture, features: readonly string[]): boolean => features.every((feature) => drawing.features.has(feature));
    // A drawing that carries every mark all failures of the kind share: no conjunction of marks is a signal.
    const conjunction = (list: Picture[], features: readonly string[]): string[] => list.filter((drawing) => holds(drawing, features)).map((drawing) => drawing.key);
    const plain = everyFailure.filter((feature) => !isGeometry(feature));
    // A failure all of whose marks one drawing carries: no rule that only asks for marks tells them apart.
    const covered = (list: Picture[], geometry: boolean): string[] => {
      const found: string[] = [];
      for (const failure of failures) {
        const marks = [...failure.features].filter((feature) => geometry || !isGeometry(feature));
        const drawing = list.find((candidate) => holds(candidate, marks));
        if (drawing) found.push(`${failure.key} <= ${drawing.key}`);
      }
      return found;
    };
    const candidates = [...failureUnion].sort().map((feature) => {
      const lacking = failures.find((failure) => !failure.features.has(feature));
      const drawing = drawings.find((candidate) => candidate.features.has(feature));
      const imitation = imitations.find((candidate) => candidate.features.has(feature));
      return {
        mark: feature, group: groupOf(feature),
        failsR1: lacking?.key ?? null, failsR2: drawing?.key ?? null, writtenByImitation: imitation?.key ?? null,
      };
    });
    const groups = Object.fromEntries(GROUPS.map((group) => {
      const own = candidates.filter((candidate) => candidate.group === group);
      return [group, {
        marks: own.length,
        failR1: own.filter((candidate) => candidate.failsR1 !== null).length,
        passR1failR2: own.filter((candidate) => candidate.failsR1 === null && candidate.failsR2 !== null).length,
        passR1R2writtenByImitation: own.filter((candidate) => candidate.failsR1 === null && candidate.failsR2 === null && candidate.writtenByImitation !== null).length,
        survive: own.filter((candidate) => candidate.failsR1 === null && candidate.failsR2 === null && candidate.writtenByImitation === null).map((candidate) => candidate.mark),
        passingR1: own.filter((candidate) => candidate.failsR1 === null),
      }];
    }));
    report[kind] = {
      failures: failures.length, marksInEveryFailure: everyFailure.length,
      survivorsR1R2: survivors, survivorsR1R2AndImitations: survivorsAll,
      absenceMarks: absences,
      drawingsWithAllSharedMarks: conjunction(drawings, everyFailure),
      imitationsWithAllSharedMarks: conjunction(imitations, everyFailure),
      drawingsWithAllSharedNonGeometryMarks: conjunction(drawings, plain),
      failuresCoveredByADrawing: covered(drawings, true),
      failuresCoveredByADrawingIgnoringGeometry: covered(drawings, false),
      failuresCoveredByAnImitation: covered(imitations, true),
      groups, candidates,
    };
  }
  return report;
}

// ---- Outside the SVG (recorded, not a candidate) ----------------------------------------------

async function outside(cases: readonly Case[], browser: Browser): Promise<object[]> {
  const folder = path.join(ROOT, "out/cr525/page");
  await build({
    stdin: {
      contents: `import { renderToString } from "@plantuml/core";
import "@plantuml/core/themes.js";
import "@plantuml/core/openiconic.js";
window.__draw = (lines, dark) => new Promise((resolve) => renderToString(lines,
  () => resolve("onSuccess"), (error) => resolve("onError: " + error), { dark }));`,
      resolveDir: ROOT,
    },
    bundle: true, platform: "browser", format: "iife", minify: true, outfile: path.join(folder, "engine.js"), logLevel: "silent",
  });
  fs.writeFileSync(path.join(folder, "engine.html"), '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const list: object[] = [];
  for (const entry of cases) {
    const page = await browser.newPage();
    const logs: string[] = [];
    page.on("console", (message) => logs.push(clean(`${message.type()}: ${message.text()}`)));
    page.on("pageerror", (error) => logs.push(clean(`pageerror: ${error.message}`)));
    await page.goto(pathToFileURL(path.join(folder, "engine.html")).href);
    const result = await page.evaluate(async (lines) => {
      const globals = new Set(Object.keys(window));
      const callback = await (window as unknown as { __draw: (l: string[], d: boolean) => Promise<string> }).__draw(lines, false);
      return { callback, newGlobals: Object.keys(window).filter((name) => !globals.has(name)).sort() };
    }, entry.lines);
    list.push({ id: entry.id, group: entry.group, ...result, console: logs });
    await page.close();
  }
  return list;
}

// ---- Main -------------------------------------------------------------------------------------

function extraCases(file: string): Case[] {
  const entries = JSON.parse(fs.readFileSync(file, "utf8")) as Array<{ id: string; group: "fail" | "drawn"; kind?: Kind; expect?: State; source: string }>;
  return entries.map((entry) => ({
    id: `extra_${entry.id}`, group: entry.group, expect: entry.expect ?? (entry.group === "fail" ? "error" : "rendered"),
    ...(entry.kind ? { kind: entry.kind } : {}), writes: true, spec: ["EXTRA"], lines: entry.source.split(/\r\n|\r|\n/u),
  }));
}

async function main(): Promise<void> {
  const out = path.resolve(ROOT, argument("--out") ?? "out/cr525/results");
  fs.rmSync(path.join(out, "svg"), { recursive: true, force: true });
  fs.rmSync(path.join(out, "differences"), { recursive: true, force: true });
  fs.mkdirSync(path.join(out, "svg"), { recursive: true });
  const write = (name: string, value: unknown): void => fs.writeFileSync(path.join(out, name),
    typeof value === "string" ? value : `${JSON.stringify(value, null, 1)}\n`);
  require(path.join(ROOT, "node_modules/@plantuml/core/themes.js"));
  const themes = Object.keys((globalThis as unknown as { PLANTUML_THEMES: Record<string, string> }).PLANTUML_THEMES).sort();
  const extra = argument("--extra");
  const corpus = [...staticCases, ...themeCases(themes), ...fixtureCases(ROOT), ...chromiumTestCases(ROOT),
    ...(extra ? extraCases(path.resolve(extra)) : [])];
  // --smoke: a short run over a few cases, to check the probe itself; the record's run has no such option.
  const cases = process.argv.includes("--smoke") ? corpus.filter((entry) => /^(?:base_|twin_|valid_|r3_|s7_)/u.test(entry.id)) : corpus;
  const included = includeCases();
  const all = [...cases, ...included];
  const script = await exportScript();
  const runs: Run[] = [];
  const exports_: ExportCheck[][] = [];
  const requests: Array<Record<string, number[]>> = [];
  for (const [number, ordered] of [[1, cases], [2, [...cases].reverse()]] as const) {
    const run: Run = new Map();
    const checks: ExportCheck[] = [];
    const asked: Record<string, number[]> = {};
    for (const mode of number === 1 ? MODES : [...MODES].reverse()) {
      for (let at = 0; at < ordered.length; at += BATCH) {
        const label = `run${number} ${mode} ${at / BATCH + 1}/${Math.ceil(ordered.length / BATCH)}`;
        console.log(label);
        await drawBatch(ordered.slice(at, at + BATCH), mode, run, script, label, checks);
      }
      await drawIncludes(mode, run, asked);
    }
    runs.push(run);
    exports_.push(checks);
    requests.push(asked);
  }

  const [first, second] = runs as [Run, Run];
  const browser = await chromium.launch();
  const parsed = new Map<string, Parsed>();
  let outsideReport: object[] = [];
  try {
    const page = await browser.newPage();
    for (const svg of new Set([...first.values()].map((render) => render.svg).filter((svg): svg is string => svg !== null))) {
      parsed.set(svg, await page.evaluate(readSvg, svg));
    }
    const picked = new Set(["base_banner", "base_unsupported", "base_json", "base_yaml", "base_ebnf", "k148c_empty_variable", "k148c_empty_log", "valid_uml", "valid_json", "valid_yaml", "valid_ebnf", "valid_creole", "twin_banner", "twin_ebnf"]);
    outsideReport = await outside(cases.filter((entry) => picked.has(entry.id)), browser);
  } finally {
    await browser.close();
  }

  const pictures = Object.fromEntries(KINDS.map((kind) => [kind, [] as Picture[]])) as Record<Kind, Picture[]>;
  const drawings: Picture[] = [];
  const imitations: Picture[] = [];
  const renders: Record<string, object> = {};
  const mismatches: string[] = [];
  const differences: string[] = [];
  const unparsable: string[] = [];
  const sourceMarks: Record<string, number> = {};
  const counts: Record<string, Record<string, number>> = {};
  const tally = (row: string, column: string): void => {
    counts[row] ??= {};
    counts[row]![column] = (counts[row]![column] ?? 0) + 1;
  };
  for (const entry of [...all].sort((a, b) => a.id.localeCompare(b.id))) {
    for (const mode of MODES) {
      const key = `${entry.id}@${mode}`;
      const render = first.get(key)!;
      const again = second.get(key)!;
      if (render.svg !== again.svg || render.state !== again.state || render.message !== again.message) {
        differences.push(key);
        fs.mkdirSync(path.join(out, "differences"), { recursive: true });
        fs.writeFileSync(path.join(out, "differences", `${entry.id}.${mode}.run1.svg`), render.svg ?? "");
        fs.writeFileSync(path.join(out, "differences", `${entry.id}.${mode}.run2.svg`), again.svg ?? "");
      }
      if (render.state !== entry.expect && entry.expect !== "any") mismatches.push(`${key} [${entry.spec.join(", ")}]: page state ${render.state}, expected ${entry.expect}${render.message ? ` (${clean(render.message).slice(0, 120)})` : ""}`);
      const read = render.svg === null ? undefined : parsed.get(render.svg)!;
      const shown = read ? shownKinds(read.text) : [];
      let truth = "no picture";
      let piSource = "none";
      if (read) {
        fs.writeFileSync(path.join(out, "svg", `${entry.id}.${mode}.svg`), render.svg!);
        if (read.parseError) unparsable.push(key);
        const instruction = read.piData.find((data) => data.startsWith("plantuml-src "));
        if (instruction) {
          const decoded = decodeSource(instruction.slice("plantuml-src ".length).trim());
          // The engine encodes lines it takes from the source (for @startuml, those inside the block,
          // some prefixes removed): "taken from the source" means each is part of a source line.
          const given = entry.lines.join("\n");
          const seen = (entry.file ? given.replace(/\u0000/gu, "") : given.replace(/\u0000/gu, "�")).split("\n");
          piSource = decoded === undefined ? "undecodable"
            : decoded.replace(/\r/gu, "").split("\n").every((line) => seen.some((own) => own.includes(line.trim()))) ? "taken from the source" : "other";
        }
        sourceMarks[`${entry.group} ${piSource}`] = (sourceMarks[`${entry.group} ${piSource}`] ?? 0) + 1;
        const features = new Set([...read.features, ...(piSource === "none" ? ["no:plantuml-src"] : [])]);
        const picture: Picture = { key, features, spec: entry.spec };
        const theme = entry.spec.find((tag) => tag.startsWith("THEME-"));
        if (entry.group === "fail") {
          const kind = entry.kind ?? shown[0];
          if (kind && shown.includes(kind)) {
            pictures[kind].push(picture);
            truth = `error picture ${kind}`;
            tally(`${kind} failed`, mode);
            if (theme) tally(`${theme} ${kind} failed`, mode);
          } else {
            truth = `not the expected error picture (shows ${shown.join("+") || "no message"})`;
            mismatches.push(`${key} [${entry.spec.join(", ")}]: engine picture ${truth}, expected ${entry.kind ?? "an error picture"}`);
          }
        } else if (entry.group === "drawn") {
          const unexpected = shown.filter((kind) => kind === "banner" || kind === "unsupported" || !entry.writes);
          if (unexpected.length > 0) {
            truth = `error picture ${unexpected.join("+")} where a drawing was expected`;
            mismatches.push(`${key} [${entry.spec.join(", ")}]: engine ${truth}`);
          } else {
            drawings.push(picture);
            truth = "drawing";
            const type = /^\s*@start([a-z]+)/mu.exec(entry.lines.join("\n"))?.[1] ?? "other";
            tally(`drawn @start${type}`, mode);
            if (theme) tally(`${theme} drawn`, mode);
          }
        } else if (entry.group === "r3" && (shown.includes("banner") || shown.includes("unsupported"))) {
          truth = `error picture ${shown.join("+")} where a drawing was expected`;
          mismatches.push(`${key} [${entry.spec.join(", ")}]: engine ${truth}`);
        } else {
          imitations.push(picture);
          truth = entry.group;
        }
      } else if (entry.group === "fail" || entry.group === "drawn") {
        mismatches.push(`${key} [${entry.spec.join(", ")}]: no picture (${clean(render.message ?? "").slice(0, 160)})`);
      }
      renders[key] = {
        state: render.state, truth, piSource, sha256: render.svg === null ? null : sha(render.svg),
        message: render.message === null ? null : clean(render.message),
      };
    }
  }

  // R5 is about a candidate's answer: pictures are also compared without the text of <text>.
  const noText = (svg: string | null): string | null => svg === null ? null : svg.replace(/(<text\b[^>]*>)[^<]*(<\/text>)/gu, "$1$2");
  // Twins against the picture each imitates.
  const twins: string[] = [];
  for (const entry of cases.filter((candidate) => candidate.group === "twin")) {
    for (const mode of MODES) {
      const own = first.get(`${entry.id}@${mode}`)!.svg!;
      const base = first.get(`${entry.twinOf}@${mode}`)!.svg!;
      const strip = (svg: string): string => svg.replace(/<\?plantuml-src [^?]*\?>/gu, "");
      const a = parsed.get(base)!;
      const b = parsed.get(own)!;
      const sameMarks = noText(strip(own)) === noText(strip(base));
      const verdict = strip(own) === strip(base) ? "identical string but for the plantuml-src instruction"
        : sameMarks ? "identical but for the plantuml-src instruction and the text of <text>" : "differs";
      const lines = [`${entry.id}@${mode} vs ${entry.twinOf}@${mode}: ${verdict}`,
        `  elements ${a.elements.length} vs ${b.elements.length}; marks of the failure absent from the twin: ${a.features.filter((feature) => !b.features.includes(feature)).length}`];
      if (!sameMarks) {
        for (let at = 0; at < Math.max(a.elements.length, b.elements.length); at += 1) {
          if (a.elements[at] !== b.elements[at]) lines.push(`  element ${at}\n    failure: ${a.elements[at]}\n    twin:    ${b.elements[at]}`);
        }
        for (const feature of a.features.filter((item) => !b.features.includes(item))) lines.push(`  only in failure: ${feature.slice(0, 200)}`);
      }
      twins.push(lines.join("\n"));
    }
  }

  const analysis = analyse(pictures, drawings, imitations) as Record<Kind, Record<string, unknown>>;
  const summary: string[] = [];
  for (const kind of KINDS) {
    const result = analysis[kind] as unknown as {
      failures: number; marksInEveryFailure: number; survivorsR1R2: string[]; survivorsR1R2AndImitations: string[]; absenceMarks: string[];
      drawingsWithAllSharedMarks: string[]; imitationsWithAllSharedMarks: string[]; drawingsWithAllSharedNonGeometryMarks: string[];
      failuresCoveredByADrawing: string[]; failuresCoveredByADrawingIgnoringGeometry: string[]; failuresCoveredByAnImitation: string[];
      groups: Record<string, { marks: number; failR1: number; passR1failR2: number; passR1R2writtenByImitation: number; survive: string[] }>;
    };
    summary.push(`== ${kind}: ${result.failures} failure pictures; ${result.marksInEveryFailure} marks in every one`,
      `survive R1 and R2 (C-drawn): ${result.survivorsR1R2.length} ${JSON.stringify(result.survivorsR1R2)}`,
      `survive R1, R2, twins and R3 cases: ${result.survivorsR1R2AndImitations.length} ${JSON.stringify(result.survivorsR1R2AndImitations)}`,
      `absence marks (no failure, every drawing): ${result.absenceMarks.length} ${JSON.stringify(result.absenceMarks)}`,
      `drawings with all shared marks: ${result.drawingsWithAllSharedMarks.length} ${result.drawingsWithAllSharedMarks.slice(0, 4).join(", ")}`,
      `drawings with all shared non-geometry marks: ${result.drawingsWithAllSharedNonGeometryMarks.length} ${result.drawingsWithAllSharedNonGeometryMarks.slice(0, 4).join(", ")}`,
      `twins and R3 cases with all shared marks: ${result.imitationsWithAllSharedMarks.length} ${result.imitationsWithAllSharedMarks.slice(0, 4).join(", ")}`,
      `failures whose marks one drawing carries: ${result.failuresCoveredByADrawing.length} ${result.failuresCoveredByADrawing.slice(0, 3).join(", ")}`,
      `the same ignoring geometry: ${result.failuresCoveredByADrawingIgnoringGeometry.length} ${result.failuresCoveredByADrawingIgnoringGeometry.slice(0, 3).join(", ")}`,
      `failures whose marks one twin or R3 case carries: ${result.failuresCoveredByAnImitation.length} ${result.failuresCoveredByAnImitation.slice(0, 6).join(", ")}`);
    for (const [group, row] of Object.entries(result.groups)) {
      summary.push(`  ${group}: ${row.marks} marks; fail R1 ${row.failR1}; pass R1, fail R2 ${row.passR1failR2}; pass R1 and R2, written by a twin or R3 case ${row.passR1R2writtenByImitation}; survive ${row.survive.length}`);
    }
  }

  const coverage = new Map<string, string[]>();
  for (const entry of all) for (const tag of entry.spec) coverage.set(tag, [...(coverage.get(tag) ?? []), entry.id]);

  const engine = fs.readFileSync(path.join(ROOT, "node_modules/@plantuml/core/plantuml.js"));
  const version = (JSON.parse(fs.readFileSync(path.join(ROOT, "node_modules/@plantuml/core/package.json"), "utf8")) as { version: string }).version;
  write("results.json", {
    engine: { version, sha256: sha(engine) },
    commit: execFileSync("git", ["rev-parse", "HEAD"], { cwd: ROOT }).toString().trim(),
    themes, cases: [...all].sort((a, b) => a.id.localeCompare(b.id)), renders,
  });
  write("analysis.json", analysis);
  write("summary.txt", `${summary.join("\n")}\n`);
  write("counts.json", Object.fromEntries(Object.entries(counts).sort(([a], [b]) => a.localeCompare(b))));
  write("coverage.json", Object.fromEntries([...coverage].filter(([tag]) => !tag.startsWith("THEME-")).sort(([a], [b]) => a.localeCompare(b))));
  write("mismatches.txt", `${mismatches.join("\n")}\n`);
  write("twins.txt", `${twins.join("\n")}\n`);
  write("outside.json", outsideReport);
  const checks = exports_.flat();
  const textsOf = (svg: string | null): string[] => [...(svg ?? "").matchAll(/<text\b[^>]*>([^<]*)<\/text>/gu)].map((match) => match[1]!.trim());
  const textPairs: Record<string, number> = {};
  const outsideText = differences.filter((key) => {
    const [a, b] = [first.get(key)!, second.get(key)!];
    const other = textsOf(b.svg);
    textsOf(a.svg).forEach((text, index) => {
      if (text === other[index]) return;
      const pair = `run1 "${text}" / run2 "${other[index] ?? ""}"`;
      textPairs[pair] = (textPairs[pair] ?? 0) + 1;
    });
    return noText(a.svg) !== noText(b.svg) || a.state !== b.state || a.message !== b.message;
  });
  const r5 = {
    rendersCompared: all.length * MODES.length, differentBetweenRuns: differences,
    differentOutsideTextContent: outsideText, differingTexts: textPairs,
    exportBatches: checks.length, exportPictures: checks.reduce((sum, check) => sum + check.pictures, 0),
    exportDifferentFromPreview: checks.flatMap((check) => check.different), includeRequestsPerRunAndMode: requests,
    unparsableSvg: unparsable, plantumlSrcByGroup: Object.fromEntries(Object.entries(sourceMarks).sort(([a], [b]) => a.localeCompare(b))),
  };
  write("repeat-and-export.json", r5);
  console.log(summary.join("\n"));
  console.log(`cases ${all.length}; renders per run ${all.length * 2}; differ between runs ${differences.length}; export pictures differing ${r5.exportDifferentFromPreview.length}; mismatches ${mismatches.length}`);
}

main().catch((error: unknown) => {
  console.error(clean(String((error as Error).stack ?? error)).split(ROOT).join("<worktree>"));
  process.exit(1);
});
