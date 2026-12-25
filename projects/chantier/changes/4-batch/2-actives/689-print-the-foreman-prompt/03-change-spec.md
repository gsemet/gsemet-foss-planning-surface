# Print the Foreman's whole start prompt from `brief foreman`

## Goal

The Chief of Staff starts a Foreman the way a Driver is started: it runs one command and passes what it prints, unchanged. Nothing is composed by hand any more, and no fact is written twice.

Today `help foreman-start`, step 4, has the Chief of Staff write the prompt itself: first line, title, first step, `CLI:`, `Repository:`, `Team:` and `Needs:`. Cost eval run 13 recorded it as finding 3 (`evals/results/real-foreman-2026-12-17-run13.md`): "The Foreman's prompt was built by hand", with the Team copied from `playbook` and a made-up `Needs: none beyond the brief`. The Foreman then runs `brief foreman` again itself, although the Chief of Staff has just run it for the model and the effort.

## State of the code

Paths are relative to `skills/chantier/`; the CLI is `scripts/cli/src/chantier/`. Read on `main` at `98be76df`, which holds CR-665 (the printed session titles), the CR this one builds on.

- `brief foreman --batch <b> --epoch <n>` (`commands/brief.py`) writes the brief file and prints, above `=== start`, only the `session title:` line and `Read <file> whole, first.`. It prints no first line: the Foreman has no agent file, and its `first` is `null` in `roles.yaml`.
- The brief file's facts (`_foreman_lines`) hold the CLI, the repository, the batch, the number, the stack's shape, the `team:` lines, the `timing:` lines and `Needs:` when the playbook gives the Foreman skills or tools.
- Two things that step 4 puts in `Team:` are **not** in the brief file: the project's extra review steps (`review_steps` in `plugin_files.py`, which only a Driver's brief gets) and the warning that a steering wake is longer than the cache's TTL (`timing_warnings` in `playbook/lines.py`).
- `foreman set` ends with `next: $CHANTIER brief foreman --batch <b> --epoch <n>` (`_claim` in `commands/seat.py`), for a Foreman and for a Chief of Staff in direct mode alike.

## Decisions

- **D1**: `brief foreman` prints the whole prompt above `=== start`: the first line, the title, the read line. No new command.
- **D2**: `Team`, `Needs`, `CLI` and `Repository` leave the prompt; the brief file holds them.
- **D3**: the Foreman does not run `brief` at its first start; it runs it only after a compaction.
- **D4**: the first line still starts with `chantier Foreman n°`: the eval kit recognises a Foreman by it (`role_of` in `evals/kit/behaviour.py`).
- **D5**: the CR is in batch-37, above CR-665, and is one CR.

D1 to D4 are the advisor's recommendations, applied on the owner's word ("Recommandations des advisors", 2026-12-24).

## What changes

### 1. The printed prompt (`commands/brief.py`, `roles.yaml`)

With a batch, on every host, the output above `=== start` is exactly:

```text
chantier Foreman n°<n> of batch <batch>, for the Chief of Staff <session id>.
session title: [<code>] ⚙️ <Project> · Foreman (Batch <nn>)
Read <git folder>/chantier/briefs/<project>/<batch>/none-foreman.md whole, first.
```

- `<n>` is the number on the brief file's `epoch:` line: `--epoch` when given, else the batch's current number. The two never differ.
- `<session id>` is the `session` of the seat (`read_seat` in `core/seat.py`), not the calling session's own id: a Foreman that runs the command after a compaction gets the Chief of Staff's id too. With no seat recorded, the line ends `for the Chief of Staff.`; the command does not refuse.
- The template of the first line is data in `roles.yaml`, not text in the Python code. `roles_data.py` today requires `first` and both wrappers to be all set or all null; the Foreman is a session with no wrapper, so the data must be able to say so, and that check stays as strict for every other role. The Foreman gains no agent file, and `playbook` prints no new "prompt, first line" line for it.
- The title line keeps CR-665's wording, `session title:`.
- **Direct mode.** CR-665 prints two labelled titles in the prompt there, so it could not be passed unchanged. The prompt now holds the Foreman's title alone, as `session title: …`. The brief file keeps both labelled lines, for a Chief of Staff that steers the batch itself and reads the file.
- With no batch, the output does not change: no first line and no title.
- The `=== start` block does not change, `--offered` and `--provider` included.

### 2. The brief file holds what leaves the prompt (`_foreman_lines`)

So that D2 loses nothing, the facts gain, beside the present `team:` and `timing:` lines:

- one line per extra review step of the project, in the project's order: `team: review step <name>: <text>`, read with `review_steps`; none when the project has none;
- the lines of `timing_warnings` for the batch's host, when there are any.

`Needs:` stays as it is: printed only when the playbook gives the Foreman skills or tools. Nothing is printed in its place when there are none.

### 3. The words that send the Foreman to `brief`

- `_claim` in `commands/seat.py`: the `next:` line after `foreman set` no longer tells a Foreman to run `brief` again. It serves both readers: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run `$CHANTIER brief foreman --batch <b> --epoch <n>` and read its file whole. The full command stays on the line.
- `START_FOREMAN` in `commands/opening.py` (printed by `open`, with or without a CR): start the Foreman with the output of `brief foreman --batch <b> --epoch <n>` above `=== start`, passed unchanged. It no longer says that this is the Foreman's first step.

### 4. The cards

