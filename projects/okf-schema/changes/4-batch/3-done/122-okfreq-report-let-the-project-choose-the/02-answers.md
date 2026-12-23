# Answers (user, 2026-12-23, relayed request then asked directly)

The user's go: "Tu peux faire cette demande"; "Ouvre un nouveau batch avec un nouveau foreman si besoin".

1. Colouring of the two excerpts: Pygments, a required dependency of okf-schema (always installed), not an extra.
2. The setting is one entry in `requirements/config.yml` naming the requirement to show. If the id is unknown or unusable (retired, no scenario, no code marker or no test marker): print a warning in the terminal and fall back to today's automatic choice. The report is still generated.
3. After the merge: publish 0.21.0 (the version pull request is prepared by the Chief of Staff; the user merges it). Studio waits for that version.

Decided by the Chief of Staff, told to the user: the setting lives in `requirements/config.yml` (not a command option).

Request details (from intake): excerpts are syntax-coloured, keep the file's real line numbers, and highlight the marker line. Colours must stay themable with the report's `--okfreq-*` CSS variables, neutral by default, and work in the single page, the site and the `--html-chunks` outputs.

Destination: running batch batch-03.

## Answers to the specification's questions (user, 2026-12-23)

Q1 (names): `report_example` and `--okfreq-code-…` kept, shown to the user with the approval.
Q2 (one-page report): unchanged, no example card (in the approved summary).
Q3 (exempt requirement): unusable, warning and fallback (in the approved summary).
Q4 (value that is not an ID): warn and fall back; `lint` and `validate` say nothing (in the approved summary).
Q5 (default colours): NOT greys only. The user chose "B. Couleurs douces" after a mockup: a few muted hues, like usual syntax colouring, still overridable with `--okfreq-code-*`, 4.5:1 contrast. Mockup values (white-grey excerpt background): comment #57606a italic, keyword #a0245a, string #14661f, function name #1a4fa0, marker line background #ececec with a #333 left bar.

Specification: approved by the user ("Approuvée"), with Q5 as above to apply.
No spec critic (not asked by the user).

Spec open question (bar and number colours): the recommendation is followed (decided by the Chief of Staff, told to the user).

## Added by the user (2026-12-23), part of CR-122

User, verbatim: "je t ai demande de mettre ce job mac en allow failure, je ne veux pas que ca bloque une release".

In PR #99, `.github/workflows/ci.yml`: the macOS run must never block a release, neither when it fails nor while it waits for a runner. So it is not in `tag-release`'s `needs` (move it to its own job, or equivalent) and it is allowed to fail (`continue-on-error`). Windows and Linux stay blocking. A comment in the workflow says why; docs that list the CI checks are updated if they say otherwise. Do not wait for the macOS result to turn PR #99 ready.

## Added by the user (2026-12-23): one PR

User, verbatim: "fait quun seule PR des deux". Read by the Chief of Staff as: PR #99 also carries the 0.21.0 release (no separate version PR).

So PR #99 gets, after the feature commits and following `.github/guidelines/release-process.guidelines.md` and CONTRIBUTING.md: the version commit for 0.21.0 (as `scripts/version.py` makes it), the release notes file under `docs/releases-notes/`, the Tool version rows of the three files in `docs/spec/`, and the same release notes in the PR description. The user's merge publishes; nothing else tags or publishes.
