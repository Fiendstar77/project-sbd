"""Open struts stay in blueprint order."""

import pytest

from brains.task import next_open_strut


def test_the_first_open_strut_is_zero():
    assert next_open_strut(frozenset()) == 0


def test_latched_slots_are_skipped():
    assert next_open_strut(frozenset({0, 1})) == 2


def test_a_finished_tetrahedron_has_no_open_strut():
    assert next_open_strut(frozenset(range(6))) is None


def test_an_unknown_slot_is_refused():
    with pytest.raises(ValueError, match="unknown strut"):
        next_open_strut(frozenset({6}))
