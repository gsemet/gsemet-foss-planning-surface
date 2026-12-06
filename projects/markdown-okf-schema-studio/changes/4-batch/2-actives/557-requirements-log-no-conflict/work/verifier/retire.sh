#!/usr/bin/env bash
# Verifier probe: okfreq retire, then the log check of requirements-lint, on a copy of the head's tree.
# Usage: retire.sh <worktree> <scratch dir>
set -u
W="$1"; S="$2"
PY="$W/.venv/Scripts/python.exe"; O="$W/.venv/Scripts/okfreq.exe"
export GIT_AUTHOR_NAME=Probe GIT_AUTHOR_EMAIL=probe@example.com GIT_COMMITTER_NAME=Probe GIT_COMMITTER_EMAIL=probe@example.com
G="git -c commit.gpgsign=false"
L=requirements/tiers/log.md
crlf() { "$PY" -I -c 'import sys; b=open(sys.argv[1],"rb").read(); c=b.count(b"\r\n"); print(f"CRLF lines {c}, bare LF lines {b.count(bytes([10]))-c}")' "$L"; }
check() { "$PY" "$W/scripts/requirements_log.py" --check "$L"; echo "log --check exit $?"; }

mkdir -p "$S/d"; cd "$S/d" || exit 1
$G init -q -b main .
git -C "$W" show HEAD:.gitattributes > .gitattributes
git -C "$W" archive HEAD requirements | tar -x
$G add -A 2>/dev/null; $G commit -qm base; rm "$L"; $G checkout -q -- "$L"
echo "== checkout of the head's log"; crlf; check
echo "== okfreq new, then okfreq retire"
"$O" new swrs "Probe requirement" --description "The extension SHALL do a probe." --project MDOKFSTUDIO --scope diagrams --derives-from StRS-MDOKFSTUDIO-DIAG-001 --path requirements 2>&1 | grep -E '^Created' | sed 's/.*[\\/]//'
id=$(git status --porcelain --untracked-files=all | grep -oE 'SwRS-MDOKFSTUDIO-DIAG-[0-9]+' | head -1)
"$O" retire "$id" --path requirements --reason probe --yes 2>&1 | grep -E '^Retired'
crlf
echo "== the second step of requirements-lint (new): log --check"; check
echo "== the check that ran before this change: okfreq lint --check"
"$O" lint requirements --check 2>&1 | grep -vE '^W' | tail -3; echo "okfreq lint --check exit ${PIPESTATUS[0]}"
echo "== the first step of requirements-update: the normaliser"
"$PY" "$W/scripts/requirements_log.py" "$L"; crlf; check
