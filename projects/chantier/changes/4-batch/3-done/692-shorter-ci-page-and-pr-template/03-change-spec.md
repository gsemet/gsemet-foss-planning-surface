# A shorter ci page and Driver list; the PR template served by project

## Goal

A CR Driver should read only text that applies to its project.

- **The `ci` page.** 93 % of ordinary CR Drivers read `help ci`. A large part of it explains `ci.beside_gate`, which none of the four projects on the surface sets. Another part explains at length what to do when the forge lists no check.
- **The Driver's card.** Its "Rare cases" list names 16 topics. Eleven of them are already named by the card's rules, by `cr-path` or by a CLI line.
- **The PR template.** 88 of 126 ordinary Drivers, in projects that have their own PR template, also read chantier's.

After this CR, `help ci` holds what every project needs, the list names five topics, and `take` says which PR template applies.

The figures come from the study `help-topics-by-real-use` (2026-12-24), proposals 1 and 3.

## Decisions

From `02-answers.md`, where the owner kept the CR for batch-37 and asked for the advisors' recommendations:

- **A1**: the "no check" text is shortened inside `ci`, not split off. Split, it would lose as soon as 1 session in 9 fetched it.
- **A2**: the CR Driver's list keeps `retake`, `restart`, `trouble-git`, `trouble-remote` and `pr-extras`.
- **A3**: `take` names the project's own PR template, or the shipped one.
- **A4**: not included: one stack page per move, and the description check served apart.

From `intake/request.md`:

- **R1**: `ci` stops printing `ci-beside-gate` and `ci-no-check`, which stay topics of their own.
- **R2**: `ci.md` keeps the 534-byte rule on a pipeline job named as the long gate, and about 300 bytes for "No CI".
- **R3**: the CLI's `ci: beside the long gate` line names `help ci-beside-gate`.
- **R4**: `take` prints one line: the project's own template file, or `template: shipped (help pr-template pr-template-body)`.
- **R5**: `pr-template` keeps the scope and the rules; the template goes to `pr-template-body`.
- **R6**: `CONSTITUTION.md` says what `take` reads for this.

## Defaults taken (the answers leave these open)

- **D1**: the pipeline-job rule moves to `ci.md` and leaves the two `ci-beside-gate` files, so it has one home.
- **D2**: "A customised version" leaves `pr-template.md` for a Chief of Staff topic, `own-pr-template`, as the study proposes. The request's figure of 2,656 bytes counts this move.
- **D3**: `take` looks only at the files a forge reads as a template. It does not guess which guideline of the project's rules is about PRs. The pages keep saying that a template or PR rule from `$CHANTIER rules` ranks above the file the line names.
- **D4**: the line is printed where the `archive rule:` line is: in the facts of a CR's Driver (`take`, `round`, `handoff`, the Driver's brief), never in a worker's brief.

## What changes

### 1. The `ci` page

**`skills/chantier/references/topics.json`**

- `ci`: its readings are the wait page of the host (`ci-wait.md` or `ci-wait-t3code.md`), then `ci.md`. The `ci-no-check.md` reading and the `ci-beside-gate` map go.
- `ci-no-check`: unchanged. `session-shell.md` still names it.
- `ci-beside-gate`: same readings and roles. Its trigger becomes "the `ci: beside the long gate` line".

**`topics/ci.md`** gains two bullets:

- The pipeline-job rule, moved from the first bullet of `ci-beside-gate.md`. Its meaning does not change: run no `gate`; push and open the PR after the approved round; `ship`'s `off: no long gate passed at <sha>` is expected; hand back with `--no-gate "<the rule>"` once the job is green at the PR's head with `VERIFIED` there; a red run is a round; a rebase needs no carry; GitLab and Copilot unproved. Only its pointer to `help ci` is reworded, since it now stands on that page.
- "No CI", in about 300 bytes, complete enough that no second page is needed:
  - an empty first look is no conclusion, and the project's rules do not replace the look;
  - say "No CI" only after a second look, a minute or more after the push, at the same head;
  - at most one bounded wait for what remains of that minute, never a loop;
  - the note: `CI: no check listed at abc1234 (gh pr checks 12, two looks, the second a minute after the push)`.

**`topics/ci-beside-gate.md` and `topics/ci-beside-gate-t3code.md`** lose that first bullet. The rest is unchanged.

**`topics/conflicts-local-gate.md`**: "A pipeline job named as the long gate is still checked" points to `help ci` instead of `help ci-beside-gate`. The pointer in `conflicts-early-push.md` stays: it is about the outcomes of the `ci:` line.

