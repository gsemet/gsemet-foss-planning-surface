## Summary

Agents spent calls looking up a command's syntax, or repeated a `help` call because one name in it was wrong. The spec-writer's card named `summary set` without its syntax, and `chantier help` refused a whole call for one unknown name, most often the name of a CLI command.

## Deliverables

- The spec-writer's card gives both `summary` commands whole.
- `chantier help` prints what it knows: a topic as before, a command's name as that command's `--help`, and one last line naming what is neither:

`help lease nope leese`, before, at `68cc7eb` (exit 2, nothing printed):

```text
error: no topics nope, leese (did you mean lease?); nothing printed; help lists them all
```

After, at `411c0a2` (exit 0), the `lease` topic, then:

```text
no topic or command: nope, leese (did you mean lease?); help lists the topics, chantier --help the commands
```

## Blast radius

One command's handling of its names, one card line and their texts. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- A call with at least one known name exits 0, so that the host does not show an answered call as failed. A call with no known name stays an error (exit 2) with nothing on stdout.
- A name that is both a topic and a command prints the topic, as before.
- Near matches use a stricter likeness (0.77 instead of 0.6): over topics and commands, the looser one guessed unrelated names. A looser typo now gets no suggestion.
- The new tests are in `tests/test_help_names.py`: the existing test file was at the 400-line limit of test files.
- The size figures are not raised: the figure on the base branch already holds the card's growth.

## Known gaps

- The drop in lookups is not proven here; it shows only in later sessions.
- A subcommand's help is not answered: `help summary set` prints `summary --help` and names `set` as unknown.

<details>
<summary>Details</summary>

## Changes

- `commands/help.py`: each name is read as a topic, else a command (from the CLI's own parser, old names included), else unknown. The parser is built only when a name is not a topic.
- `references/spec-writer.md`: the two `summary` commands.
- `declare/help.py` and `CONSTITUTION.md`: the new rule.
- The card grows by 58 bytes.

## Human decisions

- One unknown name no longer refuses the whole `help` call; known names are answered and the unknown one stays visible in the output.

## Impacts

`help <command>` now answers with that command's `--help`. A script relying on a non-zero exit for one unknown name among known ones now gets 0.

## Test plan

- [x] New or changed tests (they fail on the previous code): at `411c0a2`, the new `test_help_names.py` over the `help.py` of `68cc7eb`: 7 failed, 1 passed (the `--for` refusal, kept behaviour)
- [x] Local gates at `411c0a2`: the long gate `scenario` on Windows, passed; the PR's CI is the pre-push gate for the rest
- [x] Evidence: before at `68cc7eb`, after at `411c0a2`
- [x] Review: approved at `411c0a2`
- [x] Verified at `411c0a2`
- [x] CI green at `411c0a2`

</details>

## Internal references

CR-686 of batch-37, stacked on CR-679.
