"""The fixed order of strut slots.

One open slot is active at a time: the lowest index that is not yet latched.
This does not move a drone and does not decide which drone takes the slot.
"""

from __future__ import annotations

from sim.blueprint import EDGE_INDEX


def next_open_strut(latched: frozenset[int]) -> int | None:
    known = set(range(len(EDGE_INDEX)))
    unknown = latched - known
    if unknown:
        raise ValueError(f"unknown strut ids: {sorted(unknown)}")
    for index in range(len(EDGE_INDEX)):
        if index not in latched:
            return index
    return None
