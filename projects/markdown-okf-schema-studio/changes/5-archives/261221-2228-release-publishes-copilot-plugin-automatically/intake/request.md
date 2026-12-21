# The release publishes the Copilot plugin branch by itself

Source: owner, 2026-12-19, after release 1.18.0.

For 1.18.0 the publication of the `copilot-plugin` branch and the tag `copilot-plugin-v1.18.0` was a manual
dispatch (`gh workflow run release.yml --ref main -f tag=v1.18.0 -f publish=copilot-plugin`) that waited for the owner.

Wanted: the release workflow publishes the Copilot plugin by itself, after the Marketplace and Open VSX steps
succeed, with no manual dispatch. Keep it append-only, and make a re-run of the same tag safe (no second commit, no
failure when the tag already exists). Update "How to Release" in CONTRIBUTING.md and the release-process guideline.
