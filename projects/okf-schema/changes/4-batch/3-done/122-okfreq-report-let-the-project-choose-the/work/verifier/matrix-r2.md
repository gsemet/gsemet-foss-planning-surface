# CR-122 matrix probe, round 2

Result: NOT all cells pass: one FAIL (a real use case named in report_example gets the wrong reason). Every other cell of both matrices and Other checks 1 and 3 pass.
Head: a4698a99f6ac67ae6b29f523623f41d4d218c8db
open: FAIL "A use case (StRS) named in report_example"

Not pushed. No gate, no test suite, no verdict, no before and after, no PR description.

## Setup

SHA a4698a9. Commands: `uv build --wheel --out-dir <scratch>/vm/dist <worktree>`; `uv venv --python 3.13 <scratch>/vm/v`; `uv pip install --python <venv> <wheel>`. Every okfreq call below is that installed `okfreq`, on scratch projects made with `okfreq init` and `okfreq new`, each its own git repository.
Scripts and raw logs: work/verifier/probe-r2/.

## Matrix: setting and output

`okfreq generate-report <root> --html-...`. SwRS-default-001 is the automatic choice, SwRS-default-002 the other usable one.

### PASS not set x site

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-site`

```text
PASS | not-set | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr ''
```

### PASS not set x chunks

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-chunks`

```text
PASS | not-set | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr ''
```

### PASS not set x single

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-single`

```text
PASS | not-set | --html-single | exit 0 | card {'single': 'no-card'} | stderr ''
```

### PASS usable, not automatic x site

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-site`

```text
PASS | usable | --html-site | exit 0 | card {'site': 'SwRS-default-002'} | stderr ''
```

### PASS usable, not automatic x chunks

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-chunks`

```text
PASS | usable | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-002'} | stderr ''
```

### PASS usable, not automatic x single

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-single`

```text
PASS | usable | --html-single | exit 0 | card {'single': 'no-card'} | stderr ''
single page equals the not-set one (times removed): True
```

### PASS unusable, each reason of the table x site

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-site`

```text
PASS | not an ID: empty string | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: empty value | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: list | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example ["SwRS-default-001"] cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: number | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example 12 cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | no requirement | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows SwRS-default-001 instead.\n'
PASS | retired | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-003 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | no scenario | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-004 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | exempt, with markers | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-005 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | no code marker | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-006 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
PASS | no test marker | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-007 cannot be shown: it has no test marker. The report shows SwRS-default-001 instead.\n'
```

### PASS unusable, first reason wins x site

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-site`

```text
PASS | several: retired+flat+exempt | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-008 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | several: flat+exempt | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-009 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | several: exempt+no markers | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-010 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | several: no code+no test | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-011 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
```

### PASS unusable, each reason of the table x chunks

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-chunks`

```text
PASS | not an ID: empty string | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: empty value | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: list | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example ["SwRS-default-001"] cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: number | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example 12 cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | no requirement | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows SwRS-default-001 instead.\n'
PASS | retired | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-003 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | no scenario | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-004 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | exempt, with markers | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-005 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | no code marker | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-006 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
PASS | no test marker | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-007 cannot be shown: it has no test marker. The report shows SwRS-default-001 instead.\n'
```

### PASS unusable, first reason wins x chunks

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-chunks`

```text
PASS | several: retired+flat+exempt | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-008 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | several: flat+exempt | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-009 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | several: exempt+no markers | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-010 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | several: no code+no test | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-011 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
```

