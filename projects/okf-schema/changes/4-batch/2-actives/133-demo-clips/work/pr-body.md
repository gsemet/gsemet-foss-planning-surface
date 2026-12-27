## Description

A reader of the README or the documentation can now see each tool at work before installing it. Three animated GIFs show commands typed in a terminal with their real output:

| Clip | Story |
|---|---|
| `okf-schema` (about 10 s) | validate finds an error, lint fixes what it can, the value is corrected, validate passes |
| `okfkb` (about 15 s) | create a knowledge base, add a finding, search it |
| `okfreq` (about 25 s) | write a requirement, link it to code and test with markers, trace, open the HTML report |

- `just demo-clips` rebuilds them from one short script per clip in `scripts/demo_clips/`. The only change made to an output is that the temporary folder's path is removed, and `/` separates the rest of that path.
- The README shows one clip in each tool's section; the tutorial of each tool shows the same clip with the same alt text. The GIFs are stored through Git LFS.
- Pillow joins the `dev` dependency group only. `tests/test_demo_clips.py` runs the commands of the three scripts, so a command change that breaks a clip is seen.
- The bound of the `docutils` override is now `>=0.23.1,<0.24`, the range Sphinx 9.2 and myst-parser declare.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (on Windows, at `1a84ec7`)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

Verified on Windows at `1a84ec7`, and CI green at `1a84ec7` (Python 3.12 and 3.13, Windows, macOS).

## Related Issues

Closes #77

## Blast radius

Grade: **1** (local and isolated). The change adds documentation, a script, a test, a development dependency and the upper bound of a documentation dependency; nothing under `src/` changes. A plain revert restores the previous state.

## Human decisions

- Animated GIFs, in English, terminal first, the `okfreq` clip ending on the HTML report, rebuilt by a command of the project.

## Autonomous decisions

- The clips edit files with `sed -i`, which a newcomer reads more easily than `perl`.
- The encoder is Pillow, so neither ffmpeg nor gifski is needed on the machine.
- The image URLs point to the published documentation, because `raw.githubusercontent.com` serves the Git LFS pointer as text.

## Known gaps

- **UNVERIFIED:** the maintainer has not yet been shown the three clips; that is due before the merge.
- **UNVERIFIED:** the three published image URLs and their display on GitHub. The images in the README answer only after the `latest` documentation is built from the merged change; PyPI shows them from the next published version.
- The clips are built on Windows: two relative paths printed by the tools show `\` in the `okfkb` and `okfreq` clips. They are the tools' real output.
- The clips need GNU `sed`: on macOS (BSD `sed`) the tests of the two clips that use it are skipped, so those two clips were never run on macOS.
- On macOS, `just demo-clips` stops at the `okf-schema` clip, so the `okfkb` clip is not built there either.
- `just demo-clips` is not run by CI or by `just preflight`; whoever rebuilds the clips watches them before committing.

## Internal references

CR-133, batch-04.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
