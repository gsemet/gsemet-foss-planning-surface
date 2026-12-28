#!/usr/bin/env bash
# C15 and C14 probes: the workflow tests of the head, run on throwaway copies with one fault each.
# Usage: bash probe_c15.sh <worktree> <head sha> <new empty scratch folder>
set -uo pipefail
repo=$1 head=$2 out=$3
[ -e "$out" ] && { echo "scratch folder already exists" >&2; exit 2; }
mkdir -p "$out"
copy() { mkdir -p "$out/$1" && git -C "$repo" archive "$head" | tar -x -C "$out/$1"; }
run() {
    label=$1 dir=$2 filter=$3
    echo "== $label"
    ( cd "$repo" && uv run --no-sync python -m pytest "$out/$dir/test/build/test_workflows.py" \
        -c "$out/$dir/pyproject.toml" --rootdir "$out/$dir" -p no:cacheprovider -q -k "$filter" 2>&1 ) \
        | grep -E "passed|failed|^E " | tail -n 4
}
edit() { uv run --no-sync --project "$repo" python -I -c "$1" "$out/$2"; }

breakout='table_breakout'
copy none && run "C15 control: no fault" none "$breakout"
copy last && edit 'import sys,pathlib,json
p=pathlib.Path(sys.argv[1],"package.json"); d=json.loads(p.read_text(encoding="utf-8"))
d["scripts"]["test:breakout"]+=" out/test/walks/diagrams.test.js"; p.write_text(json.dumps(d),encoding="utf-8")' last \
    && run "C15: walk file last in test:breakout" last "$breakout"
copy first && edit 'import sys,pathlib,json
p=pathlib.Path(sys.argv[1],"package.json"); d=json.loads(p.read_text(encoding="utf-8"))
s=d["scripts"]["test:breakout"]; d["scripts"]["test:breakout"]=s.replace("node-test.mjs breakout ","node-test.mjs breakout out/test/walks/diagrams.test.js ")
assert d["scripts"]["test:breakout"]!=s; p.write_text(json.dumps(d),encoding="utf-8")' first \
    && run "C15: walk file first in test:breakout" first "$breakout"
copy nowalks && edit 'import sys,pathlib
p=pathlib.Path(sys.argv[1],"justfile"); s=p.read_text(encoding="utf-8")
old="{{ npm }} run test:walks || failed=1"; assert old in s; p.write_text(s.replace(old,"true"),encoding="utf-8",newline="\n")' nowalks \
    && run "C15: test:walks leaves ci-visual" nowalks "$breakout"

setup='only_the_diagrams_shard or acceptance_job_runs_one_window'
copy setup && run "C14 control: no fault" setup "$setup"
copy removed && edit 'import sys,pathlib
p=pathlib.Path(sys.argv[1],".github/workflows/ci.yml"); s=p.read_text(encoding="utf-8")
old="      - run: just dev-ci plantuml\n        if: matrix.group == \x27diagrams\x27\n"; assert old in s
p.write_text(s.replace(old,""),encoding="utf-8",newline="\n")' removed \
    && run "C14: set-up removed from diagrams" removed "$setup"
copy every && edit 'import sys,pathlib
p=pathlib.Path(sys.argv[1],".github/workflows/ci.yml"); s=p.read_text(encoding="utf-8")
old="      - run: just dev-ci\n        if: matrix.group != \x27diagrams\x27\n      - run: just dev-ci plantuml\n        if: matrix.group == \x27diagrams\x27\n"; assert old in s
p.write_text(s.replace(old,"      - run: just dev-ci plantuml\n"),encoding="utf-8",newline="\n")' every \
    && run "C14: set-up given to every group" every "$setup"
