# Interview answers

Short name: `cyber-medium-1`

Decisions taken from the owner's grill of `cyber-analysis` (cyber-fix-Q1 to Q4, in that folder) and the owner's words of 2026-12-09: create these CRs in P1, treat a finding automatically when its fix has strictly no impact on behaviour, on the user's cases or on performance; when the owner must choose (a limit, a behaviour, a compromise), grill that choice (a question for the Chief of Staff in the spec, put to the owner by AskUserQuestion), and do not block the other findings.
1. cyber-medium-1-Q1: **Destination.** The running batch batch-13, at once, on the owner's word (2026-12-09: "tu les mets directement dans le batch en cours").
2. cyber-medium-1-Q2: **PlantUML include limits (`9b9265a4`, spec Q1).** A: refuse a diagram that passes the limits (depth 8, 64 files, an included file over 5 MiB or unreadable), keeping the limits 8 and 64. This joins this CR.
3. cyber-medium-1-Q3: **PlantUML JAR outside any workspace folder (`376e1f02`, spec Q2).** A: apply the restricted rules of the built-in engine and refuse a relative `jarPath` or `executablePath`. This joins this CR.
4. cyber-medium-1-Q4: **Schema `$ref` boundary (`09d0a977`, spec Q3).** A: the schema folder only, by real path; add `realpath` to the `SchemaFiles` port and remove the known issue from FMSCHEMA-023. This joins this CR.
5. cyber-medium-1-Q5: **Bare `java`/`plantuml` looked up in the document's folder on Windows.** Decided by the Chief of Staff (no effect for any user with the program on the PATH): resolve on the PATH only under restricted reads. Joins this CR.
Destination: running batch batch-13.
Spec critic: yes (security fixes of shared code).
