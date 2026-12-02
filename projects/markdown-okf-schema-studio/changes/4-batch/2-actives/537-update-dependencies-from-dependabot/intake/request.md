# Take the open Dependabot updates by hand, in one change, and close their pull requests

The owner's word (2026-12-02): "Mets à jour toi-même et clos toutes ces PR dependabot".

Eight Dependabot pull requests are open on `main` (`main` at f9a111d9):

- #578 `build: bump the uv-minor-and-patch group with 3 updates`
- #579 `build: bump the npm-minor-and-patch group with 10 updates`
- #580 `build: bump @types/node from 24.19.2 to 26.6.11`
- #581 `ci: bump softprops/action-gh-release from 2.6.2 to 3.0.4`
- #582 `ci: bump extractions/setup-just from 2.0.0 to 4.0.0`
- #583 `ci: bump actions/checkout from 4.4.0 to 7.0.1`
- #584 `ci: bump astral-sh/setup-uv from 5.4.2 to 10.4.0`
- #585 `ci: bump actions/upload-pages-artifact from 3.0.1 to 5.0.0`

Do the same updates in this repository ourselves, in one change request, so the lock files and the workflows move together on the current `main` and the project's own gates prove them. Rules to keep:

- Lock files regenerated with the project's tools (`npm`, `uv lock`), never edited by hand; the GitHub Actions stay pinned to a commit SHA with the tag in a comment, as `.github/dependabot.yml` says.
- Each major update (the five actions, `@types/node`): read the release notes of every major crossed and say what changes for this repository. An update that cannot be taken (for example `@types/node` 26 against the Node 24 of `.nvmrc`) is declined with its reason in the pull request and an `ignore` entry for that version in `.github/dependabot.yml`, so Dependabot does not open it again.
- A workflow change is only proved by a real run: the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) at the head, plus `just preflight` at the head in the foreground (constitution, section 4).
- The pull request body names each taken and each declined update, with the Dependabot pull request it replaces.

Closing the eight Dependabot pull requests is not part of the change: the Chief of Staff does it, with a comment naming the replacing pull request.
