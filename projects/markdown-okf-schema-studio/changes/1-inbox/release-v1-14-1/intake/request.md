# Release v1.14.1

Release v1.14.1 of Markdown OKF-Schema Studio, by the project's own release procedure (AGENTS.md, .agents/guidelines/release-process.guidelines.md; the model is the release CR-538 of v1.14.0, same folder family under 4-batch). Owner's word, 2026-12-02: "Corrige et fait une release .1".

Why: Open VSX refused the VSIX of v1.14.0 ("Potential secret found in extension/out/bundle/excalidrawPreview.js:1 (rule: gcp-api-key)": the public Firebase key bundled with Excalidraw). v1.14.0 is out on the VS Code Marketplace, as a GitHub release and on the Pages; not on Open VSX. v1.14.1 carries the fix (CR-539, "open-vsx-refuses-the-vsix-a-firebase-key": the Firebase config removed from the Excalidraw bundle at bundling time, and a guard that scans the whole VSIX with gitleaks rules before the tag) and publishes on all three registries. The tag v1.14.0 stays as it is; no tag is moved.

The release waits for CR-539 to be merged (the owner merges its PR). Then the procedure: the heavy run on main's HEAD, the version commit (`just bump-version`, `just changelog-refs`), the release PR, the notes (the 1.14.1 notes say plainly that 1.14.0 reached Open VSX only as 1.14.1, and name the fix), the announcement thread drafted and never posted. CI makes the tag, the GitHub release and the publications after the release PR merges. Check the Open VSX publication before declaring the release published; Open VSX's registry had a read-only window on 2026-12-02 (retries at least 30 minutes apart, 4 tries, then ask).

The two feature clips filed 2026-12-02 (draw.io and Excalidraw from a file; Mermaid, PlantUML and Vega from files) join the notes only if approved when the PR is prepared; they never hold this release.
