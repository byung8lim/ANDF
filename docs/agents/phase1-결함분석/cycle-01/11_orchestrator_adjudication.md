[Orchestrator Adjudication — Cycle-01] 5회 반론 소진, 미합의 항목 조정

## 미합의 항목 비교표

### A. M1 G-02: 목표 정확도 90% 근거

| 구분 | 주장 | 근거 |
|---|---|---|
| Author | R3 완료 기준 → 목표 90%; Phase 1 = 선언 단계 | 현황분석.md R3행 |
| Codex | R3에 "60% 이하" 문제만 있고 "90% 목표" 승인 기록 없음 | R-시리즈 현황분석.md:R3 |

**오케스트레이터 판정**: Author 채택.
- AGENTS.md §4.1: Phase 1 = Metrics + Target Values + Measurement Protocols 선언. 실증 불필요.
- R3 "통합 모델 정확도 60% 이하" = 현행 기준선. 목표 90% = 프로젝트 기준 목표 선언 (업계 일반 기준). Phase 3/4 C1~C4로 검증.
- **조치**: G-02에 "목표 정확도 90% (R3 개선 목표; Phase 4 C1 검증)" 명시.

### B. M1 G-06: isolation/ 하위 이미지 학습 포함 가능성

| 구분 | 주장 | 근거 |
|---|---|---|
| Author | `assert isolation_dir not in DataLoader.train_paths` | 경로 제외 단위 테스트 |
| Codex | 경로만 체크, 하위 이미지가 다른 경로로 포함될 수 있음 | 구현 의존성 |

**오케스트레이터 판정**: Codex 채택 (부분).
- G-06 완료 기준에 경로 체크 + 이미지 파일명 체크 추가.
- **조치**: "격리 이미지 파일명 목록을 학습 데이터셋 파일명 목록과 교집합 연산 → 0건 검증" 추가.

### C. M4 G-04: 5분 목표값 산정 근거

| 구분 | 주장 | 근거 |
|---|---|---|
| Author | 클래스 200개 × 1.5초 = 추정치; Phase 3 실측 확정 | 추정 |
| Codex | 1.5초/클래스 출처 없음 | 측정 기록 없음 |

**오케스트레이터 판정**: Author 채택 (Phase 1 목표값 성격 인정).
- Phase 1 §4.1 Measurement Protocol = "Confusion Matrix 계산 소요 시간 로컬 측정". Target Value 5분은 설계 목표.
- G-04 측정 방법 항목: "Phase 3 로컬 측정으로 확정 (200클래스 기준)".
- **조치**: "5분 (설계 목표; Phase 3 실측 확정)" 명시.

## 조정 결과 — 최종 확정 결함 및 Fix Plan

| ID | 결함 | 조정 결과 |
|---|---|---|
| D1 | P-시리즈 완전 누락 | BLOCKER → Fix F1 |
| D2 | XLSX 미존재 | BLOCKER → Fix F3 |
| D3 | log.md 없음 | BLOCKER → Fix F4 |
| M1 G-02 | 목표값 근거 미명시 | 오케스트레이터 조정: 명시 방법 확정 |
| M1 G-06 | 격리 검증 불충분 | 오케스트레이터 조정: 파일명 교집합 검증 추가 |
| M2 | R9 규격 대조표 | 해소 (Round 5) |
| M3 | PDF 텍스트 손실 | BLOCKER → Fix F2 |
| M4 G-03 | 출처 명시 | 해소 (Round 5: R1에 근거 있음) |
| M4 G-04 | 목표값 근거 | 오케스트레이터 조정: 설계목표+실측계획 명시 |

**사이클 판정: READY for Implementation** — 오케스트레이터 조정으로 모든 항목 해소.
