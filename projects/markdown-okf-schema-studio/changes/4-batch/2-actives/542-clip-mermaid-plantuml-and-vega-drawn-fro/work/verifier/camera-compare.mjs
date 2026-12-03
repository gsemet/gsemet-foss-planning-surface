// Verifier's own comparison: the zoom block of origin/main's Clip.tsx (cut out of git and run as it is, with Remotion's
// own interpolate and Easing) against cameraAt of the head, for every shipped clip.md, at every frame.
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { pathToFileURL } from "node:url";
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-542";
const { interpolate, Easing } = createRequire(join(tmpdir(), "okfclip/remotion/package.json"))("remotion");
const load = (p) => import(pathToFileURL(`${WT}/${p}`).href);
const { cameraAt } = await load("docs/demo-video/clip-kit/remotion/src/camera.mjs");
const { parseClip } = await load("docs/demo-video/clip-kit/lib/storyboard.mjs");
const old = execFileSync("git", ["-C", WT, "show", "origin/main:docs/demo-video/clip-kit/remotion/src/Clip.tsx"], { encoding: "utf8" });
const block = old.slice(old.indexOf("  let scale = 1, ox = 0, oy = 0;"), old.indexOf("  const m = track(t);"))
  .replace(" as (Rect & { t: number }) | undefined", "").replace(" as const;", ";");
const before = new Function("frame", "fps", "rate", "take", "s", "W", "H", "cw", "ch", "k", "interpolate", "Easing",
  `const frames = (x) => Math.round(x * fps); const CLEAR = 0.86, MAX_ZOOM = 2, ZOOM_SECONDS = 0.6;\n${block}\nreturn { scale, x: ox, y: oy };`);
const ramp = (at, a, b) => interpolate(at, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
let clips = 0, compared = 0, differ = 0;
for (const name of readdirSync(`${WT}/docs/demo-video/clips`)) {
  const file = `${WT}/docs/demo-video/clips/${name}/clip.md`;
  if (!existsSync(file)) continue;
  const s = parseClip(file);
  if (s.pan || !s.zoom) continue;
  clips++;
  let seed = 7;
  const rnd = (n) => (seed = (seed * 16807) % 2147483647) % n;
  for (let trial = 0; trial < 40; trial++) {
    const cw = 1169, ch = 660, w = 100 + rnd(1069), h = 60 + rnd(600);
    const rate = 0.77 + rnd(54) / 100;
    const zoom = { x: rnd(cw - w + 1), y: rnd(ch - h + 1), w, h, t: (rnd(1000) / 1000) * s.zoom.holdTo };
    for (let frame = 0; frame < Math.round(s.length * s.fps); frame++) {
      const a = before(frame, s.fps, rate, { zooms: [zoom] }, s, s.width, s.height, cw, ch, s.width / cw, interpolate, Easing);
      const b = cameraAt(frame, { size: [cw, ch], width: s.width, height: s.height, fps: s.fps, rate, zoom, holdTo: s.zoom.holdTo }, ramp);
      compared++;
      if (a.scale !== b.scale || a.x !== b.x || a.y !== b.y) differ++;
    }
  }
}
console.log(`clips with a zoom and no pan: ${clips}; frames compared: ${compared}; frames that differ: ${differ}`);
