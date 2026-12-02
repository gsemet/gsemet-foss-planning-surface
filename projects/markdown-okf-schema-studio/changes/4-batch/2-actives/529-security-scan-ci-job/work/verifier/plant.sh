#!/usr/bin/env bash
# Verifier helper, run from the scratch clone: plant.sh <name> ; builds one throwaway commit on top of
# the head under test, runs `just ci-security`, logs to the evidence folder, resets the clone.
set -u
NAME="$1"
BASE=91dfe7dd2bd4f2606e4a7bf03610a267b8731c34
EV="C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/529-security-scan-ci-job/work/verifier/evidence/r91"
git reset -q --hard "$BASE" && git clean -fdq -e out -e .venv
case "$NAME" in
  a-eval-scripts) printf 'eval("1 + 1");\n' > scripts/planted-eval.js ;;
  b-eval-test) printf 'eval("1 + 1");\n' > test/planted-eval.test.js ;;
  c-token)
    tok="ghp_$(LC_ALL=C tr -dc 'A-Za-z0-9' </dev/urandom | head -c 36)"
    printf 'const token = "%s";\n' "$tok" > scripts/planted-token.js ;;
  f-remove-allowance)
    python - <<'PY'
import json
p = ".plugin-scanner-allowed.json"
d = json.load(open(p))
d["allowed"] = [e for e in d["allowed"] if e["file"] != "esbuild.mjs"]
json.dump(d, open(p, "w"), indent=2)
PY
    ;;
  g-stale-allowance)
    python - <<'PY'
import json
p = ".plugin-scanner-allowed.json"
d = json.load(open(p))
d["allowed"].append({"file": "scripts/version.py", "rule": "DANGEROUS_DYNAMIC_EXECUTION", "reason": "planted stale allowance"})
json.dump(d, open(p, "w"), indent=2)
PY
    ;;
  *) echo "unknown $NAME"; exit 3 ;;
esac
git add -A
git -c user.name=v -c user.email=v@example.invalid -c commit.gpgsign=false commit -q -m "scratch: plant $NAME"
{
  echo "scratch commit $(git rev-parse HEAD) on top of $BASE; changed: $(git diff --name-only HEAD~1 HEAD | tr '\n' ' ')"
  echo "=== just ci-security ($NAME)"
  just ci-security
  echo "exit=$?"
} > "$EV/item2-$NAME.raw" 2>&1
sed -e 's/gaeta/<user>/g' -e 's/ghp_[A-Za-z0-9]\{36\}/ghp_<redacted>/g' "$EV/item2-$NAME.raw" > "$EV/item2-$NAME.log"
rm "$EV/item2-$NAME.raw"
grep -n "BLOCKING\|^semgrep 1\|^detect-secrets 1\|^plugin-scanner 3\|stale allowance\|^security-scan\|^ci-security\|^exit=\|^scratch commit" "$EV/item2-$NAME.log" | cut -c1-260
git reset -q --hard "$BASE"
