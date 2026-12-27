# CR-132, before and after

Before: base `6d01bc2b8d37083a4e4d39cdec66dce023d687cd`. After: head
`b4d4682c15c6b96b2e1276d31b1a1b7592b4367b`. In each image the base is on the left, the head on
the right, and the top band names both. `<py>` is `3.12` and `3.13`, so each row is two files.

The pairs show no change: that is what the CR asks for (C5).

| File (`py<py>-...png`) | What it shows | Result on both Pythons |
|---|---|---|
| `index-light` | `index.html`, first screen | same pixels on the full page |
| `reference-api-light` | `reference/api.html`, first screen | same |
| `reference-cli-light` | `reference/cli.html`, first screen | same |
| `cli-hr-crop` | `reference/cli.html` where the `<hr>` moved, above `okf-schema trust` | same |
| `tutorials-okfreq-traceability-light` | `tutorials/okfreq-traceability.html`, first screen | same |
| `tutorial-image-crop` | an image with alt text on that page | same |
| `explanation-okfreq-coverage-boundaries-light` | that page, first screen | same |
| `mermaid-crop` | its Mermaid diagram | same |
| `requirements-report-index-light`, `-dark` | `requirements-report/index.html`, first screen | same |
| `requirements-report-index-light-diff`, `-dark-diff` | the only region of that page that differs | the report's generation time |
| `requirement-page-light`, `-dark` | `requirements-report/okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html` | same |

## Reproduce

`<v>` is `work/verifier`, `<py>` is `3.12` or `3.13`. The scripts build a clone under
`work/scratch/r` and copy each site to `work/scratch/site/<py>-<base|head>`.

```
python <v>/build.py base <py>
python <v>/build.py head <py>
python <v>/compare.py <py>
python <v>/dom.py <py>
python <v>/anchors.py <py>
```

`shots.py <py>` and `crops.py <py>` take the screenshots; run them with the clone's `.venv`
Python, after `uv pip install --python <that python> pillow`. They serve both sites over
`http://localhost`, at 1280x900, in Chromium. The Mermaid script is loaded from its CDN.
