# Agent Handoff — Project Continuity Record

> The section headings are the universal continuity form. The facts below were checked against this repository. Verify them. Do not treat this file as proof by itself.

## A. Session identity

- Project/repository: Project SBD (Space Builder Drone), public repository `Fiendstar77/project-sbd`
- Task / slice ID: seed the repository so later work can extend it
- Outgoing agent or tool: Grok (xAI), CLI session
- Last updated (ISO-8601 with timezone): `2026-12-17T15:48:59-05:00`
- Handoff reason: `completed` for the seed slice
- Work classification: `mixed` (small Python library plus docs). Not a flight simulation.
- Operator authorization/scope: Create one public MIT repository under the personal account Fiendstar77, in `/home/cognis/Projects`, with the universal `AGENTS.md` and this continuity form. Build only enough code to continue from. Do not build the rigid-body swarm in this slice.

## B. Exact source state

- Repository/root path: `/home/cognis/Projects/project-sbd`
- Branch: `main`
- Code snapshot: `2fcb9dfd46991bfaa299e1772a2c55c4aa41919a` (`Start the tetrahedron blueprint.`)
- This continuity record: the commit that follows that snapshot. Confirm with `git rev-parse HEAD^` and `git status --short`.
- Working tree when this file was written: dirty only in `HANDOFF.md`, on top of the clean snapshot above
- Existing unrelated changes to preserve: none in this repository
- Remote: `origin` `https://github.com/Fiendstar77/project-sbd` (public). The snapshot above is the commit that was first pushed to `origin/main`.

## C. Current factual status

- Overall outcome: `DONE` for the seed. The free-space swarm is `NOT STARTED`.
- Implemented and verified:
  - `sim.blueprint.regular_tetrahedron` and `strut_slots`: four nodes, six slots, edge length 1, centroid at the origin, fixed order `(0,1), (0,2), (0,3), (1,2), (1,3), (2,3)`
  - `sim.depot.parked_parts`: six parked positions in one row
  - `swarm.perceive.look`: one position and a reach return the visible slot indexes and parked-part indexes
  - `brains.task.next_open_strut`: lowest unlatched slot index, or `None` when all six are latched
  - `swarm.roles.Role`: the names `hauler`, `assembler`, `stabilizer`, with no assignment
- Implemented but not verified: none reported
- Proposed / deferred only: rigid body, thrust, contact, grapple, battery, auction, controller, replay (`viz/`), mission score (`eval/`)
- Corrections to prior claims: `NONE`
- Non-claims: this seed does not fly, grasp, latch, train a policy, or assemble a truss. `viz/` and `eval/` hold no runner.

## D. Tests and validation receipts

| Gate / claim | Exact command or procedure | Environment / revision | Outcome | Evidence path |
| --- | --- | --- | --- | --- |
| Tetrahedron, depot, range check, open-strut order | `.venv/bin/python -m pytest -q` from the repository root | Python 3.14.10, pytest 9.2.0, commit `2fcb9dfd46991bfaa299e1772a2c55c4aa41919a`, clean tree, after the directory move | `12 passed` | `tests/` |

- Honest-red demonstration, if required: `NOT RUN` (no new constitutional guard)
- `git diff --cached --check` before the snapshot commit: exit 0
- Clean-commit full-suite eligibility: the pytest command above ran on that clean snapshot. There is no broader suite.
- Broad/full suite: `NOT RUN` (none exists)
- Reproduction from fresh checkout/archive: `NOT RUN`

## E. Research and archaeology

- Canonical live entrypoint(s): import `sim`, `swarm`, and `brains`. No command-line program.
- Producer -> type -> consumer path(s): `regular_tetrahedron` -> nodes -> `look` and `next_open_strut`. Tests are the consumers.
- Existing counterparts inspected: none in this new repository. No earlier SBD tree was present at the destination.
- Architecture convergence status: one seed. No second implementation.
- Scientific sources consulted and depth of access: `NONE`
- Evidence classification: geometry and range checks are `IMPLEMENTED` and `VALIDATED` by the pytest receipt. Dynamics are neither.
- Relevant documents and source paths: `README.md`, `PROJECT_AGENT_RULES.md`, `AGENTS.md`

## F. Artifacts, retention, and restoration

| Artifact / purpose | Exact path or external identifier | Authority / version | Hash or manifest | Restore status |
| --- | --- | --- | --- | --- |
| Git snapshot of the seed | commit `2fcb9dfd46991bfaa299e1772a2c55c4aa41919a` | source of record | Git SHA | pushed to `origin/main` |

- External volume/mount verification this run: `NOT PERFORMED` (no external archive)
- Archive integrity and restore tests: `NOT PERFORMED`
- Evidence awaiting archival action: none. `.venv/` is local and gitignored.

## G. Open questions and blockers

- Blockers with exact evidence: `NONE`
- Required operator decisions: `NONE` for the seed. The next slice is the rigid body, and it is not authorized by this record alone.
- Competing architecture paths or missing seams: `viz/` and `eval/` are reserved names with no producer.
- Failed, skipped, or unrun gates: fresh-checkout reproduction was not run
- Risks to existing work: none inside this repository

## H. Exact next steps (dependency order)

1. Read `AGENTS.md` and `PROJECT_AGENT_RULES.md`.
2. Verify `git status`, `HEAD`, and this handoff against `/home/cognis/Projects/project-sbd`.
3. Keep the license MIT.
4. When a dynamics slice is authorized, add one free-floating rigid body with bounded thrust, and a test that can fail.
5. Update this handoff before transferring control or ending that session.

## I. Historical continuity / receipts

- Prior handoff archive or link: the uninitialized universal template is `HANDOFF.md` at commit `2fcb9dfd46991bfaa299e1772a2c55c4aa41919a`. This file keeps those headings and replaces the `UNKNOWN` fields.
- Last verified baseline: that snapshot, `12 passed`
- Unresolved findings carried forward: the swarm simulation is not built

**Handoff integrity rule:** Do not erase inconvenient failures, unknowns, or uncommitted changes. A newly started agent must not mark any test `PASS` without evidence. Never place secrets, credentials, or personal data in this file.
