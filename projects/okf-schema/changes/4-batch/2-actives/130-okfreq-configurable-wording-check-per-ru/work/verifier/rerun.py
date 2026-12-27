"""Run one earlier probe script at the new head; logs go to evidence/f43781d/."""

import runpy
import sys

import lib

lib.EVIDENCE = lib.HERE / "evidence" / "f43781d"
runpy.run_path(str(lib.HERE / sys.argv[1]), run_name="__main__")
