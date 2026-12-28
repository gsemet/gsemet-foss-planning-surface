# CR-138, before and after

Before: `43f221779cc28768155541f95b814434650b59ca` (detached worktree, `src/` only, same venv through `PYTHONPATH`).
After: `927125bc0942b24db3d63480ca5ee149d7600890` (pushed head). Windows 11, Python 3.12.
No screenshot: the change is plain command output and file writes, nothing coloured or graphical.

Reproduce each pair with `<head venv>/python -B <script>`, the scripts being in `work/verifier/`, after recreating the detached base worktree at `work/scratch/verifier/base`.

| File | Script | What the pair shows |
|---|---|---|
| `okfkb-probe.json` | `probe_okfkb.py` | 20 knowledge bases: files written by `--check`/`--diff` at both revisions (`base--check`, `base--diff`, `writes`), and the real `okfkb update` compared between them (its `index` entry passed no `--path`: see `index-base-head.txt`) (`base_head_differences`). Run with `PYTHONIOENCODING=utf-8`. |
| `windows-encoding.txt` | `probe_encoding.py` | Piped output with no `PYTHON*` variable: `okfkb update --diff` exits 0 before and 1 after (traceback) when an index holds a character outside cp1252. |
| `okfreq-base-schema.txt` | `probe_okfreq.py` | The `missing requirement schema` line without and with the `W17` cause; same exit codes. |
| `okfreq-base-schema-not-a-schema.txt` | `probe_okfreq_more.py` | An empty or comment-only `base.schema.yaml` gives no `W17` at either revision. |
| `new-tests-on-base.txt` | `probe_tests_on_base.py` | The CR's new tests against the base sources: 23 fail, the 2 guards pass. |
| `index-base-head.txt` | `probe_index.py` | `okf-schema index` gives the same files, output and exit codes before and after. |
| `link-alone.txt` | `probe_link_alone.py` | After only: a superseded link as the sole pending change, check, diff, real run, check. |
