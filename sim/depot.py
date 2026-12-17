"""Parked loose parts.

These are positions only. A part here is not a rigid body and cannot be
grasped yet.
"""

from __future__ import annotations

from sim.math3d import Vec3

DEFAULT_ANCHOR = Vec3(5.0, 0.0, 1.0)


def parked_parts(
    count: int = 6,
    anchor: Vec3 = DEFAULT_ANCHOR,
    spacing: float = 0.5,
) -> tuple[Vec3, ...]:
    """Centers of loose parts, in a straight row through `anchor`."""
    if count < 1:
        raise ValueError("count must be at least 1")
    if spacing <= 0.0:
        raise ValueError("spacing must be positive")
    start = -0.5 * (count - 1) * spacing
    return tuple(
        anchor.add(Vec3(0.0, start + index * spacing, 0.0))
        for index in range(count)
    )