### 2. The CLI's `ci:` line

`ci_lines` in `skills/chantier/scripts/cli/src/chantier/playbook/lines.py` ends its line with the page:

```text
ci: beside the long gate (<layer>): push at the approved round, run the long gate while CI runs (`help ci-beside-gate`)
```

It is still printed only when `ci.beside_gate` is on, and wherever it is printed today.

### 3. The CR Driver's list

The last line of `skills/chantier/references/cr-driver.md` becomes:

```text
Rare cases: `$CHANTIER help <topic>`: `retake` (a first `take` that shows a `PR:` link, a `rebase:` note); `restart` (a `take` note `resume:`, `rebase:` or `context:`); `trouble-git` (a git command in the wrong place); `trouble-remote` (a remote command fails); `pr-extras` (a prototype above 1 MB, an image to attach).
```

It goes from 1,015 to 319 bytes. Each topic that leaves the list stays named where its case arises:

| Topic | Named by |
| --- | --- |
| `session-shell`, `ci`, `handback-other`, `trouble-gate`, `refused-push`, `steering-messages` | the card's own rules |
| `conflicts`, `trouble-worker`, `pr-template`, `pr-audit` | `cr-path` |
| `lease` | the CLI's lease lines |

The topics keep `cr-driver` in their `roles`, so `help --for cr-driver` still lists them. The lists of the other Drivers do not change.

### 4. The `template:` line

A CR's Driver facts gain one line, in `cr_facts` (`skills/chantier/scripts/cli/src/chantier/commands/facts.py`), before the `workers:` line. It has one of two forms:

```text
template: <absolute path of the project's own template>
template: shipped (help pr-template pr-template-body)
```

- **Where it looks.** In the project's code repository (`repo.root`, the clone when the planning surface is external), as the `project instructions:` line does. The worktree may not exist yet at the first `take`.
- **What it looks for**, the first found, names compared without regard to case:
  1. GitHub: `pull_request_template.md` in `.github/`, then the root, then `docs/`;
  2. GitHub: the folder `.github/PULL_REQUEST_TEMPLATE/`, when it holds a Markdown file;
  3. GitLab: `.gitlab/merge_request_templates/Default.md`, else that folder when it holds a Markdown file.

  A folder with one template gives that file. A folder with several gives the folder, and the Driver picks by the project's rules.
- **When it is printed.** For each CR that opens a PR, a fix CR and a pruning campaign included. Not for a release, whose PR keeps its own form, nor for a CR that opens no PR.
- It reads the file system only: no git, no forge, no network. It does not open the template and writes nothing.

### 5. The PR template pages

- **`skills/chantier/references/pr-template.md`** keeps "Scope and precedence" and "The rules", which serve every project. Its scope says:
  - `take`'s `template:` line names the file to use;
  - a template or PR rule from `$CHANTIER rules` ranks above that file, `template: shipped` included;
  - a project's own template is used as written, and these rules fill only where it is silent;
  - the shipped template is `help pr-template-body`.

  The sentence on where the Issues References lines go stays.
- **`topics/pr-template-body.md`**, new: the section "The template", moved word for word, with its `markdown` block.
- **`topics/own-pr-template.md`**, new: the section "A customised version", for the Chief of Staff. It names both pages as the starting point (`help pr-template pr-template-body`).
- **`topics.json`**:
  - `pr-template-body`, with the roles of `pr-template` and the trigger "`take`'s `template: shipped` line";
  - `own-pr-template`, role `chief-of-staff`, trigger "the user wants their own PR template";
  - `pr-template`'s trigger becomes "writing `pr-body.md`: the scope and the rules".
- **`topics/cr-path.md`**, "The PR" bullet: title and body from the template `take`'s `template:` line names, by the rules of `help pr-template`. With `template: shipped`, both pages are read in one call.
- **`chief-of-staff.md`**, last line: `own-pr-template` replaces the link to `pr-template.md`.
- **`topics/study-pr.md`**, step 2, only if CR-676 has not removed the page: it names the `template:` line too.

### 6. The project's own files

- **`CONSTITUTION.md`** has no section on `take`'s reads today; its only mention is under "The forge calls of the batch's commands". Add a short section under "The commands", with its line in the index: `take`, `round`, `handoff` and a Driver's `brief` look in the code repository for the template files a forge reads and print the one found, read-only, with no git and no forge. It gives the measure it is built on (88 of 126 Drivers read both templates).
- **`CONTRIBUTING.md`**: the three places that describe `pr-template.md` as the default description name `topics/pr-template-body.md` for the template.
- **`evals/SCORECARD.md`**, J25: its source `pr-template.md` becomes `topics/pr-template-body.md`, which now holds the CI box.
- `AGENTS.md` does not change: no new written file and no new use of the network.

