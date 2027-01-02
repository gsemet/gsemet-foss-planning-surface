# CR-775 investigation (base 76eab682b, nothing run in VS Code)
Smallest change: `src/page/features/frontmatterValueEditor.ts` only. A string value of declared type `unknown` is edited as text, not YAML. Host and core unchanged. Plus FM-025, log entry, CHANGELOG line, test.
Cause: confirmed (the page opens the YAML box; the host parses the typed text as YAML).
Questions (details below):
- Q1 Empty value (`title:`): recommend it keeps the YAML box.
- Q2 Document with a schema, field undeclared or untyped, holding text: recommend included.
Risks (details below):
- R1 The no-schema text box changes keys, font and shown text.
- R2 A text value can no longer change type in place.
- R3 `runtimeFrontmatterEditor.test.ts` is near the size limit (1459 of 1500).
- R4 FM-025 says fields of unknown type are edited as YAML.

## Files and entry points

Paths are relative to the worktree.

`src/page/features/frontmatterValueEditor.ts`, lines 47-55 (`openFrontmatterValueEditor`):

```ts
const textValue = typeof value === "string" && declaredType === "unknown";
const fieldType = textValue ? "text" : declaredType;
const useYamlEditor = !textValue && !useListEditor
  && (!schemaFound || fieldType === "list" || fieldType === "unknown" || structuredValue);
```

- Setting `fieldType` alone is not enough: `!schemaFound ||` would still open the YAML box.
- `textValue` covers `newCustomKey`. Keep `newCustomKey` only for `fieldValueStyle: "plain"` (line 251); do not send that style for an existing field.
- Add `@implements_req SwRS-MDOKFSTUDIO-FM-025` there; the FM-037 marker stays.
- Without a schema a string is always `unknown` (`fieldIconType`, `src/core/frontmatter/frontmatterValidate.ts`). Arrays, objects, numbers, booleans and null keep their current editor.

No change needed in `src/core`: without `fieldValueFormat: "yaml"`, `planFrontmatterSave` (`src/core/edits/frontmatterEdit.ts`, line 109) writes the string as a string. Checked with the `yaml` library:

| Typed | Read as YAML (today) | Written as a string |
| --- | --- | --- |
| `Fix for bug #12` | `Fix for bug` | `title: "Fix for bug #12"` |
| `Step 1: install` | a mapping | `title: "Step 1: install"` |
| `[draft] Ann` | parse error | `title: "[draft] Ann"` |
| `2.0` | number 2 | `title: "2.0"` |

The `|` block of the QA file for `[draft] Ann` is most likely a flush save keeping the raw box text with the newline that Enter added (inferred, not reproduced).

Requirements and docs:
- `requirements/tiers/swrs/frontmatter/SwRS-MDOKFSTUDIO-FM-025.md`: S6 drops "a field of unknown type" for strings; add a scenario "a text value without a declared type stays the text typed" (the four cases); make "text field" in the statement include it; update the verification notes. Then a dated entry in `requirements/tiers/log.md` and `just requirements-update`.
- FM-024, FM-027 and FM-037 stay true as written. `docs/user/editing.md` already says YAML editors are for arrays and objects.
- `CHANGELOG.md`, `## Unreleased`: a `fix:` line ending `(CR-775 keep-a-typed-front-matter-text-value-whe)`.

Proof test, table-driven, in `test/page/fmtableReqFrontmatter.requirements.test.ts` (718 lines) or a new file, marked `@tests_req` for the new scenario:
- Row attributes `data-okf-schema-found="false"`, `data-okf-type="unknown"`, string value; cases `Release notes` to `Fix for bug #12`, `Short text` to `Step 1: install`, `Bob` to `[draft] Ann`, `"1.0"` (quoted in the source) to `2.0`.
- Type, dispatch Enter, then blur: today Enter only inserts a line and blur saves; with the fix Enter saves and the blur is ignored. Both post one save.
- Feed that message to `planFrontmatterSave` with a real analysis and assert the field read back is exactly the typed string. It then fails today on the data loss itself for each case.
- Also assert Enter alone saves and no `fieldValueFormat` is sent.

Existing tests: none found that expects the YAML box for a non-empty string without a declared type. The YAML-box tests use objects, arrays, numbers or booleans. "the YAML box of a field just added starts empty" (same fmtable file, line 706, value `""`, type `unknown`) still passes on its assertions, but that box becomes the text box: rename it and say why.

## Risks

- R1 The no-schema text box changes keys, font and shown text. Values derived from `useYamlEditor` and `fieldType` for these strings: Enter saves a one-line value (was a newline) and Shift+Enter adds a line; title and `aria-keyshortcuts`; one auto-resizing row; `data-okf-text-value`, so the preview font instead of monospace (`frontmatterEditorStyles.ts` lines 394-400); value shown without YAML quotes; trailing newlines stripped unless the value ended with one; "unchanged" compares values, not YAML text; a flush sends a string, never refused as invalid YAML.
- R2 A text value can no longer change type in place: `"1.0"` stays text, and a number, list or object needs a source edit or remove and add. This is what the CR asks.
- R3 `test/page/runtimeFrontmatterEditor.test.ts` is at 1459 of the 1500-line limit of `scripts/check-file-sizes.mjs`: put the table test elsewhere.
- R4 FM-025 S6 and its verification notes contradict the fix until updated.
- CI: `src/page/` is in `scripts/visual-scope-paths.txt`, so the visual and equality jobs run. No visual scenario opening this box was found.

## Questions for the user

Q1. An empty value (`title:`, read as null) has no type and still opens the YAML box, so `Step 1: install` typed there still becomes a mapping. Recommendation: keep it out of this CR. The CR is about a text value, and the YAML box is how a list or number is typed into an empty field.

Q2. With a schema, a field it does not declare, or declares without a single type (`anyOf`, `oneOf`), has the same loss when it holds text. The CR title says "when there is no schema". Recommendation: include it (the condition above does). The cost: a `oneOf` string-or-list field holding text can no longer be given a list in place. If the answer is no, prefix `textValue` with `!schemaFound &&` and keep `newCustomKey` in `fieldType` and `useYamlEditor` as today.

## Evidence plan

- Kind: UI behaviour fix (data loss).
- Primary: the new test, failing on the base and passing on the head.
- PR Impacts, by the Verifier, following "Screenshots in the PR" of `.agents/guidelines/pull-request.guidelines.md`: before (detached worktree of the base) and after (pushed head) of the open editor on a no-schema title, and of the table once saved, light theme (dark too if cheap, the box font changes); the file diff for the four cases. The QA script `changes/1-inbox/qa-270102-1037/evidence/scripts/repro-frontmatter-yaml.mjs` can drive real VS Code. No image shows the username or home folder.
- Cannot be shown: macOS and Linux (only CI runs them).
