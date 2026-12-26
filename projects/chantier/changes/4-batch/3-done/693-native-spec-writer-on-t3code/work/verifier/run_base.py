"""Run pytest with the host rows read from another skill folder (argv[1]); the rest goes to pytest."""

import sys
from pathlib import Path

import pytest

from chantier import host_rows

base = Path(sys.argv[1])
host_rows.skill_dir = lambda: base
sys.exit(pytest.main(sys.argv[2:]))
