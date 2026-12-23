import sys, pathlib
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
def sub(a, b):
    global t
    assert a in t, a
    t = t.replace(a, b, 1)
shots = """## Screenshots

The example card on okfreq's own site, before (`24c205b`) and after (`0b9e655`):

![The example card before, plain excerpts](../evidence/01-site-before-24c205b.png)

![The example card after, numbered and coloured excerpts](../evidence/02-site-after-0b9e655.png)

A page embedding the report with its own `--okfreq-code-*` values (`0b9e655`):

![A host page with its own excerpt colours](../evidence/03-embedded-own-colours-0b9e655.png)

The Read the Docs view, light and dark (`0b9e655`):

![The Read the Docs view, light](../evidence/04-readthedocs-light-0b9e655.png)

![The Read the Docs view, dark](../evidence/05-readthedocs-dark-0b9e655.png)

## Blast radius
"""
sub("## Blast radius\n", shots)
sub("<details>\n", "## Known gaps\n\n- **UNVERIFIED:** nothing was run on macOS. The macOS CI job was never acquired by a hosted runner, on the first run and on one rerun.\n\n<details>\n")
sub("- [ ] Evidence: before at", "- [x] Evidence: before at")
sub("- [ ] Verified at `0b9e655`", "- [x] Verified at `0b9e655`")
sub("- [ ] CI green at `0b9e655`", "- [ ] CI green at `0b9e655`: Linux (3.12, 3.13) and Windows passed; macOS did not run")
p.write_text(t, encoding="utf-8", newline="\n")
