# Answers

Short name: `copilot-canvas`

The owner, 2026-12-03, verbatim, after the grill of issue 604 and before any question on this item:
"Plus de question. Lance les 2 dev". The points below are therefore the Chief of Staff's rulings,
not the owner's answers; each is open to the owner's change at review.

1. Order: `comment-threads-in-file` first, this change after it, so that comment delivery and reply
   are built once, on the Markdown storage format (the prototype uses the JSON sidecar). Why: the
   issue itself points to 604, and building on the old format would be redone at once.
2. Installation: from a checkout of this repository, by a documented install step like the
   prototype's, not a published plugin or marketplace package. Why: the issue asks to document how
   to build, enable and open; publishing is an outward action nobody asked for.
3. Documents: any Markdown file of the workspace, chosen when the canvas is opened; file access
   stays inside the workspace. Why: the issue says "the selected workspace file".
4. Platforms: Windows is the supported platform of the first version; macOS and Linux are stated as
   not supported, not claimed. State the minimum Copilot App and SDK versions as verified. Why: the
   prototype's guarded write is Windows-specific and only Windows can be proved here.
5. Notifications: as the prototype: a saved comment notifies the owning conversation; the thread is
   read and answered only when it mentions `@copilot`. Why: it is what the owner built and tried.

## Rulings on the specification's questions (2026-12-03, the Chief of Staff)

The owner had said "Plus de question. Lance les 2 dev"; the Chief of Staff ruled the six questions
of `03-change-spec.md`, each open to the owner's change at review.

6. Install target (Q1): the user's extensions folder (`~/.copilot/extensions/`), by a command the
   user runs, with an uninstall step; never into the user's repository. Why: the issue forbids
   private session files, and a folder in the user's repository would be committed by mistake.
7. Untrusted workspaces (Q2): follow Copilot's folder trust when the SDK exposes it; treat the
   workspace as untrusted otherwise. Why: the safe default, and it uses the host's own trust when
   there is one.
8. Chromium test in CI (Q3): it runs on Windows in the heavy run (push to `main`, or `heavy=true`),
   not in the pull request jobs; locally it is part of the CR's proof. Why: it needs Windows and
   Chromium, too slow for every pull request, and the heavy run is where window tests already live.
9. Instances (Q4): one canvas at a time. Why: the prototype's tried behaviour; several instances add
   state nobody asked for.
10. Identifiers (Q5): the stable thread and message IDs of the `comment-threads-in-file` format
    (thread ID in `<!-- COMMENT:<thread-id>:thread`, message `id` attribute of each `<comment>`).
    Why: that format already carries them.
11. Commit scope (Q6): add the scope `canvas` to `.agents/guidelines/git-commit-allowed-scopes.md` in
    this change. Why: no existing scope names the new host.
12. Live-run points: a failure of the SDK import name, the workspace root source or the minimum
    versions in the live run is a stop reported to the owner, with no fallback. Why: each is a fact
    of an experimental host that only the owner can accept a workaround for.

## Rulings on the spec-critic's findings (2026-12-03, the Chief of Staff)

13. The page bridge is built outside `out/bundle/` (which ships in the VSIX) and the VSIX content stays unchanged, proved by a test. Why: the canvas is not part of the VS Code extension and must not grow its package.
14. The Chromium canvas test sits outside the `test:unit` glob, in its own folder, and a test proves it. Why: the unit run has no Chromium and must not depend on it.
15. Ruling A8 is replaced: the project's CI rules win (ci.guidelines rules 6, 12, 13). The `canvas` Chromium job runs on pull requests through `visual-scope` (the canvas paths join `scripts/visual-scope-paths.txt`) and `checks` depends on it. Why: a Chromium test against a simulated host is a pull-request test under rule 13, and rule 6 makes `checks` depend on every check job.
16. The new StRS names its main path and its accepting test; that test is an exception of `ACCEPTANCE_OUTSIDE_VSCODE` (and `ACCEPTANCE_OUTSIDE_DIRS`), and the "Benches" section and `docs/how-we-test.md` change with it. Why: the canvas is not the VS Code editor, so its use case cannot be accepted in real VS Code, and the bench rules change together.
17. Option a: keep the author-label check; a comment from the page whose resolved author is `Copilot` is refused; forging the `Copilot` label by editing the file is listed under Limitations. Why: the page cannot pose as Copilot, and a file edit is outside what the canvas can check.
18. Option a: the author comes from `resolveAuthor` with no setting and no Git process (the operating system user name, else "Anonymous"); `preview.showComments` takes its default, on. Why: the canvas has no VS Code settings and runs no process.
19. The order with 604 is handled by the Chief of Staff (604 enters batch-11 first). Why: batch order is the Chief of Staff's.

20. Confirmed by the Chief of Staff: the change also updates the sentence of rule 13 in `.agents/guidelines/ci.guidelines.md` so its list of skipped jobs names `canvas`, and the pull request body says so. Why: the guideline must describe the workflow the change ships; the owner reviews and merges it.

## Owner order, 2026-12-04: autonomy

Verbatim: "tu est en autonomie. tu me livres une stack tous ces changements sans me poser de nouvelle question"

Recorded by the Chief of Staff: this change is delivered in a stack (CR-543 below, CR-544 above), ready and not merged. The Chief of Staff decides the open points, the clip storyboard approval included, and reports them at delivery. Merges stay with the owner.

## Owner, 2026-12-04: out of batch-11, dedicated requirements scope

Verbatim: "On va la sortir du batch. Dans la CR tu note de créer un scope dédié dans les exigences"

Recorded by the Chief of Staff:

21. The change leaves batch-11 and waits in `3-ready`. The autonomy and stack order above ended with
    that: it covered the batch-11 delivery.
22. The canvas requirements get their own dedicated scope in `requirements/` instead of being spread
    over existing scopes.
23. Kept from batch-11, the owner's request: no commit message and no pull request body of this
    change, prototype commits included, carries a footer or trailer saying it was made with Copilot
    (`Co-authored-by: Copilot`, `Assisted-by: GitHub Copilot`, "made with Copilot"). `Assisted-by`
    naming the model stays.
