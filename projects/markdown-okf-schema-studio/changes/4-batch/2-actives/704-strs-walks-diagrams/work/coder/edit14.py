import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edit9lib.py"))
sub = ns["sub"]
p = ".github/workflows/ci.yml"
sub(p, """      # Only the jobs "visual", "visual-2", "visual-3", "visual-4", "equality", "viewer-graph", "embed" and "gallery" install Ubuntu packages (just dev-ci visual);
      # "visual" keeps their archives in a cache (the others only restore it) so a slow mirror cannot
      # stall them.""", """      # Only the jobs "visual", "visual-2", "visual-3", "visual-4", "equality", "viewer-graph", "embed" and "gallery" (just dev-ci visual)
      # and the diagrams shard of "acceptance" (just dev-ci plantuml) install Ubuntu packages;
      # "visual" keeps their archives in a cache (the others only restore it) so a slow mirror cannot
      # stall them.""")
sub(p, """    # About twice the slowest shard's measured healthy duration (run 51963048467, trust-security:
    # job 95 s, test step 62 s); never above 30 for the job and 20 for the test step.
    timeout-minutes: 5
""", """    # The most the rule allows, for the first heavy run with the diagrams shard; then about twice
    # the slowest shard's measured healthy duration; never above 30 for the job and 20 for the test
    # step.
    timeout-minutes: 30
""")
sub(p, """        group: [rendering-core, trust-security]
""", """        group: [rendering-core, diagrams, trust-security]
""")
sub(p, """      - run: just dev-ci
      # Below the job's 5 minutes, with the screen of the integration job (CR 326).
      - run: xvfb-run --auto-servernum -s "-screen 0 2600x1440x24" just ci-acceptance "${{ matrix.group }}"
        timeout-minutes: 3
""", """      # The diagrams shard also installs plantuml and graphviz, whose JAR its walks run: from the
      # archives "visual" keeps, which this job only restores.
      - name: Name the runner image for the package cache
        if: matrix.group == 'diagrams'
        run: echo "RUNNER_IMAGE_OS=${ImageOS:-unknown}" >> "$GITHUB_ENV"
      - name: Restore Ubuntu package archives
        if: matrix.group == 'diagrams'
        uses: actions/cache/restore@0057852bfaa89a56745cba8c7296529d2fc39830 # v4
        with:
          path: .cache/apt-archives
          key: apt-archives-visual-${{ runner.os }}-${{ env.RUNNER_IMAGE_OS }}-${{ runner.arch }}
          restore-keys: apt-archives-visual-${{ runner.os }}-${{ env.RUNNER_IMAGE_OS }}-${{ runner.arch }}-
      - run: just dev-ci
        if: matrix.group != 'diagrams'
      - run: just dev-ci plantuml
        if: matrix.group == 'diagrams'
      # Below the job's limit, with the screen of the integration job (CR 326).
      - run: xvfb-run --auto-servernum -s "-screen 0 2600x1440x24" just ci-acceptance "${{ matrix.group }}"
        timeout-minutes: 20
""")
p = "test/build/test_workflows.py"
sub(p, """# @tests_req SwRS-MDOKFSTUDIO-DELIV-035#S1
def test_the_acceptance_job_runs_one_window_job_per_group_within_its_own_budget() -> None:
""", """DIAGRAMS_ONLY = "matrix.group == 'diagrams'"
OTHER_GROUPS = "matrix.group != 'diagrams'"


def _set_up_without_plantuml(job: dict) -> list[dict]:
    \"\"\"The steps before the window, without what only the diagrams shard adds (PlantUML).\"\"\"
    steps = [step for step in _steps_before_the_window(job) if step.get("if") != DIAGRAMS_ONLY]
    return [{key: value for key, value in step.items() if (key, value) != ("if", OTHER_GROUPS)} for step in steps]


# @tests_req SwRS-MDOKFSTUDIO-DELIV-035#S1
def test_only_the_diagrams_shard_installs_plantuml_from_the_archives_visual_keeps() -> None:
    jobs = _ci_jobs()
    job = jobs["acceptance"]
    conditional = [step for step in job["steps"] if str(step.get("if", "")).startswith("matrix.")]
    assert [(step["if"], step.get("run", step.get("uses", "").split("@")[0])) for step in conditional] == [
        (DIAGRAMS_ONLY, 'echo "RUNNER_IMAGE_OS=${ImageOS:-unknown}" >> "$GITHUB_ENV"'),
        (DIAGRAMS_ONLY, "actions/cache/restore"),
        (OTHER_GROUPS, "just dev-ci"),
        (DIAGRAMS_ONLY, "just dev-ci plantuml"),
    ]
    assert conditional[1]["with"] == next(s for s in jobs["visual"]["steps"] if s.get("id") == "apt-archives")["with"]
    assert not any("actions/cache/save" in str(step.get("uses", "")) for step in job["steps"])
    assert "diagrams" in job["strategy"]["matrix"]["group"]


# @tests_req SwRS-MDOKFSTUDIO-DELIV-035#S1
def test_the_acceptance_job_runs_one_window_job_per_group_within_its_own_budget() -> None:
""")
sub(p, """    # The same checkout and set-up as the integration job.
    assert _steps_before_the_window(job) == _steps_before_the_window(integration)
""", """    # The same checkout and set-up as the integration job, apart from PlantUML in the diagrams shard.
    assert _set_up_without_plantuml(job) == _steps_before_the_window(integration)
""")
p = "test/build/test_perf_workflows.py"
sub(p, """    assert _steps_before_the_window(job) == _steps_before_the_window(_ci_jobs()["acceptance"])
""", """    # Apart from PlantUML, which only the diagrams shard of "acceptance" installs.
    assert _steps_before_the_window(job) == _set_up_without_plantuml(_ci_jobs()["acceptance"])
""")
sub(p, """    _run_if,
""", """    _run_if,
    _set_up_without_plantuml,
""")
