# Answers: okfkb update --check and --diff write nothing

The user, 2026-12-28, answering the summary that said `okfkb update --check` and `--diff` still change `index.md` and advised a next small batch: "Ok pour ton conseil. File ça dans le batch en cours et fait une release mais que quand tout le backlog P1 et inbox est fini".
No batch was open: this request opens batch-05.
Destination: running batch batch-05.
The user orders a release once the P1 backlog and the inbox are empty. This is the only item of both.

Settled by the Chief of Staff (technical, each to correct if the code says otherwise):
- `--check` and `--diff` write no file at all, in the CLI and in `update_bundle(check=True)` or `update_bundle(diff=True)`.
- They report the same index changes as the real run would make.
- `--check` exits 1 when only an index, or only a link to a superseded concept, would change. Today it exits 0 in the first case because it has just written the file. This follows its help text, "Check if files would change".
- `--diff` also shows the diff of the indexes, and keeps exit 0.
- `okfreq`: a `tiers/_schema/base.schema.yaml` that cannot be read gives its cause (`W17`) in the line `missing requirement schema`.

Spec critic: no: a small fix whose expected result is the documented one.

Specification final, 2026-12-28: no open question. The go is the user's message above.
