"""Geometry the later simulator has to match."""

from sim.blueprint import EDGE_INDEX, midpoint, regular_tetrahedron, strut_slots
from sim.depot import parked_parts
from sim.math3d import Vec3

__all__ = [
    "EDGE_INDEX",
    "Vec3",
    "midpoint",
    "parked_parts",
    "regular_tetrahedron",
    "strut_slots",
]