### 7. Tests

- `test_help_topics.py`: `test_the_pr_audit_list_has_its_own_file_beside_the_template` checks each heading in the file that now holds it.
- `test_handback_text.py`: `test_the_shipped_pr_template_holds_no_gap_until_a_bullet_is_added` reads `topics/pr-template-body.md`.
- `test_playbook_config.py`: the `ci:` line names its page.
- `test_brief_bytes.py`: the figures of the briefs that change are set to their new measure. The CR Driver's goes down.
- New, parametrized and in-process: the `template:` line (C4, C5).

## Out of scope

- One stack page per move, and the description check printed only in its pass (A4).
- The lists of the other Drivers' cards.
- The text of the rules in `pr-template.md`, of the template and of `pr-audit.md`.
- A key in `chantier.yaml` to name a template, and any search of the project's rules for one (D3).
- The study's other proposals (2, 4, 5 and 6).

## Evidence

Tests read the shipped files at the head under test. A prepared repository is used only for the template files, which chantier itself does not have.

- **C1**: `help ci` prints the host's wait page and `ci.md`, with the pipeline-job rule and the "No CI" rule (two looks, a minute, the note's form), and none of the text on the `ci: beside the long gate` line. Shown on the three hosts:
  - Claude Code: at most 2,900 bytes (5,018 today);
  - Copilot: the same page as Claude Code;
  - T3 Code: at most 3,550 bytes (6,058 today), with its bounded poll and no sentence saying that a command's end wakes the session.
- **C2**: `help ci-beside-gate` and `help ci-no-check` still answer on the three hosts. The pipeline-job rule is in one file only, `ci.md`.
- **C3**: with `ci.beside_gate: true`, `take`, `handoff` and `playbook` print the `ci:` line with `help ci-beside-gate`. With the key false or absent, they print no `ci:` line.
- **C4**: the `template:` line of `take`, on prepared repositories, one case per line:
  - no template: `template: shipped (help pr-template pr-template-body)`;
  - `.github/PULL_REQUEST_TEMPLATE.md`, and the same name in lower case;
  - the file in the root, and in `docs/`;
  - `.github/PULL_REQUEST_TEMPLATE/` with one file, then with two;
  - `.gitlab/merge_request_templates/` with `Default.md` among several, then with several and no `Default.md`;
  - an external planning surface: the path is in the project's clone.
- **C5**: `round`, `handoff` and the Driver's brief print the same line. A Coder's brief does not. A release and a CR that opens no PR have none; a fix CR has one.
- **C6**: `help pr-template` prints the scope and the rules without the template or "A customised version", and is at least 2,500 bytes shorter than today (5,295). `help pr-template pr-template-body` gives the rules and the whole template, whose `markdown` block is identical to today's. `help own-pr-template` gives the third section.
- **C7**: the card's list names the five topics of A2 and no other. Each of the eleven removed topics is still named by the card's rules, `cr-path` or a CLI line, shown one by one.
- **C8**: every `help` pointer of the cards and of the CLI names an existing topic, and every topic file has a topic.
- **C9**: the CR Driver's brief is smaller than at the base. The PR gives the bytes before and after for `help ci` on each host, `help pr-template` and the briefs whose figure changes.
- **C10**: a real run in a scratch project: `take` a CR with no template, read the two pages it names; add `.github/PULL_REQUEST_TEMPLATE.md`, run `handoff`, and see that file named. The output is kept in `evidence/`.

Gates: the CLI and the cards change, so the long gate covers this CR (`AGENTS.md`), with the local Windows `scenario` run if it stands where that file asks for it in a stack.

The gain in real sessions (what Drivers no longer read) shows only in the batch's closing eval. This PR does not claim it as measured.

## Notes for the batch

- CR-676 also edits `topics.json`, `facts.py`, `CONSTITUTION.md` and `CONTRIBUTING.md`, and removes the `study-driver` role and `topics/study-pr.md`. This is shared text, not a dependency. If CR-676 lands first, no new topic lists `study-driver`; if it lands second, it removes the role from `pr-template-body` too.
- A project whose PR rules are only a guideline reads `template: shipped`, and its Driver may read a template it will not use, as today (D3). PrintFamilyPhoto is such a project. okf-schema and markdown-okf-schema-studio have a forge template and get their own file named.

## Questions for the Chief of Staff

None.
