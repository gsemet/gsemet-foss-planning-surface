# run-unit.sh <log name> [justfile]: `just unit` in the worktree with the npm stand-in. The log, with
# the home folder written <home>, goes to evidence/<log name>.txt; the key lines are printed.
here="C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/738-just-check-runs-the-unit-tests-against-b/work/verifier"
tree="C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-738"
log="$here/evidence/$1.txt"
mkdir -p "$here/evidence"
export STUDIO_NPM="bash $here/npm-standin.sh"
{
    echo "head $(git -C "$tree" rev-parse HEAD)"
    echo "status before: $(git -C "$tree" status --porcelain | tr '\n' ' ')"
    echo "out/embed/host before: $([ -d "$tree/out/embed/host" ] && echo present || echo absent)"
    if [ -n "${2:-}" ]; then
        just --justfile "$2" --working-directory "$tree" unit 2>&1
    else
        just --justfile "$tree/justfile" --working-directory "$tree" unit 2>&1
    fi
    echo "just exit $?"
    echo "out/embed/host after: $([ -d "$tree/out/embed/host" ] && echo present || echo absent)"
} | sed -E 's#([A-Za-z]:|/[a-z])?[\\/]+Users[\\/]+[^\\/ ]+#<home>#g' >"$log"
grep -aE '^head |^status|^out/embed/host|^if |^standin|^just exit|^error:|Web host built|✔|✖|﹣|^ℹ (tests|pass|fail|skipped)|not built|ERROR' "$log" | head -40
