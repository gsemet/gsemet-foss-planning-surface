# shared helpers; usage: source lib.sh <variant> <step>
# The scratch folder is <work>/scratch, <work> being the parent of this folder.
W="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCR="$W/scratch"
EV="$W/verifier/evidence"
VAR="$1"; STEP="$2"
export PATH="$SCR/e$VAR/Scripts:$PATH"
export PYTHONUTF8=1 NO_COLOR=1
LOG="$EV/$VAR-$STEP.log"
: > "$LOG"
# Scrub: the scratch path becomes <scratch>, any other home path <home>, the login <user>, the git user name <name>.
HOMEWIN="$(cygpath -m "$HOME")"; HOMEPOS="$(cygpath -u "$HOME")"; LOGIN="$(basename "$HOME")"
scrub() { sed -E -e "s#$(cygpath -u "$SCR")#<scratch>#g" -e "s#$(cygpath -m "$SCR")#<scratch>#g" -e "s#$(cygpath -w "$SCR" | sed 's#\\#\\\\+#g')#<scratch>#g" -e "s#$HOMEWIN#<home>#g" -e "s#$HOMEPOS#<home>#g" -e "s#$LOGIN#<user>#Ig" -e "s#$(git config --global user.name)#<name>#g"; }
say() { { echo "$*"; } | scrub >> "$LOG"; }
run() { { echo "\$ $*"; "$@" 2>&1; echo "[exit $?]"; } | scrub >> "$LOG"; }
runin() { local d="$1"; shift; { echo "\$ (in $(basename "$d")) $*"; (cd "$d" && "$@" 2>&1); echo "[exit $?]"; } | scrub >> "$LOG"; }
RUN="$SCR/r/$VAR"
