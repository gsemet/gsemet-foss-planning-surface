Short name: `release-notes`

1. release-notes-Q1: **Source of the notes without Copilot.** The user: "dans ce cas on va faire comme Markdown Studio une PR de release avec la release note inline et dans la description puis publication automatique sans besoin de copilot". The release notes are written and reviewed in the version pull request: committed in the PR (file read by the release workflow) and also in the PR description; the tag, build, PyPI publication and GitHub release then run automatically (the existing tag-release job) with no Copilot. Model: markdown-okf-schema-studio (docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md, scripts/release_notes.py --prepare/--check, release guideline).
2. release-notes-Q2: **File and Copilot both present.** "na": Copilot generation goes away, there is no such case.
3. release-notes-Q3: **Neither file nor Copilot.** "na": no notes file for the version = the check fails before the tag (see Q4-Q6 once answered).
