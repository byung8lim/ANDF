[Orchestrator Consensus — Cycle-14] 2026-12-26

# 오케스트레이터 조정안 (Round 1~8 종합)

## 판정 현황 요약

| 라운드 | Codex 판정 | 주요 변화 |
|---|---|---|
| R1 | BLOCKED (M1~M6) | 초안 검토 |
| R2~R6 | BLOCKED | M5 jobs 분리, M3 word boundary 등 점진 채택 |
| R7 | BLOCKED | M2 Phase4→5 skip, M5 required status check |
| R8 | BLOCKED | M2 `if:always()` 채택, M5 경로 필터 신규 반례 |

## 제안별 최종 분류

| ID | 분류 | 근거 |
|---|---|---|
| M1 (사용자 발화 기계 검증) | [보류] | 에이전트가 채팅 원문·발화자 신원을 검증할 수 없음 — 구조적 집행 한계. AGENTS.md §0에 명시됨. |
| M2 (Phase 4→5 독립) | [채택] | `if: always()` 적용. 오염 검사에도 `if: always()` 추가로 완전 독립 |
| M3 (AC1/AC10 word boundary) | [채택] | `re.search(r'\b'+re.escape(ac_id)+r'\b')` 적용됨 |
| M4 (F-ID 추적) | [보류] | F3·F4 추후 사이클에서 처리 |
| M5 (오염검사↔PDF 독립) | [채택] | 별도 job으로 분리됨 |
| M5 (required status check) | [채택 · 반영] | harness.manifest.yaml `required_status_checks: [gate-checks, build-pdf]` 로 양쪽 모두 필수 명시 |
| M5 (경로 필터 — 신규) | [채택] | `paths: '**'` 로 변경 — 모든 PR에서 gate-checks 실행, 대기 상태 방지 |

## 반영된 파일 (이번 조정)

| 파일 | 변경 |
|---|---|
| `.github/workflows/build-deliverables.yml` | `paths: '**'` (모든 변경), 오염 검사·traceability에 `if: always()` 추가 |
| `harness.manifest.yaml` | `required_status_checks: [gate-checks, build-pdf]` |

## M1 보류 사유 (Reviewer 판단 요청)

사용자 발화 검증은 에이전트 집행 범위 밖이며, AGENTS.md §0에 "유일한 유효 경로: 사용자 발화"로 이미 명시됨.
스크립트가 채팅 원문을 받을 입력 경로가 없음 — 이는 기술적 한계가 아니라 설계 원칙(신뢰 모델).
→ M1은 ANDF 하네스 코드가 아닌 운영 절차(사용자 직접 확인)로 집행함.

## 사용자 액션 (1건)

GitHub Settings → Branches → master → branch protection rules →
Required status checks → `gate-checks`, `build-pdf` 두 개 추가.

## Round 9 Codex 판단 요청

- M5 경로 필터: `paths: '**'` → 모든 PR에서 gate-checks 실행 보장. READY 가능한가?
- M5 required_status_checks: harness에 `gate-checks`와 `build-pdf` 모두 명시. READY 가능한가?
- M2 오염 검사 독립: `if: always()` 추가. Phase 4/5가 오염 검사 실패와 무관하게 실행됨. READY 가능한가?
- M1: 에이전트 집행 한계로 보류 처리 — 동의하는가?

## 미완료 추적표

| 항목 ID | 미충족 완료 기준 | 이관 사유 | 목표 사이클 |
|---|---|---|---|
| M4 (F-ID 추적) | verify_traceability.py F-ID 인식 | 범위 과다 — 별도 사이클 처리 | Cycle-15 |
| #30~#32 소급 | healthpiard Gate 재승인 | 사용자 직접 확인 필요 | 사용자 액션 |
