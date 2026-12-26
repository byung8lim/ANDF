# ANDF F-시리즈 추적 문서
# framework-review 사이클 ↔ F-ID 매핑

| F-ID | 설명 | 담당 사이클 | 상태 |
|---|---|---|---|
| F1 | Gate = 사용자 발화 + gate_check.py exit 0 | cycle-13-meta | ✅ gate_check.py 구현, AGENTS.md §0 명시 |
| F2 | 납품 문서/협업 도구 물리 분리 | cycle-13 | ✅ common_deliverable_check CI 차단 |
| F3 | 사이클 문서 F-ID 매핑 | cycle-13-meta | ⚠️ verify_traceability.py F-ID 미인식 (Cycle-14) |
| F4 | healthpiard 테스트베드 | 이슈 #30~#32 | ⚠️ Phase 2~4 Gate 미통과 → 재작업 필요 |
| F5 | framework-review 사이클 F-ID 매핑 | cycle-13-meta | ✅ 이 문서로 매핑 확립 |
| F6 | 에이전트 Gate 선언 → gate_check.py 경고 | cycle-13-meta | ✅ gate_check.py:check_agent_declaration |
| F7 | Gate 미통과 상태 착수 → exit 1 | cycle-13-meta | ✅ gate_check.py:PHASE_ARTIFACTS 체계 |

## 사이클별 F-ID 매핑

| 사이클 | 처리한 F-ID | 주요 결함 |
|---|---|---|
| cycle-01~09 | (소급 적용 불가) | ANDF 기초 구조 수립 |
| cycle-10 | — | Phase 번호 정수화 |
| cycle-11 | — | Gemini 지적 보완 |
| cycle-12 | — | CI exit code, 실행 게이트 |
| cycle-13 | F2 | 한글 깨짐, Gate 납품 체크 |
| cycle-13-meta | F1, F5, F6, F7 | Gate 집행 불능 근본 해결 |
| cycle-13-cleanup | (기타 에이전트 작업) | — |
| cycle-13-gate | (기타 에이전트 작업) | — |
| cycle-13-trace | (기타 에이전트 작업) | — |
