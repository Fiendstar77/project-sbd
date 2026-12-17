# Project SBD

Space Builder Drone is a personal project: a headless simulation of small drones assembling a truss in free space, with no single drone in charge of the whole job.

This repository is the seed. It fixes the first assembly target and the rules a later simulator has to obey. It does not fly a drone, grasp a strut, or run a controller.

## What runs today

- One regular tetrahedron, edge length 1, centroid at the origin.
- Six strut slots, always in the same order: `(0,1), (0,2), (0,3), (1,2), (1,3), (2,3)`.
- A parking row of six loose parts. The points do not move.
- A range check. One drone sees a slot when the slot's midpoint is inside its reach, and a parked part when that part's point is inside its reach.
- The next open strut. Latched slots stay latched, and the next choice is the lowest open index.

## What this seed does not do

No rigid body, thrust, contact, grapple, battery, auction, controller, replay, or score. A carried part does not yet move a center of mass. Two drones do not yet build anything. Scaling past this one tetrahedron is later work.

## Layout

| Path | Responsibility now |
| --- | --- |
| `sim/` | Blueprint nodes, strut slots, and parked-part positions |
| `swarm/` | Role names and the local range check |
| `brains/` | The fixed order of open struts |
| `viz/` | Reserved for a later position replay |
| `eval/` | Reserved for a later mission score |

`AGENTS.md` and `HANDOFF.md` are the working rules and the continuity record.

## Check

```bash
python -m venv .venv
.venv/bin/pip install pytest
.venv/bin/python -m pytest
```

## Next slices

1. One free-floating rigid body with bounded thrust.
2. A carried strut that shifts the combined center of mass and inertia.
3. Two drones, local task choice, and the first latch on this tetrahedron.
4. A controller comparison on that same approach, after the physics holds still.

## License

MIT. Copyright 2026 Guillaume Heinerth.
