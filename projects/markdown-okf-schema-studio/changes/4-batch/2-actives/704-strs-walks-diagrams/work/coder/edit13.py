import runpy, os
ns = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edit9lib.py"))
sub = ns["sub"]
p = "justfile"
sub(p, """# `just dev-ci visual` also installs what only the visual stage uses: Chromium with its system
# libraries and fonts, plantuml and graphviz. `just dev-ci security` installs only what the security
# stage uses: its two environments, the pinned gitleaks and the npm dependencies that package the VSIX.
""", """# `just dev-ci visual` also installs what only the visual stage uses: Chromium with its system
# libraries and fonts, plantuml and graphviz. `just dev-ci plantuml` also installs plantuml and
# graphviz, with no Chromium (the diagrams shard of the job "acceptance", Linux only).
# `just dev-ci security` installs only what the security stage uses: its two environments, the pinned
# gitleaks and the npm dependencies that package the VSIX.
""")
sub(p, """        "" | visual) ;;
""", """        "" | visual | plantuml) ;;
""")
sub(p, """(expected nothing, 'visual' or 'security')""", """(expected nothing, 'visual', 'plantuml' or 'security')""")
sub(p, """    [[ "{{ STAGE }}" == "visual" ]] || exit 0
    if [[ "$(uname -s)" != "Linux" ]]; then
        uv run --no-sync --group docs playwright install --with-deps chromium
""", """    [[ "{{ STAGE }}" == "visual" || "{{ STAGE }}" == "plantuml" ]] || exit 0
    # Both stages install the same Ubuntu packages; only "visual" has a browser.
    with_chromium() { [[ "{{ STAGE }}" == "visual" ]]; }
    chromium_starts() {
        with_chromium || return 0
        uv run --no-sync --group docs playwright install chromium \\
            && uv run --no-sync --group docs python -c 'from playwright.sync_api import sync_playwright as s; p = s().start(); p.chromium.launch().close(); p.stop()'
    }
    if [[ "$(uname -s)" != "Linux" ]]; then
        with_chromium || { echo "dev-ci: the plantuml stage installs Ubuntu packages, on Linux only" >&2; exit 1; }
        uv run --no-sync --group docs playwright install --with-deps chromium
""")
sub(p, """    # Chromium without --with-deps (that would run apt-get update), and prove it starts. An
""", """    # Chromium ("visual") without --with-deps (that would run apt-get update), and prove it starts. An
""")
sub(p, """            && command -v plantuml >/dev/null && command -v dot >/dev/null \\
            && uv run --no-sync --group docs playwright install chromium \\
            && uv run --no-sync --group docs python -c 'from playwright.sync_api import sync_playwright as s; p = s().start(); p.chromium.launch().close(); p.stop()'; then
""", """            && command -v plantuml >/dev/null && command -v dot >/dev/null \\
            && chromium_starts; then
""")
sub(p, """        # Playwright runs its own apt-get install, which uses the same archive folder.
        uv run --no-sync --group docs playwright install --with-deps chromium
    fi
""", """        # Playwright runs its own apt-get install, which uses the same archive folder.
        if with_chromium; then uv run --no-sync --group docs playwright install --with-deps chromium; fi
    fi
    # The version and the JAR the walks of "PlantUML with the JAR" run, for the job's log.
    if ! with_chromium; then
        dpkg-query -W -f='dev-ci: Ubuntu package plantuml ${Version}\\n' plantuml
        dpkg -L plantuml | grep '\\.jar$'
    fi
""")
