# ANDF Gap Analysis — Author Draft

## Problems → Root Causes

| ID | Problem | Root Cause | Affected File |
|---|---|---|---|
| P1 | No phased deliverables during dev | AGENTS.md §2 allows next-phase entry without prior deliverables | AGENTS.md §2 |
| P2 | Skeleton declared as complete | Completion criteria checks code existence, not execution | 구현_테스트_AGENTS.md §3 |
| P3 | Detailed design has no logic design | Phase 2.5 spec missing: normal-flow / exception-flow / algorithm | 상세설계_규격.md |
| P4 | Phase 3 starts without Phase 2.5 | No Phase 3 pre-condition check for Phase 2.5 existence | 구현_테스트_AGENTS.md §1.3 |
| P5 | Unit tests missing edge cases | No min test-case count or pre-implementation design requirement | 구현테스트_규격.md §6.2 |
| P6 | Integration tests have no scenarios | No E2E scenario coverage requirement | 구현테스트_규격.md |
| P7 | Schema designed without subject areas | ERD spec allows table-only design, no subject-area prerequisite | 아키텍처_규격.md §6.4 |

## Proposed Fixes

| ID | Fix | Target |
|---|---|---|
| A1 | Mandatory prior-deliverable checklist per phase entry | AGENTS.md §2 |
| A2 | Execution evidence required (API response log / test log) | 구현_테스트_AGENTS.md §3 |
| A3 | Logic design completeness criteria (4 items per function) | 상세설계_규격.md |
| A4 | Phase 3 start declaration must confirm Phase 2.5 file exists | 구현_테스트_AGENTS.md §1.3 |
| A5 | Unit test min: 1 normal + 2 edge cases per core function, 80% coverage | 구현테스트_규격.md §6.2 |
| A6 | Integration test: scenarios ≥ process count, each with normal+exception flow | 구현테스트_규격.md §6.3 |
| A7 | ERD order enforced: subject-areas → cross-domain flow → ERD | 아키텍처_규격.md §6.4 |
