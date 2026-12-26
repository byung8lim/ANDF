[단독 실행 — Reviewer 모드] Cycle-13-cleanup Round 1

# Status: READY (조건부)

## 검토 결과

| # | 지적 | 등급 | 판정 |
|---|---|---|---|
| R1 | PDF 삭제 맞음 — agents/ 경로 PDF는 CI 대상 아님, build_docs.sh는 docs/산출물/만 스캔 | [확인] | [채택] |
| R2 | git history 오염 없음 — git mv는 rename으로 추적됨 | [확인] | [채택] |
| R3 | build_docs.sh skip 로직: `grep -qE` 패턴이 충분하나 `취합` 단어는 오탐 가능 (예: `취합본_정의서.md`). 더 엄격한 패턴 권장: `감사리포트\|변경사유서\|_감사\|_취합_변경` | [권장] | 패턴 조정 |
| R4 | check_deliverable_pollution.py가 CI에서 build PDF 전에 실행돼야 함 — 현재 CI 순서: traceability → build. pollution check를 traceability 앞에 배치 | [필수] | 순서 조정 필요 |
| R5 | docs/agents/phase1-기능목표/, phase2-아키텍처/ 디렉터리에 기존 파일 없음 — 신규 디렉터리 생성 필요 | [확인] | mkdir 필요 (이미 처리됨) |

## Open Risks
- 없음 (R4 반영 시)
