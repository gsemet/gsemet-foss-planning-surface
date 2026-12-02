# Answers

Short name: `ovsx-secret`

Source: Open VSX's refusal of v1.14.0, read in [intake/request.md](intake/request.md). The owner's
word (2026-12-02): "Monitor la release et fix si nécessaire". There was no grill with the owner:
the four rulings below are the Chief of Staff's, given 2026-12-02 when this change request was
handed to the Spec-writer. Each ruling is recorded as given; its "Why" line is the
Spec-writer's reading of the ruling, for the Chief of Staff to correct if it differs.

## Series 1 (2026-12-02, Chief of Staff)

1. ovsx-secret-Q1, where to fix: in the code, not with an Open VSX exception. The Firebase web
   configuration (the `AIza<REDACTED>` apiKey, and its whole configuration object if the bundle's
   code never reads it) is removed from `out/bundle/excalidrawPreview.js` at bundling time, in the
   esbuild plugin of `scripts/excalidraw-bundle.mjs` / `scripts/page-bundle.mjs`, with the preview
   behaviour unchanged. The specification verifies in the code that `restore` and `exportToSvg`
   never reach the Firebase code and names the evidence.
   Why: an exception would be asked again at every release and of every other registry, and it
   would leave a third party's key in a file the extension ships for nothing; the drawer never
   uses it.
2. ovsx-secret-Q2, the guard: a check on the packaged VSIX (or on `out/bundle` and the files
   `just package` ships) for what a secret scan like Open VSX's stops on: the gcp-api-key family
   and the usual gitleaks rule families. It runs in `just package` or in the release check, so a
   release finds a finding before the tag. The specification names the tool and why: offline,
   pinned, in the project's lock files if possible, otherwise a small script with the rules that
   matter. Every other file of the VSIX (the draw.io viewer from `vendor/`, fonts, the skill) is
   scanned too, and any other finding is part of this change request.
   Why: the refusal came after the tag, the Marketplace publication and the GitHub release, so the
   versions now differ between registries; only a check that runs before the tag prevents that.
3. ovsx-secret-Q3, the release: v1.14.0 stays as published (tag, GitHub release, Marketplace) and
   this change request is no part of it. The fix ships in v1.14.1, a separate release change
   request the Chief of Staff files after this one merges. No CHANGELOG line beyond what the
   project rule asks for a fix that changes the shipped package; the specification checks the
   release-notes rules of `.agents/guidelines/release-process.guidelines.md` and says.
   Why: a published tag and Marketplace version are irreversible release actions; a new patch
   version is the project's way to ship a fix, and keeping the release apart keeps this change
   request reviewable on its own.
4. ovsx-secret-Q4, requirements and companions: requirements follow `requirements/guidelines`: an
   SwRS for the guard, with anchored markers. No feature clip, and no writing-skill change (no
   rendered syntax changes).
   Why: the constitution anchors every behaviour to an SwRS (section 1); a clip shows a feature
   the user sees, and the writing skill follows rendered syntax, neither of which this change
   touches.

## The owner's word and the Chief of Staff's rulings on the writer's questions (2026-12-02)

5. ovsx-secret-Q5, the go: the owner said "Je suis d'accord. ... Corrige et fait une release .1, et puis tu mets en CR P1 une demande de mise en place de gitleaks" (2026-12-02). The fix goes into batch-11, then the release v1.14.1. The gitleaks set-up is a separate P1 item (`2-backlog/P1/set-up-gitleaks-on-the-repository-and-on`) and is no part of this change; it starts from this change's merged state.
   Why: the owner asked for the fix and the patch release now, and the full gitleaks set-up apart.
6. ovsx-secret-Q6, push protection and the vendored rules file: the Driver vendors the file as the writer says. If GitHub push protection refuses the push because of the sample keys inside the file, it stops and reports the exact text; it never uses a bypass. The Chief of Staff's ruling for that case: the vendored copy drops the upstream sample-key lines (the `examples`/test strings of the rules), keeps the sha256 of the upstream file and of the stripped copy in a comment, and the script checks the stripped copy's sha256. Say it in the pull request.
   Why: sample keys are test data of the upstream project, not part of any rule; dropping them changes no rule.
7. ovsx-secret-Q7, `generic-api-key`: the guard keeps skipping it, as Open VSX does today. The P1 gitleaks item revisits it.
   Why: the two matches it gives here are harmless strings, and a guard stricter than the registry's would fail the release for no gain.
8. ovsx-secret-Q8, where the scan runs: in `just check`, as the writer proposes; 19 to 30 s in a parallel step is accepted.
   Why: a finding must show before the tag, and `check` runs on every change.
