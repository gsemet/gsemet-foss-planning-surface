# Review skill: an agent watches Markdown files and answers comments

Short name: `review-skill`. Product revision read: `970f3d09` (main).

## Goal, in the owner's terms

The owner wants a second agent skill in the Studio plugin, `review`, for a review loop between a
writer and an agent on Markdown files:

- `/markdown-okf-schema-studio:review` watches the files the agent just edited or was pointed to.
  It blocks on a small portable Python script (run with `uv`, inline script metadata, no
  third-party dependency) until a file changes, about 10 s after the last change. The agent then
  reads what changed, judges whether it is a comment, a remark or an ordinary edit, and reacts in
  the **agent chat**: it does what a clear comment asks (research, update, fix a typo) and says so,
  or asks in the chat when the comment is ambiguous. Then it keeps watching or leaves.
- `/markdown-okf-schema-studio:review inline` reacts **inside the Markdown file** instead: the agent
  replies in the comment thread, in the Studio comment syntax, through a CLI the skill ships, and
  leaves the thread open for the writer to resolve. After each reaction it waits again.
- The front matter declares the argument with `argument-hint:`.

The owner wrote `/writing-for-markdown-okf-studio:review`; no plugin or skill has that name. The
plugin is `markdown-okf-schema-studio`, so the command is `/markdown-okf-schema-studio:review`
(answer Q1).

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Routine | The watcher is a `uv run` script with inline metadata (PEP 723) and no third-party dependency. | §2 |
| Routine | It reports a change 10 s after the last change; option `--delay`. | §2 |
| Routine | The watched files are the ones the agent just edited or was pointed to. | §1 (step 1) |
| Routine | The `inline` argument is declared with `argument-hint:`. | §1 (front matter) |
| Q1 | A second skill `review` in the same plugin: `/markdown-okf-schema-studio:review` and `/markdown-okf-schema-studio:review inline`. | §1, §4 |
| Q2 | Any modification wakes the agent: the script returns the diff and the agent judges whether it is a comment, a remark or an ordinary edit. | §1 (step 3), §2 |
| Q3 | Default mode: the agent acts on a clear instruction (fix a typo, research, update) and says so in the chat; it asks in the chat when the comment is ambiguous; then it chooses to keep watching or to leave. | §1 (step 4) |
| Q4 | Inline mode: the agent replies in the thread (its own name as author, date and ids in the existing syntax) and leaves the thread open for the user to resolve. | §1 (step 5), §3 |
| Q5 | The watcher keeps its last seen state between waits, in a state file the script manages itself (no extra command), so a comment saved while the agent was busy is not missed. | §1 (steps 2, 6), §2 |
| Q6 | Inline mode, a remark outside a thread: the agent answers it in the chat and says so; the CLI never opens a new thread. | §1 (step 5), §3 |
| Q7 | Files as arguments: `[inline] [file ...]`. | §1 (front matter, step 1) |
| Q8 | Watcher timeout 540 s by default (one wait stays under the shell call limit); on a timeout the agent starts a new wait. | §1 (step 2), §2 |
| Destination | Running batch batch-13. | — |
| Spec critic | No (new skill content, no change of existing behaviour; the user may flip it). | — |

## Today, in the code

- `skills/` holds one skill, `skills/writing-for-markdown-okf-schema-studio/` (`SKILL.md`,
  `references/examples.md`, `references/svg.md`). The repository root is the plugin
  `markdown-okf-schema-studio` for every host: `plugin.json`, `.claude-plugin/plugin.json`,
  `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`,
  `.agents/plugins/marketplace.json`, `.github/plugin/marketplace.json`. No manifest redirects the
  skill location: each host scans `skills/`, so a second folder `skills/review/` is picked up with
  no manifest change.
- `.vscodeignore` does not exclude `skills/`: the VSIX carries it (and already excludes
  `**/__pycache__/**` and `**/*.pyc`).
