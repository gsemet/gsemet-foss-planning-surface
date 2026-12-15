# shared helpers; usage: source lib.sh <variant> <step>
W="C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/okf-schema/changes/4-batch/2-actives/106-okf-0-3-compatibility-for-okf-schema-and/work"
SCR="$W/scratch"
EV="$W/verifier/evidence"
VAR="$1"; STEP="$2"
export PATH="$(cygpath -u "$SCR")/e$VAR/Scripts:$PATH"
export PYTHONUTF8=1 NO_COLOR=1
LOG="$EV/$VAR-$STEP.log"
: > "$LOG"
scrub() { sed -E -e 's#/c/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/okf-schema/changes/4-batch/2-actives/106-[a-z0-9-]+/work/scratch#<scratch>#g' -e 's#[Cc]:[/\\]+Users[/\\]+gaeta[/\\]+Projets[/\\]+gsemet-foss-planning-surface[/\\]+projects[/\\]+okf-schema[/\\]+changes[/\\]+4-batch[/\\]+2-actives[/\\]+106-[a-z0-9-]+[/\\]+work[/\\]+scratch#<scratch>#g' -e 's#[Cc]:[/\\]+Users[/\\]+gaeta#<home>#g' -e 's#/c/Users/gaeta#<home>#g' -e 's#gaeta#<user>#Ig' -e 's#Gaetan SEMET#<name>#g'; }
say() { { echo "$*"; } | scrub >> "$LOG"; }
run() { { echo "\$ $*"; "$@" 2>&1; echo "[exit $?]"; } | scrub >> "$LOG"; }
runin() { local d="$1"; shift; { echo "\$ (in $(basename "$d")) $*"; (cd "$d" && "$@" 2>&1); echo "[exit $?]"; } | scrub >> "$LOG"; }
RUN="$SCR/r/$VAR"
