import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding="utf-8")
evidence = """## Evidence

Each walk on the bench failed under its own temporary break of the product code, since reverted:

| Walked path | Break | What failed |
| --- | --- | --- |
| Edit in an untrusted workspace | the save is refused when reads are restricted | timed out waiting for the save to write the edited text |
| Load a local image | the document folder is not an allowed folder | no allowed folder holds the workspace |
| Preview a hostile document | an unresolved remote resource is kept | two images are loaded, none expected |
| Copy button | nothing is written to the clipboard | timed out waiting for the code to be written and the page to say "Copied" |
| Host answers an edit | the page keeps the old render identity | the page does not carry the identity of the new render |
| The Studio's own texts | a toolbar label names Sphinx | the label is reported |
| No network call | the host requests a local address | the host process opened a connection |

The real VS Code jobs passed in [a full run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/51963048467). The trust acceptance job took 95 s (test step 62 s, installed-extension window 29 s); its limits stay at 5 minutes for the job and 3 for the test step.

| CI job | Before | After | Limit |
| --- | --- | --- | --- |
| `visual` | 413 s | 353 s | 12 min |
| third visual job, which runs the walks | 274 s | 291 s | 12 min |
| `static` | 161 s | 274 s | 8 min |
| `static-windows` | 338 s | 363 s | 11 min |

Walk times in CI: untrusted edit 1.9 s, local image 0.2 s, hostile document 0.2 s, Copy button 1.7 s, edit update 0.3 s, own texts 0.2 s, no network 0.8 s, the two bench checks 0.2 s and 0.4 s. The install and package test takes 107 s in `static` and 203 s in `static-windows`.

"""
s = s.replace("## Blast radius", evidence + "## Blast radius")
s = s.replace("which takes under two minutes more on a developer machine", "which takes two to three minutes more on a developer machine")
s = s.replace("the final commit changes only a requirement marker comment in the installed-window test", "of what the real VS Code jobs run, the final commit changes only a requirement marker comment in the installed-window test")
s = s.replace("- [ ] New or changed", "- [x] New or changed").replace("- [ ] Requirements:", "- [x] Requirements:").replace("- [ ] Changelog:", "- [x] Changelog:")
s = s.replace("- [ ] Local gates: `just check` passed", "- [x] Local gates: `just check` passed at faf5868")
s = s.replace("- [ ] Review", "- [x] Review: committed as faf5868").replace("- [ ] CI green", "- [x] CI green at faf5868")
p.write_text(s, encoding="utf-8", newline="\n")
