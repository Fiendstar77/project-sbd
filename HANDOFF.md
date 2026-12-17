# Agent Handoff — Project Continuity Record

> **INITIAL STATE: UNVERIFIED / UNINITIALIZED.** This template is not a claim that any work was completed. On first use, inspect repository state, fill the facts, and keep `UNKNOWN` where evidence is missing. The incoming agent must verify this record rather than trust it automatically.

## A. Session identity

- Project/repository: `UNKNOWN`
- Task / slice ID: `UNKNOWN`
- Outgoing agent or tool: `UNKNOWN`
- Last updated (ISO-8601 with timezone): `UNKNOWN`
- Handoff reason: `UNINITIALIZED` (transfer / pause / completed / blocked / interrupted)
- Work classification: `UNKNOWN` (docs-only / runtime-changing / research / mixed)
- Operator authorization/scope: `UNKNOWN`

## B. Exact source state

- Repository/root path: `UNKNOWN`
- Branch: `UNKNOWN`
- HEAD commit SHA or immutable snapshot: `UNKNOWN`
- Working tree: `UNVERIFIED` (clean / dirty / non-Git)
- Uncommitted changes (exact paths): `UNKNOWN`
- Existing unrelated changes to preserve: `UNKNOWN`
- Relevant recent commits / branches: `UNKNOWN`

## C. Current factual status

- Overall outcome: `NOT STARTED` (DONE / PARTIAL / BLOCKED / FAILED)
- Implemented and verified (files, symbols, consumers): `NONE VERIFIED`
- Implemented but not verified: `NONE REPORTED`
- Proposed / deferred only: `UNKNOWN`
- Corrections to prior claims: `NONE REPORTED`
- Non-claims / known limitations: `UNKNOWN`

## D. Tests and validation receipts

| Gate / claim | Exact command or procedure | Environment / revision | Outcome | Evidence path |
| --- | --- | --- | --- | --- |
| Initial state | Not run | UNKNOWN | NOT RUN | None |

- Honest-red demonstration, if required: `NOT RUN`
- `git diff --check`: `NOT RUN`
- Clean-commit full-suite eligibility: `UNVERIFIED`
- Broad/full suite: `NOT RUN`
- Reproduction from fresh checkout/archive: `NOT RUN`

## E. Research and archaeology

- Canonical live entrypoint(s): `UNKNOWN`
- Producer -> type -> consumer path(s): `UNKNOWN`
- Existing counterparts inspected: `NONE VERIFIED`
- Architecture convergence status: `UNKNOWN`
- Scientific sources consulted and depth of access: `NONE VERIFIED`
- Evidence classification: `CONSULTED / IMPLEMENTED / VALIDATED: NOT YET ESTABLISHED`
- Relevant documents and source paths: `UNKNOWN`

## F. Artifacts, retention, and restoration

| Artifact / purpose | Exact path or external identifier | Authority / version | Hash or manifest | Restore status |
| --- | --- | --- | --- | --- |
| None verified | UNKNOWN | UNKNOWN | UNKNOWN | NOT VERIFIED |

- External volume/mount verification this run: `NOT PERFORMED`
- Archive integrity and restore tests: `NOT PERFORMED`
- Evidence awaiting archival action: `UNKNOWN`

## G. Open questions and blockers

- Blockers with exact evidence: `NONE VERIFIED`
- Required operator decisions: `NONE RECORDED`
- Competing architecture paths or missing seams: `UNKNOWN`
- Failed, skipped, or unrun gates: `SEE SECTION D`
- Risks to existing work: `UNKNOWN`

## H. Exact next steps (dependency order)

1. Read `AGENTS.md` and applicable project-specific rules.
2. Verify `git status`, HEAD, branch, and this handoff against the repository.
3. Identify the authorized task; replace this template's `UNKNOWN` values only with evidenced facts.
4. Execute the next authorized scoped action; record commands and outcomes.
5. Update this handoff **before transferring control or ending the session**.

## I. Historical continuity / receipts

- Prior handoff archive or link: `NONE`
- Last verified baseline: `UNKNOWN`
- Unresolved findings carried forward: `UNKNOWN`

**Handoff integrity rule:** Do not erase inconvenient failures, unknowns, or uncommitted changes. A newly started agent must not mark any test `PASS` without evidence. Never place secrets, credentials, or personal data in this file.
