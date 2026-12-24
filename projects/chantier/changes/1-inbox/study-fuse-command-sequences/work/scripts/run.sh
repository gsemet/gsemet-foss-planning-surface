#!/bin/sh
# run a study script from a chantier checkout: sh run.sh <script.py> [args]
here=$(dirname "$0")
PYTHONUTF8=1 PYTHONPATH="evals/kit" uv run --no-project --with pyyaml --with platformdirs python -W ignore "$here/$1" "$2" "$3" "$4"
