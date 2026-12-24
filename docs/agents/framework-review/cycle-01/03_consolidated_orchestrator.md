# ANDF Fix — Consolidated (Cycle 1 Agreed)

## Adoption

| Proposal | R-feedback | Decision |
|---|---|---|
| A1 | R1: add exact filenames | [채택] with file list |
| A2 | R3: split agent/user | [채택] 2-layer |
| A3 | R2: add measurable criteria | [채택] 4-item gate |
| A4 | R5: existence separate from quality | [채택] 2 items in §1.3 |
| A5 | R4: set N explicitly | [채택] 1+2 / 80% / 70% pre |
| A6 | R7: use process count | [채택] |
| A7 | R6: add flow diagram step | [채택] 3-step order |

## Changes to Apply

| # | File | Section | Change |
|---|---|---|---|
| 1 | AGENTS.md | §2 | Add phase-entry prerequisite table (exact filenames) + ls check obligation |
| 2 | 구현_테스트_AGENTS.md | §3 | Add execution evidence (agent: log, user: browser) |
| 3 | 상세설계_규격.md | 필수항목 | Add logic-design gate: steps≥3, exceptions≥2, algo ref, pseudocode |
| 4 | 구현_테스트_AGENTS.md | §1.3 | Add 2 rows: phase2.5 file exists + logic design complete |
| 5 | 구현테스트_규격.md | §6.2 | Unit test min: 1 normal + 2 edge, ≥80% coverage, 70% pre-impl |
| 6 | 구현테스트_규격.md | §6.3 (new) | Integration: scenarios≥process count, normal+exception+data-flow log |
| 7 | 아키텍처_규격.md | §6.4 | ERD order: subject-areas → cross-domain flow → ERD (each step gate) |
