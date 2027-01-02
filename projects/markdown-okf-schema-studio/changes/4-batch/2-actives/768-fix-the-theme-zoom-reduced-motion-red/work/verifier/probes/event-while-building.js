
// Verifier probe (CR-768): appended to a copy of the compiled out/test/host/firstRender.test.js.
// A file watcher event arrives while the first render is BUILDING, and that render then gives no page.
(0, node_test_1.test)("PROBE event while building, then the show fails", async (t) => {
    const studio = lifeReqHarness_1.start(t);
    const { asked, release } = heldRender();
    const show = heldShow(t, studio);
    const filePath = lifeReqHarness_1.writeFile(SOURCE);
    await studio.show(filePath);
    const { panel, command } = await openPanel(studio);
    await studio.until(() => asked.length === 1, "the first render");
    studio.dependencyWatcherOf(lifeReqHarness_1.workspaceRoot).changed.fire(lifeReqHarness_1.Uri.file(filePath));
    release();
    await studio.until(() => show.held() === 1, "the show of the first render");
    show.release(new Error("no page"));
    await studio.settle();
    await studio.advance(5_000);
    await studio.settle();
    const pages = panel.htmlAssignments.map(lifeReqHarness_1.identityOfDocument).filter((identity) => identity !== undefined);
    console.log(`PROBE show-fails: renders=${asked.length} fullPages=${pages.length} pendingPage=${panel.htmlAssignments.at(-1).includes('data-sphinx-preview-status="pending"')}`);
});

(0, node_test_1.test)("PROBE event while building, then the build fails", async (t) => {
    const studio = lifeReqHarness_1.start(t);
    let calls = 0;
    let fail;
    const held = new Promise((_resolve, reject) => { fail = reject; });
    lifeReqHarness_1.setRenderOverrideForTests(async () => {
        calls += 1;
        if (calls === 1) await held;
        return { html: "<p data-sphinx-source-line=\"1\">done</p>" };
    });
    const filePath = lifeReqHarness_1.writeFile(SOURCE);
    await studio.show(filePath);
    const { panel } = await openPanel(studio);
    await studio.until(() => calls === 1, "the first render");
    studio.dependencyWatcherOf(lifeReqHarness_1.workspaceRoot).changed.fire(lifeReqHarness_1.Uri.file(filePath));
    fail(new Error("first render broke"));
    await studio.settle();
    await studio.advance(5_000);
    await studio.settle();
    console.log(`PROBE build-fails: renders=${calls} lastIsError=${panel.htmlAssignments.at(-1).includes('data-sphinx-preview-status="error"')}`);
});