- The in-file thread format is defined in `src/core/comments/inFileFormat.ts`
  (`serializeComment`, `headerLine`, `escapeThreadText`, `isThreadId`), read by
  `src/core/comments/inFileThreads.ts` (`findThreadComments`, `readThreads`, `planReply`) and
  `src/core/comments/inFileSource.ts` (`readThreadSource`). A reply is one more `<comment>` element
  inserted on its own line just before the closing `-->` of the block, with the document's first
  line ending (`lineEnding`); the author is cleaned by `cleanThreadAuthor`
  (`src/core/comments/inlineThread.ts`: control characters to spaces, spaces collapsed, empty
  becomes `Anonymous`); bodies escape `&`, `<`, `>`; attributes also escape `"`. New ids are `c_`
  and 8 lowercase hex (`formatId`, `src/core/comments/commentStore.ts`). A thread holds at most
  200 comments (`MAX_COMMENTS_PER_THREAD`, refusal text `A thread holds at most 200 comments.`); a
  body holds at most 10 000 characters (`MAX_BODY_LENGTH`).
- The writing skill documents the format for agents (SKILL.md "Review threads",
  `references/examples.md`); the check `test/core/render/writingSkill.test.ts` covers only that
  folder.
- `test/build/test_plugin_manifests.py` (SwRS-MDOKFSTUDIO-CORE-074, CORE-075) checks the manifests
  and that the writing skill exists once. It runs in `just release-tests` (part of `just check`)
  and in `just security-scan`.
- A TypeScript test that runs a Python script through `uv run --no-sync python` has a precedent:
  `test/security/builtPackage.test.ts`.
- No script in the repository uses PEP 723 inline metadata yet.

## What changes

### 1. The skill `skills/review/SKILL.md`

A new self-contained folder `skills/review/` with `SKILL.md` and `scripts/` (§2, §3). The writing
skill's rules apply to it (constitution §6 and `writing-skill-maintenance.guideline.md` "Rules for
the skill itself"): self-contained (no link or path into the repository; links stay inside the
folder), minimal, English, no emoji, at most 160 lines.

Front matter:

```yaml
---
name: review
description: Review loop on Markdown files with the writer. Watch the files you just edited or
  were pointed to, wake on each change, and react to the writer's comments and remarks, in the
  chat (default) or inside the file as replies in Markdown OKF-Schema Studio comment threads
  (inline). Use when the writer asks to review, watch or discuss a Markdown document through its
  comments.
argument-hint: "[inline] [file ...]"
---
```

`name` equals the folder name; `description` stays under 1 024 characters.

The body gives the agent this procedure (the exact wording is the coder's; every point is
required):

1. **Files.** Watch the Markdown files named after the argument, otherwise the ones the agent
   edited in this conversation or the writer pointed to. If none is known, ask the writer in the
   chat which files to watch, then start.
2. **Wait.** Run the watcher (§2) on those files with `uv run <skill folder>/scripts/watch.py`.
   The first wait of a review adds `--fresh` (the files as they are now are the starting point);
   every later wait omits it, so the watcher compares with what it last reported and a comment
   saved while the agent was working is reported at once. Give the shell call a timeout above the
   watcher's `--timeout` (10 minutes for the default of 540 s); on a host whose shell calls are
   shorter, lower `--timeout` below that limit. On exit code 3 (no change before the timeout) run
   it again, saying nothing. If `uv` is missing, `python3` (3.11 or later) runs the same script,
   since it needs no dependency.
3. **Judge.** On exit code 0 read the diff. Decide whether the change holds a comment or a remark
   for the agent: a new review thread or a new message in a thread (`<!-- COMMENT:<id>:thread`
   blocks, messages by another name than the agent's), a `<!-- TODO: ... -->` note, another HTML
   comment, or text that addresses the agent. An ordinary edit by the writer gets no reaction: wait
   again. `scripts/comment.py list` (§3) shows the threads and their messages when the diff alone
   is not enough.
4. **Default mode (no `inline`).** For a clear instruction (fix a typo, research a point, update a
   passage), do it and say in the chat what was done, in one or two lines per comment. For an
   ambiguous comment, ask in the chat. Then choose: keep watching (back to step 2) or leave, and
   say so in the chat when leaving.
5. **Inline mode (`inline`).** React as in step 4, but answer in the file: reply in the thread with
   `scripts/comment.py reply`, with the agent's own name as author (for example `Claude`, `Codex`,
   `Copilot`). A clear instruction is done and the reply says what was done; an ambiguous comment
   gets the question as the reply. Never resolve or delete a thread: the writer resolves it. A
   remark outside a thread (a `<!-- TODO -->`, a plain HTML comment, plain text addressed to the
   agent) has no thread to reply in: answer it in the chat, as in step 4, and say that it was
   answered there; never open a new thread. Then wait again (step 2).
