# ANDF Gap Analysis — Reviewer

## Findings

| ID | Severity | Issue | Fix |
|---|---|---|---|
| R1 | Must | A1: "핵심 산출물" undefined — agent picks easiest file | List exact filenames per phase |
| R2 | Must | A3: pseudocode unverifiable — agent writes 1-line stub | Add: steps≥3, exceptions≥2, O(N) or lib ref |
| R3 | Must | A2 overlaps with existing UI user-check in §2 | Split: agent=log evidence, user=browser check |
| R4 | Must | A5: N undefined — agent writes 1 test per function | Set: 1 normal + 2 edge, ≥80% coverage |
| R5 | Should | P3/P4 conflated — missing vs poor design need different fixes | P3→quality gate, P4→existence gate |
| R6 | Should | A7: subject-area list alone insufficient without cross-domain flow diagram | Add flow diagram as step 2 |
| R7 | May | A6 fixed N unrealistic across project sizes | Use: scenarios ≥ process count |

## Verdict
Rewrite required. R1 R2 R3 R4 blocking.
