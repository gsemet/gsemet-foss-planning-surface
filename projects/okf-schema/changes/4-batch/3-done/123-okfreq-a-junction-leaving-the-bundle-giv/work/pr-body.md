## Description

A directory junction under `tiers/` that leads outside the bundle made okfreq exit 1 with "missing or invalid mapping frontmatter", blaming a file the project does not own. Every okfreq command that loads the requirements now gives the same refusal as `okf-schema`, "Concept path is outside the bundle", with exit code 2. It reads nothing behind the link and writes nothing.

The check is the one `okf-schema` already uses, now called by the okfreq loader before it lists any file. The commands concerned are `validate`, `lint`, `index`, `search`, `trace`, `status`, `graph`, `update-coverage`, `generate-report`, `new strs`, `new swrs`, `archive`, `retire` and `supersede`.

Requirements SwRS-OKFSCHEMA-OKFREQ-014 and SwRS-OKFSCHEMA-CORE-010 are updated. The reference documentation, the public specification, the okfreq and okf-schema skill references and the installed requirements guideline state the new rule. No example is added: making such a link depends on the host.

## Type of Change

- [x] Bug fix
- [x] Breaking change
- [x] Documentation update

## Impacts

- With a symbolic link that leaves the bundle, `index`, `search`, `trace`, `graph`, `update-coverage`, `status`, `generate-report` and the commands that change requirements now exit 2 where they used to work.
- A symbolic link to a single file outside the bundle is refused too.
- `validate` and `lint` print the refusal alone; other errors appear once the link is removed. `validate --json` still prints its JSON object.
- Python functions that load the requirements now raise `BundleBoundaryError`, which is not a `RequirementError`.
- `okfreq.core.is_boundary_finding` is removed; its only user, the old exit-code choice in the CLI, is gone.
- A link that stays inside the bundle behaves as before.

## Blast radius

Medium: every okfreq command that loads requirements goes through the changed loader, but only a bundle holding a link that leaves it behaves differently.

## Checklist

- [x] I have run `just preflight` and all checks pass (at c3f2234)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (documentation build with warnings as errors, at c3f2234)

## Human decisions

- Refuse junctions and every other directory link leaving the bundle, reusing the existing `okf-schema` check.
- Links to files are refused too; the refusal is printed alone; the Python API raises `BundleBoundaryError`.
- A link whose name, or parent folder name, starts with a dot is not checked; this limit is documented.

## Autonomous decisions

- `validate --json` prints its JSON object on standard output and also the refusal line on standard error.
- `generate-report` with no output option no longer creates `dist/` before loading the requirements; writing the report creates it.
- The changed behaviour is marked as changed in version 0.22.0, the next minor release.

## Known gaps

- The commit is not marked as breaking (no `!`, no `BREAKING CHANGE:` section), although the commit guideline asks for it. With the marker the version tool computes 1.0.0, so the choice is left to the maintainer before merging.
- The documentation says this behaviour changed in 0.22.0, while the version tool would compute a patch release from these commits; releasing as 0.22.0 needs the version to be given explicitly (`just version 0.22.0`).
- A link whose name, or parent folder name, starts with a dot is not seen by the check and behaves as before.

## Internal references

- CR-123, batch-03.
