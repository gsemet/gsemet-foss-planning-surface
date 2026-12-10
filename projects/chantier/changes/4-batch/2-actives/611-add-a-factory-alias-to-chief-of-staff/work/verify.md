# CR-611 Verifier

Head: 0a5c39075eb3f0705626e73aa1c017daf5d0ea75

Base judged: origin/main `ad127fddb9c5d0ccb96f10e82a14fac4d4d45bc3` (also the merge base). PR
https://github.com/gsemet/chantier/pull/628: `headRefOid` is the head above, `baseRefName` `main`,
draft. `git status --short` in the worktree is empty. `<wt>` is the CR's worktree, `<base>` a
detached worktree of the base (removed at the end; `git worktree list` no longer names it).
Every claim below is judged at `0a5c390`.

## 1. SKILL.md frontmatter holds the argument-hint line

`git -C <wt> show HEAD:skills/chief-of-staff/SKILL.md | grep -n argument-hint`:

```
11:argument-hint: "[foreman|direct|factory] [parallel|series|stack|continuous-stack|final-stack]"
```

It is the spec's part 1 line, byte for byte. The frontmatter parses with ruamel.yaml (keys
`argument-hint`, `color`, `description`, `icon`, `name`; the value is the same string). PASS.

## 2. The help topic, from the worktree's own build

`uv run --no-sync --project <wt> python -c "import chantier;print(chantier.__file__)"` prints
`<wt>\skills\chantier\scripts\cli\src\chantier\__init__.py`.

- `chantier help factory`: exit 0, first line ``topic factory: the argument `factory`, `Factory: yes`
  in a `brief.md` (chief-of-staff)``, then `references/topics/factory.md` whole (points 1 to 12).
- `chantier help --for chief-of-staff`: line 98 names `factory`.
- `chantier help --for griller`: 22 lines, none matches `factory` (grep exit 1). `--for foreman`
  and `--for coder`: no match either.
- On `<base>`: `error: no topic factory; nothing printed; help lists them all`, exit 2.

PASS.

## 3. Tests of part 8

At the head, in `<wt>`:

- `pytest test_plugin_files.py test_help_topics.py test_brief_bytes.py test_brief.py -q`:
  `143 passed in 98.60s`.
- `pytest test_open_empty_batch.py -q`: `15 passed` (the CLI behaviour the factory opening relies
  on, `open --mode <m>` with no CR, born paused; unchanged by this CR).

The head's `test_plugin_files.py`, `test_help_topics.py` and `test_brief_bytes.py` copied onto
`<base>`: `3 failed, 91 passed`:

- `test_five_skills_the_router_and_four_thin_ones_listed_by_copilot`: `KeyError: 'argument-hint'`
- `test_factory_is_the_chief_of_staffs_topic_only`: `KeyError: 'factory'`
- `test_every_topic_stays_within_its_figure`: extra item `'factory'`

`test_brief_bytes.py` passes on the base, as expected: its figures are ceilings. The spec names
`test_brief.py` for the brief figures; they live in `test_brief_bytes.py`. PASS.

## 4. Each decision of 02-answers.md in the shipped files

Read in `git -C <wt> diff origin/main...HEAD` and the `help factory` output. "fN" is point N of
`topics/factory.md`; SKILL is the last paragraph of `skills/chief-of-staff/SKILL.md`.

