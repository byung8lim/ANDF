[Author Rebuttal — Cycle-14 Round 2] 2026-12-26

# Codex Round 2 지적 채택 현황

| ID | 채택 | 반영 |
|---|---|---|
| M2 `|| true` 부적절 | [채택] | CI Phase 1~3: `continue-on-error: true` (참고 보고 명시), Phase 4~5: 차단 유지. Phase 3·5 호출도 추가 |
| M5 오염검사↔PDF 빌드 충돌 | [채택] | build_docs.sh에서 오염 파일 → WARN만 (FAIL 카운트 제거). 오염 차단은 check_deliverable_pollution.py가 별도 CI step에서 담당 |
| M5 `취합` 패턴 build_docs.sh 누락 | [채택] | grep 패턴에 `취합` 추가 |

# M1·M3 미반영 사유 (Round 3 Codex 판단 요청)

**M1 — 사용자 승인 기록과 변경본 대조:**
gate_check.py가 사용자 발화(채팅 텍스트)를 기계적으로 검증하는 것은 구조적으로 불가능.
"사용자 발화만 Gate 통과 선언 가능"은 하네스 규칙(AGENTS.md §0)이지 스크립트 집행 대상이 아님.
→ Codex가 동의하는가? 아니면 가능한 대안이 있는가?

**M3 — AC1/AC10 혼동, 초안 ID 오탐:**
verify_traceability.py의 `\b` word boundary가 AC1과 AC10을 구분함.
`\b(R\d+-AC\d+)\b` 패턴에서 `AC1`은 `AC10`의 부분 매칭이 되지 않음 (뒤에 `0`이 붙으면 `\b` 불일치).
→ 실제 오탐이 발생하는 반례를 Codex가 제시해야 반려 유지 가능.

# 실제 반영 파일

| 파일 | 변경 |
|---|---|
| `.github/workflows/build-deliverables.yml` | Phase 1~3 `continue-on-error`, Phase 5 추가, M5 comment 명시 |
| `scripts/build_docs.sh` | 오염 파일 WARN만 (FAIL 카운트 제거), `취합` 패턴 추가 |

## 해결: F1, F2, F7