6. **Own edits.** Since the watcher keeps what it last reported, the agent's own edits and replies
   show up in the next diff. The agent recognises them (it knows what it changed; its replies carry
   its name) and does not react to them; when a diff holds only its own changes, it waits again,
   saying nothing.
7. **Leave.** Stop watching when the writer asks it, in the chat or in a comment, and say so in the
   chat.

A short "Comment syntax" paragraph recalls only what the agent needs to read a thread (markers,
thread block, `<comment>` elements, the word `resolved`) and says that replies are written by
`comment.py`, never by hand. It also says the Studio extension is not needed to run the loop: the
writer adds comments in the Studio preview, or writes them by hand.

The last lines carry the requirement markers, as in the writing skill:
`<!-- @implements_req <SwRS id> -->` for the SwRS of §6.

### 2. The watcher `skills/review/scripts/watch.py`

A single-file Python script with PEP 723 inline metadata and no third-party import:

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
```

Command: `watch.py FILE... [--fresh] [--delay SECONDS] [--timeout SECONDS] [--interval SECONDS]
[--state-dir DIR]`.

- Defaults: `--delay 10`, `--timeout 540`, `--interval 1`, `--state-dir` = the folder
  `markdown-okf-schema-studio-review` in the system temporary folder (`tempfile.gettempdir()`).
- **State (Q5).** The script keeps, per watched file, the content it last saw, in one file of
  `--state-dir` named by the SHA-256 hex of the file's resolved absolute path. It creates the
  folder when missing and writes each state file atomically (a temporary file in the same folder,
  then a rename). The agent never runs a separate command for it.
- At start it reads every file (UTF-8). A file that does not exist or cannot be read is refused
  before any wait: exit code 2, `watch: cannot read <path>: <reason>` on stderr, state unchanged.
- The **baseline** of a file is its state entry. With `--fresh`, or when the file has no state
  entry, the baseline is the content read at start, and it is written as the state entry at once.
- If a file already differs from its baseline at start (it was saved between two waits), that is a
  change like any other: it is reported once no file has changed for `--delay` seconds, counted
  from the start.
- It polls each file every `--interval` seconds (size and modification time, then content). It
  uses polling only, so it behaves the same on Linux, macOS and Windows.
- A **change** is a content different from the baseline, or a deleted file. A save that leaves the
  content as it was (a touch) is not a change.
- After the first change it waits until no file has changed for `--delay` seconds (a burst of saves
  gives one report), then compares again with the baseline. If every file is back to its
  baseline, it goes on waiting.
- On a change it exits with code 0 and prints on stdout, per changed file in the order given:
  `changed: <path>` followed by a unified diff of the baseline and the new content (3 lines of
  context, `difflib.unified_diff`), or `deleted: <path>`. Files that did not change are not
  printed. Before exiting it writes the reported content of every watched file as its new state
  entry (a deleted file's entry is removed), so the next wait compares with what was reported.
- When `--timeout` seconds pass with no reported change, it exits with code 3 and prints
  `no change in <n> s` on stdout; the state is not changed.
- Ctrl+C (or the host stopping the call) ends it with no traceback and the state unchanged, so the
  change it was waiting on is reported by the next wait.

### 3. The comment CLI `skills/review/scripts/comment.py`

Same PEP 723 header, no third-party import. It writes the format Studio reads (see "Today, in the
code") and never anything else.

- `comment.py list FILE [--json]`: every review thread of the file, in file order: thread id,
  `open` or `resolved`, the passage between its markers (markers removed, first 200 characters),
  and each message (id, name, date, body unescaped). `--json` prints the same as a JSON list.
- `comment.py reply FILE THREAD_ID --name NAME (--body TEXT | --body-file PATH)`, `-` as PATH reads
  stdin. It inserts one `<comment>` element on its own line just before the closing `-->` of the
  thread block:
  - `id`: `c_` and 8 lowercase hex from `secrets`, not used by another message of the file;
  - `name`: cleaned like `cleanThreadAuthor` (control characters to spaces, runs of spaces to one,
    trimmed, empty becomes `Anonymous`);
  - `date`: the current UTC time as `YYYY-MM-DDTHH:MM:SS.mmmZ`;
  - body: trailing line breaks removed, `&`, `<`, `>` escaped; attributes also escape `"`;
  - line ending: the file's first one (LF when it has none), for every line written;
  - the header line is not changed: the thread stays open, or stays resolved if it was;
  - the file is written atomically (a temporary file in the same folder, then a rename) and its
    bytes outside the inserted lines are unchanged;
  - it prints `replied: <THREAD_ID> <comment id>` on stdout and exits 0.
