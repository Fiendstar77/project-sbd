"""The tetrahedron graph keeps its shape and its slot order."""

import math

from sim.blueprint import EDGE_INDEX, midpoint, regular_tetrahedron, strut_slots
from sim.math3d import Vec3


def test_six_slots_in_fixed_order():
    assert EDGE_INDEX == (
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
    )
    nodes = regular_tetrahedron()
    assert len(strut_slots(nodes)) == 6


def test_edges_match_and_centroid_stays_at_the_origin():
    nodes = regular_tetrahedron(1.0)
    center = Vec3(0.0, 0.0, 0.0)
    for node in nodes:
        center = center.add(node)
    center = center.scale(1.0 / len(nodes))
    assert center.norm() < 1e-12
    for a, b in strut_slots(nodes):
        assert math.isclose(a.sub(b).norm(), 1.0, abs_tol=1e-12)


def test_midpoint_is_halfway():
    a = Vec3(0.0, 0.0, 0.0)
    b = Vec3(2.0, 4.0, 6.0)
    mid = midpoint(a, b)
    assert mid == Vec3(1.0, 2.0, 3.0)


def test_non_positive_edge_is_refused():
    try:
        regular_tetrahedron(0.0)
    except ValueError as error:
        assert "positive" in str(error)
    else:
        raise AssertionError("a zero edge must be refused")
