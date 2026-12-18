# CR-106 before and after

Before: base `867ad5b18906a69be8bba83344fee90d72b4e545` (0.19.0 behaviour, also main).
After: head `69ac145d6d6826f996516c8cdefe63d8c60a01b3`.

How both sides were built. The head wheel comes from `uv build` in the worktree at the head.
`git worktree add --detach` of 867ad5b failed on Windows (`Filename too long`, paths under
`.github/changes/` and `skills-evals/`), so no base worktree exists. The base wheel was built
by `git archive 867ad5b pyproject.toml README.md src skills`, extracted into a scratch folder, then
`uv build --wheel`. This is the same code as the base for the tool (`src/`, `skills/`); it is not a
checkout, and `docs/`, `requirements/`, `examples/` are not in it. Each wheel was installed with
`uv pip` in its own Python 3.13 environment (`ehead`, `ebase`); both report 0.19.0.

No image or screenshot was captured (the evidence is command-line output only). All logs are
scrubbed: the scratch path is `<scratch>`, other home paths `<home>`, the login `<user>`, the git
user name `<name>`.

Reproduce: from `work/verifier/`, `bash <script> head` or `bash <script> base` (a script sources
`lib.sh`, which needs the two environments and the scratch folder; they were deleted at the end).
Each run writes `evidence/<variant>-<step>.log`. Steps 5a, 5b, 7 and 7b need `WORKTREE` set to the
CR-106 worktree path. After the runs, `lib.sh` and these four scripts were edited to remove absolute home
paths (they derive the work folder from their own place and read `WORKTREE`); the edited form was not
re-run, since the scratch folder and environments were already deleted.

| Pair | What it shows | Script | Before log | After log |
|------|---------------|--------|------------|-----------|
| Scaffold version | `okf-schema init`, `okfkb init`, `okfreq init` write `"0.2"` before, `"0.3"` after; W19 for an annex, exit 0 | `step1.sh` | `base-step1.log` | `head-step1.log` |
| Exit code 2 refusal | a junction, directory symlink, nested junction, file symlink, linked `_schema/`: before every command follows the link, exits 0 or 1 and writes outside the bundle (`outside/ext.md`, `outside/sub/deep.md` modified, `outside/index.md` created); after `Error: Concept path is outside the bundle: lnk (bundle: ...). Copy the content into the bundle, or remove the link.`, exit 2, bundle and outside bytes unchanged | `step2.sh` | `base-step2.log` | `head-step2.log` |
| W19 / W24 | a file with no frontmatter and a nested `log.md`: before exit 1, after exit 0 with one W19; `"v0.2"`: before exit 1, after one W24 and exit 0 | `step2.sh`, `step10.sh`, `step11.sh` | `base-step2.log` | `head-step2.log`, `head-step10.log`, `head-step11.log` |
| Trust and stale | `generated.at` later than the event: before `human-reviewed`, after `unverified`; `stale_after: tomorrow`: before silent, after `stale: malformed` and `[STALE?]` | `step3.sh` | `base-step3.log` | `head-step3.log` |
| Supersession choice (W23) | a list in `superseded_by`: before "All files are already linted", after E4 and W23 with one block per item, no proposal, the rule of choice; applying one block then gives a clean lint and `okfkb update` rewrites links | `step4a.sh`, `step4b.sh`, `step4c.sh` | `base-step4b.log` | `head-step4b.log`, `head-step4c.log` |
| Formatter on a real example | `examples/ai-llm-knowledge-base` plus one link: before whole files rewritten (about 57 insertions and 55 deletions, line endings included), after only `links:`, `backlinks:` and one body line | `step5a.sh` | `base-step5a.log` | `head-step5a.log` |
| Formatter on requirements | one generated field made stale: before two files rewritten (213 and 226 lines), after the one line `+- src/okf_schema/cli.py` | `step5b.sh` | `base-step5b.log` | `head-step5b.log` |
| Formatter, bytes | odd spacing, a comment, a folded text, an unquoted date, `[[a, b], c]`, an inline mapping, a CRLF file: before the file is rewritten (nested list flattened, spacing changed, CRLF kept), after only the added `links:` and `backlinks:` lines, CRLF kept, a second `lint` and `lint --no-links` change nothing | `step9.sh` | `base-step9.log` | `head-step9.log` |
| okfreq supersede | before the first `supersede` writes a list of three in `superseded_by`; after one path in `superseded_by` and a list in `replaced_by`, `status: deprecated`, `req_lifecycle: superseded`; a junction or symlink under `tiers/`: before exit 0 and no error, after exit 2 | `step6.sh`, `step6b.sh` | `base-step6.log`, `base-step6b.log` | `head-step6.log`, `head-step6b.log` |
| Report version | `okfreq generate-report` after a supersede with three replacements: before `format_version: 2` and `superseded_by` a list of three; after `format_version: 3`, `superseded_by: SwRS-default-002`, `replaced_by: [SwRS-default-003, SwRS-default-004]` | `step8.sh` | `base-step8.log` | `head-step8.log` |
| No new errors | `okf-schema validate` on the repository's tiers and examples: same counts before and after (0 errors) | `step7.sh` | `base-step7.log` | `head-step7.log` |

Head only (no 0.19.0 equivalent): `head-step7b.log` (the repository's own requirements, run in
the worktree), `head-finance.log` (the finance worked example of Appendix A of the specification),
`head-step10.log` (version matrix, 24 cases), `head-step11.log` (dot names, E8, W20 to W22 and
`validate-md`).

Not captured: a base run of the finance example (not needed: it uses the 0.3 reference), and any
image.
