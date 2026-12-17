"""What one drone can see from its own position.

A slot is visible when its midpoint lies inside the reach. A parked part is
visible when its center lies inside the reach. There is no shared map.
"""

from __future__ import annotations

from dataclasses import dataclass

from sim.blueprint import midpoint, strut_slots
from sim.math3d import Vec3


@dataclass(frozen=True)
class View:
    edges: tuple[int, ...]
    parts: tuple[int, ...]


def within(origin: Vec3, point: Vec3, reach: float) -> bool:
    if reach < 0.0:
        raise ValueError("reach must be non-negative")
    return point.sub(origin).norm() <= reach


def look(
    origin: Vec3,
    nodes: tuple[Vec3, ...],
    parts: tuple[Vec3, ...],
    reach: float,
) -> View:
    slots = strut_slots(nodes)
    edges = tuple(
        index
        for index, (a, b) in enumerate(slots)
        if within(origin, midpoint(a, b), reach)
    )
    seen_parts = tuple(
        index
        for index, part in enumerate(parts)
        if within(origin, part, reach)
    )
    return View(edges=edges, parts=seen_parts)
