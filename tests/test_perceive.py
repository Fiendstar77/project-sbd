"""A drone sees only the slots and parts inside its own reach."""

from sim.blueprint import regular_tetrahedron
from sim.depot import parked_parts
from sim.math3d import Vec3
from swarm.perceive import look


def test_short_reach_at_the_origin_sees_no_slot():
    nodes = regular_tetrahedron()
    view = look(Vec3(0.0, 0.0, 0.0), nodes, parked_parts(), reach=0.2)
    assert view.edges == ()
    assert view.parts == ()


def test_reach_from_the_origin_sees_every_slot_and_no_parked_part():
    nodes = regular_tetrahedron()
    view = look(Vec3(0.0, 0.0, 0.0), nodes, parked_parts(), reach=0.5)
    assert view.edges == (0, 1, 2, 3, 4, 5)
    assert view.parts == ()


def test_a_drone_beside_the_row_sees_one_part():
    parts = parked_parts()
    view = look(parts[2], regular_tetrahedron(), parts, reach=0.2)
    assert view.parts == (2,)
