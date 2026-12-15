Short name: `release-notes`

1. release-notes-Q1: **Source of the notes without Copilot.** The user: "dans ce cas on va faire comme Markdown Studio une PR de release avec la release note inline et dans la description puis publication automatique sans besoin de copilot". The release notes are written and reviewed in the version pull request: committed in the PR (file read by the release workflow) and also in the PR description; the tag, build, PyPI publication and GitHub release then run automatically (the existing tag-release job) with no Copilot. Model: markdown-okf-schema-studio (docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md, scripts/release_notes.py --prepare/--check, release guideline).
2. release-notes-Q2: **File and Copilot both present.** "na": Copilot generation goes away, there is no such case.
3. release-notes-Q3: **Neither file nor Copilot.** "na": no notes file for the version = the check fails before the tag (see Q4-Q6 once answered).
4. release-notes-Q4: **Place of the notes file.** A: same layout as markdown-okf-schema-studio: `docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md`.
5. release-notes-Q5: **Check before the tag.** A: `just preflight` and CI fail when the project's current version has no valid notes file (same headings as now); without a version change nothing blocks other PRs.
6. release-notes-Q6: **Copilot.** A: removed completely: the generation script, `release-notes.yml` (manual run), the `COPILOT_GITHUB_TOKEN` secret and their documentation; manual recovery goes through the same file. The version PR description holds the same notes as the file (release guideline and docs say so).
Destination: running batch batch-02.
7. release-notes-Q7: **Secret `COPILOT_GITHUB_TOKEN`.** B: the user deletes it on GitHub themselves after the merge; no session deletes it. The CR only removes its uses and says so in the pull request.
8. release-notes-Q8: **Release guideline.** A: create `.github/guidelines/release-process.guidelines.md`, short: notes written in the version pull request, the same notes in its description.
9. release-notes-Q9: **Notes file for the published 0.19.0.** A: add one, taken from the text of the published GitHub release, so the Q5 check passes on every other pull request.