- `references/topics/foreman-start.md`, step 4: the list of what the prompt holds is replaced by the Drivers' rule. Run `$CHANTIER brief foreman --batch <batch> --epoch <n>` (on T3 Code with `--offered` and `--provider`) and pass its output above `=== start` unchanged as the whole prompt; the start call's title is its `session title:` line. The same single run gives the model and the effort. `<n>` stays the next number (`foreman get` plus one; a new batch claims 1). The rest of the step stays: the host row, the check of the model, the unfit session, and word for word the sentence that `docs/protective-rules.md` N1 quotes.
- The same step names the only lines that may follow the printed prompt: a `Resume:` line (`topics/direct-mode-back.md`, `topics/recovery.md`, `concepts.md`) and the user's own words for a workaround they allowed for that batch. Those three files keep their `Resume:` texts.
- `references/foreman.md`, "Start": the compaction line says to run `$CHANTIER brief foreman --batch <batch> --epoch <n>` again and read its file whole. No other step tells the Foreman to run `brief`. The order of its start steps does not change.
- `references/concepts.md`, the paragraph on the prompts `brief` prints: the Foreman's is among those passed unchanged.
- `references/chief-of-staff.md`: the direct mode paragraph does not change (there the Chief of Staff runs `brief foreman` for itself). Edit the card only where it would contradict step 4.
- The `start-foreman` rows of `references/hosts/*.json` already take the title, model and effort from the brief; they change only if a word contradicts step 4.

The cards should get shorter overall. The figures `TOPICS_TOTAL` and `REFERENCES_TOTAL` (`tests/test_help_topics.py`) are not raised; the Foreman's figure in `tests/test_brief_bytes.py` is raised only if its measure asks for it.

### 5. Documents outside the skill

- `CONSTITUTION.md`, "`brief`": for the Foreman, the printed prompt opens with its numbered first line, and the command reads the seat for it. It still records nothing.
- `evals/claude-planted/RUNBOOK.md`, row "Open": the project's two review steps reach the Foreman in its brief, no longer "in the Foreman's prompt".

### 6. Tests

Extend the existing tests rather than add files: `test_brief.py` (the Foreman now has a first line), `test_session_titles.py` (one title in the prompt in direct mode, both labelled lines in the file), `test_open_empty_batch.py` (the new `START_FOREMAN` words), and the test that covers `foreman set`'s `next:` line, if there is one.

## Out of scope

- Any new command or option, and any refusal added to `brief foreman`.
- The prompts of the Drivers, workers, critics and Grillers.
- The models, the efforts and the `=== start` block.
- What the Foreman does once started, and the content of its card beyond the compaction line.
- Rewriting past eval reports, release notes or proofs.
- The shape of `$CHANTIER` (the inbox item `skills-use-the-launcher`).

## Evidence

- **C1**: in a Foreman batch with a seat, `brief foreman --batch <b> --epoch <n>` prints above `=== start` exactly the three lines of section 1, with the number given, the seat's session id and the right title. Shown on the `claude`, `copilot` and `t3code` hosts.
- **C2**: with no seat, the first line ends `for the Chief of Staff.` and the command exits 0; with no batch, the output is the same as before the change.
- **C3**: run from a session other than the seat's, the first line still names the seat's session id.
- **C4**: in a direct batch, the prompt holds one title, the Foreman's; the brief file holds both labelled titles.
- **C5**: the brief file holds the CLI, the repository, the `team:` lines, one `team: review step` line per review step of the project, and `Needs:` when the playbook gives the Foreman skills or tools; the prompt holds none of them. Shown on a project with two review steps and a configured role, and on a project with neither.
- **C6**: a batch whose steering wake is longer than its cache TTL has the warning in the Foreman's brief file; a batch where it is not longer has none.
- **C7**: `foreman set` and `open` (with a CR, and empty) print the words of section 3. Neither tells a Foreman that already has its prompt to run `brief` again.
- **C8**: the shipped `topics/foreman-start.md`, read at the head under test, no longer asks for a `Team:`, `Needs:`, `CLI:` or `Repository:` line in the prompt and says to pass `brief foreman`'s output unchanged; the shipped `foreman.md` has the Foreman run `brief` only after a compaction.
- **C9**: the eval kit's `role_of` (`evals/kit/behaviour.py`, unchanged) returns `foreman` for the first line that the CLI printed in C1, not for a copy typed in the test.
- **C10**: `TOPICS_TOTAL` and `REFERENCES_TOTAL` are not raised, and the sizes of `foreman-start.md` before and after are given in the PR.
- **C11**: the project's gates pass: the `check` jobs and `just eval-dry-run` at the PR's head, the `scenario` job on ubuntu, and the local Windows `scenario` run when this CR is the top of the stack or of its part.

No real Foreman is started to prove this CR. The batch's closing cost eval (`real-foreman`, `stack`) is the first real run of the new start; that finding 3 of run 13 does not come back is read there, after the merge.

## Questions for the Chief of Staff

None blocks the work. Each has a default, written above:

1. The advisor's premise that the brief file already holds the Team is only partly true: the review steps and the cache warning are missing. Section 2 adds them so that nothing is lost. The alternative is to leave them out: each Driver's own brief already carries the review steps, and the Foreman reads the project's rules. Keep the addition?
2. In direct mode, the prompt drops the Chief of Staff's own title, which CR-665 had put there; it stays in the brief file. This changes a behaviour merged in this same batch. Agreed?
