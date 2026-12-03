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
