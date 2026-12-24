"""Verifier probe, loaded with `pytest -p probe_delivery_of`: the board's state takes the delivery
from `delivery_of` instead of the record, with no file edited. Only the stack with no delivery
may then fail."""

from chantier.board import state
from chantier.stack_words import delivery_of

_original = state._batch


def _from_delivery_of(repo, d, folder, events):
    out = _original(repo, d, folder, events)
    if d.mode == "stack":
        out["delivery"] = delivery_of(d)
    return out


state._batch = _from_delivery_of
