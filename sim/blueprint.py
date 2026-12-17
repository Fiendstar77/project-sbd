"""The first assembly target: one regular tetrahedron.

Four nodes, six strut slots, fixed order. The graph does not move, and it
does not accept a latch. A later body model will have to match these points.
"""

from __future__ import annotations

from sim.math3d import Vec3

# Slot order is part of the contract. Later task choice walks this tuple.
EDGE_INDEX: tuple[tuple[int, int], ...] = (
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
    (1, 3),
    (2, 3),
)

_RAW: tuple[Vec3, ...] = (
    Vec3(1.0, 1.0, 1.0),
    Vec3(1.0, -1.0, -1.0),
    Vec3(-1.0, 1.0, -1.0),
    Vec3(-1.0, -1.0, 1.0),
)


def regular_tetrahedron(edge_length: float = 1.0) -> tuple[Vec3, ...]:
    """Four nodes of a regular tetrahedron, centroid at the origin."""
    if edge_length <= 0.0:
        raise ValueError("edge_length must be positive")
    span = _RAW[0].sub(_RAW[1]).norm()
    factor = edge_length / span
    return tuple(node.scale(factor) for node in _RAW)


def strut_slots(nodes: tuple[Vec3, ...]) -> tuple[tuple[Vec3, Vec3], ...]:
    """The six edges in `EDGE_INDEX` order."""
    if len(nodes) != 4:
        raise ValueError("a tetrahedron blueprint has four nodes")
    return tuple((nodes[i], nodes[j]) for i, j in EDGE_INDEX)


def midpoint(a: Vec3, b: Vec3) -> Vec3:
    return a.add(b).scale(0.5)
