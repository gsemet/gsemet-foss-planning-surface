source "$(dirname "$0")/lib.sh" "$1" finance
rm -rf "$RUN/fin"; mkdir -p "$RUN/fin"; cd "$RUN/fin"
REF=$SCR/wx/okf_schema/skills/okf-schema/references/okf-v0.3.md
say "## Appendix A finance bundle, built from the shipped okf-v0.3.md; fixed-clock reads through the API ($VAR)"
{ python_out=$("$SCR/e$VAR/Scripts/python.exe" -I "$W/verifier/finance.py" finance "$REF" 2>&1); echo "$python_out"; } | scrub >> "$LOG"
say "## same bundle, CLI at the real clock (machine date: $(date -u +%F), inside the window 2026-06-15 .. 2026-12-31)"
run okf-schema trust --path finance metrics/income-statement
run okf-schema trust --path finance computations/revenue
run okf-schema trust --path finance computations/profit
run okf-schema list --path finance
run okf-schema validate --path finance
