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
