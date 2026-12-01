# Answers

Short name: `puml-fail-signal`

1. puml-fail-signal-Q1: **Approach.** A. First look for a reliable failure signal in the SVG the bundled engine (@plantuml/core) returns (a marker or structure only its error picture has); onError reports only crashes, a syntax error comes back through onSuccess as a picture. If the investigation finds none, freeze the current recognition and state the rest as a known gap in SwRS DIAG-032.
2. puml-fail-signal-Q2: **Grilled enough.** A. Specify for the running batch batch-11 (the user: "fait 1 et 2 tout de suite").

Destination: running batch batch-11.
Spec critic: yes, a design choice on a subject that cost CR-521 four rounds.
3. puml-fail-signal-Q3: **Partial signal.** A. Mixed: use the SVG marker for the error-picture kinds where it holds, keep the current text recognition frozen for the other kinds; the rest is a known gap.
