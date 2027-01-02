# usage: sh restart.sh <worktree> : closes the isolated window and starts it again
node close.mjs "$1"; node -e 'setTimeout(()=>{},6000)'; node launch.mjs "$1" "$LOCALAPPDATA/Programs/Microsoft VS Code/Code.exe"; node -e 'setTimeout(()=>{},12000)'
