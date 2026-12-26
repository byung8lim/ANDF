[Author Rebuttal — Cycle-14 Round 1] 2026-12-26

# Codex 지적 채택 현황

| ID | 채택 | 반영 내용 |
|---|---|---|
| M1 | [채택] | gate_check.py: `--phase` 범위 밖(1~5 외) → ERROR exit 1 추가 |
| M2 | [채택] | CI: gate_check 커밋 메시지 의존 제거 → Phase 1/2는 `|| true`, Phase 4는 항상 차단 |
| M3 | [채택] | gate_check.py: verify_traceability.py 호출 시 `--phase N` 명시 전달 |
| M4 | [부분채택] | F-ID 패턴 추가는 verify_traceability.py EXCLUDE_DIRS 구조 변경 필요 — Round 2 이관 |
| M5 | [채택] | check_deliverable_pollution.py: `취합` 패턴 추가 |
| M6 | [채택] | #30~#32는 이슈 코멘트로 "소급 처리 사용자 승인 필요" 명시 — 별도 처리 |
| R1 | [채택 조건부] | build_docs.sh `--changed-only` 범위 문제 — 현행 유지, 개선은 Cycle-15 이관 |
| N1 | [채택 조건부] | gate_check.py 경로 고정 문제 — 현행 유지, Cycle-15 이관 |

# M4 부분채택 사유

F-ID 패턴(`F\d+`)을 verify_traceability.py에 추가하면 framework-review 문서의
F1~F7 텍스트가 R-ID처럼 오탐될 수 있음. EXCLUDE_DIRS 구조를 먼저 개선해야
F-ID를 별도 검증 경로로 처리 가능. Round 2에서 Codex 판단 요청.

# 실제 반영 파일

| 파일 | 변경 |
|---|---|
| `scripts/gate_check.py:76-84` | Phase 범위 검증 추가 |
| `scripts/gate_check.py:106` | `--phase N` 명시 전달 |
| `scripts/check_deliverable_pollution.py:14` | `취합` 패턴 추가 |
| `.github/workflows/build-deliverables.yml:43-52` | gate_check Phase별 분리 실행 |
| `.github/workflows/build-deliverables.yml:40-41` | traceability `--phase 0` 명시 |

## 해결: F1, F2, F7
