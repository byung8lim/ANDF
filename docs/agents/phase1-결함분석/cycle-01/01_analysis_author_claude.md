[Author: Claude — Cycle-01 Phase1 Defect Analysis]

## Defect Inventory

| ID | Location | Defect | ANDF Rule | Severity |
|---|---|---|---|---|
| D1 | docs/산출물/phase1/02_기능목표_정의서.md | P-시리즈 프로세스 목록 완전 누락 | AGENTS.md §4.1 + 개념설계_AGENTS.md §3.1 + 산출물규격/phase1_기능목표/기능목표_규격.md §5.2 | BLOCKER |
| D2 | docs/산출물/phase1/01_기능정의_목록.csv | XLSX 아닌 CSV — 형식 불일치 | AGENTS.md §9: `01_기능정의_목록.xlsx` | MINOR |
| D3 | docs/agents/ | log.md 없음 → Phase 승인 기록 없음 | AGENTS.md §2: Gate 승인 기록 필수; Phase 2 착수 조건 미충족 | BLOCKER |
| D4 | docs/산출물/phase2/02_인터페이스_정의서.csv | PDF 아닌 CSV | AGENTS.md §9: `02_인터페이스_정의서.pdf` | BLOCKER |
| D5 | docs/산출물/phase2/04_메뉴_기능_목록.csv | XLSX 아닌 CSV | AGENTS.md §9: `04_메뉴_기능_목록.xlsx` | MINOR |

## Root Cause

| Cause | Affected | Evidence |
|---|---|---|
| Phase 1 작업 시점에 ANDF P-시리즈 요구사항이 미반영 | D1 | 02_기능목표_정의서.md 작성일 2026-12-20, P-시리즈 규격은 이후 추가 |
| log.md 미생성 — Phase 승인 절차 미수행 | D3 | docs/agents/log.md 파일 없음 |
| CSV 직접 생성 — XLSX/PDF 변환 미수행 | D2, D4, D5 | 파일 확장자 확인 |

## Fix Plan

| Fix | Action | Files |
|---|---|---|
| F1 (D1) | 02_기능목표_정의서.md에 P-시리즈 섹션 추가 후 PDF 재생성 | docs/산출물/phase1/02_기능목표_정의서.md |
| F2 (D3) | docs/agents/log.md 생성 — Phase0/1/2/2.5 승인 기록 | docs/agents/log.md |
| F3 (D2) | 01_기능정의_목록.csv → xlsx 변환 OR ANDF 규격 N/A 선언 | docs/산출물/phase1/ |
| F4 (D4) | 02_인터페이스_정의서 PDF 생성 | docs/산출물/phase2/ |
| F5 (D5) | 04_메뉴_기능_목록.csv → xlsx 변환 | docs/산출물/phase2/ |

## P-시리즈 초안 (G-시리즈 기반 도출)

| P-ID | 역할 | G-ID | 입력 | 출력 | 트리거 | 실행주체 |
|---|---|---|---|---|---|---|
| P-01 | 이미지 정화 프로세스 | G-01 | 원본 이미지 디렉토리 | 정화된 이미지 세트 | 사용자 실행 명령 | 시스템(cleanlab) |
| P-02 | 반복 학습 프로세스 | G-02 | 정화된 이미지 + 학습 임계값 | 목표 정확도 달성 모델 | P-01 완료 후 자동 | 시스템(학습 엔진) |
| P-03 | TFLite 변환 프로세스 | G-03 | 학습 완료 Keras 모델 | INT8 TFLite 파일 | P-02 완료 후 자동 | 시스템(TFLiteConverter) |
| P-04 | 성능 분석 프로세스 | G-04 | TFLite 모델 + 검증 데이터 | Confusion Matrix 리포트 | P-03 완료 후 자동 | 시스템(sklearn) |
| P-05 | 블리-클래스 판정 프로세스 | G-05 | Confusion Matrix 결과 | 블리-클래스 목록 | P-04 완료 후 자동 | 시스템(판정 엔진) |
| P-06 | Isolation Storage 프로세스 | G-06 | 블리-클래스 목록 + 오라벨링 이미지 | isolation/ 격리 완료 기록 | P-05 완료 후 자동 | 시스템(Git LFS) |
| P-07 | 설정 변경 프로세스 | G-07 | 어드민 PATCH 요청 | 설정 DB 업데이트 | 운영자 요청 시 | 운영자 + API |
| P-08 | 시각화 조회 프로세스 | G-08, G-09 | 클래스 ID / 대시보드 접속 | 히트맵 화면 / 영향 클래스 목록 | 운영자 접속 시 | 운영자 + UI |
| P-09 | 파이프라인 모니터링 프로세스 | G-10 | 파이프라인 실행 상태 | 단계별 실시간 상태 화면 | 파이프라인 실행 중 | 운영자 + UI |
