# usage: run.sh head|base args...   (S = scratch folder, set by caller)
which="$1"; shift
if [ "$which" = base ]; then export PYTHONPATH="$S/base/src"; fi
exec uv run python -c "import sys; from okf_schema.okfreq.cli import okfreq; okfreq(sys.argv[1:])" "$@"
