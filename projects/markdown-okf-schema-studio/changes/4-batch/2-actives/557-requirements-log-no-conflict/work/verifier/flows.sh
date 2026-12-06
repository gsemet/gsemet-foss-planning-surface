#!/usr/bin/env bash
# Verifier probe of CR-557: real git flows in scratch repositories. Usage: flows.sh <worktree> <scratch dir>
set -u
W="$1"; S="$2"
PY="$W/.venv/Scripts/python.exe"; OKF="$W/.venv/Scripts/okfreq.exe"
export GIT_AUTHOR_NAME=Probe GIT_AUTHOR_EMAIL=probe@example.com GIT_COMMITTER_NAME=Probe GIT_COMMITTER_EMAIL=probe@example.com
G="git -c commit.gpgsign=false -c core.longpaths=true"
LOG=requirements/tiers/log.md

echo "== head $(git -C "$W" rev-parse HEAD)"
echo "== (a) log flows"
A="$S/a"; mkdir -p "$A"; cd "$A" || exit 1
$G init -q -b main .
git -C "$W" show HEAD:.gitattributes > .gitattributes
git -C "$W" archive HEAD requirements | tar -x
$G add -A 2>/dev/null; $G commit -qm base
echo "attr: $(git check-attr merge -- $LOG)"
newest=$(grep -m1 -E '^## [0-9]{4}-' $LOG); echo "newest date section: $newest"

# add_entry <date> <topic>: new date section above the first one, as a change does
add_entry() {
  "$PY" -I - "$LOG" "$1" "$2" <<'EOF'
import sys,re
p,d,t=sys.argv[1:]
s=open(p,encoding='utf-8',newline='').read()
i=re.search(r'^## \d{4}-',s,re.M).start()
open(p,'w',encoding='utf-8',newline='').write(s[:i]+f"## {d}\n\n### {t}\n\n- {t}: first line.\n- {t}: second line.\n\n"+s[i:])
EOF
}
flow() { # name date1 date2
  echo "-- flow $1: branch $1-a adds $2, branch $1-b adds $3; rebase b onto a"
  $G checkout -q -b "$1-a" main; add_entry "$2" "Topic A"; $G commit -qam a
  $G checkout -q -b "$1-b" main; add_entry "$3" "Topic B"; $G commit -qam b
  $G rebase "$1-a" 2>&1; echo "rebase exit $?"
  echo "conflict markers: $(grep -cE '^(<<<<<<<|>>>>>>>|=======$)' $LOG)"
  echo "headings after rebase:"; grep -nE '^##' $LOG | head -6
  "$PY" "$W/scripts/requirements_log.py" --check $LOG; echo "--check before exit $?"
  "$OKF" lint requirements --check 2>&1 | tail -8; echo "okfreq lint --check before exit ${PIPESTATUS[0]}"
  "$PY" "$W/scripts/requirements_log.py" $LOG; echo "normalise exit $?"
  "$PY" "$W/scripts/requirements_log.py" --check $LOG; echo "--check after exit $?"
  "$OKF" lint requirements --check 2>&1 | tail -8; echo "okfreq lint --check after exit ${PIPESTATUS[0]}"
  echo "top of log:"; head -22 $LOG
  echo "diff vs base, removed lines: $(git diff main -- $LOG | grep -cE '^-[^-]')"
  $G checkout -q -- . ; $G checkout -q main
}
flow same 2099-01-02 2099-01-02
flow diff-older-first 2099-01-02 2099-01-03
flow diff-newer-first 2099-01-05 2099-01-04

echo "-- control: the same flow without the attribute"
$G checkout -q -b ctl main; : > .gitattributes; $G commit -qam noattr
$G checkout -q -b ctl-a ctl; add_entry 2099-01-02 "Topic A"; $G commit -qam a
$G checkout -q -b ctl-b ctl; add_entry 2099-01-02 "Topic B"; $G commit -qam b
$G rebase ctl-a 2>&1 | head -4; echo "rebase exit ${PIPESTATUS[0]}"
$G rebase --abort; $G checkout -q main

echo "-- goal 3: okfreq new and retire on the scratch bundle"
$G checkout -q -b tool main
"$OKF" new --help 2>&1 | head -25
"$OKF" retire --help 2>&1 | head -25

echo "== (b) id collision check"
B="$S/b"; mkdir -p "$B"; cd "$B" || exit 1
$G init -q --bare -b main o.git
$G clone -q o.git w 2>&1; cd w || exit 1
$G checkout -q -B main; $G commit -q --allow-empty -m base; $G push -q origin main
add_req() { # branch id from
  $G checkout -q -B "$1" "$3"; mkdir -p requirements/tiers/swrs/diagrams
  printf '# %s\n\nWritten on %s.\n' "$2" "$1" > "requirements/tiers/swrs/diagrams/$2.md"
  $G add -A; $G commit -qm "add $2 on $1"; $G push -qf origin "$1"
}
run() { echo "\$ check_requirement_ids.py $*  (HEAD $(git rev-parse --abbrev-ref HEAD))"; "$PY" "$W/scripts/check_requirement_ids.py" "$@"; echo "exit $?"; }
ID=SwRS-MDOKFSTUDIO-DIAG-138
add_req chantier/b/y $ID main
add_req chantier/b/x $ID main
echo "- CR-528/CR-535 case"; git fetch -q origin; run
echo "- same, forge test merge as HEAD, base origin/main"
$G checkout -q --detach origin/main; $G merge -q --no-ff -m test chantier/b/x; run origin/main
echo "- different ids"
add_req chantier/b/y SwRS-MDOKFSTUDIO-DIAG-143 main; $G checkout -q chantier/b/x; run
echo "- stacked branch above and cherry-picked copy"
add_req chantier/b/above SwRS-MDOKFSTUDIO-DIAG-144 chantier/b/x
$G checkout -q -B chantier/b/copy main; $G commit -q --allow-empty -m other; $G cherry-pick chantier/b/x >/dev/null; $G push -q origin chantier/b/copy
$G checkout -q chantier/b/x; git for-each-ref --format='%(refname:short) %(objectname:short)' refs/remotes/origin; run
echo "- HEAD is the upper branch of the stack"
$G checkout -q chantier/b/above; run origin/chantier/b/x
echo "- unresolved base"
$G checkout -q chantier/b/x; run origin/nowhere
echo "- BASE already holds the id (merged to main)"
add_req merged $ID main; $G push -q origin merged:main; $G checkout -q chantier/b/x; git fetch -q origin; run
