"""Names for the three jobs a drone may hold.

Nothing in this seed assigns a role. The names exist so later local choice
has one vocabulary.
"""

from __future__ import annotations

from enum import Enum


class Role(Enum):
    HAULER = "hauler"
    ASSEMBLER = "assembler"
    STABILIZER = "stabilizer"