- Refusals, each with exit code 1, a message on stderr and the file unchanged:

  | Case | Message |
  | --- | --- |
  | no thread block with that id | `comment: no thread <id> in <path>` |
  | two thread blocks with that id | `comment: another thread block uses this ID: <id>` |
  | the block has no closing `-->` | `comment: the thread block <id> is not closed` |
  | the thread holds 200 comments | `comment: A thread holds at most 200 comments.` |
  | empty body (after trimming) | `comment: the reply is empty` |
  | body over 10 000 characters | `comment: a reply holds at most 10000 characters` |
  | `THREAD_ID` or the file unreadable | `comment: <reason>` |

- Text inside fenced code blocks (`` ``` `` and `~~~` fences) is not a thread: a thread block shown
  as an example in a fence is never listed or answered.
- Out of its reach (see "Out of scope"): creating a thread (Q6: a remark outside a thread is
  answered in the chat), resolving, reopening, deleting, editing a message.

### 4. Plugin manifests, README

- The manifests need no new key (the default `skills/` scan finds the folder). Their
  `description` texts, which say "Agent skill that teaches how to write Markdown...", are updated
  to name both skills (writing for Studio and reviewing with the writer through comments), in
  `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`,
  `.codex-plugin/plugin.json` (`description`, `interface.shortDescription`,
  `interface.longDescription`) and `.github/plugin/marketplace.json` (the Codex marketplace
  `.agents/plugins/marketplace.json` carries no description), within the limits `test_plugin_manifests.py` checks (1 024
  characters for the Copilot catalog).
- `.codex-plugin/plugin.json` `interface.capabilities` gains `Interactive` (the loop talks with
  the writer), a value the test already accepts.
- `README.md`, section "Usage with coding agent": one paragraph on the `review` skill, its two
  forms and that it needs `uv` (or Python 3.11). The last-resort copy paragraph names both
  folders.

### 5. Tests

All read the shipped files under `skills/review/` at the head under test, never a copy.

- **New `test/build/test_review_skill.py`** (pytest, standard library only, added to the file list
  of `just release-tests` in the `justfile`). It runs the scripts with `sys.executable` and short
  timings (`--delay 0.5 --interval 0.1 --timeout 5`) and a `--state-dir` under the test's
  temporary folder:
  - shape of `skills/review/SKILL.md`: front matter `name: review`, `description` under 1 024
    characters, `argument-hint` that contains `inline`, at most 160 lines, no link that leaves the
    folder, no repository path (`src/`, `test/`, `requirements/`, `.agents/`);
  - both scripts carry a PEP 723 block that parses with `tomllib`, with `dependencies = []`, and
    import only standard library modules (`sys.stdlib_module_names`);
  - watch: a content change is reported with exit 0 and its diff; three saves 0.2 s apart give one
    report, not before `--delay` after the last save; a touch with the same content and a change
    reverted to the baseline are not reported and end in exit 3 with `no change in 5 s`; a deleted
    file is reported as `deleted:`; only the changed file of two is printed; a missing file at
    start gives exit 2 and leaves the state folder unchanged;
  - watch state (Q5): after a reported change, a second run without `--fresh` reports nothing
    for an untouched file (exit 3); a change saved between two runs (while no watcher runs) is
    reported by the next run with its diff against the last report; `--fresh` takes the current
    content as the baseline and reports nothing; a run ended by its timeout leaves the state as it
    was; the state file name is the SHA-256 hex of the resolved path and no temporary file is left
    in the state folder;
  - comment `reply`: the element lands just before `-->` of the right block, with a `c_` and 8 hex
    id unique in the file, a UTC date of the stated form, the cleaned name, the escaped body; a
    CRLF file stays CRLF; the header (open, and resolved) is unchanged; the rest of the file is
    byte-identical; no temporary file is left; each refusal of the table gives its message, exit 1
    and an unchanged file; a thread block inside a fence is not answered;
  - comment `list`: open and resolved threads with passage and messages, text and `--json`.
- **New `test/core/comments/reviewSkillReply.test.ts`** (unit, `just unit`): the format check
  across languages. It copies a document with one thread to a temporary folder, runs the shipped
  `skills/review/scripts/comment.py reply` through `uv run --no-sync python -I` (precedent:
  `test/security/builtPackage.test.ts`), then reads the result with `readThreadSource`: the thread
  has the new message last, with the given name, body (one with `<`, `&` and `-->`) and date, stays
  open, keeps its anchor and has no broken reason. Same with a CRLF document.
- **`test/build/test_plugin_manifests.py`**: `test_hosts_share_one_names_and_one_skill_tree` also
  asserts that exactly one `skills/review/SKILL.md` exists (no copy outside `out/`,
  `node_modules`, `.venv`).

### 6. Requirements

Per `requirements/guidelines/project.guidelines.md` "During a change", with `okfreq new` (no hand
ids):

- **New StRS** in `review-annotations`, lifecycle `proposed`: "A writer reviews a Markdown document
  with an agent through its comments". Main path S1: the writer starts the review skill on a file,
  adds a comment, the agent wakes with the change and answers (chat or inline reply), then waits
  again. Its validation test is the TypeScript test of §5 (`@tests_req <StRS>#S1`).
- **New SwRS** in `review-annotations`, derived from it:
  1. the watcher reports a quiet change with its diff against what it last reported, and nothing
     else (§2: state kept between waits, `--fresh`, delay, touch, revert, deleted, timeout, refusal
     at start); `@implements_req` in `watch.py`, `@tests_req` in
     `test_review_skill.py`;
  2. the comment CLI replies in a thread in the format Studio reads and leaves it open (§3, its
     refusals and the fence rule); `@implements_req` in `comment.py`, `@tests_req` in
     `test_review_skill.py` and `reviewSkillReply.test.ts`;
  3. the skill declares its two forms and stays self-contained (§1 front matter and shape);
     `@implements_req` in `SKILL.md`, `@tests_req` in `test_review_skill.py`.
- **SwRS-MDOKFSTUDIO-CORE-074**: the normative text and S1 say "the skills" and that each skill
  folder (`writing-for-markdown-okf-schema-studio`, `review`) exists exactly once; S2 gains the
  row "a second `SKILL.md` of the review skill exists" with outcome "the check fails (no copy)".
  `implemented_in_files` keeps its file (it is regenerated by okfreq, not edited by hand).
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Out of scope

- The agent creating a new thread, resolving, reopening or deleting a thread, or editing a message
  (Q4: the writer resolves).
- Any change to the extension (`src/`): Studio already renders and reads the threads the CLI
  writes. No VS Code command starts the review loop.
- Watching a whole folder or files the agent was not pointed to; file-system events (watchdog or
  similar): polling only, no dependency.
- A command that installs the skills (as the writing skill guideline says, a separate CR).
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: unchanged (no rendered
  syntax changes).
- Release notes: written at release time.

## Evidence

- `just check` green, including `release-tests` (with `test_review_skill.py` and
  `test_plugin_manifests.py`) and `unit` (with `reviewSkillReply.test.ts`).
- `just security-scan` green: the new Python files pass semgrep, detect-secrets, plugin-scanner and
  gitleaks with no new allow-list entry.
- `okfreq validate --check-links --project-root .` and coverage pass, with the new StRS path linked
  to its test; `just requirements-ids-check` passes.
- `claude plugin validate . --strict` passes and lists the skills `writing-for-markdown-okf-schema-studio`
  and `review`.
- A manual run, shown in the PR: in a real agent session, `/markdown-okf-schema-studio:review
  inline` on a document; the writer adds a comment in the Studio preview; within about 10 s the
  agent replies in the thread; a screenshot of the preview shows the reply in the open thread
  (no username or home folder visible). Same for the default mode, with the chat answer.
- `just preflight` passes.

## Questions for the Chief of Staff

1. **The agent's own edits after Q5.** With the state kept between waits and no extra command,
   the agent's own edits and `comment.py` replies are in the next diff, so each reaction costs one
   extra wake right after it (the agent sees only its own changes and waits again, step 6). The
   alternative is that `comment.py reply` also refreshes the watcher's state for that file; it
   removes the wake for inline replies, but if the writer saved the same file during the reply,
   the writer's change would be folded into the state and never reported. The specification keeps
   the simpler rule (no refresh, the agent recognises its own changes). Keep it?
