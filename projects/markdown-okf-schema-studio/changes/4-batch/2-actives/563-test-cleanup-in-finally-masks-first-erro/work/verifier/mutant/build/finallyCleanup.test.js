"use strict";
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
const assert = __importStar(require("node:assert/strict"));
const node_test_1 = require("node:test");
const finallyCleanup_1 = require("../shared/finallyCleanup");
/** The lines written with `console.error` during the test. */
function errorLog(context) {
    const lines = [];
    context.mock.method(console, "error", (...parts) => { lines.push(parts.join(" ")); });
    return lines;
}
/** A cleanup that rejects after a short wait, as a real `waitFor` that times out; counts its runs. */
function timingOut() {
    let runs = 0;
    return {
        async cleanup() {
            runs += 1;
            await new Promise((resolve) => setTimeout(resolve, 10));
            throw new Error("Timed out waiting for the editor to close.\nCall log:\n  - waiting");
        },
        runs: () => runs,
    };
}
(0, node_test_1.test)("a passing body and a passing cleanup return the body's value", async (context) => {
    const log = errorLog(context);
    const order = [];
    const value = await (0, finallyCleanup_1.withCleanup)(async () => { order.push("body"); return 42; }, async () => {
        await new Promise((resolve) => setTimeout(resolve, 10));
        order.push("cleanup");
    }, "leave edit mode");
    order.push("returned");
    assert.equal(value, 42);
    assert.deepEqual(order, ["body", "cleanup", "returned"], "the cleanup runs once and is awaited");
    assert.deepEqual(log, []);
});
(0, node_test_1.test)("a failing body with a passing cleanup throws the body's own error", async (context) => {
    const log = errorLog(context);
    const first = new Error("the option stays selected");
    let runs = 0;
    await assert.rejects((0, finallyCleanup_1.withCleanup)(async () => { throw first; }, async () => { runs += 1; }, "leave edit mode"), (error) => error === first);
    assert.equal(runs, 1);
    assert.deepEqual(log, []);
});
(0, node_test_1.test)("a failing body keeps its error when the cleanup fails too, and the cleanup's error is logged", async (context) => {
    const log = errorLog(context);
    const first = new Error("the option stays selected");
    const { cleanup, runs } = timingOut();
    await assert.rejects((0, finallyCleanup_1.withCleanup)(async () => { throw first; }, cleanup, "leave edit mode"), (error) => error === first);
    assert.equal(runs(), 1);
    assert.deepEqual(log, [
        'cleanup "leave edit mode" failed after an earlier error: '
            + "Error: Timed out waiting for the editor to close. Call log: - waiting",
    ]);
});
(0, node_test_1.test)("a plain try/finally reports the cleanup's error in place of the first one", async () => {
    const { cleanup } = timingOut();
    await assert.rejects(async () => {
        try {
            throw new Error("the option stays selected");
        }
        finally {
            await cleanup();
        }
    }, /Timed out waiting for the editor to close/u);
});
(0, node_test_1.test)("a failing cleanup after a passing body fails with the cleanup's error", async (context) => {
    const log = errorLog(context);
    const { cleanup, runs } = timingOut();
    await assert.rejects((0, finallyCleanup_1.withCleanup)(async () => 42, cleanup, "leave edit mode"), /Timed out waiting for the editor to close/u);
    assert.equal(runs(), 1);
    assert.deepEqual(log, [], "the thrown error is not logged a second time");
});
(0, node_test_1.test)("a synchronous throw of the body or the cleanup counts as a rejection", async (context) => {
    const log = errorLog(context);
    const first = new Error("thrown by the body");
    const second = new Error("thrown by the cleanup");
    let runs = 0;
    const throwingCleanup = () => {
        runs += 1;
        throw second;
    };
    await assert.rejects((0, finallyCleanup_1.withCleanup)(() => { throw first; }, throwingCleanup, "put the viewport back"), (error) => error === first);
    assert.equal(runs, 1);
    assert.deepEqual(log, ['cleanup "put the viewport back" failed after an earlier error: Error: thrown by the cleanup']);
    await assert.rejects((0, finallyCleanup_1.withCleanup)(async () => 42, throwingCleanup, "put the viewport back"), (error) => error === second);
    assert.equal(runs, 2);
});
(0, node_test_1.test)("nested cleanups all run, and the first error is the one thrown", async (context) => {
    const log = errorLog(context);
    const first = new Error("leaving edit mode failed");
    const ran = [];
    await assert.rejects((0, finallyCleanup_1.withCleanup)(() => (0, finallyCleanup_1.withCleanup)(async () => { ran.push("body"); }, async () => { ran.push("inner"); throw first; }, "inner"), async () => { ran.push("outer"); throw new Error("restoring the theme failed"); }, "outer"), (error) => error === first);
    assert.deepEqual(ran, ["body", "inner", "outer"]);
    assert.deepEqual(log, ['cleanup "outer" failed after an earlier error: Error: restoring the theme failed']);
});
//# sourceMappingURL=finallyCleanup.test.js.map