### FAIL A use case (StRS) named in report_example

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> report_example: StRS-default-001`

```text
FAIL | StRS | --html-site | exit 0 | card {'site': 'SwRS-default-001'} | stderr 'okfreq: report_example StRS-default-001 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
FAIL | StRS | --html-chunks | exit 0 | card {'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example StRS-default-001 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
FAIL | StRS | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example StRS-default-001 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
```

Specification, section 2: "A StRS falls under "no code marker", because okfreq reads code markers for SwRS only." The message says `it has no scenario`.

Same result on this project's own use cases, which declare `scenarios:` and have `#### Path` headings (copy of `git archive HEAD requirements src tests` in scratch, installed CLI):

```text
report_example: StRS-OKFSCHEMA-OKFREQ-001 (3 declared scenarios, 3 '#### Path S' headings)
okfreq: report_example StRS-OKFSCHEMA-OKFREQ-001 cannot be shown: it has no scenario. The report shows SwRS-OKFSCHEMA-CORE-001 instead.
report_example: StRS-OKFSCHEMA-CORE-001 (2 '#### Path S' headings)
okfreq: report_example StRS-OKFSCHEMA-CORE-001 cannot be shown: it has no scenario. The report shows SwRS-OKFSCHEMA-CORE-001 instead.
exit 0
```

Cause: `req.scenarios` comes from `### Scenario` headings only (`parse_scenarios`), which a use case does not have, and `_example_problem` tests it before the tier. `tests/test_okfreq_html_example.py` reaches `no code marker` for `STRS_1` only after `_set_body(..., BODY)` gives the use case a `### Scenario` heading. docs/source/reference/okfreq-configuration.md describes the built behaviour ("unless a reason above holds first"). The specification's sentence and its reason order disagree for a normal use case: either the code gives `no code marker` to a StRS before the scenario test, or the specification is amended. The fallback, the single warning and exit 0 are right.

### PASS unusable x single

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-single`

```text
PASS | not an ID: empty string | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: empty value | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: list | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example ["SwRS-default-001"] cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: number | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example 12 cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | no requirement | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows SwRS-default-001 instead.\n'
PASS | retired | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-003 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | no scenario | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-004 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | exempt, with markers | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-005 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | no code marker | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-006 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
PASS | no test marker | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-007 cannot be shown: it has no test marker. The report shows SwRS-default-001 instead.\n'
PASS | several: retired+flat+exempt | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-008 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | several: flat+exempt | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-009 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | several: exempt+no markers | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-010 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | several: no code+no test | --html-single | exit 0 | card {'single': 'no-card'} | stderr 'okfreq: report_example SwRS-default-011 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
```

### PASS unusable x the three together (one warning in total)

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> --html-single --html-site --html-chunks`

```text
PASS | not an ID: empty string, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: empty value, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: list, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example ["SwRS-default-001"] cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | not an ID: number, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example 12 cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.\n'
PASS | no requirement, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows SwRS-default-001 instead.\n'
PASS | retired, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-003 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | no scenario, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-004 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | exempt, with markers, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-005 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | no code marker, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-006 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
PASS | no test marker, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-007 cannot be shown: it has no test marker. The report shows SwRS-default-001 instead.\n'
PASS | several: retired+flat+exempt, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-008 cannot be shown: it is retired. The report shows SwRS-default-001 instead.\n'
PASS | several: flat+exempt, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-009 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.\n'
PASS | several: exempt+no markers, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-010 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.\n'
PASS | several: no code+no test, three together | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'SwRS-default-001', 'chunks': 'SwRS-default-001'} | stderr 'okfreq: report_example SwRS-default-011 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.\n'
```

### PASS unusable, no automatic choice x site (also chunks and the three together)

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> project q: one SwRS without a test marker`

```text
PASS | no automatic, not set | --html-site | exit 0 | card {'site': 'no-card'} | stderr ''
PASS | no automatic SwRS-default-001 | --html-site | exit 0 | card {'site': 'no-card'} | stderr 'okfreq: report_example SwRS-default-001 cannot be shown: it has no test marker. The report shows no example.\n'
PASS | no automatic SwRS-default-001 | --html-chunks | exit 0 | card {'chunks': 'no-card'} | stderr 'okfreq: report_example SwRS-default-001 cannot be shown: it has no test marker. The report shows no example.\n'
PASS | no automatic SwRS-default-001 | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'no-card', 'chunks': 'no-card'} | stderr 'okfreq: report_example SwRS-default-001 cannot be shown: it has no test marker. The report shows no example.\n'
PASS | no automatic SwRS-default-999 | --html-site | exit 0 | card {'site': 'no-card'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows no example.\n'
PASS | no automatic SwRS-default-999 | --html-chunks | exit 0 | card {'chunks': 'no-card'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows no example.\n'
PASS | no automatic SwRS-default-999 | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'no-card', 'chunks': 'no-card'} | stderr 'okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows no example.\n'
PASS | no automatic "" | --html-site | exit 0 | card {'site': 'no-card'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows no example.\n'
PASS | no automatic "" | --html-chunks | exit 0 | card {'chunks': 'no-card'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows no example.\n'
PASS | no automatic "" | --html-single --html-site --html-chunks | exit 0 | card {'single': 'no-card', 'site': 'no-card', 'chunks': 'no-card'} | stderr 'okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows no example.\n'
```

### PASS unusable x no HTML output

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> no option, --output-json, --output-summary-md, both`

```text
PASS | no HTML | not an ID: empty string | [] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty string | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty string | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty string | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty value | [] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty value | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty value | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: empty value | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: list | [] | exit 0 | stderr ''
PASS | no HTML | not an ID: list | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | not an ID: list | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: list | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: number | [] | exit 0 | stderr ''
PASS | no HTML | not an ID: number | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | not an ID: number | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | not an ID: number | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no requirement | [] | exit 0 | stderr ''
PASS | no HTML | no requirement | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | no requirement | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no requirement | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | retired | [] | exit 0 | stderr ''
PASS | no HTML | retired | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | retired | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | retired | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no scenario | [] | exit 0 | stderr ''
PASS | no HTML | no scenario | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | no scenario | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no scenario | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | exempt, with markers | [] | exit 0 | stderr ''
PASS | no HTML | exempt, with markers | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | exempt, with markers | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | exempt, with markers | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no code marker | [] | exit 0 | stderr ''
PASS | no HTML | no code marker | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | no code marker | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no code marker | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no test marker | [] | exit 0 | stderr ''
PASS | no HTML | no test marker | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | no test marker | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | no test marker | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | StRS | [] | exit 0 | stderr ''
PASS | no HTML | StRS | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | StRS | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | StRS | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: retired+flat+exempt | [] | exit 0 | stderr ''
PASS | no HTML | several: retired+flat+exempt | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | several: retired+flat+exempt | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: retired+flat+exempt | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: flat+exempt | [] | exit 0 | stderr ''
PASS | no HTML | several: flat+exempt | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | several: flat+exempt | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: flat+exempt | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: exempt+no markers | [] | exit 0 | stderr ''
PASS | no HTML | several: exempt+no markers | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | several: exempt+no markers | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: exempt+no markers | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: no code+no test | [] | exit 0 | stderr ''
PASS | no HTML | several: no code+no test | ['--output-json'] | exit 0 | stderr ''
PASS | no HTML | several: no code+no test | ['--output-summary-md'] | exit 0 | stderr ''
PASS | no HTML | several: no code+no test | ['--output-json', '--output-summary-md'] | exit 0 | stderr ''
```

### PASS lint and validate identical with and without an unusable entry

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> lint [--check|--diff|--prose|--check-links], validate: exit, stdout, stderr compared`

```text
without entry | lint | exit 0 | stdout 56 chars ['0 requirement OKF projections updated'] | stderr 0 chars
without entry | lint --check | exit 0 | stdout 66 chars ['0 requirement OKF projections would change'] | stderr 0 chars
without entry | lint --diff | exit 0 | stdout 66 chars ['0 requirement OKF projections would change'] | stderr 0 chars
without entry | lint --prose | exit 0 | stdout 302 chars ['0 requirement OKF projections updated'] | stderr 0 chars
without entry | lint --check-links | exit 0 | stdout 56 chars ['0 requirement OKF projections updated'] | stderr 0 chars
without entry | validate | exit 0 | stdout 38 chars ['12 requirements, 0 errors, 0 warnings'] | stderr 0 chars
PASS | not an ID: empty string | differing commands: []
PASS | not an ID: empty value | differing commands: []
PASS | not an ID: list | differing commands: []
PASS | not an ID: number | differing commands: []
PASS | no requirement | differing commands: []
PASS | retired | differing commands: []
PASS | no scenario | differing commands: []
PASS | exempt, with markers | differing commands: []
PASS | no code marker | differing commands: []
PASS | no test marker | differing commands: []
PASS | StRS | differing commands: []
PASS | several: retired+flat+exempt | differing commands: []
PASS | several: flat+exempt | differing commands: []
PASS | several: exempt+no markers | differing commands: []
PASS | several: no code+no test | differing commands: []
```

### PASS extra: okfreq init keeps the entry and writes none

SHA a4698a9. Command: `work/verifier/probe-r2/matrix.py (installed okfreq) -> init --force; init`

```text
init --force exit 0 entry kept: True
new project writes the entry: False
generate runs: 77
```

## Matrix: host and colours

Headless Chromium on the pages written by the installed okfreq and, for Read the Docs, by `uv run --no-sync sphinx-build -W --keep-going -b html -d <scratch>/dt docs/source <scratch>/docs` at the head (exit 0, `build succeeded.`; worktree clean after). Command for each cell: work/verifier/probe-r2/browse.py. Contrast is computed from the rendered colours, for the text, line numbers and five token settings on the paper and on the marker line.

### PASS own site, shipped defaults: section 4 values, 4.5:1, marker line visible

SHA a4698a9. Command: `browse.py own site`

```text
== own site, shipped defaults, system light | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 5.41
  image colours-site-defaults.png
  RESULT PASS
  script errors: []
== own site, shipped defaults, system dark | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 5.41
  RESULT PASS
  script errors: []
```

Image: work/verifier/evidence/colours-site-defaults.png. Look: numbered excerpts, muted hues, comments in italics, grey marker line with a dark bar. No user name, home folder or absolute path.

### PASS page embedding the chunks, shipped defaults: same look as the site

SHA a4698a9. Command: `browse.py embedding page with bare-element host rules, both load orders`

```text
== embedding page, shipped defaults, viewer.css first | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 5.41
  image colours-embed-defaults.png
  RESULT PASS
  host bare-element rules on the excerpt: code background rgba(0, 0, 0, 0), pre border solid; script errors: []
== embedding page, shipped defaults, host style first | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 5.41
  RESULT PASS
  host bare-element rules on the excerpt: code background rgba(0, 0, 0, 0), pre border solid; script errors: []
```

Image: work/verifier/evidence/colours-embed-defaults.png. Look: same as the site. No user name, home folder or absolute path.

### PASS page embedding with its own --okfreq-code-* values and no class rule

SHA a4698a9. Command: `browse.py embedding page, .okfreq-report{--okfreq-code-*}, both load orders`

```text
== embedding page, own --okfreq-code-* values, viewer.css first | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #fff1c2, text #000000, bar 3px solid #333333; settings {'comment': '#6b3f00', 'keyword': '#00566b', 'string': '#7a1f66', 'number': '#9b1c1c', 'name': '#1e5a2e', 'line': '#4a3a7a', 'mark': '#fff1c2'}
    bar contrast 11.20; marker background against paper 1.081; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #fff1c2, text #000000, bar 3px solid #333333; settings {'comment': '#6b3f00', 'keyword': '#00566b', 'string': '#7a1f66', 'number': '#9b1c1c', 'name': '#1e5a2e', 'line': '#4a3a7a', 'mark': '#fff1c2'}
    bar contrast 11.20; marker background against paper 1.081; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 7.22
  image colours-embed-own.png
  RESULT PASS
  script errors: []
== embedding page, own --okfreq-code-* values, host style first | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #fff1c2, text #000000, bar 3px solid #333333; settings {'comment': '#6b3f00', 'keyword': '#00566b', 'string': '#7a1f66', 'number': '#9b1c1c', 'name': '#1e5a2e', 'line': '#4a3a7a', 'mark': '#fff1c2'}
    bar contrast 11.20; marker background against paper 1.081; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #fff1c2, text #000000, bar 3px solid #333333; settings {'comment': '#6b3f00', 'keyword': '#00566b', 'string': '#7a1f66', 'number': '#9b1c1c', 'name': '#1e5a2e', 'line': '#4a3a7a', 'mark': '#fff1c2'}
    bar contrast 11.20; marker background against paper 1.081; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 7.22
  RESULT PASS
  script errors: []
own-values host style names a req- class: False
```

Image: work/verifier/evidence/colours-embed-own.png. Look: the host's colours, cream marker line, dark bar. No user name, home folder or absolute path.

### PASS Read the Docs light: readable, 4.5:1

SHA a4698a9. Command: `browse.py docs build, Furo auto/light, light and dark system`

```text
== Read the Docs light (auto, light system) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.41
  image colours-docs-light.png
  RESULT PASS
  body data-theme auto; surface is light; script errors: []
== Read the Docs light (button on light) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.41
  RESULT PASS
  body data-theme light; surface is light; script errors: []
== Read the Docs light (button on light, dark system) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #f8f9fb, marker line #ececec, text #000000, bar 3px solid #2757dd; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#5a5c63', 'mark': '#ececec'}
    bar contrast 5.09; marker background against paper 1.121; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.41
  RESULT PASS
  body data-theme light; surface is light; script errors: []
```

Image: work/verifier/evidence/colours-docs-light.png. Look: readable, blue bar and grey marker line. No user name, home folder or absolute path.

### PASS Read the Docs dark: readable, 4.5:1

SHA a4698a9. Command: `browse.py docs build, Furo auto with dark system and button on dark`

```text
== Read the Docs dark (auto, dark system) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.05
  image colours-docs-dark.png
  RESULT PASS
  body data-theme auto; surface is dark; script errors: []
== Read the Docs dark (button on dark, light system) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.05
  image colours-docs-dark-button.png
  RESULT PASS
  body data-theme dark; surface is dark; script errors: []
== Read the Docs dark (button on dark, dark system) | example: SwRS-OKFSCHEMA-CORE-001 - derives from StRS-OKFSCHEMA-CORE-001
  excerpt 1: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['408', '409', '410', '411', '412', '413', '414', '415']
  excerpt 2: paper #1a1c1e, marker line #2c3035, text #cfd0d0, bar 3px solid #5ca5ff; settings {'comment': '#9ea7b3', 'keyword': '#f28cb8', 'string': '#83cc8e', 'number': '#cfd0d0', 'name': '#8ab4f8', 'line': '#9ca0a5', 'mark': '#2c3035'}
    bar contrast 5.24; marker background against paper 1.287; print-color-adjust exact; numbers ['53', '54', '55', '56', '57', '58', '59', '60']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'string']; lowest text contrast 5.05
  RESULT PASS
  body data-theme dark; surface is dark; script errors: []
```

Image: work/verifier/evidence/colours-docs-dark.png, work/verifier/evidence/colours-docs-dark-button.png. Look: dark surface, light hues readable, marker line and blue bar visible. No user name, home folder or absolute path.

The Read the Docs example has no number token; its number setting was measured with a probe span under the real stylesheet (in the `settings` line).

### PASS print media keeps the marker line

SHA a4698a9. Command: `browse.py emulate_media(print)`

```text
== own site, print media | example: SwRS-default-001 - derives from StRS-default-001
  excerpt 1: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['2', '3', '4', '5', '6', '7', '8', '9']
  excerpt 2: paper #fafafa, marker line #ececec, text #000000, bar 3px solid #333333; settings {'comment': '#57606a', 'keyword': '#a0245a', 'string': '#14661f', 'number': '#000000', 'name': '#1a4fa0', 'line': '#595959', 'mark': '#ececec'}
    bar contrast 10.69; marker background against paper 1.132; print-color-adjust exact; numbers ['1', '2', '3']
  token groups in the excerpts: ['comment', 'keyword', 'name', 'number', 'string']; lowest text contrast 5.41
  image colours-site-print.png
  RESULT PASS
```

Image: work/verifier/evidence/colours-site-print.png. Look: marker line and bar kept. No user name, home folder or absolute path.

## Other check 1: excerpts

### PASS numbers equal the file's lines, one marked line, the marker's; blank leading lines, marker on first line, inside a long string, unknown file type, HTML escaped (also CRLF with BOM, form feed)

SHA a4698a9. Command: `work/verifier/probe-r2/excerpts.py (installed okfreq)`

```text
== colours: SwRS-default-001 src/manifest.py; excerpts 2; headings [('src/manifest.py', '3'), ('tests/test_1.py', '1')]
  src/manifest.py: marker 3 of 12 lines; shown [2, 3, 4, 5, 6, 7, 8, 9]; marked [3]; classes ['req-comment', 'req-keyword', 'req-name', 'req-number', 'req-string']; failed checks []
  tests/test_1.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== blank leading lines: SwRS-default-002 src/blank.py; excerpts 2; headings [('src/blank.py', '6'), ('tests/test_2.py', '1')]
  src/blank.py: marker 6 of 8 lines; shown [5, 6, 7, 8]; marked [6]; classes ['req-comment', 'req-number']; failed checks []
  tests/test_2.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== marker on the first line: SwRS-default-003 src/first.py; excerpts 2; headings [('src/first.py', '1'), ('tests/test_3.py', '1')]
  src/first.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-number']; failed checks []
  tests/test_3.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== excerpt inside a long string: SwRS-default-004 src/longstr.py; excerpts 2; headings [('src/longstr.py', '5'), ('tests/test_4.py', '1')]
  src/longstr.py: marker 5 of 8 lines; shown [4, 5, 6, 7, 8]; marked [5]; classes ['req-number', 'req-string']; failed checks []
  tests/test_4.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== unknown file type: SwRS-default-005 src/notes.zzz; excerpts 2; headings [('src/notes.zzz', '2'), ('tests/test_5.py', '1')]
  src/notes.zzz: marker 2 of 4 lines; shown [1, 2, 3, 4]; marked [2]; classes []; failed checks []
  tests/test_5.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== source holding HTML: SwRS-default-006 src/markup.py; excerpts 2; headings [('src/markup.py', '1'), ('tests/test_6.py', '1')]
  src/markup.py: marker 1 of 4 lines; shown [1, 2, 3, 4]; marked [1]; classes ['req-comment', 'req-number', 'req-string']; failed checks []
  tests/test_6.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== CRLF file with a BOM: SwRS-default-007 src/crlf.py; excerpts 2; headings [('src/crlf.py', '3'), ('tests/test_7.py', '1')]
  src/crlf.py: marker 3 of 4 lines; shown [2, 3, 4]; marked [3]; classes ['req-comment', 'req-number', 'req-string']; failed checks []
  tests/test_7.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
== form feed in the file: SwRS-default-008 src/feed.py; excerpts 2; headings [('src/feed.py', '4'), ('tests/test_8.py', '1')]
  src/feed.py: marker 4 of 5 lines; shown [3, 4, 5]; marked [4]; classes ['req-comment', 'req-number']; failed checks []
  tests/test_8.py: marker 1 of 3 lines; shown [1, 2, 3]; marked [1]; classes ['req-comment', 'req-keyword', 'req-name', 'req-string']; failed checks []
  chunks excerpts identical to the site: True
  RESULT PASS
FAILS: []
```

### PASS long string coloured as string, unknown type plain, HTML escaped

SHA a4698a9. Command: `excerpts.py, rendered rows`

```text
    | <span class="req-line" data-line="4"><span class="req-string">line three def not code 12</span>
    | <span class="req-line req-mark" data-line="5"><span class="req-string"># @implements_req SwRS-default-004</span>
    | <span class="req-line" data-line="6"><span class="req-string">still inside the string</span>
    | <span class="req-line" data-line="1">alpha def 1
    | <span class="req-line req-mark" data-line="2"># @implements_req SwRS-default-005
    | <span class="req-line" data-line="3">beta &lt;b&gt; &#x27;x&#x27; 2
    | <span class="req-line" data-line="2"><span class="req-comment"># &lt;/code&gt;&lt;/pre&gt;&lt;script&gt;alert(1)&lt;/script&gt;</span>
    | <span class="req-line" data-line="3">S = <span class="req-string">&quot;</span><span class="req-string">&lt;img src=x onerror=alert(2)&gt; &amp;amp; &amp;lt;</span>
    | <span class="req-line" data-line="4">T = <span class="req-number">1</span> &lt; <span class="req-number">2</span> &gt; <span class="req-number">0</span> &amp; <span
```

### PASS copy does not take the line numbers; region focusable, scrollable, labelled

SHA a4698a9. Command: `browse.py Control+C on the excerpt, Control+V in a textarea; 360px keyboard scroll`

```text
== copy, own site: pasted text equals lines 2-9 of the file: True
'\n# @implements_req SwRS-default-001\n@cached\ndef export_manifest(parcels, limit=250):\n    # keep the order of the parcels\n    class Row:\n        kind = "parcel"\n    return [Row for p in parcels if p and not p.lost][: limit + 3]'
  360px: focused True, wider than box True, label 'Marker in src/manifest.py', scrolled 80
== copy, embedding page: pasted text equals lines 2-9 of the file: True
'\n# @implements_req SwRS-default-001\n@cached\ndef export_manifest(parcels, limit=250):\n    # keep the order of the parcels\n    class Row:\n        kind = "parcel"\n    return [Row for p in parcels if p and not p.lost][: limit + 3]'
  360px: focused True, wider than box True, label 'Marker in src/manifest.py', scrolled 80
```

Tests for the cases of check 1 exist in tests/test_okfreq_html_example.py (names read, not run).

## Other check 3: wheel in a clean environment

### PASS wheel from the head, no development group, brings Pygments and colours

SHA a4698a9. Command: `uv pip list --python <venv>; METADATA; class count of the generated index.html`

```text
attrs 26.1.0, click 8.5.1, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, okf-schema 0.20.0, pygments 2.21.1, pyjson5 2.1.0, referencing 0.37.0, rpds-py 2026.9.1, ruamel-yaml 0.19.1  (the whole list)
Requires-Dist: pygments>=2.20.0
site/index.html: req-code 2, req-line 11 (2 of them req-mark), req-comment 4, req-keyword 10, req-name 4, req-number 2, req-string 6
```
