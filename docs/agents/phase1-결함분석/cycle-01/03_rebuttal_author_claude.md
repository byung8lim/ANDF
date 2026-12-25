[Author Rebuttal — Round 2] Cycle-01

## Codex 지적 채택/반려 판정

| Codex 항목 | 판정 | 사유 |
|---|---|---|
| M1: G-01/G-02/G-06 합격값 미명시 | [채택] | G-01 목표값(노이즈 비율 허용치), G-02 최대 재시도 N 명시 필요. G-06 격리 검증 방법 보강 필요 |
| M2: G시리즈 AC-ID 없음, R9 G-ID 없음 | [채택] | 개념설계_AGENTS.md §3.1 — G-시리즈에 AC-ID 열 필수. R9는 프로세스 개선이므로 G-ID 연결 불필요(N/A 명시로 처리) |
| M3: PDF 텍스트 추출 오류 | [채택] | PDF 재생성 필요 — 현재 열 정보가 PDF에서 손실됨 |
| M4: G-05(10%), G-08/09 응답기준 출처 없음 | [채택] | AGENTS.md §8 — 출처 필수. 각 수치 근거 추가 필요 |
| D2 MINOR→BLOCKER 상향 | [채택] | AGENTS.md §9 명시 형식(xlsx) 미충족 = BLOCKER |
| D3 원인 정정 | [채택] | "승인 절차 미수행"이 아닌 "승인 증빙 형식 미충족"으로 수정 |
| D4/D5 Phase1 결함 집계 제외 | [채택] | Phase 2 결함은 별도 처리. 이번 사이클 범위 = Phase 1 |

## 보완된 결함 목록 (합의안)

| ID | 결함 | 심각도 |
|---|---|---|
| D1 | P-시리즈 목록 완전 누락 | BLOCKER |
| D2 | 01_기능정의_목록.csv (XLSX 필요) | BLOCKER |
| D3 | docs/agents/log.md 없음 (Gate 1 승인 증빙 미충족) | BLOCKER |
| M1 | G-01/G-02 합격값 미명시 | BLOCKER |
| M2 | G-시리즈 AC-ID 열 없음 | BLOCKER |
| M3 | PDF 텍스트 추출 오류 (열 정보 손실) | BLOCKER |
| M4 | G-05/G-08/G-09 수치 근거 출처 없음 | BLOCKER |

## 보완된 Fix Plan

| Fix | Action |
|---|---|
| F1 | 02_기능목표_정의서.md 보강: P-시리즈 추가 + AC-ID 열 추가 + G-01/G-02 합격값 명시 + G-05/G-08/G-09 출처 추가 |
| F2 | PDF 재생성 (텍스트 손실 없이) |
| F3 | 01_기능정의_목록.xlsx 생성 |
| F4 | docs/agents/log.md 생성 (Phase0/1 Gate 승인 기록 — 사용자 사후 승인 필요 명시) |
