# Diagnosis: surface-board "STATUS files byte-identical with and without summary.json", red on ubuntu at 29a5794

## Reproduction

No Linux here (no WSL, no docker). Proof by a probe on Windows, plus a simulation of the Linux spelling:

```
cd C:/Users/<user>/Projets/chantier.worktrees/batch-33-CR-544
uv run --no-sync --project . python <CR folder>/work/debugger/probe_summary_bytes.py .
uv run --no-sync --project . python <CR folder>/work/debugger/simulate_linux_read.py
```

The probe runs the scenario's `cr_summary` section alone (35/35 pass on Windows). At
`summary_status_bytes` it prints every STATUS line, in both copies, that names a path of the world.
Output: `evidence/debugger-scenario-summary-bytes.md`.

## Cause

The files that differ on Linux are the CR's STATUS files, not the index:
`4-batch/1-pending/101-summary-alpha/STATUS.json` and `STATUS.md`.

- These files hold the CR's worktree, `<root>/proj.worktrees/batch-01-CR-101`. The text is the same in
  both copies, because `twin` is a `copytree` of `w.work` and its batch.json records the same worktree.
- The `read` helper of 29a5794 does a plain `str.replace` of each copy's root (`<root>/proj` for
  `w.work`, `<root>/proj2` for `twin`).
- On Linux, the worktree is written with forward slashes, so `<root>/proj` is a prefix of
  `<root>/proj.worktrees/...`. In `w.work`'s text that becomes `<project>.worktrees/...`. In `twin`'s
  text nothing changes, because `<root>/proj2` does not occur there. So the two texts differ.
- On Windows, the worktree is written as `str(Path)`, with backslashes (`C:\\...\\proj.worktrees`
  in JSON, `C:\...` in the Markdown). The helper's forms are posix ones (`C:/.../proj`), so they
  never match the worktree. Both texts keep it as it is, and the check passes. That is why the unit is
  391/391 on Windows.

Before 29a5794 the helper replaced nothing. The worktree lines were equal, and only the index's
`project_path` differed: that was the first red run.

`project_path` occurs only in the index's STATUS.json. `status/markdown.py` does not render it, and
the probe found it in no other file.

## Fix (scenario/run_scenario.py, `summary_status_bytes`, the `read` helper, ~line 12449)

Blank only the index's `project_path` value. Do not do a prefix replace of the root:

```python
    def read(project: Path, name: str) -> str:
        # the minute of each rewrite differs, and the index's `project_path` names each copy's own root
        text = (project / ".agents" / "changes" / name).read_text(encoding="utf-8")
        text = re.sub(r'"project_path": "[^"]*"', '"project_path": "<project>"', text)
        return re.sub(r"\d{4}-\d\d-\d\dT[\d:.+Z-]+", "T", text)
```

The simulation shows that it makes the Linux texts equal (`fixed equal: True`), and that it cannot
match the worktree line.

An equivalent fix keeps the loop but anchors each form: replace `text.replace(form, "<project>")`
with `re.sub(re.escape(form) + r'(?![\w.-])', "<project>", text)`. The targeted one above is simpler
and exact.

## Not the cause (checked)

- A resolved or symlinked temp folder: no, the CR's worktree line differs whatever the spelling of
  the root.
- `plan_path`: it is `null` here, since this world has no surface.
- `services_view`: no path.
- The surface case where `w.state` is not `w.work/.agents/changes`: this world has none.
