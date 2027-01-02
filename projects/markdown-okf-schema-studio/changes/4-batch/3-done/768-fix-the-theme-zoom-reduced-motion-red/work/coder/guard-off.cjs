// Turns the CR-768 guard off in the compiled output, in memory only (cwd = the worktree).
const path = require("node:path");
const { RenderingController } = require(path.join(process.cwd(), "out", "src", "session", "features", "rendering.js"));
RenderingController.prototype.firstRenderQueued = () => false;
