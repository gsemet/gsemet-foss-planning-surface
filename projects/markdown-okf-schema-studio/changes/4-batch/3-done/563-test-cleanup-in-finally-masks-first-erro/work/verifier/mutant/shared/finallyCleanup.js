"use strict";
exports.withCleanup = async (body, cleanup) => { try { return await body(); } finally { await cleanup(); } };
