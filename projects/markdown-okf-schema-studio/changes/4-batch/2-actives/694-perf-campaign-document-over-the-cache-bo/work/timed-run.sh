# usage: timed-run.sh <worktree> <logdir>
cd "$1" || exit 2
G="$2"; : > "$G/load.log"; touch "$G/sampling"
( while [ -f "$G/sampling" ]; do powershell -NoProfile -Command '"$(Get-Date -Format s) $((Get-CimInstance Win32_Processor).LoadPercentage)"' >> "$G/load.log"; sleep 60; done ) &
echo "commit $(git rev-parse HEAD)" > "$G/times.log"
echo "campaign start $(date +%FT%T)" >> "$G/times.log"
just perf-campaign > "$G/perf-campaign.log" 2>&1; rc=$?; echo "campaign end $(date +%FT%T) exit $rc" >> "$G/times.log"
echo "kpi start $(date +%FT%T)" >> "$G/times.log"
just perf-kpi > "$G/perf-kpi.log" 2>&1; rc=$?; echo "kpi end $(date +%FT%T) exit $rc" >> "$G/times.log"
rm "$G/sampling"
wait
cat "$G/times.log"
