// Shared render helper: the whole render of one text, as the host runs it (in process).
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const crypto = require("node:crypto");
module.exports = (root) => {
  const pipeline = require(path.resolve(root, "out/src/core/render/renderPipeline.js"));
  const nodeFs = require(path.resolve(root, "out/src/node-services/nodeFileSystem.js"));
  const dir = path.join(os.tmpdir(), "cr729-verifier-doc");
  const render = async (text) => {
    const out = await pipeline.renderPreviewSource({ text, documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false }, nodeFs.createNodeFileSystem());
    const { renderMs, ...rest } = out;
    return rest;
  };
  const hash = (v) => crypto.createHash("sha256").update(JSON.stringify(v)).digest("hex").slice(0, 16);
  return { render, hash };
};
