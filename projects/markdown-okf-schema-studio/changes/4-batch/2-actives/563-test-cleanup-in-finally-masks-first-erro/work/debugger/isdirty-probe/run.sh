#!/bin/sh
# Usage: sh run.sh <path of Code.exe of a VS Code test archive> <empty scratch folder> <result file>
here=$(cygpath -m "$(dirname "$0")")
code=$1
scratch=$2
result=$3
mkdir -p "$scratch/user" "$scratch/extensions" "$scratch/files"
env -u ELECTRON_RUN_AS_NODE PROBE_DIR="$scratch/files" PROBE_RESULT="$result" "$code" \
  --user-data-dir="$scratch/user" --extensions-dir="$scratch/extensions" \
  --disable-extensions --disable-workspace-trust --skip-welcome --skip-release-notes --no-sandbox \
  --extensionDevelopmentPath="$here" --extensionTestsPath="$here/test.js" "$scratch/files" >"$scratch/window.log" 2>&1
echo "exit $?"
cat "$result"
