## Summary

The user's own list of fallback models (`hosts.<host>.fallback` in the project's `chantier.yaml`) could only be written by hand in the file. The board's Configuration page now shows it for each host and edits it, so the page and any other tool write the same file. A save is judged by the same check as the file itself, so the page never writes a list the command line would refuse.

## Deliverables

The Models tab, under each host's role table, gains a "Fallback models" block:

```text
Fallback models
  when a limit refuses a model, an agent starts on the next one of this list; it applies to every role of the host
  surface: sonnet, haiku (greyed, from a weaker layer)
  1. claude-sonnet-5-5 (Claude Sonnet 5.5)   [move up] [move down] [remove]
  2. claude-haiku-5-5  (Claude Haiku 5.5)    [move up] [move down] [remove]
  [ add a model v ]     (an add field and button on an open-model host)
  [ use the inherited value ]
  in effect: claude-sonnet-5-5, claude-haiku-5-5 (surface project)
  overridden by <path>      (only when the code repository's file sets the key)
```

The block on a Copilot host with two models (at `efc9df7`):

![The Fallback models block on the Models tab: two rows with move up, move down and remove, an add select, the inherit control and the line in effect](https://github.com/user-attachments/assets/7e7cfa8a-cdb0-4b48-a509-a668fe3412ba)

One save, from the page to the file:

```mermaid
sequenceDiagram
    participant U as Models tab
    participant B as config.put
    participant E as edit and edit_text
    participant C as the file's check
    U->>B: {host, key: "fallback", value: list or null} (dry run)
    B->>E: shape check, then the text rewritten
    E->>C: the whole candidate text
    C-->>B: problem lines, or none
    B-->>U: the board's own lines, or ready to save
    U->>B: Save (writes only a text that passed)
    B-->>U: wrote file, "fallback applies from the next agent start (a running agent keeps its model)"
```

Choices made:

- One list per project and host, applied to every role. Each add, move up, move down, remove or "use the inherited value" sends the project's whole new list as one change; a later pending change of the same list replaces the earlier one.
- Removing the last model takes the key back: an empty list is never written. Adding to a project that holds no list starts a new list of that model alone and does not copy a weaker layer's list (which stays shown, greyed).
- A fallback list applies from the next agent start, not at the next batch: the save answer, the board's banner (both languages), the hub's `config@1` line and `docs/web-board.md` say so for this key only. A change of a model still applies at the next batch.
- The weaker layers' list, a reset held by a layer, the list in effect with its layer and the code repository's override are shown, as for a role's key. Every refusal the page shows is the command line's own text.
- No context-size input is added; the Limits tab keeps its two rows.
- The new sheet `config-fallback.css` uses tokens only; `DESIGN.md` gains a short section, "The Configuration page, Models tab".

## Blast radius

Grade: 1. A new block on one page and one new key accepted by the board's `config.put`; the protocol version, the other keys and the Limits tab are untouched. A `git revert` restores the previous page.

## Autonomous decisions

- The edit-side code for the list (the view and the shape check) is in a new `playbook/edit_fallback.py`, and its tests in a new `tests/test_board_config_fallback.py`, because the repository's file-length test caps `edit.py` and the existing config and design test files at 400 lines. Two existing files gain one parametrized case each.
- The `config@1` event carries the effective models' ids joined by `", "` (null for none), because its schema accepts a text, an integer or null and never a list; the schema is unchanged.

## Known gaps

- The page was never run against a real board with a real limit refusal (a limit cannot be provoked on demand).
- `docs/web-board/config-pc.png` is not retaken here (`just docs-screenshots`, by hand before a release).

<details>
<summary>Details</summary>

## Changes

- `playbook/edit.py`, `playbook/edit_fallback.py`: each host of the `config.get` view gains `fallback` (`layers`, `effective`, `layer`, `overridden_by`, read through the one function that resolves the list); "Other settings" no longer lists the key; `config.put` takes `{host, key: "fallback", value}` with a list of one or more texts or null, refusing an empty list, a non-text item, a duplicate and the item `default`.
- `playbook/edit_text.py`: the list written as a block sequence under `hosts.<host>.fallback`, keeping comments, other keys, the byte-order mark and LF; null removes the key and every map it empties.
- `board/config_api.py`, `hub/schemas.py`: the board's journal line `fallback = a, b (<host>)`, one `config@1` line for the key, and the effect line `applies from the next agent start`.
- `clients/web/js/views/config-fallback.js`, `config.js`, `css/views/config-fallback.css`, `index.html`, `js/i18n/en-board.js`, `fr-board.js`: the block, its controls and its words in English and French; `config.next_batch` reworded.
- `clients/web/DESIGN.md`, `docs/web-board.md`, `docs/server-api.md`, `AGENTS.md` (the two sentences that name what the page edits).
- Tests: a new `test_board_config_fallback.py` (writes and refusals, stale hash, journals and effect lines, the view, the host and default matrix for three hosts, the page's markup and words, the docs sentences) and one case each in `test_board_config.py` and `test_limits.py`.

## Human decisions

- The Configuration page shows and edits the fallback list, so the command and the page write the same file.
- Preferences are kept per project, in the project's configuration file the page already writes.
- The switch is automatic and the list is the user's own: the page ships no list and picks no model; a running agent keeps its model, and the return is at the next agent start.
- One list per project and host, applied to every role.
- The page's Limits tab is unchanged, and no context-size input exists until a context setting does.

## Impacts

Users can edit their fallback list from the board's Models tab and see which layer sets the list in effect. Developers get a new `config-fallback` view and sheet. The screenshot shows the block on a Copilot host with a two-model list.

## Test plan

- [x] New or changed tests (they fail on the previous code): view, write and refusals, journals and effect lines, host and default matrix, page markup and words, docs sentences
- [x] Local gates at `efc9df7`: `just check` pass (3161 passed, 39 skipped); `just eval-dry-run` pass (26 of 26)
- [x] Evidence: before at `fd6529a` (no fallback block), after at `efc9df7`: a real board served from the head on a scratch surface, 66 of 66 API checks (view, write, refusals, journals, effect lines, the host and default matrix) and 23 of 23 page checks, and the screenshot above
- [x] Review: approved at `fd6529a` (round diff), committed as `efc9df7`
- [x] Verified at `efc9df7`
- [x] CI green at `efc9df7`: just check on Linux, macOS and Windows, eval-dry-run, scenario (Linux)

## Internal references

CR-539 the-web-configuration-page-shows-and-edits-the-fallback-list (batch-33). Part (c) of the configure request; part (a), the setting itself, is the change this one is stacked on.

</details>

