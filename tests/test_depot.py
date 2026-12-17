"""Parked parts stay in one separated row."""

from sim.depot import parked_parts


def test_six_parts_are_separated_on_the_row():
    parts = parked_parts()
    assert len(parts) == 6
    assert parts[0].x == parts[-1].x == 5.0
    gaps = [parts[i + 1].sub(parts[i]).norm() for i in range(5)]
    assert gaps == [0.5, 0.5, 0.5, 0.5, 0.5]
