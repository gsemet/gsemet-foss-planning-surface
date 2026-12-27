# Demo clips of okfreq, okf-schema and okfkb in the README and the docs

issue: https://github.com/gsemet/okf-schema/issues/77

Project: okf-schema. Destination: running batch batch-04. The release is out of scope.
Base: `origin/main` at `6d01bc2` (0.22.0) or later.

## Goal

A reader of the README or the documentation sees each tool at work before installing it: 25 seconds
of `okfreq`, 10 seconds of `okf-schema`, 15 seconds of `okfkb`. Commands are typed in a terminal
and their real output appears. The `okfreq` clip ends on the HTML report in the browser.

The clips are animated GIFs, in English. One command of the project rebuilds them when the tools
change.

## Decisions

From `02-answers.md`:

1. **Form (user).** Animated GIFs, in English, in the README and the documentation, rebuilt by a
   command of the project. Terminal first; the `okfreq` clip then shows the HTML report.
2. **Files.** Three GIFs: `okfreq` 25 s, `okf-schema` 10 s, `okfkb` 15 s, each within 2 seconds of its
   length. They loop, weigh at most about 3 MB each, and are readable at the width of the GitHub
   README.
3. **Real output.** The clips show what the real commands print on a disposable example, never
   invented text. No frame shows a user name, a home folder or a machine path.
4. **Rebuild.** `just demo-clips`, from one short script per clip kept in the repository. Frames are
   rendered with Playwright's Chromium, already used for the diagrams. The encoder is a development
   dependency or a documented tool, never a runtime dependency. The command is not part of
   `just preflight`, and CI does not rebuild the clips.
5. **Stories.** `okf-schema`: validate finds an error, lint fixes what it can, validate passes.
   `okfkb`: create a knowledge base, add a finding, search it. `okfreq`: write a requirement, link it
   to code and test with markers, trace, then the HTML report.
6. **Places.** README: at most the three clips, with useful alt text and absolute https URLs, so that
   PyPI shows them too. Documentation: the page of each tool. The clips are not in the wheel.
7. **Closing.** The PR closes issue 77. The Chief of Staff shows the three clips to the user when the
   PR is ready. There is no spec-critic.

Technical consequences, chosen here:

- **Encoder:** Pillow, in the `dev` dependency group. `just dev` then installs all that is needed, and
  neither ffmpeg nor gifski has to be on the machine.
- **README places:** one clip in each tool's section, not three moving images together at the top.
- **Documentation pages:** the tutorial of each tool, where the README and the docs home send
  readers.
- **Image URLs:** those of the published documentation. `*.gif` is in Git LFS (`.gitattributes`), and
  `raw.githubusercontent.com` answers with the 130-byte LFS pointer as text, not the image (checked
  on an existing PNG). `github.com/.../raw/main/...` works, but reads the file from LFS storage, whose
  traffic is limited per account. The documentation serves the same PNG as `image/png`.
- **Absolute paths:** `okfreq init` and `okfreq new` print absolute paths. The clip removes the path of
  the disposable folder, so that the file reads as relative to it. This is the only change made to an
  output (section 2). okfreq itself does not change.
- **The `okf-schema` story:** `lint` never repairs an error of a schema (`E4`), only the form of the
  frontmatter. The example therefore has one of each. `lint` fixes the block list and prints the error
  that remains, the value is corrected on screen, then `validate` passes.

## What changes

### 1. The command and its files

- `scripts/demo_clips/render.py`: runs the scripts, renders the frames and writes the GIFs.
- `scripts/demo_clips/okf-schema.yaml`, `okfkb.yaml` and `okfreq.yaml`: one short script per clip. Each
  holds the preparation that is not shown, the commands to type, the expected exit code of each, the
  pauses, and for `okfreq` the report pages to show. A reader can change a clip here without reading
  the renderer.
- `justfile`: recipe `demo-clips` in the group `docs`, with a one-line comment. It builds the three
  clips. No other recipe calls it. `render.py` joins the files that `style`, `style-check` and `lint`
  cover, as `showcase.py` does.
- `pyproject.toml` and `uv.lock`: `pillow` in the `dev` group. `dependencies` and the extra `diagrams`
  do not change.
- `docs/source/_static/demo/okf-schema.gif`, `okfkb.gif` and `okfreq.gif`: the results, committed
  through Git LFS like the other images.

### 2. How a clip is made

