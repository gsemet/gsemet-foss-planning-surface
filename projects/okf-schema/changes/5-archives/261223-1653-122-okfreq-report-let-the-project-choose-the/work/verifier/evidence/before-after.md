# CR-122 before and after

Before is the base `24c205b` (0.20.0). After is the pushed head `0b9e655`. Each image carries its caption and was opened and looked at: it shows what the caption says, and no user name, home folder or absolute path is visible.

The images are in `evidence/` at the root of the CR folder.

## Pairs

| Before | After | What it shows |
| --- | --- | --- |
| [01-site-before-24c205b.png](../../../evidence/01-site-before-24c205b.png): "Before (24c205b): the example card on okfreq's own site, plain excerpts" | [02-site-after-0b9e655.png](../../../evidence/02-site-after-0b9e655.png): "After (0b9e655): the same card, numbered and coloured excerpts, marker line highlighted" | Same sample project, same page. Before: plain text, no line numbers. After: the file's line numbers, muted hues, comments in italics, a grey marker line with a dark bar. |
| 01 (same before: the base has no `--okfreq-code-*` setting) | [03-embedded-own-colours-0b9e655.png](../../../evidence/03-embedded-own-colours-0b9e655.png): "After (0b9e655; before 24c205b): a host page embedding the chunks with its own --okfreq-code-* values" | A host page recolours the excerpts with variables only, no class rule. |
| 01 (same before) | [04-readthedocs-light-0b9e655.png](../../../evidence/04-readthedocs-light-0b9e655.png): "After (0b9e655; before 24c205b): the Read the Docs view, light" | This project's documentation, light. |
| 01 (same before) | [05-readthedocs-dark-0b9e655.png](../../../evidence/05-readthedocs-dark-0b9e655.png): "After (0b9e655; before 24c205b): the Read the Docs view, dark" | This project's documentation, dark. |

The other images of this folder (`colours-*.png`, captured at `0b9e655`) are the working captures of the host x colours matrix.

## How to reproduce

`<worktree>` is the CR's worktree, `<scratch>` a disposable folder.

1. After: `uv build --wheel --out-dir <scratch>/dist <worktree>`, `uv venv --python 3.13 <scratch>/v`, `uv pip install --python <scratch>/v <wheel>`.
2. Before: `git -C <worktree> archive 24c205b pyproject.toml README.md LICENSE src skills`, extracted into `<scratch>/b`, then the same three commands into `<scratch>/vb`. No detached worktree was made: the longest tracked path under the scratch folder would pass the 260 characters Windows allows here.
3. Sample project: `work/verifier/probe-r3/excerpts.py` makes it in `<scratch>/c`.
4. `<scratch>/vb/.../okfreq generate-report <scratch>/c/requirements --html-site <scratch>/c/before`; the same with `<scratch>/v` and `--html-site <scratch>/c/site --html-chunks <scratch>/c/chunks`.
5. `work/verifier/probe-r3/browse.py` writes the embedding pages; `<worktree>/.venv/.../sphinx-build -W -b html <worktree>/docs/source <scratch>/docs` writes the documentation.
6. `work/verifier/probe-r3/shots.py` captures and captions the five images.
