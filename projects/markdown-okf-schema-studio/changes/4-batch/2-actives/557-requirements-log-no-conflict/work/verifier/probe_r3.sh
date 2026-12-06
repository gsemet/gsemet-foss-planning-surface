#!/usr/bin/env bash
# Second verification probes (CR-557). Usage: probe_r3.sh <worktree> <scratch dir>
set -u
W="$1"; S="$2"
PY="$W/.venv/Scripts/python.exe"; O="$W/.venv/Scripts/okfreq.exe"; N="$W/scripts/requirements_log.py"
export GIT_AUTHOR_NAME=Probe GIT_AUTHOR_EMAIL=probe@example.com GIT_COMMITTER_NAME=Probe GIT_COMMITTER_EMAIL=probe@example.com
G="git -c commit.gpgsign=false -c core.longpaths=true"
L=requirements/tiers/log.md
crlf() { "$PY" -I -c 'import sys; b=open(sys.argv[1],"rb").read(); c=b.count(b"\r\n"); print(f"CRLF lines {c}, bare LF lines {b.count(bytes([10]))-c}")' "$L"; }
check() { "$PY" "$N" --check "$L"; echo "log --check exit $?"; }
echo "== head $(git -C "$W" rev-parse HEAD)"

echo "== F2: after okfreq retire, a fault is then introduced in the CRLF log"
mkdir -p "$S/e"; cd "$S/e" || exit 1
$G init -q -b main .
git -C "$W" show HEAD:.gitattributes > .gitattributes
git -C "$W" archive HEAD requirements | tar -x
$G add -A 2>/dev/null; $G commit -qm base; rm "$L"; $G checkout -q -- "$L"
"$O" new swrs "Probe requirement" --description "The extension SHALL do a probe." --project MDOKFSTUDIO --scope diagrams --derives-from StRS-MDOKFSTUDIO-DIAG-001 --path requirements >/dev/null 2>&1
id=$(git status --porcelain --untracked-files=all | grep -oE 'SwRS-MDOKFSTUDIO-DIAG-[0-9]+' | head -1)
"$O" retire "$id" --path requirements --reason probe --yes 2>&1 | grep -E '^Retired'
echo "-- after retire"; crlf; check
"$PY" "$N" "$L"; crlf
echo "-- remove the blank line before the first ### heading (CRLF kept)"
"$PY" -I -c 'import sys; p=sys.argv[1]; b=open(p,"rb").read(); i=b.index(b"\r\n\r\n### "); open(p,"wb").write(b[:i]+b[i+2:])' "$L"
check; "$PY" "$N" "$L"; crlf; check
"$O" lint requirements --check >/dev/null 2>&1; echo "okfreq lint --check exit $?"
echo "-- numstat against the committed log (line endings normalised by git)"; git diff --numstat -- "$L" 2>/dev/null

echo "== stacked on an earlier version, copied commit since changed (Known gaps bullet 2)"
mkdir -p "$S/f"; cd "$S/f" || exit 1
$G init -q --bare -b main o.git; $G clone -q o.git w 2>/dev/null; cd w || exit 1
$G checkout -q -B main; $G commit -q --allow-empty -m base; $G push -q origin main
R=requirements/tiers/swrs/diagrams
$G checkout -q -b chantier/b/x main; mkdir -p $R; echo v1 > $R/SwRS-MDOKFSTUDIO-DIAG-900.md; $G add -A; $G commit -qm add; $G push -q origin chantier/b/x
$G checkout -q -b chantier/b/above; $G commit -q --allow-empty -m top; $G push -q origin chantier/b/above
$G checkout -q chantier/b/x; echo v2 > $R/SwRS-MDOKFSTUDIO-DIAG-900.md; $G add -A; $G commit -q --amend -m add; $G push -qf origin chantier/b/x
git fetch -q origin; "$PY" "$W/scripts/check_requirement_ids.py"; echo "exit $?"