- Each clip starts from a new temporary folder with a neutral name, such as `demo` (the HTML report can
  use the folder's name as its title). The folder is removed at the end, also after a failure. The
  repository's examples are copied, never changed.
- **The line typed on screen is the line that is run**, in that folder, by the `okf-schema`, `okfkb` or
  `okfreq` of the checkout. Its standard output and error are shown in the order they were printed.
- **Only one change of the output is allowed:** the absolute path of the temporary folder is removed,
  and `/` separates the rest of that path. Nothing else is added, cut or reworded. A long output
  scrolls, as in a terminal.
- Preparation that is not shown is allowed (files of the example, a parent requirement, the text that
  completes a scaffold). It is written in the clip's script, never hidden in the renderer.
- **The build stops, with a message that names the clip and the command, and leaves the existing GIF
  as it was**, when:
  - a command gives another exit code than the script expects;
  - after the change above, an output or a report page still holds the home folder, the temporary
    folder or the checkout's path, with `/` or `\`;
  - the clip is outside its length by more than 2 seconds, or is over 3 MB (3,000,000 bytes);
  - Chromium or Pillow is missing: the message says `just dev`.
- The prompt is a plain `$`, with no user, machine or folder.
- **Readable:** the image is 960 pixels wide, with terminal text of at least 16 pixels and a contrast of
  at least 4.5:1. Each output stays long enough to be read, and the last frame holds at least
  1.5 seconds before the loop.
- The length is the sum of the frame durations stored in the GIF. It loops without end.
- Two builds need not give the same bytes: fonts, dates and generated names differ. The GIFs are
  rebuilt and reviewed by a person when a command shown in them changes.

### 3. The three stories

**`okf-schema`, 10 s (8 to 12).** Preparation: a copy of `examples/ai-llm-knowledge-base`, with two
defects in `concepts/rag.md`: a `maturity` that the schema refuses, and `tags` as a block list.

1. `okf-schema validate --path <bundle>`: the error `E4` and the warning `W7`, exit 1.
2. `okf-schema lint --path <bundle>`: the file is linted, `W7` is gone, `E4` is printed again.
3. A typed command corrects the `maturity` value.
4. `okf-schema validate --path <bundle>`: `Bundle is conformant (0 errors, 0 warnings).`

**`okfkb`, 15 s (13 to 17).** No preparation.

1. `okfkb init <folder>`: the list of what it creates, then `Created knowledge base at <folder>.`
2. `okfkb new-finding <folder> --title "..." --confidence ...`: the path of the new file.
3. `okfkb search "..." <folder>`: the finding, with its tier, confidence and path.

The finding is a plausible engineering observation, and the search words are not its whole title.

**`okfreq`, 25 s (23 to 27).** Preparation: a small project with the Python source and test of the CSV
export of `examples/okfreq-examples`, without their markers, and a requirements bundle that holds one
stakeholder requirement.

1. `okfreq new swrs "..." --derives-from ... --lifecycle proposed`, with its other required options: the
   requirement is written.
2. Typed commands put `# @implements_req <ID>` above the function and `# @tests_req <ID>` above its
   test, and show both lines in their files. `<ID>` is the one the first command printed.
3. `okfreq trace`: `implemented: 1; tested: 1; accepted: 0; missing IDs: 0`.
4. `okfreq generate-report --html-site <folder>`: the line `Generated: ...`.
5. The report just written, opened in Chromium: its home page, then the page of the new requirement with
   its source and test files. This part lasts at least 6 seconds. It shows no address bar, or one with
   the relative path only.

No frame of the report shows an unfilled `<...>` of the scaffold: the preparation completes the text
between steps 1 and 4.

### 4. README and documentation

- `README.md`: one image under the heading of each of "Use Case 1" (`okf-schema`), "Use Case 2"
  (`okfkb`) and "Use Case 3" (`okfreq`), before the quick start. The URLs are:
  - `https://okf-schema.readthedocs.io/en/latest/_static/demo/okf-schema.gif`
  - `https://okf-schema.readthedocs.io/en/latest/_static/demo/okfkb.gif`
  - `https://okf-schema.readthedocs.io/en/latest/_static/demo/okfreq.gif`
- `docs/source/tutorials/getting-started.md` (`okf-schema`), `okfkb-workflow.md` (`okfkb`) and
  `okfreq-traceability.md` (`okfreq`): the image after the introduction, with an `{image}` directive and
  the path `../_static/demo/<tool>.gif`, as the other images of these pages.
- The alt text says what happens in the clip, step by step, in one sentence. "Demo of okfreq" is not
  enough. The same text serves in both places.
- `CONTRIBUTING.md`: a short section on the clips: when to rebuild them, `just demo-clips`, where the
  scripts and the GIFs are, the one change made to the outputs, the limits of length and weight, and
  that neither preflight nor CI rebuilds them. The person who rebuilds them watches them before
  committing.

### 5. Tests

A new `tests/test_demo_clips.py`, part of the normal suite. It renders nothing and needs no Chromium:

- it runs the preparation and the commands of each clip script in a temporary folder and checks the
  exit codes, so that a change of a command that breaks a clip is seen;
- it checks the links, the alt texts and the three committed files;
- it checks the refusals of section 2 with prepared texts.

The CI jobs check the repository out without LFS files, so a GIF is a pointer there. The test reads the
weight from the `size` line of the pointer. It checks length, loop and width only when the file is a
real GIF, and otherwise skips that part with its reason.

### 6. Surfaces of the product guideline

Human documentation and verification change. The runtime, the skills, the scaffold guidance, the
requirements and the examples do not: no behavior or contract changes, and the examples are only
copied. The change summary says so. `CHANGELOG.md` is not edited by hand.

## Out of scope

- Any change to what `okf-schema`, `okfkb` or `okfreq` print, their absolute paths included.
- Video files, sound, subtitles, a player with controls, a dark and a light version, other languages.
- A CI job for the clips, and byte-identical rebuilds.
- A clip of Use Case 4, of the skills or of the Python API.
- Taking the images out of Git LFS.
- The release and its notes. PyPI shows the clips from the next published version.

## Evidence

- **C1**: at the head under test, `just demo-clips` runs from a checkout prepared with `just dev`, exits
  0 and writes the three GIFs. `git status` then shows no other changed file, and no temporary folder
  remains. The Verifier names the system used. No CI job proves this command on another one.
- **C2**: read from the committed GIFs, the lengths are 23 to 27 s (`okfreq`), 8 to 12 s (`okf-schema`)
  and 13 to 17 s (`okfkb`); each loops without end, is 960 pixels wide and weighs at most 3,000,000
  bytes. The figures are in the report.
- **C3**: the Verifier watches each committed clip and compares it with its story in section 3, step by
  step. All steps are there, in order, and the `okfreq` clip ends on the HTML report. A contact sheet
  of each clip (one frame per step) goes into the CR's evidence.
- **C4**: the text is real. For each clip, the Verifier runs the preparation and the typed commands by
  hand in a disposable folder and compares the outputs with the frames. Only the removed folder path,
  its separators, dates, UUIDs and names made from the time may differ.
- **C5**: no frame of the three clips, the report included, shows a user name, a home folder, a drive
  letter or an absolute path. The Verifier looks at every distinct screen, not only at the contact
  sheet.
- **C6**: the build refuses. With prepared texts: an output that holds the home folder, the temporary
  folder or the checkout's path, with `/` and with `\`; a wrong exit code; a clip that is too long, too
  short or too heavy. Each stops with a message that names the clip, and the existing GIF keeps its
  bytes.
- **C7**: `tests/test_demo_clips.py` runs the commands of the three shipped scripts and passes in the
  Linux and the Windows CI jobs, where the GIFs are LFS pointers. A broken command in a throwaway copy
  of a script makes it fail.
- **C8**: readable: each clip shown at 830 pixels wide, about the text column of a GitHub README, has
  terminal text that can be read without zooming. A capture of each at that width goes into the
  evidence.
- **C9**: `README.md` at the head holds exactly three clip images, each in its tool's section, with the
  URLs of section 4. Each URL ends with the path of a file that `just docs` puts in
  `docs/_build/html/_static/demo/`. No clip uses `raw.githubusercontent.com`.
- **C10**: the three tutorial pages show their clip in the built documentation, `just docs` gives no
  warning, and `tests/test_tutorial_okfkb.py` and `tests/test_tutorial_okfreq.py` still pass.
- **C11**: each alt text names the steps of its clip, and is the same in the README and in the
  documentation.
- **C12**: `uv build` at the head: neither the wheel nor the source archive holds a `.gif` or a file of
  `scripts/demo_clips/`, and the wheel's metadata does not name Pillow.
- **C13**: `just preflight` is green and does not call `demo-clips`; `.github/workflows/` does not name
  it. The GIFs are LFS files (`git lfs ls-files`).
- **C14**: after the merge and the build of the `latest` documentation, each of the three URLs answers
  200 with `image/gif`, and the README on GitHub shows the three clips. This cannot be proved before
  the merge. The Chief of Staff checks it, and checks the PyPI page after the release.
- **C15**: the PR closes issue 77, and the Chief of Staff has shown the three clips to the user before
  the merge.

## Questions for the Chief of Staff

None. The choices the answers left to the writer are listed under "Technical consequences".
