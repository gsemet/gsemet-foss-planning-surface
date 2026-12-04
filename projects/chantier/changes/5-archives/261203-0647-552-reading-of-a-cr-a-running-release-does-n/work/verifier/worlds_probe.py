"""Verifier scratch: builds the carries and grant worlds with the tests' own fixtures and prints
what the real CLI says (status, judge, STATUS files, the refusal). Run from tests/ with
PYTHONPATH=. pytest -p conftest -n0 -s <this file>."""
import json

import pytest
from batch_helpers import changes, record
from test_held_label import held, status_files
from test_release_order import entry, loaded

from chantier.core.repo import Repo
from chantier.status.write import write_batch


@pytest.mark.parametrize("case", ["carries", "grant"])
def test_world(repo, chantier, monkeypatch, case):
    cr_id, reading = held(repo, chantier, monkeypatch, case)
    print(f"\n##### {case}: held CR {cr_id}, reading {reading!r}")
    d, here = loaded(repo), Repo.find(repo)
    write_batch(here, d, changes(repo) / "4-batch")
    for cmd in (("status",), ("judge", cr_id, "--epoch", 1), ("stack", "--out-of-draft", cr_id)):
        code, out, err = chantier(*cmd)
        print(f"$ chantier {' '.join(map(str, cmd))} -> exit {code}")
        for ln in list(out) + err.splitlines():
            if any(k in ln for k in (cr_id, "draft", "held", "carries", "do not merge")):
                print("  " + ln[:400])
    batch, md = status_files(changes(repo) / "4-batch")
    print("batch STATUS.json label:", [r["label"] for r in batch["crs"] if r["cr"] == cr_id])
    print("batch STATUS.md:", [x[:260] for x in md.splitlines() if cr_id in x and "PR in draft" in x])
    path = next(c["path"] for c in record(repo)["crs"] if c["id"] == cr_id)
    own, own_md = status_files(changes(repo) / path)
    print("own STATUS.json label:", own["label"])
    print("own STATUS.md Now:", [x[:300] for x in own_md.splitlines() if "Now" in x or "draft" in x][:3])
