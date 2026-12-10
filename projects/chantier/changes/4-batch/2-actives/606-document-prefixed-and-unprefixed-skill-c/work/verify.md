# CR-606 verification

Head: acba73e9ce327c0ef970481bb3483cc6a82ae6c7

All claims are judged at acba73e9ce327c0ef970481bb3483cc6a82ae6c7 (base 912219faa1b1d3f202347547d788a0c6d45a7c0e, origin/main). The remote branch (`git ls-remote`) and PR 618's `headRefOid` are the same SHA. Commands ran in the worktree.

## 1. The change is documentation only, README.md

- `git diff --stat origin/main...HEAD`: `README.md | 41 +++++++++++++++++++++++++++++++++---------`, `1 file changed, 32 insertions(+), 9 deletions(-)`.
- No skill, manifest, install script, card, CLI or docs page changes (spec "Out of scope" held).

## 2. The two documentation tests pass

- `pytest -v tests/test_doc_pages.py tests/test_command_names.py` (`uv run --locked --group dev`): `collected 38 items` ... `38 passed in 3.71s`.

## 3. The worker fast gate passes

- `just check-changed origin/main`, exit 0: ruff format and check ok, mypy `no issues found in 636 source files`, lock ok, biome ok, `20 of 222 test files selected`, `232 passed in 5.61s`, release notes ok. `git status --short` empty afterwards.

## 4. Skill examples use one form; bare names only in the new passage

`grep -n -E '(^|[^A-Za-z-])/(chantier|chief-of-staff|griller|status|configure)\b' README.md`:

- Prefixed on lines 42, 47, 52, 58, 59, 64 (`/chantier-board`, the mod, unchanged), 72, 87, 91, 322-325, 354, 366-370.
- Lines 334 and 336 are the new passage: `/chantier:<name>` and the bare `/<name>` (`/chief-of-staff`). No other bare example.
- Diff: the Install paragraph, the `init` paragraph and the two Use table rows changed only the written form (`foreman`, `direct`, `init`, `reload` arguments kept). 2 of 20 quoted table rows differ.
- Both "on Claude Code, `/chantier:<name>`" parentheses are removed; one pointer "see Skill names, below" stands in the Install paragraph.

## 5. The new passage names its five points, with no unsupported host rule

Read at README.md lines 330-352 (`**Skill names.**`, under `## Install`, between the "Then restart" paragraph and the `init` paragraph).

- Both forms: `/chantier:<name>` (installed plugin) and `/<name>` (personal skills folder).
- Discovery is the cause: "depends on how your host discovered the skill, not only on the host".
- Copilot case worded as an observation: "One observed case, not a rule: in a GitHub Copilot session ...". It matches `intake/request.md`.
- How to tell form and source: the host's skill list, the `chantier:` prefix, the personal skills folder and where it points.
- Same text when both point at the same chantier; a link to another checkout runs that checkout's text.
- `grep -n -i -E 'on claude code|prefix|bare name'`: no "host X always/never prefixes" sentence. The host facts are the three the spec allows (Claude Code's prefix, T3 Code's `~/.agents/skills/` links, the Copilot observation).
- Five skills: `ls skills` = chantier, chief-of-staff, configure, griller, status; same list in `.github/plugin/plugin.json` and `SKILLS` of `scripts/install_t3code_skills.py`.

## 6. `just install-t3code-skills --uninstall` does what the passage says

Read `scripts/install_t3code_skills.py` (`_remove` unlinks only a symlink that resolves to this checkout's `skills/<name>`) and the `justfile` recipe (passes `{{args}}` to the script). Run with `--dest` set to a folder under this CR's `work/scratch/`, never the home folder:

- `just install-t3code-skills --dest <scratch>/t3-dest`: five `linked ... -> ...batch-35-CR-606\skills\<name>` lines.
- The main checkout's script, `--dest <scratch>/t3-dest --uninstall --dry-run`: five `skip ... (points to ...batch-35-CR-606\skills\<name>)` lines. Links to another checkout are left, so "in the checkout they point at" is right.
- `just install-t3code-skills --uninstall --dest <scratch>/t3-dest` from the worktree: five `removed ...` lines; `ls -A` count 0; `skills/` in the worktree intact. The empty folder was then removed.

## 7. The posted PR description (PR 618, draft) matches the diff

- Compared by script (`gh pr view 618 --json body` against `git show` of both SHAs): `passage quoted verbatim: True`; `install before found in source: True`; `install after found in source: True` (the `[...]` hides unchanged text only); both Use table rows, before and after, `in body: True`; `table rows changed: 2 of 20`.
- Rendering (`gh api repos/gsemet/chantier/pulls/618`, `body_html`): headings, quote blocks, list, table, task list and the fold render. No image.
- "Changes", "Blast radius" and "No behaviour change": claim 1.
- "Local gates at acba73e: None: the PR's CI is the pre-push gate": the project's AGENTS.md rule; the Coder's note records a `check-changed` pass, and claim 3 passes at this head.
- "Review: approved at acba73e": `chantier log CR-606` has `r1 approved at 912219f..., committed as acba73e9`.
- "Known gaps": `grep` of `docs/use-cases-foreman.md` shows the bare `/chief-of-staff` on line 12.
- Decisions (prefixed form, README only): `02-answers.md`, "Settled by the recommended options".
- Evidence, Verified and CI green boxes are unchecked. No wording fault noted.

## 8. Forge check list at the head

`gh pr view 618 --json statusCheckRollup` at acba73e:

- `just scenario (ubuntu-latest)` (the project's long gate pipeline job): COMPLETED SUCCESS.
- `just check (ubuntu-latest)`: SUCCESS. `just eval-dry-run` ubuntu and windows: SUCCESS.
- `just check` macOS 1/2 and 2/2, Windows 1/2 and 2/2: IN_PROGRESS when read. They are the Driver's check of the PR, not this verdict's.

No local `scenario` long gate was run: the project asks none of a docs-only change before its PR, and `status` reads `long gate owed: none`. If CR-606 ends as the top of a stack, the project's Windows run is owed then.

VERIFIED
