## Description

`okfkb update --check` and `--diff` promise to change no file, but they still created and rewrote the `index.md` files. They now write nothing, and they report what the real run would do to the indexes too. The same holds for `update_bundle(check=True)` and `update_bundle(diff=True)`, and for `okf-schema kb update`. `index_bundle` gains `check` and `diff` (default `False`), and `IndexUpdate` gains a `diff` field.

- `--check` prints one line per index that would change, and exits 1 when an index, a link to a superseded concept or a lint fix would change.
- `--diff` also shows the diff of each index that would change and of each link that would be rewritten; it still exits 0.
- `okfreq`: when `tiers/_schema/base.schema.yaml` exists but cannot be read, the `missing requirement schema` line now names the cause (`W17`).
- `okfkb` output that is redirected or captured on Windows is now UTF-8, so titles with arrows or CJK text no longer crash `--check` or `--diff`. Accented text in that output changes from cp1252 to UTF-8 too.
- A real `okfkb update` and `okf-schema index` write the same files as before (compared with `main` at 43f2217).

Requirements: SwRS-OKFSCHEMA-OKFKB-004 (new scenarios S6 and S7) and SwRS-OKFSCHEMA-OKFREQ-014. Docs: kb-commands, api and okfreq-cli references; skills `okfkb` and `okfreq`. Unaffected: `README.md` (router line still true), `src/okf_schema/data/` (no option detail there), `examples/` (no preview workflow), packaging and CI.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 58d483c)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- With a chain of superseded concepts, `--check` can still exit 1 after one real run. A run moves a link one step along the chain, so another run has something left to do; what a real run writes is not changed here.
- Right after `okfkb init`, `--check` exits 1 until the first update, which adds the marked zone to the root `index.md`. It exited 0 before.
- `Would lint:` is computed from the files as they are, so after rewriting a link the real run can lint more files than listed. The exit code is still 1.
- `okfkb validate` on a broken file whose name is not valid Unicode now ends with a `UnicodeEncodeError` traceback instead of printing the name. The exit code is 1 in both cases.

## Internal references

CR-138, batch-05.
