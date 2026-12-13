"use strict";
// Preload for the E2 red run: the site builder as before this change, which excluded no performance report.
// Usage: node -r no-predicate.js --test ... (STUDIO_WORKTREE names the worktree).
const path = require("node:path");

const clips = require(path.join(process.env.STUDIO_WORKTREE, "out", "test", "site", "siteClips.js"));
Object.defineProperty(clips, "isPerformanceReport", { value: () => false, enumerable: true, configurable: true, writable: true });
