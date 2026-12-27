import sys
from okf_schema.okfreq.core import _scenario_headings
body = "## T\n\n### Scenario S1 (nominal): X\n\n### Scenario (empty file): Rows\n\n### Scenario S2: Plain\n"
for row in _scenario_headings(body):
    print(row)
