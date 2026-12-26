[Orchestrator Consensus — Cycle-15] 2026-12-26

# Round 1~2 종합 조정안

## 채택/기각 분류

| ID | 분류 | 반영 |
|---|---|---|
| Q1 (검사 대상 누락) | [채택] | check_deliverable_quality.py 파일별 호출, CI Phase 4/5 연동 |
| Q2 (길이 오탐) | [채택] | 줄수 → WARN만, 본문 글자수·섹션·R-ID가 실질 기준 |
| Q3 (폐기 R-ID 혼입) | [채택] | APPROVED_R_SOURCES 목록만 스캔 (현황분석.md, log.md) |
| Q4 (PDF vs MD 비교) | [기각] | 검수 대상은 MD 원본이 맞음. PDF와 MD 내용 비교는 과도한 요구 |
| Q5 (verdict 없으면 PASS) | [채택] | verdict 없거나 UNKNOWN → FAIL로 보수적 처리 |
| Q6 (AI 신뢰도 측정) | [보류] | 운영 데이터 쌓인 후 개선. 현재 측정 불가 |
| Q7 (--check-content 기본 OFF) | [채택] | CI Phase 4 Gate에 --check-content 추가, GATE-SKIP 거부 맥락 차단 |

## 반영 파일

| 파일 | 변경 |
|---|---|
| `scripts/check_deliverable_quality.py` | 줄수 WARN only, APPROVED_R_SOURCES 목록 스캔 |
| `scripts/ai_review_deliverable.py` | verdict 없으면 FAIL 처리 |
| `scripts/gate_check.py` | GATE-SKIP 거부 맥락 차단 |
| `.github/workflows/build-deliverables.yml` | Phase 4 Gate에 --check-content 추가 |

## Q4 기각 사유

PDF는 CI가 MD에서 생성하는 파생 아티팩트. 같은 커밋에서 생성되므로 MD 검수 = PDF 내용 보증.
MD가 바뀌었는데 이전 PDF가 남는 경우 → CI가 재생성하므로 불일치 불가.
"다른 내용의 PDF와 MD를 임시 폴더에 배치"한 반례는 CI 외 수동 조작 시나리오 — ANDF 운영 범위 밖.

## 미완료 추적

| 항목 | 사유 | 목표 |
|---|---|---|
| Q6 AI 신뢰도 | 운영 데이터 필요 | Cycle-16 이후 |

## 해결: F1, F2, F6