| Decision | Shipped | Holds |
|---|---|---|
| Q1 alias `factory`, `factor` a typo | SKILL lists `foreman`, `direct`, `factory` only; "any other text is the user's request" | yes |
| Q2 continuous stack by default | f1 `open --mode stack` with `--delivery continuous-stack` | yes |
| Foreman mode, empty paused batch when none | f1 | yes |
| Other instructions win | f4, f12 | yes |
| Next-batch words `stack`, `parallel`, `series`, `continuous-stack` | SKILL; `topics/batch-plan-mode.md` | yes |
| Destination ask, current batch recommended, never automatic | f7 options A to D, "Never take the recommended answer without the user's" | yes |
| Added promptly, the Foreman takes it | f8 | yes |
| Empty batch pauses, stays open | f9 | yes |
| `direct` starts no Foreman and no batch | f6 | yes |
| `foreman parallel`: note it, recommend opening paused, open on a yes | f5 | yes |
| `argument-hint` | claim 1 | yes |
| `factory series` overrides the default | f4 | yes |
| Q3 hint names `stack`, `final-stack`, `continuous-stack`; `stack final` accepted | claim 1; SKILL; `batch-plan-mode.md` last line | yes |
| Q4 one retro at the close | f9, f10; `foreman.md` "End:"; `chief-of-staff.md` "End:"; `topics/batch-pause.md` | yes |
| Q5 batch closed in session: ask | f11 | yes |
| Q6 destination at "grilled enough?", before the spec | f7 first line | yes |
| Q7 the invocation is the go, plan as a report | f1 | yes |
| Q8 backlog is specify then file; free answer files unspecified | f7 option C and the paragraph after D | yes |
| Spellings `parallel`, `continuous-stack` only | SKILL word list | yes |
| Present priority row recommended | f7 option C (inbox: none) | yes |
| Finding 2 brief.md and each order say the retro waits; Foreman rule | f2; `foreman.md` | yes |
| Finding 3 mode written in `brief.md`, read back | f2; SKILL ("At a start, reload or seat takeover"). The CLI writes `brief.md` at `open` only (`commands/opening.py:331`), so the line is not overwritten | yes |
| Finding 5 factory ask is the Chief of Staff's only | `topics/where-cr-goes.md`, `topics/grill-options.md` | yes |
| Finding 7 direct batch keeps its steering, switch offered | f3 | yes |
| Findings 1, 8 to 11 | host rows (claude-code, copilot, t3code) and both proofs mark the arguments and completion unproved; tutorial and README name `factory`; every `factory` example in README is prefixed; test paths as claim 3 | yes |

The commands the cards name exist at the head (`--help`): `open --mode --delivery` (no item: born
paused), `retro draft --since 0 --epoch --write`, `triage --priority {P1..P4} | --ready`,
`order add --note`. PASS.

## 5. The PR body as posted matches the head

Read with `gh pr view 628 --json body,title,headRefOid`; rendered HTML read with
`gh api .../pulls/628` (headings, table, list, `<details>` fold and task list all render).

- Deliverables table: the four invocations match SKILL and f1, f4, f5, f6.
- Summary and the paragraph under the table: match f7, f9, f10 and the frontmatter.
- Blast radius: `git diff --stat origin/main...HEAD` lists 21 files, all under `skills/`, `docs/`
  and `README.md` (no `.py` outside `tests/`). A brief.md with no `Factory: yes` line changes
  nothing.
- Autonomous and human decisions: each found in claim 4; none invented.
- Known gaps: the retro window after "no factory" is as stated (`commands/retro.py`, `_start`: a
  paused batch starts at the pause before this one); the topic trigger in `topics.json` names
  `factory` and `Factory: yes` only, as stated. The two UNVERIFIED lines stand: no real session was
  tried, none was asked.
- Changes: each bullet found in the diff; no delivered change is left out.
- "New or changed tests (they fail on the previous code)": claim 3.
- "Local gates ... None: the PR's CI is the pre-push gate": the project's rules
  (`AGENTS.md`) and the template's wording.
- "Review: approved": `chantier log CR-611` has `r2 inspector approved at 232d91e...` and
  `committed as 2536e2f...`. `git patch-id --stable` of `232d91e..2536e2f` and of
  `ad127fd..0a5c390` are both `9967d5b8c8a5cb53d05437406fe3b2eed67a5211`, so the review carries.
- Internal references: CR and batch ids only there. Visible change: none, so no screenshot line is
  owed.

PASS.

Wording: Details/Test plan: "Review: approved at `0a5c390` (carried from 232d91e)" -> "Review: approved at `0a5c390` (carried from 2536e2f: clean rebase, the patch unchanged)"

## Forge checks at the head (`gh pr checks 628`, last read)

`just eval-dry-run (ubuntu-latest)` pass. Pending: `just check` (ubuntu, macOS 1/2 and 2/2,
Windows 1/2 and 2/2), `just eval-dry-run (windows-latest)`, `just scenario (ubuntu-latest)`. None
red. CI is not judged here; the PR's "CI green" box is rightly unchecked.

## Not run

- The whole suite and the scenario (evidence plan: the PR's CI does). The long gate has no pass at
  this head and was not run here.
- No real-session trial (not asked; UNVERIFIED in Known gaps).

## Observation, no verdict effect

`topics/retro.md` still says to write the retro at the pause with no factory exception; the
exception is in `foreman.md` and `factory.md`, as the spec's part 5 sets.

The Driver's log notes a rebase onto CR-610's branch after this pass: this judgment is of
`0a5c390` on `main`.

VERIFIED
