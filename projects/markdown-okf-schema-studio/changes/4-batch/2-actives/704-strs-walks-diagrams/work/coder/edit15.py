import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edit9lib.py"))
sub = ns["sub"]

p = "requirements/guidelines/project.guidelines.md"
sub(p, """    save command. The walk in a Restricted Mode window proves the binding itself.
""", """    save command. The walk in a Restricted Mode window proves the binding itself.
- An act the writer makes outside the page, and a state set before the walk, are simulated inputs:
  the rule of the walks allows them. On the walk bench they are a changed file, a changed user
  setting and an engine that is not there (the bench does not serve one named file of `out/bundle/`,
  which stays on the disk). In real VS Code they are made for real: the file changes on the disk,
  the setting in the user settings, and the engine's file is deleted from the installed copy of the
  built VSIX, a throwaway one. Every step after them goes through the product.
""")
sub(p, """  file; at present those are `rendering-core` and `trust-security`. The StRS coverage mode of
""", """  file; at present those are `rendering-core`, `diagrams` and `trust-security`. The StRS coverage mode of
""")

p = "docs/how-we-test.md"
sub(p, """VS Code. The walk of the delivery scope shows every complete example of the writing skill instead.
""", """VS Code. The walk of the delivery scope shows every complete example of the writing skill instead.
The walk of PlantUML with the JAR, in the diagrams scope, runs a real `plantuml.jar` with a real
Java: the one `STUDIO_PLANTUML_JAR` names, else the one of Ubuntu's `plantuml` package. No walk
downloads one; where there is none, that walk is skipped and says why.
""")
sub(p, """window: every complete example of the installed writing skill is shown with no failure and no problem.

Groups with acceptance files: `rendering-core`, `trust-security`.
""", """window: every complete example of the installed writing skill is shown with no failure and no problem.
`diagrams` accepts the paths of StRS-MDOKFSTUDIO-DIAG-001 to 008 in a trusted window, PlantUML with
the real JAR included, with two exceptions: path `S3` of DIAG-006 and of DIAG-008 (an engine that is
not there) in the installed VSIX window, where the walk deletes the engine's file from the installed
copy; and path `S1` of DIAG-005, walked by the live chart scenario of the integration run.

Groups with acceptance files: `rendering-core`, `diagrams`, `trust-security`.
""")
sub(p, """- CI job: `acceptance`, one shard per group that has an acceptance file, on every push to `main` and
  every heavy dispatch.
""", """- CI job: `acceptance`, one shard per group that has an acceptance file, on every push to `main` and
  every heavy dispatch. The `diagrams` shard also installs `plantuml` and `graphviz`
  (`just dev-ci plantuml`).
""")

p = "CONTRIBUTING.md"
sub(p, """stage over: it first removes the earlier acceptance manifests, those of the other groups too.
""", """stage over: it first removes the earlier acceptance manifests, those of the other groups too.
The walks of PlantUML with the JAR (`test/walks/diagrams.test.ts` and
`test/integration/acceptance/diagrams.acceptance.ts`) run the `plantuml.jar` that
`STUDIO_PLANTUML_JAR` names, else the one of Ubuntu's `plantuml` package
(`/usr/share/plantuml/plantuml.jar`), with the Java of `JAVA_HOME`, else `java` of the PATH. They
download nothing, and are skipped, saying why, where there is no JAR. In CI the `diagrams` shard of
`acceptance` installs the package with `just dev-ci plantuml`; the visual jobs have it already.
""")
sub(p, """at 20 minutes, the test step of each acceptance shard at 3 (the""", """at 20 minutes, the test step of each acceptance shard at 20 (the""")

p = "AGENTS.md"
sub(p, """- `just update` upgrades dependencies; `just dev-ci` (`just dev-ci visual`) sets up a CI machine
  from the lock files; `just dev-ci security` sets up only what the security scan uses: the locked
""", """- `just update` upgrades dependencies; `just dev-ci` (`just dev-ci visual`, or `just dev-ci plantuml`
  for PlantUML without Chromium) sets up a CI machine
  from the lock files; `just dev-ci security` sets up only what the security scan uses: the locked
""")

p = ".agents/guidelines/ci.guidelines.md"
sub(p, """   only what its target uses (`just dev-ci visual` adds Chromium, plantuml and graphviz). System
""", """   only what its target uses (`just dev-ci visual` adds Chromium, plantuml and graphviz;
   `just dev-ci plantuml` adds plantuml and graphviz alone, for the `diagrams` shard of
   `acceptance`). System
""")
sub(p, """5 for each `acceptance` shard, 8 for `static`""", """30 for each `acceptance` shard, 8 for `static`""")
sub(p, """`perf` job has 13 and its step 11, from the slowest healthy job and step of the three calibration runs (6m05s and 5m20s); the `acceptance` job and step timeouts come from the slowest shard's measured healthy
    duration and are never above 30 and 20).""", """`perf` job has 13 and its step 11, from the slowest healthy job and step of the three calibration runs (6m05s and 5m20s); the `acceptance` job and step timeouts come from the slowest shard's measured healthy
    duration and are never above 30 and 20, and stand at that maximum until a heavy run has measured the `diagrams` shard).""")
sub(p, """`timeout-minutes` below the job's (20 for each `integration` part, 3 for each `acceptance` shard,""", """`timeout-minutes` below the job's (20 for each `integration` part, 20 for each `acceptance` shard,""")
